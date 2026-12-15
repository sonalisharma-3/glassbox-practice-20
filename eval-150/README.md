# Evaluation set: 150 tasks

Drawn from the 300 tasks in sonalisharma-3/mimic-cua-workflows (`tasks.json`, `keys.json`).

- **No patient overlap with the practice set:** every task that mentions N931650, N931652 or N931701 (anywhere in prompt, setup or key) was removed first (280 of 300 remained).
- **50 reasoning, 50 multistep, 50 admin**, each split across task families in proportion to the remaining pool (seed 150).
- 67 patients. Practice tasks use only N931650, N931652, N931701 from MIMIC, plus non-MIMIC imaging patients (N931732+), none of which appear here.
- Each task's `setup` hides its answer on the run's branch (time cap, ECG read stripped): run with `setup_branch.py` and grade with `grader.py` / `v3_grader.py` from mimic-cua-workflows.
- Keep private: tasks and keys come from MIMIC data.

| Category | Family | Tasks |
|---|---|---|
| ADMIN | A5-HCC | 3 |
| ADMIN | BENEFITS | 6 |
| ADMIN | ENCOUNTERS | 10 |
| ADMIN | M2-APPEAL | 2 |
| ADMIN | M3-ESTIMATE | 4 |
| ADMIN | PA-NEED | 13 |
| ADMIN | PA-SUBMIT | 6 |
| ADMIN | UR | 6 |
| MULTISTEP | CT-PA | 8 |
| MULTISTEP | CXR-REPORT | 15 |
| MULTISTEP | ECG-INTERP | 9 |
| MULTISTEP | ETT | 3 |
| MULTISTEP | K-REPLETE | 5 |
| MULTISTEP | M1-ESA-PA | 2 |
| MULTISTEP | PTX-CALL | 5 |
| MULTISTEP | TRANSFUSE | 3 |
| REASONING | A2-FLUIDS | 2 |
| REASONING | AKI-KDIGO | 4 |
| REASONING | ANEMIA-IRON | 3 |
| REASONING | ANTICOAG-INR | 2 |
| REASONING | C6-STAGING | 4 |
| REASONING | C7-CAUSAL | 3 |
| REASONING | CXR-IMGCOMPARE | 2 |
| REASONING | CXR-READ | 8 |
| REASONING | ECG-NEWAF | 5 |
| REASONING | ECG-READ | 6 |
| REASONING | EDEMA-DIURESIS | 3 |
| REASONING | LACTATE-REPEAT | 3 |
| REASONING | PNA-ABX | 2 |
| REASONING | TREND3 | 3 |

**SUPERSEDED (2026-12-15):** this eval set has no checkpoints. The evaluation set is now glassbox-v7/private/eval-150 (150 tasks with 1-4 checkpoints from sonalisharma-3/tasks).
