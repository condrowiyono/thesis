# Fresh blueprint for the proposal (Bab 1-3), 2026-11-03

The author decided to **start from zero**: Bab 1, Bab 2 and Bab 3 are written new, including the root-cause
analysis (Gambar 1.1) and the kerangka teoretis (Gambar 2.1). No paragraph, table or figure text of the old
chapters is reused. The old text is preserved in git (snapshot 77bec73) only as history; do not copy from it.
Facts may be re-used when they come from a source (data, interviews in the Lampiran, literature), but every
sentence is newly written.

Model: **Tawosi, Moussa and Sarro (2022)**, "On the Relationship Between Story Points and Development Effort
in Agile Open-Source Software" (ESEM; `tawosi2022`; full text
`references/md/candidates/slr-2026/Tawosi et al. - 2022 - …md`). Follow its logic, structure and wording as
closely as an Indonesian MTI Karya Akhir allows. The only element added beyond Tawosi is **mixed methods**
(confirmation interviews), plus the house-style parts every MTI Karya Akhir has (root-cause analysis,
kerangka teoretis with propositions, SLR, schedule).

## 1. What stays (decided; do not re-open)

- **The new SLR** of 2026-11-02/03 (`notes/slr-metode/`, results in `results.md`): 2021-2026, IS/SE only,
  Kitchenham & Charters (2007), five databases + Semantic Scholar, one snowballing round, 9 included
  studies, strand A empty. The old SLR (PS1-PS5, studi luar SLR) is gone entirely.
- **The pre-registered analysis** (`notes/rework/decision-rule-09.md`, commits c141614, 7fc305b) and
  notebook 09. The proposal describes the design only, never its results.
- **Mixed methods:** quantitative strand (PMP/Jira export, OKR projects) + confirmation interviews with four
  roles (Tech Lead, Senior Engineer, Project Manager, Product Manager), 23-29 Nov 2026, coded by hand by the
  author.
- **Settled terms:** "keselarasan estimasi--realisasi" (alignment, Tawosi's correlation), "bias estimasi"
  (estimation bias; Jørgensen 2023), "konsistensi estimasi" (new: Tawosi's consistency), "*effort* tambahan"
  (actual above the initial estimate = the under-estimation side of bias estimasi), orang-hari, "lintas
  situs", "komposisi tim lintas situs", "pengembangan perangkat lunak global", *effort estimation* italic,
  "keterkaitan" as the relation word (never pengaruh/memengaruhi/dampak). Retired: "kemunculan dan besaran",
  two-part/hurdle jargon, "arah selisih".
- The case stays anonymised as **XYZ**.

## 2. The study in Tawosi's terms

Tawosi asks: *what is the relationship between the estimate and the actual effort?* and examines three
properties of the estimate: **correlation** with actual effort (RQ2), **consistency** of the estimate scale
(RQ3: items with the same estimate should take similar effort; the median actual per estimate class should
follow the ideal trajectory), and, inside RQ3, the **direction of misestimation** (median actual above or
below the trajectory = under- or over-estimation).

This study asks the same about **OKR estimates in orang-hari** at XYZ, and adds one factor that Tawosi did not
have and that the SLR shows nobody has studied: **komposisi tim lintas situs** (a project whose Dev/QA members
sit at two or more sites vs one site).

Three properties of the estimate (kerangka):
1. **Keselarasan estimasi--realisasi** (Tawosi RQ2): Spearman ρ between estimate and actual per team;
   strength labels low/medium/strong (Tawosi; Ahmed 2026).
2. **Konsistensi estimasi** (Tawosi RQ3): within estimate-size classes, is the actual per class similar and
   ordered; described per class (median actual/estimate per class; pre-registered size-class check).
   **Described, not tested.**
3. **Bias estimasi** (Tawosi's direction of misestimation, measured as Jørgensen 2023 recommends):
   ln(actual/estimate), share with actual > estimate (= *effort* tambahan), median actual/estimate.

Propositions (kept, pre-registered):
- **P1 (keselarasan):** keselarasan estimasi--realisasi is lower in projects with komposisi tim lintas situs.
- **P2 (bias):** in projects with komposisi tim lintas situs, the estimate is more often and more strongly
  too low (more *effort* tambahan).
Konsistensi has no proposition; it is reported descriptively, like Tawosi's RQ3 (visual/median based).

## 3. Research questions (substance; exact Indonesian wording by penulis-naskah, Bab 1 owns it)

- **PP1:** How is komposisi tim lintas situs related to the keselarasan, konsistensi and bias of the initial
  OKR effort estimate relative to the actual effort, in global software development projects at XYZ?
  (Tawosi's central question plus the cross-site factor.) Answered by P1, P2 and the konsistensi description.
- **PP2:** How can these findings, together with a measure of the estimate--actual gap that fits the kind of
  estimate (Jørgensen 2022, 2023, 2025), serve as estimate--actual feedback to improve effort estimation in
  team capacity planning at XYZ? Answered with the quantitative findings interpreted through the
  confirmation interviews (the mixed-methods addition).

**Title (substance, penulis-naskah writes it):** Tawosi-like, naming the relation between the estimate and
the actual effort and the cross-site factor, e.g. "*Effort Estimation* pada Pengembangan Perangkat Lunak
Global: Keterkaitan Komposisi Tim Lintas Situs dengan Keselarasan, Konsistensi, dan Bias Estimasi (Studi
Kasus: Perusahaan Dompet Digital XYZ)". It must contain "Komposisi Tim Lintas Situs" and "Bias Estimasi" and
the relation word "Keterkaitan". English title in parallel.

## 4. Chapter structure

### Bab 1 Pendahuluan (Tawosi §1 Introduction + house style)
1.1 Latar Belakang, in Tawosi's order: (a) why effort estimation matters (planning, overrun; jorgensen2004,
jorgensen2007, flyvbjerg2022 if needed); (b) how estimates are made at XYZ (expert judgment by leads in
orang-hari, OKR estimate locked before task allocation, with a buffer per internal process documentation);
(c) evidence that estimates miss at project level (main sample: 1,536 projects, 17 teams, 2024Q3-2026Q2:
43,8% above, 4,3% equal, 51,9% below, median actual/estimate 0,929, aggregate only +2,2%); (d) GSD and
cross-site work as a likely factor (herbsleb2001, usman2018, background only); (e) the gap: the 2021-2026
SLR found no IS/SE study relating team distribution to the estimate--actual relation; the closest work
studies story points vs development time (tawosi2022, ahmed2026, pasuksmit2022); (f) the measurement issue
(jorgensen2022mmre, jorgensen2023, jorgensen2025); (g) aim of this study.
1.2 Rumusan Masalah with **a new root-cause analysis** (Gambar 1.1, `diagrams/analisis-akar-masalah.yaml`
rewritten from zero): core problem = the OKR effort estimate is not accurate at project level and nobody can
see it, because estimates are never compared with actuals (root cause, author 2026-10-28). Branches built
from the evidence: preliminary interviews in the Lampiran (N1 codes; read `lampiran.tex`), process
documentation facts already stated in the manuscript, and the data. A Tabel perumusan masalah (harapan,
kenyataan, masalah, dampak) as house style.
1.3 Pertanyaan Penelitian (PP1, PP2). 1.4 Tujuan (mirror PP1, PP2). 1.5 Manfaat (teoretis: first study of
the cross-site factor on estimate quality; applies Tawosi's framework to orang-hari estimates; practical:
feedback). 1.6 Ruang Lingkup. 1.7 Sistematika Penulisan.

### Bab 2 Tinjauan Pustaka (Tawosi §2 Background + §5 Related Work + SLR + kerangka)
2.1 Teori Terkait / Latar (Tawosi §2): effort estimation and expert judgment; units (orang-hari vs story
points; Tawosi §2.1); how actual effort is recorded in issue trackers (Tawosi §2.2, Jira workflow);
estimate types and fitting error/bias measures (jorgensen2022mmre, jorgensen2023, jorgensen2025); GSD and
cross-site coordination as background theory (herbsleb2001, cataldo2008, lamersdorf2010, nguyenduc2015,
britto2015, usman2018 …, only what the kerangka uses).
2.2 Metode Pemilihan Literatur (the new SLR: PICOC, review questions, databases, strings, criteria, QA,
screening with two AI agents and a human reviewer, blind human-agent kappa only for the calibration batch,
flow with the corrected counts from results.md, one snowballing round).
2.3 Penelitian Sebelumnya / Hasil SLR (Tawosi §5 style): summary table of the 9 studies; in-depth
subsections for Tawosi 2022, Pasuksmit 2022, Ahmed 2026 (mean QA ≥ 14; shortfall against 4-6 reported);
a subsection on measuring estimation error and bias (Jørgensen 2022, 2023, 2025); note the shared TAWOS
data; synthesis and gap (strand A empty).
2.4 Kerangka Teoretis: the three properties (keselarasan, konsistensi, bias), komposisi tim lintas situs as
the factor, P1 and P2 (written as `\bo{P1 (keselarasan).}` and `\bo{P2 (bias).}`), konsistensi described,
estimate size as rival explanation, candidate mechanisms (coordination across sites; re-estimation and
scope change; estimate as budget), Gambar 2.1 (`diagrams/kerangka-teoretis.yaml` rewritten from zero).
Literature only: no PMP, OKR, XYZ, assignee, orang-hari, interview codes or model/test jargon (gate rule);
"Jira" allowed on lines citing tawosi2022/pasuksmit2022/ahmed2026.

### Bab 3 Metodologi Penelitian (Tawosi §3 Empirical Study Design + mixed methods) — written after Bab 2
3.1 Desain (empirical study following Tawosi, plus confirmation interviews). 3.2 Pertanyaan penelitian and
propositions operationalised. 3.3 Metodologi (measures and tests exactly as `decision-rule-09.md`; Tawosi's
correlation statistics and strength labels; Ahmed's within-team Wilcoxon; Jørgensen & Grov's two-group
comparison; consistency by estimate class; the earlier regression only as a disclosed supplementary
check). 3.4 Dataset (Tawosi §3.3 style: PMP/Jira export, OKR projects, inclusion criteria I1-I10, main
sample, cross-site indicator). 3.5 Instrumen and confirmation interviews (new guide: estimate type,
revisions after the OKR plan, feedback practice). 3.6 Alur Penelitian (Gambar 3.1). 3.7 Ancaman terhadap
validitas (Tawosi §3.4 style: construct, internal, external, conclusion). 3.8 Etika. 3.9 Jadwal.

## 5. Evidence sources (facts only; write new sentences)

- Data numbers: `data/derived/` (main sample above); `notes/slr-metode/results.md` for SLR counts.
- Preliminary interviews: `karya-akhir/src/99-backMatter/lampiran.tex` (N1 codes) — the only interview source
  Bab 1 may quote.
- Literature: `karya-akhir/config/references.bib` (never write bibliographic data from memory; mark missing
  keys `\todo{rujukan: …}`); full texts in `references/md/classified/` and
  `references/md/candidates/slr-2026/`.
- Do not cite the EMSA key `jorgensen2022` (use `jorgensen2023`).
