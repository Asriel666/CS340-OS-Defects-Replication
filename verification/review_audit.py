"""Reconcile the archived CS340 review against the reviewers' signed-off decision table."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from osdefects.data import CANONICAL_CATEGORIES
from osdefects.review_workflow import FIELDS, indexed, read_rows, validate_review_sample, validate_reviews

MATERIALS = ROOT / "review_materials"
DECISIONS = MATERIALS / "arbitration_draft_2026-12-04.md"
OUTPUT = ROOT / "results" / "dec05"
DIMENSIONS = dict(zip(("系统层次", "受影响功能", "触发场景"), FIELDS, strict=True))


def read_decisions(document):
    """Read only numbered decision rows; reject duplicate or incomplete entries."""
    decisions = {}
    for line in document.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|") or not cells[0].isdigit():
            continue
        if len(cells) != 8:
            raise ValueError(f"Malformed adjudication row: {line}")
        number, bug_id, dimension, a, b, paper, final, reason = cells
        field = DIMENSIONS[dimension]
        key = (bug_id, field)
        final = final.removeprefix("**").removesuffix("**")
        if key in decisions or final not in CANONICAL_CATEGORIES[field] or not reason:
            raise ValueError(f"Invalid or duplicate adjudication: {key}")
        decisions[key] = (a, b, paper, final, number)
    return decisions


def reconcile():
    cases = read_rows(MATERIALS / "blind/cases.csv")
    validate_review_sample(cases, read_rows(MATERIALS / "evidence_checklist.csv"))
    forms = [read_rows(MATERIALS / f"blind/reviewer_{r}.csv") for r in "AB"]
    status = validate_reviews(cases, *forms)
    if any(r["fully_confirmed_cases"] != len(cases) for r in status["reviewers"].values()):
        raise ValueError("This completed-review audit requires two fully filled forms")
    a_rows, b_rows = map(indexed, forms)
    paper = indexed(read_rows(MATERIALS / "coordinator/author_labels.csv"))
    if paper.keys() != a_rows.keys() or len({key[1] for key in paper}) != len(paper):
        raise ValueError("Decision table IDs must uniquely identify the full review sample")
    decisions = read_decisions(DECISIONS.read_text(encoding="utf-8"))
    rows = []
    for (system, bug_id), labels in paper.items():
        key = (system, bug_id)
        for field in FIELDS:
            a, b = (form[key]["your_" + field] for form in (a_rows, b_rows))
            author = labels[field]
            if author not in CANONICAL_CATEGORIES[field]:
                raise ValueError(f"Unknown author label: {key}, {field}")
            decision = decisions.pop((bug_id, field), None)
            if a == b == author:
                if decision:
                    raise ValueError(f"Unexpected disputed row: {key}, {field}")
                final, number = author, ""
            else:
                if not decision or decision[:3] != (a, b, author):
                    raise ValueError(f"Missing or inconsistent signed decision: {key}, {field}")
                final, number = decision[3:]
            rows.append(dict(os=system, bug_id=bug_id, dimension=field, reviewer_a=a,
                             reviewer_b=b, paper=author, final=final, decision_row=number))
    if decisions:
        raise ValueError(f"Decisions outside the sample: {list(decisions)}")
    published = json.loads((ROOT / "results/review_evidence/consistency_AB_vs_paper.json").read_text(encoding="utf-8"))
    agreement = {}
    for name, left, right in (("a_vs_b", "reviewer_a", "reviewer_b"),
                              ("a_vs_paper", "reviewer_a", "paper"), ("b_vs_paper", "reviewer_b", "paper")):
        counts = Counter(r["dimension"] for r in rows if r[left] == r[right])
        total = sum(counts.values())
        if (total, len(rows)) != (published[name]["matched"], published[name]["total"]):
            raise ValueError(f"Archived agreement differs: {name}")
        agreement[name] = dict(matched=total, total=len(rows),
                               matched_by_dimension={field: counts[field] for field in FIELDS})
    return rows, dict(cases=len(cases), cells=len(rows), agreement=agreement,
                      disputed=sum(bool(r["decision_row"]) for r in rows),
                      different_from_paper=sum(r["paper"] != r["final"] for r in rows),
                      status="adjudicated", independence=published["independence_notice"],
                      decision_source=DECISIONS.relative_to(ROOT).as_posix())


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT)
    args = parser.parse_args()
    rows, summary = reconcile()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "review_cells.csv", rows)
    (args.output_dir / "review_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(rows)} cells, {summary['disputed']} adjudicated disputes, "
          f"{summary['different_from_paper']} final differences from the released labels.")


if __name__ == "__main__":
    main()
