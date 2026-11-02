# Screening guide (same text for every reviewer, human or agent)

You decide, for one record at a time, whether it goes on to the next stage. Work only from what the
record shows (title, abstract, keywords, venue, year; at full text, the paper). Do not look at other
reviewers' decisions.

For each record fill in:
- **decision**: `include`, `exclude` or `unsure`
- **code**: the criterion that decided it. For include, give `I3-A` or `I3-B`. For exclude, give the
  first criterion that fails, from the list below.
- **reason**: one line. At full text, cite the page.

When in doubt at title/abstract, choose `unsure`. It counts as include and the full text decides.
Exclude only when a criterion clearly applies.

## Criteria

Include only if **all** hold:
- **I1** Peer-reviewed primary study in a journal or conference, English, published 2021-2026.
- **I2** IS or SE domain: about software development or information-systems work, in an IS, SE or
  computing venue.
- **I3** One of:
  - **A** reports estimation error, bias or overrun (effort, cost or schedule) in relation to team
    distribution: multi-site, global/offshore, time zones, distributed or virtual teams, cross-team work;
  - **B** uses data with both estimated and actual effort (or cost/duration) and measures the gap or
    analyses statistically what it relates to; or evaluates how such gaps should be measured.

Code for an exclusion, in this order (use the first that applies):
- **I1** not a peer-reviewed journal/conference paper, not English, or outside 2021-2026.
- **E3** outside IS/SE altogether (construction, power systems, health, physics, general project
  management without software/IS projects).
- **I3** an IS/SE paper that is not about estimation error/overrun in either strand sense
  (requirements classification, program execution cost, an app, a statistics method, defect
  prediction). New in v2: before v2 reviewers used E3 or I2 for these.
- **E2, E4, E5** as below.

Exclude if **any** holds:
- **E1** Full text not obtainable (full-text stage only).
- **E2** Prediction benchmark: proposes or compares estimation techniques (ML, COCOMO variants,
  analogy, deep learning) judged only by prediction accuracy (MMRE, MAE, Pred(25) …), with no analysis
  of what explains the estimate-actual gap. *Tip:* "we propose a model that improves accuracy on the
  ISBSG/NASA/Desharnais dataset" is E2. "We study why estimates deviate / which factors relate to
  overrun" is not.
- **E3** Outside IS/SE: construction, infrastructure, energy, health, general project management with
  no software or IS projects.
- **E4** Grey literature: theses, preprints, technical reports, white papers.
- **E5** Secondary study: SLR, mapping study, tertiary review. Mark it E5 even if relevant; it becomes a
  snowballing seed.

## Edge cases

| Situation | Decision |
|---|---|
| GSD paper about estimation *practice* (survey of techniques used), no error/overrun data | `unsure` at title/abstract; at full text include as A only if it reports error/overrun findings |
| Agile/Scrum study of story points vs actual time | B, include |
| Cost drivers for GSD proposed from interviews or surveys, linked to estimation accuracy | A, include |
| Defect prediction, test effort with no estimate-vs-actual | exclude I3 if not estimation, else E2 |
| A model trained on estimates and actuals but evaluated only as a predictor | E2, unless the abstract says it analyses why estimates deviate; then `unsure` |
| Predicted vs actual completion time (pull requests, tasks) used for an intervention | `unsure` (I3-B in doubt) |
| Software project success/failure in general, overrun only one of many outcomes | `unsure`; include if overrun is analysed separately |
| Conference keynote, extended abstract under 4 pages, workshop summary | exclude E4 |
| Same study published twice (conference then journal) | include both now; note it; the journal version is kept at full text |

## Agent-specific rules

- Return one line per record: `id,decision,code,reason`, CSV-quoted.
- No outside knowledge of the paper beyond the record. Do not look the paper up.
- Record the model id and the version of this guide in the file header.

Guide version: 2 (2026-11-02). v2 adds code I3 for in-domain but off-topic papers and the code order;
the two new edge-case rows come from the calibration disagreements (Kiran 2024, Maddila 2023).
Calibration (v1, 50 records): kappa R1-R2 0.88, R2-AI 0.73, R1-AI 0.85.
