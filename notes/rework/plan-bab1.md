# Plan: full rework of Bab 1 (2026-11-03)

Planning only. No `.tex`, `.yaml` or `.bib` file is edited here. Indonesian wording is written later by
`penulis-naskah` (Fable, `naskah-id`). Binding input: `notes/rework/context.md` decisions 1-10.
Line numbers refer to the current `karya-akhir/src/01-body/bab1.tex` (270 lines, state of 2026-11-03).

Sources read: `context.md`, `CLAUDE.md`, `notes/slr-metode/results.md`, `bab1.tex` (all),
`config/settings.tex` (title), `thesis.tex` (abstract, keywords), `diagrams/analisis-akar-masalah.yaml`,
`notes/slr-metode/draft-pp-tujuan.md` (superseded), `gates/consistency.yaml` + alignment code in
`check_consistency.py`, `lampiran.tex` (Lampiran laporan effort), Bab 1 of two example KA
(`1783362893_KaryaAkhir_2406473122.md`, `2406473066_Draft Tesis Chandra…md`).

House style from the examples: 1.1 Latar Belakang, 1.2 Rumusan Masalah (Harapan/Kenyataan/Masalah
table, then mind map with one numbered discussion per branch, then the focus chosen), 1.3 Pertanyaan
Penelitian (exactly two, short), 1.4 Tujuan (one per PP, same verbs/objects), 1.5 Manfaat (praktis,
teoretis), 1.6 Ruang Lingkup (numbered), 1.7 Sistematika. The current Bab 1 already follows this
skeleton; the rework keeps the skeleton and changes the framing, not the structure.

---

## 0. Key to bibliography status

Bab 1 citation keys already in `config/references.bib`: `alqahtani2024`, `bundhun2021`, `ijaz2022`,
`jorgensen2004`, `usman2018`, `ali2021`, `khan2021`, `herbsleb2001`, `shameem2018`, `kamal2020`,
`matthiesen2023`, `khan2021agile`, `javed2023`, `kitchenham2007`, `kula2022`, `kula2023`.

**[MISSING BIB]** (needed by the new Bab 1; Markdown exists in `references/md/candidates/slr-2026/`;
Crossref-verify before adding, never from memory):

| Proposed key | Study (results.md) | Used in Bab 1 for |
|---|---|---|
| `tawosi2022` | Tawosi, Moussa & Sarro 2022, ESEM | rank-correlation alignment of estimate vs actual; larger items under-estimated (21/32 projects) |
| `ahmed2026` | Ahmed 2026, FAIA (IOS Press) | rank correlation per context (Spearman, Kendall); re-estimation |
| `pasuksmit2022` | Pasuksmit, Thongtanunam & Karunasekera 2022, EMSE | estimates change after planning (only if Bab 1 mentions revision); note bib has `pasuksmit2024`, a different paper |
| `jorgensen2023` | Jørgensen 2023, IST, "Improved measurement of … estimation bias" | bias measure must match the estimate type |
| `jorgensen2025` | Jørgensen 2025, WSESE | observed error mixes skill, uncertainty, scope change, measurement error |
| `jorgensen2022?` | Jørgensen, Halkjelsvik & Liestøl 2022, IST (MMRE) | MMRE rewards under-estimation |

**Key collision to resolve first (bib planner):** the existing `jorgensen2022` is the EMSA 2022
proceedings version, which the SLR removed as a duplicate of Jørgensen 2023 IST (results.md,
"Duplicate version: 1"). The MMRE paper is also Jørgensen 2022. Recommendation: cite `jorgensen2023`
(IST) wherever `jorgensen2022` (EMSA) is now cited (Bab 3 line 79 today), retire the EMSA entry, and
give the MMRE paper a disambiguated key (e.g. `jorgensen2022mmre`; record the choice in
`consistency.yaml`). Bab 1 must not cite `jorgensen2022` until this is settled.

---

## 1. Section-by-section outline

### 1.0 Chapter opener (line 5)

- Keep as is ("Bab ini membahas latar belakang …"). No change.

### 1.1 Latar Belakang (`sec:latarBelakang`, lines 9-67)

**Purpose.** Move from GSD in general to the specific gap: at XYZ the project-level estimate-actual
gap is invisible, GSD factors are present but never fed back into estimates, and no recent study
measures how team distribution relates to the observed gap. Ends with the need statement that PP1/PP2
answer.

Paragraph plan (P = paragraph):

| # | Content points | Sources | Current lines | Action |
|---|---|---|---|---|
| P1 | GSD definition, why adopted, benefits | `alqahtani2024` | 12-14 | **Keep.** |
| P2 | GSD challenges: trust, communication, coordination; culture/language/time zone; knowledge sharing; these plausibly touch *effort estimation* (define it as the basis of capacity planning); task allocation decides who works from which site | `alqahtani2024`, `bundhun2021`, `ijaz2022` | 16-21 | **Keep.** Light edit only: line 19 "diduga berdampak" is fine (not in a PP/Tujuan). |
| P3 | XYZ case: digital wallet, ID/SG/Tiongkok; preliminary interview symptoms (language, tribal knowledge, release delays) | Lampiran wawancara N1-06, N1-11, N1-14 | 23-27 | **Keep.** This is identifikasi masalah, valid under both designs. |
| P4 | Estimation chain at XYZ: OKR estimate per project at quarter start by dev/QA leads → basis of capacity plan → tech lead allocates → allocation decides sites → definition of *komposisi tim lintas situs* → definition of *effort tambahan* (actual above initial estimate) | N1-09 | 29-36 | **Keep lines 29-34** (definitions are canonical). **Change lines 35-36**: drop "seberapa sering … muncul dan seberapa besar" (two-part). Replace with: at aggregate level over- and under-runs cancel, so the problem only shows at project level, i.e. *how closely the estimate tracks the actual across projects* (alignment) and *to which side it misses* (direction; the actual > estimate side is *effort tambahan*). |
| P5 | Symptom in PMP data: 1,536 projects, 17 teams, period; share actual > estimate; masking at aggregate (+2.2% while 51.9% under); capacity planning misses (N1-19); release rate 50% vs > 80% (N1-17, N1-18); interviewee wants allocation to match reality (N1-20, N1-21, N1-22) | Lampiran laporan effort; N1-17…22 | 38-45 | **Keep** 39, 41-45. **Change line 40** "Apabila terjadi, mediannya 5,0 orang-hari atau 66,7% dari estimasi proyek itu" (conditional size = hurdle logic). Preferred: replace by an unconditional direction statistic over all projects, *median actual/estimate* (decision 3), and optionally the pooled Spearman correlation between estimate and actual as an alignment symptom. **Dependency:** a new notebook output and a new Lampiran column (see §5). Fallback if the numbers are not ready: keep 66,7% but phrase it descriptively ("pada proyek yang realisasinya melampaui estimasi, selisihnya bermedian …"), without "apabila terjadi". Do not show cross-site vs single-site splits here: those are Bab 4 results. |
| P6 | Alqahtani's five dimensions; communication weight 0.3715; project management dimension includes estimation; XYZ symptoms match the literature | `alqahtani2024` | 47-52 | **Keep.** It frames Gambar 1.1. |
| P7 | Estimation practice at XYZ: expert judgment in orang-hari, set before task allocation, includes a buffer (process documentation); expert judgment is prone to optimism / under-estimation; no step compares initial estimate with later estimate or with actual; gap not reported per project; only team-level averaged utilisation; without feedback experience does not improve accuracy; so GSD effects never reach the estimator; estimation techniques ignore cultural, temporal, geographic aspects; GSD cost-estimation models omit extra cost drivers | `jorgensen2004`, `usman2018`, N1-19, `ali2021`, `khan2021` | 54-63 | **Keep** 54-63 (this is the root-cause argument, decision 6). Small change: line 63 `khan2021` stays as background (it was old PS3; must not be called a primary study). |
| P8 (new, replaces line 64) | **Measurement problem.** Even once XYZ compares estimate and actual, the measure matters: MMRE rewards under-estimation; the common bias measure (actual − estimate)/actual shows overrun even for perfect mean estimates; the right measure depends on what the estimate represents (most likely, median, mean, target/budget); observed error also mixes inherent uncertainty, scope change and measurement error of actuals. At XYZ the OKR estimate is documented as containing a buffer, so it is not explicitly a most-likely estimate: which gap measure fits is an open question. | `jorgensen2022mmre` [MISSING BIB], `jorgensen2023` [MISSING BIB], `jorgensen2025` [MISSING BIB]; buffer: process documentation (already cited at line 55 without a key; keep it that way) | 64 | **Change.** Line 64 ("estimasi … meleset ke dua arah …; realisasi yang melampaui estimasi awal itulah yang ditelaah penelitian ini") narrows the study to the overrun side only. New design studies both alignment and direction, so replace with P8 and a short bridge sentence: both directions are measured; the actual > estimate side is *effort tambahan*. Do **not** claim the estimate type is unknown as a fact: that is an interview probe (decision 8); state only what documentation says (buffer). |
| P9 (new, short) | **Research gap from the SLR.** A systematic review of 2021-2026 IS/SE literature (5 databases + Semantic Scholar, one snowballing round) found 9 studies measuring how the estimate-actual gap is measured and what it relates to; none relates team distribution to the observed gap. GSD estimation studies rank cost drivers by practitioner perception or propose models judged by MRE. Recent studies on issue-tracker data measure alignment by rank correlation between estimate and actual effort. Pointer to Subbab 2.x. | `kitchenham2007`; `tawosi2022` [MISSING BIB], `ahmed2026` [MISSING BIB]; `khan2021` (perception ranking) | none | **Add.** Keep it to 3-4 sentences; numbers (5,655 records, 719 screened, 9 included) belong in Bab 2, at most "sembilan studi" here. Avoid "strand A/B", "PS", "studi luar SLR". |
| P10 | Need statement: an empirical study on organisational historical data of how cross-site team composition (assignee at more than one site per project) relates to the **alignment between estimate and actual and the direction of the deviation (effort tambahan)**; basis for improving estimation practice and estimate-actual feedback in capacity planning | — | 66-67 | **Change line 66**: replace "berkaitan dengan kemunculan dan besaran \f{effort} tambahan" by the alignment + direction wording settled in §2. **Line 67**: add "umpan balik estimasi--realisasi" to tie to the root cause. |

### 1.2 Rumusan Masalah (`sec:rumusanMasalah`, lines 70-186)

**Purpose.** State the problem, show Harapan/Kenyataan/Masalah/Dampak, trace root causes with
Gambar 1.1, pick the intervention point (feedback) and the GSD variable (komposisi tim lintas situs),
and hand over to PP1/PP2.

**(a) Opening sentence (line 74).** "… tidak akurat pada lingkungan GSD: realisasi \f{effort}
melampaui estimasi awal …" → **Change** to project-level inaccuracy: actual departs from the initial
estimate at project level, and in 43,8% of projects exceeds it (effort tambahan). Keeps title link.

**(b) Tabel perumusan masalah (lines 77-90)**, 2 columns, widths 0.15 + 0.75 (keep):

| Row | Current | Action |
|---|---|---|
| Harapan (84) | estimate and allocation match real need (N1-20) | **Keep.** Optionally add "dan selisihnya dapat dipantau per proyek" only if a source supports it (N1-21 does, loosely: prediction without constant revision). |
| Kenyataan (85) | "Realisasi melampaui estimasi awal pada 43,8% proyek; apabila terjadi, mediannya 66,7% dari estimasi proyek" | **Change.** Drop "apabila terjadi …". New: 43,8% of projects over the estimate, 51,9% under, aggregate only +2,2% so the plan looks right while individual projects miss; plus the new unconditional median actual/estimate (or pooled Spearman) once computed (§5). Source: Lampiran laporan effort. |
| Masalah (86) | **Estimasi effort proyek … tidak akurat: realisasi melampaui estimasi awal.** | **Change lightly**: "tidak akurat pada tingkat proyek" + keep "realisasi melampaui estimasi awal" as the salient side. Must match the Gambar 1.1 root text word for word (gate 2 / YAML comment). |
| Dampak (87-88) | trust (N1-16); release rate 50% vs > 80% (N1-17), backlog (N1-18) | **Keep.** ("Dampak" is allowed here; the forbidden-word check only covers title, PP, Tujuan.) |

**(c) Mind map intro and five branches (lines 92-144).** Purpose: root-cause analysis on Alqahtani's
five dimensions.

- Lines 92-95 (framing by `alqahtani2024`): **keep.**
- Komunikasi (98-106): **keep.** Wording change at 101 and 104: "keselarasan informasi" → e.g.
  "konsistensi informasi", because "keselarasan" becomes the technical term for estimate-actual
  alignment (§2). Mind map item "Informasi tidak selaras" may stay (different word form) but
  prefer "Informasi tidak konsisten" for clarity.
- Koordinasi (108-115): **keep.**
- Manajemen Proyek (117-126): **keep** the feedback root cause (120-125). Optionally add one sentence
  after 123 that, without a defined gap measure matching the estimate type, any future comparison
  can mislead (`jorgensen2023` [MISSING BIB]); only if P8 is added in 1.1, and then add a matching
  mind map leaf (§4). Lines 126 `shameem2018`/`kamal2020` weights: keep (background).
- Teknologi (128-135): **keep.**
- SDM (137-143): **keep.** Line 142 already uses 43,8%; optionally add the masking fact (51,9% under,
  +2,2% aggregate) if the mind map leaf is extended.

**(d) Synthesis and focus (lines 146-171).** This is where the chapter picks its variable.

- 146-156 (all branches converge; intervention point = no estimate-actual feedback; causal chain;
  "not converting GSD into numbers is a consequence"; 43,8% is the first project-level comparison):
  **keep.** These carry decision 6.
- 158-162 (GSD factors are organisational, appear mainly in multi-site projects; composition varies
  by project; unknown when the estimate is locked): **keep.**
- 163 `herbsleb2001` (multi-site MRs slower, difference vanishes after controlling for people) and
  164 `usman2018` (larger cross-site overrun, not significant, confounded with size): **keep**, and
  add a half-sentence that both results are entangled with work size, which is why Bab 3 checks
  size class. Change "mekanismenya ditelaah pada Bab 2" to point to the new Bab 2 theory subsection.
- **Add** after 164: the SLR result (P9) in one sentence if not placed in 1.1 ("tinjauan sistematis
  2021-2026 tidak menemukan studi yang …", Subbab 2.x). Place it **either** in 1.1 P9 **or** here,
  not both. Recommendation: 1.1 P9 (gap belongs to the background), and here only a back-reference.
- 165-167 (composition derivable from PMP/Jira assignee + site; 24,9% multi-site; 13 of 17 teams):
  **keep.** "13 dari 17 tim" now matters twice: it is also the n of the paired Wilcoxon test. Do not
  mention the test here.
- 168: "menelaah bagaimana komposisi itu berkaitan dengan kemunculan dan besaran \f{effort}
  tambahan" → **change** to alignment + direction wording (§2).
- 169 (`jorgensen2004` task-relation-oriented feedback): **keep**; it fits the new design even
  better (per-team alignment and direction by composition is exactly task-relation feedback).
- 170 (PP2 turns the feedback into practice): **change** to name both inputs of PP2: the PP1 findings
  and a gap measure that fits the estimate type (Jørgensen).
- 171 (task allocation and HRM are context, not analysed): **keep.**

**(e) Figure block (lines 173-186).** Keep placement, caption and keterangan; regenerate if YAML
changes (§4). The `% Catatan konversi` comments at 173-176 and 213-214 can stay or be dropped
(plumbing).

### 1.3 Pertanyaan Penelitian (`sec:pertanyaanPenelitian`, lines 189-201)

- Lead-in 193: "… persoalannya pada tingkat proyek, yaitu realisasi yang melampaui estimasi awal …"
  → **change** to "selisih estimasi-realisasi pada tingkat proyek, baik keselarasannya maupun arahnya".
- Line 196 (commented, struck-out old RQ): may be deleted (plumbing).
- 199-200: replace with PP1, PP2 in §2. Exactly two items.

### 1.4 Tujuan Penelitian (`sec:tujuanPenelitian`, lines 204-212)

- 210-211: replace with Tujuan 1, Tujuan 2 in §2. Same concepts as the PPs (gate `rq_tujuan_concepts`).
- Optional closing sentence in the house style of the example KA ("Hasil akhir penelitian ini
  adalah …"): the two outputs are (1) evidence on the relation of composition with alignment and
  direction, (2) a recommendation for an estimate-actual feedback with a fitting gap measure.

### 1.5 Manfaat Penelitian (`sec:manfaatPenelitian`, lines 217-233)

- Teoretis a (225): **change.** Drop "kemunculan dan besaran". New content: first evidence, on
  organisational project data, on how team distribution relates to the observed estimate-actual gap,
  a question the 2021-2026 literature leaves open (Bab 2); context ID/SG/Tiongkok.
- Teoretis b (226): **keep** (mechanisms: communication, coordination).
- Teoretis c (**new, optional**): an industrial application of matching the gap measure to the
  estimate type (`jorgensen2023`), extending story-point alignment analysis (`tawosi2022`,
  `ahmed2026`) to orang-hari project estimates. Keep modest.
- Praktis a (230): **keep.**
- Praktis b (231): **keep**, add "dengan ukuran selisih yang sesuai dengan jenis estimasi OKR".

### 1.6 Ruang Lingkup (`sec:ruangLingkup`, lines 236-246)

Gate 2 requires the exact unit "proyek OKR" and the exact period phrase "triwulan ketiga 2024 hingga
triwulan kedua 2026" in this section.

1. Item 1 (242): **keep** (object = effort estimation at XYZ; initial OKR estimate).
2. Item 2 (243): **keep** (PMP/Jira export, Epics, membership data, period, proyek OKR as unit).
3. **New item**: the analysis compares cross-site and single-site projects within the same team and
   describes association, not cause; teams without both kinds of project are described but not
   paired. (No test names here; "Wilcoxon" belongs in Bab 3.)
4. Item 3 (244): **keep** (task allocation and HRM are context).
5. Item 4 (245): **keep under mixed methods**, reword to "wawancara konfirmasi dengan empat peran
   (Tech Lead, Senior Engineer, Project Manager, Product Manager)"; see §6 for quantitative only.
6. **Optional new item**: the literature review covers IS/SE studies 2021-2026; older GSD works are
   used as background theory. Only if the pembimbing expects scope of the SLR in Bab 1; the examples
   do not do it, so default: omit.

### 1.7 Sistematika Penulisan (`sec:sistematika`, lines 250-269)

- Bab 1 (257): keep.
- Bab 2 (260): **change.** Drop "beserta studi terkait utama di luar tinjauan sistematis" (old
  structure). New: teori terkait; tinjauan literatur sistematis 2021-2026 (metode dan hasil);
  penelitian sebelumnya; sintesis tentang pengukuran selisih estimasi-realisasi; kerangka teoretis
  (proposisi P1, P2). Align wording with the Bab 2 planner's section titles.
- Bab 3 (263): **change** "model analisis" to whatever the Bab 3 planner names the section (likely
  "rancangan analisis dan operasionalisasi variabel"), so the word "model" does not suggest the old
  regression design.
- Bab 4 (266): **change** to: results on alignment and direction by composition, the size-class check
  and the supplementary robustness check, the confirmation interviews, and the discussion against
  PP and the kerangka teoretis.
- Bab 5 (269): keep.

---

## 2. PP1, PP2, Tujuan 1, Tujuan 2 (substance in English) and alignment

**Terms to settle with the author** (then add to `consistency.yaml` with the reason):

- alignment → **"keselarasan estimasi dan realisasi"** (rank agreement of estimate and actual across
  projects of a team). Alternative: "kesesuaian". Reword the communication uses of "keselarasan" in
  1.2 (lines 101, 104) to avoid two meanings.
- direction of the deviation → **"arah selisih estimasi--realisasi"** ("selisih" already used in Bab 1
  lines 58, 156 and in the draft's "ukuran selisih estimasi--realisasi").
- measures of the gap → **"ukuran selisih estimasi--realisasi"** (from `draft-pp-tujuan.md`).
- *effort tambahan* stays the name of the actual > estimate side (= under-estimation direction).
- relation word stays **"keterkaitan"**; never "pengaruh", "memengaruhi", "dampak" in PP/Tujuan/title.

**PP1 (substance).** How is cross-site team composition associated with (a) the alignment between the
OKR effort estimate and actual effort, and (b) the direction of the estimate-actual deviation, in
particular the occurrence of *effort tambahan* (under-estimation), in OKR projects of GSD teams at XYZ?

- Must contain: "keterkaitan", "komposisi tim lintas situs", "keselarasan", "arah", "effort tambahan".
- Must not contain: "kemunculan", "besaran", any model/test word, "pengaruh".

**PP2 (substance).** How can the PP1 findings, together with measures of the estimate-actual gap that
the literature shows to fit the type of estimate, be used as estimate-actual feedback to improve
*effort estimation* practice in team capacity planning at XYZ?

- Follows draft alternative **B** ("sebagai umpan balik"), because decision 4 names the feedback and
  it ties PP2 to the root cause (decision 6, line 149). Must contain: "ukuran selisih
  estimasi--realisasi", "umpan balik", "effort estimation", "perencanaan kapasitas".

**Tujuan 1.** To analyse the association of cross-site team composition with the alignment between
estimate and actual effort and with the direction of the deviation (*effort tambahan*) in OKR projects
at XYZ, using historical PMP/Jira data.

**Tujuan 2.** To formulate recommendations for improving *effort estimation* practice in team capacity
planning at XYZ, in the form of an estimate-actual feedback, based on the Tujuan 1 findings as
interpreted through confirmation interviews and on gap measures that fit the type of estimate
according to the literature.

**Alignment chain.**

| PP | Tujuan | Proposition (Bab 2) | Evidence / method (Bab 3) | Answered in |
|---|---|---|---|---|
| PP1 (a) keselarasan | T1 | **P1 keselarasan**: alignment is lower in cross-site projects than in single-site projects | Spearman ρ estimate vs actual per team, separately for cross-site and single-site projects; paired across the ~13 teams with both; Wilcoxon signed-rank + effect size; size-class check | Bab 4 results; Bab 5 conclusion 1 |
| PP1 (b) arah / effort tambahan | T1 | **P2 arah**: under-estimation is more frequent and stronger in cross-site projects | per team and group: share of projects with actual > estimate, median actual/estimate; same paired test + effect size; size-class check | Bab 4; Bab 5 conclusion 1 |
| PP2 | T2 | none (PP2 is design/interpretation); draws on candidate mechanisms and the Jørgensen measurement synthesis | confirmation interviews (estimate type: most likely / target / budget; revision after OKR plan), measure selection per Jørgensen 2023, recommendation design | Bab 4 discussion and recommendation; Bab 5 conclusion 2, saran |

Gate change implied (for the gate planner, not edited here): `alignment.rq_tujuan_concepts` replaces
`'kemunculan'`, `'besaran'` with `'keselarasan'`, `'arah'`, `'umpan balik'`,
`'ukuran selisih estimasi--realisasi'` (plain-text form as the script sees it);
`title_constructs` unchanged.

---

## 3. Every place that relies on the two-part framing or the old SLR

Two-part / hurdle framing ("kemunculan dan besaran", "apabila terjadi", "seberapa sering … dan
seberapa besar"):

| Line | Current text (quote) | Replacement |
|---|---|---|
| 35-36 | "Persoalannya baru tampak pada tingkat proyek, yaitu seberapa sering \f{effort} tambahan muncul dan seberapa besar." | project level: how closely estimates track actuals (keselarasan) and to which side they miss (arah; the over side = effort tambahan) |
| 40 | "Apabila terjadi, mediannya 5,0 orang-hari atau 66,7\% dari estimasi proyek itu." | unconditional median actual/estimate over all projects (new number), or descriptive conditional phrasing as fallback |
| 64 | "… realisasi yang melampaui estimasi awal itulah yang ditelaah penelitian ini." | both directions are measured; P8 measurement paragraph |
| 66 | "… berkaitan dengan kemunculan dan besaran \f{effort} tambahan." | "… dengan keselarasan estimasi dan realisasi serta arah selisihnya (effort tambahan)" |
| 85 | "apabila terjadi, mediannya 66,7\% dari estimasi proyek" | 43,8% over / 51,9% under / +2,2% aggregate; new unconditional statistic |
| 168 | "… berkaitan dengan kemunculan dan besaran \f{effort} tambahan." | same as 66 |
| 199 | PP1 "… dengan kemunculan dan besaran \f{effort} tambahan …" | new PP1 (§2) |
| 210 | Tujuan 1 "… dengan kemunculan dan besaran \f{effort} tambahan …" | new Tujuan 1 (§2) |
| 225 | Manfaat teoretis a "… dengan kemunculan dan besaran \f{effort} tambahan pada proyek GSD …" | new Manfaat a (§1.5) |
| 263 | Sistematika Bab 3 "… model analisis …" | Bab 3 planner's section name |
| Lampiran `appendix:laporanEffort` | "kedua kolom median dihitung hanya atas proyek yang memiliki \f{effort} tambahan" (conditional columns) | add an unconditional median actual/estimate column; Bab 1 cites that one |

Old SLR (PS1-PS5, Ersoy as PS1, Kasastra, "studi luar SLR"): **Bab 1 never names PS codes, Ersoy or
Kasastra** (checked by grep). Indirect dependencies:

| Line | Dependency | Replacement |
|---|---|---|
| 260 | Sistematika Bab 2: "… penelitian sebelumnya yang relevan beserta studi terkait utama di luar tinjauan sistematis …" | new Bab 2 structure (§1.7) |
| 63 | `khan2021` (old PS3) | stays as background on GSD cost drivers (perception-based); do not label it a primary study; also usable in P9 as "ranks cost drivers by perception" (results.md RQ-A) |
| 56, 164 | `usman2018` (old PS4) | stays as background evidence (under-estimation dominant; cross-site overrun not significant, size-confounded) |
| 163 | `herbsleb2001` (old "studi luar SLR"; basis of old P1) | stays as background; "mekanismenya ditelaah pada Bab 2" must point to the new theory subsection, not to `sec:studiLuarSlr` |
| none | no SLR gap statement at all | add P9 (SLR 2021-2026: no study relates team distribution to the observed gap) |

---

## 4. Gambar 1.1 (`diagrams/analisis-akar-masalah.yaml`) and title / abstract

**Gambar 1.1.** Nothing in the YAML uses the two-part framing or the old SLR; all literature leaves
(`jorgensen2004`, `ali2021`, `shameem2018`, `kamal2020`, `khan2021agile`, `javed2023`,
`matthiesen2023`) stay as background. Changes are small and must mirror the prose (YAML comment rule):

1. `root.title` "Estimasi \f{effort} yang menjadi dasar perencanaan kapasitas tidak akurat: realisasi
   melampaui estimasi awal" → add "pada tingkat proyek" so it matches the new Masalah row word for
   word. Keep the overrun clause (title link).
2. Komunikasi › "Informasi tidak selaras" → "Informasi tidak konsisten" (frees "keselarasan").
3. SDM › "Perencanaan kapasitas sering meleset (N1-19); 43,8\% proyek melampaui estimasi awal (data
   PMP)" → optionally add "; agregat hanya +2,2\%" to show masking. Check leaf width (4.75 cm) in the
   preview.
4. Manajemen Proyek, **optional new leaf**, only if 1.1 P8 and the 1.2 sentence are written:
   "Estimasi OKR memuat penyangga; ukuran selisih yang sesuai jenis estimasi belum ditetapkan" with
   `cite: [jorgensen2023]` (needs bib first; the gate requires every diagram `\textcite` key to be
   cited in the chapter text). Do not style it `key`; the orange key node stays the feedback node.
5. Regenerate with `.venv/bin/python karya-akhir/diagrams/build_diagrams.py analisis-akar-masalah
   --preview`; never edit `assets/diagrams/analisis-akar-masalah.tex`.

**Title.** **Keep** (`settings.tex` line 12 and English line 14). Reasons: both gate constructs
("komposisi tim lintas situs", "effort tambahan") stay central; "Keterkaitan" stays the relation word;
the title names no model; *effort tambahan* is the direction side of PP1 and P2. The alignment part
(P1) is not in the title, which is acceptable because the title already scopes the object as
*Effort Estimation* (alignment of estimate and actual is an estimation-accuracy property). Only if the
pembimbing asks for alignment to be named would a change be warranted, e.g. adding "Keselarasan
Estimasi" to the subtitle; not recommended (longer title, no gain).

**Abstract.** Still `\todo` in `thesis.tex` lines 33-42: nothing to rewrite now. When written (after
Bab 4), it must describe alignment (rank correlation per team) and direction, the paired comparison
across teams, the supplementary robustness check, and the PP2 recommendation; no "dua bagian", hurdle,
"kemunculan dan besaran". Keywords (line 36, 43): keep the first four; "metode campuran" / "mixed
methods" depends on §6.

---

## 5. Cross-chapter dependencies and the problems Bab 1 states

### Problems (masalah) stated in Bab 1

- **M1 (symptom).** Project-level OKR effort estimates, the basis of quarterly capacity planning, are
  inaccurate: actual departs from the estimate in both directions, 43,8% of projects exceed it
  (effort tambahan), and the aggregate (+2,2%) hides this. *Impacts: release rate 50% vs > 80%,
  carry-over, lower stakeholder trust (stated as Dampak, not resolved by the research).*
- **M2 (root cause).** There is no estimate-actual feedback at project level: no process step compares
  the initial estimate with later estimates or the actual; only team-level averaged utilisation is
  monitored; so estimators never see which projects miss or what accompanies the miss.
- **M3 (process order).** The estimate is fixed at OKR alignment before the tech lead allocates tasks,
  so cross-site composition is unknown when estimating and the buffer is not differentiated by GSD
  factors.
- **M4 (consequence).** GSD factors present at XYZ (language, culture, coordination across sites,
  tribal knowledge) are not converted into the estimate; existing techniques do not consider them.
- **M5 (measurement).** It is not defined how the estimate-actual gap should be measured at XYZ; common
  measures are biased and the right one depends on the type of estimate, while the OKR estimate
  contains a buffer, so it is not plainly a most-likely estimate.
- **M6 (knowledge gap).** No 2021-2026 study measures how team distribution relates to the observed
  estimate-actual gap; GSD estimation studies rest on practitioner perception, and earlier evidence
  (Herbsleb 2001, Usman 2018) is entangled with size and people involved.

### What Bab 2 must deliver (theory) and Bab 3 (method) for each M

| M | Bab 2 must deliver | Bab 3 must deliver |
|---|---|---|
| M1 | effort estimation basics, accuracy vs bias, alignment as rank agreement (Tawosi 2022, Ahmed 2026); under-estimation tendency of expert judgment (Jørgensen 2004, Usman 2018 as background) | operational definitions: estimate, actual, effort tambahan (actual > estimate, orang-hari, man-day gloss once), alignment, direction; unit proyek OKR; period; descriptive table that reproduces 43,8 / 51,9 / +2,2 and the new unconditional median ratio |
| M2 | expert-judgment feedback theory: task-relation-oriented feedback (Jørgensen 2004) | PP1 outputs designed as that feedback (per team, by composition); PP2 recommendation format (what a PMP feedback view shows) |
| M3 | GSD task allocation and why composition matters (Ijaz 2022; Alqahtani 2024; background GSD works) | composition operationalised from assignee + site after allocation; argument why it cannot be in the estimate; 13 of 17 teams with both kinds of project |
| M4 | GSD challenges and candidate mechanisms (communication, coordination, number of people, knowledge) as literature-only constructs; P1, P2 directions derived from literature | interview probes on mechanisms (K-codes) under mixed methods; mapping of mechanisms to interpretation in Bab 4 |
| M5 | dedicated synthesis subsection on measuring estimation error and bias (Jørgensen et al. 2022 MMRE, Jørgensen 2023, Jørgensen 2025); estimate-type ↔ measure matching | choice of direction measure (median actual/estimate; (actual − estimate)/estimate, never /actual); interview probe on OKR estimate type and revisions after the OKR plan (decision 8); rule for what happens if the estimate turns out to be a target/budget |
| M6 | new SLR: protocol, flow, 9 included studies, strand A empty = gap, in-depth studies (Tawosi, Pasuksmit, Ahmed); Herbsleb 2001 and Usman 2018 as background with their size/people confound | size-class check; within-team pairing; Wilcoxon signed-rank with effect sizes and an honest low-power statement; regressions (notebooks 06-08) as disclosed supplementary robustness check |

### Other dependencies

- **Bab 2** must define P1 = keselarasan and P2 = arah with the `\bo{P1 …}` / `\bo{P2 …}` pattern (the
  gate parses `\bo{P\d`), and its PP paraphrase (current bab2.tex line 439, "kemunculan dan besaran")
  must follow the new PP1/PP2. Bab 2 must still contain the background works Bab 1 cites
  (`herbsleb2001`, `usman2018`, `khan2021`, `ali2021`, `jorgensen2004`, `alqahtani2024`, `ijaz2022`)
  so Gate 1 can trace them. Bab 2 must not reference Bab 3+ labels.
- **Bab 2** needs a stable label for the SLR result subsection (and the measurement synthesis) so Bab 1
  P9 and 1.2 can `\ref` it; and the theory subsection that replaces `sec:studiLuarSlr` for line 163.
- **Bab 3** must keep `sec:tahapPembersihanData` (Bab 1 line 39) and Lampiran
  `appendix:laporanEffort`, `appendix:wawancara`; must state the same period, sites, unit and the
  1.536 / 17 / 24,9% / 13-of-17 figures.
- **Data:** the unconditional median actual/estimate (and, if used, the pooled Spearman ρ) over the
  1.536 projects must come from a notebook (new 09, or an addition to 05) and be added to the Lampiran
  laporan effort table, before Bab 1 cites it.
- **Bib:** add the [MISSING BIB] entries and resolve the `jorgensen2022` collision (§0) before
  penulis-naskah writes P8/P9.
- **Gates:** update `consistency.yaml` (`rq_tujuan_concepts`; new term rules for "keselarasan",
  "arah selisih", "ukuran selisih estimasi--realisasi"; maybe a rule flagging "kemunculan dan besaran"
  / "apabila terjadi" in all files); refresh the traceability workbook for any new Bab 1 claims
  (Tawosi, Ahmed, Jørgensen 2023/2025).
- **Bab 4/5:** answer PP1 by alignment + direction, PP2 by the feedback recommendation; Bab 5
  conclusions numbered to match PP1, PP2.

---

## 6. If the author picks quantitative only

| Place | Mixed methods (default) | Quantitative only |
|---|---|---|
| PP2 (§2) | findings + literature measures, used as feedback | unchanged in substance; recommendation grounded only in PP1 results, the literature and process documentation |
| Tujuan 2 (line 211) | "… yang ditafsirkan melalui wawancara konfirmasi …" | drop the interview clause; gate pairing PP2 ↔ T2 still holds |
| 1.1 P8 / M5 | estimate type to be confirmed by interviews (Bab 3 probe) | estimate type taken from process documentation only; Bab 3 must say which measure is used and why under that uncertainty (report both a mean-type and a median-type measure) |
| Ruang Lingkup item 4 (245) | interviews with four roles confirm the interpretation | replace with a limitation: interpretation and recommendations are not validated with practitioners |
| Manfaat teoretis b (226) | mechanisms interpreted with practitioners | "mekanisme kandidat" stays literature-only; say so |
| Sistematika Bab 3 (263) | includes instrumen penelitian (interview guide) | instrumen = data extraction and analysis specification; ethics limited to data handling |
| Sistematika Bab 4 (266) | includes confirmation interviews | drop |
| Keywords (`thesis.tex` 36, 43) | "metode campuran" / "mixed methods" | e.g. "data historis proyek" / "historical project data" or "studi kasus kuantitatif" |
| Gambar 1.1, Latar Belakang P3/P5, Tabel 1.1 | N1-xx codes from the preliminary interview | **unchanged**: the preliminary interview is problem identification, not a research strand |
| Decision 8 probes | needed before 23 Nov | not needed; the `notes/traceability/` workbook and Tabel 3.15 are dropped or moved to an appendix |

Nothing else in Bab 1 changes between the two designs: PP1, Tujuan 1, M1-M6, the title and the
mind map are design-independent.
