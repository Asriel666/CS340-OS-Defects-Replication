"""Measure how the team's adjudicated labels would change the published core comparisons."""
import argparse
from collections import Counter
from itertools import combinations, product
import json
import math
from pathlib import Path
import sqlite3
from statistics import correlation

from review_audit import OUTPUT, ROOT, reconcile, write_csv
from osdefects.data import CANONICAL_CATEGORIES, SOURCE_SHA256_LF, fetch_source, load_records
from osdefects.review_workflow import FIELDS, read_rows

TABLES = {"table_iii": ("os_layer", "affected_function"),
          "table_iv": ("os_layer", "trigger_scenario"),
          "table_v": ("affected_function", "trigger_scenario")}
SYSTEMS = ("Android", "Linux", "HarmonyOS")


def database(records):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE labels (os TEXT, bug TEXT, field TEXT, label TEXT, "
               "PRIMARY KEY(os, bug, field, label)) WITHOUT ROWID")
    for row in records:
        for field in CANONICAL_CATEGORIES:
            labels = row[field] if field == "code_level" else [row[field]]
            db.executemany("INSERT INTO labels VALUES (?,?,?,?)",
                           [(row["os"], str(row["bug_id"]), field, label) for label in labels])
    db.commit()
    return db


def overlay(db, cells):
    """Require the recorded source label on every reviewed cell, even unchanged ones."""
    with db:
        for cell in cells:
            field, final = cell["dimension"], cell["final"]
            if field not in FIELDS or final not in CANONICAL_CATEGORIES[field]:
                raise ValueError(f"Invalid reviewed label: {cell}")
            changed = db.execute("UPDATE labels SET label=? WHERE os=? AND bug=? AND field=? AND label=?",
                                 (final, cell["os"], cell["bug_id"], field, cell["paper"]))
            if changed.rowcount != 1:
                raise ValueError(f"Review and released data disagree: {cell}")


def ranks(values):
    """One-based midrank of each count, retaining every zero and tie."""
    ordered = sorted(values)
    counts = Counter(values)
    return [ordered.index(value) + (counts[value] + 1) / 2 for value in values]


def calculate(db):
    counts = {(os, field, label): count for os, field, label, count in
              db.execute("SELECT os,field,label,count(*) FROM labels GROUP BY os,field,label")}
    values = {}
    for os in SYSTEMS:
        for field, categories in CANONICAL_CATEGORIES.items():
            for label in categories:
                values["table_ii", os, field, label] = counts.get((os, field, label), 0) * 100 / 500
    for table, (left, right) in TABLES.items():
        joint = {(os, a, b): n for os, a, b, n in db.execute("""
            SELECT a.os,a.label,b.label,count(*)
            FROM labels a JOIN labels b ON a.os=b.os AND a.bug=b.bug
            WHERE a.field=? AND b.field=? GROUP BY a.os,a.label,b.label
        """, (left, right))}
        for os in SYSTEMS:
            row_totals, col_totals = Counter(), Counter()
            for a, b in product(CANONICAL_CATEGORIES[left], CANONICAL_CATEGORIES[right]):
                count = joint.get((os, a, b), 0)
                row_totals[a] += count
                col_totals[b] += count
                values[table, os, a, b] = count * 100 / 500
            for field, totals in ((left, row_totals), (right, col_totals)):
                if totals.total() != 500 or any(n != counts.get((os, field, k), 0) for k, n in totals.items()):
                    raise ValueError(f"Joint margin mismatch: {table} {os} {field}")
    for field in FIELDS:
        vectors = {os: ranks([counts.get((os, field, label), 0)
                              for label in CANONICAL_CATEGORIES[field]]) for os in SYSTEMS}
        for a, b in combinations(SYSTEMS, 2):
            values["figure_4", a, b, field] = correlation(vectors[a], vectors[b])
    return values


def published():
    """Read the released result and printed paper value as two separate comparators."""
    folder = ROOT / "results/full/tables"
    values = {}
    for file, table, keys, computed, paper in (
        ("table_ii", "table_ii", ("os", "dimension", "category"), "ours_percent", "paper_percent"),
        ("joint_comparison", None, ("os", "row_category", "column_category"), "ours_percent", "paper_percent"),
        ("similarity_comparison", "figure_4", ("os_a", "os_b", "dimension"), "ours_rho", "paper_rho"),
    ):
        for row in read_rows(folder / (file + ".csv")):
            key = (table or row["table"], *(row[k] for k in keys))
            if key in values:
                raise ValueError(f"Duplicate reference: {key}")
            values[key] = (float(row[computed]), float(row[paper]))
    return values


def compare(before, after, reference):
    if not before.keys() == after.keys() == reference.keys() or len(before) != 561:
        raise ValueError("Expected exactly the same 561 comparison keys in each calculation")
    rows = []
    summary = {}
    for key, baseline in before.items():
        table, first, second, third = key
        archived, paper = reference[key]
        if not math.isclose(baseline, archived, abs_tol=1e-12, rel_tol=0):
            raise ValueError(f"Independent calculation differs from release: {key}")
        value = after[key]
        delta = value - baseline
        tally = summary.setdefault(table, dict(comparisons=0, changed=0, largest_abs_change=0,
                                               baseline_matches_paper=0, overlay_matches_paper=0))
        tally["comparisons"] += 1
        tally["changed"] += abs(delta) > 1e-12
        tally["largest_abs_change"] = max(tally["largest_abs_change"], round(abs(delta), 12))
        tally["baseline_matches_paper"] += round(baseline, 2) == paper
        tally["overlay_matches_paper"] += round(value, 2) == paper
        rows.append(dict(table=table, system=first, dimension_row_or_partner=second,
                         category_column_or_dimension=third, published_paper=paper,
                         baseline=baseline, adjudicated_overlay=value, change=round(delta, 12)))
    return rows, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "data/raw/index.html")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT)
    args = parser.parse_args()
    fetch_source(args.source, offline=args.offline)
    cells, review = reconcile()
    db = database(load_records(args.source))
    try:
        before = calculate(db)
        overlay(db, cells)
        rows, tables = compare(before, calculate(db), published())
    finally:
        db.close()
    summary = dict(input_sha256_lf=SOURCE_SHA256_LF, reviewed_cases=review["cases"],
                   changed_labels=review["different_from_paper"],
                   affected_cases=len({(c["os"], c["bug_id"]) for c in cells if c["final"] != c["paper"]}),
                   independent_comparisons=len(rows), tables=tables,
                   units="Tables: percentage points of 500 per OS. Figure 4: Spearman rho, fixed categories.",
                   scope="Only the 12 sampled defects were eligible for relabeling. No population-wide error rate is estimated.")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "sensitivity_cells.csv", rows)
    (args.output_dir / "sensitivity_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
