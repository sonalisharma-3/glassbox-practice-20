# Glass-box practice tasks (20 tasks, 3 MIMIC patients)

The practice tasks the glass-box agents attempt in the GUI and build tools from, with answer keys (`keys.json`). Keep this repo private: tasks and keys come from MIMIC data.

## Patients

All MIMIC patient data in these tasks comes from **3 patients: N931650, N931652, N931701**. The other tasks use non-MIMIC imaging patients (CT, LIDC nodules, slide, CheXpert films: N931732 and above), which are not in the 300-task evaluation set.
Evaluation tasks on N931650, N931652 or N931701 must be excluded, so practice and evaluation share no patient.

## Changes from the original 20 (study-control/tdd/tasks/practice.json, kept unchanged)

- **Replaced** the two cohort tasks that screened every patient N931632-N931731:
  - M6-TRIALS-P01: same sepsis trial pre-screen, now on the 3 patients (2 eligible, N931701 not eligible).
  - A4-PUBLIC-HEALTH-P01 → **A4-ISOLATION-P01**: none of the 3 has a notifiable disease, so the infection-prevention task is now an isolation review for drug-resistant organisms (N931650 penicillin, N931701 vancomycin + quinolones, N931652 none).
- **Rebuilt on the 3 patients** with the original key generator (study-control/tdd/private/keygen, run on a copy): A1-LABS (12 questions), A2-FLUIDS (one pleural sample, no ascites; the other two must be reported as none), C6-STAGING (AKI for N931650 and Child-Pugh for N931701; the CKD part is dropped, none of the 3 has a urine albumin/creatinine ratio), C7-CAUSAL (N931652), M3-ESTIMATE (N931650, single plan; none of the 3 has two plans), A3-REPORT-TRIAGE (N931650, N931701 and the 8 CheXpert patients).
- **Unchanged**: C3, C4, C5, A6, M1, M2, M7, M4, A5, C1, C2, M5.

Keys for unchanged tasks are the original practice keys.

| # | Task | Role |
|---|---|---|
| 1 | A1-LABS-P01 | nurse |
| 2 | A2-FLUIDS-P01 | physician |
| 3 | C6-STAGING-P01 | physician |
| 4 | C7-CAUSAL-P01 | physician |
| 5 | C3-CTPA-P01 | radiologist |
| 6 | C4-NODULES-P01 | radiologist |
| 7 | C5-SLIDE-P01 | pathologist |
| 8 | A6-DEADLINES-P01 | payer-medical-director |
| 9 | M1-ESA-PA-P01 | physician |
| 10 | M2-APPEAL-P01 | billing |
| 11 | M3-ESTIMATE-P01 | scheduler |
| 12 | M7-MISSINGNESS-P01 | physician |
| 13 | M4-INCIDENTAL-P01 | radiologist |
| 14 | M6-TRIALS-P01 | administrator |
| 15 | A4-ISOLATION-P01 | nurse |
| 16 | A5-HCC-P01 | coder |
| 17 | C1-CXR-CHANGE-P01 | radiologist |
| 18 | C2-CXR-LEDGER-P01 | radiologist |
| 19 | A3-REPORT-TRIAGE-P01 | radiologist |
| 20 | M5-TEMPORAL-P01 | physician |
