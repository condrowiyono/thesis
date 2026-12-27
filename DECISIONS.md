# Decisions

The confirmed decisions of the Karya Akhir: the only source for what the study is and how it is done. Each item
is the current decision only. When the author settles a new point, change the item in place; do not add history,
dates or superseded versions. Terms that the manuscript must or must not use are enforced by Gate 2
(`karya-akhir/gates/consistency.yaml`).

## 1. Case and framing

- Mixed-methods case study at a digital-wallet company, anonymised as **XYZ** everywhere in the manuscript.
- Mixed-methods design: **sekuensial eksplanatori** (*explanatory sequential*, Creswell and Creswell 2018, p. 44):
  the quantitative analysis comes first and is the main study (QUAN -> qual); the interviews are the supporting
  study. Interviewees judge whether the findings match practice in their teams and explain the cross-site deviation
  (their responses may support, contradict or correct a finding), and they assess the draft recommendation. The two
  kinds of data are integrated in the Pembahasan. The two interview stages (8 and 9) keep the name Wawancara
  Konfirmasi; the manuscript does
  not say the interviews "mengonfirmasi jawaban PP1". Directed content analysis leans towards supporting evidence
  (Hsieh and Shannon 2005), which Subbab 3.5 states. Named in Subbab 3.1 and Tabel 3.1.
- Teams work across three sites: Indonesia, Singapura and Tiongkok (one-hour time-zone gap), under a hybrid,
  non-Scrum process. Subbab 1.1 (only there) first describes the practice with sourced facts only (work runs per
  project from planning to release, N1-01; quarterly planning and the estimate locked up front as the plan-driven
  elements; daily stand-up, Lampiran 1 butir 2, as the agile element), then classifies it as a hybrid development
  approach with Kuhrmann et al. (2017, ICSSP, DOI 10.1145/3084100.3084104, Crossref-checked; the citation sits on the
  definition only). Facts without a source in the appendices or documents are not written: who proposes and selects
  projects, one *Tech Lead* and one *Product Manager* per project, no sprints. Not "waterfall", not "Agile".
- At the start of each triwulan, every OKR project is estimated in **orang-hari** by expert judgement
  (*Tech Lead* and *QA Lead*) at the *OKR Alignment*, and the estimate is locked before tasks are
  allocated. The process documentation estimates three times (*OKR Alignment*, feasibility study, task
  scheduling); only the first estimate is used for P1 and P2. The *Epic* estimate appears only in the §5
  description of where the P2 gap arises.
- The study states **keterkaitan** (association), never cause and effect.
- Title: *Keterkaitan Estimasi dan Realisasi Effort pada Tim Lintas Situs di Perusahaan Dompet Digital*. One
  title, no subtitle, no colon, no acronym, no XYZ. The title follows Tawosi dkk. (2022): the relationship between
  the estimate and the actual effort in a context. Korelasi and konsistensi are the two sides of that relationship
  (Bab 3), not part of the title.

## 2. Problem chain (Bab 1)

- Core problem: estimasi proyek OKR tidak akurat (the same wording in Tabel 1.1, the Bab 1 text and the root of
  Gambar 1.1; the per-project view is set out in Subbab 1.1). The core problem does not contain its root
  cause.
- Exactly one akar masalah, the last leaf of the manajemen proyek branch of Gambar 1.1: deviasi realisasi terhadap
  estimasi pada proyek lintas situs tidak pernah diukur. The same wording closes the analisis akar masalah, the 5 Whys
  check and the pernyataan masalah.
- Chain to the akar masalah: core ← manajemen proyek ← kebutuhan tenaga kerja proyek lintas situs sulit dihitung
  (N1-15) ← beban koordinasi lintas situs tidak diperhitungkan saat estimasi dikunci ← akar masalah. A second
  chain under the same box: pekerjaan satu proyek terpecah di beberapa situs (N1-09) ← komunikasi antarsitus
  terkendala sehingga proyek mundur (N1-08) ← diskusi teknis didominasi bahasa Mandarin (N1-06). The praktik
  estimasi chain (angka yang dikunci terlalu optimistis, N1-22 ← proyek yang meleset tidak terlihat, data PMP ←
  pemantauan hanya memakai rata-rata tenaga kerja tim, N1-19) reinforces the akar masalah: team averages keep
  the deviation of cross-site projects hidden.
- Subbab 1.2 has no sub-subsections, only paragraphs, in three steps: masalah inti (Tabel 1.1, one row: harapan N1-20/N1-21, kenyataan from PMP data and
  N1-17), analisis akar masalah (Gambar 1.1, one paragraph per branch, the reasons for choosing the akar masalah,
  then a 5 Whys check in Tabel 1.2 `tab:limaWhys` that reaches the same akar masalah) and pernyataan masalah.
- Subbab 1.1 is case-first: the release-rate symptom (N1-17 to N1-19), where the plan comes from, the two readings
  of the same plan (team totals look close, projects miss), the cross-site factor with its literature (Herbsleb
  2001, Britto 2014, Pasuksmit 2024), then what the study does. Bab 1 makes no research-gap claim; the gap is
  stated in Bab 2 (Sintesis dan Celah Penelitian).
- The first-level branches of Gambar 1.1 follow four of the five themes of reasons for inaccurate estimates in
  Pasuksmit et al. (2024), cited in the Bab 1 text and under each branch name in the figure, e.g. "Kualitas
  Informasi (Pasuksmit dkk., 2024)":
  kualitas informasi (N1-15, N1-10), faktor tim (N1-11, N1-13), praktik estimasi (N1-22, data PMP, N1-19;
  feedback per Jørgensen 2004 in the text only), manajemen proyek (N1-15, N1-09, N1-08, N1-06 and the akar
  masalah; communication overhead in distributed teams). Every box under a branch is a problem observed at XYZ,
  worded negatively, with its evidence. The fifth theme, pengaruh bisnis (bidding or timeline pressure), is left
  out: the transcript has no evidence of it. All branches sit to the right of the root (up to four levels under
  manajemen proyek). Every box is white (no colour coding); the akar masalah box carries the bold title "Akar
  masalah" and a darker border.
- The problem description uses figures from the PMP data on the 1,690 completed projects that pass S1–S3 (Bab 1 does
  not depend on S4–S5 or on the site matching of Bab 3, so it gives no satu/lintas situs split), not the single-team snapshot
  in the transcript (the 6% team overrun of N1-19 is not used in Bab 1): per-project deviasi against the team total, per team with at least 10 projects (no team–triwulan
  breakdown). One threshold for every figure, from Usman et al. (2015, Table 4): an error below 25% is acceptable
  accuracy, 25% or more is a potential concern. Deviasi = realisasi / estimasi − 1, per project and, for a team, on
  the summed realisasi and estimate. A project "meleset" when its realisasi is 25% or more above or below its
  estimate. The figures are computed in notebook 01, section "Angka latar belakang Bab 1".

## 3. Research questions, objectives, propositions

- PP1: Bagaimana keterkaitan komposisi tim lintas situs dengan korelasi dan konsistensi estimasi proyek OKR di
  perusahaan XYZ?
- PP2: Rekomendasi apa yang dapat diberikan untuk memperbaiki estimasi *effort* di perusahaan XYZ berdasarkan
  keterkaitan tersebut?
- Tujuan 1 analyses the association of PP1 on historical PMP/Jira data; Tujuan 2 formulates a recommendation for
  the estimasi *effort* practice at the *OKR Alignment*, where the estimate is made and locked: per-project
  estimate–actual feedback, built from the PP1 findings and confirmed in the interviews.
- The analysis follows the three steps of Tawosi et al. (2022):
  1. **Proksi** (Tawosi RQ1): how far realisasi stands for effort actually spent. With no logged time there is no
     ground truth, so this step checks the proxy in three ways: internal consistency (criterion S3); whether
     realisasi was changed after development started (Jira *Epic* changelog: a project counts as not changed when no
     *Epic* had its Total effort fields changed after that *Epic* entered Developing, so realisasi is still the number
     filled before the work; projects with no *Epic* that entered Developing are not counted; share per group); and
     how realisasi is filled and updated, asked in the interviews (K1). It is not a validation.
  2. **Korelasi estimasi–realisasi** (Tawosi RQ2): computed per group (satu situs, lintas situs), then compared.
  3. **Konsistensi estimasi** (Tawosi RQ3): against the garis ideal (ratio realisasi/estimasi = 1), computed per
     group, then compared. The direction of misestimation (too low or too high) is read inside konsistensi,
     relative to the estimate (Jørgensen 2023).
- Korelasi and konsistensi are the two properties of the estimate; proksi is a check on realisasi, not a property.
- P1 (korelasi): the estimate–actual correlation is lower in cross-site projects than in single-site projects.
- P2 (konsistensi): in cross-site projects, actual effort lies above the estimate more often and further than in
  single-site projects.
- Both propositions are tentative; they are propositions, not hypotheses.
- Alur Penelitian (Subbab 3.2, Gambar 3.1): ten stages, one subbab 3.2.n each, a stage that answers one PP names it in its title (stages 4, 5, 8: PP1; 6, 9: PP2); stages 1, 2, 3, 7 and 10 carry no PP label. The
  figure shows that the answer to PP1 feeds PP2: stages 4, 5 and 8 belong to PP1, stages 6 and 9 to PP2, and the
  confirmed findings of stage 8 are an input of stage 9. The label "(PP1, PP2)" is not used.
  1. Identifikasi Masalah: interview with N1 and document study → core problem, akar masalah, PP. It is
     a stage of the Alur, not part of Subbab 3.4, as in all five example theses.
  2. Tinjauan Literatur Sistematis: the SLR of §7.
  3. Penyusunan Kerangka Teoretis: P1, P2 and the candidate mechanisms.
  4. Pengumpulan dan Penyiapan Data Historis Proyek OKR (PP1): §4 → the sampel.
  5. Analisis Korelasi dan Konsistensi (PP1): the three steps above and the decision rule (§5) as one stage; each
     step is set out in Subbab 3.5.
  6. Penyusunan Rancangan Rekomendasi (PP2): from the P1/P2 verdicts and the umpan balik of the kerangka. This is
     the only stage that drafts the recommendation.
  7. Penyusunan dan Uji Keterbacaan Panduan Wawancara: guide items from Bab 2 sources; the readability
     check is part of this stage. Gambar 3.1 shows it as the one decision of the figure, "Panduan mudah
     dipahami?": tidak → back to stage 7, ya → stage 8 (as Amanda and Wahyu). Two readers, listed in Bab 3
     (`tab:pembacaUji`): UK-1, an academic at a private university who has also worked more than 10 years at a
     multinational company, kept anonymous (no university, city or company named); UK-2, a *Lead Project
     Manager* at XYZ with 5 years of experience, mainly in cross-site development, who is not one of N1–N4.
     The example theses used 5 readers (Chandra, Wahyu) or did not state a number (Amanda); two suffice here
     because the instrument is a seven-question interview guide, not a distributed questionnaire.
  8. Wawancara Konfirmasi Temuan (PP1): N1–N4 respond to the quantitative findings (K1–K6, §6). Output: the
     confirmed findings, which complete the answer to PP1.
  9. Wawancara Konfirmasi Rancangan Rekomendasi (PP2): N1–N4 assess the draft recommendation (K7). After all four
     interviews the draft is adjusted, not drafted again: parts resting on findings not confirmed in stage 8 are
     removed and the K7 changes applied. Output: the final recommendation (as Wahyu's Konfirmasi Rekomendasi).
     Stages 8 and 9 are held in the same interview session, one round at the end of data collection, after stages
     5 and 6; the figure separates them by what each answers. In Subbab 3.5 Penyusunan Rekomendasi (the draft) comes
     before Analisis Wawancara (which ends with the adjustment). Subbab 3.5.5 carries one plain flowchart (diagram alir, not an activity diagram) of how
     the recommendation is formed (`fig:penyusunanRekomendasi`, from `diagrams/penyusunan-rekomendasi.yaml`): verdicts
     and findings, the gap at *OKR Alignment*, the draft, K7, one decision per part of the draft (its finding
     confirmed?), the final recommendation. Bab 4 gets no such figure. Basis of each step: the form of the draft from Jørgensen (2004); the confirmation with the
     narasumber from Runeson and Höst (2009: results reviewed by case subjects raise validity); the remove-or-adjust
     rule is the researcher's own and is not attributed to a source.
  10. Penarikan Kesimpulan dan Saran: from the P1/P2 verdicts, the confirmation results and the final
     recommendation.

## 4. Data and measures

- Source: PMP/Jira export of December 2026, triwulan ketiga 2024 hingga triwulan kedua 2026. Unit of analysis:
  proyek OKR; a carried-over project counts in its current triwulan. Two fields come from elsewhere, matched by
  Jira key: project status from a PMP status query of December 2026 (projects with an estimate and a realisasi),
  otherwise from the July 2026 export; assignees before triwulan keempat 2025 from the July 2026 export.
- Estimate: sum of all role estimates of type TECH on the OKR page, in orang-hari (*man-day*, glossed once in
  Studi Dokumen, `sec:studiDokumen`). TECH holds the developer and tester roles, including rows with an empty role
  field whose label names a developer or tester role. *Product Manager* and business roles (type BUSINESS) are excluded because the
  actual does not hold them.
- Realisasi: scheduled effort of all *Epic*s of the project in PMP, the field Actual Effort, which equals the sum
  of the FE, BE, QA and native effort of the *Epic*s. PMP still edits it after a project closes, so it is taken as
  of the export date. It is a proxy of effort actually spent, not a timesheet, and no logged time exists to
  validate it: step 1 checks it (§3) and it is stated as a limitation.
- Komposisi tim lintas situs: derived from the developer and tester assignees of every *Epic* of a project. Each
  assignee is matched to a person in the current team-membership data by four ordered rules (full e-mail, e-mail
  local part, exact name, name as local part); a multiple match is kept only when all candidates share one site,
  and an assignee with no match is dropped. A person's site is the current membership location, so moves during
  the period are not observed. A project is lintas situs when its assignees, each counted once, come from two or
  more sites; otherwise satu situs. The indicator is dichotomous and coarse (Nguyen-Duc et al. 2015). Task
  allocation, HR management and communication load are not measured per project; they are context and candidate
  mechanisms probed in the interviews.
- Inclusion criteria, applied in order, each excluded project recorded with the first criterion it fails:
  - S1 Data dapat dipakai: triwulan up to Q2 2026; record not deleted; its team–triwulan has at least one project
    with realisasi > 0; no duplicate rows; no placeholder values ≥ 9,999.
  - S2 Proyek selesai: status staging, UAT, regression, delivering, live testing or done (as Tawosi et al. 2022
    keep only addressed issues).
  - S3 Estimasi dan realisasi tercatat: both > 0; at least one *Epic*; realisasi within 10% of the sum of the FE,
    BE, QA and native effort of its *Epic*s; no *Epic* shared with another project.
  - S4 Situs *assignee* diketahui: at least one assignee, every assignee matched to a person with a known site.
  - S5 Dua *assignee* atau lebih: a one-person project can only be single-site (Herbsleb et al. 2001), so it has
    no cross-site counterpart. Notebook 02 keeps a note that the 256 projects dropped here also differ from the
    single-site projects of the sampel in korelasi and konsistensi; the manuscript does not report it.
- Sampel: projects passing S1–S5, one sample for P1, P2 and every description; the terms sampel utama and
  sampel pembanding are not used.
- No project is excluded for its ratio realisasi/estimasi: trimming on the ratio would remove the largest
  misestimates that korelasi and konsistensi measure. As a sensitivity analysis, korelasi and konsistensi are
  repeated without projects whose ratio lies outside 1/20–20. A second sensitivity analysis repeats them only on
  projects whose realisasi was changed after development started (proxy check, second method). Neither changes a
  verdict.
- Teams and projects get random codes (fixed seed); the code map stays outside the repository.

## 5. Decision rule

| Step and proposition | Per group (satu situs, lintas situs) | Comparison | Test |
|---|---|---|---|
| 2 Korelasi, P1 | Spearman ρ (tie-corrected), Cohen labels | Δρ = ρ_satu − ρ_lintas | permutation test stratified by team |
| 3 Konsistensi, P2 | median ratio realisasi/estimasi against the garis ideal (ratio = 1) | Δ = median_lintas − median_satu | permutation test stratified by team |

- Test unit: the **proyek** in the sampel; ρ and the medians are computed on all its projects per group.
  Strata: the **team**. The satu/lintas labels are permuted only within each team, so every team keeps its number
  of single-site and cross-site projects and differences between teams cannot by themselves produce Δ. Teams with
  projects in only one group carry no information. The ratio is not log-transformed.
- p-value: 10,000 permutations with a fixed seed, two-sided: the share of permutations with |Δ*| ≥ |Δ|
  (Ernst 2004).
- P1 follows Tawosi (Spearman ρ, Cohen labels). P2 follows Tawosi (median against the ideal line) and Jørgensen
  (2023) (estimate as divisor). The permutation test follows Ernst (2004); shuffling the labels only within each
  team is this study's own adaptation, and the manuscript says so.
- Measure choice, stated in Subbab 3.5: korelasi and konsistensi are measured separately because different accuracy
  statistics measure different aspects (Kitchenham et al. 2001); MMRE is not used because it fits only one type of
  estimate (Jørgensen 2022).
- Verdict, symmetric for P1 and P2:
  - **Didukung**: Δ > 0 and p < 0.05.
  - **Indikasi**: Δ > 0, p ≥ 0.05, and more than half of the teams in the predicted direction (for P2 the teams
    with projects in both groups; for P1 the teams with at least three projects in each group).
  - **Tidak didukung**: otherwise.
- α = 0.05 two-sided; no multiplicity correction; a non-significant result is not evidence of no difference
  (Wasserstein & Lazar 2016).
- Descriptions, which never change a verdict: direction per team against the ideal line (estimate too low,
  exact, too high) as a count of teams per group; share of projects above / equal / below the estimate per group
  with Wilson 95% CI.
- Number of assignees and estimate size for P2, which never change a verdict. Number of assignees is the path of
  the candidate mechanism lebih banyak orang (Herbsleb et al. 2001), not a rival explanation: the result by class
  shows how much of the P2 gap runs through the number of people. Estimate size is a rival explanation. Median ratio per group within assignee-count classes (2, 3, 4, 5–6, 7+)
  and estimate-size classes (≤ 5, > 5 to 13, > 13 to 34, > 34 orang-hari; each class includes its upper bound,
  as notebook 01 cuts at 5, 13 and 34); the P2 permutation test repeated with strata
  team × class, reporting the Δ that the strata alone produce (mean of the permutation distribution), and once more
  with strata team × assignee class × estimate class together, to show the gap that remains when team, number of
  people and size are held equal (the K5 finding).
- Where the P2 gap arises, which never changes a verdict. The *Epic* estimate is the PMP pair Estimate Dev Effort
  and Estimate QA Effort; its history comes from the Jira *Epic* changelog. An *Epic* is re-estimated when its
  estimate changes more than one hour after it enters Developing, not counting the first entry; adapted from
  Pasuksmit et al. (2022), whose one-hour gap counts from sprint assignment, and the manuscript says so. Per *Epic*: share re-estimated, number of changes, direction and size, days to the first change, and
  Spearman ρ of the start and last values with In-Progress Time (time in Developing summed over the *Epic*'s
  *Task*s; Tawosi et al. 2022). Per project: share with a re-estimated *Epic*, and, where
  every *Epic* has an estimate at the start, the ratio split into penjadwalan (*Epic* estimates at the start ÷
  estimate), pengembangan (last ÷ start *Epic* estimates) and sisa (realisasi ÷ last *Epic* estimates), each
  compared between groups with the permutation test. The *Epic* estimate covers less than the estimate, so
  penjadwalan is read only between groups. Most re-estimates are recorded in the same edit as a change of realisasi (the manuscript says "tercatat bersama
  perubahan realisasi", without a direction), so re-estimation cannot be told apart from an update of the schedule;
  this locates the gap in time and is not separate evidence for P2 or for scope change.
- The manuscript never claims the rule was set before the analysis or pre-registered, and carries no sentence
  disclosing changes to it.

## 6. Interviews

- Problem identification: one interview with N1 (*Project Manager*); the verbatim transcript is Lampiran 1 and is
  cited as (Lampiran 1, N1-xx).
- Confirmation interviews with four roles, with their work sites: N1 *Project Manager* (Tiongkok), N2 *Product
  Manager* (Singapura), N3 *Tech Lead* (Indonesia), N4 *Engineering Manager* (Tiongkok); together they cover the three
  sites. One code scheme, N1–N4. They are selected purposively (penyampelan purposif) by role, to cover project
  management, product and development: case-study subjects are chosen intentionally and from different roles, not
  sampled from a population (Runeson and Höst 2009). No other selection criterion is stated.
- The reason each interviewee was chosen is a column of `tab:narasumber`: N1 manages cross-site projects from
  planning to release (N1-01); N2 sets product needs and scope, so sees scope change after planning; N3 prepares
  the OKR project estimate at the *OKR Alignment*; N4 manages the developers whose effort is recorded as realisasi.
- Guide K1–K7, derived from the results of notebook 01, each tied to sources in Bab 2, in four groups that run
  from data to findings to explanation to recommendation. Before each question the interviewee is shown one short
  finding of stage 5 (K1–K6) or the draft recommendation of stage 6 (K7); the topics in the Bab 3 table are
  neutral and the finding texts (cards) are reported in Bab 4 (`tab:kartuTemuan`, `sec:konfirmasiTemuan`). A card
  is one or two plain sentences: what the data show, no cause or mechanism, no statistics symbols or proposition
  verdicts, at most one pair of numbers copied from Bab 4. The same card text is used in the readability form
  (`data/wawancara/borang-uji-keterbacaan.docx`), whose readers check the cards as well as the questions, and in the
  coding. Within group C the order follows the chain of findings:
  number of people, then what remains after team, number of people and size are held equal, then when the gap
  arises.
  - Group A, pencatatan realisasi (PP1): K1 how the Actual Effort field is filled and updated while the project
    runs, and whether this differs between single-site and cross-site projects (proksi and C4; Jørgensen 2025,
    measurement error of actual effort and dynamics). Finding shown: in almost a quarter of projects realisasi is never
    changed after development starts, and such projects end below the estimate.
  - Group B, temuan kuantitatif (PP1): K2 response to the korelasi finding (P1; Tawosi 2022); K3 response to the
    konsistensi finding (P2; Usman 2018).
  - Group C, penjelasan deviasi pada proyek lintas situs (PP1): K4 what changes when more people from different
    sites work on one project (C2; Herbsleb 2001); K5 work that appears in cross-site but not in single-site
    projects, shown after the finding that the gap remains with team, number of people and size held equal (C1;
    Britto 2014 and Pasuksmit 2024, not Herbsleb, whose multi-site effect vanished once the number of people was
    counted); K6 what makes an *Epic* estimate rise after development starts (C3; Pasuksmit 2022 and 2024).
  - Group D, rancangan rekomendasi (PP2): K7 response to the draft recommendation of Alur stage 6 and what must
    change for it to work at the *OKR Alignment* (Jørgensen 2004).
- Not asked: Jira status practice, small against large projects, size as its own question (folded into the K5
  finding), per-project monitoring (covered by the N1 problem-identification interview), the single negative team,
  normality and angle tables, the penjadwalan component.
- Draft recommendation shown at K7 (stage 6, task-relation feedback per Jørgensen 2004 principle 11), four actions
  R1–R4 in the order of their findings (no separate precondition): R1, before the *OKR Alignment* each team sees last triwulan's
  projects with ratio realisasi/estimasi, misses of 25% or more marked; R2, that feedback is split by single-site
  and cross-site and by number of people, with *Epic* estimates raised after the start and their reasons; R3, at
  the lock the *Tech Lead* and *QA Lead* note whether a project will be cross-site and how many people it involves,
  with an uncertainty range for such projects (principles 8 and 10); R4, realisasi is updated when a project
  closes (fifth finding). Not recommended: a fixed percentage for
  cross-site projects (association, not cause), a change of estimation method (P1 not supported), LLM-based
  estimation.
- Example of the R1–R2 feedback in Bab 4 (`tab:contohUmpanBalik`): the team with the fewest projects among teams
  with at least five projects in each group in the last triwulan (notebook 02, `MIN_CONTOH`), so that no direction
  rests on two or three projects. The table ends with one summary row per group (median ratio, misses above and
  below, number of *Epic* estimates raised). The text says how it is used: the *Tech Lead* and *QA Lead* read their
  team's table before the estimates are locked, the team fills in the reasons for raised *Epic* estimates during
  that review (the export holds no reasons), and recurring reasons feed R3. The example draws no conclusion on P2.
- Each confirmation interview is held online by Zoom, 30 to at most 45 minutes, and recorded; the recording is
  then transcribed. The guide is written in Indonesian (the Bab 3 table) and translated into English
  (`data/wawancara/panduan-wawancara-konfirmasi-en.docx`); the English version is the one tested by UK-1 and UK-2
  and shown to all four interviewees (guide, cards on slides, form). Only the spoken language differs: N1 and N4
  (both Tiongkok) are interviewed in English, N2 and N3 in Indonesian. The card texts in Bab 4 (`tab:kartuTemuan`)
  are the Indonesian source of the English cards. Bab 3 states this right after the Zoom sentence. Before K1 the interviewee is told that the findings shown may be wrong
  and that differing views are recorded too; when an interviewee agrees with a finding, the researcher asks for a
  project that does not fit it (against agreeing with what the researcher shows; no reason or citation in the
  manuscript).
- Transcription rule (confirmation interviews only; the Lampiran 1 transcript stays verbatim): transcripts are
  cleaned, not verbatim. Fillers, stutters, pauses, silent turns and
  off-topic talk at the end are removed; the words, the mix of Indonesian and English, and the grammar stay as
  spoken (no paraphrase, no making it formal). A part filled from the researcher's notes is marked
  "[Dari catatan peneliti.]". Bab 3 states this rule with Oliver et al. (2005).
- Language of the data: each transcript stays in the language of its interview (N1 and N4 English, N2 and N3
  Indonesian mixed with English); the codes (K1–K7 and the theme subcategories) are Indonesian for all four. Bab 4 cites
  interview codes as (N2, K3), narasumber and guide question, without verbatim quotes; the masked, cleaned
  transcripts of the four confirmation interviews are Lampiran 4–7 (`appendix:transkripN1`–`N4`, generated from
  the masked docx, sectioned by K1–K7) and the readability form is Lampiran 3
  (`appendix:ujiKeterbacaan`); the per-item ratings table (`tab:hasilUjiKeterbacaan`) is in Subbab 4.10, where the
  text cites it; if a quote from N1 or N4 is ever added, the researcher translates it
  into Indonesian and Bab 3 then says so. Bab 3 states this with Dolan et al. (2023).
- The author codes manually in ATLAS.ti Web (project "Correlation and Consistency of Effort Estimation"); its AI
  features (AI Coding, Intentional AI Coding, AI Summaries) are not used. Only masked transcripts are uploaded
  (`data/wawancara/transkrip-wawancara-n1.pdf` to `-n4.pdf`, git-ignored): names of people, teams, projects,
  internal applications and cities become placeholders ([N1]–[N4], [peneliti], [orang n], [tim n], [proyek n],
  [aplikasi n], [kota di <negara>]); countries, roles, PMP, Jira, OKR, KP, wallet and merchant stay. The map from
  placeholder to real name is `data/wawancara/peta-samaran.md` (git-ignored, never uploaded). Bab 3 names ATLAS.ti
  in sec:analisisWawancara and the masking before upload in sec:etikaPenelitian.
- Initial codes: only K1–K7, the topics of the guide questions; K1 (with estimasi menjadi acuan pengerjaan) and
  K4–K6 (lebih banyak orang, beban komunikasi antarsitus, perubahan lingkup) hold the four candidate mechanisms of
  the kerangka teoretis, so mechanisms are not codes of their own. A unit is coded by its content, not by the
  question during which it was said; statements outside the seven topics get no new K code: they are grouped as subcategories (Hsieh and Shannon 2005) under the
  four themes of Pasuksmit et al. (2024) that form the branches of Gambar 1.1 (kualitas informasi, faktor tim,
  praktik estimasi, manajemen proyek), reported in `tab:keteranganTambahan`; they confirm causes already on the
  mind map and do not change the akar masalah. For every quantitative finding three outcome
  codes (menguatkan, membantah/mengoreksi, tidak tahu). Because N1 also supplied the problem identification, a finding
  counts as confirmed only when at least one of N2, N3, N4 supports it; disagreement between N1 and the others is
  reported. K2 and K3 do not lead.
- Bab 4 follows the stages. The quantitative results are produced by notebook 02 in the order of the subbab:
  Pengolahan Data (sample flow and the three proxy checks), Deskripsi Sampel, P1, P2 with the direction
  description, Konsistensi per Kelas Ukuran, Konsistensi per Kelas Jumlah Orang, estimasi ulang *Epic*
  (`sec:hasilEstimasiUlang`, the third description) and Rangkuman Simpulan Proposisi with the two sensitivity analyses.
  After the quantitative results (up to Rangkuman Simpulan Proposisi) come the draft
  recommendation (stage 6, `sec:rancanganRekomendasi`), the readability check of the guide (stage 7,
  `sec:hasilUjiKeterbacaan`), the confirmation interview results (`sec:hasilWawancara`: stage 8, findings with
  K1–K6 in `sec:konfirmasiTemuan`; stage 9, the draft with K7 in `sec:konfirmasiRancangan`) and the final recommendation,
  the adjusted draft (`sec:rekomendasiAkhir`). The chapter closes with Pembahasan (`sec:pembahasan`, per P1 and P2,
  ending with which PP is answered) and implikasi akademis then praktis (`sec:implikasi`), as Chandra, Amanda and
  Wahyu.

## 7. Literature (Bab 2)

- Bab 2 is literature only: theory, SLR, previous studies, synthesis and a literature-only kerangka teoretis
  (constructs, P1/P2, candidate mechanisms). Case and method material (PMP/Jira, OKR, XYZ, assignee, interview
  codes, tests, references to Bab 3–5) starts in Bab 3.
- Kerangka teoretis (Subbab 2.4, Gambar 2.1): komposisi tim lintas situs berkaitan dengan korelasi (P1) and
  konsistensi (P2). Four candidate mechanisms, in the text only (not boxes in the figure) and named without codes
  (C1–C4 are labels of the Gate 3 map only): beban komunikasi antarsitus; lebih banyak orang; perubahan lingkup
  setelah perencanaan, with estimasi ulang only as its sign; estimasi menjadi acuan pengerjaan, which draws realisasi
  toward the estimate, opposite to the other three. Ukuran and jenis pekerjaan are other factors, in the text only.
  Luaran: umpan balik estimasi–realisasi that states how komposisi tim lintas situs relates to korelasi and
  konsistensi (Jørgensen 2004), not a bare comparison of numbers. Realisasi as proksi is a prerequisite named in the text, not a box in the
  figure. Every arrow carries a label: "berkaitan dengan" (P1, P2), "menjadi dasar" (umpan balik); never
  "memengaruhi". Every box is white with the same grey border (no colour coding).
- P2 rests on Usman et al. (2018), cited directly in Subbab 2.1.2 and 2.4 with its limits (six of 60 pieces of work
  were cross-site; larger underestimation, not significant; mostly large pieces of work), not through Pasuksmit et
  al. (2024).
- SLR: Kitchenham; five databases (ACM Digital Library, AIS eLibrary, IEEE Xplore, ScienceDirect, Scopus) plus
  Semantic Scholar as a sixth source to test the strings; title, abstract and keywords; 2021–2026; English;
  information systems or software engineering only; two groups of review questions (A: team distribution vs
  estimation error or overrun and its mechanisms; B: how studies measure and analyse the deviation of actual from estimate);
  one round of snowballing, backward and forward, from 12 seeds.
- Screening: two raters, the researcher and a peer, decide every screening step; two AI agents give an initial
  judgement on every article, and the peer checks them; the researcher resolves every disagreement and confirms
  every final inclusion. Cohen's kappa between the two agents and, on a calibration sample, between agent and
  peer (0.73–0.88 at every stage). AI use is declared in `\tujuanai`.
- Quality assessment: ten questions scored 0/1/2 (maximum 20) by two raters independently.
- Flow: 5,937 identified → 770 after screening 1 → 43 after screening 2 → 9 passed full text → 6 synthesised
  (QA ≥ 12): tawosi2022, pasuksmit2022, ahmed2026, jorgensen2022mmre, jorgensen2023, jorgensen2025. The other
  three (jorgensen2021, sami2025, alghamdi2025) are listed in the appendix only. Studies with QA ≥ 14 (tawosi2022,
  pasuksmit2022, ahmed2026) are discussed in depth; the three Jørgensen papers share one subsection on measurement.
  All nine are group B; group A is empty, which is the research gap.
- Data and protocol: `notes/slr-metode/`.

## 8. Manuscript rules

- Voice: neutral present tense; the document serves as proposal and as living draft. No "akan", no "proposal
  ini", no claims about which stages are done.
- No commit or repository claims, no future dates in prose; Bab 3 has no research timeline. Past dates (interview date, export month, data period) stay.
- Style: lugas, jelas, tuntas, in the voice of the passed MTI Karya Akhir (`guide/md/other-works/`, patterns in
  the skill `gaya-ka-mti` and `guide/gaya-other-works.md`). Confusing text is deleted or simplified, never explained; the manuscript gets
  shorter, not longer.
- QP is never mentioned.
- No sentence starts with "Namun" (use "Akan tetapi," or join the clause with ", tetapi …"), and no paragraph opens
  with a vague reference such as "Kondisi tersebut" or "Hal ini": open with the concrete subject. Gate 2 rules
  `namun-awal-kalimat` and `rujukan-samar-awal`; the verbatim interview transcript is exempt.
- Bab 1 never cites or links to Subbab 2.2 (Metode Pemilihan Literatur): no `\ref` to it or to anything in it,
  and no key cited there. Bab 1 rests on the case and general theory; the literature search is read later, so a
  link to it breaks the order of the argument. Gate 2 checks this (`section_scope` in `consistency.yaml`).
- The front matter has a Daftar Istilah (the `uithesis` glossary support): every term, role, system and code a
  reader outside XYZ may not know (lintas situs, tim lintas situs and the literature name GSD, OKR, *OKR Alignment*, the five roles,
  PMP, Jira, *Epic*, *assignee*, orang-hari, estimasi *effort*, realisasi, deviasi, korelasi, konsistensi (not meleset),
  garis ideal, estimasi ulang, but no codes: K, N, P, PP, R and S are left out). Entries live in `config/glossary.tex` (`\istilah`);
  the page is printed in the front matter after Daftar Lampiran. Each entry gives the general meaning first, then "Dalam penelitian ini, …" (internal terms such as PMP and *OKR Alignment*: one sentence). Text keeps its own first-use definitions.
- Bab 5 is at most two pages (the pembimbing's requirement): each recommendation gets one or two sentences (finding,
  action, confirmation), the saran are compact narrative.
- A list under a subbab needs at least one introductory sentence; a sentence plus bullets is fine (Subbab 1.5–1.7). Only
  Subbab 1.3 and 1.4 open with a narrative that ties them to the pernyataan masalah of Subbab 1.2; Subbab 5.2 is narrative.

## 9. Terms

- Korelasi is kesearahan estimasi dengan realisasi (Bab 1 and Bab 2); not "kesesuaian arah".
- Beban komunikasi antarsitus is the one name for Pasuksmit's theme R4.3 (Bab 1, Bab 2.1) and for the candidate
  mechanism (Bab 2.4, Bab 3); not "beban komunikasi pada tim lintas situs".
- Penelitian sebelumnya, as the title of Subbab 2.3, everywhere (Sistematika, Bab 3, Gambar 3.1); not "studi
  terdahulu" or "penelitian terdahulu".
- Stage names follow Gambar 3.1 everywhere: analisis akar masalah (not *root cause analysis*), tinjauan literatur
  sistematis, wawancara konfirmasi (never triangulasi), analisis korelasi dan konsistensi.

- *effort*: italic English. Estimasi *effort* is the one term for estimation in general and for the practice
  (title, literature, PP2, Tujuan 2, recommendation, Indonesian keywords); *effort estimation* appears only in
  English text (English keywords) and in the SLR search strings. Estimasi proyek OKR = the estimate of one OKR
  project at XYZ. "Estimasi usaha" is not used. Bab 1 says once what is estimated: the number of orang-hari needed
  to complete the work, not its duration and not the number of people.
- Effort only: biaya (cost) is not an element of the estimate, the SLR (PICOC, criteria) or the discussion of its
  studies. The English search terms in Bab 2 and Lampiran 2 ("cost estimation", "cost overrun") stay as they were run.
- Uji permutasi di dalam tim, never strata or berstrata in the manuscript; the P2 repeat is pengacakan label di dalam
  setiap gabungan tim dan kelas.
- orang-hari; lintas situs; triwulan; proyek OKR; PMP/Jira (in that order);
  kerangka teoretis; proposisi; garis ideal; estimasi *Epic*; estimasi ulang; Tiongkok.
- Data by content, tool as source: the term is always "data historis proyek OKR" in full (title of stage 4, Tujuan 1, Subbab 1.1, 1.2, 3.2.4, 3.4.1, Gambar 3.1), never "data historis proyek" alone and never PMP/Jira as the name of the data ("proyek" = proyek OKR: defined once in Subbab 1.1 and in Daftar Istilah; "proyek OKR" stays in full for the unit of analysis, Ruang Lingkup, Tabel 3.1 and the PP).
  Its first description (Studi Dokumen) lists what the data hold (estimate per role, realisasi per *Epic*,
  *assignee* per *Epic*, project status, change history) and names PMP and Jira as where they come from. Technical
  sentences in Bab 3–4 may still name PMP/Jira.
- Lintas situs, not global: the case and the problem are framed as pekerjaan or tim lintas situs, never as
  pengembangan perangkat lunak global or GSD, also not in the abstract keywords (estimasi effort, komposisi tim
  lintas situs, studi kasus, metode campuran). Two exceptions name GSD as the literature's name for this kind of
  work: one sentence in Bab 1 where lintas situs is first defined (orang dari dua situs atau lebih), and its
  Daftar Istilah entry. The interview transcript stays verbatim; Bab 2 may name the field
  only when describing a source that uses it (for example the title of Britto et al. 2014). The prose also does not
  widen lintas situs into sebaran tim, tim tersebar, lintas tim or zona waktu, including the SLR review questions,
  PICOC and criteria; the English search terms stay as they were run.
- Deviasi: realisasi of one project relative to its estimate (§2), measured in Bab 3–4 by the rasio realisasi
  terhadap estimasi (garis ideal = 1). Positive deviasi = realisasi above the estimate = estimasi terlalu rendah;
  negative = estimasi terlalu tinggi. *underestimation*/*overestimation* appear once, italic, at the definition in
  Subbab 1.1; no absorbed forms. Selisih is used only for differences between groups (selisih korelasi, selisih
  median, selisih proporsi) or formula arithmetic, never for the estimate–actual gap of a project. Kesalahan
  estimasi only when describing a source that uses it.
- Meleset: a project whose realisasi is 25% or more above or below its estimate (§2). "Proyek yang meleset"
  is the one term for such projects; not "selisih per proyek".
- *OKR Alignment* (italic English, capitalised): the quarterly meeting where the estimate is made and locked; not
  "rapat penyelarasan OKR".
- Roles, italic English, one term each: *Tech Lead*, *QA Lead*, *Project Manager*, *Product Manager*,
  *Engineering Manager*.
- *confidence interval* (CI); *grey literature*; *story* stays untranslated.
- Wawancara identifikasi masalah (the first interview with N1).
- Codes: S1–S5 for sample criteria; I1–I3 only for the SLR inclusion criteria in Bab 2.
- Not used: keselarasan, tiga sifat estimasi, bias estimasi as a construct (the word "bias" stays for Jørgensen's
  bias measures), kemunculan dan besaran, two-part/hurdle, tidak terestimasi, di luar estimasi, hipotesis,
  lintasan, kuartal, tiket (for this study's unit), *lead* pengembang, manajer proyek/produk (for XYZ roles).
