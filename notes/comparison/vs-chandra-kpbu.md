# Proposal KA (Condro) vs Karya Akhir Chandra Andriansyah (CSF KPBU AP Palapa Ring)

Date: 2026-10-26. Purpose: practical comparison two days before proposal submission.

Sources
- Proposal: `scratchpad/proposal/KA_Condro Wiyono.md` (docling from DOCX; 14,968 words incl. front matter and Lampiran).
- Reference: `guide/md/other-works/2406473066_Draft Tesis Chandra_Revisi_Sidang_akhir.md` (docling+OCR from PDF; 31,089 words; defended, post-sidang revision, July 2026; same supervisor, Betty Purwandari).

Line numbers below refer to these Markdown files. "KA-C" = Chandra's thesis, "P" = the proposal.

## 0. Conversion artefacts that affect judgement

Proposal (DOCX -> MD)
- Word multilevel numbering was flattened: body headings render as `# 2 PENDAHULUAN`, `## 2.1 Rumusan Masalah`, `# 3 STUDI LITERATUR`, `# 4 METODOLOGI`, while the real TOC (lines 150-220) shows BAB 1/2/3. I treat body chapter numbers as artefacts and use the TOC numbering (1.x, 2.x, 3.x) below.
- Figures are not embedded; only captions survive. I viewed `media/image2.png` (Gambar 1.1 mindmap), `image3.png` (Gambar 2.1 kerangka), `image4.png` (Gambar 3.1 alur) directly.
- Four paragraphs in 3.3.x render in bold (lines 682-716). This may be real formatting in the DOCX; check.
- Tabel 2.8 (3C2S) renders as five one-row tables each headed "Tabel 2. 8 Analisa 3C2S (sambungan)". Could be one Word table split across pages with "repeat header row", or five separate tables; check.
- Tables are otherwise intact; the TOC, DAFTAR GAMBAR/TABEL are real Word text, so their inconsistencies with the body are real.

Thesis (PDF -> MD)
- DAFTAR ISI is a garbled table (lines 216-312); I rebuilt the outline from body headings.
- "BAB 1 PENDAHULUAN" heading appears after the 1.1 text (page-header ordering); paragraphs on lines 427-475 are broken into one-line fragments; formulas appear as `<!-- formula-not-decoded -->`.
- Tabel 2.10 (3C+2S) is split into three fragments; the "Synthesise" row shows the same sentence under all six PS columns, almost certainly a merged cell rendered six times rather than an authoring error.
- Tabel 2.5 (factor x paper matrix) has merged columns (P3 P4); counts per factor are unreliable.

## 1. Section inventory, side by side

| Part | Proposal (Condro) | KA-C (Chandra) | Gap |
|---|---|---|---|
| Halaman pernyataan orisinalitas | yes (no NPM, no date) | yes | P: fill |
| Halaman pengesahan | yes (no NPM, Dewan Penguji blank) | yes | P: fill NPM |
| Halaman pernyataan penggunaan kecerdasan artifisial | no | yes (TOC line 219) | **P lacks** |
| Kata pengantar | yes; "Ibu Betty", "Jakarta, <tanggal>" | yes; full supervisor name and title, dated | P: fill |
| Abstrak / Abstract | template placeholders only (lines 108-126) | filled, with Kata kunci | **P lacks** |
| Daftar isi/gambar/tabel/lampiran | yes, stale (see 5) | yes | P: regenerate |
| 1.1 Latar Belakang | yes | yes | - |
| 1.2 Rumusan Masalah (Tabel 1.1 + mindmap) | yes (Tabel I.1 + Gambar 1.1) | yes (Tabel 1.1 + Gambar 1.3) | - |
| 1.3 Pertanyaan Penelitian | 2 RQs (+ struck-through old RQ left in) | 1 RQ | P: delete strikethrough |
| 1.4 Tujuan | 2 items | 2 items | - |
| 1.5 Manfaat | Teoretis (a,b) / Praktis (a,b) | 3 flat items | P stronger |
| 1.6 Ruang Lingkup | 3 items (sites, period, unit, triangulation) | 2 generic items | P stronger |
| 1.7 Sistematika | per-chapter paragraphs | single paragraph | P promises sections it lacks |
| 2.x SLR protocol | 2.2.1-2.2.3; PICOC table, 4 SLR RQs, 5 DBs, string, I/E, QA(10), Tabel 2.6-2.7 | 2.1.1-2.1.3; PICOC list, 1 SLR RQ, 7 DBs, string, Tabel 2.1 I/E, Tabel 2.2 QAC(6), Gambar 2.1-2.7 screenshots, Tabel 2.3 per-DB funnel, Tabel 2.4 list of 17 included, Tabel 2.5 factor x paper matrix, Tabel 2.6-2.7 | KA-C: per-DB funnel, list of included; P: RQs, QA depth |
| 2.x Teori | 2.1.1-2.1.5 (SEE, GSD, CSF PM-GSD, Delphi family, kongruensi sosio-teknis) + Tabel 2.1-2.3 | 2.2.1-2.2.4 (KPBU, CSF, Delphi with consensus formulas + Tabel 2.8 thresholds, AHP with Saaty + CR) | KA-C defines its analysis method in Bab 2; **P has no method-theory subsection for the two-part model** |
| 2.x Penelitian sebelumnya | 2.3.1-2.3.5 PS1-PS5 (headings inconsistent) + 2.3.6 Tabel 2.8 3C2S + gap paragraph | 2.3.1-2.3.6 PS1-PS6 + Tabel 2.10 3C+2S + Tabel 2.11 sintesis metodologi | **P lacks** methodology-per-PS table |
| 2.x Metodologi penelitian (method comparison) | none | 2.4 + Tabel 2.12 (ANP vs Delphi-AHP vs SEM) | **P lacks** |
| 2.x Kerangka | 2.4 Gambar 2.1 + 4 paragraphs | 2.5 Gambar 2.9 + 1 paragraph | P stronger |
| 3.1 Desain | Tabel 3.1 (9 rows, 1 duplicate) | Tabel 3.1 (8 rows) | see 4 |
| 3.x Studi kasus & sumber data | 3.2.1-3.2.4 | none in Bab 3 (4.1 Organisasi Studi Kasus in Bab 4) | P stronger |
| 3.x Alur penelitian | Gambar 3.1 + 9 stages with IPO tables | Gambar 3.1-3.3 + 11 stages, paragraph each | P more detailed, but stage 2 heading missing, stage 8 table duplicated |
| 3.x Model analisis / operasionalisasi | 3.4 + Tabel 3.2 | n/a (defined in 2.2.3-2.2.4) | - |
| 3.x Instrumen | 3.5 Tabel 3.3 (3 rows: tujuan/luaran) | 3.3.2 (scale meaning, 3-part questionnaire, open items), 3.3.3 Uji keterbacaan Tabel 3.2, 3.3.4 Tabel 3.3 kriteria ahli, full instrument in Lampiran | **P lacks** narasumber table, guide content, pilot |
| 3.x Pengolahan/analisis | 3.6 | 3.4.1-3.4.2 (refers to thresholds in 2.2.3.5, CR<0.1) | P names techniques but no thresholds |
| Ancaman validitas / etika | none (promised in 1.7 and Bab 3 intro) | none (5.2 Keterbatasan only) | both lack; P must deliver what it promises |
| Jadwal | 3.7 Tabel 3.4 (list) | n/a | P dates already past |
| Bab 4-5 | "Belum dimulai." | complete | remove placeholders |
| Penggunaan Generative AI | none | section before Daftar Pustaka (line 1699) | **P lacks** |
| Daftar pustaka | 34 entries, APA-ID, DOIs; 8 cited works missing | 31 entries, some garbled | P: complete |
| Lampiran | L1 transkrip N1 (N1-01..22), L2 effort report | transkrip (NS codes), kuesioner Delphi (demografi, 21 faktor + uraian, 3 open Qs), L2 | P: add interview guide |

## 2. Bab 1

Latar belakang depth
- KA-C 1.1 (lines 371-405): ~1,000 words, 7 paragraphs, Gambar 1.1 (map). Citations: Kadang 2022 (x2), Ikhsanti 2025 (x3), Perpres 38/2015, Bappenas 2025, BAKTI 2023, Suhendra & Satrio 2020, Taulu & Kurniawan 2025. Two paragraphs (lines 393, 397) have no citation. No internal organisational numbers in 1.1; interview evidence (NS.09, NS.15, NS.18, NS.19) first appears in 1.2.
- P 1.1 (lines 270-282): ~830 words, 7 paragraphs, every paragraph cited (Alqahtani 2024 x4, Herbsleb & Moitra 2001, Bundhun & Sungkur 2021, Ijaz 2022 x2, Khan 2021). Organisational data in paragraphs 3-4: interview codes N1-06, N1-11, N1-14, N1-17..N1-22 and Lampiran 2 numbers (>6% manpower overrun, 50% vs 80% release rate).
- Verdict: P is at least as deep and better cited. Two fixes: (a) the ">6%" is never derived; Lampiran 2 gives Required 1729.5 vs Occupied 1834.22, i.e. +6.1%; add one sentence with the computation so an examiner can verify, and give Lampiran 2 a caption, units and period. (b) Lampiran 2 "Actual Head Count" is filled only for the ALL row; either explain or drop the column.

Rumusan masalah presentation
- KA-C 1.2 (lines 407-506): Tabel 1.1 is 3 columns (Harapan | Kenyataan | Masalah) x 4 rows by regulatory dimension; every Harapan cell cites Permen Bappenas 7/2023, every Kenyataan cell cites NS codes. Then Gambar 1.3 mindmap (4 dimensions, NS codes, centre "belum optimal"), then one paragraph per dimension (4), a synthesis paragraph and an aim paragraph. ~1,900 words.
- P 1.2 (lines 284-319): Tabel I.1 is 4 rows (Harapan | Kenyataan | Masalah | Dampak) x 1 column, citing N1 codes and Lampiran 2. Mindmap (image2.png) uses Alqahtani's 5 dimensions; leaves cite both N1 codes and literature (Shameem 2018, Khan 2021, Javed 2023, Kamal 2020, Matthiesen 2023, "Ali & Lai 2021"). One paragraph per dimension (5), each ending with 2-3 citations, then a synthesis paragraph. ~1,250 words.
- Differences that matter: (a) P's mindmap caption "Gambar 1.1 Analisis Akar Masalah" sits after 1.4 Tujuan (line 335), i.e. the figure floated out of 1.2; KA-C places Gambar 1.3 immediately after Tabel 1.1. (b) "Ali & Lai, 2021" on the mindmap is not in the Daftar Pustaka. (c) Caption "Tabel I.1" (Roman) vs "Tabel 1.1" in the list. (d) KA-C ties Harapan to regulation; P ties Harapan only to the narasumber. Optional: add a literature benchmark in the Harapan row (e.g. Jorgensen 2004's 30-40% overrun as "typical", company's 80% release target as policy).

RQs, tujuan, manfaat, ruang lingkup, sistematika
- RQs: KA-C one RQ as a sentence (line 512). P two numbered RQs (lines 327-328) preceded by a struck-through earlier RQ ("~~Bagaimana rancangan metode estimasi ... variabel penyesuai~~", line 326) and RQ2 ends with "??". Delete the strikethrough, fix punctuation.
- Tujuan: both two numbered items mapped 1:1 to RQs. Fine.
- Manfaat: KA-C three flat items (policy makers, PJPK institutional learning, academic). P splits Teoretis/Praktis with sub-items. P is better structured.
- Ruang lingkup: KA-C two generic items. P three concrete items with period (Q3 2024-Q2 2026) and unit of analysis. Consider adding explicit exclusions (ticket types excluded, tickets without a recorded estimate, no causal claim) - 10 min.
- Sistematika: KA-C one paragraph; P per-chapter paragraphs. P's Bab 3 description (line 368) and the Bab 3 intro (line 637) promise "ancaman terhadap validitas, etika penelitian" which do not exist in Bab 3. Either add the sections (recommended, see 7) or edit both sentences.
- Neither document uses a Phillips & Pugh-style table; no need to add one.

## 3. Bab 2

SLR protocol detail
- KA-C 2.1 (lines 543-782): PICOC as bullets with Comparison left blank ("-"); one SLR RQ; 7 databases named but the text twice says "4 (empat) database" (lines 615, 645), an internal inconsistency; one-line search string; Tabel 2.1 inclusion IN1-IN4 and exclusion EX1-EX4 with codes; Tabel 2.2 QAC six questions scored 1/0.5/0 with threshold 5; Gambar 2.1-2.7 screenshots of each database search; Tabel 2.3 per-database funnel (6,106 -> 275 -> 47 -> 17); Tabel 2.4 lists all 17 included studies; Tabel 2.5 factor x paper matrix (21 factors); Tabel 2.6 dimensions from regulation; Tabel 2.7 factors grouped by dimension with citations. The SLR output directly becomes the Delphi instrument.
- P 2.2 (lines 460-558): PICOC as Tabel 2.4 with all five elements defined; four typed SLR RQs (deskriptif, eksplanatori, keterkaitan MP, kekuatan bukti); 5 databases; multi-term string; 5 inclusion + 6 exclusion criteria (prose, no codes); Tabel 2.5 ten QA questions with a "Dimensi" column, 0/1/2 scoring, max 20, threshold >=10; Parsifal named; Tabel 2.6 imports per DB (398); Tabel 2.7 overall funnel (398 -> 393 -> 30 -> 5).
- Gaps in P relative to KA-C: no per-database counts after the import stage; no list of the 30 full-text studies with QA scores (KA-C lists all 17 included); the four SLR RQs are never explicitly answered anywhere in 2.3-2.4 (KA-C's single SLR RQ is answered by Tabel 2.5/2.7). Only 5 included vs 17 will draw a question; one sentence explaining the strict intersection (GSD AND estimation, QA >= 10/20) is enough for the proposal.
- Where P is stronger: PICOC completeness, RQ typology, QA depth and explicit scoring rule. KA-C's protocol is thinner on all three.

Theory subsections
- KA-C 2.2: four subsections; two definitional (KPBU, CSF), two methodological (Delphi with 5 sub-steps and three consensus statistics incl. Tabel 2.8 interpretation thresholds; AHP with Saaty scale Tabel 2.9, GMM weights, lambda-max, CI, CR). All mechanics of the analysis are fixed in Bab 2 with citations (Skulmoski 2007, Okoli & Pawlowski 2004, Makvilay 2024, Belhadi 2019, Saaty & Vargas 2012), which is why KA-C's Bab 3 can be short.
- P 2.1: five substantive subsections with three synthesised tables (Tabel 2.1 taxonomy, Tabel 2.2 GSD dimensions vs estimation impact, Tabel 2.3 five CSF dimensions with FAHP priority) and a paragraph weighing contradictory evidence (Mauerer 2022 vs Kula 2022). Stronger on domain theory than KA-C.
- The asymmetry: P has no subsection defining the two-part model, fixed effects, cluster-robust SE, leave-one-team-out, stratified permutation, and cites no methodological source for any of them (Bab 3 has 18 citation markers, none for the statistical method). KA-C's convention is to define and cite the analysis method in Bab 2 and only point back to it in Bab 3.

Penelitian sebelumnya
- KA-C 2.3: PS1-PS6, each heading "PS n - full title (citation)", 1-4 paragraphs, no explicit relevance sentence. Tabel 2.10 3C+2S is transposed (PS as columns; rows Compare / Contrast / Criticise / Summarise / Synthesise). Tabel 2.11 "Sintesis" gives methodology per PS (Mixed-Method; instruments; analysis). Tabel 2.12 compares candidate methods (ANP, Delphi-AHP, SEM) on proses utama, konsep, hasil akhir, manfaat, kekurangan, followed by the choice.
- P 2.3: PS1-PS5; headings inconsistent (2.3.1 "PS1 -", 2.3.3 "PS3 -", but 2.3.2/2.3.4/2.3.5 have no PS label); each study ends with an explicit "Relevansi bagi penelitian ini:" sentence (better than KA-C). Tabel 2.8 3C2S with PS as rows, columns Compare/Contrast/Criticize/Synthesis/Summarize; rendered as five one-row tables. A 3-pattern gap paragraph follows (line 620) - good.
- P lacks the Tabel 2.11 and Tabel 2.12 analogues. A "metodologi per PS" table (PS | desain | data | n | analisis) is 20 minutes and feeds directly into a method-comparison table (OLS on log ratio vs two-part/hurdle vs Tobit vs mixed-effects) that justifies the two-part model the way KA-C's Tabel 2.12 justifies Delphi-AHP.

Kerangka teoretis/konseptual
- KA-C 2.5: Gambar 2.9 is three boxes (Regulasi -> CSF Proyek <- CSF literature) and one explanatory paragraph.
- P 2.4: Gambar 2.1 (image3.png) has three labelled aspects (konseptual, empiris, metodologis) with cited boxes feeding "Model Analisis Dua-Bagian", and four paragraphs explaining each aspect and how they connect. Clearly stronger.
- Fix the naming: heading says "Kerangka Konseptual" (line 622), text, DAFTAR GAMBAR and the alur table say "Kerangka Teoretis", the TOC says "Penyusunan Model Kerangka Kerja Konseptual" numbered 2.1 (line 188). Pick "Kerangka Teoretis" (KA-C's term) and make TOC, heading, figure caption and 3.3.3 agree.

## 4. Bab 3

Desain penelitian table
- KA-C Tabel 3.1 rows: Klasifikasi; Rancangan Penelitian; Metode Penarikan Kesimpulan; Sumber Data; Responden; Metode Pengumpulan Data; Instrumen Penelitian; Metode Olah Data.
- P Tabel 3.1 rows: Klasifikasi; Jenis menurut manfaat; Kajian; Unit analisis; Sumber data; Metode pengumpulan data; Metode analisis; Metode validasi; Klasifikasi (duplicate last row, line 656).
- Add rows "Metode penarikan kesimpulan" (deduktif for RQ1, abduktif/induktif for RQ2), "Narasumber", "Instrumen"; delete the duplicate. Rename heading "3.1 Research Design" (English, italic, line 639) to "Desain Penelitian" as in the TOC and KA-C.

Alur penelitian
- KA-C: Gambar 3.1-3.3, vertical stacked boxes, each with Input / Proses / Output cells and icons, legend, 11 stages; 3.2.1-3.2.11 one paragraph each written as "Masukan ... luaran ...".
- P: Gambar 3.1 (image4.png) three-column IPO flow, 9 stages, with brackets "Telah dilaksanakan (Bab 1 dan Bab 2)" / "Dirancang dalam proposal ini" / "Rencana penelitian" - clearer than KA-C's figure. Each stage has an IPO table plus a paragraph. More detailed than KA-C.
- Real defects: (a) stage 2 (SLR) has no heading; the IPO table at line 688 follows stage 1's paragraph directly and the TOC jumps 3.2.1 -> 3.2.3. (b) Stage 8 "Triangulasi Kualitatif dan Konfirmasi Temuan" (line 734) has an IPO table that is a verbatim copy of stage 7's (input "Dataset tiket bersih; spesifikasi model dua-bagian", output "Koefisien keterkaitan ..."), wrong for triangulation; the figure's stage-8 cells ("Hasil analisis statistik; kodebuku wawancara" -> "Interpretasi temuan tervalidasi") are the correct content. (c) Stage headings are numbered 3.2.x under section 3.3. (d) TOC still lists titles from an earlier Delphi/COCOMO design ("3.2.6 Pengumpunan Data Wawancara", "3.2.7 Kalibrasi Nilai EM dari Data Historis Jira", "Tabel 3.3 Skala Penilaian Effort Multiplier pada Kuesioner Delphi") that no longer exist in the body. (e) Cross-references "Subbab 3.3.7" and "Subbab 3.3.8" (lines 629, 786) point to stage headings numbered 3.2.7/3.2.8.

Instruments
- KA-C 3.3.2-3.3.4: Likert 1-7 with the meaning of each score listed (lines 1149-1156); questionnaire in three parts (demografi, tertutup, terbuka); open questions; Tabel 3.2 Daftar Responden Uji Keterbacaan (5 respondents: kode, instansi, alasan); Tabel 3.3 Daftar Kriteria Ahli (kode, instansi, pengalaman > 5 tahun, alasan); panel-size justification (Skulmoski 10-15); delivery via email/WhatsApp/Google Form; 7-day window; full instrument in Lampiran (21 factors with uraian, 3 open questions).
- P 3.5: Tabel 3.3 lists three instruments with tujuan/luaran only; the confirmation guide "akan disusun setelah analisis kuantitatif selesai"; no narasumber table (who, how many, which site, selection reason); no pilot/uji keterbacaan; the problem-identification guide exists only implicitly as the questions in Lampiran 1.
- Needed for parity: (a) a Tabel "Kriteria dan rencana narasumber wawancara konfirmasi" (kode, peran, situs, pengalaman, alasan, target n, e.g. 1 PM + 1 engineering lead per site = 4-6); (b) a draft panduan wawancara konfirmasi as a table (Dimensi GSD -> pertanyaan -> temuan kuantitatif yang dikonfirmasi), even with findings marked "[diisi setelah analisis]"; (c) one sentence on uji keterbacaan of the guide; (d) for the pipeline, state the assignee-matching rule and a quality threshold (e.g. tickets with any unresolved assignee are flagged and excluded, which 3.2.3 already half-says).

Data collection, population, sampling
- KA-C: 3.3.1 Studi Dokumen (regulations), 3.3.4 panel size justified from literature, criteria in Bab 3, actual n (13 Delphi, 8 AHP) reported in Bab 4 with demographic tables (Tabel 4.3, 4.4).
- P: 3.2.2-3.2.4 describe fields, period, 19 teams and the one-way nature of the effort gap (strong and absent in KA-C). Missing: expected ticket N (even approximate), filters, and the primary-data plan (who, when). The 5 September 2025 interview with N1 and the discussion with F1 are described but F1 has no transcript in Lampiran 1.

Analysis method detail
- KA-C: named techniques with decision rules: Median >= 5 and QD <= 0.5 (Tabel 2.8), CR < 0.1, GMM; tools (Excel, bpmsg.com) named in Bab 4.
- P 3.4/3.6: two-part model (LPM/logit + log-linear), controls, team and quarter fixed effects, cluster-robust SE, four nested specifications, leave-one-team-out, stratified permutation, specificity by effort category and role-site. Criteria stated only as "signifikansi statistik dan konsistensi arah koefisien". Missing: alpha, effect-size reporting (odds ratio / exp(beta)-1), permutation iterations, pass rule for leave-one-team-out, multiple-comparison note for the specificity tests, software (Python is named for scripts; no library), and the qualitative procedure (deductive codebook from the five dimensions? single coder? member check = the confirmation interview?). A "Kriteria keputusan" table analogous to KA-C's Tabel 2.8 closes this.

Validity threats, ethics, limitations
- Neither has Bab 3 sections. KA-C has 5.2 Keterbatasan (two bullets). P's own QA5 criterion (Tabel 2.5) scores other studies on "ancaman terhadap validitas ... beserta mitigasinya", and P's 1.7 and Bab 3 intro promise such sections. An examiner will notice the proposal failing its own standard. Add 3.8 Ancaman terhadap Validitas (construct: one-way effort gap, matching error; internal: task type and seniority confounding; external: single organisation, nearshore insourcing; reliability: scripted pipeline) and 3.9 Etika (company anonymised as XYZ, assignee emails hashed, permission letter, informed consent for interviews). Standard citations: Runeson & Host 2009, Wohlin et al. 2012.

Jadwal
- KA-C: none (final document). P: Tabel 3.4 list format (not Gantt), "selesai Desember 2026", items 1-2 dated September-October 2026, already past at submission (28 Oct 2026). Re-date. Gantt optional; MTI examiners accept the list.

## 5. Writing and presentation

Length (words, Bab 1 / 2 / 3): P 2,290 / 5,738 / 2,880 = 10.9k. KA-C 3,399 / 9,279 / 2,629 = 15.3k (KA-C Bab 2 includes roughly 2.5k words of tables 2.5-2.7 and method formulas). P's Bab 3 is longer than KA-C's.

Paragraphs (Bab 1-3, >30 words): P 67 paragraphs, mean 96 words, 8 over 150 (max 184). KA-C 108 paragraphs, mean 72 words, 2 over 150. P's long paragraphs are in 1.1 (line 272), 1.2 dimension paragraphs, 2.1.2, 2.1.3, 2.3.6 synthesis, 3.2.2. Splitting the eight longest is 20 minutes.

Citation markers (regex approximation): P 20 / 67 / 18 per chapter; KA-C 11 / 179 / 7 (KA-C Bab 2 inflated by Tabel 2.7 citation lists; prose-only roughly 60). P's Bab 1 and Bab 3 are more densely cited than KA-C's.

Figures and tables: P 3 figures (1/1/1) and 13 tables (1/8/4) in Bab 1-3. KA-C Bab 1-3: 12 figures (3/9/3; seven of Bab 2's are database screenshots) and 15 tables (1/12/3); Bab 4: 3 figures, 13 tables.

Language: P uses "dkk." consistently, italicises English terms, Indonesian locale in references ("Dalam", "hlm."). KA-C uses "et al.", has a systematic "penulisan" for "penelitian" (search-replace damage throughout), typos ("Critcal Succes", "Pairwaise Comparation", "skala satly"). P typos: "Pengumpunan" (TOC, twice), "feature relese", "pemprogram", "Analisa 3C2S" (baku: analisis), ":." at line 485, "??" at line 328, "Tabel I.1", heading "Research Design" in English, "Lima Dimensi Faktor Keberhasilan PM-GSD" fine. "effort" is italic in most places but not all.

Placeholders left in P: Abstrak/Abstract template text and "<nama>", "<judul>", "<titlte>", pembimbing dot leaders (lines 108-126); "Jakarta, <tanggal>" and "Ibu Betty" (KA-C: "Ibu Betty Purwandari, S.Kom., M.Sc., Ph.D"); Halaman Pengesahan without NPM/date/Dewan Penguji; Bab 4 and Bab 5 "Belum dimulai." (lines 803-809); struck-through RQ (line 326).

References: P 34 entries, APA 7 with DOIs, cleaner than KA-C's 31 (KA-C has author affiliations pasted into two entries and two undated entries). But P cites eight works with no entry: Herbsleb & Moitra 2001 (cited 5x), Cataldo dkk. 2008 (4x), Lamersdorf dkk. 2010 (4x), Kula dkk. 2022 (2x), Sierra dkk. 2018, Mauerer dkk. 2022, Nguyen-Duc dkk. 2015, Mockus & Herbsleb 2001 (Tabel 2.2 source); plus "Ali & Lai 2021" on the mindmap. Kitchenham & Charters 2007 entry is truncated ("*2*."; should be EBSE Technical Report EBSE-2007-01, Keele/Durham).

Generative AI statement: KA-C has a front-matter "Halaman Pernyataan Penggunaan Kecerdasan Artifisial" and a "Penggunaan Generative AI" table (No | Alat | Prompt dan Hasil | Bagaimana hasil digunakan) citing Peraturan Rektor UI 16/2025. P has neither. Check the current MTI proposal template; the defended KA from the same supervisor has it, so include it.

## 6. Bab 4-5 structure of the thesis (headings only)

BAB 4 HASIL DAN PEMBAHASAN
- 4.1 Organisasi Studi Kasus (4.1.1 Komdigi, 4.1.2 BAKTI, 4.1.3 Badan Usaha Pelaksana x3, 4.1.4 PII; Gambar 4.1 organisasi proyek, Gambar 4.2 struktur BAKTI)
- 4.2 Uji Keterbacaan (Tabel 4.1 hasil, Tabel 4.2 perbaikan)
- 4.3 Pengumpulan Data (4.3.1 Kuesioner Delphi with 4.3.1.1 Demografi Ahli Tabel 4.3; 4.3.2 Kuesioner Perbandingan Berpasangan with demografi Tabel 4.4)
- 4.4 Pengelolaan Data (4.4.1 Pengolahan Data Delphi Tabel 4.5; 4.4.2 Pengolahan Data AHP: 4.4.2.1-4.4.2.5 per dimension Tabel 4.6-4.10, 4.4.2.6 Bobot Global Tabel 4.11-4.12, Gambar 4.3 hierarki)
- 4.5 Pembahasan (4.5.1-4.5.5 per dimension)
- 4.6 Implikasi (4.6.1 Akademis; 4.6.2 Praktis with Tabel 4.13 Implikasi Teknis mapping each factor to Perpres/Permen articles)

BAB 5 KESIMPULAN DAN SARAN
- 5.1 Kesimpulan (answers the RQ with the ranked list), 5.2 Keterbatasan Penelitian, 5.3 Saran

Then: Penggunaan Generative AI, Daftar Pustaka, Lampiran (transkrip, kuesioner).

Mapping for the proposal's eventual Bab 4: 4.1 Profil organisasi dan data (move or mirror 3.2.1; add team/site distribution tables), 4.2 Pengumpulan dan pembersihan data (funnel of tickets per step, matching-quality report as promised in 3.2.3), 4.3 Statistik deskriptif (per site composition, per effort category), 4.4 Hasil model dua-bagian (Tabel per specification 1-4, both parts), 4.5 Uji ketahanan (leave-one-team-out, permutasi, spesifisitas), 4.6 Triangulasi kualitatif (kodebuku, confirmation interviews with demographic table like Tabel 4.3), 4.7 Pembahasan (per RQ, then per GSD dimension of Tabel 3.2), 4.8 Implikasi (akademis; praktis as a table mapping findings to estimation-practice changes and PMP features, like Tabel 4.13). Bab 5: 5.1 Kesimpulan per RQ, 5.2 Keterbatasan, 5.3 Saran.

## 7. Prioritised recommendations

### Must do before submission

1. Complete the Daftar Pustaka. Add entries for Herbsleb & Moitra 2001, Cataldo dkk. 2008, Lamersdorf dkk. 2010, Kula dkk. 2022, Sierra dkk. 2018, Mauerer dkk. 2022, Nguyen-Duc dkk. 2015, Mockus & Herbsleb 2001; either add Ali & Lai 2021 or remove it from the mindmap; fix the Kitchenham & Charters 2007 entry. Why: the first thing an examiner checks; KA-C's list matches its text. Effort: 30-45 min.
2. Remove drafting residue and fill front matter. Delete the struck-through RQ and the "??" (line 326-328); write the Abstrak/Abstract (masalah, metode, hasil yang diharapkan, plus Kata kunci as KA-C does); fill nama, NPM, judul, full supervisor name/title, tanggal; replace "Belum dimulai." in Bab 4-5 with nothing (drop the chapters) or a one-line "akan disusun setelah pelaksanaan penelitian". Why: KA-C's front matter is the template filled in; placeholders read as unfinished. Effort: 45-60 min.
3. Fix Bab 3 structure and regenerate TOC/lists. Add the missing stage-2 heading (3.3.2 Studi Literatur); replace stage 8's duplicated IPO table with the figure's content; delete the duplicate "Klasifikasi penelitian" row in Tabel 3.1; renumber stage headings 3.3.1-3.3.9; un-bold the four paragraphs; rename "Research Design" to "Desain Penelitian"; choose "Kerangka Teoretis" everywhere; fix "Tabel I.1"; fix cross-references (3.3.7/3.3.8, 2.4); then regenerate TOC, DAFTAR GAMBAR, DAFTAR TABEL so the stale "Kalibrasi Nilai EM" and "Skala Penilaian Effort Multiplier" titles disappear. Why: KA-C's lists match its body; stale titles from the old Delphi/COCOMO design invite questions about what the design actually is. Effort: 60-90 min.
4. Add 3.8 Ancaman terhadap Validitas and 3.9 Etika Penelitian (and keep 3.7 Jadwal). Why: promised in 1.7 and the Bab 3 intro; the proposal's own QA5 criterion demands it of others; KA-C only has 5.2 Keterbatasan, so this also puts P ahead. Effort: 60 min.
5. Add the narasumber table and a draft confirmation-interview guide, with one sentence on uji keterbacaan. Why: KA-C Tabel 3.2/3.3 and its Lampiran show the instrument before data collection; RQ2 depends entirely on these interviews and the proposal currently defers the instrument. Effort: 60-90 min.
6. Add a "Kriteria keputusan analisis" table and method citations. Rows: alpha (0.05), SE (cluster-robust per team), effect size reported (OR and exp(beta)-1), consistency rule across specifications 1-4, leave-one-team-out pass rule, permutation (e.g. 1,000 draws, stratified), specificity tests, software (Python: statsmodels/linearmodels or R). Cite the two-part model (e.g. Belotti dkk. 2015; Duan dkk. 1983), cluster-robust SE (Cameron & Miller 2015) and permutation tests. Why: KA-C fixes thresholds (Tabel 2.8, CR < 0.1) and cites every method; P's analysis cites nothing. Effort: 45-60 min.
7. Re-date Tabel 3.4 (items dated September-October 2026 are already past) and make "selesai Desember 2026" consistent with it. Effort: 10 min.
8. Add the Generative AI declaration (front-matter page and table) per Peraturan Rektor UI 16/2025, following KA-C's format. Effort: 20-30 min (after checking the MTI proposal template).
9. Move Gambar 1.1 into 1.2 next to its discussion; add one sentence deriving the 6% from Lampiran 2 and give Lampiran 2 a caption with units and period. Effort: 15 min.
10. Standardise PS headings (PS1-PS5 all labelled) and make Tabel 2.8 one table with a repeating header; split the eight paragraphs over 150 words. Effort: 30 min.

Total for 1-10: roughly 7-8 hours, feasible in two days.

### Can wait until after the proposal is accepted

11. Add 2.1.6 "Model dua-bagian dan uji ketahanan" defining the method family with citations, so Bab 3 can point back to it the way KA-C's 3.4 points to 2.2.3-2.2.4. 2-3 h.
12. Add a methodology-per-PS table (like KA-C Tabel 2.11) and an analysis-approach comparison table (like Tabel 2.12: OLS on log(actual/estimate) vs two-part vs Tobit vs mixed-effects) ending in the choice. 1-1.5 h.
13. Answer SLR RQ1-RQ4 explicitly in a short table, or cut to two SLR RQs. 1 h.
14. Lampiran with the 30 full-text studies and their QA scores; per-database funnel like Tabel 2.3; a PRISMA-style figure. 1-2 h.
15. Expected ticket N, descriptive plan, a minimum-detectable-effect note. 1 h.
16. Qualitative procedure: deductive codebook from the five dimensions, second coder or member check, how the confirmation interview is recorded. 45 min.
17. Gantt version of Tabel 3.4. 20 min.
18. Prepare the Bab 4 skeleton from the mapping in section 6.

### Where the proposal is already stronger than the thesis

- SLR protocol: full PICOC table, four typed SLR RQs, ten-item QA with explicit 0/1/2 scoring and threshold, versus KA-C's blank Comparison, one RQ, six-item QA and the "4 vs 7 database" inconsistency.
- Theory and framework: five substantive subsections with synthesised tables and a weighed-evidence paragraph; Gambar 2.1 explained in four paragraphs versus KA-C's three-box figure and one paragraph.
- Alur and data: IPO table per stage with a done/designed/planned partition; 3.2.2's reflection on the one-way effort gap and its consequence for the model has no analogue in KA-C.
- Writing conventions: every paragraph of Bab 1 cited, "dkk." and italics used consistently, no systematic word-replacement damage; KA-C has "penulisan" for "penelitian" throughout and several typos that survived the sidang.
- Manfaat and ruang lingkup are more specific.

Do not copy KA-C's weaker habits: screenshots of database searches (Gambar 2.1-2.7) add pages but no information; the transposed 3C+2S with a merged "Synthesise" row is harder to read than P's row-per-study layout.
