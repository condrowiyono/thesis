# Gate 3: keselarasan (2026-12-05, skenario campuran)

Peta: `karya-akhir/gates/alignment.yaml`. Butir: 4 M, 2 PP, 13 T, 4 C, 2 P, 13 E, 7 K. Hasil: **0 error**, 8 warn, 8 info.

Bukti dibaca dari teks naskah, bukan dari peta: ● = tautan dinyatakan dan teks elemen Bab 3 mengutip kunci, memakai istilah, atau merujuk subbab teori itu; ◐ = teks hanya menyebut keluarga "mekanisme kandidat"; ○ = tautan dinyatakan tetapi teksnya tidak menunjukkannya.

## 1. Masalah → PP → teori Bab 2 → metode Bab 3

| M | Masalah | PP | Diselesaikan oleh (Bab 2) | Ditangani oleh (Bab 3) |
|---|---|---|---|---|
| M1 | Estimasi proyek OKR tidak akurat (masalah inti) | PP1, PP2 | T-akurasi, T-alasan | E8, E9 |
| M2 | Praktik estimasi (cabang Gambar 1.1) | PP2 | T-penilaianAhli, T-umpanBalik | E12, K7 |
| M3 | Manajemen proyek, beban komunikasi lintas situs (cabang Gambar 1.1) | PP1 | T-alasan, T-lintasSitus | K4, K5 |
| M4 | Akar masalah (tidak ada perbandingan estimasi dengan realisasi), ujung cabang praktik estimasi | PP1, PP2 | T-korkon, T-PS1 | E7, E8, E9, E12, K1, K7 |

## 2. PP ⇄ Tujuan

| PP | Konsep wajib | Masalah | Elemen metode / probe |
|---|---|---|---|
| PP1 | keterkaitan (PP, T); komposisi tim lintas situs (PP, T); korelasi (PP, T); konsistensi (PP, T); proyek OKR (PP, T) | M1, M3, M4 | E1, E2, E3, E13, E4, E5, E6, E7, E8, E9, E10, E11, K1, K2, K3, K4, K5, K6 |
| PP2 | rekomendasi (PP, T); effort estimation (PP, T); berdasarkan (keterkaitan tersebut|temuan tujuan pertama) (PP, T) | M1, M2, M4 | E1, E2, E3, E6, E11, E12, K7 |

## 3. Teori dan mekanisme Bab 2: dipakai di Bab 3?

| T/C | Konsep | Dipakai oleh (bukti) | Dinyatakan tanpa bukti | Menyelesaikan M | Mendasari P | Status |
|---|---|---|---|---|---|---|
| T-penilaianAhli | Estimasi effort dengan penilaian ahli, yang dominan dan cenderung terlalu optimis | E4 (kunci) | – | M2 | – | dipakai |
| T-umpanBalik | Umpan balik akurasi; perbandingan estimasi-realisasi saja belum cukup, perlu kaitan faktor dengan effort | E2 (istilah), E12 (kunci), K7 (kunci) | – | M2 | – | dipakai |
| T-akurasi | Akurasi estimasi dan batas kesalahan 25 persen; statistik akurasi mengukur aspek berbeda | E13 (kunci) | – | M1 | P2 | dipakai |
| T-alasan | Lima tema alasan estimasi tidak akurat, termasuk perubahan lingkup dan beban komunikasi lintas situs | K3 (kunci) | – | M1, M3 | P2 | dipakai |
| T-korkon | Korelasi dan konsistensi estimasi, setelah kecocokan proksi realisasi diperiksa | E2 (istilah), E13 (kunci), E7 (istilah), E8 (kunci), E9 (kunci), E10 (istilah) | – | M4 | P1, P2 | dipakai |
| T-lintasSitus | Pekerjaan lintas situs dan komposisi tim lintas situs; lebih lama karena lebih banyak orang | E4 (kunci), E5 (kunci) | – | M3 | – | dipakai |
| T-PS1 | Membandingkan estimasi dengan realisasi melalui proksi, korelasi, dan konsistensi terhadap garis ideal | E3 (kunci), E13 (kunci), E4 (istilah), E5 (kunci), E7 (istilah), E8 (kunci), E9 (kunci), K2 (kunci) | – | M4 | – | dipakai |
| T-PS2 | Estimasi ulang setelah perencanaan berkaitan dengan perubahan lingkup | E9 (kunci), K6 (kunci) | – | – | – | dipakai |
| T-PS3 | Korelasi estimasi dengan realisasi berbeda antarkelompok pekerjaan | **–** | – | – | P1 | peta kurang |
| T-PS4 | MMRE hanya tepat untuk jenis estimasi tertentu | E9 (kunci) | – | – | – | dipakai |
| T-PS5 | Ukuran bias dan arah kesalahan relatif terhadap estimasi | E9 (kunci) | – | – | – | dipakai |
| T-PS6 | Kesalahan teramati mencampur beberapa sumber, termasuk hukum Parkinson | K1 (kunci) | – | – | – | dipakai |
| T-celah | Celah penelitian, keterkaitan komposisi tim lintas situs dengan selisih estimasi-realisasi belum diukur | E2 (istilah) | – | – | P1 | dipakai |
| C1 | Beban komunikasi antarsitus | E3 (kunci), E11 (kolektif), K5 (kunci) | – | – | P1, P2 | dipakai |
| C2 | Lebih banyak orang (jalur keterkaitan melalui jumlah orang) | E3 (kunci), E9 (kunci), E11 (kolektif), K4 (kunci) | – | – | P2 | dipakai |
| C3 | Perubahan lingkup setelah perencanaan (estimasi ulang sebagai tandanya) | E3 (kunci), E9 (kunci), E11 (kolektif), K6 (kunci) | – | – | P1, P2 | dipakai |
| C4 | Estimasi menjadi acuan pengerjaan (arah berlawanan) | E3 (kunci), E11 (kolektif), K1 (kunci) | – | – | P2 | dipakai |

## 4. Matriks teori × elemen metode dan probe

| T/C | E1 | E2 | E3 | E13 | E4 | E5 | E6 | E7 | E8 | E9 | E10 | E11 | E12 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | Σ● |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-penilaianAhli |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| T-umpanBalik |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | ● | 3 |
| T-akurasi |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| T-alasan |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  | 1 |
| T-korkon |  | ● |  | ● |  |  |  | ● | ● | ● | ● |  |  |  |  |  |  |  |  |  | 6 |
| T-lintasSitus |  |  |  |  | ● | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| T-PS1 |  |  | ● | ● | ● | ● |  | ● | ● | ● |  |  |  |  | ● |  |  |  |  |  | 8 |
| T-PS2 |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  | 2 |
| T-PS3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | **0** |
| T-PS4 |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | 1 |
| T-PS5 |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | 1 |
| T-PS6 |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  | 1 |
| T-celah |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| C1 |  |  | ● |  |  |  |  |  |  |  |  | ◐ |  |  |  |  |  | ● |  |  | 2 |
| C2 |  |  | ● |  |  |  |  |  |  | ● |  | ◐ |  |  |  |  | ● |  |  |  | 3 |
| C3 |  |  | ● |  |  |  |  |  |  | ● |  | ◐ |  |  |  |  |  |  | ● |  | 3 |
| C4 |  |  | ● |  |  |  |  |  |  |  |  | ◐ |  | ● |  |  |  |  |  |  | 2 |

## 5. Proposisi

| P | PP | Diturunkan dari | Diuji oleh |
|---|---|---|---|
| P1 | PP1 | T-korkon, T-PS3, T-celah, C1, C3 | E8, E10 |
| P2 | PP1 | T-korkon, T-akurasi, T-alasan, C1, C2, C3, C4 | E9, E10 |

## 6. Elemen metode Bab 3

| E | Elemen | Label | PP | Teori | Menguji | Menangani M | Diperiksa probe | Catatan |
|---|---|---|---|---|---|---|---|---|
| E1 | Desain, metode campuran dan studi kasus; unit analisis proyek OKR; keterkaitan, bukan sebab-akibat | `sec:desainPenelitian` | PP1, PP2 | – | – | – | – | no_theory_ok |
| E2 | Alur penelitian, sembilan tahap dengan PP per tahap (Gambar 3.1) | `sec:alurPenelitian` | PP1, PP2 | T-korkon, T-umpanBalik, T-celah | – | – | – |  |
| E3 | Instrumen, panduan wawancara konfirmasi K1-K7 dari sumber Bab 2, dengan uji keterbacaan | `sec:instrumenPenelitian` | PP1, PP2 | C1, C2, C3, C4, T-PS1 | – | – | – | mixed_only |
| E13 | Pengantar pengolahan data, tiga langkah Tawosi; korelasi dan konsistensi diukur terpisah | `sec:metodePengolahanData` | PP1 | T-akurasi, T-PS1, T-korkon | – | – | – |  |
| E4 | Studi dokumen, ukuran estimasi, realisasi sebagai proksi, dan indikator komposisi tim lintas situs | `sec:studiDokumen` | PP1 | T-lintasSitus, T-PS1, T-penilaianAhli | – | – | – |  |
| E5 | Populasi, kriteria S1-S5, dan sampel | `sec:populasiSampel` | PP1 | T-PS1, T-lintasSitus | – | – | – |  |
| E6 | Wawancara konfirmasi dengan empat narasumber | `sec:wawancara` | PP1, PP2 | – | – | – | – | mixed_only, no_theory_ok |
| E7 | Langkah 1, pemeriksaan proksi realisasi | `sec:pemeriksaanProksi` | PP1 | T-PS1, T-korkon | – | M4 | K1 |  |
| E8 | Langkah 2, analisis korelasi Spearman per kelompok untuk P1 | `sec:analisisKorelasi` | PP1 | T-korkon, T-PS1 | P1 | M1, M4 | K2 |  |
| E9 | Langkah 3, analisis konsistensi terhadap garis ideal untuk P2, dengan deskripsi arah, kelas, dan estimasi ulang | `sec:analisisKonsistensi` | PP1 | T-korkon, T-PS1, T-PS5, T-PS4, C2, C3, T-PS2 | P2 | M1, M4 | K3, K4, K5, K6 |  |
| E10 | Aturan keputusan, uji permutasi di dalam tim dan putusan P1/P2 | `sec:aturanKeputusan` | PP1 | T-korkon | P1, P2 | – | – |  |
| E11 | Analisis wawancara, pengodean manual dengan kode awal dari mekanisme kandidat | `sec:analisisWawancara` | PP1, PP2 | C1, C2, C3, C4 | – | – | – | mixed_only |
| E12 | Penyusunan rekomendasi, umpan balik estimasi-realisasi per proyek untuk OKR Alignment, dikonfirmasi lewat K7 | `sec:penyusunanRekomendasi` | PP2 | T-umpanBalik | – | M2, M4 | K7 |  |

## 7. Probe wawancara K1–K10

| K | Fokus | Memeriksa elemen | Telusur Bab 2 | PP | Menangani M |
|---|---|---|---|---|---|
| K1 | Pencatatan realisasi (kelompok A) | E7 | C4, T-PS6 | PP1 | M4 |
| K2 | Tanggapan atas temuan korelasi (kelompok B) | E8 | T-PS1 | PP1 | – |
| K3 | Tanggapan atas temuan konsistensi (kelompok B) | E9 | T-alasan | PP1 | – |
| K4 | Jumlah orang pada proyek lintas situs (kelompok C) | E9 | C2 | PP1 | M3 |
| K5 | Pekerjaan tambahan pada proyek lintas situs (kelompok C) | E9 | C1 | PP1 | M3 |
| K6 | Kenaikan estimasi Epic setelah pengembangan dimulai (kelompok C) | E9 | C3, T-PS2 | PP1 | – |
| K7 | Tanggapan atas rancangan rekomendasi (kelompok D) | E12 | T-umpanBalik | PP2 | M2, M4 |

## 8. Temuan

| Tingkat | Aturan | Butir | Temuan |
|---|---|---|---|
| warn | T-E-peta | T-PS3 | Bab 3 memakai T-PS3 (istilah), tetapi tidak ada elemen metode yang dipetakan dengan bukti; perbaiki peta |
| warn | T-M | T-PS2 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T-PS4 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T-PS5 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T-PS6 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-kunci-Bab3 | T-PS3 | "ahmed2026" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| warn | T-kunci-Bab3 | T-akurasi | "usman2015" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| warn | T-kunci-Bab3 | T-penilaianAhli | "jorgensen2007" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| info | E-T-kolektif | E11 | memakai C1 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E11 | memakai C2 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E11 | memakai C3 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E11 | memakai C4 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | M-E-bukti | M2 | teks K7 tidak memuat istilah masalah M2 |
| info | M-E-bukti | M4 | teks E7, E8, K1, K7 tidak memuat istilah masalah M4 |
| info | M-T-bukti | M1 | teks T-alasan tidak memuat istilah masalah M1 |
| info | M-T-bukti | M4 | teks T-korkon tidak memuat istilah masalah M4 |

## Lampiran: dasar tautan (dari peta)

- **M1**: bab1:75 names the core problem every row of Tabel 1.1 ends in (bab1:69-71); bab1:112 runs the estimate-actual comparison for one factor (PP1) and bab1:113 makes its result the basis of the recommendation (PP2). bab2:43-47 give the source of the 25% boundary Bab 1 uses (usman2015); bab2:49-53 give the five themes that are the branches of Gambar 1.1 (pasuksmit2024).
- **M2**: bab1:103-105: the number locked at planning is optimistic and expert judgement does not improve without feedback (bab2:26-30 optimism of expert judgement, bab2:32-37 the kinds of feedback, both jorgensen2004); Tujuan 2 (bab1:136) aims the recommendation at the practice at OKR Alignment, where the estimate is made and locked.
- **M3**: bab2:55-58 (beban komunikasi in the theme manajemen proyek) and bab2:89-110 (lintas situs, why it takes longer) are the theory behind this branch. bab1:98-101 lists the cross-site communication burden, which Pasuksmit et al. (2024) say must be counted in the estimate; bab1:111-112 says the causes were never measured and the study measures one factor, komposisi tim lintas situs, which PP1 (bab1:123) relates to korelasi and konsistensi.
- **M4**: bab1:106-110: monitoring by team averages hides the per-project gap and no step compares estimate with realisasi (the akar masalah); bab1:112 runs that comparison (PP1) and bab1:113 turns its result into the recommendation (PP2). bab2:67-82 define how estimate and realisasi are compared (proksi, korelasi, konsistensi); bab2:367 names PS1 as the order of analysis for that comparison.
- **PP1**: bab1:123 (PP1) and bab1:135 (Tujuan 1) name the same five concepts.
- **PP2**: bab1:124 (PP2) asks for a recommendation on effort estimation based on the PP1 keterkaitan; bab1:136 (Tujuan 2) formulates it for the practice at OKR Alignment, based on the findings of Tujuan 1 and the interviews.
- **T-penilaianAhli**: bab2:20-24 estimation as the basis of planning and its two approaches; bab2:26-30 why expert judgement dominates, the cost/effort equivalence (jorgensen2007) and its optimism.
- **T-umpanBalik**: bab2:32-37: outcome feedback helps judge uncertainty but does not improve accuracy; feedback that relates factors and events to the effort used does; estimates can steer the work toward the estimate. The luaran of the kerangka (bab2:538-541) applies it: feedback that states how komposisi tim lintas situs relates to korelasi and konsistensi, the basis for improving effort estimation (PP2).
- **T-akurasi**: bab2:43-47 the 25% grouping of the Usman survey; bab2:60-61 accuracy statistics measure different things.
- **T-alasan**: bab2:49-53 the five themes; bab2:55-56 manajemen proyek: perubahan lingkup and beban komunikasi; bab2:57-58 usman2018 (primary study): larger underestimation in cross-site work, six of 60 pieces of work, not significant.
- **T-korkon**: bab2:67-71 realisasi as proksi, checked first; bab2:73-76 korelasi (kesearahan, Bab 1 wording); bab2:78-82 konsistensi against the garis ideal and the direction of error relative to the estimate (jorgensen2023).
- **T-lintasSitus**: bab2:89-92 definition at the level of one piece of work; bab2:94-98 how composition is measured (dichotomous is a proxy for all dimensions); bab2:100-104 Herbsleb: longer because more people and remote delay; bab2:106-110 coordination, performance and estimation methods.
- **T-PS1**: bab2:351 lists the three steps (proksi, korelasi, konsistensi); bab2:358-365 report korelasi and konsistensi against the garis ideal; bab2:367-368 state the relevance (order of analysis; ukuran pekerjaan and konsistensi).
- **T-PS2**: bab2:374-382 report how often and how much story points change after planning and that the changes go with scope change; bab2:384-385 state the relevance.
- **T-PS3**: bab2:391-399 compare rank correlation by estimasi ulang, issue type and priority; bab2:401-402 state the relevance (korelasi differs between groups of work on the same data).
- **T-PS4**: bab2:408-412: when MMRE fits (modus, log-normal) and why it favours estimates that are too low.
- **T-PS5**: bab2:414-419: a bias measure divided by realisasi is not zero for a perfect estimate; divide by estimasi.
- **T-PS6**: bab2:421-425: observed error mixes estimating skill with other sources (scope change, work steered toward the estimate, measurement error); a small gap is not proof of a good estimate.
- **T-celah**: bab2:467-472: no 2021-2026 study measures the keterkaitan (Subbab 2.2.3); herbsleb2001 measured time and people, britto2014 found most studies report no accuracy; the gap is the basis of the kerangka (Subbab 2.4).
- **C1**: bab2:504: extra communication effort that may not be covered by the estimate (pasuksmit2024, T-alasan; herbsleb2001 and britto2014, T-lintasSitus). Its effect on korelasi is argued at bab2:519-520 (P1) and on konsistensi at bab2:529 (P2).
- **C2**: bab2:505-506: cross-site work involves more people and the number of people is what goes with duration (herbsleb2001, T-lintasSitus, bab2:100-104); the path to realisasi above the estimate is a conjecture. Bab 3 reads the number of assignees as this path, not as a rival explanation (DECISIONS.md §5). bab2:529 for P2.
- **C3**: bab2:508-509: scope change after planning is a reason for inaccuracy and estimasi ulang only its sign (pasuksmit2024, T-alasan; pasuksmit2022, T-PS2); it stays a candidate because the literature does not show scope changes more often in cross-site work. bab2:519-520 (P1) and bab2:529 (P2).
- **C4**: bab2:510-511: the estimate becomes the reference for the work and realisasi tends toward it, in line with Parkinson's law (jorgensen2004, T-umpanBalik; jorgensen2025, T-PS6), opposite to the other three, and can hide a cross-site gap (bab2:530 for P2).
- **P1**: bab2:517-524: korelasi (T-korkon) can differ between groups of work on the same data (ahmed2026, T-PS3); beban komunikasi (C1) and perubahan lingkup (C3) add effort the estimate does not anticipate, varying per piece of work; no study has measured korelasi by komposisi tim lintas situs (bab2:521 refers to Subbab 2.3.6, T-celah). P1 is the korelasi half of PP1.
- **P2**: bab2:526-533: konsistensi and its direction (T-korkon); underestimation is reported more often (usman2015, T-akurasi); larger underestimation in cross-site work, from few pieces of work and not significant (usman2018, T-alasan, bab2:57-58); beban komunikasi (C1), more people (C2) and scope change (C3) point the same way, the estimate as the reference for the work (C4) the other way. P2 is the konsistensi half of PP1. bab2:535-536: both are tentative, propositions not hypotheses.
- **E1**: bab3:13-15 quantitative strand for PP1, interviews for PP2 (creswell2018); bab3:18-21 case study (runeson2009), unit proyek OKR; method references only.
- **E2**: bab3:60-63 and 3.2.1-3.2.9 (bab3:73-141) name the PP of every stage; bab3:85 the SLR stage yields the celah penelitian (T-celah); bab3:107 korelasi and konsistensi against the garis ideal (T-korkon); bab3:114-115 umpan balik on the kerangka as input of the recommendation (T-umpanBalik).
- **E3**: bab3:150-154 seven open questions derived from Bab 2, each preceded by one finding or the draft; the table rows cite the sources of C1-C4 (britto2014, pasuksmit2024, herbsleb2001, pasuksmit2022, jorgensen2025) and tawosi2022 (T-PS1); bab3:181-189 groups and readability check.
- **E13**: bab3:299 three steps after tawosi2022 (T-PS1); bab3:300 korelasi and konsistensi measured separately because accuracy statistics measure different aspects (kitchenham2001, T-akurasi, T-korkon).
- **E4**: bab3:203-215 estimate and realisasi; bab3:205 the estimate is made by expert judgement (jorgensen2004, T-penilaianAhli); realisasi as proksi checked first (T-PS1 term proksi); bab3:217-228 cross-site indicator, dichotomous and coarse (nguyenduc2015, T-lintasSitus).
- **E5**: bab3:255 S2 follows tawosi2022 (T-PS1); S5 two or more assignees, herbsleb2001 (T-lintasSitus).
- **E6**: bab3:268-290 N1-N4 and their roles; the findings and the draft recommendation are shown in the interview (PP1 confirmation, PP2).
- **E7**: sec:pemeriksaanProksi checks how far realisasi stands for effort spent (proksi, T-PS1) in three ways before estimate and realisasi are compared (M4): konsistensi internal through S3 (T-korkon), whether realisasi was changed after the Epic started (Jira changelog), and K1.
- **E8**: bab3:315-320 korelasi per group and the difference satu minus lintas, tested against P1 (tawosi2022); compares estimate with realisasi per project (M4) for the core problem (M1).
- **E9**: bab3:324-330 ratio with the estimate as divisor (jorgensen2023, T-korkon, T-PS5) against the garis ideal (tawosi2022); bab3:326 MMRE not used (jorgensen2022mmre, T-PS4); bab3:332-336 arah kesalahan (T-PS5); bab3:338-344 jumlah orang as the path of lebih banyak orang (herbsleb2001, C2), with the repeat inside team, jumlah orang and ukuran together (K5); bab3:346-358 estimasi ulang Epic (pasuksmit2022, C3, T-PS2).
- **E10**: bab3:362-372 tests the difference in korelasi and in median (T-korkon) with a team-stratified permutation test (ernst2004); bab3:374-391 verdict table for P1 and P2 (wasserstein2016).
- **E11**: bab3:395-402 directed content analysis (hsieh2005); initial codes are the four mekanisme kandidat of the kerangka (collective reference) and the guide topics that are not mechanisms: K1 pencatatan realisasi, K7 rancangan rekomendasi.
- **E12**: bab3:406-413 the recommendation targets the practice at OKR Alignment where the estimate is made and locked (M2) and adds a per-project estimate-actual comparison (M4), as feedback that relates factors to effort (jorgensen2004, T-umpanBalik).
- **K1**: Row K1 cites jorgensen2025 (T-PS6: kesalahan ukur realisasi; C4: realisasi mendekati estimasi); how the Actual Effort field is filled and updated, the interview half of step 1, proksi (E7, sec:pemeriksaanProksi). A per-project comparison (M4) needs a realisasi that is updated.
- **K2**: Row K2 cites tawosi2022 (T-PS1); confirms the P1 finding of E8 without leading.
- **K3**: Row K3 cites usman2018 (T-alasan: larger underestimation in cross-site work); confirms the P2 finding of E9 without leading.
- **K4**: Row K4 cites herbsleb2001 (C2); the assignee-count classes of E9, where the P2 gap grows with the number of people; project management (M3).
- **K5**: Row K5 cites britto2014, pasuksmit2024 (C1); asked after the E9 finding that the gap remains with team, number of people and size held equal. Herbsleb is left out because its multi-site effect vanished once the number of people was counted.
- **K6**: Row K6 cites pasuksmit2022, pasuksmit2024 (C3, T-PS2); the Epic re-estimation description of E9, more frequent in cross-site projects.
- **K7**: Row K7 cites jorgensen2004 (T-umpanBalik); confirms the draft recommendation of E12 (sec:penyusunanRekomendasi) and asks what must change for it to work at the OKR Alignment.
