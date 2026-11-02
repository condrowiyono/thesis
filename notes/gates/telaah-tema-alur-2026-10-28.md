# Telaah manual: tema, keruntutan, ketertelusuran (2026-10-28)

Lingkup: judul, abstrak/kata kunci, Bab 1–3, Lampiran, Acknowledgement, diagram (Bab 4–5 dan abstrak belum ditulis).
Gate otomatis: Gate 1 telusur 0 error, 18 warn; Gate 2 konsistensi 0 error, 0 warn, 3 info.
Angka kasus (1.536 proyek, 17 tim, 43,8%, 51,9%, 2,2%, median 5,0 hari/66,7%, 13 dari 17 tim lintas situs,
7 tim < 20 proyek, satu proyek SG–ID) cocok dengan `data/derived/` (analysis_dataset, 05-quarterly-summary).
Klaim sitasi: 41 klaim dicocokkan dengan teks lengkap di `references/md/classified/`; 27 sesuai, 14 perlu dikoreksi (bagian D).

## A. Kesatuan tema

Rantai judul → rumusan masalah → PP1/PP2 → tujuan → kerangka (P1, P2, mekanisme) → model dua-bagian →
kriteria keputusan → Tabel 3.15 masih satu tema. Penyimpangan:

| # | Temuan | Lokasi | Saran |
|---|---|---|---|
| T1 | Dua narasi bertabrakan: "estimasi cenderung optimis / sistematis di bawah aktual" vs data kasus (43,8% proyek di atas, 51,9% di bawah estimasi, agregat +2,2%, estimasi OKR "biasanya sudah memuat penyangga") | bab1 L58 ("sebagaimana tergambar pada data internal"), L142; bab2 L44, L88 (souidi2024), L106 (Tabel 2.3); bab3 L71, L550 | Masalah = estimasi tidak akurat di tingkat proyek (meleset dua arah, tertutup di agregat); penelitian memilih sisi lebih (*effort* tambahan). Hapus klaim bahwa data internal menunjukkan optimisme |
| T2 | Protokol SLR masih membawa bingkai lama (PP yang dicoret: rancangan metode estimasi): RQ1 dan RQ3 tentang pendekatan estimasi dan praktik PM; RQ1–RQ4 SLR tidak pernah dijawab eksplisit | bab2 L165–171, Subbab 2.2.3 | Tambah ringkasan jawaban RQ1–RQ4 dari lima PS, atau satu paragraf yang menautkan RQ SLR dengan PP1 |
| T3 | Subbab 2.1.4 (Delphi, Wideband Delphi, Planning Poker) dan sebagian taksonomi metode (ML, CBR, *hybrid*) tidak dipakai lagi kecuali untuk membenarkan wawancara konfirmasi sebagai "Delphi ringan"; wawancara konfirmasi tidak punya anonimitas maupun putaran berulang | bab2 L113–118; bab3 L356 | Ringkas 2.1.4; dasarkan wawancara konfirmasi pada runeson2009 dan usman2018 ("interviews were also used to discuss the results with the participants") |
| T4 | Cabang Teknologi dan SDM pada analisis akar masalah memuat rujukan yang menjauh dari estimasi (bias implisit, pelatihan bahasa, *communities of practice*) | bab1 L126–127, L135 | Pangkas atau kaitkan ke estimasi/kapasitas |
| T5 | "contoh manifestasinya pada studi kasus" di Bab 2 melanggar aturan Bab 2 hanya literatur, dan tabelnya tidak memuat contoh kasus | bab2 L56 | Ubah menjadi "beserta dampaknya pada estimasi" |

## B. Keruntutan

| # | Temuan | Lokasi | Saran |
|---|---|---|---|
| K1 | **Status pekerjaan tidak konsisten.** Naskah menulis "akan" (pengolahan, pelaporan) dan jadwal menaruh perizinan data 2–8 Nov, pembersihan 2–15 Nov, analisis 9–22 Nov, padahal hasil sudah dipakai: angka Bab 1, "satu-satunya proyek SG–ID", "tujuh tim < 20 proyek", "setelah hasil awal diperoleh", "13 dari 17 tim", "I7–I9 mengeluarkan proporsi lintas situs lebih besar", premis K9 | bab3 L102, L256, L263, L308, L415, L516, L537, L560, L501, Tabel 3.x jadwal L603–605 | Keputusan penulis: nyatakan bahwa pengolahan awal sudah dilakukan (dan kapan), lalu sesuaikan tenses dan jadwal |
| K2 | **Etika vs jadwal:** "izin tertulis ... diperoleh sebelum pengolahan data dimulai" bertentangan dengan jadwal (perizinan 2–8 Nov) dan dengan data yang sudah diolah | bab3 L581, L603 | Keputusan penulis: kapan izin diperoleh; tulis tanggalnya |
| K3 | **Etika vs AI dan repo:** "tidak diunggah ke layanan pihak ketiga" vs Acknowledgement baris 3 (Claude mengolah data) dan repositori publik yang memuat data turunan tersamar; `\tujuanai` di settings.tex hanya menyebut penyuntingan, konversi, referensi, padahal Acknowledgement juga menyebut analisis data, penulisan, diagram | bab3 L583; settings.tex `\tujuanai`; acknowledgement.tex | Keputusan penulis: rumuskan ulang klausul penyimpanan (data mentah vs turunan tersamar) dan samakan `\tujuanai` dengan tabel Acknowledgement |
| K4 | 19 tim (ekspor) vs 17 tim (sampel utama) tanpa kalimat penghubung (data: 19 diekspor → 18 dalam dataset → 17 setelah kriteria inklusi) | bab1 L39; bab3 L33, L63, L250, L315; Gambar 3.1 | Satu kalimat di Subbab 3.2.2 atau 3.3.6 |
| K5 | Masukan Tahap 3 (herbslebmoitra2001, alqahtani2024, cataldo2008, lamersdorf2010 "model *overhead* GSD") berbeda dengan dasar bukti yang dinyatakan Bab 2 (PS3–PS5 + herbsleb2001, usman2016, kula2022) | bab3 L188, L194 vs bab2 L410 | Samakan |
| K6 | Klaim "konteks Asia": PS4 *Criticize* "tidak terwakili", padahal usman2018 memuat India dan kula2022 tim di Asia; L403 "hampir tidak terwakili"; Manfaat "masih jarang dikaji" | bab2 L391, L403; bab1 L198 | Persempit: belum ada studi data historis estimasi dengan tim Indonesia–Singapura–Tiongkok |
| K7 | String pencarian SLR tidak sesuai uraiannya: kelompok pertama memuat istilah umum (planning, monitoring, communication, project management) sehingga tidak membatasi pada GSD | bab2 L174–177 | Jelaskan bahwa pembatasan GSD terjadi pada penyaringan, atau perbaiki uraiannya |
| K8 | usman2016 memenuhi seluruh kriteria inklusi tetapi "ditemukan melalui daftar pustaka PS3"; penguji akan bertanya mengapa pencarian tidak menemukannya | bab2 L344 | Nyatakan *snowballing* sebagai pelengkap protokol |
| K9 | Target laju rilis "80%" vs "di atas 80%" (N1-17: "harus di atas 80%") | bab1 L43 vs L82, L115 | "di atas 80%" |
| K10 | Judul subbab "Sistematika Penelitian" vs "sistematika penulisan" (L5, L230; contoh Karya Akhir memakai "Sistematika Penulisan") | bab1 L223 | "Sistematika Penulisan" |
| K11 | Istilah: "Estimasi Upaya" (judul Tabel 2.1, kolom Tabel 2.3); *person-day* di Bab 2 vs *man-day* di Bab 3 | bab2 L17, L24, L96 | *effort*; satu glos saja |
| K12 | Istilah asing tanpa `\f{}`: seluruh Tabel 3C2S (effort, agile, overhead, underestimation, cost driver, expert judgment, state-of-the-art), "Systematic Literature Review", "effort estimation" (L136), "quality assessment" (L186), PS1 (backend, Entry/Exit...) | bab2 L136, L186, L308, L370–399 | Markup |
| K13 | Salah ketik yang tercetak (penanda TODO konversi): ":." ; kalimat tanpa titik (2x); "relese"; "pemprogram"; awalan "PSn -" hanya pada PS1 dan PS3; luaran Tahap 9 "Analisis Data, kesimpulan dan saran." | bab2 L174, L208, L305/L319; bab3 L53, L55, L114, L371 | Perbaiki |

## C. Ketertelusuran: klaim tanpa sumber

- bab1 L19 ("berdampak langsung pada *effort estimation*"), L56 (beban tambahan tidak tertangkap), bab2 L44 (daftar faktor penyebab; "model estimasi yang ada umumnya dirancang untuk konteks tim satu lokasi").
- bab3 L71, L550: "menurut dokumentasi proses internal ... memuat penyangga" tanpa rujukan yang dapat diperiksa (dokumennya rahasia); sebut sebagai dokumen internal XYZ tanpa tautan, atau konfirmasi melalui K4.
- Gambar 2.1: label P1 hanya mengutip britto2015, padahal teks P1 juga bertumpu pada herbsleb2001 dan usman2016.
- 16 kunci belum punya teks lengkap. Prioritas unduh: kitchenham2007 (6x; termasuk klaim bahwa Kitchenham merekomendasikan AIS eLibrary, bab2 L174, yang patut diragukan), souidi2024 (K7; klaim kuat di bab2 L88), smite2014 (3x), creswell2018 (K1), webb2023, boehm1981.

## D. Klaim sitasi yang perlu dikoreksi (dicocokkan dengan teks lengkap)

| Kunci | Lokasi | Masalah |
|---|---|---|
| britto2015 | bab2 L56, L334, L398, L428 | *Story points* bukan metrik terbanyak (*task size* 67%, *story points* 63%). Kalimat "harus diperhitungkan ... untuk menghindari *underestimation*" berasal dari usman2016 (hambatan budaya, geografis, temporal; tanpa "keterlambatan komunikasi"). *Overhead* komunikasi = persepsi 13 responden pada pertanyaan terbuka; penulisnya menilai akurasi estimasi "acceptable". "Tidak seimbang secara geografis" = penilaian peneliti. Dampak: dasar P1 lebih tipis daripada yang ditulis |
| alqahtani2024 | bab1 L49, L123; bab2 L88, Tabel 2.3 | Urutan teks penulis (Kom > Koo > SDM > Tek > PM) bertentangan dengan bobot FAHP mereka sendiri (PM 0,3063 = kedua). Tulis "berdasarkan bobot FAHP"; metodenya AHP-GDM + FAHP; "appear inadequate" kehilangan *hedge* |
| khan2021 | bab1 L57 | "secara signifikan" dan "belum tersedia panduan praktis" tidak ada di sumber; temuannya: model yang ada tidak memuat *cost driver* khas GSD dan belum ada model formal yang diterima |
| sierra2018 | bab2 L126 | "baru satu dari 40 studi fokus GSD" tidak ada; yang ada: hanya dua ukuran (Portillo, Kwan dkk.) yang cocok untuk GSD |
| lamersdorf2010 | bab3 L188, L194 | Bukan "model *overhead* GSD", melainkan model alokasi tugas multikriteria yang memuat *overhead* |
| nguyenduc2015 | bab2 L128 | Dispersi temporal tidak konsisten hanya untuk kinerja tim; terhadap kualitas cenderung negatif |
| zahedi2016 | bab2 L56, L434 | "sering tidak diketahui" → "mungkin tidak diketahui sejak awal"; "tantangan utama" → "salah satu tantangan utama" |
| saleem2019 | bab2 L86 | Daftar tantangan dipotong (6 dari 12); Saleem juga mendaftar tantangan teknis, jadi "seluruhnya bersifat nonteknis" menyesatkan |
| arnuphaptrairong2021 | bab2 L118 | "sebagaimana diakui penulisnya" tidak ditemukan |
| javed2023, khan2021agile | bab1 L135 | Pelatihan budaya dan bahasa Inggris memitigasi perbedaan budaya saja; *communities of practice* adalah faktor keberhasilan *scaling agile* (kategori Proses), bukan "manajemen pengetahuan" |
| bundhun2021 | bab1 L18 | Mendukung budaya/bahasa/zona waktu sebagai tantangan komunikasi, bukan hambatan berbagi pengetahuan |
| cameron2008 | bab3 L320 | "*cluster bootstrap* biasa" → *bootstrap* untuk galat baku/persentil (*pairs cluster bootstrap-t* justru memperbaiki inferensi) |
| mackinnon2023 | bab3 L537 | Tidak ada pernyataan "tidak menganjurkan menggantikan uji berbasis klaster"; sikapnya: inferensi randomisasi sebagai uji ketahanan bila klaster berperlakuan sedikit, dan tidak selalu eksak |
| ernst2004 | bab3 L562 | Pengacakan bukan "satu-satunya dasar": model populasi (pengambilan sampel acak) adalah dasar lain; istilah *exchangeability* tidak dipakai Ernst |
| minor | bab1 L55/bab2 L19 (jorgensen2004 "terlatih" tambahan peneliti); bab2 L19 (jorgensen2007: 13 kategori termasuk "other" dan "not relevant"); bab1 L118 (shameem2018 tentang *scaling agile*); bab2 L346 (kula2021 "lemah" = label peneliti); bab3 L564 (furia2022: kelompok = bahasa pemrograman) | |

## Status setelah perbaikan (2026-10-28, sore)

Sudah dirapikan: T5; K4–K13; seluruh bagian D; klaim tanpa sumber di bab1 L19, L56 dan bab2 L44 (kini ali2021
atau ditandai sintesis peneliti); label P1 Gambar 2.1 (+ herbsleb2001); bab1 L58 tidak lagi menyebut data
internal menunjukkan optimisme; Tabel 2.3 baris Manajemen Proyek dilunakkan. Build bersih (0 error, 0 overfull);
Gate 1 0 error, 18 warn (teks lengkap belum ada); Gate 2 0 error.

Masih menunggu keputusan penulis: K1 (status analisis dan jadwal), K2 (waktu izin data), K3 (klausul penyimpanan
data, `\tujuanai`), T1 bagian rumusan masalah, T2 (jawaban RQ SLR), T3 (Subbab 2.1.4 Delphi), T4 (cabang
Teknologi/SDM), kalimat Kitchenham/AIS eLibrary, rujukan "dokumentasi proses internal", serta unduhan teks lengkap
(kitchenham2007, souidi2024, smite2014, creswell2018).

## Akar masalah diganti (2026-10-28, keputusan penulis)

Akar masalah (kotak jingga Gambar 1.1) kini "tidak ada umpan balik estimasi–realisasi per proyek" (jorgensen2004
§6/6.1, hlm. 53–54; dokumentasi proses internal; N1-19). "Faktor GSD tidak dikonversi menjadi angka estimasi"
(ali2021, N1-22) menjadi akibatnya. Diterapkan di Bab 1 (latar belakang, butir Manajemen Proyek, simpulan akar
masalah, Manfaat praktis b), Subbab 2.1.1, Tahap 1 dan 9 Bab 3, serta K10 baru di Tabel 3.15 (baris workbook
ditambahkan). Skrip gate kini menerima kode K dua digit. Gate 1 0 error, Gate 2 0 error, build bersih.
Perlu dikonfirmasi penulis: klaim bahwa 43,8% adalah perbandingan estimasi–realisasi per proyek yang pertama.
