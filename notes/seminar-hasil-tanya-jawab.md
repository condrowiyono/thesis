# Latihan Tanya-Jawab Seminar Hasil

Daftar 15 pertanyaan yang paling mungkin diajukan dosen penguji, pembimbing, atau rekan mahasiswa, beserta jawaban
satu paragraf siap ucap. Semua angka, rujukan, dan kode narasumber diambil dari `DECISIONS.md` dan Bab 1–5 naskah.
Baris *Tunjuk* (slide deck `presentasi-shp-17-dec.pdf` dan subbab `thesis.pdf`), *Dasar*, *Arah*, *Yakin*, dan *Awas* hanya untuk penulis, tidak diucapkan.

Pertanyaan bertanda **[rawan]** adalah titik yang paling mungkin dikejar dengan pertanyaan lanjutan.

---

## (a) Masalah dan pertanyaan penelitian

### a1. Penyebab estimasi meleset di Bab 1 kan banyak. Kenapa yang dipilih justru lintas situs?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, betul Pak/Bu, penyebabnya memang banyak, dan di Gambar 1.1 saya petakan empat tema dari Pasuksmit dkk. 2024, mulai dari kualitas informasi sampai manajemen proyek. Saya pilih satu akar masalah, yaitu deviasi realisasi terhadap estimasi pada proyek lintas situs tidak pernah diukur, karena ini yang didukung wawancara dan data sekaligus. N1 menyebut kebutuhan tenaga kerja sulit dihitung karena pekerjaannya lintas negara (N1-15), dan XYZ hanya memantau rata-rata tim (N1-19). Datanya menunjukkan kenapa itu masalah: dari 1.690 proyek, 76,6% meleset dari estimasinya, padahal total realisasi delapan dari 13 tim masih dalam rentang 25% dari total estimasi. Jadi proyek yang meleset saling menutupi di rata-rata tim, dan yang lintas situs tidak pernah kelihatan.

*Tunjuk:* Slide 5 (Deviasi Lintas Situs Tidak Pernah Diukur) · Subbab 1.2 Rumusan Masalah (hal. 3)
*Dasar:* Bab 1 Subbab 1.1 dan 1.2, Gambar 1.1, Tabel 1.2 (5 Whys); DECISIONS §2 · *Arah:* searah · *Yakin:* tinggi

*Awas:* jangan bilang penyebab lain tidak penting; cukup bilang di luar lingkup dan sudah tercatat di Gambar 1.1.

### a2. Studi tentang tim lintas situs atau GSD itu sudah banyak. Benar celahnya belum ada?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, Pak/Bu, poin itu valid, studi tentang pekerjaan lintas situs memang banyak, misalnya Herbsleb dkk. 2001 dan Britto dkk. 2014. Tetapi, menurut pendapat saya, yang belum ada itu spesifik: studi yang mengukur keterkaitan komposisi tim lintas situs dengan deviasi realisasi terhadap estimasi. Dari tinjauan literatur sistematis 2021–2026, 5.937 artikel tersaring jadi sembilan yang lolos teks lengkap, dan kesembilannya menjawab kelompok B, yaitu cara mengukur deviasi; kelompok A yang soal lintas situs kosong. Herbsleb mengukur lama pengerjaan tanpa membandingkannya dengan estimasi, dan Britto menemukan sebagian besar studi tidak melaporkan akurasi estimasi. Yang paling dekat Usman dkk. 2018, tapi di sana hanya enam dari 60 pekerjaan yang lintas situs dan perbedaannya tidak signifikan, sedangkan di sini ada 445 proyek lintas situs.

*Tunjuk:* Slide 7 (Penelitian Terdahulu) · Subbab 2.3.6 Sintesis dan Celah Penelitian (hal. 24)
*Dasar:* Bab 2 Subbab Sintesis dan Celah Penelitian; DECISIONS §7 (alur SLR, Usman 2018) · *Arah:* tidak searah · *Yakin:* tinggi

*Awas:* celah dibatasi pada rentang 2021–2026 dan basis data SLR; jangan klaim "tidak ada sama sekali di dunia".

---

## (b) Data dan proksi

### b1. [rawan] Realisasi itu bukan *timesheet*, hanya *effort* terjadwal. Bagaimana Anda yakin itu mewakili *effort* sebenarnya?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, Pak/Bu, itu poin yang sangat valid, dan memang saya nyatakan sebagai keterbatasan pertama di Bab 5: realisasi adalah proksi, bukan *timesheet*, karena XYZ tidak punya catatan waktu kerja. Karena itu proksinya saya periksa dengan tiga cara, mengikuti langkah pertama Tawosi dkk. 2022. Pertama, realisasi sama dengan jumlah *effort Epic*-nya: dari 1.953 proyek, 87,3% selisihnya paling banyak 10% dan korelasinya 0,95. Kedua, dari catatan perubahan Jira, 22,7% proyek realisasinya tidak diubah sesudah pengembangan dimulai, jadi saya ulang analisisnya hanya pada 1.081 proyek yang realisasinya diubah, dan P2 tetap Didukung dengan selisih 0,171, *p* = 0,0210. Ketiga, narasumber menjelaskan realisasi diisi dari *Gantt chart* dan diperbarui selama pengerjaan (N1, K1; N3, K1). Jadi ini menilai kewajaran proksi, belum memvalidasinya, dan sarannya peneliti berikutnya memilih kasus yang punya catatan waktu kerja.

*Tunjuk:* Slide 12 (Dua Sifat Estimasi), Slide 14 (Sampel) · Subbab 3.5.1 Pemeriksaan Proksi Realisasi (hal. 38); 4.1 Pengolahan Data (hal. 44); 4.8 Rangkuman Simpulan Proposisi (hal. 54)
*Dasar:* Bab 3 Subbab Pemeriksaan Proksi Realisasi; Bab 4 Subbab Pengolahan Data, Tabel Proyek yang Realisasinya Tidak Diubah, Tabel Rangkuman Putusan; Bab 5 Saran 1 · *Arah:* searah · *Yakin:* tinggi

*Awas:* jangan pernah bilang "proksi sudah divalidasi" atau "realisasi sama dengan effort sebenarnya". Bila dikejar soal K1: temuan K1 tidak terkonfirmasi (hanya N1 menguatkan, N4 mengoreksi cara pengisian), dan karena itu R4 dihapus.

### b2. [rawan] Lintas situs cuma ya/tidak. Proyek dengan satu orang Singapura di antara tujuh orang Tiongkok dihitung sama dengan proyek yang separuh-separuh. Bukankah itu terlalu kasar?

*Penanya mungkin:* dosen penguji atau pembimbing

**Jawaban:**
Betul, Pak/Bu, indikatornya memang dikotomis dan kasar, dan itu saya akui di Bab 3 dengan merujuk Nguyen-Duc dkk. 2015: satu label mewakili semua perbedaan antarsitus sekaligus. Ditambah lagi, situs seseorang diambil dari keanggotaan tim saat ini, jadi perpindahan selama periode data tidak teramati. Tetapi, menurut pendapat saya, untuk pertanyaan awal "ada keterkaitan atau tidak", indikator sederhana ini cukup, karena hasilnya tetap muncul walau tim, jumlah orang, dan ukuran disamakan, dengan selisih tersisa 0,143. Kalau indikatornya hanya derau, selisih itu mestinya hilang. Dua hal ini jadi saran kedua dan ketiga di Bab 5: ukuran yang lebih rinci, seperti jumlah situs atau jarak antaranggota, dan riwayat lokasi kerja per orang.

*Tunjuk:* Slide 17 (Selisih Melebar Seiring Jumlah Orang) · Subbab 3.4.1 Studi Dokumen (hal. 35); 4.6 Konsistensi per Kelas Jumlah Orang (hal. 51); 5.2 Saran (hal. 71)
*Dasar:* Bab 3 Subbab Studi Dokumen (komposisi tim); Bab 4 Tabel Uji Ulang P2 per Kelas Jumlah *Assignee*; Bab 5 Saran 2 dan 3; DECISIONS §4 · *Arah:* tidak searah · *Yakin:* sedang

*Awas:* proporsi orang per situs per proyek tidak diukur; bila ditanya angkanya, bilang "datanya tidak saya ukur".

### b3. Dari 7.872 proyek tinggal 1.398. Bukankah penyaringan sebanyak itu membuat sampel bias?

*Penanya mungkin:* rekan mahasiswa atau dosen penguji

**Jawaban:**
Ya, Mas/Mbak, wajar kalau angka itu kelihatan drastis. Paling banyak gugur di S2, yaitu 5.035 proyek yang belum selesai, dan itu mengikuti Tawosi dkk. 2022 yang juga hanya memakai pekerjaan yang sudah selesai, karena proyek yang belum selesai belum punya realisasi akhir. S5 mengeluarkan 256 proyek satu *assignee* karena proyek satu orang pasti satu situs, jadi tidak punya pembanding lintas situs. Yang penting, saya tidak membuang proyek berdasarkan rasionya, karena justru salah estimasi terbesar itu yang mau diukur; sebagai uji sensitivitas, 19 proyek dengan rasio di luar 1/20 sampai 20 dikeluarkan, dan putusannya tetap sama. Soal arah biasnya, proyek yang belum selesai bisa jadi justru yang paling melampaui estimasi, jadi mungkin selisih yang saya temukan malah konservatif, tapi itu belum saya ukur; mungkin saya juga keliru, nanti saya cek ulang lebih mendalam.

*Tunjuk:* Slide 14 (Sampel), Slide 29 (Lampiran C · S1–S5) · Subbab 3.4.2 Populasi dan Sampel (hal. 36); 4.1 Pengolahan Data (hal. 44); 4.8 Rangkuman (hal. 54)
*Dasar:* Bab 3 Tabel Kriteria Inklusi Sampel; Bab 4 Tabel Hasil Penyaringan Sampel, Tabel Rangkuman Putusan (sensitivitas pertama); DECISIONS §4 · *Arah:* tidak searah · *Yakin:* sedang

*Awas:* jangan menyebut perbandingan 256 proyek S5 dengan sampel; itu tidak dilaporkan di naskah.

---

## (c) Metode dan statistik

### c1. Kenapa pakai uji permutasi di dalam tim? Kenapa tidak Mann-Whitney atau regresi biasa?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, Pak/Bu, Mann-Whitney atau regresi juga pilihan yang valid. Tetapi, menurut pendapat saya, masalah utama data ini adalah perbedaan antartim: ada 18 tim, dan hanya 13 tim yang punya proyek di kedua kelompok. Dengan uji permutasi di dalam tim, label satu situs dan lintas situs hanya diacak di dalam setiap tim, jadi setiap tim mempertahankan jumlah proyeknya di kedua kelompok, dan perbedaan antartim tidak bisa dengan sendirinya menghasilkan selisih. Uji permutasinya mengikuti Ernst 2004, dan pengacakan di dalam tim itu penyesuaian saya sendiri, yang saya nyatakan terang di Bab 3. Kelebihan lainnya, uji yang sama bisa dipakai untuk selisih korelasi dan selisih median sekaligus. Regresi bertingkat mungkin bisa jadi pembanding; mungkin saya juga keliru, nanti saya cek ulang lebih mendalam.

*Tunjuk:* Slide 13 (Uji dan Aturan Keputusan) · Subbab 3.5.4 Aturan Keputusan (hal. 40)
*Dasar:* Bab 3 Subbab Aturan Keputusan; Bab 4 Subbab Deskripsi Sampel (13 tim, 1.354 proyek); DECISIONS §5 · *Arah:* tidak searah · *Yakin:* sedang

*Awas:* jangan menyerang Mann-Whitney atau regresi; cukup jelaskan alasan pilihan. Bila ditanya koreksi uji berganda: putusan hanya bertumpu pada dua uji (P1, P2), deskripsi lain tidak mengubah putusan, dan *p* P2 = 0,0001 tetap di bawah 0,025 (0,05 dibagi dua).

### c2. Kenapa korelasi Spearman dan median rasio? Kenapa tidak MMRE seperti studi estimasi pada umumnya? Lalu, ρ = 0,558 itu kuat?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Betul, Pak/Bu, MMRE memang paling sering dipakai di literatur estimasi. Tetapi, menurut pendapat saya, mengacu pada Jørgensen dkk. 2022, MMRE hanya tepat untuk jenis estimasi tertentu, dan Kitchenham dkk. 2001 menyarankan sifat akurasi yang berbeda diukur terpisah, makanya korelasi dan konsistensi saya ukur sendiri-sendiri. Spearman dipilih karena membandingkan urutan, dan rasionya sangat menceng, dari 0,023 sampai 124,5, sehingga median lebih aman daripada rata-rata. Label kuatnya mengikuti kategori yang dipakai Tawosi dkk. 2022. Sebagai pembanding, Tawosi justru menemukan korelasi sedang pada 21 dari 32 proyek sumber terbuka, jadi korelasi di XYZ relatif tinggi.

*Tunjuk:* Slide 12 (Dua Sifat Estimasi) · Subbab 3.5.2 Analisis Korelasi dan 3.5.3 Analisis Konsistensi (hal. 39); 4.13 Pembahasan (hal. 65)
*Dasar:* Bab 3 Subbab Analisis Korelasi dan Analisis Konsistensi; Bab 4 Subbab Hasil Analisis Konsistensi (rentang rasio), Pembahasan (Tawosi 21 dari 32); DECISIONS §5 · *Arah:* tidak searah · *Yakin:* tinggi

---

## (d) Hasil dan interpretasi

### d1. [rawan] P1 tidak didukung. Berarti kerangka teoretis Anda salah?

*Penanya mungkin:* dosen penguji atau pembimbing

**Jawaban:**
Ya, Pak/Bu, poin itu valid, dugaan P1 memang tidak didukung data, dan itu saya laporkan apa adanya. Korelasinya sama-sama kuat, ρ = 0,558 pada proyek satu situs dan 0,591 pada lintas situs, selisihnya −0,032 dengan *p* = 0,8528. Tetapi, menurut pendapat saya, ini justru temuan yang berguna: median rasio lintas situs lebih tinggi di keempat kelas ukuran estimasi, jadi tambahan *effort*-nya relatif merata dan urutan proyeknya tetap terjaga, sedangkan Spearman hanya menilai urutan. Artinya masalahnya ada di besar estimasi, bukan di urutannya, dan itu sebabnya P2 Didukung sementara P1 tidak. Saya juga membacanya hati-hati karena arah per tim terbelah, empat dari sembilan tim, dan hasil tidak signifikan belum membuktikan tidak ada beda, mengacu pada Wasserstein dan Lazar 2016.

*Tunjuk:* Slide 15 (Korelasi Sama Kuat), Slide 27 (Lampiran A · Korelasi per Tim) · Subbab 4.3 Hasil Analisis Korelasi (hal. 47); 4.5 Konsistensi per Kelas Ukuran (hal. 50); 4.13 Pembahasan (hal. 65)
*Dasar:* Bab 4 Subbab Hasil Analisis Korelasi, Tabel Median Rasio per Kelas Ukuran Estimasi, Pembahasan paragraf P1 · *Arah:* tidak searah · *Yakin:* tinggi

*Awas:* jangan bilang "korelasi kedua kelompok sama" atau "terbukti tidak ada beda"; bilang "tidak lebih rendah" dan "tidak didukung".

### d2. [rawan] Jangan-jangan bukan proyek lintas situs yang melampaui estimasi, tapi estimasi proyek satu situs yang sengaja dilebihkan?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, Pak/Bu, sebetulnya itu tepat sekali, dan bacaan itu juga saya bahas di Pembahasan sebagai bacaan kedua atas selisih P2. Keempat narasumber memang menyebut estimasi yang dilebihkan sebagai penyangga, dan N2 bilang estimasi proyek besar satu situs dilebihkan untuk mengamankan tenaga kerja (N2, K5). Tetapi N3 sebagai *Tech Lead* juga menyebut penyangga diberikan pada proyek yang melibatkan tim lain (N3, K7), jadi penyangga tidak hanya ada di satu kelompok. Data PMP/Jira tidak memuat besar penyangga per proyek, sehingga dua bacaan itu memang tidak bisa dipisahkan. Karena itu P2 saya nyatakan Didukung sebagai keterkaitan, sedangkan seberapa besar bagian selisih yang berasal dari *effort* tambahan belum bisa dipastikan.

*Tunjuk:* Slide 16 (Realisasi Lintas Situs di Atas Estimasi), Slide 20 (Temuan Wawancara) · Subbab 4.13 Pembahasan (hal. 65); 4.11.1 Konfirmasi Temuan Kuantitatif (hal. 58)
*Dasar:* Bab 4 Pembahasan paragraf "Selisih pada P2 dapat dibaca dengan dua cara", Tabel Keterangan Narasumber di Luar Topik Panduan · *Arah:* searah · *Yakin:* tinggi

*Awas:* jangan membela bacaan pertama seolah pasti benar; kekuatan jawabannya justru karena sudah mengakui ini di naskah.

### d3. [rawan] Bisa disimpulkan lintas situs membuat proyek meleset? Bukankah itu sebenarnya efek jumlah orang atau ukuran proyek?

*Penanya mungkin:* dosen penguji atau rekan mahasiswa

**Jawaban:**
Betul, Pak/Bu, itu perlu diperhatikan, dan dari awal studi ini hanya menyatakan keterkaitan, bukan sebab-akibat. Ukuran saya uji sebagai penjelasan pesaing: bila kelas ukuran estimasi disamakan, selisih tersisa hampir tidak berubah, dari 0,262 jadi 0,265, jadi ukuran tidak menjelaskan selisihnya. Jumlah orang memang menjelaskan sebagian: bila jumlah orang disamakan, selisih tersisa turun ke 0,162, searah dengan Herbsleb dkk. 2001. Tetapi bila tim, jumlah orang, dan ukuran disamakan sekaligus, masih ada selisih 0,143 yang signifikan dengan *p* = 0,0001. Sisa itu searah dengan beban komunikasi antarsitus, tetapi beban komunikasi tidak saya ukur per proyek, jadi mekanismenya tetap berstatus kandidat.

*Tunjuk:* Slide 17 (Selisih Melebar Seiring Jumlah Orang) · Subbab 4.5 Kelas Ukuran (hal. 50); 4.6 Kelas Jumlah Orang (hal. 51); 4.13 Pembahasan (hal. 65); 5.2 Saran (hal. 71)
*Dasar:* Bab 4 Tabel Uji Ulang P2 per Kelas Ukuran dan per Kelas Jumlah *Assignee*, Pembahasan; Bab 5 Saran 5 · *Arah:* searah · *Yakin:* tinggi

*Awas:* jangan pakai kata "menyebabkan", "memengaruhi", atau "dampak"; pakai "berkaitan dengan".

---

## (e) Wawancara

### e1. Empat narasumber itu cukup? Dan N1 sudah jadi narasumber identifikasi masalah, apa tidak bias?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, Pak/Bu, poin itu valid, empat memang sedikit, dan N1 punya peran ganda. Tetapi, menurut pendapat saya, rancangannya sekuensial eksplanatori, jadi analisis kuantitatif pada 1.398 proyek adalah studi utama, dan wawancara hanya pendukung untuk menilai apakah temuan cocok dengan praktik. Narasumber dipilih secara purposif berdasarkan peran, mengikuti Runeson dan Höst 2009: *Project Manager*, *Product Manager*, *Tech Lead*, dan *Engineering Manager*, dari tiga situs. Soal N1, saya pasang syarat bahwa temuan baru dihitung terkonfirmasi bila didukung sedikitnya satu dari N2, N3, atau N4, dan sebelum K1 narasumber diberi tahu bahwa temuannya bisa keliru. Hasilnya juga tidak semua mengiyakan: K1 tidak terkonfirmasi dan K6 dibantah N4 untuk timnya, jadi statusnya saya baca sebagai dukungan narasumber, bukan pengujian.

*Tunjuk:* Slide 19 (Wawancara Konfirmasi) · Subbab 3.4.3 Wawancara (hal. 37); 3.5.6 Analisis Wawancara (hal. 41); 4.11.1 Konfirmasi Temuan Kuantitatif (hal. 58)
*Dasar:* Bab 3 Subbab Wawancara, Tabel Narasumber, Subbab Analisis Wawancara; Bab 4 Tabel Status Konfirmasi Temuan; DECISIONS §1 dan §6 · *Arah:* tidak searah · *Yakin:* tinggi

*Awas:* jangan bilang wawancara "mengonfirmasi jawaban PP1" atau "membuktikan"; tahapnya bernama wawancara konfirmasi, tapi fungsinya pendukung.

### e2. Uji keterbacaan panduan cuma dua pembaca. Contoh Karya Akhir lain pakai lima. Apa itu cukup?

*Penanya mungkin:* dosen penguji atau rekan mahasiswa

**Jawaban:**
Ya, Pak/Bu, betul, jumlah pembacanya memang lebih sedikit dari beberapa Karya Akhir sebelumnya. Tetapi, menurut pendapat saya, instrumennya adalah panduan wawancara tujuh pertanyaan yang ditanyakan langsung oleh peneliti, bukan kuesioner yang disebar dan diisi sendiri, jadi kalau ada yang kurang jelas masih bisa dijelaskan saat wawancara. Dua pembacanya juga saya pilih saling melengkapi: UK-1 akademisi yang juga lebih dari sepuluh tahun di perusahaan multinasional, dan UK-2 *Lead Project Manager* di XYZ yang paham istilah PMP dan OKR, tapi bukan narasumber. Keduanya menilai ketujuh butir jelas, tanpa kata yang ditandai dan tanpa usulan perubahan. Yang diuji juga versi bahasa Inggris, yaitu versi yang diperlihatkan ke keempat narasumber.

*Tunjuk:* Slide 19 (Wawancara Konfirmasi) · Subbab 3.2.7 Penyusunan dan Uji Keterbacaan Panduan (hal. 32); 4.10 Hasil Uji Keterbacaan (hal. 58)
*Dasar:* Bab 3 Tabel Pembaca Uji Keterbacaan; Bab 4 Subbab Hasil Uji Keterbacaan Panduan Wawancara; Lampiran 3; DECISIONS §3 tahap 7 · *Arah:* tidak searah · *Yakin:* sedang

*Awas:* alasan "panduan tujuh pertanyaan, bukan kuesioner" tercatat di DECISIONS, belum tentu tertulis eksplisit di Bab 3; ucapkan sebagai alasan pribadi.

---

## (f) Rekomendasi dan implikasi

### f1. Kalau median rasio lintas situs 1,237, kenapa tidak langsung direkomendasikan tambahan sekitar 20% untuk proyek lintas situs? Atau ganti metode estimasi, misalnya pakai LLM?

*Penanya mungkin:* rekan mahasiswa atau praktisi

**Jawaban:**
Ya, Mas/Mbak, ide itu masuk akal dan paling gampang dijalankan. Tetapi, menurut pendapat saya, persentase tetap belum bisa direkomendasikan karena temuannya keterkaitan, bukan sebab-akibat, dan sebagian selisihnya berjalan lewat jumlah orang. Ganti metode, termasuk LLM, juga tidak saya usulkan karena P1 tidak didukung: korelasinya sama-sama kuat, jadi urutan estimasinya sudah benar, yang meleset hanya besarnya. Karena itu rekomendasinya berupa umpan balik estimasi–realisasi per proyek, mengacu pada prinsip Jørgensen 2004 bahwa akurasi membaik bila umpan balik menjelaskan faktor yang berkaitan dengan *effort*. Di lapangan juga, N3 bilang *Tech Lead* sudah memberi penyangga untuk proyek yang melibatkan tim lain berdasarkan penilaiannya sendiri (N3, K7), jadi yang kurang adalah dasar data untuk penilaian itu.

*Tunjuk:* Slide 22 (Rekomendasi Perbaikan) · Subbab 4.9 Rancangan Rekomendasi (hal. 55); 4.13 Pembahasan (hal. 65)
*Dasar:* Bab 4 Subbab Rancangan Rekomendasi ("Dua hal tidak direkomendasikan"), Subbab Konfirmasi Rancangan, Pembahasan paragraf terakhir · *Arah:* tidak searah · *Yakin:* tinggi

*Awas:* jangan menyebut angka persentase penyangga apa pun sebagai saran.

### f2. [rawan] R4 dihapus dan R3 dipersempit. Rekomendasinya jadi lemah? Dan sudah terbukti efektif?

*Penanya mungkin:* dosen penguji atau pembimbing

**Jawaban:**
Ya, Pak/Bu, betul, rekomendasi akhir memang lebih sempit dari rancangannya, dan itu memang tujuan wawancara konfirmasi. R4 saya hapus karena temuan dasarnya, K1 soal realisasi yang tidak diubah, tidak terkonfirmasi, dan R3 saya persempit karena N4 menilai pencatatan untuk setiap proyek terlalu berat (N4, K7). Tetapi, menurut pendapat saya, inti rekomendasinya justru menguat: R1 dan R2 disetujui N2 dan N4, dengan penyesuaian dari N1 supaya dibahas di rapat tersendiri sebelum *OKR Alignment*, dan prasyarat dari N4 supaya *Epic* antartim ditautkan. Soal efektivitas, saya akui terang di Pembahasan bahwa rekomendasi ini belum diterapkan, jadi kaitannya dengan akurasi estimasi belum diketahui. Karena itu saran untuk XYZ adalah mulai dari R1 dan R2 dulu.

*Tunjuk:* Slide 22 (Rekomendasi Perbaikan) · Subbab 4.11.2 Konfirmasi Rancangan Rekomendasi (hal. 62); 4.12 Rekomendasi Akhir (hal. 63); 5.2 Saran (hal. 71)
*Dasar:* Bab 4 Subbab Konfirmasi Rancangan Rekomendasi, Subbab Rekomendasi Akhir, Pembahasan; Bab 5 Saran bagi XYZ · *Arah:* tidak searah · *Yakin:* tinggi

*Awas:* bila ditanya kenapa R3 dan R4 tidak diterima: saat wawancara keduanya dijelaskan berbeda dari rumusannya (R3 sebagai penyangga, R4 sebagai *Epic* baru) dan R4 tidak dibahas dengan N4. Akui ini sebagai keterbatasan yang sudah ditulis di Bab 4.

---

## (g) Keterbatasan

### g1. Datanya satu perusahaan, dan hampir semua proyek melibatkan Tiongkok. Jangan-jangan ini efek Tiongkok, bukan efek lintas situs?

*Penanya mungkin:* dosen penguji

**Jawaban:**
Ya, Pak/Bu, poin itu valid sekali, dan itu keterbatasan keempat di Bab 5. Memang, 922 dari 953 proyek satu situs dikerjakan di Tiongkok, dan hanya tiga dari 445 proyek lintas situs yang tidak melibatkan Tiongkok, jadi hasilnya terutama menggambarkan proyek yang melibatkan situs Tiongkok. Karena perbandingannya dilakukan di dalam tim yang sama, dengan 13 tim yang punya kedua jenis proyek, yang dibandingkan pada dasarnya proyek yang hanya di Tiongkok dengan proyek Tiongkok plus situs lain di tim yang sama, bukan Tiongkok dengan negara lain. Ini studi kasus, jadi saya tidak mengklaim hasilnya berlaku umum untuk semua tim lintas situs. Sarannya, analisis ini diulang di perusahaan lain dengan kombinasi situs yang berbeda.

*Tunjuk:* Slide 14 (Sampel), Slide 25 (Saran) · Subbab 4.2 Deskripsi Sampel (hal. 45); 5.2 Saran (hal. 71)
*Dasar:* Bab 4 Tabel Jumlah Proyek menurut Situs *Assignee*, Subbab Deskripsi Sampel; Bab 5 Saran 4 · *Arah:* searah · *Yakin:* sedang (kalimat "pada dasarnya Tiongkok-saja lawan Tiongkok plus" adalah inferensi dari Tabel 4.x, tidak tertulis di naskah)

*Awas:* jangan bilang "hasilnya berlaku untuk pengembangan perangkat lunak global"; istilahnya lintas situs, dan cakupannya satu perusahaan.
