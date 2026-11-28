# SLR results (final, 2026-11-03)

Input for the new Bab 2. Every number below comes from `counts.md`, `screening.xlsx`
(sheets `ta`, `ft`) and `snowball/`. Protocol: `plan.md`, `search-strings.md`, `screening-guide.md`
(v2), `fulltext-guide.md` (v1).

## Flow (PRISMA-style)

### Identification: database search

| Database | Exported | Removed by title/abstract/keyword check | Outside 2021-2026 | Kept |
|---|---|---|---|---|
| Scopus | 559 | 8 | 0 | 551 |
| IEEE Xplore | 765 | 606 | 0 | 159 |
| Semantic Scholar (6th source) | 482 | 61 | 0 | 420 |
| ScienceDirect | 343 | 282 | 9 | 52 |
| ACM DL | 82 | 12 | 61 | 9 |
| AIS eLibrary | 3,424 | 3,421 | 1 | 2 |
| **Total** | **5,655** | **4,390** | **71** | **1,193** |

One further record (Semantic Scholar) had no title and was dropped. Duplicates removed: 474.
**Unique records screened: 719.** (Corrected 2026-11-03: earlier counts treated a record matching both
strand strings as two records before deduplication, giving 73 outside the years and 526 duplicates;
the 719 was unaffected.)

### Screening: title and abstract

- Calibration batch: 50 records, 3 reviewers (R1 Fable, R2 human, AI Sonnet), guide v1. Kappa R1-R2
  0.88, R2-AI 0.73, R1-AI 0.85. 5 to full text (2 by author adjudication).
- Remaining 669 records: R1 and AI, guide v2. Agreement 0.98, kappa 0.78. 38 flagged by at least one
  agent. R2 checked those 38 plus a random 20% (126) of the 631 agreed exclusions; 0 of 126 were
  sent on (95% upper bound of the miss rate about 2.4%). R2 worked on a sheet pre-filled by an
  agent; see `blind/ta_subset_R2_provenance.md`. 7 split records adjudicated by the author.
- **Excluded: 687. To full text: 32.**

### Eligibility: full text

- Not obtainable (E1): 7 (Kiran Kumar 2024, Ahmed 2025, Sandeep 2022, Schürhoff 2023, Saito 2024,
  Zhang 2026, Roy 2022).
- Duplicate version: 1 (Jørgensen 2022 EMSA, conference version of Jørgensen 2023 IST).
- **Assessed: 24.** Agreement R1-AI 0.88 (kappa 0.73); R1-R2 1.00 and AI-R2 0.90 on 22 papers
  (R2 provenance of the 22-paper sheet pending confirmation, see `blind/ft_R2.csv`).
- Excluded 17: I3 10, E2 5, E3 1, E5 1. Three 2-1 splits (Ghatak & Mahanty 2025, Khan et al. 2021,
  Ersoy et al. 2024) confirmed excluded by the author.
- **Included from the database search: 7.**

### Snowballing (one round, backward + forward, 12 seeds)

- Seeds: the 7 included studies + 5 secondary studies on GSD estimation (Iqbal 2022, Souidi 2024,
  Souidi 2025, Ahmed 2023, Mehmood 2021). Backward via Crossref reference lists (and the Markdown
  reference sections of Ahmed 2026 and Alghamdi 2025); forward via Semantic Scholar citations.
  Backward not possible for Ahmed 2023 and Mehmood 2021 (no reference list, no full text).
- 248 references + 34 citing papers; 74 in 2021-2026; 15 already screened; **51 new records**.
- Title/abstract (R1 + AI, kappa 0.81): 40 excluded, 11 to full text (R2 sheet pending).
- Full text: 1 E1 (Tomura & Dam 2024), 10 assessed, 8 excluded, **2 included**. Kula et al. 2023
  (R1 include vs AI E2) excluded by the author.
- Snowballing stopped after one round (author decision).

### Included: **9 studies**, all strand B. Strand A: 0.

## Included studies

| # | Study | Venue | Source | Data | Mean QA (/20) | Role |
|---|---|---|---|---|---|---|
| 1 | Tawosi, Moussa & Sarro 2022 | ESEM | database | 37,440 Jira issues, 37 OSS projects | 18.0 | in depth |
| 2 | Pasuksmit, Thongtanunam & Karunasekera 2022 | Empirical Software Engineering | snowballing | 19,349 work items, 7 OSS Jira projects | 17.5 | in depth |
| 3 | Ahmed 2026 | FAIA (IOS Press) | database | 30,639 Jira issues, 31 OSS projects | 15.0 | in depth |
| 4 | Jørgensen, Halkjelsvik & Liestøl 2022 | Information and Software Technology | database | 20 developers × 5 tasks (illustration) | 13.7 | measurement subsection |
| 5 | Jørgensen 2023 | Information and Software Technology | database | analytical, no data | 13.3 | measurement subsection |
| 6 | Jørgensen 2025 | WSESE (ICSE workshop) | database | re-used data sets, simulation | 13.0 | measurement subsection |
| 7 | Jørgensen & Grov 2021 | Information and Software Technology | snowballing | field experiment, 16 outsourced projects | 11.0* | summary table |
| 8 | Sami & Afzal Malik 2025 | ICETECC (IEEE) | database | 10 teams × 20 projects, Planning Poker | 10.0 | summary table |
| 9 | Alghamdi 2025 | Int. J. Applied Mathematics | database | 4 hospital-IT projects | 6.0 | summary table |

\* Snowballing scores are from R1 and AI only until the R2 sheet `ft_sb_R2.xlsx` returns.

Mean QA = mean of the reviewers' totals. In-depth rule (pre-declared in `fulltext-guide.md`): mean QA
≥ 14, at least two per strand where available, at most six. Three studies meet it; the shortfall
against 4-6 is reported, the threshold is not lowered (author, 2026-11-03).

## Findings by question (for the synthesis)

**RQ-A (team distribution and estimation error).** No included study. The GSD papers reached at full
text rank cost drivers by perceived importance (Khan et al. 2021), propose models judged by MRE (Khan
et al. 2021b), simulate outcomes (Ghatak & Mahanty 2025) or review literature (Iqbal 2022). None
measures how team distribution relates to the observed estimate-actual gap. This is the research gap.

**RQ-B1 (how the deviation is measured).**
- Story-point studies relate estimates to actual time by rank correlation, not by a per-item error
  measure (Tawosi 2022; Ahmed 2026); Pasuksmit 2022 also compares changed and unchanged estimates.
- MMRE is proper only for most-likely (mode) estimates and rewards under-estimation (Jørgensen 2022).
- The common bias measure mean (actual - estimate)/actual shows a bias towards over-estimation even for
  perfect estimates of the mean (of size Var(actual)/mean², Jørgensen 2023, §3.1), so systematic
  under-estimators can look unbiased; use (actual - estimate)/estimate or (actual - estimate) for mean
  estimates and median measures for median estimates (Jørgensen 2023). Corrected 2026-11-03 (an earlier
  version said "signals overrun").
- Observed error mixes skill, inherent uncertainty, scope dynamics, measure mismatch, selection bias
  and measurement error of actuals (Jørgensen 2025).
- Bias defined as (actual - estimated)/actual in Jørgensen & Grov 2021.

**RQ-B2 (what the deviation relates to).**
- Re-estimation and issue type (Ahmed 2026); scope change behind re-estimation (Pasuksmit 2022);
  estimate size, with under-estimation of larger items in 21 of 32 projects (Tawosi 2022).
- Contract type: hourly contracts nearly unbiased vs 71% over-estimation for fixed price (Jørgensen &
  Grov 2021, n = 16, p = 0.07).
- Team experience and homogeneity (Sami & Afzal Malik 2025, visual evidence only).
- Management and resource shortages behind delays (Alghamdi 2025, 4 projects).
- Statistical analysis is mostly descriptive or correlational; mixed models appear only in Pasuksmit
  2022; effect sizes with uncertainty are rare (QA10 mostly 0 or 1).

## Outside the SLR, useful for Bab 3

- Kula et al. 2023 (ESEC/FSE, ING): planned-vs-actual BRE for delivery delay, 42% zeros, delay
  patterns vs dependencies and workload. Excluded at full text (E2), citable as method background.
- Jørgensen, Welde & Halkjelsvik 2023 (IEEE TEM): guidelines matching estimate type and error measure.
  Excluded (E3, mostly non-IS projects), citable for the deviation measure.

## Synthesis threshold (author decision, 2026-11-28)

After the 2026-11-27 supervisor review the author asked for a shorter Bab 2 (5-6 studies). Snowballing is kept
(removing it would drop Pasuksmit 2022, QA 17.5, in-depth study and source of mechanism 2 / K6). The nine
included studies are still reported as passing full-text screening; only the six with mean QA >= 12 (60% of
20) are synthesised in Bab 2: Tawosi 2022, Pasuksmit 2022, Ahmed 2026, Jørgensen 2022, 2023, 2025. Jørgensen &
Grov 2021 (11.0), Sami 2025 (10.0) and Alghamdi 2025 (6.0) are listed in a lampiran only. The >= 12 threshold
was set after QA scoring, not in `plan.md`; the manuscript states the rule without claiming it was pre-declared.
The pre-declared in-depth rule (QA >= 14) is unchanged.
