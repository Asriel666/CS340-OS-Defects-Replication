# Group 15 — Consolidated Contribution Record (GitHub, Presentation and Slides)

**Compiled:** 2026-12-06 · **Repository:** https://github.com/Asriel666/CS340-OS-Defects-Replication · **Final tag:** `v1.0`

This note consolidates all four members' contributions across the three assessed channels: (1) GitHub commit history, (2) the 2026-12-01 in-class presentation, and (3) the 14-slide final deck. It is an evidence-based summary drawn from `git log`, the slides themselves and the presentation record — not a new claim of work.

---

## 1. GitHub commit history (verifiable via `git log`)

47 commits in total on `main` as of 2026-12-13 (Guo Haoxuan 20, Zhong Junhan 17, Zhong Yiheng 9, Gu Xuanze 1). All four members now have at least one commit from their own account. Commit messages carry the author's student ID and full name, except the initial commit and Gu Xuanze's 12-06 upload (message: 'Add files via upload'); see §4.1.

| Member | GitHub account | Commits | Principal file-level contributions |
|---|---|---|---|
| **Guo Haoxuan (1230036051)** | `HAOXUAN-stack` | **18** | `README.md` (14 revisions), `docs/reproduction_report.md` (11), `results/full/` + `results/repair_size/` regeneration and environment hashes; Figures 2/3 binning-convention sensitivity (`src/osdefects/repair_size.py`, `scripts/run_repair_size.py`); Figure 4 gap exploration and 184-row evidence checklist (`src/osdefects/gap_analysis.py`, `scripts/run_gap_analysis.py`); 14-slide final deck and 17-assertion numerical audit; A/B review materials, hash-reference repairs, commit-message normalization and `v1.0` release. |
| **Zhong Junhan (1230037310)** | `ZHONGJUNHAN` | **11** (incl. 3 on 12-05) | `scripts/verify_reproduction.py` (4 revisions), `src/osdefects/runner.py`, `run_weekend_02.py`, `tests/test_rq1.py`/`test_weekend_02.py`, `SNAPSHOT.json`, `Makefile`, `docs/methods_appendix.md`; category-set sensitivity (`src/osdefects/category_policy.py`, `scripts/run_category_policy.py`) and patch-content audit; English personal report; 12-05: arbitration of 36 reviewed labels (`results/dec05/review_cells.csv`, `review_summary.json`), 561-comparison sensitivity analysis (`sensitivity_cells.csv`) and English replication report PDF. |
| **Zhong Yiheng (1240008428)** | `Asriel` | **9** | `reference/joint_distributions.json`, `scripts/analyze_joint_distributions.py`, `results/joint_distributions/` (multi-run tables, provenance, traceability); cross-OS similarity implementation (`scripts/cross_os_rank_correlation.py`, `scripts/analyze_cross_os_similarity.py`, `scripts/sample_size_sensitivity.py`, `reference/cross_os_similarity.json`, `results/cross_os_similarity/`). |
| **Gu Xuanze** | `cyj1240008431` | **1** | Uploaded `CS340_Final_Report.pdf` on 2026-12-06 (`779b070`). The commit message does not include a student ID or full name; the uploaded report itself credits him for the P1–P2 introduction. See §4.1. |

Reproduce the counts with: `git shortlog -sne main` and `git log main --author=<account> --name-only`.

---

## 2. Presentation (2026-12-01)

Evidence: `docs/weekly/2026-12-01.md` and the deck's first-slide assignment, which is retained verbatim.

| Member | Assigned slides | Actually presented |
|---|---|---|
| Guo Haoxuan | P7–P10 Critical Analysis & Limitations, Conclusion & Impact | P7–P10 **plus P3–P4 on behalf of Zhong Junhan** |
| Zhong Junhan | P3–P4 Methodology and RQ1 | **Absent (late, personal reason)** — covered by Guo Haoxuan |
| Zhong Yiheng | P5–P6 RQ2 and RQ3 | P5–P6 as assigned |
| Gu Xuanze | P1–P2 Introduction | P1–P2 as assigned |

The deck's first-page bylines were not altered after the session: presenting on someone's behalf is recorded separately from authorship of the implemented work. The three boundary points stated during the talk (0.38 as a compatible explanation; 8/9 vs 9/9 as different counting conventions; human label review still incomplete) are documented in the same note.

---

## 3. Final 14-slide deck (`presentations/OS_Defects_G15_Final_2026-11-27.pptx`)

| Member | Slides / role recorded on slide 1 |
|---|---|
| Guo Haoxuan | PPT Slides; Critical Analysis & Limitations and Conclusion & Impact (P7–P10) |
| Zhong Yiheng | PPT Slides; RQ2 and RQ3 (P5–P6) |
| Zhong Junhan | Methodology and RQ1 (P3–P4) |
| Gu Xuanze | Introduction (P1–P2) |

The deck contains 14 slides; its 17 numerical assertions were independently audited against repository evidence (`presentations/final_validation_2026-11-28.md`, 17/17). Slide authoring and slide presenting are tracked separately in §2–§3 and are not merged into a single credit.

---

## 4. Honest gaps and remediation

1. **Gu Xuanze's commit message lacks a student ID and full name.** The 12-06 upload (`779b070`, account `cyj1240008431`) is a genuine commit from his own account and the group's final report credits him for the introduction slides; however its message 'Add files via upload' does not meet the requirement that every commit message include the student ID and full name. This is disclosed rather than rewritten on his behalf. If the member makes a further substantive commit with a compliant message, the evidence becomes unambiguous; no commit has been fabricated for him.
2. **Reviewer B was a non-blind offline review** by Zhong Yiheng after discussion with Reviewer A. The 94.4% A/B agreement is explicitly **not** presented as evidence of two independent blind reviews; `results/review_evidence/consistency_AB_vs_paper.json` carries this caveat.
3. **11 label disagreements with the released authors' labels** were arbitrated on 12-05 (9 cells kept the reviewers' labels, 3 took the authors'); the overlay is a sensitivity analysis only and does not alter the published 561-comparison core results.
4. **Human-only tasks** recorded as boundaries rather than claims: author-method confirmation (questions prepared, unsent), 184-record per-patch verification (evidence checklist prepared), and an independent clean-machine re-run by a member.

---

## 5. Reproduction commands

```bash
git shortlog -sne main
git log main --author=HAOXUAN-stack --name-only --oneline
git log main --author=ZHONGJUNHAN --name-only --oneline
git log main --author=Asriel --name-only --oneline
git log main --author=Gu --oneline          # returns nothing — see §4.1
```

Related evidence: `docs/contributions/1230036051_Guo_Haoxuan_2026-11-28.md`, `docs/contributions/1230037310_Zhong_Junhan_Progress_Report_2026-11-22_EN.md`, `docs/contributions/Zhong_Junhan_Replication_Report_2026-12-05.html`, `docs/weekly/2026-12-01.md`, `presentations/final_validation_2026-11-28.md`.
