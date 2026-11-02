# Rework context (shared by all planning agents, 2026-11-03)

Karya Akhir (MTI Fasilkom UI), manuscript in `karya-akhir/` (LaTeX, Indonesian). Case: digital-wallet
company anonymised as **XYZ**; teams in Indonesia, Singapore and Shenzhen; hybrid, non-Scrum process;
PMP/Jira export of OKR projects (estimate vs actual effort, orang-hari). Read `CLAUDE.md` for
conventions, terminology and the model rule (Indonesian prose is written later by the
`penulis-naskah` agent, not by planners).

## Decisions already taken by the author (do not re-open)

1. **New Bab 2 SLR** replaces the old one (PS1-PS5, studi luar SLR). Protocol and results:
   `notes/slr-metode/plan.md` (incl. "Decisions after full text"), `search-strings.md`,
   `screening-guide.md`, `fulltext-guide.md`, **`results.md`** (flow, counts, 9 included studies,
   findings by question). Years 2021-2026, IS/SE only, Kitchenham & Charters (2007), 5 databases +
   Semantic Scholar, one snowballing round.
2. **Result:** 9 included studies, all strand B (how the estimate-actual gap is measured and what it
   relates to). **Strand A (team distribution vs estimation error) is empty** = the research gap. In
   depth (mean QA ≥ 14, rule not lowered): Tawosi et al. 2022, Pasuksmit et al. 2022, Ahmed 2026.
   A dedicated synthesis subsection on measuring estimation error and bias: Jørgensen et al. 2022,
   Jørgensen 2023, Jørgensen 2025.
3. **Analysis follows the included literature, not the two-part model.** Drop "kemunculan dan
   besaran" and the two-part / hurdle framing (author wants to avoid it; Bab 2 must not contain model
   jargon such as dua-bagian, hurdle, klaster, AME). Main design follows **Tawosi et al. 2022 and
   Ahmed 2026**:
   - alignment = Spearman rank correlation between OKR estimate and actual effort, per team, separately
     for cross-site and single-site projects;
   - direction of misestimation = share of projects with actual > estimate and median actual/estimate,
     by group (the actual > estimate side is *effort tambahan*);
   - test = Wilcoxon signed-rank across teams that have both kinds of project (about 13 of 17),
     with effect sizes; report low power honestly;
   - size-class check (cross-site projects tend to be larger);
   - the earlier regression results (notebooks 06-08) become a disclosed supplementary robustness
     check, not the main analysis.
4. **Exactly two research questions (PP1, PP2)**, like other Karya Akhir. PP1: relation of cross-site
   team composition with the alignment between estimate and actual and the direction of the deviation.
   PP2: how those findings, together with appropriate measures of the estimate-actual gap from the
   literature (Jørgensen), can improve effort estimation practice / estimate-actual feedback in team
   capacity planning at XYZ. Two propositions: **P1 alignment** (lower in cross-site projects),
   **P2 direction** (more and stronger under-estimation in cross-site projects).
5. Terminology kept: "*effort* tambahan" (= actual above the initial estimate; the under-estimation
   direction), "lintas situs", "komposisi tim lintas situs", orang-hari, *effort estimation* italic,
   "pengembangan perangkat lunak global". Title constructs stay ('komposisi tim lintas situs',
   'effort tambahan'), so the title can stay unless a plan shows a real need.
6. **Root cause** (author, 2026-10-28): no estimate-actual feedback at XYZ; see memory note in
   `notes/` and Bab 1.
7. Bab 2 is literature only (no PMP, OKR, XYZ, assignee, interview codes, model/test jargon). Older
   GSD works (Herbsleb 2001, Britto 2015, Usman 2016/2018, Kula 2021-2023 …) may appear as
   background theory, not as SLR evidence.
8. Interviews (confirmation, 4 roles: Tech Lead, Senior Engineer, PM, Product Manager) are scheduled
   23-29 Nov 2026; the author transcribes and codes them by hand. The interview guide (Tabel 3.15,
   traceability workbook `notes/traceability/`) must trace to the new Bab 2 before 23 Nov. New probes
   needed: what kind of estimate the OKR estimate is (most likely / target / budget; decides the right
   bias measure per Jørgensen 2023) and how and when estimates are revised after the OKR plan
   (mechanism from Pasuksmit 2022 / Ahmed 2026).
9. Gates: `karya-akhir/gates/check_traceability.py` (Gate 1) and `check_consistency.py` (Gate 2),
   rules in `karya-akhir/gates/consistency.yaml`; diagrams from YAML in `karya-akhir/diagrams/`.
10. Sidang December 2026; proposal not yet submitted, so everything is editable.

## Open question (author, being answered in parallel)

Whether Bab 3 stays mixed methods (quantitative + confirmation interviews) or becomes quantitative
only. Plan for **mixed methods (current design)**, but mark every element that would change if the
author chooses quantitative only.

## Guiding principle (author, 2026-11-03): follow the included references as closely as possible

- Alignment: Spearman estimate vs actual per team, graded low/medium/strong (Tawosi et al. 2022).
- Within-team comparison cross-site vs single-site: Wilcoxon signed-rank across teams (Ahmed 2026).
- Bias: (actual - estimate)/estimate (Jørgensen 2023), compared between cross-site and single-site
  projects with a two-group test at project level (Jørgensen & Grov 2021); share under/over-estimated
  (Tawosi 2022).
- Terms follow the references: "bias estimasi" (estimation bias) replaces "arah selisih";
  "keselarasan/korelasi estimasi-realisasi" for alignment. "Jira" allowed in Bab 2 when describing
  the included studies.
- PP2 keeps "sebagai umpan balik" (alternative B).
- Mixed vs quantitative-only: still open (all 9 included studies are quantitative only).

- Title and PP1 (author, 2026-11-03, option A): PP1 drops "khususnya effort tambahan"; the title names
  keselarasan and bias estimasi instead of effort tambahan. Effort tambahan stays as a defined concept
  (actual above the initial estimate = under-estimation side of bias estimasi). Gate title_constructs:
  'komposisi tim lintas situs', 'bias estimasi'.
