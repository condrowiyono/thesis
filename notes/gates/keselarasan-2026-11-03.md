# Gate 3: keselarasan (2026-11-03, skenario campuran)

Peta: `karya-akhir/gates/alignment.yaml`. Butir: 9 M, 2 PP, 23 T, 6 C, 2 P, 26 E, 12 K. Hasil: **0 error**, 12 warn, 20 info.

Bukti dibaca dari teks naskah, bukan dari peta: ● = tautan dinyatakan dan teks elemen Bab 3 mengutip kunci, memakai istilah, atau merujuk subbab teori itu; ◐ = teks hanya menyebut keluarga "mekanisme kandidat"; ○ = tautan dinyatakan tetapi teksnya tidak menunjukkannya.

## 1. Masalah → PP → teori Bab 2 → metode Bab 3

| M | Masalah | PP | Diselesaikan oleh (Bab 2) | Ditangani oleh (Bab 3) |
|---|---|---|---|---|
| M0 | Masalah inti: estimasi OKR tidak akurat pada tingkat proyek dan tidak terlihat karena tidak pernah dibandingkan dengan realisasi | PP1, PP2 | T1, T3, T6, T7, T8 | E1, E8, E9, E11 |
| M1 | Kenyataan/gejala: realisasi di atas estimasi pada 43,8% dan di bawah pada 51,9% proyek; agregat +2,2% menutupinya | PP1 | T6, T8 | E7, E9 |
| M2 | Dampak: laju rilis 50%, carry-over, perencanaan kapasitas sering meleset, penundaan rilis, moral tim | PP2 | T1 | K4, K12 |
| M3 | Cabang proses estimasi OKR: penilaian pakar dalam orang-hari, dikunci sebelum alokasi tugas, memuat penyangga, jenis estimasi tidak dinyatakan | PP2 | T1, T5 | E12, E16, K2, K11 |
| M4 | Akar masalah: tidak ada umpan balik estimasi-realisasi per proyek | PP1, PP2 | T3, T18, T5 | E1, E16, E22, K4, K12 |
| M5 | Cabang komposisi tim lintas situs: berbeda antarproyek, terbentuk sesudah estimasi dikunci; ukuran proyek ikut diperiksa | PP1 | T9, T10, T11, T12, T20, C4 | E5, E8, E9, E10, E18, E24, K10, K11 |
| M6 | Cabang beban koordinasi lintas situs: bahasa, zona waktu, PRD tak diberitahukan, tribal knowledge, pustaka; tidak tercatat per proyek | PP2 | C1, C2, C3, T11 | E21, K6, K7, K8, K9 |
| M7 | Celah literatur: tidak ada studi SI/RPL 2021-2026 yang mengaitkan sebaran tim dengan hubungan estimasi-realisasi | PP1 | T13, T19, T14, T15, T16, T2 | E2, E22 |
| M8 | Masalah pengukuran: ukuran selisih yang sesuai dengan jenis estimasi OKR belum ditetapkan; galat teramati bercampur unsur lain | PP2 | T5, T18, T4 | E7, E12, E23 |

## 2. PP ⇄ Tujuan

| PP | Konsep wajib | Masalah | Elemen metode / probe |
|---|---|---|---|
| PP1 | keterkaitan (PP, T); komposisi tim lintas situs (PP, T); keselarasan estimasi (PP, T); konsistensi estimasi (PP, T); bias estimasi (PP, T) | M0, M1, M4, M5, M7 | E1, E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, E13, E15, E17, E18, E19, E22, E23, E24, E25, E26, E27, K5, K10, K11 |
| PP2 | umpan balik estimasi (PP, T); ukuran selisih estimasi (PP, T); jenis estimasi (PP, T); effort estimation (PP, T); perencanaan kapasitas (PP, T); komposisi tim lintas situs (PP, T) | M0, M2, M3, M4, M6, M8 | E1, E5, E12, E16, E20, E21, E22, E27, K1, K2, K3, K4, K6, K7, K8, K9, K12 |

## 3. Teori dan mekanisme Bab 2: dipakai di Bab 3?

| T/C | Konsep | Dipakai oleh (bukti) | Dinyatakan tanpa bukti | Menyelesaikan M | Mendasari P | Status |
|---|---|---|---|---|---|---|
| T1 | Effort estimation dan penilaian pakar (dasar perencanaan kapasitas) | E16 (istilah) | – | M0, M2, M3 | – | dipakai |
| T2 | Satuan estimasi: story point relatif vs satuan waktu (selisih bertanda per butir) | E3 (kunci), E17 (istilah) | – | M7 | – | dipakai |
| T3 | Umpan balik estimasi berorientasi relasi tugas (Jørgensen 2004) | E1 (istilah), K4 (kunci), K12 (kunci) | – | M0, M4 | – | dipakai |
| T4 | Pencatatan realisasi: proksi pelacak isu dan galat pengukuran realisasi | E17 (istilah), E23 (kunci), K5 (kunci) | – | M8 | – | dipakai |
| T5 | Jenis estimasi (modus, median, rerata) dan kriteria kecocokan | E1 (istilah), E5 (kunci), E7 (kunci), E12 (kunci), E16 (istilah), E20 (kunci), E21 (istilah), E23 (kunci), K2 (kunci) | – | M3, M4, M8 | – | dipakai |
| T6 | Keselarasan estimasi-realisasi (korelasi peringkat per unit, patokan Cohen) | E2 (kunci), E5 (kunci), E6 (kunci), E8 (kunci), E20 (kunci), E23 (kunci), K1 (kunci) | – | M0, M1 | P1 | dipakai |
| T7 | Konsistensi estimasi (realisasi per kelas estimasi, dideskripsikan) | E2 (kunci), E5 (kunci), E11 (kunci), E13 (istilah), E20 (kunci), K1 (kunci) | – | M0 | – | dipakai |
| T8 | Bias estimasi (arah, konvensi tanda realisasi - estimasi; effort tambahan = sisi terlalu rendah) | E2 (kunci), E5 (kunci), E7 (kunci), E9 (kunci), E17 (istilah), E20 (kunci), K1 (rujukan) | – | M0, M1 | P2 | dipakai |
| T9 | GSD dan taksonomi pengaturannya (insourcing/outsourcing, onshore/offshore/nearshore) | E16 (kunci), E26 (istilah), K7 (kunci) | – | M5 | – | dipakai |
| T10 | Komposisi tim lintas situs sebagai konstruk dikotomis dan kasar (proksi semua dimensi dispersi) | E5 (kunci), E18 (kunci), E23 (kunci) | – | M5 | P1, P2 | dipakai |
| T11 | Koordinasi lintas situs: jumlah orang, kesesuaian sosioteknis, faktor antara, dispersi, pengetahuan, persepsi vs data | K6 (kunci), K7 (kunci), K8 (kunci), K9 (kunci), K10 (kunci) | – | M5, M6 | P1 | dipakai |
| T12 | Bukti estimasi pada tim terdistribusi sebelum 2021 (akhir 2.1.5) (persepsi; enam kasus lintas situs terkacaukan ukuran) | E5 (kunci), E24 (kunci), K8 (kunci), K11 (kunci) | – | M5 | P1, P2 | dipakai |
| T13 | Tinjauan literatur sistematis (Kitchenham), 2021-2026, PICOC, QA, tiga penilai | E22 (kunci) | – | M7 | – | dipakai |
| T14 | Tawosi dkk. 2022: preseden korelasi peringkat per unit, konsistensi per kelas, ketergantungan pada ukuran | E2 (kunci), E3 (kunci), E6 (kunci), E7 (kunci), E8 (kunci), E10 (kunci), E11 (kunci), E19 (kunci), E23 (kunci), E26 (kunci), K11 (kunci) | – | M7 | – | dipakai |
| T15 | Pasuksmit dkk. 2022: estimasi berubah setelah perencanaan, perubahan lingkup | E1 (istilah), K3 (kunci) | – | M7 | – | dipakai |
| T16 | Ahmed 2026: perbandingan dua kelompok di dalam unit, Wilcoxon signed-rank lintas unit, kuasa uji rendah | E2 (kunci), E3 (kunci), E5 (kunci), E6 (kunci), E8 (kunci), E9 (kunci), E19 (kunci), E25 (istilah), E26 (kunci), K3 (kunci) | – | M7 | – | dipakai |
| T17 | Jørgensen dan Grov 2021: bias dua kelompok proyek (kontrak per jam vs harga tetap), estimasi sebagai anggaran | E2 (kunci), E5 (kunci), E7 (kunci), E9 (kunci), K2 (kunci) | – | – | – | dipakai |
| T18 | Pengukuran kesalahan dan bias (MMRE menghargai estimasi rendah; pembagi estimasi; unsur galat teramati) | E2 (kunci), E7 (kunci), E12 (kunci), E23 (kunci), K2 (kunci), K3 (kunci), K4 (kunci), K12 (kunci) | – | M4, M8 | – | dipakai |
| T19 | Sintesis 3C2S dan celah penelitian (kelompok A kosong; industri satuan waktu belum dikaji) | E22 (istilah) | – | M7 | – | dipakai |
| T20 | Penjelasan tandingan: ukuran estimasi (pekerjaan besar lebih sering terlalu rendah; kasus lintas situs besar) | E4 (rujukan), E5 (kunci), E10 (kunci), E13 (istilah), E24 (kunci), K11 (kunci) | – | M5 | – | dipakai |
| T21 | Sifat dan batas kerangka: keterkaitan bukan sebab-akibat, proposisi tentatif, komposisi = proksi; insourcing nearshore | E4 (rujukan), E24 (istilah), E26 (istilah), K10 (rujukan) | – | – | – | dipakai |
| T22 | Faktor penjelas lain hasil SLR (PT-B2): pengalaman dan homogenitas tim; masalah manajemen dan sumber daya | E24 (kunci) | – | – | – | dipakai |
| T23 | Penjelasan tandingan kedua: jenis pekerjaan (dicatat, tidak dijadikan konstruk) | E24 (kunci) | – | – | – | dipakai |
| C1 | Komunikasi dan koordinasi (ketergantungan, integrasi antarsitus) | E1 (kolektif), E17 (istilah), E20 (kunci), E21 (kolektif), K6 (kunci), K7 (istilah) | – | M6 | – | dipakai |
| C2 | Pengetahuan (biaya berbagi pengetahuan tidak diketahui sejak awal) | E1 (kolektif), E20 (kunci), E21 (kolektif), K9 (kunci) | – | M6 | – | dipakai |
| C3 | Zona waktu (keputusan tertunda, tumpang tindih jam kerja berkurang) | E1 (kolektif), E20 (kunci), E21 (kolektif), K8 (kunci) | – | M6 | – | dipakai |
| C4 | Jumlah orang yang terlibat | E1 (kolektif), E5 (kunci), E18 (istilah), E20 (kunci), E21 (kolektif), E24 (kunci), K10 (kunci) | – | M5 | – | dipakai |
| C5 | Estimasi ulang dan perubahan lingkup setelah perencanaan | E1 (istilah), E17 (istilah), E20 (kunci), E21 (kolektif), E24 (kunci), K3 (kunci) | – | – | – | dipakai |
| C6 | Estimasi sebagai anggaran (pekerjaan menyesuaikan diri dengan estimasi) | E1 (kolektif), E20 (kunci), E21 (kolektif), E24 (kunci), K2 (istilah) | – | – | – | dipakai |

## 4. Matriks teori × elemen metode dan probe

| T/C | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | E9 | E10 | E11 | E12 | E13 | E15 | E16 | E17 | E18 | E19 | E20 | E21 | E22 | E23 | E24 | E25 | E26 | E27 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 | K10 | K11 | K12 | Σ● |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| T2 |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| T3 | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● | 3 |
| T4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | 3 |
| T5 | ● |  |  |  | ● |  | ● |  |  |  |  | ● |  |  | ● |  |  |  | ● | ● |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | 9 |
| T6 |  | ● |  |  | ● | ● |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | 7 |
| T7 |  | ● |  |  | ● |  |  |  |  |  | ● |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | 6 |
| T8 |  | ● |  |  | ● |  | ● |  | ● |  |  |  |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | 7 |
| T9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  | ● |  |  |  |  |  | 3 |
| T10 |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| T11 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ● | ● | ● | ● |  |  | 5 |
| T12 |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  | ● |  | 4 |
| T13 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| T14 |  | ● | ● |  |  | ● | ● | ● |  | ● | ● |  |  |  |  |  |  | ● |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | ● |  | 11 |
| T15 | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | 2 |
| T16 |  | ● | ● |  | ● | ● |  | ● | ● |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● | ● |  |  |  | ● |  |  |  |  |  |  |  |  |  | 10 |
| T17 |  | ● |  |  | ● |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | 5 |
| T18 |  | ● |  |  |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  | ● | ● | ● |  |  |  |  |  |  |  | ● | 8 |
| T19 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| T20 |  |  |  | ● | ● |  |  |  |  | ● |  |  | ● |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  | 6 |
| T21 |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  | ● |  |  |  |  |  |  |  |  |  |  | ● |  |  | 4 |
| T22 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| T23 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| C1 | ◐ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  | ● | ◐ |  |  |  |  |  |  |  |  |  |  |  | ● | ● |  |  |  |  |  | 4 |
| C2 | ◐ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ◐ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  | 2 |
| C3 | ◐ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ◐ |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  |  |  | 2 |
| C4 | ◐ |  |  |  | ● |  |  |  |  |  |  |  |  |  |  |  | ● |  | ● | ◐ |  |  | ● |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  | 5 |
| C5 | ● |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |  | ● | ◐ |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  |  |  |  | 5 |
| C6 | ◐ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● | ◐ |  |  | ● |  |  |  |  | ● |  |  |  |  |  |  |  |  |  |  | 3 |

## 5. Proposisi

| P | PP | Diturunkan dari | Diuji oleh |
|---|---|---|---|
| P1 | PP1 | T6, T10, T11, T12 | E5, E8, E10, E13 |
| P2 | PP1 | T8, T10, T12 | E5, E9, E10, E13 |

## 6. Elemen metode Bab 3

| E | Elemen | Label | PP | Teori | Menguji | Menangani M | Diperiksa probe | Catatan |
|---|---|---|---|---|---|---|---|---|
| E1 | Desain: studi kasus satu organisasi, metode campuran explanatory sequential; wawancara menggali tiga hal | `sec:desainPenelitian` | PP1, PP2 | T5, T15, T3, C1, C2, C3, C4, C5, C6 | – | M0, M4 | K4 |  |
| E2 | Rancangan empiris mengikuti Tawosi, perbandingan dalam unit Ahmed, dua kelompok Jørgensen dan Grov, ukuran bias Jørgensen 2023 | `sec:desainPenelitian` | PP1 | T6, T7, T8, T14, T16, T17, T18 | – | M7 | – |  |
| E3 | Penyesuaian: tim sebagai padanan proyek Jira; selisih bertanda langsung karena satuan orang-hari | `sec:desainPenelitian` | PP1 | T2, T14, T16 | – | – | – |  |
| E4 | Observasional: keterkaitan bukan sebab-akibat; ukuran estimasi diperiksa sebagai penjelasan tandingan; rancangan ditetapkan lebih dahulu | `sec:desainPenelitian` | PP1 | T21, T20 | – | – | – |  |
| E5 | Operasionalisasi konstruk dan prediksi operasional P1/P2 (Tabel Operasionalisasi Konstruk) | `sec:operasionalisasi` | PP1, PP2 | T10, T6, T8, T7, T20, C4, T5, T16, T17, T12 | P1, P2 | M5 | – |  |
| E6 | Ukuran keselarasan: Spearman rho per tim terkoreksi nilai kembar, Kendall tau-b, label kekuatan Cohen | `tab:ukuran, sec:ukuran` | PP1 | T6, T14, T16 | – | – | – |  |
| E7 | Ukuran bias: ln(realisasi/estimasi), pembagi estimasi, proporsi di atas estimasi, median rasio; MMRE tidak dipakai; pencilan tidak dibuang | `tab:ukuran, sec:ukuran` | PP1 | T8, T18, T5, T17, T14 | – | M1, M8 | – |  |
| E8 | Analisis keselarasan (P1): rho per tim per kelompok, ambang 10 proyek, Wilcoxon signed-rank eksak lintas tim, r_rb, kuasa uji | `sec:analisisKeselarasan` | PP1 | T6, T14, T16 | P1 | M0, M5 | K1 |  |
| E9 | Analisis bias (P2): uji t Welch dan dua proporsi tingkat proyek; Wilcoxon di dalam tim | `sec:analisisBias` | PP1 | T17, T16, T8 | P2 | M0, M1, M5 | K1 |  |
| E10 | Pemeriksaan kelas ukuran (tertil estimasi) sebagai penjelasan tandingan | `sec:analisisBias` | PP1 | T20, T14 | P1, P2 | M5 | K11 |  |
| E11 | Deskripsi konsistensi per kelas ukuran dan kelompok (tanpa uji) | `sec:analisisKonsistensi` | PP1 | T7, T14 | – | M0 | K1 |  |
| E12 | Jenis estimasi dan pemetaan ke ukuran bias utama (Tabel Pemetaan), dipilih lewat K2 | `sec:jenisEstimasi, tab:petaUkuranBias` | PP2 | T5, T18 | – | M3, M8 | K2, K12 |  |
| E13 | Aturan keputusan per proposisi: didukung / indikasi / tidak didukung | `sec:aturanKeputusan, tab:kriteriaKeputusan` | PP1 | T20, T7 | P1, P2 | – | – |  |
| E15 | Pengungkapan urutan perancangan dan analisis (apa yang sudah diketahui) | `sec:pengungkapan` | PP1 | – | – | – | – | no_theory_ok |
| E16 | Profil organisasi dan proses estimasi: nearshore insourcing, tiga estimasi penilaian pakar, tidak ada perbandingan, jenis tidak dinyatakan | `sec:profilOrganisasi` | PP2 | T9, T1, T5 | – | M3, M4 | – | context_ok |
| E17 | Ekspor PMP/Jira: estimasi awal OKR, realisasi = effort terjadwal (bukan timesheet), effort tambahan; dekomposisi Epic sebagai bahan tafsir | `sec:dataTiket` | PP1 | T4, T2, T8, C5, C1 | – | – | K3, K5, K6 |  |
| E18 | Indikator komposisi tim lintas situs dari assignee (dua situs atau lebih); 188 proyek satu assignee | `sec:dataKeanggotaan` | PP1 | T10, C4 | – | M5 | – |  |
| E19 | Kriteria inklusi I1-I10 dan sampel utama | `sec:tahapPembersihanData` | PP1 | T14, T16 | – | – | – |  |
| E20 | Instrumen penelitian dan narasumber purposif (empat peran) | `sec:instrumenPenelitian, tab:instrumen, tab:narasumber` | PP2 | T5, T6, T7, T8, C1, C2, C3, C4, C5, C6 | – | – | – | mixed_only |
| E21 | Analisis konten kualitatif terarah (kodebuku dari enam mekanisme kandidat), triangulasi, jenis estimasi memilih baris Tabel Pemetaan | `sec:instrumenPenelitian` | PP2 | C1, C2, C3, C4, C5, C6, T5 | – | M6 | K1, K3, K6, K7, K8, K9, K12 | mixed_only |
| E22 | Alur penelitian sembilan tahap (Gambar 3.1, Tabel tahap) | `sec:alurPenelitian, tab:tahapPenelitian` | PP1, PP2 | T13, T19 | – | M4, M7 | – | context_ok |
| E23 | Validitas konstruk (dibingkai unsur galat Jørgensen 2025): jenis estimasi, realisasi terjadwal, indikator kasar, Spearman bukan ketepatan | `sec:ancamanValiditas` | PP1 | T18, T5, T4, T10, T6, T14 | – | M8 | K5 |  |
| E24 | Validitas internal: tiga penjelasan tandingan (jumlah orang, ukuran, seleksi); lingkup dan anggaran ditafsirkan lewat K2, K3 | `sec:ancamanValiditas` | PP1 | T21, C4, T20, T12, C5, C6, T22, T23 | – | M5 | K3, K10 |  |
| E25 | Validitas simpulan: tim sebagai unit uji, kuasa rendah, nilai kembar, pengungkapan | `sec:ancamanValiditas` | PP1 | T16 | – | – | – |  |
| E26 | Validitas eksternal: satu organisasi nearshore insourcing, enam tim, preseden sumber terbuka | `sec:ancamanValiditas` | PP1 | T9, T21, T14, T16 | – | – | – |  |
| E27 | Reliabilitas: checksum, kriteria tercatat, penetapan aturan; pertanyaan ditelusur, pengodean sendiri | `sec:ancamanValiditas` | PP1, PP2 | – | – | – | – | no_theory_ok |

## 7. Probe wawancara K1–K12

| K | Fokus | Memeriksa elemen | Telusur Bab 2 | PP | Menangani M |
|---|---|---|---|---|---|
| K1 | Konfirmasi pola keselarasan, konsistensi, bias lintas vs satu situs | E21, E8, E9, E11 | T6, T7, T8 | PP2 | – |
| K2 | Jenis estimasi OKR dan penyangga | E12 | T5, T18, T17, C6 | PP2 | M3 |
| K3 | Revisi estimasi setelah rencana OKR; perubahan lingkup | E21, E17, E24 | C5, T15, T16, T18 | PP2 | – |
| K4 | Praktik umpan balik estimasi-realisasi; ukuran sederhana yang berguna | E1 | T3, T18 | PP2 | M4, M2 |
| K5 | Kecocokan effort terjadwal dengan effort terpakai | E17, E23 | T4 | PP1 | – |
| K6 | Sumber effort di atas estimasi pada proyek lintas situs (integrasi, code review, pengerjaan ulang, menunggu) | E21, E17 | C1, T11 | PP2 | M6 |
| K7 | Hambatan bahasa dan perubahan PRD yang tidak diberitahukan | E21 | C1, T11, T9 | PP2 | M6 |
| K8 | Selisih zona waktu satu jam | E21 | C3, T11, T12 | PP2 | M6 |
| K9 | Pengetahuan satu tim/orang, perbedaan pustaka | E21 | C2, T11 | PP2 | M6 |
| K10 | Penambahan pelaksana; komposisi sebagai sebab atau akibat | E24 | C4, T11, T21 | PP1 | M5 |
| K11 | Cara estimasi proyek besar atau yang sejak awal lintas situs | E10 | T20, T14, T12 | PP1 | M3, M5 |
| K12 | Penyesuaian perencanaan kapasitas dan bentuk umpan balik | E21, E12 | T3, T18 | PP2 | M2, M4 |

## 8. Temuan

| Tingkat | Aturan | Butir | Temuan |
|---|---|---|---|
| warn | M-E-bukti | M0 | tidak satu pun elemen penanganinya (E1, E8, E9, E11) memuat istilah masalah M0 |
| warn | T-M | C5 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | C6 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T17 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T21 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T22 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-M | T23 | tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?) |
| warn | T-kunci-Bab3 | T1 | "flyvbjerg2022" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| warn | T-kunci-Bab3 | T1 | "jorgensen2007" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| warn | T-kunci-Bab3 | T11 | "lamersdorf2010" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| warn | T-kunci-Bab3 | T12 | "usman2016" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| warn | T-kunci-Bab3 | T12 | "khan2021" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3 |
| info | E-T-kolektif | E1 | memakai C1 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E1 | memakai C2 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E1 | memakai C3 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E1 | memakai C4 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E1 | memakai C6 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E21 | memakai C1 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E21 | memakai C2 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E21 | memakai C3 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E21 | memakai C4 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E21 | memakai C5 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | E-T-kolektif | E21 | memakai C6 hanya sebagai bagian dari keluarga "mekanisme kandidat", tanpa menyebutnya |
| info | M-E-bukti | M2 | teks K4 tidak memuat istilah masalah M2 |
| info | M-E-bukti | M4 | teks E16 tidak memuat istilah masalah M4 |
| info | M-E-bukti | M5 | teks E10 tidak memuat istilah masalah M5 |
| info | M-E-bukti | M6 | teks E21 tidak memuat istilah masalah M6 |
| info | M-T-bukti | M0 | teks T6, T7, T8 tidak memuat istilah masalah M0 |
| info | M-T-bukti | M3 | teks T1 tidak memuat istilah masalah M3 |
| info | M-T-bukti | M4 | teks T18, T5 tidak memuat istilah masalah M4 |
| info | M-T-bukti | M7 | teks T2 tidak memuat istilah masalah M7 |
| info | M-T-bukti | M8 | teks T4 tidak memuat istilah masalah M8 |

## Lampiran: dasar tautan (dari peta)

- **M0**: bab1:84,98 state it. bab1:40-46: the numbers "belum menjelaskan sifat estimasinya" -> the three properties of tawosi2022 (T6-T8). bab1:112-113: expert judgment is not the problem, lack of calibration is (T1, T3). bab1:146-148: intervention point is feedback; PP1 provides it for komposisi, PP2 turns it into feedback.
- **M1**: bab1:97 (table), bab1:32-36. bab1:44-46 names the direction of error "bias estimasi" (T8) and the correlation side "keselarasan" (T6). bab1:167 (lead-in to PP): "meleset pada tingkat proyek" -> PP1.
- **M2**: bab1:99. bab1:12-13 (estimation is the basis of planning; low estimates overrun) matches bab2:18 (T1: estimates are the basis of capacity planning, misses propagate). PP2 and Tujuan 2 target "perencanaan kapasitas tim" (bab1:172,183). bab1:14 cites flyvbjerg2022 for this, a key Bab 2 does not present.
- **M3**: bab1:107-113. bab1:109 cites jorgensen2023 for "jenis itulah yang menentukan ukuran selisih" (T5); bab1:112 cites jorgensen2004 for expert judgment (T1). PP2 asks for the measure that fits the estimate type (bab1:172).
- **M4**: bab1:115-121. bab1:119 cites jorgensen2004 (T3: feedback); bab1:120 cites jorgensen2023, jorgensen2022mmre (T18 measurement; T5 estimate type). bab1:146-148: PP1 provides the feedback for komposisi, PP2 turns it into feedback for capacity planning.
- **M5**: bab1:123-130. bab1:124 GSD factors (T9); bab1:129 herbsleb2001 "lebih banyak orang" (T11, C4) and usman2018 (T12); bab1:130 project size checked so it is not confounded with composition, tawosi2022 (T20). bab1:147: PP1 is about komposisi.
- **M6**: bab1:132-139: N1-06/N1-08/N1-10 communication (C1), N1-11/N1-12 knowledge (C2), N1-07 time zone (C3); bab1:139 "beban koordinasi menjadi mekanisme kandidat yang dikonfirmasi melalui wawancara". No citation in that paragraph; the link to Bab 2 is by concept (bab2:57-68, bab2:400). Interviews serve PP2 (Tujuan 2, bab1:183 "ditafsirkan melalui wawancara konfirmasi").
- **M7**: bab1:59-64. bab1:60 kitchenham2007 (T13 SLR); bab1:61 nine studies, none relates team distribution (T19); bab1:63 tawosi2022, ahmed2026, pasuksmit2022 (T14-T16); bab1:64 "estimasi proyek dalam satuan orang-hari" vs story point per isu (T2). bab1:74 aim -> PP1.
- **M8**: bab1:66-72: jorgensen2022mmre, jorgensen2023 (T18, T5 at bab1:70), jorgensen2025 measurement error of actuals (T4, bab1:71). PP2 names "ukuran selisih estimasi-realisasi yang sesuai dengan jenis estimasi" (bab1:172).
- **P1**: bab2:392 cites herbsleb2001, cataldo2008, lamersdorf2010 (T11) and britto2015 (T12); bab2:379 'proposisi pertama bertumpu pada teori koordinasi lintas situs'; bab2:404 -> PP1.
- **P2**: bab2:394 cites britto2015, usman2016, usman2018 (T12); bab2:379 'proposisi kedua bertumpu pada bukti sebelum 2021'; bab2:404 -> PP1.
- **E1**: bab3:12 PP1 and PP2 named; bab3:18 interviews interpret through the candidate mechanisms (C1-C6) and collect jenis estimasi (T5), revisi estimasi (T15) and praktik umpan balik (T3), needed for PP2.
- **E2**: bab3:14: three sides of tawosi2022 (\ref sec:kesalahanBias), ahmed2026 within-unit Wilcoxon, jorgensen2021 two groups, jorgensen2023 divisor; adds the factor no study had (M7).
- **E3**: bab3:16 refers to sec:effortEstimation (T2) and to 'kedua studi story point' (T14, T16).
- **E4**: bab3:20 restates the first note of the kerangka (bab2:402) and the rival explanation, \ref sec:kerangkaTeoretis.
- **E5**: bab3:49-74; table rows cite nguyenduc2015, ahmed2026, tawosi2022, jorgensen2023, jorgensen2021, usman2018, herbsleb2001; jenis estimasi row -> PP2 (bab3:71).
- **E6**: bab3:96-97,104 cite tawosi2022, ahmed2026.
- **E7**: bab3:98-100,106-108 cite jorgensen2023, jorgensen2022mmre, jorgensen2021, tawosi2022.
- **E8**: bab3:114-118 cite tawosi2022, ahmed2026 (ambang 40, '11 dari 14 proyek', low power precedent).
- **E9**: bab3:124-126 cite jorgensen2021 (two groups, t test) and ahmed2026 (within team).
- **E10**: bab3:128 cites tawosi2022 ('pekerjaan yang lebih besar lebih sering diestimasi terlalu rendah'), names P1 and P2.
- **E11**: bab3:134 cites tawosi2022 (third question, ideal trajectory).
- **E12**: bab3:140-153 cite jorgensen2023, jorgensen2022mmre and jorgensen2023tem (not in Bab 2); 'Pertanyaan penelitian kedua memerlukan ukuran bias yang cocok dengan jenis estimasi OKR'.
- **E13**: bab3:161-188: rows for P1, P2 (theory reaches the rule through P1/P2), konsistensi (no conclusion) and the size-class condition.
- **E15**: bab3:203-205; about P2 blindness; procedural, no theory expected.
- **E16**: bab3:218 cites smite2014 (T9); bab3:222 'semuanya melalui penilaian pakar' (T1), 'tidak ada langkah yang membandingkan' (M4), 'Jenis estimasi OKR ... tidak dinyatakan' (T5, M3; referenced by sec:jenisEstimasi, bab3:140).
- **E17**: bab3:230 orang-hari (man-day), not a timesheet, effort tambahan definition; bab3:232 Epic decomposition 'bahan tafsir mekanisme estimasi ulang dan koordinasi'. No citation in this subsection.
- **E18**: bab3:240 cites nguyenduc2015 (T10) and names 'jumlah orang' as rival explanation (C4).
- **E19**: bab3:246 'sepadan dengan penyaringan tawosi2022 dan ahmed2026'.
- **E20**: bab3:300 cites alqahtani2024 (not in Bab 2) for the problem-identification guide; the confirmation guide is 'disusun ... dari kerangka teoretis' without naming a concept.
- **E21**: bab3:356 'kodebuku awal diturunkan dari enam mekanisme kandidat pada kerangka teoretis' (by reference, no mechanism named), cites hsieh2005; jenis estimasi -> tab:petaUkuranBias.
- **E22**: bab3:388 cites kitchenham2007, luaran 'celah penelitian'; bab3:398 'Akar masalahnya adalah ketiadaan umpan balik'.
- **E23**: bab3:405-407 cite runeson2009, tawosi2022, ahmed2026, jorgensen2025, jorgensen2023, nguyenduc2015.
- **E24**: bab3:409 cites herbsleb2001, tawosi2022, usman2018, pasuksmit2022, jorgensen2025, jorgensen2021.
- **E25**: bab3:411 cites only wasserstein2016 (method key). Low power and the team as test unit echo bab2:324 (Ahmed: 'sedikitnya unit berarti kuasa uji yang rendah') without citing it.
- **E26**: bab3:413 'nearshore insourcing' (T9/T21 boundary), cites tawosi2022, ahmed2026.
- **E27**: bab3:415; procedural.
- **K1**: bab3:332 'K1 mengonfirmasi pola itu'; source column \ref sec:kesalahanBias, tawosi2022.
- **K2**: bab3:140 'wawancara konfirmasi (K2) menentukan baris mana'; bab3:409 budget behaviour 'ditafsirkan melalui K2 dan K3'; source \ref sec:pengukuranBias, jorgensen2023, jorgensen2022mmre, jorgensen2021.
- **K3**: bab3:332 'revisi estimasi setelah rencana OKR'; bab3:409; source \ref sec:psPasuksmit, sec:psAhmed, jorgensen2025.
- **K4**: bab3:18 (E1) lists 'praktik umpan balik estimasi-realisasi' as an interview target; source \ref sec:effortEstimation, jorgensen2004, jorgensen2023, jorgensen2025; N1-19 (dampak).
- **K5**: bab3:407 'kecocokannya dengan pekerjaan nyata diperiksa melalui K5'; source \ref sec:pencatatanRealisasi, tawosi2022, jorgensen2025.
- **K6**: bab3:332 K6-K9 'dipetakan ke empat mekanisme koordinasi lintas situs'; source \ref sec:koordinasiLintasSitus, cataldo2008, kula2022; N1-09.
- **K7**: bab3:332; source \ref sec:koordinasiLintasSitus, herbsleb2001, herbslebmoitra2001; N1-06, N1-08, N1-10.
- **K8**: bab3:332; source \ref sec:koordinasiLintasSitus, sec:koordinasiLintasSitus, nguyenduc2015, britto2015; N1-07.
- **K9**: bab3:332; source \ref sec:koordinasiLintasSitus, zahedi2016; N1-11, N1-12.
- **K10**: bab3:332 'K10 ke jumlah orang sekaligus arah keterkaitan'; bab3:409 'dan dengan K10'; source herbsleb2001, \ref sec:ancamanValiditas.
- **K11**: bab3:332 'K11 ke ukuran pekerjaan'; source \ref sec:psTawosi, sec:koordinasiLintasSitus, tawosi2022, usman2018.
- **K12**: bab3:332 'K12 ke pertanyaan penelitian kedua'; tab:kriteriaKeputusan last row (interview content answers PP2); source jorgensen2004, jorgensen2023, \ref sec:pengukuranBias; N1-15, N1-20-N1-22.
