# Proposal vs Karya Akhir 2406473122 (Prototipe E-Collaboration Desa Wisata Tugu Utara)

Date: 2026-10-26. Proposal submission in two days.

Sources
- Proposal: `scratchpad/proposal/KA_Condro Wiyono.md` (docling conversion of `KA_Condro Wiyono.docx`). Bab 1 = md lines 264–377, Bab 2 = 378–634, Bab 3 = 635–802, Lampiran = 879–968.
- Reference thesis: `guide/md/other-works/1783362893_KaryaAkhir_2406473122.md` (Farzana Hadifa, MTI, Juli 2026). Bab 1 = 340–520, Bab 2 = 521–858, Bab 3 = 859–1092, Bab 4 = 1093–1695, Bab 5 = 1696–1719.

Conversion artefacts that affect judgement
- Proposal: docling re-numbered the chapter headings (`# 2 PENDAHULUAN`, `# 3 STUDI LITERATUR`, `# 4 METODOLOGI`, and `## 3.1 Teori Terkait` etc.). The DAFTAR ISI (lines 150–220) shows the true numbering (1.x, 2.x, 3.x); I use the true numbers below and give md line numbers where useful.
- Proposal: no figures are embedded, only captions (Gambar 1.1 at line 319, 2.1 at 613, 3.1 at 684). I could not judge figure content. The Gambar 1.1 caption sits after 1.4 Tujuan in the conversion; check that in the DOCX it sits inside 1.2.
- Proposal: whole paragraphs under alur stages 1, 3, 5, 9 (lines 697, 707, 717, 745) are bold. Probably real formatting leftovers, not conversion; check.
- Proposal: Tabel 3.1 has "Klasifikasi penelitian" as both first and last row (lines 645, 653). The input/process/output table under stage 3.2.8 (line 739) is identical to stage 3.2.7's (line 729). Both look like real copy-paste errors rather than conversion; check.
- Thesis: tables split across pages appear as repeated header rows (Tabel 2.2, 2.4, 3.2, 3.3); the running footer "Universitas Indonesia" is spliced into paragraphs; the second half of Tabel 1.1 (lines 382–386) was split off by the figure and looks garbled; the "Synthesis" row of Tabel 2.4 is a merged cell that the converter smeared across columns. The thesis also has genuine numbering errors (3.6 Instrumen contains 3.5.1/3.5.2; 4.5 contains 4.6.1–4.6.3) and many typos ("Datanase", "Bussines Model Canva", "Pemenfaatan"). It passed anyway; do not copy that.

---

## 1. Section inventory, side by side

Legend: T = thesis has it, P = proposal has it. "Gap" says which side lacks it.

| Area | Thesis (2406473122) | Proposal (Condro) | Gap |
|---|---|---|---|
| 1.1 Latar Belakang | 7 paragraphs; national stats (BPS, Bappenas, Kemenpar), policy (RPJMN, Renstra), 1 paragraph on GenAI | 7 paragraphs; GSD literature, then company evidence (Lampiran 1 codes N1-xx, Lampiran 2 Q2-2025 report), then gap in estimation methods | none |
| 1.2 Rumusan Masalah | Narrative on case site → Tabel 1.1 Harapan/Kenyataan/Masalah (3 columns, 2 gap rows) → Gambar 1.1 mindmap with 8 IS domains (Ștefan et al. 2024) → 8 numbered domain discussions with verbatim interview quotes + codes → closing paragraph that picks the Software domain | Tabel 1.1 Aspek/Uraian (4 rows: Harapan, Kenyataan, Masalah, Dampak) → mindmap with 5 GSD dimensions (Alqahtani et al. 2024) → 5 numbered dimension discussions citing Lampiran codes (no verbatim quotes) → closing paragraph picking the PM/estimation dimension | P lacks verbatim quotes; table layout differs (see §2) |
| 1.3 Pertanyaan Penelitian | Lead-in paragraph + 2 RQs ("Bagaimana prototipe…", "Rekomendasi apa…") | 2 RQs; the old RQ is still present as strikethrough (line 325); RQ2 ends with "??" | P: leftovers |
| 1.4 Tujuan | 2 items + sentence "Hasil akhir dari penelitian ini adalah…" | 2 items; no "hasil akhir" sentence | P (minor) |
| 1.5 Manfaat | 2 items (praktis, teoretis) | Teoretis a/b + Praktis a/b | T weaker |
| 1.6 Ruang Lingkup | 3 items | 3 items | none |
| 1.7 Sistematika | Bab I–V, one line each | Bab 1–5, one paragraph each; Bab 3 line promises "ancaman terhadap validitas, etika penelitian, serta jadwal" | P promises sections Bab 3 does not have |
| 2.x SLR protocol | 2.1 Metode Pemilihan Literatur: Planning (Tabel 2.1 PICOC, Tabel 2.2 Protokol SLR: DB, query, inclusion, exclusion, 8 QA criteria), Conducting (Gambar 2.1 alur SLR, Gambar 2.2 screenshot of 5 DB searches, Tabel 2.3 counts per DB per stage: 796→43→38→16), Reporting | 2.2 Tinjauan Penelitian Sebelumnya: 2.2.1 Perencanaan (Tabel 2.4 PICOC, 4 SLR RQs, 5 DBs, search string), 2.2.2 Kriteria & QA (5 inclusion, 6 exclusion, Tabel 2.5 10 QA questions scored 0/1/2, threshold ≥10/20), 2.2.3 Hasil (Tabel 2.6 imports per DB = 398, Tabel 2.7 stage flow 398→393→30→5, Parsifal) | P lacks SLR flow figure and per-DB counts per stage; P never reports answers to its own SLR RQ1–RQ4. T lacks scored QA and stage-wise exclusion counts |
| 2.x Theory | 2.2 Desa Wisata, 2.3 E-Collaboration, 2.4 BMC, 2.5 Aplikasi Web, 2.6 PWA, 2.7 Keamanan, 2.8 GenAI/LLM, 2.10 SDLC, 2.11 Teknik Analisis Data (coding, Corbin & Strauss) = 9 theory sections, with 5 figures | 2.1.1 SEE (Tabel 2.1), 2.1.2 GSD (Tabel 2.2), 2.1.3 CSF PM-GSD (Tabel 2.3), 2.1.4 Delphi/Wideband Delphi/Planning Poker, 2.1.5 Kongruensi sosio-teknis = 5 sections, 3 tables, 0 figures | P has no theory section for its analysis technique (two-part regression, FE, cluster-robust SE, content analysis, mixed-methods case study) |
| 2.x Penelitian Sebelumnya | 2.9.1–2.9.5 "(PS1) - Title", 2–3 paragraphs each ending in relevance; 2.9.6 Tabel 2.4 3C+2S with PS as columns, rows Metodologi/Compare/Contrast/Criticise/Summarize/Synthesis (one shared Synthesis cell) | 2.3.1–2.3.5 "PS1 - Title (Authors, year)", 1–2 paragraphs each ending "Relevansi bagi penelitian ini: …"; 2.3.6 Tabel 2.8 "Analisa 3C2S" with PS as rows (split into 5 continuation tables), followed by a 3-pattern gap paragraph | P headings 2.3.2 and 2.3.4 lack the "PS2 -"/"PS4 -" prefix; otherwise P is stronger |
| 2.x Kerangka teoretis | 2.12: 3 aspects (konseptual, teknologi, metodologi), 4 paragraphs, Gambar 2.6 | 2.4 heading "Kerangka Konseptual" (TOC: "Penyusunan Model Kerangka Kerja Konseptual", numbered 2.1 in TOC): 3 aspects (konseptual, empiris, metodologis), 4 paragraphs + summary, Gambar 2.1 "Kerangka Teoretis" | P: name/number inconsistency only |
| 3.1 Desain | Tabel 3.1 rows: Pendekatan, Paradigma, Jenis, Tujuan, Hasil, Metode Pengumpulan Data (Sumber Data), Metode Analisis Data, Metodologi | Tabel 3.1 "Desain Riset" rows: Klasifikasi, Jenis menurut manfaat, Kajian, Unit analisis, Sumber data, Metode pengumpulan, Metode analisis, Metode validasi (+ duplicate row) | P lacks Pendekatan, Paradigma, Tujuan, Hasil rows |
| 3.x Studi kasus & sumber data | folded into 3.4 Pengumpulan Data (dokumen list, observasi, wawancara) | 3.2 with 3.2.1 Profil, 3.2.2 Data tiket (field list, one-directional effort caveat), 3.2.3 Keanggotaan tim, 3.2.4 Wawancara | T weaker |
| 3.x Alur | 3.2: Gambar 3.1, 10 numbered stages, 1 paragraph each (incl. 10 Publikasi Jurnal); no I/P/O tables | 3.3: Gambar 3.1, 9 stages each with Masukan/Proses/Luaran table + paragraph; stage headings numbered 3.2.1, 3.2.3…3.2.9 (3.2.2 missing, SLR stage has table but no heading) | P richer but numbering broken |
| 3.x Pengumpulan data / narasumber | 3.4: Gambar 3.2 Venn stakeholder vs aktor; Tabel 3.2 Narasumber Wawancara (7 people, grouped by pentahelix, column "Alasan Pemilihan") | 3.2.4: N1 (PM, 5 Sep 2025) and F1 (engineering lead) in prose; confirmation interviews with "narasumber terkait", count and selection not stated; no table; no F1 transcript in Lampiran | P lacks narasumber table and selection reasons |
| 3.x Model analisis | n/a (design study) | 3.4: two-part model (P(effort tambahan>0), log(effort tambahan)), explanatory variables (cross-site indicator, site entropy), controls, FE; Tabel 3.2 dimensi GSD → indikator wawancara → penghubung kuantitatif | T n/a |
| 3.x Instrumen | 3.6 (mis-numbered 3.5.1/3.5.2): 7 interview questions listed in text; Tabel 3.3 Pengujian (Jenis/Tujuan/Instrumen/Tools) | 3.5: Tabel 3.3 Instrumen/Tujuan/Luaran (3 rows); confirmation guide "akan disusun"; problem-identification guide not shown as a question list | P lacks the question list |
| 3.x Analisis data | 3.5: one paragraph (open coding, triangulation → 3 outputs) | 3.6: three techniques (content analysis with kodebuku, two-part model with cluster-robust SE and robustness suite, triangulation); 0 method citations | P far more detailed but uncited |
| 3.x Validity / ethics / limitations | none (limitations only in 5.2 Saran) | none, but promised in 1.7 and in Bab 3 intro (line 637) | both lack; P must add or drop the promise |
| 3.x Jadwal | none (completed thesis) | 3.7 Tabel 3.4, 6 rows, starts "September 2026" (already past) | P: dates stale |
| Bab 4 / 5 | full (see §6) | "Belum dimulai." | expected for proposal; see §6 |
| GenAI declaration | "Penggunaan Generative AI" table per Peraturan Rektor UI No. 16/2025 (after Bab 5) | none | P lacks |
| Lampiran | 13 (7 interview transcripts named by role, Perbup criteria, 2 observation sheets, use case descriptions, UAT, prompts); transcripts as No/Kode/Pertanyaan-Jawaban tables with codes RH01… | 2: Lampiran 1 "Wawancara Research Question dan Faktor-Faktor" (N1 transcript, same table form, codes N1-01…N1-22, all cited codes exist), Lampiran 2 Q2-2025 manpower report | P: Lampiran 1 title is odd; no F1 transcript; no interview guide |

---

## 2. Bab 1

Depth of latar belakang
- Thesis 1.1 (lines 346–360): 7 paragraphs, ~3,560 words for the whole chapter, 31 in-text citations in Bab 1. The evidence is macro (PDB share, RPJMN priority, 4,809/999/319/36 desa wisata counts) and policy (Renstra, Perbup via Lampiran 3). Organisational data appears only in 1.2 as interview quotes and online observation (Lampiran 9).
- Proposal 1.1 (lines 270–284): 7 paragraphs, ~2,290 words for the chapter, ~20 citations. Paragraphs 1–2 and 5–6 are literature (2–4 citations each); paragraphs 3–4 are company evidence with 11 Lampiran code references and the Q2-2025 numbers (overrun >6%, release rate 50% vs target 80%). This is a stronger problem-evidence base than the thesis: the thesis has no quantified gap at all. The proposal's paragraph 7 states the research direction explicitly, which the thesis does only in 1.3.
- Verdict: comparable density; the proposal is shorter but better grounded in organisational data. Only gap: the thesis makes the organisational evidence vivid with 1–2 sentence verbatim quotes per domain ("Pusingnya tuh gini, karena nggak ada admin…" (Lampiran 1, RH02)). The proposal paraphrases everything.

Rumusan masalah presentation
- Thesis Tabel 1.1 "Tabel Harapan, Kenyataan, Masalah" (line 376): 3 columns, one row per gap (two gaps), the Masalah column holds the single problem statement. Then a mindmap (Gambar 1.1) using 8 of the 10 IS domains of Ștefan et al. (2024), each discussed under a numbered heading, each with quotes and Lampiran codes; the closing paragraph says the study focuses on the Software domain and why.
- Proposal Tabel 1.1 "Perumusan Masalah" (line 288, captioned "Tabel I.1" in the body): 2 columns Aspek/Uraian, rows Harapan, Kenyataan, Masalah, Dampak. Mindmap with the five Alqahtani dimensions (Komunikasi, Koordinasi, Manajemen Proyek, Teknologi, SDM), each under a numbered heading, citing N1 codes and 2–3 literature sources; closing paragraph picks the PM dimension and ties it to Tabel 1.1 numbers.
- The MTI convention visible in the thesis is the 3-column Harapan/Kenyataan/Masalah form. The proposal's 4-row form is acceptable and adds "Dampak", but if you want to match the convention cheaply: 3 columns (Harapan | Kenyataan | Masalah) with 2 rows (release rate; manpower overrun), and keep Dampak either as a fourth column or in prose. Optional, 15 min.
- The proposal's choice of the 5-dimension GSD framework for the mindmap is better justified for its topic than the thesis's generic IS-domain framework; do not switch.

RQs, tujuan, manfaat, ruang lingkup, sistematika
- Both have exactly 2 RQs with the same shape (RQ1 analytical/design, RQ2 "rekomendasi"). Thesis RQ1 mirrors the title word for word ("prototipe aplikasi web…"). The proposal's title still says "RANCANGAN METODE EFFORT ESTIMATION…" while RQ1 is about the relation between site composition and unestimated effort and RQ2/tujuan 2 produce "rekomendasi perbaikan praktik". The crossed-out RQ at line 325 was the one that matched the title. Examiners will see the mismatch.
- Tujuan: thesis adds one sentence naming the deliverable ("Hasil akhir dari penelitian ini adalah sebuah prototipe… dan rekomendasi…", line 492). Add the equivalent: "Hasil akhir penelitian ini adalah bukti empiris keterkaitan … dan rekomendasi/rancangan penyesuaian praktik estimasi …".
- Manfaat: proposal (teoretis a/b, praktis a/b) is richer than the thesis's two sentences. Keep.
- Ruang lingkup: both 3 items. Proposal's item 2 fixes the data window (Q3-2024 to Q2-2026) and unit of analysis; good.
- Sistematika: the proposal's Bab 3 line (line 368) promises "ancaman terhadap validitas, etika penelitian, serta jadwal penelitian" and the Bab 3 intro (line 637) repeats it; Bab 3 has only jadwal. Either add the sections (recommended, §7) or cut the promise.

---

## 3. Bab 2

SLR protocol
- Thesis 2.1 (lines 525–589) follows Kitchenham's Planning/Conducting/Reporting with explicit headings; PICOC in Tabel 2.1; a single Tabel 2.2 "Protokol SLR" listing database, search query, inclusion, exclusion and 8 yes/no quality criteria with a 6-of-8 threshold; Gambar 2.1 flow diagram; Gambar 2.2 screenshot of the database searches; Tabel 2.3 counts per database per stage (796 → 43 → 38 after 5 duplicates → 16). The SLR RQ is simply the thesis RQ1.
- Proposal 2.2 (lines 452–546): same three stages but as 2.2.1 Perencanaan / 2.2.2 Kriteria Seleksi dan Penilaian Kualitas / 2.2.3 Hasil. PICOC (Tabel 2.4) is more precise than the thesis's. Four dedicated SLR RQs (descriptive → evaluative). Same five databases as the thesis. Search string printed in full. 5 inclusion + 6 exclusion criteria. Tabel 2.5: 10 QA questions each tagged with a dimension and scored 0/1/2 (max 20, threshold ≥10). Tabel 2.6 imports per DB (398), Tabel 2.7 stage-wise flow (398 → 393 → 30 → 5) with a Keterangan column. Tool named (Parsifal).
- The proposal's protocol is the more rigorous of the two. Three things the thesis has that the proposal lacks: (a) a flow figure, (b) per-database counts at each stage, (c) a one-paragraph "Reporting" closure. More important is something neither convention requires but the proposal sets itself up for: it defines SLR RQ1–RQ4 (lines 471–474) and then never answers them. 2.3.6 synthesises by "three patterns", not by RQ. Expect "Jawaban RQ4 (kekuatan bukti) mana?".
- Anticipate two numeric questions: only 14 IEEE Xplore and 23 Scopus imports for a GSD/estimation query is unusually low (AIS 176 is unusually high); and 30 full texts → 5 accepted at QA ≥ 10/20 is a sharp cut. One sentence each on why (field restriction? date filter? reasons for the 25 full-text exclusions) will pre-empt it.

Theory subsections
- Thesis: 9 theory sections (2.2–2.8, 2.10, 2.11) with 5 figures; several are textbook summaries (BMC's nine blocks, web architectures, PWA components, 12 security areas). It includes a section on the analysis technique (2.11 Teknik Analisis Data: open/axial/selective coding, Corbin & Strauss).
- Proposal: 5 sections (2.1.1–2.1.5), 3 tables, no figures, better cited (Jørgensen & Shepperd 2007, Herbsleb 2001, Šmite 2014, Cataldo 2008, Kula 2022, Nguyen-Duc 2015…). 2.1.4 (Delphi/Wideband Delphi/Planning Poker) survives from the earlier Delphi design; it is now justified only as "prinsip triangulasi pakar". Fine to keep, but trim if space is short.
- Missing on the proposal side, by the thesis's own convention (2.11): a theory subsection for the analysis techniques actually used in Bab 3: mixed-methods case study design, two-part/hurdle regression, fixed effects and cluster-robust standard errors, permutation/leave-one-out robustness, qualitative content analysis with a codebook. Bab 3 currently names these with zero citations.

Penelitian sebelumnya
- Thesis 2.9: headings "(PS1) - Title"; 2–3 descriptive paragraphs per study; relevance in the last sentence; Tabel 2.4 3C+2S with PS as columns and a "Metodologi" row; the Synthesis row is one shared sentence.
- Proposal 2.3: headings "PS1 - Title (Authors, year)" for PS1, PS3, PS5 but "Systematic Literature Review of…" and "Effort Estimation in Large-Scale…" without the PS2/PS4 prefix; each study has a labelled "Relevansi bagi penelitian ini:"; Tabel 2.8 has PS as rows with per-study Synthesis and Summarize; it is followed by a three-pattern positioning paragraph (line 609). This is stronger than the thesis. Cosmetic: the table title "Analisa 3C2S" vs the thesis's "Analisis 3C+2S" ("analisa" is non-standard); the table is split into five one-row continuation tables, each with its own header, which is probably page-break handling in Word. Adding a "Metode/Data" column like the thesis's "Metodologi" row is optional.

Kerangka teoretis
- Thesis 2.12 (lines 841–857): three aspects (konseptual, teknologi, metodologi), one paragraph each naming the sources, a closing integration paragraph, Gambar 2.6.
- Proposal 2.4 (lines 611–632): three aspects (konseptual, empiris, metodologis), same paragraph structure plus a summary sentence, Gambar 2.1. Equivalent in form. Problems are naming only: body heading "Kerangka Konseptual", TOC entry "2.1 Penyusunan Model Kerangka Kerja Konseptual" (wrong number, should be 2.4), figure and DAFTAR GAMBAR say "Kerangka Teoretis". Use "Kerangka Teoretis" throughout (the thesis's and the MTI template's term).
- Because the proposal is quantitative, the examiners will also want to see the variables. The thesis's figure is a concept map of theories; for the proposal a second, small diagram in 3.4 (komposisi situs → kemunculan/besaran effort tambahan; kontrol: ukuran tugas, jumlah assignee, FE tim/kuartal; mekanisme: 5 dimensi) would do more work than any prose.

---

## 4. Bab 3

Desain penelitian table
- Thesis Tabel 3.1 rows: Pendekatan Penelitian (Kualitatif), Paradigma (Interpretive), Jenis (Case Study, Action Research), Tujuan, Hasil Penelitian, Metode Pengumpulan Data (Sumber Data), Metode Analisis Data, Metodologi (AI-Driven SDLC & Prototyping). The prose above it cites a source for each design choice (Taherdoost 2022, Mwita 2024, Muzari 2022, Calzada 2023).
- Proposal Tabel 3.1 "Desain Riset" rows: Klasifikasi penelitian, Jenis penelitian menurut manfaat, Kajian, Unit analisis, Sumber data, Metode pengumpulan data, Metode analisis, Metode validasi, then "Klasifikasi penelitian" again. The prose justifies the case-study choice with Usman et al. (2018) and Ersoy et al. (2024), which is good, but does not name the paradigm or the mixed-methods design type.
- Recommendation: keep your extra rows (Unit analisis, Metode validasi are good) and add the thesis's missing ones: Pendekatan = metode campuran, kuantitatif dominan, desain sekuensial eksplanatori (QUAN → qual); Paradigma = pragmatisme (or post-positivisme); Tujuan = the two tujuan; Hasil Penelitian = bukti empiris + rekomendasi/rancangan. Rename the table "Desain Penelitian". Delete the duplicate row. Note that the prose says the RQs are "eksploratori" while the model tests a hypothesised relation; "eksploratori-eksplanatori" or one justifying sentence avoids a challenge.

Alur penelitian
- Thesis 3.2: Gambar 3.1 + 10 numbered stages, one narrative paragraph each, no I/P/O tables. Stage 10 is "Publikasi Jurnal".
- Proposal 3.3: Gambar 3.1 + 9 stages, each with a Masukan/Proses/Luaran table and a paragraph. This is the richer convention and should stay. Defects: headings are numbered 3.2.1, 3.2.3–3.2.9 under section 3.3 (the SLR stage at line 701 has a table but no heading, so 3.2.2 is missing); the stage-8 table (line 739) is a copy of stage 7's; stage 9 "Analisis Data dan Pembuatan Kesimpulan" overlaps stage 7 "Analisis Statistik" (thesis stage 9 is "Penyusunan Kesimpulan dan saran"); cross-references say "Subbab 3.3.7" (line 764) and "Subbab 3.3.8" (line 630) while the headings say 3.2.x. Renumber to 3.3.1–3.3.9 and fix the references. If the program expects a publication stage (the thesis has one), add it as stage 10.

Instrument tables
- Thesis 3.6: the 7 interview questions are printed in the body (line 1025), and Tabel 3.3 lists every test type with Tujuan/Instrumen/Tools.
- Proposal 3.5 Tabel 3.3: Instrumen/Tujuan/Luaran for three instruments. The problem-identification guide exists only as a transcript (Lampiran 1); the confirmation guide "akan disusun setelah analisis kuantitatif selesai". A proposal reviewer cannot evaluate an instrument that does not exist yet; give a draft of 5–7 confirmation questions keyed to the five dimensions of Tabel 3.2 (e.g., "Pada tiket yang melibatkan dua situs, effort tambahan jenis apa yang paling sering muncul dan mengapa?"), either in 3.5 or as Lampiran 3, and state they will be refined with the findings. Also consider a data-dictionary table for the Jira/PMP export (field, tipe, satuan, peran dalam model); it is the "instrument" for the secondary data.

Data collection / narasumber
- Thesis 3.4: Gambar 3.2 Venn diagram separating stakeholders from actors, then Tabel 3.2 Narasumber Wawancara: 7 people grouped by pentahelix role with an "Alasan Pemilihan" column; 3.5.1 adds that interviews were recorded with consent and transcribed.
- Proposal 3.2.4: one PM (N1, >5 years GSD, 5 Sep 2025) and an engineering lead (F1) "dilengkapi diskusi"; confirmation interviews with unspecified "narasumber terkait". Lampiran 1 contains only N1; F1 is never seen again. Add a Tabel "Narasumber Wawancara" with columns Kode, Peran, Situs, Tahap (identifikasi/konfirmasi), Alasan pemilihan; for the confirmation round commit to a minimum (e.g., one PM or engineering lead per site ID/SG/CN plus one QA lead), and say how the sessions are recorded, transcribed and coded. Either add the F1 notes to the Lampiran or remove the F1 sentence.

Analysis method detail
- Thesis 3.5: one paragraph (open coding → triangulation → requirements, use cases, prioritisation). Four citations in the whole chapter.
- Proposal 3.4 + 3.6: two-part model specified as equations, two operationalisations of the explanatory variable, controls, team and quarter fixed effects, cluster-robust SE, stepwise specifications (1)–(4), leave-one-team-out, stratified permutation, specificity by effort category and role-site pair, plus content analysis with a codebook and triangulation. Eighteen citations in Bab 3, but none for the statistical or qualitative method itself. This is the strongest part of the proposal; the risk is only that the examiners ask "dasar teorinya?" and "pakai alat apa?". Add: the method citations (see §7 item 9), the software (Python: pandas/statsmodels, or R), the decision between LPM and logit for part 1, and an expected N (19 teams × 8 quarters; even a rough ticket count helps).

Validity threats / ethics / limitations
- Thesis: none in Bab 3; limitations only appear in 5.2. The proposal is not obliged to exceed that, but it promises these sections twice. For a quantitative observational design the examiners will probe exactly these points anyway: (construct) PMP records effort tambahan one-way, so the outcome is "recorded additional effort", not estimation error; the cross-site indicator depends on assignee-to-site matching quality; (internal) cross-site tickets may be systematically larger or more integration-heavy, which is why the controls, FE and robustness suite exist, and the single-direction recording means you cannot see over-estimation; (external) one company, nearshore insourcing with a 1-hour offset; (reliability) scripts documented, codebook with second-coder check if possible. Ethics: company permission for the export, anonymisation of assignee names/emails after site resolution, informed consent for interviews, data storage and retention. Two short sections, 3.8 and 3.9, each 2–4 paragraphs.

Jadwal
- Thesis: none (completed work). Proposal Tabel 3.4: 6 activities with month ranges, starting "September 2026" and ending with sidang in December 2026. Today is 26 October 2026, so rows 1–2 are already in the past and the whole plan gives about six weeks after approval for cleaning, modelling, interviews, Bab 4–5 and sidang. Shift the start to November 2026 and make the end date consistent with the program calendar; a month-by-week Gantt-style table is the usual MTI form, but the list form is acceptable.

---

## 5. Writing and presentation

| Measure | Thesis Bab 1 / 2 / 3 | Proposal Bab 1 / 2 / 3 |
|---|---|---|
| Words | 3,559 / 6,698 / 3,260 | 2,290 / 5,738 / 2,880 |
| In-text citations (approx.) | 31 / 84 / 4 | 20 / 54 / 18 |
| Figures | 1 / 6 / 2 | 1 / 1 / 1 |
| Tables | 1 / 4 / 3 | 1 / 8 / 4 |
| References in Daftar Pustaka | 50 | 33 |
| Lampiran references in Bab 1 | 42 (8 different lampiran) | 22 (Lampiran 1 codes) + Lampiran 2 |

- Paragraph length: thesis paragraphs are 60–150 words with quotes breaking them up; proposal paragraphs are 120–250 words and a few exceed 300 (closing paragraph of 1.2 at line 316; second paragraph of 2.1.5 at line 448; the positioning paragraph at line 609). Split the three longest.
- Citation density: comparable in Bab 1–2; the proposal is far better in Bab 3. The proposal's reference list (33) is smaller than the thesis's (50); that is fine given the five-study SLR, but the Bab 3 method citations will add 4–6.
- Figures vs tables: the proposal is table-heavy and figure-light (3 figures in Bab 1–3 vs 9). The two figures that would earn their place are an SLR flow diagram and a variable/model diagram in 3.4.
- Indonesian vs English: the proposal is consistently Indonesian with italicised English terms, better than the thesis (which uses unitalicised "stakeholder", "mobile friendly", "open coding" throughout). Exceptions in the proposal: heading "3.1 Research Design" (italic English, TOC line 192 and body line 639) while every other heading is Indonesian; "Desain Riset" (Tabel 3.1) vs "Desain Penelitian" elsewhere; "Analisa" (Tabel 2.8) vs "Analisis". Units: 3.2.2 says estimates are in "orang-hari" but Tabel 2.8 PS1 Contrast says "estimasi effort (man-hour)" - pick one.
- Placeholders and leftovers in the proposal: Abstrak/Abstract tables still contain `<nama>`, `<judul>`, `<name>`, `<titlte>` and the template instruction text (lines 110–126); Kata Pengantar "Jakarta, <tanggal>" (line 84); Halaman Pengesahan date blank; the strikethrough RQ (line 325); "??" at the end of RQ2 (line 327); Bab 4 and Bab 5 read "Belum dimulai." (lines 805, 809); Tabel 1.1 captioned "Tabel I.1"; DAFTAR ISI/DAFTAR TABEL are stale and leak the previous design: "3.2.7 Kalibrasi Nilai EM dari Data Historis Jira", "3.2.6/3.2.8 Pengumpunan Data Wawancara", "Tabel 3.3 Skala Penilaian Effort Multiplier pada Kuesioner Delphi", "Tabel 3.2 Instrumen Penelitian" (now 3.3), "2.1 Penyusunan Model Kerangka Kerja Konseptual". Regenerate all fields in Word. Typos: "feature relese" (line 659), "Pengumpunan" (TOC).
- Lampiran 1 is titled "Wawancara Research Question dan Faktor-Faktor"; the thesis names appendices by narasumber role ("Wawancara Ketua Desa Wisata Amarta"). Rename to "Transkrip Wawancara Manajer Proyek (N1)". The transcript table form (No/Kode/Pertanyaan-Jawaban with inline codes) matches the thesis convention exactly; all 22 codes cited in Bab 1–3 exist in the transcript.

---

## 6. Bab 4–5 structure of the thesis (headings only)

Bab 4 Hasil dan Pembahasan
- 4.1 BMC As-Is (9 blocks, Gambar 4.1)
- 4.2 Requirement Engineering: 4.2.1 Identifikasi Aktor (Tabel 4.1); 4.2.2 Analisis Kebutuhan (Tabel 4.2 Analisis Wawancara: Narasumber | Hasil analisis | Coding/kutipan; Tabel 4.3 Observasi; Tabel 4.4 Dokumen); 4.2.3 Usulan Solusi (Tabel 4.5/4.6 triangulasi fungsional/non-fungsional); 4.2.4 Use Case (Tabel 4.7, Gambar 4.2, Tabel 4.8 prioritisasi)
- 4.3 Arsitektur; 4.4 Database Design; 4.5 Hasil Pengembangan Prototipe (iterasi 1–3, 9 screenshots); 4.6 Hasil Pengujian (unit, UAT, performa, PWA)
- 4.7 Diskusi: one numbered sub-heading per Bab 1 problem; each paragraph = problem (with Lampiran code) → which theory dimension it violates → what the prototype does (use-case IDs) → UAT evidence → literature support
- 4.8 BMC To-Be
- 4.9 Rekomendasi Penerapan: 5 numbered recommendations, each framed through BMC elements, closing paragraph tying them back to the Bab 1 problem statement

Bab 5
- 5.1 Kesimpulan: one paragraph per RQ, opened "Pertama, … Kedua, …", with numbers (12 of 17 use cases)
- 5.2 Saran: opens with limitations, then technical, AI, and non-technical suggestions for future work
- After Bab 5: "Penggunaan Generative AI" table (No | AI yang digunakan | Prompt dan hasil | Bagaimana hasil digunakan) per Peraturan Rektor UI No. 16/2025, then Acknowledgment, Daftar Pustaka, Lampiran.

How "rekomendasi" and "implikasi" are handled: rekomendasi is a first-class section (4.9) answering RQ2, numbered, each tied to a finding and to a stakeholder. There is no separate "implikasi" heading; implications live inside 4.7 Diskusi (each finding confronted with theory) and are restated in 5.1.

What this means for the proposal's future Bab 4–5 (transfer the pattern, not the content)
- 4.1 Deskripsi data dan kualitas pencocokan (tickets per team/site/quarter, match rate, exclusions per cleaning step: the "laporan kualitas pencocokan" promised in 3.2.3)
- 4.2 Statistik deskriptif (share of cross-site tickets, distribution of effort tambahan by category)
- 4.3 Hasil model dua-bagian (one table per part, columns = specifications (1)–(4), rows = both site-composition measures)
- 4.4 Uji ketahanan (leave-one-team-out, permutation, specificity by category and role-site pair)
- 4.5 Hasil wawancara konfirmasi (table like thesis Tabel 4.2: Narasumber | Tema/kode | Kutipan)
- 4.6 Triangulasi dan Diskusi: one sub-heading per RQ, each finding confronted with Tabel 2.3 dimensions and the Bab 1 Tabel 1.1 gap (mirrors thesis 4.7)
- 4.7 Rekomendasi perbaikan praktik estimasi: numbered, each = temuan → rekomendasi → pihak → artefak (mirrors thesis 4.9); if the title keeps "Rancangan Metode", this is where the designed adjustment (procedure/factor) lives
- 4.8 Implikasi teoretis dan praktis (optional heading; the thesis folds it into 4.7/5.1)
- 5.1 Kesimpulan per RQ; 5.2 Saran (keterbatasan first, then practice and research)
- Lampiran to plan for: transcripts, codebook, data dictionary, script listing, GenAI declaration.

---

## 7. Prioritised recommendations

### Must do before submission (total ≈ 7–9 hours)

1. Clean leftovers and regenerate front matter (45–60 min). Delete the strikethrough RQ (line 325) and the "??" (line 327); replace "Belum dimulai." in Bab 4/5 with a one-paragraph "Bab ini akan menyajikan …" or drop the chapters; fix "Tabel I.1"; translate heading "Research Design" to "Desain Penelitian"; rename "Analisa 3C2S" to "Analisis 3C+2S"; fill or remove Abstrak/Abstract placeholders (the thesis has both, lines 146–184; if the proposal template requires an abstract write the three-part one the template describes); set the Kata Pengantar date; update DAFTAR ISI/GAMBAR/TABEL so "Kalibrasi Nilai EM" and "Kuesioner Delphi" disappear. Why: the thesis's front matter is complete and consistent; stale entries reveal the earlier design and invite questions about it.

2. Align the title with the RQs and tujuan (30–60 min, decision first). Thesis convention: title = RQ1 ("Prototipe e-collaboration…" ↔ "Bagaimana prototipe…", lines 12 and 481). Either retitle to what the study now does (e.g., "ANALISIS KETERKAITAN KOMPOSISI TIM LINTAS SITUS DENGAN EFFORT TAMBAHAN PADA PENGEMBANGAN PERANGKAT LUNAK GLOBAL: STUDI KASUS PERUSAHAAN DOMPET DIGITAL XYZ") or keep "Rancangan Metode" and make RQ2/tujuan 2/Hasil Penelitian explicitly deliver a designed artefact ("rancangan penyesuaian praktik estimasi berupa … faktor penyesuai komposisi situs dan prosedur penerapannya"). Add the "Hasil akhir penelitian ini adalah …" sentence under 1.4 (thesis line 492).

3. Add 3.8 Ancaman terhadap Validitas and 3.9 Etika Penelitian (1.5–2 h). Why: promised in 1.7 (line 368) and in the Bab 3 intro (line 637); not in the thesis, but the thesis is a design study, and your design invites exactly these questions (one-directional effort recording, assignee matching, selection of cross-site tickets, single-company generalisation). Content outline in §4.

4. Fix Bab 3 structure (45 min). Renumber the alur stages 3.3.1–3.3.9 and give the SLR stage its heading; replace the duplicated stage-8 table (line 739) with its own Masukan/Proses/Luaran (input: koefisien model + kodebuku wawancara; proses: pencocokan tema, wawancara konfirmasi; luaran: interpretasi tervalidasi); rename stage 9 "Penyusunan Kesimpulan dan Saran"; delete the duplicate "Klasifikasi penelitian" row in Tabel 3.1; fix cross-references "Subbab 3.3.7", "3.3.8", "3.5"; unify "Kerangka Teoretis" (2.4 heading, TOC, figure).

5. Add a Narasumber table and a draft confirmation-interview guide (1–1.5 h). Why: thesis Tabel 3.2 (line 993) gives every narasumber with "Alasan Pemilihan", and 3.6 (line 1025) prints the questions; the proposal names only N1 and an F1 who has no transcript, and the confirmation round has no count, no roles, no questions. Add Tabel "Narasumber Wawancara" (Kode, Peran, Situs, Tahap, Alasan pemilihan), commit to a minimum confirmation panel (e.g., one PM/engineering lead per site + one QA lead), state recording/transcription/coding, and put 5–7 draft questions keyed to Tabel 3.2's dimensions in 3.5 or Lampiran 3. Either add F1's notes to the Lampiran or drop the F1 sentence (line 673).

6. Update the schedule (15 min). Tabel 3.4 starts in September 2026; today is 26 October 2026. Shift to November 2026 onward and make the sidang month consistent with the program calendar; keep the table or switch to a month/week Gantt.

7. Add the "Penggunaan Generative AI" declaration (20 min). The thesis includes the table required by Peraturan Rektor UI No. 16 Tahun 2025 (after Bab 5, line 1720). If any GenAI was used (keyword suggestions, summarising papers, drafting, code), declare it in the same four-column form.

8. Complete the Desain Penelitian table (30 min). Add rows Pendekatan (metode campuran, kuantitatif dominan, sekuensial eksplanatori), Paradigma (pragmatisme/post-positivisme), Tujuan, Hasil Penelitian; rename "Desain Riset"; cite the design type (Creswell & Plano Clark) in the prose like the thesis cites Taherdoost/Mwita/Muzari for each row (lines 867–871).

9. Cite the analysis methods (1–2 h; if short on time, 30 min for the citations alone). Thesis 2.11 gives the theory behind its coding technique; the proposal's 3.4/3.6 name two-part regression, fixed effects, cluster-robust SE, permutation tests, content analysis and triangulation with no source. Add either a short 2.1.6 "Teknik Analisis Data" or citations in 3.6 for: two-part/hurdle models (e.g., Duan et al. 1983; Belotti et al. 2015 "twopm"), cluster-robust inference (Cameron & Miller 2015), case-study research in software engineering (Runeson & Höst 2009), qualitative content analysis (Hsieh & Shannon 2005), mixed-methods design (Creswell & Plano Clark 2018). Verify each reference before adding. Also name the software and decide LPM vs logit for part 1.

10. Terminology and unit consistency (20 min). "orang-hari" (3.2.2) vs "man-hour" (Tabel 2.8); "Desain Riset" vs "Desain Penelitian"; "feature relese" typo; PS2/PS4 heading prefixes (lines 571, 579).

### Can wait until after the proposal is accepted

- Answer SLR RQ1–RQ4 explicitly: a short table mapping the five PS to each SLR RQ, or a paragraph per RQ at the end of 2.3.6 (45 min). Alternatively drop RQ4 if you will not assess strength of evidence.
- One or two sentences explaining the low IEEE/Scopus import counts and the 25 full-text exclusions (20 min).
- Add 2–3 verbatim quotes in 1.2 (N1-17, N1-19, N1-20) in the thesis's quote-plus-code style (20–30 min).
- SLR flow diagram like thesis Gambar 2.1 (30 min) and a variable/model diagram in 3.4 (30 min).
- Data-dictionary table for the Jira/PMP export fields (45 min).
- Split the three longest paragraphs; trim 2.1.4 Delphi to what the triangulation argument needs (30 min).
- Reshape Tabel 1.1 to the 3-column Harapan/Kenyataan/Masalah form if your pembimbing prefers the template look (15 min).
- Add a "Publikasi" stage if the program requires it (thesis stage 10).
- Draft the Bab 4–5 outline in §6 into the DOCX as placeholder headings.

### Where the proposal is already stronger (do not "fix" these toward the thesis)

1. SLR rigour: four SLR RQs, a 10-item scored quality assessment with an explicit threshold, stage-wise exclusion counts and a named tool (Tabel 2.5–2.7) versus the thesis's eight yes/no criteria and a 16-study result of which only five are used.
2. Bab 3 analysis specification: equations, two operationalisations, controls, fixed effects, cluster-robust SE, a four-step specification ladder and three robustness tests, plus Masukan/Proses/Luaran tables for every stage; the thesis's 3.5 is one paragraph and its Bab 3 has four citations against your eighteen.
3. Penelitian sebelumnya: a labelled "Relevansi bagi penelitian ini" for each study, per-study Synthesis/Summarize cells and a three-pattern gap statement (line 609); the thesis's 3C+2S synthesis is one generic shared cell. Also Bab 1: a quantified organisational gap (Lampiran 2, >6% overrun, 50% vs 80% release rate) and a "Dampak" row that the thesis does not have.

Conventions in the thesis that do not transfer and should be ignored: BMC as-is/to-be, "Pemanfaatan AI dalam SDLC", the stakeholder/actor Venn diagram, the testing-instrument table, the eight IS-domain mindmap, action-research framing, open/axial/selective coding as the sole analysis theory, and the screenshot-heavy Bab 4. The transferable conventions are the ones listed in the must-do items: complete front matter, title = RQ1, a narasumber table with selection reasons, printed interview questions, a design table with Pendekatan/Paradigma/Tujuan/Hasil rows, a theory section for the analysis technique, the GenAI declaration, and a Bab 4 that walks each Bab 1 problem to a numbered recommendation.
