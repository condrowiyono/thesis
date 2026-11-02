# Plan: rework of Bab 3 (Metodologi Penelitian)

Planner output, 2026-11-03. Nothing in `karya-akhir/`, `data/` or `notebooks/` was edited. All Indonesian
prose that follows from this plan is written later by `penulis-naskah` (Fable, naskah-id). Binding inputs:
`notes/rework/context.md` (decisions 1-10), `notes/slr-metode/results.md`, `plan.md` ("Decisions after full
text"), the current `karya-akhir/src/01-body/bab3.tex` (615 lines), `diagrams/alur-penelitian.yaml`,
`data/README.md`, notebooks 03-06 headers, `data/derived/analysis_dataset.csv`, the traceability workbook,
and the methods of Tawosi et al. 2022, Ahmed 2026 and Jørgensen 2023 (`references/md/candidates/slr-2026/`).

Marker used throughout: **[Q-only]** = this element changes if the author chooses quantitative only
(details in section 7).

---

## 0. Facts checked for this plan (read-only pandas on the pseudonymised `analysis_dataset.csv`)

Main sample (`in_main`, criteria I1-I10 from notebook 03): **1,536 OKR projects, 17 teams, 383 cross-site
(24.9%)**, period 2024Q3-2026Q2. No names or e-mails were read; team codes only.

Teams with both cross-site and single-site projects in the main sample, by minimum projects per cell
(each team needs at least *k* cross-site **and** *k* single-site projects):

| Min per cell *k* | 1 | 2-3 | 5 | 8-10 | 20 | 40 (Ahmed's rule) |
|---|---|---|---|---|---|---|
| Teams eligible (main sample) | **13** | 10 | **8** | **6** | 4 | **2** |

- The 6 teams eligible at *k* = 10 hold 807 of the 1,536 projects and **362 of the 383 cross-site projects**.
- Same counts at *k* = 1/5/10/20/40 for "≥ 2 assignees only" (1,348 projects): 13/8/6/4/1; for
  `sens_no_name_subset`: 13/8/6/4/2. At *k* = 1/5/10: `sens_any_site_known` 13/9/6,
  `sens_in_development` 13/8/7, `sens_delivered_only` 12/6/4, `sens_no_ratio_rule` 14/8/6 (18 teams).
- Estimate-size terciles of the main sample (cut points from the estimate only, not the outcome): ≤ 6,
  6-13, > 13 orang-hari. Cross-tab single/cross: small 440/100, medium 364/157, large 349/126. Team ×
  size-class cells with ≥ 5 projects in both groups: 14 of 45.
- Estimates: minimum 0.5 orang-hari, one project below 1; 87.6% are whole numbers (many ties). Projects
  with actual exactly equal to estimate: 66 (4.3%).
- Exact Wilcoxon signed-rank, smallest attainable two-sided p: n = 5 teams 0.0625 (cannot reach 0.05),
  n = 6 0.031 (only if all 6 teams point the same way), n = 8 0.0078, n = 13 0.0002.
- Spearman critical |ρ| (α = 0.05, two-sided) per cell: n = 10 about 0.63, n = 20 about 0.44, n = 40
  about 0.31.
- **Epic estimate is not an independent re-estimate.** For 87.8% of main-sample projects, actual ≈ Σ Epic
  (Estimate Dev + Estimate QA) + Integration + Code Review (within 2%); the Epic estimate equals the
  actual in 31% and the OKR estimate in 5%. So correlating the Epic estimate with the actual is circular. It
  can only be used for a descriptive decomposition (E15).
- Interim field coverage (`okr_projects`, 7,462 rows): estimate per role and total about 99%, no estimate
  revision history and no dates on OKR rows; `memberships` site (`location`) 99.2%; `identities` site
  98.3%. A revision mechanism cannot be measured from the export, so it is an interview probe (E20).

**Disclosure for the pre-analysis log.** While checking field coverage the planner also printed the
*pooled* (not per-team) Spearman ρ of estimate vs actual for each group. The value is deliberately not written
here. Per-team correlations, paired differences, the Wilcoxon tests and effect sizes have **not** been
computed. The pooled share of actual > estimate and the pooled median actual/estimate per group were
already known from notebook 05 (occurrence rates), and the 06/07 verdicts ("indikasi" for P1 and P2) were
known before the design change. Bab 3 must say this (see E17).

**Conflict to resolve.** `notes/slr-metode/draft-pp-tujuan.md` keeps PP1 "kemunculan dan besaran" unchanged.
context.md decisions 3-4 (binding) drop it. This plan follows context.md. The draft and the gate list
`alignment.rq_tujuan_concepts` (`kemunculan`, `besaran`) in `consistency.yaml` need updating (section 6).

---

## 1. Section-by-section outline of the new Bab 3

Chapter opening paragraph (line 5): keep, but replace "model analisis dan operasionalisasi variabel" with
"operasionalisasi dan rancangan analisis".

### 3.1 Desain Penelitian (`sec:desainPenelitian`) [Q-only]

- **Keep:** case study (runeson2009), mixed methods with an explanatory sequential design (creswell2018),
  pragmatism, applied research, one organisation, the Kula 2021/2023 precedent for team-level backlog data
  (method background, allowed per decision 7).
- **Change:** line 15 "kemunculan dan besaran *effort* tambahan" becomes "keselarasan estimasi dan
  realisasi serta arah selisihnya" (alignment and direction). Add one sentence on the design precedent:
  the analysis follows the two in-depth SLR studies that relate estimates to actuals by rank correlation per
  project and compare groups with a Wilcoxon signed-rank test across projects (Tawosi et al. 2022; Ahmed
  2026), with the bias measure chosen per Jørgensen 2023. "Per proyek" in those studies maps to
  "per tim" here; say so explicitly.
- **Change, line 14:** replace the usman2018/ersoy2024 "desain serupa" sentence. They are no longer SLR
  evidence. Keep usman2018 only as a background precedent for "archive data + semi-structured interviews to
  discuss quantitative results" (line 16) if the Bab 2 plan keeps it as background. ersoy2024 is dropped from
  Bab 3.
- **Tabel 3.1 Desain Riset (`tab:desainRiset`), rows that change:**
  - Tujuan: alignment and direction wording (must match Bab 1 Tujuan 1 once rewritten).
  - Metode pengumpulan data: "SLR" stays; add "studi dokumen" detail unchanged.
  - Metode analisis: "korelasi peringkat Spearman per tim untuk proyek lintas situs dan satu situs; proporsi
    realisasi > estimasi dan median rasio realisasi/estimasi; uji peringkat bertanda Wilcoxon antartim dengan
    ukuran efek; analisis konten kualitatif terarah". Drop "model statistik dua-bagian … variabel kontrol dan
    efek tetap".
  - Metode validasi: "pemeriksaan kelas ukuran, sampel sensitivitas, analisis regresi sebagai pemeriksaan
    pelengkap; triangulasi; konfirmasi narasumber".
  - Hasil penelitian: "koefisien keselarasan per tim, ukuran arah selisih, ukuran efek dan simpulan per
    proposisi; rekomendasi …". Drop "koefisien keterkaitan … uji ketahanannya".
  - Perangkat: drop `statsmodels` from the main list (still used by the supplementary notebooks; may stay
    with "untuk pemeriksaan pelengkap").

### 3.2 Studi Kasus dan Sumber Data (`sec:studiKasusSumberData`)

- **3.2.1 Profil Organisasi:** keep as is (nearshore insourcing, smite2014; hybrid without sprint; OKR quarters).
- **3.2.2 Data Historis Proyek OKR (`sec:dataTiket`, label kept, Lampiran refers to it):**
  - Keep: three export parts, 19 teams, period, unit of analysis, baseline = OKR estimate locked at the start
    of the quarter, expert judgment with buffer per internal documentation, orang-hari glossed once as
    *man-day*, PM role excluded (resolve the `TODO (isi)` on the PM role), actual = scheduled effort on the
    Resource Gantt, not timesheet.
  - Keep the *effort* tambahan definition (actual > estimate; size = actual − estimate when positive). Replace
    the relative-size sentence with the draft sentence from `draft-pp-tujuan.md`: relative size is
    (realisasi − estimasi)/estimasi, not divided by the actual. Cite Jørgensen 2023 (IST) as the source.
    The current key `jorgensen2022` is the EMSA conference version of the same paper (see the bibliography
    section of this plan).
  - **New sentence:** the OKR estimate's *type* (most likely, realistic midpoint, target or budget with
    buffer) is not stated in the documentation and is confirmed in the interviews. It decides which bias
    measure is read as primary (E11). [Q-only]
  - **Drop:** "masuk ke bagian kemunculan model sebagai nilai nol" (line 80) and "rancangan model dua-bagian
    pada Subbab …" (line 81). Replace with: the direction measures count projects with actual ≤ estimate as
    "no *effort* tambahan" and report exact ties (actual = estimate) separately.
  - **Change definisi B (lines 83-85):** no longer a "specificity test". It becomes the descriptive
    decomposition of the gap into (Epic estimate − OKR estimate) and (Integration + Code Review) (E15).
    Say why it cannot be an alignment measure: the actual is built from the Epic schedule.
- **3.2.3 Data Keanggotaan Tim:** keep the whole matching procedure. Change "variabel komposisi situs" (line 103)
  to "pengelompokan proyek lintas situs dan satu situs". Drop entropy here. It survives only inside the
  supplementary regression.
- **3.2.4 Data Wawancara:** keep. Add that the confirmation interviews (23-29 Nov 2026) also gather two
  facts the export lacks: the estimate type and when or how estimates are revised after the OKR plan. [Q-only]

### 3.3 Alur Penelitian (`sec:alurPenelitian`) and Gambar 3.1

Nine stages stay; the content of stages 2, 3, 4, 7 and 8 changes. Every stage keeps its input-process-output
table (`tab:tahap1` … `tab:tahap9`), and the YAML row texts must match those tables.

| # | Stage title (new) | Keep / change | Process (English intent) | Output |
|---|---|---|---|---|
| 1 | Identifikasi Masalah | keep | N1 interview, process docs, PMP scale (43.8% vs 2.2%), mindmap (alqahtani2024) | Problem, PP1-PP2, root cause = no estimate-actual feedback |
| 2 | **Systematic Literature Review** | **rewrite** | Kitchenham & Charters 2007, PICOC, 5 databases + Semantic Scholar, years 2021-2026, three-reviewer screening with κ, full-text QA, one snowballing round from 12 seeds | **9 primary studies (all strand B), empty strand A = gap, measurement subsection (Jørgensen 2022/2023/2025)** |
| 3 | Penyusunan Kerangka Teoretis | change | synthesise constructs, **P1 alignment, P2 direction**, candidate mechanisms (coordination/communication, re-estimation and scope change, estimate size, estimate as budget) | Kerangka (Gambar 2.1) |
| 4 | **Perancangan Analisis** (was "Perancangan Model Analisis") | change | operationalise alignment and direction measures, grouping, size classes, minimum cell size; **date the decision rule** | Analysis design + dated decision rule (Subbab 3.4, Tabel kriteria keputusan) |
| 5 | Penyusunan Instrumen Penelitian | change | interview guide incl. 3 new probes, traced to new Bab 2; scripts | Guide (Tabel 3.15) + traceability workbook; notebook 09 |
| 6 | Penggabungan dan Pembersihan Data PMP/Jira | keep | I1-I10, five sensitivity samples | Dataset, flow, matching report |
| 7 | **Analisis Keselarasan dan Arah Selisih** (was "Analisis Statistik dan Uji Ketahanan") | rewrite | per-team Spearman per group; share and median ratio; Wilcoxon signed-rank across teams + effect size; size-class check; sensitivity; supplementary regression | Per-team coefficients, direction measures, effect sizes, verdict per proposition |
| 8 | Triangulasi Kualitatif dan Konfirmasi Temuan | change | match findings with codebook; confirm; **fix estimate type → primary bias measure** | Validated interpretation + estimate type |
| 9 | Analisis Data dan Pembuatan Kesimpulan | keep | answers to PP1-PP2, feedback mechanism, limits | Bab 4, Bab 5 |

**Stage 2 text replaces lines 156-175 entirely:** drop "398 / 393 / 30 / 5 studi, QA ≥ 10/20" and the
`TODO (konversi)` comment. Numbers come only from `results.md`: 5,655 exported → 1,192 after year and keyword
checks → 719 unique records screened → 32 to full text (7 unobtainable, 1 duplicate version) → 24
assessed → 7 included; snowballing 51 new records → 11 full text → 2 included; **9 studies**; in depth
(mean QA ≥ 14): Tawosi 2022, Pasuksmit 2022, Ahmed 2026. Point to the Bab 2 SLR subsections; do not repeat
the PRISMA detail. Stage 3 input: replace "PS3-PS5 … lamersdorf2010 faktor antara" with the 9 studies plus
the background GSD theory kept by the Bab 2 plan.

**Gambar 3.1 (`karya-akhir/diagrams/alur-penelitian.yaml`), node edits:** English intent below; the
Indonesian wording is written by penulis-naskah and must equal the stage tables.
- `in2`: PICOC keywords; five databases plus Semantic Scholar; one snowballing round.
- `p2` title "2. Systematic Literature Review" (or keep "Studi Literatur (SLR)" — one choice, same in table
  and YAML); text: Kitchenham & Charters protocol, three-reviewer screening, quality assessment, snowballing.
- `out2`: nine primary studies; research gap; measures of the estimate-actual gap.
- `in3`: SLR results; GSD coordination theory; measures of estimation bias.
- `p3` text: constructs, propositions P1 (alignment) and P2 (direction), candidate mechanisms.
- `p4` title "4. Perancangan Analisis"; text: alignment and direction measures, grouping, size classes,
  dated decision rule. `out4`: "Rancangan analisis dan kriteria keputusan (Subbab 3.4)" — **remove "Spesifikasi
  model dua-bagian"**.
- `in5`: analysis design; candidate mechanisms (Subbab 2.x); estimate-type question.
- `p7` title "7. Analisis Keselarasan dan Arah Selisih"; text: Spearman per team, Wilcoxon signed-rank across
  teams, size-class check, sensitivity samples, regression as a supplementary check. `in7`: dataset; analysis
  design. `out7`: per-team coefficients, direction measures, effect sizes. **Remove "estimasi S1-S5; uji
  permutasi, wild cluster bootstrap, leave-one-team-out … uji spesifisitas"** and "Koefisien model".
- `in8`: findings of stage 7; codebook. `out8`: validated interpretation; estimate type.
- Rebuild with `build_diagrams.py alur-penelitian --preview`; node heights may need 1.75 cm on p2/p7.

### 3.4 Operasionalisasi dan Rancangan Analisis (`sec:modelAnalisis` → rename to `sec:rancanganAnalisis`)

No external file references `sec:modelAnalisis` (checked: only `bab:3`, `sec:dataTiket`,
`sec:tahapPembersihanData`, `fig:alurPenelitian` are referenced from bab1, lampiran and acknowledgement), so
the label can be renamed safely. Update the internal `\ref`s.

- **Drop:** equations `eq:kemunculan`, `eq:besaran`, `eq:entropySitus`; the controls paragraph (log
  estimate, log assignees, team and quarter fixed effects, SMALL pooling); S5 cross-team/epics; the
  "Bagian 1 / Bagian 2" framing; Tabel `tab:dimensiGsdMekanisme` in its current form.
- **New content (operationalisation table, 4 columns: konstruk, ukuran, operasionalisasi, sumber):**
  - Komposisi tim lintas situs → group indicator: cross-site = assignees (Dev ∪ QA lists of all Epics, each
    person once) from ≥ 2 sites; single-site otherwise.
  - Keselarasan estimasi-realisasi (P1) → Spearman ρ between OKR estimate and actual, per team, separately for
    each group (Kendall τ-b as companion, as in Tawosi and Ahmed); strength read with the 0.10 / 0.30 / 0.50
    thresholds the two studies take from Cohen.
  - Arah selisih (P2) → (a) share of projects with actual > estimate (= share with *effort* tambahan); (b)
    median of actual/estimate, which equals 1 + median (actual − estimate)/estimate, the median
    estimate-based relative bias of Jørgensen 2023.
  - Ukuran proyek → estimate-size class (terciles of the OKR estimate, cut points fixed from the estimate
    distribution: ≤ 6, 6-13, > 13 orang-hari).
  - Jumlah *assignee* → used only for the restriction "≥ 2 assignees" (a one-person project cannot be
    cross-site), not as a control.
- **Replace `tab:dimensiGsdMekanisme`** with a smaller "Mekanisme kandidat, pertanyaan wawancara, dan
  pemeriksaan deskriptif" table. Mechanisms come from the new Bab 2 kerangka: coordination and integration
  (K2; decomposition E15), communication (K3; none), time zone (K5; none), knowledge (K6; none),
  re-estimation and scope change (new probe; decomposition E15), estimate size (new probe; size-class
  check E13), estimate as budget or buffer (new probe; bias-measure choice E11), number of people
  (K8; ≥ 2-assignee restriction E14). Drop the "pengapitan S2 terhadap S3/S4" and "model kombinasi situs"
  cells.

### 3.5 Instrumen Penelitian (`sec:instrumenPenelitian`) [Q-only]

- Keep the three instruments and `tab:instrumen`; change the script row output to "tabel keselarasan,
  ukuran arah, dan hasil uji" (drop "hasil estimasi model").
- Keep `tab:narasumber` (fill F1/N2/N3 sites when supplied). N2's reason "sumber penjelasan integration
  effort dan code review effort" stays (it feeds E15).
- Rewrite the paragraph before Tabel 3.15: mechanisms come from the new kerangka; the three new probes;
  references point to new Bab 2 subsections. Guide changes in section 4 of this plan.
- Resolve and remove the `TODO (isi)` on K8/K9.

### 3.6 Teknik Pengolahan dan Analisis Data (`sec:teknikPengolahan`)

- Three techniques stay: (1) directed content analysis (hsieh2005) [Q-only]; (2) quantitative analysis, now
  described as in section 2 of this plan; (3) triangulation [Q-only].
- Keep the honest pre-analysis paragraph (lines 519-521, cassee2026, wasserstein2016), **rewritten**: the
  main design changed from the two-part regression to the Tawosi/Ahmed design on 2026-11-03, *after* the
  regression results were known (both verdicts "indikasi"). The reason is that the design now follows the
  included literature (decision 3). The new decision rule is dated before notebook 09 is run, and the
  regression stays as a disclosed supplementary check that cannot change the verdict.
- **Replace `tab:kriteriaKeputusan` entirely** with the rule in section 2.9 of this plan (rows: tingkat
  signifikansi; ukuran efek; ambang sel minimum; P1; P2; pemeriksaan kelas ukuran; sampel sensitivitas;
  pemeriksaan pelengkap regresi; penentuan simpulan; analisis konten). Delete the `TODO (revisi)` about
  abadie2023.

### 3.7 Ancaman terhadap Validitas (`sec:ancamanValiditas`)

Keep the four Runeson & Höst categories. Frame the error sources with Jørgensen 2025 (skill, inherent
uncertainty, scope dynamics, measure mismatch, selection bias, measurement error of actuals).
- **Construct:** keep the OKR estimate as a rough capacity estimate with buffer and the scheduled-effort
  actual. Add the estimate-type uncertainty and the measure mismatch it causes (Jørgensen 2023), and that
  Spearman measures rank agreement, not accuracy (Tawosi 2022). Drop "entropi situs hanya sebagian
  mengatasinya"; keep "indikator dikotomis merangkum beberapa dimensi dispersi" (nguyenduc2015, if Bab 2
  keeps it).
- **Internal:** keep non-random assignment (no causal reading). Keep the assignee-list caveat, mitigated now by
  the ≥ 2-assignee restriction plus K8, not by bracketing S2 vs S3/S4. Keep size confounding, mitigated by
  the size-class check (cross-site median estimate is higher). Keep the selection effect of I7-I9 (cross-site
  under-represented; sensitivity sample c). Keep the 2026 site snapshot. **Drop** the whole
  cluster/permutation passage (lines 566-568: mackinnon2023, ernst2004, furia2022). Replace it with:
  projects within a team are not independent across quarters, so the team is the unit of the test; few
  eligible teams (6 at the primary threshold) give low power; the rule therefore separates "indikasi" from
  "tidak didukung".
- **Conclusion validity (fold into internal, or add as a named item):** per-cell ρ with n ≈ 10 is unstable;
  many tied estimates (87.6% whole numbers), handled by tie-corrected ρ and τ-b; zero differences in the
  Wilcoxon test.
- **External:** keep. Replace "Uji leave-one-team-out" with "the eligible teams carry most cross-site projects
  (362 of 383) but only 6 of 17 teams; results describe those teams".
- **Reliability:** keep. Change "kriteria keputusan yang dirancang sebelum model diestimasi" to the dated
  rule plus the disclosure in 3.6.

### 3.8 Etika Penelitian — keep unchanged (item 3 is [Q-only]).

### 3.9 Jadwal Penelitian (`tab:jadwal`)

| No | Kegiatan | Waktu |
|---|---|---|
| 1 | Perizinan data; finalisasi instrumen; **date and commit the decision rule** | 2-8 Nov 2026 |
| 2 | Data merge and cleaning (already done; rerun 01-04 for the final check) | 2-8 Nov 2026 |
| 3 | Alignment and direction analysis (notebook 09), supplementary check | 9-20 Nov 2026 |
| 4 | Guide traced to new Bab 2 (Gate 1 passes) | by 20 Nov 2026 |
| 5 | Confirmation interviews and triangulation [Q-only] | 23-29 Nov 2026 |
| 6 | Bab 4 and Bab 5, finalisation | 30 Nov - 13 Dec 2026 |
| 7 | Sidang | Dec 2026 |

Rename row 3 from "Analisis statistik dan uji ketahanan".

---

## 2. Analysis plan (Tawosi et al. 2022 / Ahmed 2026; context.md decision 3)

### 2.1 Unit and sample
- Unit: OKR project. Sample: the existing main sample (`in_main`, I1-I10, 1,536 projects, 17 teams); no new
  criterion. Tawosi and Ahmed also filter unresolved items and items outside a plausible range, then keep
  projects with ≥ 100 issues; I4 (finished) and I10 (ratio 1/20-20) are the analogues.
- Test unit: **team** (Ahmed: project = Jira project; here the team, because the team estimates and owns
  its OKR page). Quarters are pooled within a team.

### 2.2 Cross-site indicator
`cross_site` from notebook 04 (≥ 2 sites among Dev ∪ QA assignees, all sites known by I9). The groups are
cross-site and single-site. Entropy and site combinations are not used in the main analysis.

### 2.3 Alignment measure (P1)
- For each team *t* and group *g* ∈ {single, cross}: Spearman ρ<sub>t,g</sub> between `est_md` and `act_md`
  (tie-corrected), with p and n; Kendall τ-b as the companion statistic (as both studies report).
- **Minimum cell size (primary): n ≥ 10 projects in each group** → 6 eligible teams. Reasons: Ahmed's 40 leaves
  2 teams; below 10, a ρ is significant only above about 0.65 to 0.88 and moves with one project; at n = 10, a
  share has 10% resolution. Sensitivity thresholds: n ≥ 5 (8 teams) and n ≥ 20 (4 teams, descriptive only,
  because 4 teams cannot reach p < 0.05).
- Paired difference per eligible team: Δρ<sub>t</sub> = ρ<sub>t,single</sub> − ρ<sub>t,cross</sub>. P1 predicts
  Δρ > 0.
- Strength labels per Cohen thresholds as used by Tawosi/Ahmed: |ρ| 0.10-0.29 weak, 0.30-0.49 moderate,
  ≥ 0.50 strong.
- Optional: 95% CI per ρ by Fisher z with the Bonett-Wright standard error (reference to be Crossref-checked
  before use; otherwise report n and p only, as Tawosi and Ahmed do).

### 2.4 Direction measures (P2)
Per team × group (same eligible teams and threshold as P1, so both propositions rest on one set of teams):
- **D1 share over:** proportion with `act_md > est_md` (= *effort* tambahan occurs). Also report the share with
  actual = estimate and with actual < estimate (three-way), because 4.3% are exact ties.
- **D2 median ratio:** median(`act_md`/`est_md`) = 1 + Median RelEstBias<sub>est</sub> (Jørgensen 2023). Analyse
  the paired difference on the log scale: Δ<sub>t</sub> = ln(median ratio<sub>cross</sub>) − ln(median
  ratio<sub>single</sub>).
- P2 predicts Δshare > 0 **and** Δln median ratio > 0 ("more and stronger under-estimation").

### 2.5 Choice of bias measure (Jørgensen 2023), conditional on the estimate type
Pre-declared mapping. The interviews (new probe) decide which row applies; notebook 09 computes all
rows so nothing is added after the interviews.

| Estimate type (from interviews) | Primary bias measure (pooled and per group) | Reading of D1 |
|---|---|---|
| Median / realistic midpoint ("equally likely to over- or under-run") | Median RelEstBias<sub>est</sub> = median ratio − 1; Median EstBias (act − est) | 50% = unbiased |
| Mean (rare for expert judgment) | Mean RelEstBias<sub>est</sub> = mean (act − est)/est; Mean EstBias | not a bias measure; descriptive |
| Most likely (mode) | No proper measure (Jørgensen 2023, §3.3); report median measures descriptively and state that a right-skewed effort distribution makes perfect mode estimates look under-estimated | descriptive only |
| Budget / target with buffer (pXX) | Share over vs the stated percentile (e.g. P80 → about 20% expected); outside the SLR, Jørgensen, Welde & Halkjelsvik 2023 for probabilistic estimates (citable, Crossref check needed) | compared with 1 − pXX |
| Mixed or unclear | Report the median measures and say that bias level cannot be interpreted (Jørgensen 2023, §4) | descriptive |

- **Never used:** Mean RelEstBias<sub>act</sub> = mean (act − est)/act (zero for no common estimate type;
  Jørgensen 2023). Also no MMRE (Jørgensen et al. 2022: proper only for mode estimates and rewards
  under-estimation). Note that Jørgensen & Grov 2021 use the act-denominator version; mention it as a contrast
  only.
- **Why the decision rule does not wait for the estimate type:** P2 compares groups within teams. D1 and D2 are
  rank- and median-based. Whatever the estimate type, a positive paired difference means cross-site projects
  run further above their estimate than single-site projects of the same team. The estimate type changes how
  the **level** of bias is read (PP2), not the sign of the group difference. Bab 3 must say this in one
  sentence.

### 2.6 Test across teams
- Exact Wilcoxon signed-rank test on the paired differences of the eligible teams, two-sided, α = 0.05,
  separately for Δρ (P1), Δshare and Δln median ratio (P2). Kendall Δτ is reported, not tested for the
  verdict. Zero differences: drop them (`zero_method="wilcox"`) and report how many were dropped; Pratt as a
  sensitivity check.
- **Effect size:** matched-pairs rank-biserial r<sub>rb</sub> = (T⁺ − T⁻)/(T⁺ + T⁻), range −1 to +1 (simple
  difference formula, Kerby 2014; Crossref check before citing). Also report the median paired difference
  and "k of n teams in the predicted direction", as Ahmed reports "11 of 14".
- **Low power, stated in Bab 3 before results:** with 6 teams the exact test reaches p < 0.05 only when all
  6 differences point the same way (minimum p = 0.031); with 8 teams the minimum is 0.008. A non-significant
  result is therefore not evidence of no difference (wasserstein2016). The verdict leans on r<sub>rb</sub> and
  k-of-n, and Ahmed's own limitation (10 projects for RQ3, "may limit the statistical power") is the precedent.
- No multiplicity correction across P1 and P2 (separate propositions). Within P2, both components must hold
  for "didukung" (conjunction, which is stricter than a correction).

### 2.7 Size-class check (cross-site projects are larger: median estimate 10 vs 8 orang-hari)
- Pooled over teams: for each estimate tercile × group, n, ρ, D1 with Wilson 95% CI, D2. Tawosi-style reading:
  does the median actual/estimate rise with estimate size (Tawosi: larger items under-estimated in 21 of 32
  projects)?
- Within-class paired view: team × class cells with ≥ 5 projects per group (14 of 45 cells); report the sign of
  Δshare and Δln median ratio per cell and the count in the predicted direction. Descriptive, no test.
- Use in the rule: the direction of the main finding must hold in at least 2 of 3 size classes (pooled D1 and D2,
  and pooled ρ difference for P1); otherwise the verdict is capped at "indikasi".

### 2.8 Zero and near-zero estimates, ties, outliers
- Zero estimates are already excluded (I5), and I10 bounds the ratio to 1/20-20. Minimum estimate 0.5; one
  project < 1 orang-hari. Sensitivity: drop `est_md < 1` and `sens_no_ratio_rule`.
- Ratios are summarised by medians, so the few extreme ratios do not drive D2. Tawosi's Tukey-fence outlier
  removal is **not** copied: I10 already handles implausible values, and removing outliers would cut the
  overrun tail that P2 is about. State this choice.
- Ties: Spearman and Kendall τ-b with tie correction; actual = estimate counted as "not over".

### 2.9 Decision rule per proposition (to be dated and committed before notebook 09 runs)

Put it in Bab 3 (Tabel kriteria keputusan) and in a dated file `notes/rework/decision-rule-09.md`. Commit both
before execution. The notebook prints the commit hash it read.

**Primary evidence:** eligible teams at n ≥ 10 per group.

- **P1 (alignment lower in cross-site projects)**
  - **Didukung:** median Δρ > 0; exact Wilcoxon two-sided p < 0.05; r<sub>rb</sub> ≥ 0.30; same sign of the
    median Δρ at the n ≥ 5 threshold and in `sens_any_site_known`; pooled ρ lower for cross-site in ≥ 2 of 3
    size classes.
  - **Indikasi:** median Δρ > 0 and r<sub>rb</sub> ≥ 0.30, but p ≥ 0.05 or one robustness condition fails.
    Reported with r<sub>rb</sub>, k of n and the per-team table; read neither as support nor as absence.
  - **Tidak didukung:** median Δρ ≤ 0, or r<sub>rb</sub> < 0.30, or the sign reverses at the n ≥ 5 threshold.
- **P2 (more and stronger under-estimation in cross-site projects)**
  - **Didukung:** both Δshare and Δln median ratio have median > 0, p < 0.05 and r<sub>rb</sub> ≥ 0.30; same
    signs at n ≥ 5 and in `sens_any_site_known`; both hold in ≥ 2 of 3 size classes.
  - **Indikasi:** both medians > 0 with r<sub>rb</sub> ≥ 0.30 but at least one p ≥ 0.05 or one robustness
    condition fails; **or** only one of the two components meets "didukung" while the other has the same sign.
  - **Tidak didukung:** either component has median ≤ 0 (or r<sub>rb</sub> < 0.30 on both).
- **Not assessable:** fewer than 6 teams meet the primary threshold in the main sample → descriptive only.
  This cannot happen with the current data (6), but the rule must exist because `sens_delivered_only` gives 4.
- The supplementary regression, the leave-one-team-out view and Kendall τ can be reported next to the verdict
  but **cannot raise it**. A conflict between them and the main verdict is reported and discussed in Bab 5.
- The estimate type (interviews) changes the reading of the bias level for PP2, never the P1/P2 verdict.

### 2.10 Sensitivity checks (all descriptive next to the primary verdict)
The five sensitivity samples of notebook 03; ≥ 2 assignees only; `est_md ≥ 1`; Kendall instead of Spearman;
Pratt zero handling; leave-one-team-out over the eligible teams (5 teams each time, so p is never < 0.05:
report the sign and r<sub>rb</sub> only).

### 2.11 Notebooks 06-08 as a disclosed supplementary robustness check
- Do not rerun or change 06-08. Bab 3 gets one short paragraph (Subbab 3.6) and one row in the decision table:
  an earlier regression design that relates the cross-site indicator to whether *effort* tambahan occurs and to
  its size, with team and quarter fixed effects and team-level inference, was estimated before the design
  change; its verdict was "indikasi" for P1 and P2 (`07-combined-verdict.csv`), and the multiverse of 432
  paths (08, cassee2026) describes its sensitivity. It is reported in Bab 4 next to the main result (notebook
  09 writes the side-by-side table) and cannot change the main verdict.
- In Bab 3 keep at most belotti2015 and cameron2015 for this paragraph, without the AME, smearing and
  bootstrap detail. These now live only in the notebooks and an optional appendix (Lampiran "Analisis
  pelengkap"), if the author wants the full specification on record.

---

## 3. Spec: `notebooks/09-alignment.ipynb` (spec only)

**Purpose.** The main analysis of Bab 3 (Tahap 7): alignment and direction per team and group, Wilcoxon across
teams, size-class check, sensitivity, decomposition, bias-measure table, verdict, and the side-by-side with 07.

**Inputs.** `data/derived/analysis_dataset.csv` (columns `team, quarter, in_main, sens_*, cross_site, est_md,
act_md, ratio, n_assignees, any_name_subset, cat_base_md, cat_integration_md, cat_code_review_md`);
`data/derived/tables/07-combined-verdict.csv`, `06-verdict.csv`, `08-multiverse-summary.csv` (read only);
`notes/rework/decision-rule-09.md` (must exist and be committed; the notebook prints its git hash and date and
stops if the file is newer than the last commit). No `interim/` input, no personal data.

**Parameters cell (pre-declared):** `MIN_CELL = 10`, `MIN_CELL_SENS = (5, 20)`, `ALPHA = 0.05`,
`RRB_MIN = 0.30`, `SIZE_CUTS = (6, 13)` (assert they equal the main-sample terciles of `est_md`),
`ZERO_METHOD = "wilcox"`, `SEED = 2026`.

**Steps.**
1. Setup, load, assert 1,536 main-sample rows and 17 teams; figstyle.
2. Eligibility per team: n, n_cross, n_single, eligible at 5/10/20 → `09-eligibility.csv`.
3. Per team × group statistics for all teams with n ≥ 3 per cell (flag eligibility): n, ρ, p_ρ, τ-b, p_τ,
   share over / equal / under, median ratio, median and mean RelEstBias_est, median and mean EstBias, median
   estimate, median actual → `09-team-group.csv`.
4. Paired differences for eligible teams: Δρ, Δτ, Δshare, Δln median ratio, sign vs prediction →
   `09-paired.csv`.
5. Exact Wilcoxon (scipy `wilcoxon`, `method="exact"`), r_rb, median Δ, k of n, zeros dropped; for
   thresholds 10 (primary), 5 and 20 → `09-wilcoxon.csv`.
6. Pooled descriptive per group: n, ρ, τ-b, D1 with Wilson CI, D2 with a team-resampling bootstrap
   percentile interval (999, labelled descriptive) → `09-pooled.csv`.
7. Size-class check: class × group pooled table; team × class paired signs for cells with ≥ 5 per group;
   median ratio by class (Tawosi-style) → `09-size-class.csv`.
8. Sensitivity: rerun steps 4-5 on the five `sens_*` samples, ≥ 2 assignees, `est_md ≥ 1`, Kendall,
   Pratt; leave-one-team-out signs → `09-robustness.csv`.
9. Bias-measure table: all rows of the Jørgensen 2023 mapping (section 2.5), pooled and per group, with
   the estimate type left as a column to fill after the interviews → `09-bias-measures.csv`.
10. Exploratory decomposition (E15), main sample with `cat_base_md > 0`: per group, median of (Epic estimate
    − OKR estimate)/OKR estimate and of (Integration + Code Review)/OKR estimate, residual share, and the
    share of projects where the Epic estimate exceeds the OKR estimate. Header note: descriptive only; the Epic
    estimate is part of the actual (87.8% reconcile), so it is never correlated with the actual →
    `09-decomposition.csv`.
11. Verdict: apply section 2.9 mechanically → `09-verdict.csv` (proposition, component, threshold, n teams,
    median Δ, p, r_rb, k/n, robustness flags, verdict).
12. Supplementary side-by-side: 09 verdict next to the 07 verdict and the 08 confirmed shares →
    `09-supplementary-comparison.csv`.
13. Figures `data/derived/figures/09-*.png`: paired dot plot of ρ single vs cross per eligible team; slope
    chart of share over and median ratio per team; size-class panel. Labels and captions are added to
    `figures/teks-gambar.json` and `keterangan-gambar.md` by penulis-naskah; no in-image titles.
14. "Reading the results" cell: what goes to Bab 4 and to the interview opening summary.

**Housekeeping.** Add 09 to the pipeline order in `data/README.md` (after 05; 06-08 relabelled "supplementary
robustness"); outputs show team codes and counts only. Optionally mark 06's header "supplementary since
2026-11-03" (markdown only, no recomputation).

---

## 4. Interview-guide changes (Tabel 3.15, `tab:panduanKonfirmasi`; workbook `notes/traceability/`)

The workbook is generated by `karya-akhir/gates/traceability/build_workbook.py`. Regenerate it after the
table changes; Gate 1 must pass by 20 Nov. Bab 2 subsection names below refer to the new Bab 2 (labels from the
Bab 2 plan).

### 4.1 New probes

| New code | Probe (English intent) | Focus | Traces to (new Bab 2) |
|---|---|---|---|
| K11 *(or renumber)* | When the lead enters the OKR estimate, what does the number mean: the most likely effort, a value equally likely to be over- or under-run, a target, or a budget with buffer? How large is the buffer, and is it the same for cross-site work? | Estimate type → bias measure (E11) | Jørgensen 2023 (type-measure match); Jørgensen et al. 2022 (MMRE fits only mode estimates); Jørgensen & Grov 2021 (estimate as budget/contract); measurement subsection of Bab 2 |
| K12 | After the OKR estimate is locked, when and how is effort re-estimated (feasibility study, tech design, Epic planning, scope change in the PRD)? Is the revision recorded anywhere, and do cross-site projects get revised more often? | Re-estimation and scope change mechanism (E15, E20) | Pasuksmit et al. 2022 (estimate changes, scope change); Ahmed 2026 (re-estimated items align better); Jørgensen 2025 (scope dynamics as an error source) |
| K10 (reworked) | Is the OKR estimate ever compared with the actual? If it were, which simple measure would help next quarter's capacity planning (share of projects over estimate, typical actual/estimate), and who would use it? | Root cause: estimate-actual feedback; PP2 | Jørgensen 2023 and 2025 (appropriate measure, interpretation of error); Jørgensen 2004 if kept as background theory in Bab 2; N1-19, N1-22 |
| K13 (optional; may merge into K4) | Are larger projects, or projects spread over sites, estimated differently (top-down vs per role, more or less buffer)? | Estimate size (E13) | Tawosi et al. 2022 (larger items under-estimated in 21 of 32 projects) |

Add a probe to K1 or K4 on whether the scheduled effort in PMP reflects the real effort (overtime, unscheduled
work). It traces to Jørgensen 2025 (measurement error of actuals) and Tawosi 2022 (proxy of actual effort).

### 4.2 Current questions: keep, rework, drop

| Code | Action | Reason |
|---|---|---|
| K1 | **Rework**: "pola kemunculan *effort* tambahan" → pattern of alignment and direction (share over, median ratio). Drop usman2018 as the trace unless Bab 2 keeps it as background; keep creswell2018 (Bab 3 method only). | Old two-part wording; usman2018 was PS4 |
| K2 | **Keep**, drop "uji spesifisitas, Subbab tahapAnalisisStatistik" from Referensi; trace to cataldo2008 and kula2022 (background) and to the decomposition E15. ebert2001 stays only if Bab 2 keeps it. | Specificity test (definisi B) removed |
| K3 | Keep (herbsleb2001, kula2022 as background; N1 codes). | Coordination/communication theory |
| K4 | Keep (jorgensen2004 if in Bab 2; ijaz2022 only if Bab 2 keeps it); can absorb K13. | Context of who estimates |
| K5 | **Retrace**: britto2015 was PS5 (old SLR evidence); keep only if the Bab 2 plan keeps it as background, otherwise nguyenduc2015 alone. | Old PS literature |
| K6 | Keep (alqahtani2024, zahedi2016 if kept). | Knowledge mechanism |
| K7 | **Rework or merge into K10**: drop souidi2024 (secondary study, a snowball seed, not included and never read in full text) and britto2015 (PS5); trace to Jørgensen 2023/2025 and Pasuksmit 2022. Wording: "Given the alignment and direction found, which adjustment is realistic in quarterly capacity planning in PMP?" | Old PS/secondary literature; PP2 now includes gap measures |
| K8 | **Keep** as the internal-validity probe for the ≥ 2-assignee restriction (herbsleb2001). Drop the reference to "penanganan jumlah assignee, Subbab tahapAnalisisStatistik". Resolve the `TODO (isi)`. | Regression bracketing removed |
| K9 | **Drop.** It traces to the site-combination regression of notebook 06 (Indonesia combinations) and lamersdorf2010; site combinations are not part of the new design. | Old regression result |
| K10 | Rework as in 4.1. | PP2 and root cause |

Result: about 10-11 questions (K1-K8, K10, K11, K12, optional K13). Renumbering is optional; if K9 goes, either
leave the gap or renumber and update every K-code in Bab 3 and validity text (Gate 2 checks that cited K-codes exist).

---

## 5. Two-part jargon in the current bab3.tex and what replaces it

| Lines | Current content | Replacement |
|---|---|---|
| 15 | "kemunculan dan besaran *effort* tambahan" | "keselarasan estimasi-realisasi dan arah selisihnya" |
| 31 (Tujuan row) | "kemunculan dan besaran" | alignment/direction wording mirroring Bab 1 Tujuan 1 |
| 35 | "Model statistik dua-bagian (kemunculan dan besaran) dengan variabel kontrol dan efek tetap" | Spearman per team per group; share and median ratio; Wilcoxon signed-rank across teams with effect size |
| 36 | "Uji ketahanan statistik" | size-class check; sensitivity samples; regression as supplementary check |
| 37 | "Koefisien keterkaitan … uji ketahanannya" | per-team coefficients, direction measures, effect sizes, verdict per proposition |
| 80-81 | "bagian kemunculan model sebagai nilai nol"; "rancangan model dua-bagian" | "counted as no *effort* tambahan; ties reported separately" |
| 83-85 | definisi B for the "uji spesifisitas" | descriptive decomposition (E15) |
| 103, 407-415 | "variabel komposisi situs"; "variabel penjelas … dua ukuran"; entropi situs + `eq:entropySitus` | group indicator only; entropy only in the supplementary paragraph |
| 188-195 (Tahap 3) | "variabel penjelas kemunculan dan besaran"; lamersdorf2010 "faktor antara" | P1 alignment, P2 direction; mechanisms from new kerangka |
| 199-216 (Tahap 4) | "Perancangan Model Analisis", variabel terikat/kontrol, efek tetap, "spesifikasi model dua-bagian" | "Perancangan Analisis": measures, grouping, size classes, minimum cell, dated rule |
| 229 | "Spesifikasi model analisis" | "Rancangan analisis" |
| 262 | "ditangani di dalam model melalui efek tetap tim" | "handled by analysing each team separately (the team is the unit of the test)" |
| 288 | "Untuk uji ketahanan pada Tahap 7" | "Untuk pemeriksaan sensitivitas pada Tahap 7" (samples a-e kept) |
| 292-336 (Tahap 7) | S1-S5; logistic part; AME; OLS on ln(effort tambahan); belotti2015; kula2021 occurrence vs duration; flyvbjerg2022 power law; odds ratio; LPM; cluster-robust SE; T(G−1); z-test; wild cluster bootstrap (restricted, Webb, 999); combined effect; smearing (duan1983); cluster bootstrap 499; few clusters (cameron2008/2015); stratified permutation; LOTO 17×; assignee bins and interaction; ambang 0.5/1 orang-hari; specificity test | Section 2 of this plan (per-team Spearman, D1/D2, Wilcoxon + r_rb, size class, sensitivity, supplementary regression paragraph) |
| 302-304, 349-350 | "spesifikasi model dua-bagian"; "koefisien model" | "rancangan analisis"; "koefisien keselarasan dan ukuran arah" |
| 384-405 | "dua komponen model dua-bagian"; `eq:kemunculan`, `eq:besaran`; "Persamaan … menguji P1 … P2" | operationalisation table (3.4) |
| 417-419 | controls (log estimate, log assignees, team FE with SMALL pooling, quarter FE), S5 | size class; ≥ 2-assignee restriction |
| 431-435 | `tab:dimensiGsdMekanisme`: "uji spesifisitas", "model kombinasi situs", "pengapitan S2 terhadap S3/S4" | new mechanism table (3.4) |
| 459 | "hasil estimasi model dan uji ketahanan" | "tabel keselarasan, ukuran arah, dan hasil uji" |
| 496-504 | K1 "pola kemunculan"; K2 "uji spesifisitas"; K8 "penanganan jumlah assignee"; K9 | section 4 |
| 516-521 | "model dua-bagian (belotti2015), regresi logistik … LPM … cluster-robust …"; "Spesifikasi S1-S4 … S5 … ukuran pada uji spesifisitas" | technique (2) per section 2; pre-analysis disclosure rewritten |
| 523-543 | entire `tab:kriteriaKeputusan` (cluster-robust, bagian 1/2, konsistensi spesifikasi, LOTO 15/17, permutasi, wild bootstrap, spesifisitas, penentuan simpulan with mackinnon2023/ernst2004) | new rule (2.9) |
| 557, 559-568 | entropi; "variabel kontrol dan efek tetap"; bracketing with/without assignee control; cluster-based tests, permutation, ernst2004, mackinnon2023, furia2022 multilevel | validity text in 3.7 of this plan |
| 572 | "Uji leave-one-team-out memeriksa …" | eligible-teams coverage statement |
| 575 | "kriteria keputusan yang dirancang sebelum model diestimasi" | "dated decision rule, with the design change disclosed" |
| 609 | "Analisis statistik dan uji ketahanan" | "Analisis keselarasan dan arah selisih" |

Bib keys that then leave the main Bab 3 text: duan1983, cameron2008, webb2023, mackinnon2023, ernst2004, furia2022,
flyvbjerg2022, kula2021 (unless reused as backlog-data precedent, which it already is at line 17: keep there). belotti2015
and cameron2015 stay only in the supplementary paragraph, if at all.

---

## 6. Method elements E1..En (for the gate planner)

PP1 = relation of cross-site composition with alignment and direction; PP2 = use of findings plus gap measures for
estimation practice / feedback in capacity planning. "Bab 2 theory" = what the element must trace to in the new Bab 2
(method-only literature that stays in Bab 3 is marked "Bab 3 only").

| E | Element | Answers | Bab 2 theory / source | Q-only |
|---|---|---|---|---|
| E1 | Case study, explanatory sequential mixed methods, pragmatism | PP1, PP2 | Bab 3 only (runeson2009, creswell2018) | changes |
| E2 | SLR stage (Kitchenham & Charters 2007; 9 studies; strand A empty = gap) | gap for PP1; measures for PP2 | Bab 2 SLR method and results | — |
| E3 | Unit = OKR project; main sample I1-I10; sensitivity samples a-e | P1, P2 | Tawosi 2022, Ahmed 2026 (resolved items, plausible range, minimum size); Jørgensen 2025 (selection bias) | — |
| E4 | Baseline = OKR estimate (expert judgment, locked, buffer) | P1, P2 | effort estimation / expert judgment theory; Jørgensen 2023 (estimate type) | — |
| E5 | Actual = scheduled effort (not timesheet) | P1, P2 | Tawosi 2022 (proxies of actual effort); Jørgensen 2025 (measurement error of actuals) | — |
| E6 | Grouping cross-site vs single-site | P1, P2 | GSD coordination theory (Herbsleb 2001, Herbsleb & Moitra 2001, Cataldo 2008); Ahmed 2026 (group comparison within units) | — |
| E7 | Alignment = Spearman ρ per team per group (+ Kendall τ-b; Cohen thresholds) | P1 | Tawosi 2022; Ahmed 2026 | — |
| E8 | Minimum cell n ≥ 10 (sens. 5, 20) | P1, P2 | Ahmed 2026 (≥ 40 per group, adapted); Tawosi 2022 (≥ 100 per project) | — |
| E9 | D1 share actual > estimate (= *effort* tambahan occurs; ties separate) | P2 | Jørgensen 2023 (median-based reading); Tawosi 2022 (direction of misestimation) | — |
| E10 | D2 median actual/estimate = 1 + Median RelEstBias_est | P2 | Jørgensen 2023; Jørgensen et al. 2022 (avoid MMRE and actual denominator) | — |
| E11 | Bias-measure choice conditional on estimate type (mapping table) | P2 reading, PP2 | Jørgensen 2023; Jørgensen et al. 2022; Jørgensen & Grov 2021; (Jørgensen, Welde & Halkjelsvik 2023, outside SLR) | estimate type inferred from documents |
| E12 | Exact Wilcoxon signed-rank across teams + r_rb + k of n; low power stated | P1, P2 | Ahmed 2026 (Wilcoxon on paired correlations across projects); Bab 3 only for Kerby 2014, wasserstein2016 | — |
| E13 | Size-class check (estimate terciles) | P1, P2 (confounding) | Tawosi 2022 (larger estimates under-estimated) | — |
| E14 | Sensitivity: ≥ 2 assignees, est ≥ 1, Kendall, Pratt, LOTO signs, sens samples | P1, P2 | Herbsleb 2001 (number of people); Jørgensen 2025 | — |
| E15 | Exploratory decomposition: OKR est → Epic est → integration/code review | mechanisms; PP2 | Pasuksmit 2022 (re-estimation, scope change); Ahmed 2026 RQ1; Cataldo 2008 (coordination → integration work) | — |
| E16 | Supplementary regression (06-08) disclosed, cannot raise verdict | P1, P2 robustness | Bab 3 only (belotti2015, cameron2015, cassee2026); none in Bab 2 | — |
| E17 | Dated decision rule; disclosure of design change after regression results and of the pooled ρ printed while planning | P1, P2 | Bab 3 only (wasserstein2016, cassee2026) | — |
| E18 | Interview guide: confirmation + mechanisms (K1-K6, K8) | PP1 interpretation | GSD theory in Bab 2 (Herbsleb 2001, Cataldo 2008, Alqahtani 2024, Nguyen-Duc 2015, Zahedi 2016, Kula 2022 as background) | dropped |
| E19 | Probe: estimate type (K11) | P2 reading, PP2 | Jørgensen 2023; Jørgensen et al. 2022; Jørgensen & Grov 2021 | dropped (→ document inference) |
| E20 | Probe: revisions after the OKR plan (K12) | mechanism, PP2 | Pasuksmit 2022; Ahmed 2026; Jørgensen 2025 | dropped |
| E21 | Probe: feedback practice (K10 reworked, K7 merged) | PP2; root cause | Jørgensen 2023, 2025; Jørgensen 2004 if kept in Bab 2 | dropped |
| E22 | Directed content analysis; triangulation | PP1 interpretation, PP2 | Bab 3 only (hsieh2005) | dropped |
| E23 | PP2 synthesis: recommended estimate-actual feedback measure for capacity planning | PP2 | Jørgensen 2023, 2025; Kula 2023 (planned vs actual, outside SLR) | basis narrows |
| E24 | Validity (Runeson & Höst 4 categories) framed by Jørgensen 2025 error sources | all | Jørgensen 2025; Bab 3 only (runeson2009) | triangulation mitigation lost |
| E25 | Ethics | — | none | interview items drop |
| E26 | Schedule; Gambar 3.1 | — | none | stage 8 drops |

**Gate changes the gate planner must make (`consistency.yaml`):**
- `alignment.rq_tujuan_concepts`: replace `kemunculan` and `besaran` with the new PP1 concepts (e.g. `keselarasan` and
  `arah`), once Bab 1 is rewritten.
- New error rules for bab3, bab4, bab5, diagrams: `dua-bagian|hurdle|\bAME\b|smearing|efek marginal rata-rata|bagian
  kemunculan|bagian besaran` outside the supplementary paragraph (allow a marker such as `pemeriksaan pelengkap`).
- The `entropi` rule becomes obsolete or info-level.
- K-code cross-check: K9 removed; K11-K13 added.
- Bib (Crossref-checked, never from memory): add `tawosi2022`, `ahmed2026`, `pasuksmit2022` (≠ existing
  `pasuksmit2024`), `jorgensen2023` (IST; decide whether to replace the EMSA `jorgensen2022` or keep it), `jorgensen2025`,
  Jørgensen, Halkjelsvik & Liestøl 2022 (MMRE; **key clash with the existing `jorgensen2022`**, so use e.g.
  `jorgensen2022mmre` or re-key the EMSA entry), `jorgensengrov2021`, optional `kerby2014`, `bonett2000`, Jørgensen,
  Welde & Halkjelsvik 2023. `kula2023` already exists.

---

## 7. If the author chooses quantitative only (separate scenario)

What changes relative to the plan above; everything else stays.

1. **Design (3.1):** "studi kasus kuantitatif berbasis data arsip satu organisasi" (runeson2009). Drop creswell2018,
   "mixed methods", "explanatory sequential" and the usman2018 interview precedent. Tabel 3.1 rows: approach,
   method of collection (study of documents + SLR; the N1 interview remains only as problem identification), analysis
   (no content analysis), validation (no triangulation or confirmation).
2. **Data (3.2.4):** keep only the completed problem-identification interview (N1, 5 Sep 2025, Lampiran) and the F1
   discussion as Bab 1 background; drop the confirmation interviews.
3. **Estimate type (E11, E19):** cannot be confirmed. Per Jørgensen 2023 §4, make a "qualified guess" from the purpose
   and instructions: the internal documentation says the OKR estimate carries a buffer, which points to a budget-type
   estimate. Report all rows of the mapping and state that the bias **level** is hard to interpret. The P1/P2 verdicts
   are unaffected (section 2.5).
4. **Revisions (E20) and mechanisms (E18):** no probe. Mechanisms stay as literature explanations in Bab 5. The
   decomposition E15 becomes the only (descriptive) evidence on re-estimation.
5. **Alur (3.3, Gambar 3.1):** 8 stages. Drop Stage 8 (Triangulasi) and its YAML row; Stage 5 becomes "Penyusunan
   Skrip Pengolahan Data" or merges into Stage 4; Stage 9 input becomes the stage 7 findings plus the Bab 2
   measurement literature.
6. **Instruments (3.5):** drop Tabel 3.15, `tab:narasumber` (or shrink to N1/F1 for problem identification), the
   traceability workbook and Gate 1's interview-guide scope; Gate 2's K-code cross-check has nothing to check.
7. **Technique (3.6):** only the quantitative technique; drop hsieh2005 and the "Analisis konten" row of the decision table.
8. **PP2 / Tujuan 2:** answered from the quantitative findings plus the Jørgensen literature, without practitioner
   confirmation. Tujuan 2 loses "yang ditafsirkan melalui wawancara konfirmasi" (draft-pp-tujuan.md). Gate
   `rq_tujuan_concepts` follows. The recommendation is framed as a proposal to be tested by XYZ, not a confirmed one.
9. **Validity (3.7):** construct validity loses the interview checks of recording reliability (K1/K4) and estimate
   type; internal validity loses K8 (the direction between adding people and overrun); reliability loses member
   checking. State each as a limitation.
10. **Ethics (3.8):** drop item 3 (consent for confirmation interviews); keep the consent of N1 already given.
11. **Schedule (3.9):** 23-29 Nov freed. Suggest moving Bab 4 drafting forward; the sidang date stays.
12. **Bab 1 and title:** no title change is needed (constructs unchanged); Bab 1 method summary and Manfaat lose the
    interview mention.
