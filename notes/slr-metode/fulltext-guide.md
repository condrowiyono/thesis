# Full-text guide (stage 2: inclusion, quality, extraction)

Version 1, 2026-11-02. Same reviewers as stage 1: R1 (Fable agent), AI (Sonnet agent), R2 (human
team-mate). Work from the converted Markdown in `references/md/candidates/slr-2026/` (or
`references/md/classified/` for Khan 2021 and Ersoy 2024). Every judgement cites a page or section.
Do not look at other reviewers' sheets.

## Step 1: final inclusion

Apply the criteria of `screening-guide.md` (v2) to the **full text**: I1, I2, I3 (A or B) must hold; none
of E2-E5 may apply. Decide `include` or `exclude` (no `unsure` at this stage) with the code and a reason
citing pages.

Full-text-specific checks:
- **I1** peer-reviewed venue and a primary study with its own data (not a review, not a thesis plan).
- **I3-A** the paper reports a *finding* about estimation error, bias or overrun in relation to team
  distribution (multi-site, offshore, time zones, distributed/virtual teams, cross-team work).
  Estimation *practice* alone, or cost drivers without any link to accuracy or overrun, fails.
- **I3-B** the paper uses estimated *and* actual values (effort, cost or duration) and measures the
  gap or analyses what it relates to, or evaluates how such gaps should be measured. A predictor
  judged only by prediction accuracy fails (E2).

## Step 2: quality assessment (included papers only)

Ten items, each 2 (clearly met, with evidence), 1 (partly), 0 (not met or unclear). Maximum 20.

| Item | Question | Dimension |
|---|---|---|
| QA1 | Are the conclusions consistent with the reported results (no over-claiming)? | Internal validity |
| QA2 | Is the study reproducible enough (instrument, items, model parameters, code or data)? | Reproducibility |
| QA3 | Are results reported in a way that supports synthesis (metrics, effect direction, themes with evidence)? | Reporting |
| QA4 | Is the sample appropriate (size, selection, unit of analysis) and justified? | Sample |
| QA5 | Are threats to validity discussed (construct, internal, external, reliability) with mitigation? | Validity |
| QA6 | Are the data source and analysis method transparent (sampling, collection, coding/statistics)? | Method transparency |
| QA7 | Is the deviation measure (error, bias, overrun) defined, with its formula or rule? | Measurement |
| QA8 | Strand A: is the distribution context described (sites, time zones, team set-up)? Strand B: are the analysis assumptions addressed (skew, zeros, clustering, outliers)? | Context / assumptions |
| QA9 | Are the aims or research questions clear and aligned with the method? | Alignment |
| QA10 | Are effect sizes reported with their uncertainty (intervals, standard errors), not only p-values? | Effect reporting |

Items QA1-QA6 and QA9 are carried over from the earlier Bab 2 checklist; QA7, QA8 and QA10 replace
its GSD-only items (plan.md).

## Step 3: data extraction (included papers only)

| Field | Content |
|---|---|
| strand | A, B or A+B |
| context | country/company/open-source, industry, process (agile, hybrid, plan-driven) |
| data_source | tracker/repository, project database, survey, interviews, experiment |
| unit | task, issue, user story, project, programme |
| n | number of units (and of teams/companies if clustered) |
| distribution | how team distribution is defined or measured (strand A) |
| deviation_measure | name and formula of the error/bias/overrun measure, with sign convention |
| share_over | share of units over estimate, if reported |
| analysis | statistical method (descriptive, correlation, regression type, mixed model, SEM …) |
| factors | explanatory factors tested |
| key_finding | main result, with direction and size |
| mechanism | mechanism offered for the result (strand A) |
| limitations | as stated by the authors |
| pages | page references for the fields above |

## Selection of studies described in depth (pre-declared, 2026-11-02)

Written before any full-text decision. All included studies go into one summary table in Bab 2. From
them, **4 to 6** are described in depth (Penelitian Sebelumnya), chosen by this rule:
1. QA score of at least 14 of 20 (the mean of the reviewers' scores after adjudication).
2. At least two studies from strand A and two from strand B, where available.
3. Then highest QA score first; ties go to industrial data over student or open-source data, then to
   the more recent study.
4. At most six.

If fewer than four studies reach QA 14, all that do are described in depth, and the shortfall is
reported. The number of included studies is not tuned to reach 4-6: the criteria above decide inclusion,
and the rule only selects the in-depth subset.

## Output per reviewer

One CSV per reviewer: `id, decision, code, reason, QA1 … QA10, qa_total, ` followed by the extraction
fields (empty for excluded papers). Header comment lines give reviewer, model (or "human"), guide
version and date.
