# New Bab 2 SLR: plan v3 (2026-11-02)

## Decisions (author, 2026-11-02)

- **Full SLR** following Kitchenham & Charters (2007, `kitchenham2007`), five databases plus snowballing.
- **Bab 2 is rebuilt from scratch.** The current SLR (PICOC, string, PS1-PS5, studi luar SLR) is
  replaced. The proposal document has not been submitted yet, so everything is still editable.
- **P1 and P2 may change** after the papers are read. The Kerangka Teoretis is rebuilt from the evidence.
- **Years 2021-2026.** Older work (Herbsleb 2001, Jørgensen 2004, Britto 2015, Usman 2016/2018 …) can
  appear only as background theory, not as SLR evidence.
- **Domain: information systems and/or software engineering only.** No general project management,
  construction, health or other domains, even when they study cost overrun.
- **Bab 2 vocabulary.** Bab 2 stays literature-only, and model jargon ("two-part", "hurdle",
  "zero-inflated", "klaster", "AME" …) is avoided there as far as possible. It is also kept out of the
  printed search string. Method details live in Bab 3.
- **Screening by people, with agents as support:** the author plus a team-mate, or another agent where
  the team-mate is not available (details below).

## Purpose

1. Establish, from IS/SE empirical studies of 2021-2026, what is known about team distribution and
   estimation error/overrun, and why (mechanisms). This rebuilds the kerangka and P1/P2.
2. Learn how IS/SE studies measure the gap between estimate and actual and how they analyse it. This
   informs Bab 3. The exploratory search on 2026-11-02 found no IS/SE study with an explicit
   two-part/hurdle model on estimate vs actual. That claim of absence needs a documented search.

## Review questions

Strand A (substance, reported in Bab 2):
- **RQ-A1** What do empirical IS/SE studies report about the relationship between team distribution
  (multi-site, global, time zones, cross-team work) and effort estimation error or overrun?
- **RQ-A2** Which mechanisms (coordination, communication, requirements, hand-offs, knowledge) do they
  use to explain it?

Strand B (method, summarised in Bab 2 in plain terms, used in detail in Bab 3):
- **RQ-B1** How do IS/SE studies measure the deviation between estimated and actual effort
  (overrun yes/no, absolute, ratio, relative error, bias measures)?
- **RQ-B2** Which statistical analyses do they use to relate that deviation to explanatory factors?

## PICOC

| Element | Definition |
|---|---|
| Population | Software development or IS projects, tasks or issues for which an effort/cost estimate and an actual are recorded |
| Intervention | A: team distribution and cross-site/cross-team composition. B: measuring and analysing the estimate-actual deviation |
| Comparison | A: co-located vs distributed (optional). B: alternative measures or analyses (optional) |
| Outcome | Estimation error, bias or overrun (occurrence and size); explanatory factors and mechanisms |
| Context | IS/SE, industrial or open-source, any process (agile, hybrid, plan-driven), 2021-2026 |

## Search

Five databases: ACM DL, AIS eLibrary, IEEE Xplore, ScienceDirect, Scopus. Exact per-database strings
in `search-strings.md`. Title, abstract and keywords; 2021-2026; English; journal and conference papers.
The author runs the searches and exports RIS/BibTeX with abstracts.

Two strings, one per strand, each = estimation concept AND domain AND (distribution | analysis).
Model-specific jargon is left out of the string on purpose: "regression" already retrieves papers on
logistic, hurdle or zero-inflated regression. Strand B also carries measurement terms ("error
measure", "bias measure", correlation) so papers on how to measure estimation error are found.

**Quasi-gold standard** (string must retrieve these; if not, revise and record the revision):
strand A Khan et al. 2021 (IEEE Access), Iqbal 2022 (EASE); strand B Jørgensen 2022 (IST),
Jørgensen 2023 (IST), Jørgensen 2025 (WSESE), Tawosi et al. 2022 (ESEM). Dropped after the pilot:
Delise 2023 (IJPM, project management, outside IS/SE) and Rosa et al. 2022 (prediction models, E2).

Snowballing: one backward + forward round from the included set (seeds and counts recorded).

## Selection

Inclusion (all):
- I1 Peer-reviewed primary study, journal or conference, English, 2021-2026.
- I2 IS or SE domain: the study is about software development or information systems work and is
  published in an IS or SE venue (or a computing venue with an IS/SE track).
- I3 A: reports estimation error/overrun in relation to team distribution or cross-team work; or
  B: data with both estimated and actual effort, and a measurement or statistical analysis of the gap.

Exclusion (any):
- E1 Full text not obtainable after reasonable effort.
- E2 Pure prediction benchmark of estimation techniques (e.g. ML estimators compared by MMRE) with no
  analysis of what explains the deviation.
- E3 Outside IS/SE (construction, energy, health, general project management).
- E4 Grey literature (theses, preprints): background only.
- E5 Secondary studies (SLRs, mapping studies): not primary evidence; used as snowballing seeds and in
  the discussion. This avoids a repeat of the old PS2 Kasastra exception.

## Screening

Kitchenham asks for two independent reviewers and a documented way of resolving disagreements.

Reviewers (author decision, 2026-11-02):

- **Reviewer 1 (R1):** an AI agent on the Fable model (claude-fable), given only the screening guide and
  the record. It never sees the other reviewers' decisions.
- **Reviewer 2 (R2):** a human team-mate, screening blind. R2 is the human reviewer the procedure rests
  on: every record is screened by at least one human.
- **Assistant screener (AI):** a second AI agent on Sonnet (claude-sonnet), screening every record
  independently. A cross-check, not a deciding reviewer.
- **The author** does not screen first-pass. The author settles every R1-R2 disagreement, takes a second
  look at any record where the assistant screener disagrees with both, and confirms every final inclusion.
- **Disagreements** between R1 and R2 are settled by the author, with the reason logged.
- **Agreement:** Cohen's kappa R1-R2 (agent vs human, the headline figure), R2-AI and R1-AI, reported at
  title/abstract and full-text stages. If R1-R2 kappa is below about 0.6 after the calibration batch,
  the criteria are clarified (guide version bumped) before the rest is screened.
- **Calibration:** all reviewers first screen the same pilot batch of ~50 records and discuss.
- **Full text:** same design on converted Markdown; reasons cite pages. The author confirms every
  final inclusion.
- **Audit trail:** one sheet logs every decision, reviewer, date, criterion and, for agents, the prompt
  version and model id.

Disclosure: `\tujuanai` in `config/settings.tex` gains "membantu penyaringan dan ekstraksi data
literatur", and the method section describes the procedure and the kappa values. Interview analysis stays
manual (separate author decision).

## Quality assessment

Ten items, scored 0/1/2, max 20. Keep the old QA1-QA6 and QA9 and replace the GSD-only items with:
- QA7' Is the deviation measure (or overrun) defined, with its formula or rule?
- QA8' Is the distribution context described (sites, time zones, team set-up) (A), or are the analysis
  assumptions addressed (B)?
- QA10' Are effect sizes reported with their uncertainty, not only p-values?

Two reviewers score independently; differences above 2 points are discussed.

## Data extraction

Study id, year, venue, database, strand, data source (tracker/repository/survey/interviews), unit
(task/issue/project), N, process type, distribution measure (A), deviation measure and formula (B),
share of items at or under estimate if reported, analysis method, explanatory factors, key effect and
direction, mechanism claimed (A), QA score, page references.

## New Bab 2 outline (to confirm after the results are in)

1. Teori Terkait: effort estimation and estimation error; distributed/global development and
   coordination; only what the new kerangka needs.
2. Metode Pemilihan Literatur: protocol, screening procedure and agreement, flow and counts.
3. Hasil SLR: strand A (distribution and estimation error, mechanisms); strand B in plain terms (how
   studies measure and relate the deviation to factors).
4. Sintesis and research gap.
5. Kerangka Teoretis rebuilt from strand A, with new or revised propositions.

## Consequences outside Bab 2

- Bab 1: research gap, rumusan masalah and, if the propositions change, the RQ and Tujuan.
- Bab 3: SLR stage in Alur Penelitian (Gambar 3.1 YAML); model justification from strand B;
  operationalisation follows the new propositions.
- Gates: `consistency.yaml` entries tied to PS1-PS5 retire; the `bab2-literatur-metode` rule stays
  strict, as decided.
- Gambar 2.1 kerangka regenerated from YAML.
- Interview guide traceability (Tabel 3.15) re-traced to the new sources before the interviews.
- Bibliography: old entries stay only if still cited.

## Honesty about the analysis already run

Notebooks 01-08 have been run and Bab 4 figures exist for the current P1/P2. If the propositions or the
model change after the SLR:
- the new specification is derived from the new kerangka and written down before it is estimated;
- the manuscript states that a preliminary analysis under the earlier propositions existed and how the
  specification changed (in line with the pre-analysis framing decided on 2026-10-27);
- results of the earlier specification are not dropped quietly; at minimum they are kept in the
  notebooks and can be reported as a robustness check.

## Timeline

| Dates | Step |
|---|---|
| 3-4 Nov | Pilot the strings against the quasi-gold standard; fix syntax per database |
| 4-6 Nov | Author runs the searches and exports; Claude deduplicates and builds the sheet |
| 6-7 Nov | Calibration batch (~50 records), kappa, clarify criteria |
| 7-9 Nov | Title/abstract screening (author, team-mate or agent, assistant screener) |
| 9-13 Nov | Full texts via UI, full-text screening, QA, extraction |
| 13-15 Nov | Snowballing, synthesis |
| 16-22 Nov | New kerangka and propositions, Bab 2 prose (penulis-naskah), Bab 1/3 knock-ons, gates, interview-guide traceability |

Interviews start 23 Nov, so the interview guide has to be re-traced by 22 Nov.

## Leads from the exploratory search (must be re-found by the formal search; not cited yet)

Jørgensen 2025 WSESE 10.1109/wsese66602.2025.00007; Jørgensen 2023 IST 10.1016/j.infsof.2023.107157;
Jørgensen 2022 IST 10.1016/j.infsof.2021.106784; Rosa et al. 2022 TSE 10.1109/tse.2021.3080666;
Tawosi et al. 2022 ESEM 10.1145/3544902.3546238; Iqbal 2022 EASE 10.1145/3530019.3531331;
Khan et al. 2021 IEEE Access. Grey/background: Pluutus 2026 (Leiden BSc thesis).

## Decisions after full text (author, 2026-11-03)

- Final included set: 9 studies, all strand B (database search 7, snowballing round 1 2). Strand A: none.
- In-depth subset by the pre-declared rule (mean QA ≥ 14, unchanged): Tawosi et al. 2022 (18.0),
  Pasuksmit et al. 2022 (17.5), Ahmed 2026 (15.0). Shortfall against the 4-6 target is reported.
- The threshold is **not** lowered. Instead, the synthesis gets a dedicated subsection on how
  estimation error and bias should be measured, built on Jørgensen et al. 2022 (13.7), Jørgensen 2023
  (13.3) and Jørgensen 2025 (13.0); it feeds the deviation-measure choice in Bab 3.
- Excluded by author adjudication: Ghatak & Mahanty 2025, Khan et al. 2021, Ersoy et al. 2024 (2-1
  splits), Kula et al. 2023 (R1 include vs AI E2).
- Snowballing stopped after one round (author, 2026-11-03). Reported as one backward + forward round
  from 12 seeds; 8 new secondary studies found in round 1 were not used as seeds for a second round.
- Kerangka (author, 2026-11-03): keep exactly two research questions (PP1, PP2) as in Bab 1; no
  third proposition. P1 wording unchanged (grounded in coordination theory; SLR shows it untested in
  2021-2026). P2 restated as size relative to the initial estimate, (actual - estimate)/estimate
  (Jørgensen 2023), same model. Strand B findings enter as candidate mechanisms (re-estimation and
  scope change; estimate size; estimate as budget), explored descriptively (OKR estimate vs Jira dev
  estimate) and in interviews, not tested. The Jørgensen measurement subsection feeds PP2.
