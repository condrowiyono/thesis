# Rencana Penulisan Bab 2 Studi Literatur

Rencana ini menjadi pegangan saat Bab 2 ditulis ulang dari kerangka subbab yang kosong
(`karya-akhir/src/01-body/bab2.tex`). Isi penelitian mengikuti `DECISIONS.md` §7–§9; pola tulisan mengikuti
skill `gaya-ka-mti` (`references/bab2.md`), `guide/gaya-other-works.md`, dan bagian "Gaya" agen `penulis-naskah`.

## 1. Tugas Bab 2 dalam satu benang merah

Bab 1 berhenti pada tiga hal: estimasi tidak akurat pada tingkat proyek, tidak ada langkah yang membandingkan
estimasi dengan realisasi, dan komposisi tim lintas situs sebagai faktor yang diperiksa. Bab 2 menjawab tiga
pertanyaan secara berurutan:

1. **Apa teorinya?** Estimasi *effort* dan penilaian ahli, alasan estimasi tidak akurat, cara membandingkan
   estimasi dengan realisasi (korelasi dan konsistensi), serta pekerjaan lintas situs (Subbab 2.1).
2. **Apa yang sudah diketahui studi terbaru?** SLR 2021–2026 (Subbab 2.2) dan enam studi yang disintesis
   (Subbab 2.3). Semua studi menjawab cara mengukur selisih estimasi–realisasi; tidak ada yang mengaitkannya
   dengan komposisi tim lintas situs. Itulah celah penelitian.
3. **Apa yang diduga?** Kerangka teoretis: komposisi tim lintas situs → mekanisme kandidat → korelasi dan
   konsistensi, dengan proposisi P1 dan P2, serta umpan balik estimasi–realisasi sebagai dasar perbaikan
   (Subbab 2.4).

## 2. Struktur bab

Urutan subbab tetap seperti kerangka sekarang, karena `DECISIONS.md` §8 sudah menetapkan Subbab 2.2 sebagai
Metode Pemilihan Literatur. Urutan ini sama dengan pola Amanda (teori → penelitian sebelumnya → kerangka) ditambah
SLR seperti Chandra dan Wahyu. Subbab Metodologi tidak dipakai karena metode ada di Bab 3.

| Subbab | Label | Isi | Tabel/gambar | Panjang |
|---|---|---|---|---|
| Pengantar bab | `bab:2` | Satu paragraf: isi keempat subbab sesuai urutan (pola Amanda 491, Wahyu 545) | – | 1 ¶ |
| 2.1 Teori Terkait | `sec:teoriTerkait` | Satu atau dua kalimat pengantar, lalu empat sub-subbab | – | ±3 hlm |
| 2.1.1 Estimasi *Effort* dan Penilaian Ahli | `sec:estimasiEffort` | Definisi, penilaian ahli, prinsip umpan balik, estimasi yang berubah menjadi target | – | 3 ¶ |
| 2.1.2 Ketidakakuratan Estimasi | `sec:ketidakakuratanEstimasi` | Batas 25%, lima tema alasan estimasi tidak akurat, apa yang diukur statistik akurasi | – | 3 ¶ |
| 2.1.3 Korelasi dan Konsistensi Estimasi | `sec:korelasiKonsistensi` | Realisasi sebagai proksi, definisi korelasi dan konsistensi, garis ideal, arah kesalahan | Tabel 2.1 (opsional) | 3 ¶ |
| 2.1.4 Pekerjaan Lintas Situs dan Komposisi Tim | `sec:lintasSitus` | Definisi, cara mengukur komposisi lintas situs, temuan Herbsleb, dampak pada koordinasi dan estimasi | – | 3–4 ¶ |
| 2.2 Metode Pemilihan Literatur | `sec:slr` | Pedoman Kitchenham, tiga tahap | – | ±4 hlm |
| 2.2.1 Perencanaan Tinjauan | `sec:perencanaanSlr` | Pertanyaan tinjauan (kelompok A dan B), PICOC, sumber, blok string, kriteria, penilaian kualitas | PICOC, blok konsep, kriteria, QA | 4 ¶ |
| 2.2.2 Pelaksanaan Tinjauan | `sec:pelaksanaanSlr` | Penyaringan dua penilai, peran agen AI, kappa, *snowballing*, alur angka | Alur seleksi per sumber | 3 ¶ |
| 2.2.3 Hasil Tinjauan | `sec:hasilSlr` | Sembilan lolos, enam disintesis (QA ≥ 12), tiga ke lampiran, kelompok A kosong | Studi terpilih | 2 ¶ |
| 2.3 Penelitian Sebelumnya | `sec:penelitianSebelumnya` | Pengantar: enam studi, tiga dibahas mendalam | – | ±4 hlm |
| 2.3.1–2.3.3 PS1 Tawosi, PS2 Pasuksmit, PS3 Ahmed | `sec:psTawosi` dst. | Per studi: tujuan → data → metode → temuan → relevansi | – | 2–3 ¶ tiap studi |
| 2.3.4 PS4–PS6 Pengukuran Kesalahan Estimasi (Jørgensen) | `sec:psJorgensen` | Satu paragraf per makalah: MMRE, ukuran bias, penafsiran kesalahan | – | 3 ¶ |
| 2.3.5 Perbandingan Penelitian Sebelumnya | `sec:perbandinganPs` | Tabel 3C2S, empat kolom (PS1, PS2, PS3, PS4–PS6) agar muat potret | Tabel 3C2S | 1 ¶ + tabel |
| 2.3.6 Sintesis dan Celah Penelitian | `sec:sintesis` | Apa yang diketahui, apa yang belum, celah | – | 2 ¶ |
| 2.4 Kerangka Teoretis | `sec:kerangkaTeoretis` | Asal kerangka, Gambar 2.1, satu paragraf per kotak, P1, P2, luaran | Gambar 2.1 | ±2 hlm |

Target keseluruhan sekitar 14–16 halaman, lebih pendek dari Bab 2 Chandra, sesuai permintaan penulis setelah
bimbingan. Bab 2 berakhir pada narasi kerangka, tanpa paragraf ringkasan (pola semua contoh KA).

Lampiran baru: **Lampiran 2 Hasil Tinjauan Literatur Sistematis** (`appendix:slr`) memuat *search string* lengkap
per basis data dan sembilan studi yang lolos teks lengkap beserta skor QA-nya, termasuk tiga studi yang tidak
disintesis (jorgensen2021, sami2025, alghamdi2025).

## 3. Isi per subbab: pokok setiap paragraf

Daftar di bawah adalah pokok paragraf, bukan kalimat jadi. Kalimat pertama setiap paragraf menyatakan pokok itu;
dibaca berurutan, kalimat-kalimat pertama itu harus membentuk alur.

### Pengantar bab
- Bab ini memuat teori terkait, metode pemilihan literatur, penelitian sebelumnya, dan kerangka teoretis.

### 2.1 Teori Terkait
- Pengantar: teori yang dibahas adalah konsep yang membentuk kerangka teoretis.

**2.1.1 Estimasi *Effort* dan Penilaian Ahli** (`britto2014`, `jorgensen2007`, `jorgensen2004`)
1. Estimasi *effort* memperkirakan tenaga kerja sebelum pekerjaan dimulai dan menjadi dasar perencanaan; ada
   pendekatan berbasis model dan berbasis penilaian ahli. Perdalam, jangan ulang kalimat Bab 1.
2. Penilaian ahli paling banyak dipakai; uraikan cara kerjanya dan kecenderungannya terlalu optimis.
   Sebut sekali bahwa literatur RPL memakai *cost* dan *effort* bergantian karena biaya pengembangan terutama
   berupa *effort* (Jørgensen dan Shepperd, 2007). Kalimat ini menjelaskan istilah "cost estimation" di *search string*;
   di luar kalimat itu naskah hanya memakai *effort* (DECISIONS §9).
3. Prinsip perbaikan dari Jørgensen (2004): umpan balik tentang akurasi estimasi. Sebut juga bahwa estimasi dapat
   berubah menjadi target yang mengarahkan pekerjaan (efek ramalan yang memenuhi dirinya sendiri). Paragraf ini
   menjadi dasar mekanisme C4 dan luaran kerangka.

**2.1.2 Ketidakakuratan Estimasi** (`usman2015`, `pasuksmit2024`, `kitchenham2001`)
1. Estimasi dinilai dari kedekatannya dengan realisasi; batas 25% dari survei praktik Usman dkk. (2015). Bab 1
   sudah memakai angka ini; Bab 2 memberi konteks sumbernya, tidak mengulang angkanya sebagai fakta baru.
2. Lima tema alasan estimasi tidak akurat (Pasuksmit dkk., 2024): kualitas informasi, faktor tim, praktik estimasi,
   manajemen proyek, pengaruh bisnis. Satu klausa per tema.
3. Tema manajemen proyek memuat perubahan lingkup dan beban komunikasi pada tim lintas situs. Pakai istilah
   "beban komunikasi" seperti Bab 1. Paragraf ini menjembatani ke 2.1.3 dan 2.1.4.

**2.1.3 Korelasi dan Konsistensi Estimasi** (`tawosi2022`, `jorgensen2023`, `kitchenham2001`)
1. Membandingkan estimasi dengan realisasi menuntut realisasi yang mewakili *effort*; pada pelacak isu, realisasi
   sering berupa proksi, sehingga kecocokannya perlu diperiksa lebih dulu (langkah pertama Tawosi dkk.).
2. Korelasi: kesearahan estimasi dengan realisasi, diukur dengan korelasi peringkat. Pakai definisi yang sama
   persis dengan Bab 1.
3. Konsistensi: kedekatan realisasi dengan estimasinya terhadap garis ideal. Arah kesalahan (terlalu rendah atau
   terlalu tinggi) dibaca relatif terhadap estimasi (Jørgensen, 2023). **Jaga akurasi:** garis ideal Tawosi
   diturunkan dari data karena *story point* dan waktu berbeda satuan. Rasio realisasi/estimasi = 1 adalah
   penyesuaian untuk estimasi dan realisasi bersatuan sama, dan rinciannya milik Bab 3; jangan menyebutnya
   sebagai temuan Tawosi.
- Tabel 2.1 (opsional, tiga kolom): sifat | pertanyaan yang dijawab | rujukan. Pakai hanya bila menghemat
  prosa.

**2.1.4 Pekerjaan Lintas Situs dan Komposisi Tim** (`herbsleb2001`, `britto2014`, `nguyenduc2015`)
1. Definisi pekerjaan lintas situs dan komposisi tim lintas situs (satu pekerjaan dikerjakan orang dari dua situs
   atau lebih). Nama bidang *global software development* disebut sekali, saat memaparkan sumber yang memakainya
   (DECISIONS §9); sesudah itu selalu "lintas situs".
2. Komposisi lintas situs dapat diukur secara dikotomis (satu situs atau lintas situs) atau dengan jumlah situs;
   ukuran dikotomis paling kasar (Nguyen-Duc dkk., 2015).
3. Herbsleb dkk. (2001): pekerjaan lintas situs lebih lama terutama karena melibatkan lebih banyak orang dan
   komunikasi jarak jauh tertunda. Bab 1 sudah menyebut "lebih lama dan lebih banyak orang"; di sini jelaskan
   *mengapa*.
4. Dampak pekerjaan lintas situs pada koordinasi dan kinerja tim (Nguyen-Duc dkk., 2015) serta faktor lintas situs yang memengaruhi
   estimasi (Britto dkk., 2014). Penutup: dampak itu belum diukur pada selisih estimasi–realisasi, yang menjadi
   jembatan ke SLR.

### 2.2 Metode Pemilihan Literatur
Pola Chandra: kalimat pertama menyebut SLR dan pedoman Kitchenham (`kitchenham2007`) dengan tiga tahap. Setiap
langkah dibuka penanda urutan ("Langkah pertama …", "Langkah berikutnya …").

**2.2.1 Perencanaan Tinjauan**
1. Pertanyaan tinjauan dua kelompok: A (komposisi tim lintas situs dengan kesalahan estimasi dan mekanismenya) dan B (cara studi
   mengukur dan menganalisis selisih estimasi–realisasi), disusun dengan PICOC → **Tabel PICOC**.
2. Sumber: ACM Digital Library, AIS eLibrary, IEEE Xplore, ScienceDirect, Scopus, ditambah Semantic Scholar
   sebagai sumber keenam untuk menguji string; judul, abstrak, kata kunci; 2021–2026; bahasa Inggris; SI atau RPL.
   String disusun dari blok konsep → **Tabel Blok Konsep**; string lengkap per basis data di Lampiran 2.
3. Kriteria inklusi I1–I3 dan eksklusi E1–E5 → **Tabel Kriteria Seleksi**.
4. Penilaian kualitas sepuluh pertanyaan, skor 0/1/2, maksimum 20, dinilai dua penilai secara independen →
   **Tabel Penilaian Kualitas**.

**2.2.2 Pelaksanaan Tinjauan**
1. Penyaringan oleh dua penilai, yaitu peneliti dan rekan sejawat. Dua agen AI memberi penilaian awal untuk setiap
   artikel, rekan sejawat memeriksanya, dan peneliti menyelesaikan setiap perbedaan serta mengonfirmasi setiap
   inklusi. Kesepakatan diukur dengan kappa Cohen (`cohen1960`): 0,73–0,88 di setiap tahap. Sesuaikan dengan
   `\tujuanai` di `settings.tex`.
2. *Snowballing* satu putaran, ke belakang dan ke depan, dari 12 artikel awal.
3. Angka dengan pola ditemukan → dikeluarkan → tersisa, lalu **Tabel Alur Seleksi** per sumber (keluaran
   `notes/slr-metode/per_sumber.py`):

   | Sumber | Identifikasi | Penyaringan 1 | Penyaringan 2 | Teks lengkap | Disintesis |
   |---|---|---|---|---|---|
   | ACM Digital Library | 82 | 9 | 3 | 1 | 1 |
   | AIS eLibrary | 3.424 | 2 | 0 | 0 | 0 |
   | IEEE Xplore | 765 | 154 | 5 | 2 | 1 |
   | ScienceDirect | 343 | 37 | 3 | 2 | 2 |
   | Scopus | 559 | 376 | 17 | 2 | 1 |
   | Semantic Scholar | 482 | 141 | 4 | 0 | 0 |
   | Penelusuran sitasi | 282 | 51 | 11 | 2 | 1 |
   | **Total** | **5.937** | **770** | **43** | **9** | **6** |

**2.2.3 Hasil Tinjauan**
1. Sembilan studi lolos teks lengkap; enam dengan skor QA ≥ 12 (60% dari maksimum) disintesis → **Tabel Studi
   Terpilih** (kode PS, studi, sumber data, unit, skor QA). Tiga lainnya di Lampiran 2. Aturan ambang ditulis apa
   adanya, tanpa klaim bahwa ambang itu ditetapkan sebelum penilaian. Studi dengan QA ≥ 14 dibahas mendalam.
2. Kesembilan studi menjawab kelompok B; tidak ada yang menjawab kelompok A. Studi tim lintas situs yang sampai ke teks
   lengkap hanya memeringkat faktor yang memengaruhi estimasi menurut persepsi (`khan2021`), meninjau literatur (`iqbal2022`), atau
   mensimulasikan hasil (`ghatak2025`). Kalimat penutup menyerahkan hasil ini ke Subbab 2.3.

**Larangan khusus 2.2:** jangan menyitir kunci yang disitir Bab 1 (`britto2014`, `jorgensen2004`,
`jorgensen2007`, `herbsleb2001`, `usman2015`, `pasuksmit2024`). Gate 2 (`section_scope`) melarang Bab 1 menyitir
kunci yang muncul di `sec:slr`, sehingga sitasi semacam itu di 2.2 membuat Bab 1 gagal.

### 2.3 Penelitian Sebelumnya
Pengantar: enam studi dari SLR; tiga dengan QA ≥ 14 dibahas mendalam, tiga makalah Jørgensen dibahas bersama
karena sama-sama membahas pengukuran. Subjudul pola Chandra: "PS1 – Tawosi dkk. (2022)" diikuti pokok
studinya. Pola paragraf: tujuan → data → metode → temuan → relevansi ("Studi ini relevan karena …"). Relevansi
ditulis dengan istilah literatur, tanpa kasus dan tanpa rujukan ke Bab 3.

| Kode | Studi | Pokok yang diambil | Dipakai di kerangka |
|---|---|---|---|
| PS1 | Tawosi dkk. (2022) | 37.440 isu Jira, 37 proyek sumber terbuka; tiga langkah: proksi, korelasi, konsistensi; median waktu jauh di atas garis ideal (estimasi terlalu rendah) pada 21 dari 32 proyek; konsistensi menurun di atas lima *story point* (dua temuan terpisah; sumber tidak mengaitkan ukuran dengan arah kesalahan) | dua sifat estimasi, proksi, ukuran pekerjaan |
| PS2 | Pasuksmit dkk. (2022) | 19.349 item kerja, 7 proyek; *story point* berubah setelah perencanaan karena lingkup berubah | mekanisme C3 |
| PS3 | Ahmed (2026) | 30.639 isu, 31 proyek; korelasi *story point* dengan *effort* berbeda menurut estimasi ulang dan jenis isu | korelasi berbeda antarkelompok (P1), jenis pekerjaan |
| PS4 | Jørgensen dkk. (2022) | MMRE tepat untuk estimasi modus bila sebaran mendekati log-normal; untuk estimasi median atau rata-rata ia menguntungkan estimasi terlalu rendah | alasan tidak memakai MMRE |
| PS5 | Jørgensen (2023) | ukuran bias dengan realisasi sebagai pembagi bias; untuk estimasi rata-rata pakai estimasi sebagai pembagi, untuk estimasi median ukuran berbasis median | arah kesalahan dalam konsistensi |
| PS6 | Jørgensen (2025) | kesalahan teramati mencampur kemampuan, ketidakpastian, perubahan lingkup, kesalahan ukur realisasi, dan pekerjaan yang menyesuaikan estimasi (hukum Parkinson) | proksi, mekanisme C4 |

- **2.3.5 Perbandingan:** tabel 3C2S (Compare, Contrast, Criticise, Synthesise, Summarise) × empat kolom.
  Baris Compare dan Synthesise boleh berisi teks yang sama di semua kolom (pola Amanda). Kalimat pengantar
  sebelum tabel; kalimat tafsir sesudahnya ("Dari perbandingan pada Tabel … ").
- **2.3.6 Sintesis dan Celah:** (1) yang sudah diketahui: cara mengukur korelasi dan konsistensi, peran estimasi
  ulang dan perubahan lingkup, serta ukuran kesalahan yang tepat; (2) yang belum: tidak ada studi 2021–2026 yang
  mengaitkan komposisi tim lintas situs dengan selisih estimasi–realisasi yang teramati. Bukti lama (Herbsleb dkk.,
  2001, waktu dan jumlah orang; Britto dkk., 2014, tinjauan metode yang sebagian besar studinya tanpa ukuran akurasi) tidak mengukur selisih itu. Celah ini menjadi dasar kerangka.

### 2.4 Kerangka Teoretis
1. Asal kerangka: teori Subbab 2.1 dan sintesis Subbab 2.3; perkenalkan Gambar 2.1 sebelum gambar muncul.
2. Konstruk awal: komposisi tim lintas situs (satu situs atau lintas situs).
3. Dua sifat estimasi: korelasi dan konsistensi; realisasi sebagai proksi menjadi prasyarat, bukan sifat.
4. Mekanisme kandidat, satu paragraf atau satu kalimat per mekanisme:
   - **C1 Beban komunikasi dan koordinasi antarsitus**: `herbsleb2001`, `pasuksmit2024`, `nguyenduc2015`,
     `britto2014` → P1, P2.
   - **C2 Keterlibatan lebih banyak orang**: `herbsleb2001` → P2.
   - **C3 Perubahan lingkup dan estimasi ulang setelah perencanaan**: `pasuksmit2022`, `pasuksmit2024` → P1, P2.
     Catatan: 2.3.5 menyatakan peran estimasi ulang belum dapat disimpulkan, karena PS2 dan PS3 berbeda hasil
     (keputusan penulis: kalimat itu dipertahankan). C3 bertumpu pada perubahan lingkup; estimasi ulang ditulis
     sebagai tanda perubahan itu, bukan sebagai penyebab rendahnya korelasi.
   - **C4 Estimasi menjadi acuan pengerjaan**: `jorgensen2025`, `jorgensen2004`. Mekanisme ini menarik realisasi
     ke arah estimasi, sehingga arahnya berlawanan dengan C1–C3.
   - Faktor lain: ukuran dan jenis pekerjaan (`tawosi2022`, `ahmed2026`).
5. Paragraf bukti P1, lalu baris proposisi P1: korelasi estimasi dengan realisasi lebih rendah pada proyek lintas
   situs daripada proyek satu situs.
6. Paragraf bukti P2, lalu baris proposisi P2: pada proyek lintas situs, realisasi lebih sering dan lebih jauh
   berada di atas estimasi daripada pada proyek satu situs.
7. Kedua proposisi bersifat sementara: proposisi, bukan hipotesis. Luaran: umpan balik estimasi–realisasi
   (`jorgensen2004`) sebagai dasar perbaikan praktik *effort estimation*, yaitu jembatan ke PP2.
   Catatan dari 2.1.1 (sesuai sumber): Jørgensen (2004) menyatakan umpan balik yang hanya membandingkan realisasi
   dengan estimasi membantu menilai ketidakpastian tetapi tidak memperbaiki akurasi; akurasi membaik bila umpan balik
   menjelaskan kaitan faktor dengan *effort*. Luaran kerangka ditulis sebagai umpan balik yang memuat kaitan faktor
   (komposisi tim lintas situs) dengan korelasi dan konsistensi, bukan perbandingan angka saja.

**Gambar 2.1** (`karya-akhir/diagrams/kerangka-teoretis.yaml`): kotak kiri berisi komposisi tim lintas situs;
kotak tengah berisi mekanisme kandidat C1–C4; kotak kanan berisi korelasi (P1) dan konsistensi (P2); di bawahnya
kotak realisasi sebagai proksi; paling kanan kotak umpan balik estimasi–realisasi. Semua kotak berlatar putih dengan
garis abu-abu yang sama, tanpa pembeda warna. Setiap kotak memuat rujukannya. Tanpa nama kasus atau kode wawancara.

## 4. Keselarasan dengan Bab 1

Setiap unsur Bab 1 mendapat landasan di Bab 2 dan tidak ada yang bertentangan:

| Bab 1 | Bab 2 | Kunci | Item Gate 3 |
|---|---|---|---|
| ¶1 estimasi *effort*, penilaian ahli | 2.1.1 | `britto2014`, `jorgensen2004`, `jorgensen2007` | T |
| ¶2 lintas situs lebih lama dan lebih banyak orang; koordinasi berimbas pada estimasi | 2.1.4, C1, C2 | `herbsleb2001`, `britto2014` | T, C |
| Batas meleset 25% | 2.1.2 | `usman2015` | T |
| Cabang Gambar 1.1 (empat dari lima tema) | 2.1.2 memuat kelima tema | `pasuksmit2024` | T |
| M3 beban komunikasi antarsitus | 2.1.2 ¶3, 2.1.4, C1 | `pasuksmit2024`, `herbsleb2001` | C1 → P1, P2 |
| M2 penilaian ahli tidak membaik tanpa umpan balik | 2.1.1 ¶3, luaran kerangka | `jorgensen2004` | T → PP2 |
| M4 akar masalah: tidak ada perbandingan estimasi–realisasi | 2.1.3, PS1, luaran kerangka | `tawosi2022`, `jorgensen2004` | T → PP1, PP2 |
| Definisi korelasi dan konsistensi (¶ terakhir 1.1) | 2.1.3 dengan kata yang sama | `tawosi2022` | T |
| PP1 | P1, P2 | – | P |
| PP2 | luaran umpan balik | `jorgensen2004` | T |
| Manfaat teoretis (bukti empiris keterkaitan) | 2.3.6 celah | – | – |

Penyesuaian kecil di Bab 1 (usulan): butir Sistematika Penulisan untuk Bab 2 menyebut keempat subbab dengan nama
yang sama, yaitu teori terkait, metode pemilihan literatur, penelitian sebelumnya, dan kerangka teoretis (tanpa
`\ref`). Sekarang tertulis "studi terdahulu", sedangkan judul subbabnya "Penelitian Sebelumnya".

Panduan wawancara K1–K9 di Bab 3 harus berakar pada sumber Bab 2 (DECISIONS §6). Kodenya tidak boleh muncul di
Bab 2, tetapi sumbernya harus ada: K2 dan K6 → C1; K3 → ukuran dan jenis pekerjaan; K4 → C3; K5 → C4; K7 → C2;
K8 → proksi; K9 → umpan balik; K1 → P1 dan P2.

## 5. Agar kalimat bagus, menyambung, dan konsisten

**Aturan kalimat** (bagian "Gaya" `penulis-naskah`, DECISIONS §8):
- Kalimat 15–22 kata, tidak ada yang di atas 30 kata; satu kalimat, satu gagasan; pola SPOK.
- Paragraf 3–4 kalimat (teori 4–6), berpola pokok → bukti (sitasi) → kaitan dengan penelitian.
- Paling banyak satu kurung sitasi per kalimat; `\parencite` lebih sering daripada `\textcite`.
- Tidak membuka kalimat dengan "Namun" ("Akan tetapi," atau ", tetapi"); tidak membuka paragraf dengan "Hal ini"
  atau "Kondisi tersebut".
- Tanpa basa-basi ("Perlu diketahui bahwa", "Adapun", "Dalam hal ini"); tanpa "akan"; sudut pandang "peneliti"
  atau pasif impersonal.

**Teknik menyambung:**
- Kalimat pertama setiap paragraf membawa kata kunci dari kalimat terakhir paragraf sebelumnya.
- Setiap sub-subbab teori ditutup dengan kalimat yang menyiapkan sub-subbab berikutnya:
  2.1.1 (umpan balik) → 2.1.2 (akurasi) → 2.1.3 (cara mengukurnya) → 2.1.4 (faktor yang diduga) → 2.2 (apa kata
  studi terbaru).
- Penghubung hanya bila hubungan logisnya nyata: "Lebih lanjut", "Akan tetapi", "Oleh karena itu", "Melalui …".
- Setiap tabel diperkenalkan dengan kalimat yang menyebut nomornya, lalu ditafsirkan sesudahnya.

**Satu konsep, satu istilah** (DECISIONS §9, Gate 2):

| Pakai | Jangan |
|---|---|
| estimasi *effort* (umum, Bab 2) | estimasi proyek OKR, estimasi usaha, orang-hari |
| lintas situs, antarsitus | pengembangan global, GSD (kecuali menyebut sumber, satu kali) |
| korelasi, konsistensi | keselarasan, tiga sifat, bias estimasi sebagai konstruk |
| garis ideal | lintasan |
| proposisi | hipotesis (kecuali "bukan hipotesis") |
| beban komunikasi | beban koordinasi saja (Bab 1 memakai beban komunikasi) |
| estimasi ulang | revisi estimasi, re-estimasi |
| *story point*, *grey literature* (miring) | cerita, literatur kelabu |
| lintas situs, komposisi tim lintas situs | sebaran tim, tim tersebar, lintas tim, zona waktu sebagai perluasan |
| estimasi *effort* | estimasi biaya, unsur biaya (kecuali kalimat padanan di 2.1.1) |
| keterkaitan (untuk penelitian ini) | pengaruh, dampak (untuk P1/P2) |

**Batas Bab 2:** tanpa PMP, OKR, XYZ, *assignee*, orang-hari, kode K atau N1, nama uji Bab 3, dan `\ref` ke Bab 3–5.
Jira hanya pada baris yang menyitir Tawosi, Pasuksmit, atau Ahmed.

## 6. Urutan kerja

Penulisan mundur: kerangka dirancang dulu (Bagian 3, 2.4), lalu teori ditulis hanya sebanyak yang dibutuhkan
kerangka.

1. **Penulis mengesahkan rencana** dan keputusan di Bagian 7.
2. **Plumbing (Claude):** sub-subbab dan label di `bab2.tex`; kerangka tabel dengan angka dari
   `notes/slr-metode/`; `\begin{lampiranBab}` untuk Lampiran 2.
3. **Subbab 2.2** oleh `penulis-naskah` (Fable + `naskah-id`): bagian paling faktual dan angkanya sudah tetap.
4. **Subbab 2.3**: `penulis-naskah` membaca Markdown keenam studi di `references/md/candidates/slr-2026/`.
5. **Subbab 2.1**: hanya konsep yang dipakai kerangka dan yang disitir Bab 1.
6. **Subbab 2.4 dan Gambar 2.1**: YAML diagram, lalu `build_diagrams.py kerangka-teoretis --preview`; terakhir
   pengantar bab.
7. **Lampiran 2**: string per basis data dan tabel sembilan studi.
8. **Pemeriksaan**: `./build.sh` (0 error, tanpa *overfull*); Gate 1–3; isi `alignment.yaml` (T, C, P1, P2) sesuai
   kalimat yang benar-benar ada di teks.
9. **Penyelarasan Bab 1**: butir Sistematika dan pembacaan berurutan Bab 1 → Bab 2.

Setiap langkah 3–7 dikerjakan satu subbab per putaran. `penulis-naskah` melaporkan perubahan sebelum → sesudah,
lalu penulis meninjaunya sebelum lanjut.

## 7. Keputusan yang perlu diambil penulis

1. **Label panah Gambar 2.1.** Komentar di YAML mengikuti pola MTI ("memengaruhi" atau "terdiri dari"), padahal
   penelitian ini menyatakan keterkaitan, bukan sebab-akibat (DECISIONS §1). Usul: panah proposisi berlabel
   "berkaitan dengan", panah struktur berlabel "terdiri dari".
2. **Kode studi PS1–PS6** seperti Chandra dan Wahyu. Bila disetujui, tambahkan ke DECISIONS §9.
3. **Sistematika Bab 1** memakai nama subbab Bab 2 (Bagian 4).
4. **Berkas sumber.** `kitchenham2007` dan `cohen1960` belum punya Markdown, sehingga Gate 1 memberi peringatan;
   PDF-nya perlu diambil lewat perpustakaan. `pasuksmit2024`, `britto2014`, `usman2015`, dan `kitchenham2001`
   masih di `references/candidates/`, padahal sudah disitir; pindahkan ke `classified/` bila disetujui.

## 8. Risiko yang dijaga

- Gate 2 `section_scope`: kunci Bab 1 di Subbab 2.2 membuat Bab 1 gagal (Bagian 3, 2.2).
- Gate 3: setiap sitasi Bab 2 harus menjadi bagian satu item T atau C. Sitasi tambahan yang tidak dipakai kerangka
  atau Bab 3 menjadi temuan "teori yatim"; jaga daftar rujukan tetap ramping.
- Fakta dari Bab 1 tidak diulang. Bab 2 memberi alasan dan konteks dari sumber, bukan angka yang sama.
- Rincian garis ideal (rasio = 1), aturan keputusan, dan nama uji milik Bab 3.
