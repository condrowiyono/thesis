# Plan: rework of Bab 2 (Tinjauan Pustaka), 2026-11-03

Planning note only. No `.tex`, `.yaml` or `.bib` file has been edited. Indonesian prose is written later
by `penulis-naskah` (Fable, `naskah-id`). Indonesian strings below are **draft labels** for that agent,
not final text. Binding decisions: `notes/rework/context.md`. Facts: `notes/slr-metode/results.md`,
the R1/AI extraction CSVs in `notes/slr-metode/blind/`, and the full texts in
`references/md/candidates/slr-2026/` (spot-checked for this plan; section/table given per fact).

## 0. Decisions this plan makes, and open items found while planning

**Structure.** The kerangka stays in **Subbab 2.4** and the synthesis becomes the last subsection of 2.3.
Reason: "Subbab 2.4" is hard-wired in `consistency.yaml` (`luaran`, `proposisi`, `kerangka-teoretis`
rules), in `check_consistency.py` messages (lines 199 and 204), in CLAUDE.md and in Bab 1/3 prose.
Keeping that number avoids a renumbering cascade. The alternative is a separate 2.4 Sintesis with the
kerangka in 2.5. If the author picks it, update every "Subbab 2.4" string listed in section 4.

**Labels kept** (Bab 1/3 refer to them): `sec:teoriTerkait`, `sec:effortEstimation`, `sec:slr`,
`sec:perencanaanSlr`, `sec:kriteriaSeleksi`, `sec:hasilSlr`, `sec:penelitianSebelumnya`,
`sec:kerangkaTeoretis`, `fig:kerangkaTeoretis`, `tab:picoc`, `tab:qaChecklist`, `tab:jumlahStudi`,
`tab:alurSeleksi`, `tab:3c2s`.
**Labels retired:** `sec:gsdTantangan`, `sec:faktorKeberhasilanGsd`, `sec:estimasiPakar`, `sec:ps1`
… `sec:ps5`, `sec:studiLuarSlr`, `sec:sintesis3c2s`, `tab:taksonomiEstimasi`, `tab:dimensiTantanganGsd`,
`tab:limaDimensiCsf`. **Bab 3 still refers to two of them**: `sec:estimasiPakar` (bab3.tex:357,
confirmation interviews as a light Delphi form) and `sec:studiLuarSlr` (one reference). The Bab 3 planner
has to replace both.

**Open items (resolve before prose is written):**

1. **Flow counts do not reconcile.** results.md says 5,655 − 4,390 − 73 = **1,192** kept, then
   526 duplicates → **719**. But 1,192 − 526 = 666. Cause (in `slr.py` lines 320-327): a record that
   meets both strand strings is counted once per strand, so 1,192 records become 1,245 rows, and
   1,245 − 526 = 719. Bab 2 must not print 1,192 and 526 side by side. Proposal: report "1,192 records
   met the string; after merging duplicates (same DOI or same title + year, including records found by
   both strings) 719 unique records remain", i.e. **473 removed**. Alternatively print the per-strand
   row count of 1,245 in its own line. The author decides; then fix results.md and counts.md.
2. **R2 provenance.** The title/abstract R2 subset (164 records) was R2 checking a sheet an agent had
   pre-filled (`blind/ta_subset_R2_provenance.md`). It is not blind, so no R2 kappa is reported for it.
   The full-text R2 sheet (22 papers, R1-R2 1.00, AI-R2 0.90) has provenance pending. The snowballing
   R2 sheets (`ft_sb_R2.xlsx`, title/abstract R2) are pending too. Until the author confirms them,
   the only blind human-agent kappas are the calibration figures (R1-R2 0.88, R2-AI 0.73). The method
   text must say exactly this (section 1, 2.2.3).
3. **QA scores of the snowballing studies are provisional** (R1 + AI only). Pasuksmit 2022 (17.5) is
   in depth on those scores. If R2 brings its mean below 14, the in-depth set changes. Very unlikely,
   but record it.
4. **Jørgensen bib keys collide.** The existing key `jorgensen2022` is the EMSA 2022 conference
   version, which the SLR treats as a duplicate of Jørgensen 2023 (IST). Bab 3:79 cites it. Proposal:
   Bab 3 switches to the IST version, the EMSA entry is retired, and the new Jørgensen papers get
   suffixed keys (section 2). A key must not silently point to a different paper.
5. **Gate word bans that the new content hits.** `bab2-literatur-kasus` bans `\bJira\b` (allow-list
   only Ersoy/Paycell, and Ersoy is now excluded). All three in-depth studies use Jira data.
   `bab2-literatur-metode` bans `\buntai\b`, which is the natural word for "strand". Resolution in
   section 4.
6. **Internal inconsistency in Pasuksmit 2022.** The introduction gives 33%-60% (changed SP) and 9%-17%
   (unchanged) with information changes. Sect. 4.3.1 / Table 8 give 33%-93% and 9%-29%. Scope-change
   shares also differ between the introduction (7%-41%) and Fig. 10 (R1: 14%-64%). Cite the odds
   ratio 2.25-4.35 (identical in both places) and, if a range is needed, the Table 8 values with "Sect.
   4.3.1". Do not cite the abstract/introduction ranges.
7. **Jørgensen 2025 numbers.** The Markdown conversion lost the digits, so R1 read them from the PDF.
   Re-check 9% vs 16%, 0.38 vs 0.44 and 14% vs about 40% in the PDF before printing them.
8. **The three in-depth studies share data.** Tawosi 2022 and Ahmed 2026 both use the TAWOS dataset.
   Pasuksmit 2022's seven projects (Appcelerator Studio, Mesos, Mule, Titanium, Usergrid, Spring XD,
   LSST DM) overlap with TAWOS projects. They are not three independent confirmations. Say so in the
   synthesis (point 2.3.6 c).

---

## 1. Section-by-section outline of the new Bab 2

Opening paragraph (keep, reworded): Bab 2 holds the theory, the SLR method, the SLR results and their
synthesis, and the kerangka teoretis. No change of substance.

### 2.1 Teori Terkait (`sec:teoriTerkait`)

Purpose: only the theory that the kerangka (2.4) and Bab 3 use. Every subsection carries a T-number
from section 5 so the gate planner can trace it.

#### 2.1.1 *Effort Estimation* Berbasis Penilaian Pakar dan Umpan Balik (`sec:effortEstimation`) [T1, T9]

- Definition of *effort estimation* and its role in capacity planning (one paragraph). Keep the current
  first paragraph without the Boehm function-of-size sentence, or keep `boehm1981` for the definition only.
- Expert judgment stays the most common strategy, and formal models do not consistently beat it
  (`jorgensen2004`; keep the current wording, already traced).
- Feedback: estimation skill is hard to improve without feedback, and feedback is usually missing.
  Task-relation-oriented feedback and post-mortems (`jorgensen2004`; keep the current paragraph
  verbatim). This is the literature anchor for the Bab 1 root cause and for PP2.
- **Drop:** the 13-category taxonomy paragraph and Tabel 2.1 `tab:taksonomiEstimasi` (`jorgensen2007`,
  `boehm2009`, `albrecht1979`, `carbonera2020`, `kasastra2024`). Neither the kerangka nor Bab 3 uses
  technique families (COCOMO, ML, analogy). Also drop the Britto/Usman under-estimation sentences
  from this subsection; they move to 2.1.5. Drop the `ali2021` sentence or keep it as one line; Bab 1
  carries `ali2021`.

#### 2.1.2 Kesalahan, Bias, dan Arah Selisih Estimasi [T2, T3]

New subsection with basic concepts only; the measurement detail goes in 2.3.5 (forward reference).
- Error (unsigned distance) vs bias (signed, systematic direction). Sign convention: actual − estimate,
  positive = overrun / estimasi terlalu rendah (`jorgensen2023`, Sect. 3).
- *Effort tambahan* defined at the concept level: the part of actual effort above the initial estimate,
  i.e. the under-estimation side of the direction. This is the "Subbab 2.4 definition" the `luaran`
  rule expects; define it here and repeat it in 2.4.
- Alignment (*keselarasan*) as a different property: whether larger estimates go with larger actuals
  (rank correspondence), regardless of the level (`tawosi2022`, Sect. 3.2; `ahmed2026`, Sect. 4).
- Types of point estimate: mean, median (P50) and mode (most likely). Regression and PERT give means,
  quality-assurance schemes prescribe P50, developers are often asked for the most likely value
  (`jorgensen2023`, Sect. 2). Estimates are often not labelled by type; the evaluator then has to make a
  "qualified guess" from the estimate's purpose or the estimation instructions (`jorgensen2023`,
  Sect. 4). An estimate can also work as a budget that the work adapts to (`jorgensen2025`, Sect. II.C,
  manage-to-budget, Parkinson's law). This is the basis of the new interview probe on what kind of
  estimate the OKR estimate is (Bab 3, not named here).
- Optional source for the planning/budget/target distinction: Grimstad, Jørgensen & Moløkken-Østvold
  2006 (IST), "Software effort estimation terminology: the tower of Babel". Not in the library. If the
  author wants the most-likely / planned / budget / price-to-win wording, add it to the author's
  UI-library fetch list and verify it on Crossref. Otherwise stay with `jorgensen2023` + `jorgensen2025`.

#### 2.1.3 Pengembangan Perangkat Lunak Global dan Komposisi Tim Lintas Situs [T10]

- Definition of GSD / *pengembangan perangkat lunak global* (`herbslebmoitra2001`; keep the sentence).
- Taxonomy (`smite2014`: insourcing, offshore/nearshore). Keep it; 2.4 needs it to set the boundary
  (insourcing, nearshore, one-hour time difference stated in Bab 1/3, not here).
- A dichotomous "involves more than one site" measure is coarse because it bundles dispersion
  dimensions (`nguyenduc2015`; keep the current sentence). This is the conceptual definition of
  *komposisi tim lintas situs*.
- **Drop:** `carmel1999` (motives for GSD, not used), `calefato2021` and `agren2022` (remote work during
  COVID, not used by the kerangka or Bab 3), Tabel 2.2 `tab:dimensiTantanganGsd` (built on
  `alqahtani2024`, impact column is researcher interpretation).

#### 2.1.4 Koordinasi Lintas Situs dan Mekanisme Antara (`sec:koordinasiLintasSitus` kept) [T11, T12, T13]

This is the theory behind P1. Older works allowed as background (context.md item 7).
- `herbsleb2001`: multi-site MRs take 12.7 days, more than 2.5 times the roughly five days of
  single-site MRs. After size, spread and the number of people are controlled, the difference
  disappears; the delay works through the number of people involved. Keep the current wording.
- `cataldo2008`: socio-technical congruence; resolution time 32% shorter when coordination matches
  coordination needs. Keep.
- `lamersdorf2010`: GSD factors mostly act indirectly, through intermediate factors such as
  communication overhead and productivity. Keep (it frames the "mechanism" row of Gambar 2.1).
- `nguyenduc2015`: geographic dispersion tends to hurt team performance and quality; temporal
  dispersion is inconsistent for performance and negative for quality. Keep; it is the source of the
  time-zone mechanism.
- `zahedi2016`: knowledge sharing in distributed teams has costs that may be unknown at the start and
  so unexpected in project plans; tacit, context-bound domain knowledge is a main challenge. Keep;
  knowledge mechanism.
- `kula2022`: dependencies, requirements refinement and organisational alignment are the factors seen
  as most important for timely delivery; geographic distribution ranks fifth for practitioners, but
  global distance does not explain the repository delay. Keep both halves: dependencies feed the
  coordination mechanism, and the perception-vs-data gap justifies tentative propositions.
- **Drop:** `sierra2018` and `mauerer2022` (congruence vs code quality; neither the kerangka nor Bab 3
  uses a quality outcome). Drop the closing sentence that the dichotomous-measure choice "follows"
  from these studies; it reads as method. Move the conceptual point into 2.1.3.

#### 2.1.5 Estimasi *Effort* pada Tim Terdistribusi: Bukti Sebelum 2021 [T14]

Background, explicitly outside the SLR year window (2021-2026). One paragraph per study, short.
- `britto2015`: survey of agile GSD practitioners. Planning Poker is most used. 13 of 24 respondents
  to one open question say cross-site communication overhead is commonly under-estimated; 59% name
  time zone as a cost driver; 54.90% of answers report effort under-estimated, most often by 25% or
  more (33.33%). Keep the numbers already traced in the current text.
- `usman2016`: experience and skill are the main cost drivers in co-located and distributed agile
  teams; distributed practitioners add distance-related drivers; under-estimation dominates in both.
  Keep.
- `usman2018`: Ericsson. Under-estimation is the more common outcome. Six cross-site product
  customisations, mostly large, have a higher median effort overrun than 44 single-site ones of medium
  size or more; Mann-Whitney not significant; cross-site left out of the regression because it is
  confounded with size; interviewees attribute it to communication and coordination. Keep. It is the
  main direction argument for P2 and the source of the size confound.
- `khan2021` (IEEE Access 2021): **moved from PS3 to background.** It was assessed at full text and
  excluded (2-1 split, author confirmed) because it ranks cost drivers by perceived importance and
  measures no error. Keep two sentences: the critical drivers (time zone, language/culture,
  communication infrastructure …) and that no estimate-actual gap is measured. Use it in 2.3.6 as an
  example of why strand A is empty.
- **Drop from Bab 2:** `ersoy2024` (old PS1; excluded at full text by the author), `kasastra2024`
  (old PS2, secondary study; optional single mention in 2.3.6, see section 2), `kula2021` (it was the
  two-part precedent; the framing is dropped).

#### Dropped whole subsections

- Old 2.1.3 *Faktor Keberhasilan Manajemen Proyek GSD* with Tabel 2.3 `tab:limaDimensiCsf`
  (`alqahtani2024`, `ebert2001`, `saleem2019`, `souidi2024`). The new kerangka does not use the five CSF
  dimensions. `alqahtani2024` stays in Bab 1 (mindmap frame) and Bab 3. If the gate planner requires
  every Bab 1 framework to have a Bab 2 anchor, keep **one** sentence on `alqahtani2024` in 2.1.3 (five
  dimensions, communication weighted highest) and nothing more.
- Old 2.1.4 *Estimasi Berbasis Penilaian Pakar: Delphi …* (`dalkey1963`, `boehm1981` Wideband,
  `mcconnell2006`, `grenning2002`, `mateen2023`, `arnuphaptrairong2021`). The kerangka does not use it.
  Bab 3:357 must stop justifying the confirmation interviews as a light Delphi; `runeson2009` and
  `creswell2018` are already in Bab 3 for that.

### 2.2 Metode Pemilihan Literatur (`sec:slr`)

Replace the old content completely (old string, 2015-2026 window, 398 → 5 flow, Parsifal, old RQ1-RQ4,
old I1-I5/E1-E6, old QA7/QA8/QA10). Sources: `kitchenham2007`, `cohen1960` (to add), plan.md,
search-strings.md, screening-guide.md v2, fulltext-guide.md v1, results.md.

#### 2.2.1 Perencanaan SLR (`sec:perencanaanSlr`)

- Why an SLR: Kitchenham & Charters (2007) three phases (keep the current opening paragraph, change the
  motivating clause to "literatur tentang selisih estimasi--realisasi dan distribusi tim tersebar").
- **Two question groups.** Do not call them *untai* (banned word, section 4). Call them "kelompok A
  (substansi)" and "kelompok B (pengukuran)". Label the questions **PT-A1, PT-A2, PT-B1, PT-B2**
  (*pertanyaan tinjauan*), so they do not clash with PP1/PP2 or the old RQ1-RQ4 (plan.md, Review
  questions):
  - PT-A1 relationship between team distribution (multi-site, global, time zones, cross-team) and
    effort estimation error or overrun;
  - PT-A2 mechanisms used to explain it;
  - PT-B1 how the estimate-actual deviation is measured;
  - PT-B2 which analyses relate the deviation to explanatory factors.
  The plan.md wording "occurrence and size" in the PICOC Outcome row must become "error, bias and
  direction", so the old two-part framing does not come back (decision 3).
- **Tabel PICOC** (`tab:picoc`, new rows from plan.md PICOC; Outcome reworded as above; Context
  2021-2026).
- **Databases:** ACM DL, AIS eLibrary, IEEE Xplore, ScienceDirect, Scopus, plus Semantic Scholar as a
  sixth source. State why: it was the only index reachable through an open API, and it was used for the
  pilot (search-strings.md, Search log note).
- **Strings:** a table of the four concept blocks E, D, G, M (search-strings.md, Concept blocks).
  Strand A = E AND D AND G, strand B = E AND D AND M. Print the Scopus strings in two `quote` blocks.
  Per-database variants go to a new Lampiran ("String Pencarian per Basis Data") rather than Bab 2.
  Filters: 2021-2026, English, journal and conference papers. State that model-specific terms were
  left out because "regression" already retrieves them; do not list "hurdle"/"zero-inflated" as
  examples (they are banned words in Bab 2). Write "istilah model yang spesifik".
- **Quasi-gold standard and pilot:** six papers (A: Iqbal 2022, Khan et al. 2021; B: Jørgensen 2022,
  Jørgensen 2023, Jørgensen 2025, Tawosi 2022). The first M block found 0/4 of the strand-B papers; after
  adding correlation and error/accuracy/bias-measure terms, 4/4; Semantic Scholar 6/6 (search-strings.md,
  Pilot log). Iqbal 2022 is then a citation; give its DOI via bib (section 2) or describe it without a
  citation ("satu tinjauan sistematis tentang pendorong biaya pada pengembangan terdistribusi"). Proposal:
  cite it, since it is also a snowballing seed.
- **Post-search check and deviations, reported as they happened** (search-strings.md, "Post-search
  check" and "AIS eLibrary and ACM exports kept as is"): every record was re-checked against the full
  string on title/abstract/keywords only, because IEEE "All Metadata" also matches index terms, the
  ScienceDirect split drops the domain block in A1/A2/A5, and AIS ignored nested Boolean terms. AIS:
  3,424 exported, 3 meet the string, none unique after deduplication. ACM: 82 exported, 63 before 2021.
  The first calibration batch was discarded and redrawn after the check.

#### 2.2.2 Kriteria Seleksi dan Penilaian Kualitas (`sec:kriteriaSeleksi`)

- Inclusion I1-I3 (I3 with variants A and B) and exclusion E1-E5 as in screening-guide.md v2,
  including the code order (I1, E3, I3, E2/E4/E5). Use the same codes in the text as in the audit trail.
- QA checklist `tab:qaChecklist`: keep QA1-QA6 and QA9 rows; replace QA7, QA8, QA10 with the new items
  (fulltext-guide.md Step 2): QA7 deviation measure defined with formula or rule; QA8 distribution
  context (A) or analysis assumptions such as skew, zeros, clustering, outliers (B); QA10 effect sizes
  with uncertainty. Careful with words: QA8's "zeros, clustering" must be written without the banned
  word *klaster* (use "pengelompokan data" or "data bertingkat").
- In-depth rule, **pre-declared before any full-text decision** (fulltext-guide.md, "Selection of
  studies described in depth"): mean QA ≥ 14 of 20, at least two per group where available, ties
  resolved by industrial data and recency, at most six; if fewer than four qualify, all that qualify
  are described in depth and the shortfall is reported, and the threshold is not lowered.
- Data-extraction fields (fulltext-guide.md Step 3) as one sentence or a small two-column table.

#### 2.2.3 Prosedur Penyaringan dan Kesepakatan Penilai (new)

State what happened, not what plan.md first intended.
- Reviewers: **R1** an AI agent (Fable model), **AI** an assistant agent (Sonnet model), **R2** a human
  team-mate; the **author** settles every R1-R2 disagreement, reviews any record where the assistant
  disagrees with both, and confirms every final inclusion. Agents saw only the guide and the record;
  model id and guide version are logged (plan.md, Screening). Agreement measured with Cohen's kappa
  (`cohen1960`).
- Calibration: 50 records, three reviewers, guide v1. Kappa R1-R2 0.88, R2-AI 0.73, R1-AI 0.85. Guide
  bumped to v2 (code I3 for in-domain off-topic papers, two new edge cases) (screening-guide.md footer;
  results.md).
- Remaining 669 records: R1 and AI, guide v2, agreement 0.98, kappa 0.78. 38 flagged by at least one
  agent. R2 checked those 38 plus a random 20% (126) of the 631 agreed exclusions; 0 of 126 were sent on
  (95% upper bound of the miss rate about 2.4%). Seven split records adjudicated by the author.
  **Disclosure:** R2 worked on a sheet pre-filled by an agent, so this check is a human verification,
  not a blind second screening, and no human-agent kappa is reported for it (open item 2).
- Full text: 24 papers assessed, R1-AI agreement 0.88, kappa 0.73. R1-R2 and AI-R2 on 22 papers
  (1.00 / 0.90) only if the author confirms the R2 sheet's provenance; otherwise leave them out and say
  why. Three 2-1 splits (Ghatak & Mahanty 2025, Khan et al. 2021, Ersoy et al. 2024) confirmed excluded
  by the author.
- QA: two reviewers score independently; differences above 2 points discussed (plan.md, Quality
  assessment). Mean QA = mean of the reviewers' totals.
- Snowballing: one backward + forward round from 12 seeds (the 7 included studies + 5 secondary
  studies on GSD estimation). Backward via Crossref reference lists, forward via Semantic Scholar;
  backward impossible for two seeds (no reference list or full text). Title/abstract kappa R1-AI 0.81.
  Stopped after one round by author decision; the 8 new secondary studies found were not used as seeds
  for a second round (plan.md, Decisions after full text).
- Use of AI: one sentence pointing to the AI-use declaration (`\tujuanai` in `config/settings.tex`
  gains "membantu penyaringan dan ekstraksi data literatur", plan.md). This is a settings.tex change
  outside Bab 2; flag it for the Bab 1/front-matter planner.

#### 2.2.4 Hasil Pelaksanaan SLR (`sec:hasilSlr`)

- **Tabel `tab:jumlahStudi`** (new numbers, results.md "Identification"): per database, exported /
  removed by the string check / outside 2021-2026 / kept. Scopus 559/8/0/551; IEEE 765/606/0/159;
  Semantic Scholar 482/61/0/421; ScienceDirect 343/282/9/52; ACM 82/12/63/7; AIS 3,424/3,421/1/2;
  total 5,655/4,390/73/1,192. 5 columns → widths about 0.30/0.15/0.15/0.15/0.12 (check overfull).
- **Tabel `tab:alurSeleksi`** (flow), rows: identified 5,655 → removed by string check 4,390 → outside
  window 73 → met the string 1,192 → duplicates merged [**473 or 526, open item 1**] → unique records
  screened 719 (A only 135, B only 561, both 23) → excluded at title/abstract 687 → to full text 32 →
  not obtainable (E1) 7 → duplicate version 1 (Jørgensen 2022 EMSA = conference version of Jørgensen
  2023 IST) → assessed 24 → excluded 17 (I3 10, E2 5, E3 1, E5 1) → included from databases **7** →
  snowballing: 248 references + 34 citing papers, 74 in window, 15 already screened, **51 new** → 40
  excluded at title/abstract → 11 to full text → 1 E1 → 10 assessed → 8 excluded → **2 included** →
  **total 9, all group B; group A 0**.
- Optional: a PRISMA-style flow figure generated from a new YAML spec (`diagrams/alur-seleksi-slr.yaml`).
  Then the kerangka becomes Gambar 2.2, so every "Gambar 2.1" string (Bab 1, Bab 3, consistency.yaml
  comments, CLAUDE.md) must change. Default: tables only.
- Close with the in-depth selection result: three studies reach mean QA ≥ 14 (Tawosi 18.0, Pasuksmit
  17.5, Ahmed 15.0). The shortfall against 4-6 is reported and the threshold is not lowered. The three
  Jørgensen measurement papers (13.7, 13.3, 13.0) get a dedicated synthesis subsection instead
  (plan.md, Decisions after full text).

### 2.3 Penelitian Sebelumnya: Hasil SLR (`sec:penelitianSebelumnya`)

Title proposal: "Penelitian Sebelumnya" (house style; the example theses use it), opening sentence
saying these are the SLR results.

#### 2.3.1 Ringkasan Studi Terpilih (new table `tab:studiTerpilih`)

Landscape `UIlongtable`, 6 columns, widths summing to about 0.87: Studi (QA) | Data dan unit | Ukuran
selisih | Analisis | Temuan utama | Peran. One row per study, facts from the R1 extraction
(ft_g*_R1.csv, ft_sb*_R1.csv), checked against the full texts:

| # | Study (key) | Data / unit | Deviation measure | Analysis | Key finding | Role |
|---|---|---|---|---|---|---|
| 1 | Tawosi, Moussa & Sarro 2022 (`tawosi2022`), 18.0 | 37,440 issues, 37 open-source agile projects; 28,608 issues / 32 projects for RQ2-3 (Sect. 3.3) | no per-item error; Spearman/Kendall/Pearson SP vs in-progress time; consistency rule per SP class (Sect. 3.2) | per-project correlation; regression angle per SP class | ρ mean 0.40 (SD 0.11, range 0.18-0.62); low 6, medium 21, strong 5 of 32 (Sect. 4.2, Table 3); under-estimation in 21 of 32 projects (Sect. 4.3) | in depth (PS1) |
| 2 | Pasuksmit, Thongtanunam & Karunasekera 2022 (`pasuksmit2022`), 17.5* | 19,349 work items, 7 open-source projects (Table 1) | SP change after sprint assignment (%); dev time vs SP by mixed-effects models, SA (Sect. 3.3) | descriptive; mixed models; Fisher's exact; qualitative coding (κ 0.83) | 10% re-estimated, 88% once, 57% upward by a median 58-100% (Sect. 4.1); unchanged SP relate more strongly to dev time (Sect. 4.2); OR 2.25-4.35 for information changes (Sect. 4.3) | in depth (PS2) |
| 3 | Ahmed 2026 (`ahmed2026`), 15.0 | 30,639 issues, 31 open-source projects (Sect. 3) | none signed; Spearman/Kendall SP vs in-progress time as alignment (Sect. 4) | per-project correlations per group; Wilcoxon signed-rank on paired per-project correlations; ≥ 40 issues per group | higher ρ for re-estimated items in 11 of 14 projects (Z = −2.542, p = 0.011); non-bug > bug in 18 of 20 (Z = −3.211, p = 0.001); priority no effect, 10 projects (Z = −0.357, p = 0.721) (Sect. 5) | in depth (PS3) |
| 4 | Jørgensen, Halkjelsvik & Liestøl 2022 (`jorgensen2022mmre`), 13.7 | 20 developers × 5 tasks (illustration) | MRE/MMRE vs MAE, MARL, RMSE (Sect. 1, 3) | analytical + illustration | MMRE is minimised by the mode under lognormal effort, so it rewards under-estimation of median or mean estimates (Sect. 2) | measurement subsection |
| 5 | Jørgensen 2023 (`jorgensen2023`), 13.3 | analytical, no data | mean/median of (act − est)/act, (act − est)/est, act − est (Sect. 3) | analytical | mean (act − est)/act gives zero bias for no common estimate type; use (act − est)/est or act − est for mean estimates, median measures for median estimates (Sect. 4) | measurement subsection |
| 6 | Jørgensen 2025 (`jorgensen2025`), 13.0 | re-used data, simulation | MMRE; overrun %; additive error model (Sect. II.H) | conceptual model + simulation | observed error = skill + inherent uncertainty + dynamics + measure mismatch + selection bias + measurement error of actuals (Sect. II); numbers per open item 7 | measurement subsection |
| 7 | Jørgensen & Grov 2021 (`jorgensen2021`), 11.0* | field experiment, 16 outsourced projects | bias = (act − est)/act (footnote 4) | group means, one-sided t-tests | hourly contracts about unbiased (1% under) vs 71% over-estimation for fixed price (p = 0.07); fixed price about 50% dearer (Sect. 3.3) | table + mechanism "estimate as budget" |
| 8 | Sami & Afzal Malik 2025 (`sami2025`), 10.0 | 10 teams × 20 projects, Planning Poker | MRE/MMRE, unsigned (Sect. III.D) | descriptive, visual | more experience and higher homogeneity go with lower MMRE, read from figures; no test (Sect. V) | table only |
| 9 | Alghamdi 2025 (`alghamdi2025`), 6.0 | 4 hospital-IT projects | delay % = (actual − planned)/planned (Table 7) | descriptive; CDDE fit | all four overran by 50-103%; management and resource shortages dominate (Sect. 9, 11.3) | table only |

\* provisional, R2 pending (open item 3).

#### 2.3.2 PS1, Tawosi dkk. (2022): story points and development effort [T4, T6, T5]

Content points:
- Context: 37 open-source agile projects tracked in an issue tracker (TAWOS dataset). Write "pelacak
  isu (\f{issue tracker})", not "Jira" (section 4). Three RQs: proxy for actual time, correlation, and
  consistency (Sect. 3.1).
- Actual effort is measured by a proxy: in-progress time is the closest to logged time-spent (Table 2,
  Sect. 4.1). Link this to measurement error of actuals (2.3.5, Jørgensen 2025).
- Alignment: Spearman ρ mean 0.40, low in 6, medium in 21, strong in 5 of 32 projects (Sect. 4.2,
  Table 3). Pearson is below Spearman in 24 of 32 projects (75%), so the relation is not linear, which
  is why rank correlation is used (Sect. 4.2). On the 697 issues with logged time-spent, low
  correlation in 2 of 4 projects (Table 4).
- Direction: median time per SP class lies above the proportional projection (under-estimation) in 21
  of 32 projects, below it (over-estimation) in 4, near it in 7 (Sect. 4.3). The angle between the fit
  for SP ≤ 5 and for all classes differs by more than 12.5° in 53% of projects, so larger items are
  estimated on a different scale; the authors recommend splitting large issues (Sect. 4.3, Table 5).
- Limitations as stated: proxies, open-source only (Sect. 3.4).
- Relevance: the precedent for (a) measuring alignment by rank correlation per project/team rather
  than a per-item error, and (b) checking whether misestimation depends on size. Both feed the kerangka
  (keselarasan; penjelasan alternatif ukuran).

#### 2.3.3 PS2, Pasuksmit dkk. (2022): story point changes [T7]

- Context: 19,349 work items, 7 open-source projects with 2-4 week sprints, practices confirmed by 12
  core contributors (Sect. 3.1-3.2).
- 10% of items re-estimated after sprint assignment (3%-17% per project), 88% of them once, 57%
  upward, median increase 58%-100% (Sect. 4.1, Table 5).
- Unchanged estimates relate more strongly to development time than changed ones (mixed-effects
  models; higher standardised accuracy in all 7 projects); among changed items, the last value fits
  better than the value at sprint start (Sect. 4.2, Tables 6-7).
- Re-estimated items have 2.25-4.35 times the odds of information changes; changing scope (task added,
  changed or removed) is the main category (Sect. 4.3, Table 8, Fig. 10; ranges per open item 6).
- Relevance: an estimate fixed at planning time becomes out of date when scope changes. This is the
  re-estimation / scope-change mechanism of the kerangka. It also warns that items that needed
  re-estimation remain harder to estimate.
- Note in passing that the paper's classifier part (RQ4, AUC 0.69-0.80) is not used.

#### 2.3.4 PS3, Ahmed (2026): when story points reflect effort [T4, T7]

- Context: 30,639 issues from 31 open-source projects (TAWOS) (Sect. 3).
- Design: correlation per project within each group, then a paired comparison of the two groups across
  projects (Wilcoxon signed-rank); minimum 40 issues per group per project, so only 14, 20 and 10
  projects qualify for the three RQs (Sect. 4, Sect. 6). Describe it in plain words ("membandingkan
  korelasi kedua kelompok di dalam proyek yang sama"). Naming the test as Ahmed's own method is
  literature content and allowed.
- Results: higher ρ for re-estimated items in 11 of 14 projects (Z = −2.542, p = 0.011); higher for
  non-bug than bug in 18 of 20 (Z = −3.211, p = 0.001); priority no consistent effect (10 projects,
  Z = −0.357, p = 0.721) (Sect. 5).
- Limitations as stated: proxy for effort, open source only, few projects for RQ3, data on request
  (Sect. 6).
- Relevance: the closest design precedent for P1. Alignment is measured per unit (project there, team
  here), groups are compared within the same unit, and few units means low power. Also relevant: issue
  type matters, so work type is a candidate alternative explanation (mention, not a construct).
- **Contrast with PS2 (keep in 2.3.6):** Ahmed finds re-estimated items align better, Pasuksmit finds
  unchanged items align better. The designs differ: Ahmed compares the final value of changed items
  with unchanged items; Pasuksmit fits sprint-time and last values separately. Both agree that the
  revised value is closer to the actual than the initial value.

#### 2.3.5 Pengukuran Kesalahan dan Bias Estimasi: Jørgensen dkk. (2022), Jørgensen (2023, 2025) [T2, T3, T5]

The dedicated subsection decided on 2026-11-03. It feeds PP2 and the measure choice in Bab 3.
- MMRE (mean |act − est| / act) is minimised by the mode under a lognormal effort distribution, so it
  favours most-likely estimates and rewards under-estimation when estimates aim at the median or mean
  (`jorgensen2022mmre`, Sect. 2). Consequence stated in literature terms: an unsigned relative error
  divided by actual is a poor basis for comparing groups. Sami & Afzal Malik 2025 use exactly this
  measure (critique point for 2.3.6).
- Bias measures (`jorgensen2023`, Sect. 3-4): the common mean (act − est)/act shows over-estimation
  even for perfect mean estimates (by Var(act)/μ²), so a systematic under-estimator can look less
  biased. Recommendations: mean (act − est)/est or mean (act − est) for mean estimates; median
  measures for median estimates; no proper measure for mode estimates (evaluate a mean derived from
  three-point estimates). When the estimate type is unstated, make a qualified guess from its purpose
  or instructions, evaluate types separately, or admit that bias cannot be properly evaluated
  (Sect. 4). Jørgensen & Grov 2021 define bias as (act − est)/act (footnote 4), an example of the
  measure Jørgensen (2023) advises against. Neutral wording: a point about measurement, not a
  criticism of that study's conclusion.
- Observed error is not estimation skill (`jorgensen2025`, Sect. II): six other elements are inherent
  uncertainty, dynamics (scope changes; work adapting to the estimate or budget), mismatch between
  estimate type and error measure, selection bias, measurement error of actuals, and other. Numbers
  only after open item 7.
- Synthesis sentence for the kerangka: the right direction measure depends on the estimate type, so
  the estimate type is part of what must be established about the estimate. In Bab 3 this becomes the
  interview probe and the choice between median and mean relative measures. Do not say "Bab 3" with
  `\ref` (chapter-scope rule); say "perlu ditetapkan sebelum ukuran dipilih".
- Optional background (excluded at full text as E3, citable): Jørgensen, Welde & Halkjelsvik 2023
  (IEEE TEM), guidelines that match estimate type and evaluation measure. Only if the author wants a
  second source for "match type and measure"; otherwise leave it for Bab 3.

#### 2.3.6 Sintesis dan Celah Penelitian (replaces `sec:sintesis3c2s`; new label `sec:sintesis`)

- **3C2S table** (`tab:3c2s`, house style, landscape, 6 columns at 0.87): rows PS1 Tawosi, PS2
  Pasuksmit, PS3 Ahmed, and one combined row "Jørgensen dkk. 2022; Jørgensen 2023, 2025". The other
  three studies stay only in 2.3.1. Compare/Contrast against "penelitian ini" at the level of
  literature: industrial, project-level, time-unit estimates, cross-site teams. No XYZ, OKR, PMP in Bab
  2; "estimasi tingkat proyek dalam satuan waktu pada organisasi industri" is acceptable.
- Findings by question (results.md "Findings by question"):
  a. **PT-A: no included study.** The GSD papers reached at full text rank cost drivers by perceived
     importance (Khan et al. 2021), propose models judged by MRE, simulate outcomes (Ghatak & Mahanty
     2025) or review literature (Iqbal 2022). None measures how team distribution relates to the
     observed estimate-actual gap in 2021-2026. Before 2021 the evidence is perception (Britto 2015,
     Usman 2016) and six cross-site cases confounded with size (Usman 2018). **This is the research
     gap.** Citing Ghatak & Mahanty 2025 and Khan et al. 2021b (amplified COCOMO-II) needs bib entries;
     alternative: give the categories without names and cite only `khan2021` + `iqbal2022`. Proposal:
     no names for the two, keep it short.
  b. **PT-B1:** story-point studies use rank correlation rather than a per-item error measure (Tawosi,
     Ahmed); MMRE and the actual-denominator bias measure mislead (Jørgensen 2022, 2023); observed
     error mixes skill with five other elements (Jørgensen 2025).
  c. **PT-B2:** misestimation relates to estimate size (Tawosi), re-estimation and scope change
     (Pasuksmit, Ahmed), issue type (Ahmed), contract/budget incentives (Jørgensen & Grov), team
     experience (Sami & Afzal Malik, visual only), management and resources (Alghamdi, 4 projects).
     Analysis is mostly descriptive or correlational; effect sizes with uncertainty are rare (QA10
     mostly 0-1). **Critique:** the three in-depth studies use overlapping open-source data (open
     item 8), rely on proxies for actual effort, and work with relative units (story points), so the
     direction of misestimation can only be inferred indirectly. Industrial evidence with estimates in
     time units is the Jørgensen line, which is not about team distribution.
  d. **Contrast** PS2 vs PS3 on re-estimation (see 2.3.4).
- Gap statement (three parts, replacing the old three patterns):
  1. No 2021-2026 IS/SE study relates team distribution to the observed estimate-actual gap (group A
     empty).
  2. The studies that measure the gap do so on open-source story-point data; how alignment and
     direction behave for project estimates in time units in an industrial, multi-site organisation is
     not covered.
  3. The literature gives the measurement tools: rank alignment within units, signed direction relative
     to the estimate, and an estimate-type-matched bias measure. It also gives the caveats: size,
     re-estimation and scope change, budget behaviour, and measurement error of actuals.
- **Drop:** the old three-pattern paragraph (Ersoy/Paycell, Turkey, Ericsson, "konteks Indonesia,
  Singapura, Tiongkok belum dikaji"). The geographic-novelty claim moves to Bab 1 Manfaat or Bab 3. If
  kept in Bab 2, it must not name the case sites as the thesis's sites (it names the case).

### 2.4 Kerangka Teoretis (`sec:kerangkaTeoretis`, Gambar 2.1)

Purpose: constructs, two propositions, an alternative explanation, candidate mechanisms and the
boundary, all at concept level, all traced to 2.1 or 2.3.

- **Opening:** the kerangka fills the gap of 2.3.6. P1 rests on coordination theory (2.1.4) and is
  untested in 2021-2026 (group A empty). P2 rests on pre-2021 GSD evidence (2.1.5). The measures follow
  group B (2.3). Drop all references to PS1/PS2 as methodological precedent and to `kasastra2024`.
- **Explanatory construct: *komposisi tim lintas situs*:** whether the work involves team members at
  more than one site (`herbslebmoitra2001`, `smite2014`), with the coarseness caveat (`nguyenduc2015`).
  Drop "seberapa merata anggota tersebar" (entropy) unless Bab 3 still uses an evenness measure; the
  Bab 3 planner decides. If dropped, retire the `entropi` rule (section 4).
- **Outcome constructs** (replace "Bagian 1 kemunculan / Bagian 2 besaran"):
  - ***Keselarasan estimasi--realisasi*** (alignment): the degree to which larger estimates go with
    larger actuals within a unit (`tawosi2022`, `ahmed2026`).
  - ***Arah selisih estimasi--realisasi*** (direction): whether, and by how much relative to the
    estimate, the actual is above (estimasi terlalu rendah; the excess is *effort tambahan*) or below
    the estimate. Measured relative to the estimate, (actual − estimate)/estimate, with the type of
    estimate deciding mean vs median (`jorgensen2023`). Restate the *effort tambahan* definition here
    for the `luaran` rule.
- **P1 (keselarasan).** Cross-site composition goes with lower alignment between estimate and actual.
  Argument: cross-site work adds coordination needs that the initial estimate cannot see. Herbsleb
  2001: delay through more people. Cataldo 2008: mismatch with coordination needs lengthens work.
  Lamersdorf 2010: indirect paths. Britto 2015: cross-site overhead is under-estimated. These add
  project-specific variance in actual effort that is unrelated to the estimate, which weakens the rank
  correspondence. Keep the `\bo{P1 (keselarasan).}` format: the gate reads `\bo{P\d`.
- **P2 (arah).** Cross-site composition goes with under-estimation that is more frequent and larger
  relative to the estimate. Argument: Britto 2015 (54.90% under, 13 of 24 on cross-site overhead),
  Usman 2016 and Usman 2018 (higher median overrun for cross-site cases, not significant, confounded
  with size). P2 is more tentative than P1 on its own evidence. Note that the old P2 text said the
  reverse ("P2 lebih tentatif daripada P1" because P1 had more evidence); recheck the reasoning. Now P1
  rests on theory and is untested, and P2 rests on weak empirical hints. State both as tentative.
- **Alternative explanation (replaces the "Variabel kontrol" box):** *ukuran estimasi*. Larger items
  tend to be under-estimated (`tawosi2022`, Sect. 4.3), and cross-site cases tended to be the large ones
  (`usman2018`). Any cross-site difference in direction can therefore reflect size. Phrase it as an
  alternative explanation to be checked, not a control variable in a model. Also mention, without a
  box, that alignment varies strongly between units (`tawosi2022`, ρ 0.18-0.62), which is why the
  literature compares groups within the same unit (`ahmed2026`). That sentence is the literature
  root of the within-team comparison in Bab 3.
- **Candidate mechanisms (not tested; bottom row of Gambar 2.1), two families:**
  - Cross-site coordination (background theory): (1) communication and coordination/integration
    (`herbsleb2001`, `cataldo2008`, `kula2022`); (2) knowledge (`zahedi2016`); (3) time zone
    (`nguyenduc2015`, `britto2015`); (4) number of people involved (`herbsleb2001`).
  - Estimate dynamics (SLR group B): (5) re-estimation and scope change after planning
    (`pasuksmit2022`, `ahmed2026`); (6) the estimate working as a budget, so work adapts to it
    (`jorgensen2025` dynamics; `jorgensen2021`). Mechanism 6 also matters for reading the
    over-estimation side: projects that "land on" the estimate may hide over-estimation.
  The SLR found no study testing (1)-(4) against the estimate-actual gap; (5)-(6) are shown in
  single-site or non-GSD settings. Composition acts as a proxy and cannot separate them
  (`nguyenduc2015`, keep the current caveat). "Estimate size", which plan.md listed as a mechanism, is
  modelled as the alternative explanation instead, because it competes with composition rather than
  carrying its effect.
- **Three caveats** (keep, reworded): association, not cause (work is not assigned to sites at
  random); tentative (the perception vs data gap in `kula2022`); mechanisms are interpreted, not
  measured.
- **Boundary:** insourcing, nearshore (`smite2014`). Keep.
- **Link to PP1/PP2:** P1 and P2 answer PP1. The measurement subsection (2.3.5) and the mechanisms
  answer PP2, i.e. which estimate-actual measure and which feedback can improve estimation practice
  (`jorgensen2004` feedback). Drop the old closing link to Britto's call "via PS5".
- **Drop:** the old control-construct paragraph (ukuran tugas; jumlah orang; perbedaan antartim dan
  antarperiode), the dual role of number of people as control and mechanism (now a mechanism only;
  size is the alternative explanation), the `kula2021` two-part precedent, "Bagian 1/Bagian 2", every
  "kemunculan"/"besaran" pairing, and `alqahtani2024`/`khan2021` as mechanism evidence (`khan2021`
  can stay as perceived-driver background in 2.1.5 only).

---

## 2. Sources: keep, drop, add

### Kept in Bab 2 (background theory)

`jorgensen2004` (T1, T9), `boehm1981` (optional, definition only), `herbslebmoitra2001`, `smite2014`,
`nguyenduc2015` (T10, T13), `herbsleb2001`, `cataldo2008`, `lamersdorf2010`, `kula2022` (T11),
`zahedi2016` (T12), `britto2015`, `usman2016`, `usman2018` (T14), `khan2021` (background +
gap argument), `kitchenham2007` (method), `ali2021` (optional, one line). Optional: one sentence on
`alqahtani2024` (see 2.1 "Dropped whole subsections"); `souidi2024` if seeds are named.

### Dropped from Bab 2

`jorgensen2007`, `boehm2009`, `albrecht1979`, `carbonera2020`, `kasastra2024`, `carmel1999`,
`calefato2021`, `agren2022`, `ebert2001`, `saleem2019`, `souidi2024` (unless named as a seed),
`dalkey1963`, `mcconnell2006`, `grenning2002`, `mateen2023`, `arnuphaptrairong2021`, `sierra2018`,
`mauerer2022`, `ersoy2024`, `kula2021`.
Bib entries are removed only if no chapter cites them any more. Bab 3 cites `ebert2001`, `souidi2024`,
`alqahtani2024`, `kula2021`, `ersoy2024`, `ijaz2022` (interview guide K2, K7, and elsewhere). The Bab 3
planner re-traces those. A Bab 3 citation of a theory that Bab 2 no longer introduces should be flagged
by the gate planner (section 5).
`kasastra2024` optional: one sentence in 2.3.6 as a corroborating secondary study (E5 role, plan.md).
Risk: an examiner asks why it was not a snowballing seed. Default: drop.

### To ADD (all: **verify on Crossref before adding**, plain User-Agent, never from memory)

| Proposed key | Reference (as in records/snowball candidates) | DOI (from results/records/full text) | Full text |
|---|---|---|---|
| `tawosi2022` | Tawosi, V., Moussa, R., Sarro, F. 2022. On the Relationship Between Story Points and Development Effort in Agile Open-Source Software. ESEM '22 | 10.1145/3544902.3546238 | slr-2026/ |
| `pasuksmit2022` | Pasuksmit, J., Thongtanunam, P., Karunasekera, S. 2022. Story points changes in agile iterative development. Empirical Software Engineering | 10.1007/s10664-022-10192-9 | slr-2026/ |
| `ahmed2026` | Ahmed, S. 2026. When Do Story Points Reflect Development Effort? An Empirical Analysis Across Agile Projects. Frontiers in Artificial Intelligence and Applications (IOS Press) | 10.3233/faia260719 | slr-2026/ |
| `jorgensen2022mmre` | Jørgensen, M., Halkjelsvik, T., Liestøl, K. 2022. When should we (not) use the mean magnitude of relative error (MMRE) as an error measure in software development effort estimation? Information and Software Technology | 10.1016/j.infsof.2021.106784 | slr-2026/ |
| `jorgensen2023` | Jørgensen, M. 2023. Improved measurement of software development effort estimation bias. Information and Software Technology | 10.1016/j.infsof.2023.107157 | slr-2026/ |
| `jorgensen2025` | Jørgensen, M. 2025. Analyzing and Interpreting Software Development Cost Estimation Error. WSESE 2025 (IEEE/ACM ICSE workshop) | 10.1109/wsese66602.2025.00007 | slr-2026/ |
| `jorgensen2021` | Jørgensen, M., Grov, J. 2021. A field experiment on trialsourcing and the effect of contract types on outsourced software development. Information and Software Technology | 10.1016/j.infsof.2021.106559 | slr-2026/ |
| `sami2025` | Sami, M. M., Afzal Malik, A. 2025. Assessing the Role of Human Factors in Software Effort Estimation: A Quantitative Study. ICETECC 2025 (IEEE) | 10.1109/icetecc65365.2025.11070271 | slr-2026/ |
| `alghamdi2025` | Alghamdi, A. A., Al-Qarni, A., Al Jedaibib, W. 2025. Cumulative Delay Duration Equation (CDDE) for Measuring Software Project Delays and Cost Impact. International Journal of Applied Mathematics 38(1s) | 10.12732/ijam.v38i1s.4 | slr-2026/ |
| `cohen1960` | Cohen, J. 1960. A coefficient of agreement for nominal scales. Educational and Psychological Measurement | look up on Crossref (not in any local file) | none (gate warns; author may fetch) |
| `iqbal2022` | Iqbal et al. 2022. The Influence of Cost Drivers on Effort Estimation in Distributed Software Development. EASE '22 | 10.1145/3530019.3531331 | slr-2026/ |

Optional, only if used: `jorgensen2023tem` (Jørgensen, Welde, Halkjelsvik, Evaluation of Probabilistic
Project Cost Estimates, IEEE TEM, 10.1109/TEM.2021.3067050, full text in slr-2026/); `grimstad2006`
(estimate terminology; DOI to look up, not in library); `landis1977` (kappa interpretation; look up);
Page et al. 2021 PRISMA 2020 only if a PRISMA figure is drawn; seeds Souidi 2025, Ahmed 2023, Mehmood
2021 only if the seeds are named (two have no full text, so the gate warns).

Housekeeping:
- After Bab 3 switches from `jorgensen2022` (EMSA) to `jorgensen2023`, delete the EMSA entry and its
  comment line in `references.bib` (line ~615). Do not reuse the key.
- Promote the Markdown of every newly cited study from `references/md/candidates/slr-2026/` to
  `references/md/classified/` (CLAUDE.md: candidates stay separate until promoted). Gate 1 finds both
  folders, so this is about curation, not the gate. The two Tawosi 2022 files differ only by title; the
  gate matches the first 25 title characters, so it picks the right one.
- Add the new keys and claims to the traceability workbook (`notes/traceability/`) where the interview
  guide cites them.

---

## 3. New `kerangka-teoretis.yaml` (replaces the two-part constructs)

Keep `width: 15`, `font: \scriptsize`, the `styles` block and the header comment. Update the comment:
"Reading order: komposisi (left) → P1/P2 → two outcome constructs (right); alternative explanation
(top); candidate mechanisms in two families (bottom)". Indonesian strings are drafts for
`penulis-naskah`.

**Styles:** keep `construct`, `outcome`, `mechanism`. Rename `control` to `alternative` (same dashed
grey look). Reuse the existing `strand` style (goldenrod) for the SLR-derived mechanisms, so the two
families differ by colour. Add a node legend for it. Keep `aim` and use it for the optional feedback
node.

**Nodes**

| id | at | width | style | content (English) | draft title / text | cite |
|---|---|---|---|---|---|---|
| `komposisi` | [1.5, 2.05] | 2.7 | construct | explanatory construct: work involves members at > 1 site | "Komposisi tim lintas situs" / "(konstruk penjelas) keterlibatan anggota dari lebih dari satu situs" | `herbslebmoitra2001`, `nguyenduc2015` |
| `keselarasan` | [13.4, 2.75] | 2.7 | outcome | alignment: larger estimates go with larger actuals within a unit | "Keselarasan" / "estimasi yang lebih besar diikuti realisasi yang lebih besar" | `tawosi2022`, `ahmed2026` |
| `arah` | [13.4, 1.0] | 2.7 | outcome | direction: actual above estimate (effort tambahan) or below, relative to the estimate | "Arah selisih" / "realisasi di atas estimasi (\f{effort} tambahan) atau di bawahnya, relatif terhadap estimasi" | `jorgensen2023` |
| `alternatif` | [7.45, 4.9] | 5.6 | alternative | rival explanation: estimate size; large items tend to be under-estimated, cross-site work tends to be large | "Penjelasan alternatif: ukuran estimasi" / "pekerjaan besar cenderung diestimasi terlalu rendah dan lebih sering lintas situs" | `tawosi2022`, `usman2018` |
| `komunikasi` | [1.25, -1.85] | 2.2 | mechanism | communication and coordination/integration across sites | "Komunikasi dan koordinasi" / "ketergantungan dan integrasi antarsitus" | `cataldo2008`, `kula2022` |
| `pengetahuan` | [3.75, -1.85] | 2.2 | mechanism | knowledge sharing cost not foreseen in plans | "Pengetahuan" / "biaya berbagi pengetahuan yang tak terduga" | `zahedi2016` |
| `zonawaktu` | [6.25, -1.85] | 2.2 | mechanism | temporal dispersion delays decisions | "Zona waktu" / "keputusan tertunda" | `nguyenduc2015`, `britto2015` |
| `jumlahorang` | [8.75, -1.85] | 2.2 | mechanism | cross-site work involves more people | "Jumlah orang" / "kerja lintas situs melibatkan lebih banyak orang" | `herbsleb2001` |
| `estimasiulang` | [11.25, -1.85] | 2.2 | strand | re-estimation and scope change after planning | "Estimasi ulang dan perubahan lingkup" / "estimasi awal usang setelah lingkup berubah" | `pasuksmit2022`, `ahmed2026` |
| `anggaran` | [13.75, -1.85] | 2.2 | strand | estimate works as a budget; work adapts to it | "Estimasi sebagai anggaran" / "pekerjaan menyesuaikan diri dengan estimasi" | `jorgensen2025`, `jorgensen2021` |
| `umpanbalik` (optional) | [13.4, 4.9] | 2.7 | aim | what the gap measures feed: estimate-actual feedback | "Umpan balik estimasi--realisasi" | `jorgensen2004` |

Six mechanism boxes at 2.2 cm, step 2.5 cm, span 0.15-14.85 cm, inside the 15 cm block. Check the
preview for wrapping. If they are too tight, merge `pengetahuan` and `zonawaktu` into one box (the
Bab 3 planner must then merge the interview codes too).

**Groups**

- `terikat`: members [keselarasan, arah]; title "Selisih estimasi--realisasi" (draft); RoyalBlue frame
  as now. **Remove the `\textcite{kula2021}` title line.**
- `mekGsd`: members [komunikasi, pengetahuan, zonawaktu, jumlahorang]; title "Mekanisme koordinasi
  lintas situs (\textcite{lamersdorf2010})"; dashed grey.
- `mekDinamika`: members [estimasiulang, anggaran]; title "Dinamika estimasi (hasil SLR)"; dashed
  goldenrod.

**Edges**

| from | to | style | label (draft) |
|---|---|---|---|
| `[yshift=3mm]komposisi.east` | `keselarasan.west` | tested | "P1: keselarasan lebih rendah" + `\textcite{herbsleb2001}; \textcite{cataldo2008}` |
| `[yshift=-3mm]komposisi.east` | `arah.west` | tested | "P2: lebih sering dan lebih besar di atas estimasi" + `\textcite{britto2015}; \textcite{usman2018}` |
| `alternatif.east` | `terikat.north` (path `-|`) | alternative (dotted) | none |
| `komposisi.south` | `mekGsd.north -| komposisi.south` | mechanism | "memunculkan" |
| `mekGsd.north -| arah.south`, or one merged arrow from both groups | `terikat.south` | mechanism | "menambah \f{effort}" |
| `mekDinamika.north` | `terikat.south` | mechanism | "mengubah selisih" |
| `terikat.north east` | `umpanbalik.south` (optional) | method (goldenrod) | "dasar umpan balik" |

Composition → dynamics is **not** drawn. The literature does not link re-estimation or budget
behaviour to site composition. That link is a question for the case and is left to Bab 3.

**Legend:** proposisi; jalur mekanisme kandidat (tidak diuji); penjelasan alternatif; node
legend: kotak putih = teori koordinasi lintas situs, kotak kuning = temuan SLR.

**Gate notes:** every `cite:` / `\textcite` key in the YAML must also appear in the Bab 2 text
(`sitasi-gambar` rule). The YAML must contain none of: PMP, OKR, XYZ, Jira, orang-hari, klaster,
dua-bagian, kemunculan, besaran (the last two once section 4 adds them).

---

## 4. Changes to `karya-akhir/gates/consistency.yaml`

There are no rules named PS1-PS5. The old Bab 2 SLR is tied into these entries, which retire or change:

**Retire / rewrite**
- `alignment.rq_tujuan_concepts`: remove `'kemunculan'` and `'besaran'`. Add the new PP1 concepts once
  Bab 1 wording is fixed. Proposal: `'keselarasan'` and `'arah'` (or whatever words PP1/Tujuan 1
  finally use). Coordinate with the Bab 1 planner. `draft-pp-tujuan.md` (which kept "kemunculan dan
  besaran") is superseded by context.md decision 3.
- `bab2-literatur-kasus.allow: ['[Ee]rsoy', 'Paycell', 'person-day']`: drop `Ersoy` and `Paycell`
  (Ersoy is excluded at full text and leaves Bab 2). Keep `person-day` only if 2.1.1 keeps the unit
  list.
- `unit-analisis-bab2.why`: drop the Ersoy example. Rewrite: "Bab 2 boleh menyebut isu/\f{issue}
  saat menggambarkan studi lain (mis. Tawosi dkk.) …". Keep the pattern.
- `luaran.why`, `proposisi.why`, `kerangka-teoretis.why`: "Subbab 2.4" stays valid under section 0.
  Under the 2.5 alternative, change it in these three rules and in `check_consistency.py` lines 199 and
  204.
- `entropi` term: retire if 2.4 no longer mentions how evenly members are spread (Bab 3 planner decides).
- Comment of `diagrams-kerangka`: "Gambar 2.1" stays valid unless the optional PRISMA figure is added.

**Keep strict (literature-only bans)**
- `bab2-literatur-kasus` (PMP, OKR, XYZ, assignee, orang-hari, Jira) and `bab2-literatur-metode` (K-codes,
  N1-codes, dua-bagian, belotti2015, creswell2018, klaster, efek tetap, AME, untai, wawancara
  konfirmasi). `chapter_scope` bab2 → bab3-5 stays.
- **Jira decision:** keep `\bJira\b` banned and write "pelacak isu (\f{issue tracker})" in 2.3
  (preferred: the gate stays simple, and the Jira-to-PMP link is a Bab 3 argument). Alternative if the
  author wants the word: add allow patterns `tawosi2022|pasuksmit2022|ahmed2026|TAWOS` on the same
  line.
- `untai` stays banned: the SLR uses "kelompok A/B" (2.2.1).

**Add to `bab2-literatur-metode.find`** (model jargon decided out of Bab 2, context.md decision 3):
`\bhurdle\b|zero-inflated|two-part|dua bagian|[Kk]emunculan dan besaran|\bBagian [12]\b|kula2021`.
Check "dua bagian" for false positives in ordinary prose before making it an error. Proposal: `warn`
for "dua bagian", `error` for the rest.

**Add new term rules**
- `slr-lama` (error, in all): `\b398\b|\b393\b|lima studi primer|2015 hingga 2026|Parsifal|PS[45]\b`.
  Why: old SLR numbers and window; the new SLR has 5,655 → 719 → 9, window 2021-2026. Check
  `PS[45]` does not hit anything legitimate; the new Bab 2 has PS1-PS3 only.
- `slr-angka` (warn, in [bab2, bab3]): flag any SLR count other than the canonical ones when Bab 3 Tahap 2
  restates them. The term engine cannot assert equality; implement as a find on `\b(1\.192|719|5\.655|
  473|526)\b` with `info` severity, so the gate lists every place the counts appear for a manual check.
- `keselarasan` canonical term (warn, in all): find `kesesuaian peringkat|korelasi estimasi--realisasi`
  → use "keselarasan estimasi--realisasi". `arah` canonical: find `arah (penyimpangan|deviasi)` → use
  "arah selisih estimasi--realisasi". The author confirms both terms first.
- `ukuran-selisih` (warn): find `ukuran (deviasi|kesalahan) estimasi--realisasi` → use "ukuran selisih
  estimasi--realisasi" (term already proposed in draft-pp-tujuan.md).
- `pertanyaan-tinjauan` (error, in [bab2, bab3]): find `\bRQ[1-4]\b|RQ-[AB]` → use "PT-A1 … PT-B2",
  so the SLR questions are not confused with PP1/PP2.
- `underestimation` (warn): find `\\f\{underestimation\}` beyond its first gloss → use "estimasi terlalu
  rendah". The `allow` mechanism cannot count occurrences; make it `info`.

**Script note for the gate planner** (no change to the YAML possible): `p_defined` reads
`\bo{(P\d)` in bab2. The new P1/P2 paragraphs must start with `\bo{P1 (keselarasan).}` /
`\bo{P2 (arah).}`.

---

## 5. Theories and concepts introduced in Bab 2 (T1-T15) → Bab 1 problem → Bab 3 use

Bab 1 problems (from bab1.tex Rumusan Masalah, Tabel 1.1 and the mindmap discussion):
- **M1** main problem: estimates that drive capacity planning are inaccurate; actual exceeds the initial
  estimate (Tabel `tab:perumusanMasalah`).
- **M2** root cause (Project Management): no project-level estimate-actual feedback; GSD factors not
  converted into estimates as its consequence.
- **M3** the estimate is locked before task allocation, so the site composition is unknown and the
  buffer is not differentiated.
- **M4** Communication: language barriers, PRD changes not communicated, tribal knowledge (N1-06, N1-10,
  N1-11).
- **M5** Coordination: meeting times despite a one-hour gap, features split across countries, undefined
  dependencies (N1-07, N1-09, N1-12).
- **M6** HR/capacity: projects not mature when planning starts; capacity planning misses (N1-15, N1-19).
- **M7** Technology: no prediction/feedback support in the internal PM system (N1-21).

| T | Theory / concept (Bab 2 place; sources) | Bab 1 problem | Required Bab 3 use (must exist, or the gate flags it) | Mixed → quant-only |
|---|---|---|---|---|
| T1 | Expert-judgment estimation is the dominant practice (2.1.1; `jorgensen2004`) | M1, M3 | Case description: who sets the OKR estimate and how (Subbab 3.2 data); interview probe K4 (who estimates, is it the executor, other site) | K4 gone; state from process documents |
| T2 | Error vs bias vs direction; sign convention; *effort tambahan* as the under-estimation side (2.1.2, 2.3.5; `jorgensen2023`) | M1 | Operational definition of direction: share of projects with actual > estimate, median actual/estimate, (act − est)/est; not MMRE (Subbab 3.2.2 / model section) | same |
| T3 | Estimate types (mean/median/mode; estimate as budget) and matching the measure (2.1.2, 2.3.5; `jorgensen2023`, `jorgensen2022mmre`, `jorgensen2025`) | M1, M2 | **New interview probe**: what kind of estimate the OKR estimate is (most likely / target / budget), which decides median vs mean relative measure; the decision rule in Kriteria Keputusan; PP2 recommendation on stating the estimate type | Probe gone; Bab 3 must justify the type from process documents and report both median and mean measures as sensitivity |
| T4 | Alignment by rank correlation, compared within the same unit; minimum group size and low power (2.3.2, 2.3.4; `tawosi2022`, `ahmed2026`) | M1, M2 | Main P1 operationalisation: Spearman ρ per team, cross-site vs single-site; Wilcoxon signed-rank across teams with both kinds (about 13 of 17) with effect size; honest power statement (Ahmed's ≥ 40 per group is not met) | same |
| T5 | Observed error is not skill: inherent uncertainty, dynamics, measure mismatch, selection bias, measurement error of actuals (2.3.5; `jorgensen2025`; proxy issue in `tawosi2022`) | M1, M7 | Ancaman terhadap Validitas: accuracy of actual effort in PMP/Jira logging, scope change inside the actual; interpretation rule (no claims about estimator skill); PP2 recommendation on recording actuals | same |
| T6 | Estimate size: large items under-estimated; cross-site confounded with size (2.3.2, 2.4 alternative; `tawosi2022`, `usman2018`) | M1, M3 | Size-class check: direction and alignment by estimate-size class; report that cross-site projects are larger | same |
| T7 | Re-estimation and scope change after planning (2.3.3, 2.3.4; `pasuksmit2022`, `ahmed2026`) | M4 (PRD changes), M6 (projects not mature) | Descriptive comparison of OKR estimate vs later Jira development estimate (how often and in which direction revised, by composition); **new interview probe**: how and when estimates are revised after the OKR plan | Probe gone; descriptive comparison only |
| T8 | Estimate as budget / manage-to-budget (2.4 mechanism 6; `jorgensen2025`, `jorgensen2021`) | M3, M6 | Interpretation of the share of projects at or below the estimate (possible hidden over-estimation); interview probe (merge with T3 probe: is the OKR capacity treated as a budget to fill); threat to validity | Becomes a stated limitation only; T8 can be kept in Bab 2 only as a caveat for T2. Gate planner: allow "used in Ancaman terhadap Validitas" as Bab 3 use |
| T9 | Task-relation-oriented estimation feedback (2.1.1; `jorgensen2004`) | M2, M7 | PP2 output: the form of the estimate-actual feedback (per project, by composition and size class, with the matched measure); interview probe K10 | K10 gone; PP2 answered from analysis + literature only |
| T10 | GSD, cross-site composition, taxonomy and coarseness of a dichotomous measure (2.1.3; `herbslebmoitra2001`, `smite2014`, `nguyenduc2015`) | M3, M5 | Operationalisation of *komposisi tim lintas situs* from team membership; scope (insourcing, nearshore); limitation that the measure bundles dimensions | same |
| T11 | Cross-site coordination theory: more people, socio-technical congruence, indirect effects, dependencies, perception vs data (2.1.4; `herbsleb2001`, `cataldo2008`, `lamersdorf2010`, `kula2022`) | M5 | P1 rationale restated; number-of-people descriptive check (people per project by composition); interview probes K2 (integration) and K8 (adding people: cause or effect) | Probes gone; number-of-people check stays; mechanism discussed in Bab 5 only. Gate planner: use = the descriptive check |
| T12 | Communication and knowledge costs in distributed teams (2.1.4; `zahedi2016`; perceived drivers `khan2021`) | M4 | Interview probes K3 (language, PRD changes) and K6 (key individuals, tribal knowledge); codebook categories | **No Bab 3 use**: drop from kerangka mechanisms or keep only as a Bab 5 interpretive lens; the gate planner must exempt it or Bab 2 must drop `zahedi2016` |
| T13 | Temporal dispersion (2.1.4; `nguyenduc2015`, `britto2015`) | M5 (meeting times) | Interview probe K5 (one-hour gap delaying decisions) | **No Bab 3 use**: same as T12 |
| T14 | Pre-2021 GSD estimation evidence: perceived under-estimation of cross-site overhead; cross-site overrun confounded with size (2.1.5; `britto2015`, `usman2016`, `usman2018`) | M1, M3 | Direction expectation for P2 in the decision criteria; size-class check (with T6); K1 confirmation probe | K1 gone; rest same |
| T15 | SLR method: Kitchenham & Charters protocol, agreement by Cohen's kappa, AI-assisted screening with human verification (2.2; `kitchenham2007`, `cohen1960`) | none (method) | Alur Penelitian Tahap 2 (Gambar 3.1 YAML and its table) restates inputs/outputs: 719 → 9, group A empty; AI-use declaration | same |

Coverage check for the gate planner: M1 → T1-T6, T14; M2 → T2-T5, T9; M3 → T1, T6, T8, T10, T14;
M4 → T7, T12; M5 → T10, T11, T13; M6 → T7, T8; M7 → T5, T9. Every problem has at least two theories.
In mixed methods every T has a Bab 3 use. In quant-only, T12 and T13 lose theirs (section 6).

Interview-guide consequences (for the Bab 3 / traceability planner): K1-K10 must be re-traced to the
new Bab 2 sources before 23 Nov. Two probes are new: estimate type (T3/T8) and revision after the OKR
plan (T7). Sources currently cited in K-rows that Bab 2 drops (`ebert2001`, `souidi2024`, `ijaz2022`,
`alqahtani2024`, `creswell2018` for K1 is method and fine) need a decision.

---

## 6. What changes if the author picks quantitative only

Bab 2 itself never mentions interviews (literature-only rule), so its prose changes little. The changes
are in what Bab 2 may keep under the rule "every theory is used in Bab 3":

1. **Mechanisms T12 (communication/knowledge) and T13 (time zone) lose their only Bab 3 use** (interview
   probes K3, K5, K6). Choose one: (a) drop `pengetahuan` and `zonawaktu` from Gambar 2.1 and drop
   `zahedi2016` from Bab 2, keeping one mechanism box "komunikasi dan koordinasi" grounded in T11; or
   (b) keep them and relabel the mechanism row "penjelasan kandidat untuk pembahasan (tidak diuji)",
   with the gate planner exempting mechanisms whose use is the Bab 5 discussion. Proposal: (a), a
   leaner kerangka with four mechanism boxes (komunikasi-koordinasi, jumlah orang, estimasi ulang,
   anggaran).
2. **T3 estimate type** cannot be settled by asking. Bab 2 then has to stress the Jørgensen (2023,
   Sect. 4) fallback (qualified guess from purpose/instructions, evaluate under both types, or admit
   limits). Write 2.3.5 so it covers this in both designs.
3. **T8 estimate as budget** becomes a caveat only. It may move from the mechanism row into the 2.4
   caveats paragraph. The `anggaran` box can stay if Bab 3 uses it in Ancaman terhadap Validitas.
4. **T7 re-estimation** stays (descriptive OKR vs development-estimate comparison), without the probe.
5. **T11** stays through the number-of-people descriptive check; K2/K8 vanish.
6. **2.4 link to PP2**: PP2 is answered from the analysis plus the measurement literature. The Bab 1
   Tujuan 2 phrase "yang ditafsirkan melalui wawancara konfirmasi" goes (Bab 1 planner). Bab 2's PP2
   sentence ("pengukuran dan umpan balik") needs no change.
7. `kula2022` perception-vs-data argument: keep. It still justifies tentative propositions.
8. `consistency.yaml`: the `wawancara konfirmasi` ban in Bab 2 stays. Bab 3 rules on K-codes and
   N1-codes are the Bab 3 planner's concern. If the K-table disappears from Bab 3, the `kode-K` check
   finds nothing to check, which is harmless.
9. The QA, SLR method, flow, results and synthesis (2.2-2.3) are unchanged in both designs.

---

## 7. Execution order (for whoever implements)

1. Author resolves open items 1-2 (count reconciliation, R2 provenance); fix results.md/counts.md.
2. Verify the new bib entries on Crossref; add them; plan the `jorgensen2022` → `jorgensen2023` switch
   with the Bab 3 planner.
3. Update `consistency.yaml` (section 4) so the gate guards the rewrite.
4. `penulis-naskah` writes 2.1 → 2.4 from this plan (naskah-id; numbers copied from this file and
   re-checked against the cited sections).
5. Rewrite `kerangka-teoretis.yaml` (strings by `penulis-naskah`); preview; build.
6. Run Gate 1 and Gate 2; check `Overfull` for the two new landscape tables and the 5-column count table.
7. Hand the T-table (section 5) to the gate planner and the K-row consequences to the Bab 3 planner.
