# Bab 1 — Pendahuluan (draf kerja berbahasa Indonesia)

*Keterkaitan Komposisi Tim Lintas Situs dengan Korelasi dan Konsistensi Estimasi* Effort *di Sebuah Perusahaan Dompet Digital*

> Draf kerja untuk penulis. Draf ini mengikuti butir yang disepakati dalam sesi tinjauan: satu akar masalah, peta pikiran analisis akar masalah yang cabang pertamanya berasal dari Pasuksmit dkk. (2024), simpul masalah bernada negatif, pemeriksaan 5 Whys, serta istilah *deviasi* dan *meleset*. Subbab 1.1 tidak mengikuti pembuka naskah saat ini yang mendahulukan literatur. Alurnya mendahulukan kasus: gejala → asal rencana → teka-teki dua pembacaan → faktor kandidat → yang sudah dan yang belum diketahui → yang dilakukan penelitian ini. Label tebal di awal paragraf menandai langkah-langkah tersebut untuk keperluan tinjauan saja dan dibuang di naskah. Teks ini diterjemahkan dari draf struktur dan argumen berbahasa Inggris. Butir bertanda **[TODO]** memerlukan angka atau sumber yang harus dilengkapi penulis.

---

Bab ini menguraikan latar belakang, rumusan masalah, pertanyaan penelitian, tujuan, manfaat, ruang lingkup dan batasan, serta sistematika penulisan.

## 1.1 Latar Belakang

**Rencana yang tampak dapat diselesaikan.** Pada triwulan kedua 2025, tim-tim yang dikelola seorang *Project Manager* di XYZ, perusahaan dompet digital (nama samaran), hanya merilis sekitar separuh fitur yang direncanakan sesuai jadwal. Capaian itu berada di bawah target manajemen, yaitu lebih dari 80% (Lampiran 1, N1-17). Banyak proyek berprioritas tertinggi (P0) tidak selesai, "walaupun pada perencanaan sepertinya bisa" (N1-17). Pekerjaan yang belum selesai menjadi *carry-over* ke triwulan berikutnya dan menambah *backlog* (N1-18). Tim pun bekerja melebihi kapasitas yang dianggarkan untuk mengejar ketertinggalan (N1-19). Keterangan ini hanya mencakup tim seorang *Project Manager* pada satu triwulan sehingga baru menjadi tanda adanya masalah. Gambaran yang lebih luas diperoleh dari data PMP yang diuraikan di bawah ini.

**Asal rencana.** XYZ mengelola pekerjaan pengembangan dalam proyek OKR (*objectives and key results*) per triwulan. Sebelum triwulan dimulai, *Tech Lead* dan *QA Lead* mengestimasi setiap proyek OKR dalam orang-hari melalui penilaian ahli (Jørgensen, 2004). Estimasi itu kemudian dikunci dalam rapat *OKR Alignment*. Estimasi yang dikunci ini, yang selanjutnya disebut estimasi proyek OKR, menjadi dasar alokasi tenaga kerja pada triwulan tersebut. Perusahaan mengharapkan estimasi itu sesuai dengan kebutuhan proyek yang sebenarnya (N1-20). Revisi di tengah triwulan juga diharapkan tidak diperlukan (N1-21). Dokumen proses memuat dua estimasi lanjutan, yaitu pada studi kelayakan dan pada penjadwalan tugas, tetapi hanya estimasi pertama yang dikunci untuk alokasi. Tim XYZ bekerja di Indonesia, Singapura, dan Tiongkok, dan pekerjaan satu proyek dapat terbagi di beberapa situs. Sebagai contoh, *back end* dikerjakan di Tiongkok dan *front end* dikerjakan di Indonesia (N1-09). Pekerjaan proyek dan *assignee* (orang yang ditugaskan) dicatat di Jira. PMP, sistem manajemen proyek internal yang dibangun di atas Jira, mencatat estimasi dan realisasi *effort* setiap proyek.

**Dua pembacaan atas rencana yang sama.** Akurasi rencana ini bergantung pada tingkat pembacaannya. Pada tingkat tim, rencana tampak hampir tepat. *Project Manager* melaporkan bahwa rata-rata penggunaan tenaga kerja melebihi rencana awal hingga di atas 6% (N1-19). Di PMP, total realisasi *effort* tujuh dari 12 tim yang memiliki sedikitnya 10 proyek berada dalam rentang 25% dari total estimasinya. Pada tingkat proyek, gambarannya berbalik. Dalam penelitian ini, *realisasi* suatu proyek adalah ruas *Actual Effort* di PMP, yaitu *effort* yang dijadwalkan pada *Epic* proyek tersebut. XYZ tidak memiliki *timesheet* sehingga ruas ini merupakan proksi *effort* yang terpakai. Keterbatasan ini diperiksa sebelum analisis dilakukan (Bab 3). *Deviasi* suatu proyek adalah realisasi relatif terhadap estimasinya. Deviasi positif berarti realisasi melebihi estimasi, atau estimasi terlalu rendah (*underestimation*). Deviasi negatif berarti realisasi berada di bawah estimasi, atau estimasi terlalu tinggi (*overestimation*). Sebuah proyek disebut *meleset* bila deviasinya 25% atau lebih ke arah mana pun. Pada tingkat itu, kesalahan estimasi mulai berpotensi menimbulkan masalah (Usman dkk., 2015). Di antara 1.398 proyek OKR yang selesai, berdata lengkap, dan memiliki sedikitnya dua *assignee* pada triwulan ketiga 2024 hingga triwulan kedua 2026,¹ tiga dari empat proyek meleset dari estimasinya. Proyek dengan realisasi di atas estimasi (43,1%) lebih banyak daripada proyek dengan realisasi di bawah estimasi (32,3%). **[TODO: hitung ulang pada 1.690 proyek selesai yang lolos S1–S3, atau pertahankan saringan ini; nyatakan pula proporsi proyek yang meleset pada tujuh tim di atas.]** Kelebihan dan kekurangan realisasi saling meniadakan dalam total tim. Karena XYZ memantau rata-rata tim (N1-19), proyek yang meleset tetap tidak terlihat. Temuan ini selaras dengan rencana yang tampak dapat diselesaikan pada saat perencanaan tetapi tidak terwujud. Akan tetapi, penelitian ini tidak menguji hubungan antara proyek yang meleset dan *release rate*.

¹ Proyek dengan satu *assignee* pasti berupa proyek satu situs sehingga tidak dapat menjadi dasar perbandingan antara proyek satu situs dan proyek lintas situs (Herbsleb dkk., 2001).

**Proyek mana yang meleset?** Data belum menunjukkan proyek mana yang meleset dan penyebabnya, karena estimasi belum pernah dibandingkan dengan realisasi pada tingkat proyek. Dalam konteks ini, satu faktor menonjol, yaitu komposisi tim lintas situs: sebuah proyek dikerjakan oleh orang dari dua situs atau lebih. Komposisi ini lazim dan mencakup 445 dari 1.398 proyek (31,8%) **[TODO: konfirmasi atau ganti dengan proporsi pada tingkat populasi]**. Hampir semua proyek tersebut melibatkan Tiongkok, situs yang juga menjadi tempat sebagian besar proyek satu situs. *Project Manager* tersebut berpengalaman sekitar lima tahun mengelola proyek lintas situs (N1-01, N1-03). Menurutnya, kebutuhan tenaga kerja sulit dihitung antara lain karena pekerjaan berlangsung lintas negara (N1-15). Ia juga mengingat sebuah proyek yang mundur beberapa hari karena kendala komunikasi (N1-08). Literatur menunjukkan arah yang sama. Pekerjaan lintas situs memerlukan waktu lebih lama dan melibatkan lebih banyak orang daripada pekerjaan satu situs yang setara (Herbsleb dkk., 2001). Tantangan koordinasinya berkaitan langsung dengan estimasi *effort* (Britto dkk., 2014). Lebih lanjut, beban komunikasi dalam tim terdistribusi merupakan salah satu penyebab estimasi tidak akurat dan perlu diperhitungkan dalam estimasi itu sendiri (Pasuksmit dkk., 2024).

**Yang sudah dan yang belum diketahui.** Estimasi dapat dibandingkan dengan realisasi melalui dua sifat, yaitu korelasi dan konsistensi, setelah proksi realisasi diperiksa (Tawosi dkk., 2022). Perbandingan semacam itu telah dilakukan pada data tingkat *issue* dari proyek sumber terbuka (Ahmed, 2026; Tawosi dkk., 2022). Selain itu, estimator ahli memerlukan umpan balik atas akurasinya agar estimasinya membaik (Jørgensen, 2004). Yang belum diketahui adalah keterkaitan komposisi tim lintas situs dengan deviasi yang teramati antara estimasi dan realisasi. Tinjauan literatur sistematis di Bab 2 tidak menemukan studi terbitan 2021–2026 yang mengukurnya. Bukti yang lebih lama pun terbatas. Herbsleb dkk. (2001) hanya mengukur durasi pekerjaan. Britto dkk. (2014) menemukan bahwa sebagian besar studi estimasi pada pengembangan perangkat lunak global tidak melaporkan akurasi. Usman dkk. (2018) mengamati estimasi terlalu rendah yang lebih besar pada pekerjaan lintas situs, tetapi temuan itu bertumpu pada enam dari 60 tugas dan tidak signifikan. Dengan demikian, kesenjangan praktik di XYZ dan kesenjangan dalam literatur merupakan kesenjangan yang sama.

**Yang dilakukan penelitian ini.** Penelitian ini mengkaji keterkaitan komposisi tim lintas situs dengan korelasi dan konsistensi estimasi proyek OKR di XYZ. Kajian dilakukan pada tingkat proyek, yaitu tingkat tempat estimasi dikunci. *Korelasi* menunjukkan apakah proyek yang diestimasi lebih besar memang terealisasi lebih besar. Sifat ini penting ketika estimasi dipakai untuk mengurutkan dan memprioritaskan pekerjaan. *Konsistensi* menunjukkan seberapa dekat realisasi dengan estimasinya dan ke arah mana realisasi menyimpang. Sifat ini penting ketika estimasi dipakai untuk mengalokasikan kapasitas. Keduanya diukur secara terpisah karena statistik akurasi yang berbeda menangkap aspek akurasi yang berbeda dan hasilnya dapat tidak sejalan (Kitchenham dkk., 2001). Temuan penelitian kemudian diolah menjadi umpan balik bagi *OKR Alignment*, tempat estimasi dibuat.

## 1.2 Rumusan Masalah

Masalah dirumuskan dari data PMP dan wawancara identifikasi masalah dengan seorang *Project Manager* (N1). Transkrip wawancara tersebut disajikan pada Lampiran 1. Perumusan dilakukan dalam tiga langkah: masalah inti (Subbab 1.2.1), akar masalah (Subbab 1.2.2), dan pernyataan masalah (Subbab 1.2.3).

### 1.2.1 Masalah Inti

Tabel 1.1 membandingkan harapan XYZ terhadap estimasinya dengan kenyataan yang ditunjukkan data dan wawancara.

**Tabel 1.1 Perumusan masalah**

| Harapan | Kenyataan | Masalah |
|---|---|---|
| Alokasi tenaga kerja yang dikunci pada perencanaan triwulan sesuai dengan kebutuhan proyek yang sebenarnya (N1-20), tanpa revisi di tengah triwulan (N1-21). | Tiga dari empat proyek OKR meleset dari estimasinya (data PMP), sedangkan pemantauan tingkat tim hanya menunjukkan rata-rata kelebihan di atas 6% (N1-19). Proyek P0 yang dinilai dapat diselesaikan pada perencanaan tidak selesai, dan *release rate* turun menjadi sekitar 50% dari target di atas 80% (N1-17). | Estimasi proyek OKR tidak akurat. |

### 1.2.2 Analisis Akar Masalah

Penyebab masalah inti dipetakan dengan peta pikiran atau *mind map* (Gambar 1.1). Cabang tingkat pertamanya mengikuti tema penyebab estimasi *effort* yang tidak akurat menurut Pasuksmit dkk. (2024). Setiap cabang di bawahnya adalah masalah yang teramati di XYZ, dirumuskan sebagai masalah, dan didukung bukti wawancara atau data. Empat dari lima tema dipakai, yaitu kualitas informasi, faktor tim, praktik estimasi, dan manajemen proyek. Tema kelima, pengaruh bisnis, mencakup tekanan untuk memenangkan tender dan tekanan tenggat. Wawancara tidak memuat bukti keduanya. Target *release rate* pun merupakan sasaran kinerja, bukan tekanan terhadap estimasi itu sendiri.

**Gambar 1.1 Analisis akar masalah** (peta pikiran; dihasilkan dari `karya-akhir/diagrams/analisis-akar-masalah.yaml`)

- **Masalah inti: Estimasi proyek OKR tidak akurat**
  - **Kualitas informasi** (Pasuksmit dkk., 2024)
    - Proyek belum matang saat masuk triwulan (N1-15)
    - Perubahan dokumen kebutuhan tidak selalu dikabarkan (N1-10)
  - **Faktor tim** (Pasuksmit dkk., 2024)
    - Pengetahuan hanya ada pada satu tim atau satu orang (N1-11)
    - Jarak antarsitus mengurangi kebersamaan tim (N1-13)
  - **Praktik estimasi** (Pasuksmit dkk., 2024)
    - Angka yang dikunci saat perencanaan terlalu optimistis (N1-22)
      - Proyek yang meleset tidak terlihat (data PMP)
        - Pemantauan hanya memakai rata-rata penggunaan tenaga kerja tim (N1-19)
  - **Manajemen proyek** (Pasuksmit dkk., 2024)
    - Kebutuhan tenaga kerja proyek lintas situs sulit dihitung (N1-15)
      - Pekerjaan satu proyek terpecah di beberapa situs (N1-09)
        - Komunikasi antarsitus terkendala sehingga proyek mundur beberapa hari (N1-08)
          - Diskusi teknis didominasi bahasa Mandarin sehingga sebagian konteks tidak tertangkap (N1-06)
      - Beban koordinasi lintas situs tidak diperhitungkan saat estimasi dikunci
        - **Akar masalah:** Deviasi realisasi terhadap estimasi pada proyek lintas situs tidak pernah diukur

Cabang pertama, kualitas informasi, mencakup estimasi yang dibuat dari informasi yang belum jelas atau belum stabil. Proyek sering belum matang saat masuk triwulan (N1-15). Perubahan dokumen kebutuhan juga tidak selalu dikabarkan kepada semua pihak yang terlibat (N1-10). Keduanya sesuai dengan informasi yang tidak jelas dan tidak stabil menurut Pasuksmit dkk. (2024).

Cabang kedua, faktor tim, mencakup terbatasnya berbagi pengetahuan dan rendahnya kebersamaan tim. Sebagian pengetahuan hanya ada pada satu tim atau satu orang (N1-11). *Project Manager* juga mengamati bahwa jarak mengurangi kebersamaan dan empati antarsitus (N1-13).

Cabang ketiga, praktik estimasi, mencakup cara estimasi dibuat dan ditinjau. Angka yang dikunci saat perencanaan optimistis (N1-22). Optimisme itu bertahan karena proyek yang meleset tidak terlihat. Pemantauan hanya memakai rata-rata penggunaan tenaga kerja tim (N1-19). Dalam rata-rata itu, proyek-proyek yang meleset saling meniadakan (data PMP). Akurasi penilaian ahli tidak meningkat seiring pengalaman kecuali estimator menerima umpan balik atas akurasinya (Jørgensen, 2004).

Cabang keempat, manajemen proyek, memuat akar masalah. Pasuksmit dkk. (2024) menyebut beban komunikasi dalam tim terdistribusi sebagai salah satu penyebab estimasi tidak akurat. Menurut mereka, tambahan beban komunikasi ini perlu diperhitungkan dalam estimasi. Di XYZ, kebutuhan tenaga kerja proyek lintas situs sulit dihitung (N1-15). Pekerjaan satu proyek terpecah di beberapa situs (N1-09). Kendala komunikasi pernah membuat sebuah proyek mundur beberapa hari (N1-08). Diskusi teknis yang didominasi bahasa Mandarin membuat sebagian konteks tidak tertangkap (N1-06). Perbedaan zona waktu juga disebut, tetapi dinilai tidak signifikan (N1-07).

Beban koordinasi ini tidak diperhitungkan saat estimasi dikunci. Beban itu memang belum dapat diperhitungkan karena deviasi realisasi terhadap estimasi pada proyek lintas situs tidak pernah diukur. Inilah akar masalah yang ditangani penelitian ini. Akar masalah ini diperkuat oleh masalah pemantauan pada cabang ketiga. Karena hanya rata-rata tim yang dipantau (N1-19), deviasi khusus proyek lintas situs tidak pernah muncul ke permukaan.

Penyebab lain pada Gambar 1.1 turut menimbulkan masalah inti, tetapi berada di luar lingkup penelitian ini. Penyebab tersebut menyangkut kematangan kebutuhan, komunikasi kebutuhan, dan pengetahuan tim, sedangkan penelitian ini menyoroti cara *effort* diperhitungkan dalam estimasi. Akar masalah dipilih karena tiga alasan. Pertama, akar masalah didukung bukti wawancara dan data (N1-15, N1-19, data PMP). Kedua, akar masalah dapat diukur dengan data PMP/Jira yang sudah dimiliki perusahaan. Ketiga, akar masalah dapat ditindaklanjuti pada *OKR Alignment*, tempat estimasi dikunci.

Analisis 5 Whys dipakai untuk memeriksa bahwa akar masalah tidak bergantung pada cara peta pikiran digambar. Analisis ini ditelusuri dari masalah inti melalui satu jalur sebab-akibat (Tabel 1.2).

**Tabel 1.2 Analisis 5 Whys**

| Tingkat | Mengapa? | Jawaban | Bukti |
|---|---|---|---|
| 1 | Mengapa estimasi proyek OKR tidak akurat? | Kebutuhan tenaga kerja proyek sulit dihitung saat perencanaan, terutama bila pekerjaan berlangsung lintas situs. | N1-15 |
| 2 | Mengapa kebutuhan itu sulit dihitung pada proyek lintas situs? | Pekerjaan satu proyek terpecah di beberapa situs, dan komunikasi antarsitus terkendala sampai proyek mundur. | N1-09, N1-06, N1-08 |
| 3 | Mengapa pekerjaan tambahan ini tidak tercakup dalam estimasi? | Beban koordinasi lintas situs tidak diperhitungkan saat estimasi dikunci, dan angka yang dikunci optimistis. | N1-22; Pasuksmit dkk. (2024) |
| 4 | Mengapa beban itu tidak diperhitungkan? | Besarnya tidak pernah terlihat karena pemantauan hanya memakai rata-rata penggunaan tenaga kerja tim. | N1-19 |
| 5 | Mengapa rata-rata tim tidak memperlihatkannya? | Deviasi tidak pernah diukur per proyek dan dipisahkan menurut komposisi tim sehingga kelebihan dan kekurangan realisasi saling meniadakan saat dijumlahkan per tim. | data PMP |

Jalur 5 Whys sampai pada akar masalah yang sama dengan peta pikiran: deviasi realisasi terhadap estimasi pada proyek lintas situs tidak pernah diukur. Analisis berhenti pada tingkat kelima karena akar masalah didukung bukti, berada dalam kendali perusahaan, dan penanganannya mencegah masalah berulang. Pertanyaan lanjutan, yaitu mengapa deviasi tidak pernah diukur, mengarah pada tidak adanya langkah evaluasi dalam proses OKR secara umum. Penyebab itu lebih luas daripada tema lintas situs penelitian ini dan memerlukan bukti dokumen yang tidak dipakai di sini.

### 1.2.3 Pernyataan Masalah

Estimasi proyek OKR di XYZ tidak akurat, dan deviasi realisasi terhadap estimasi pada proyek lintas situs tidak pernah diukur. Akibatnya, beban koordinasi pekerjaan lintas situs tidak dapat diperhitungkan saat estimasi dikunci pada *OKR Alignment*. Proyek yang kemudian meleset pun tetap tersembunyi dalam rata-rata tingkat tim.

## 1.3 Pertanyaan Penelitian

Pertanyaan penelitian (PP) dirumuskan sebagai berikut.

1. Bagaimana keterkaitan komposisi tim lintas situs dengan korelasi dan konsistensi estimasi proyek OKR di perusahaan XYZ?
2. Rekomendasi apa yang dapat diberikan untuk memperbaiki *effort estimation* di perusahaan XYZ berdasarkan keterkaitan tersebut?

PP1 mengukur akar masalah yang diidentifikasi pada Subbab 1.2.2. PP2 menindaklanjuti PP1 dengan mengolah temuannya menjadi rekomendasi untuk saat estimasi dikunci. Narasumber mengharapkan alat prediksi yang canggih, termasuk penggunaan kecerdasan buatan (AI) di PMP (Lampiran 1, di sekitar N1-21). PP2 sengaja dirumuskan berdasarkan hal yang didukung temuan PP1 tanpa terikat pada alat tertentu.

## 1.4 Tujuan Penelitian

Tujuan penelitian ini adalah sebagai berikut.

1. Menganalisis keterkaitan komposisi tim lintas situs dengan korelasi dan konsistensi estimasi proyek OKR berdasarkan data historis PMP/Jira.
2. Merumuskan rekomendasi perbaikan praktik *effort estimation* pada *OKR Alignment*, saat estimasi dibuat dan dikunci, berdasarkan temuan tujuan pertama dan hasil wawancara.

## 1.5 Manfaat Penelitian

**Manfaat teoretis.** Penelitian ini memberikan bukti dari industri pada tingkat proyek tentang keterkaitan komposisi tim lintas situs dengan korelasi dan konsistensi estimasi *effort*. Studi terkini yang membandingkan estimasi dengan realisasi bekerja pada tingkat *issue* di proyek sumber terbuka dan tidak mengkaji komposisi situs (Ahmed, 2026; Tawosi dkk., 2022).

**Manfaat praktis.** Penelitian ini menghasilkan rekomendasi praktik *effort estimation* pada *OKR Alignment* berupa umpan balik per proyek atas estimasi dan realisasi. Pengguna yang dituju adalah *Tech Lead* dan *QA Lead* yang membuat dan mengunci estimasi, serta *Project Manager* yang mengalokasikan tenaga kerja berdasarkan estimasi tersebut.

## 1.6 Ruang Lingkup Penelitian

Ruang lingkup dan batasan penelitian ini adalah sebagai berikut.

1. Objek penelitian adalah proyek OKR di XYZ, satu perusahaan, pada triwulan ketiga 2024 hingga triwulan kedua 2026.
2. Estimasi yang dianalisis hanya estimasi yang dikunci pada *OKR Alignment*. Estimasi lanjutan pada studi kelayakan dan penjadwalan tugas tidak dianalisis.
3. Estimasi dan realisasi hanya mencakup peran pengembang dan penguji. Peran produk dan bisnis dikecualikan karena tidak tercatat dalam realisasi.
4. Realisasi adalah ruas *Actual Effort* di PMP, yaitu proksi *effort* yang terpakai, karena perusahaan tidak memiliki *timesheet*.
5. Proyek yang dianalisis hanya proyek selesai yang berdata lengkap dan memiliki sedikitnya dua *assignee*.
6. Situs setiap orang adalah situs keanggotaan timnya saat ini sehingga perpindahan antarsitus selama periode penelitian tidak teramati. Sebagian besar proyek melibatkan tim di Tiongkok. Oleh karena itu, perbandingan terutama mencerminkan proyek yang hanya dikerjakan di Tiongkok dan proyek yang juga melibatkan situs lain.
7. Hasil penelitian menggambarkan keterkaitan, bukan hubungan sebab-akibat.
8. Masalah diidentifikasi dari satu wawancara yang semula berfokus pada pengembangan perangkat lunak global. Oleh karena itu, bukti tentang pekerjaan lintas situs lebih kaya daripada bukti tentang penyebab lain. Data PMP dipakai untuk menguatkan wawancara bila memungkinkan.

## 1.7 Sistematika Penulisan

Laporan ini terdiri atas lima bab.

1. Bab 1, Pendahuluan, menyajikan latar belakang, rumusan masalah, pertanyaan penelitian, tujuan, manfaat, serta ruang lingkup dan batasan.
2. Bab 2, Studi Literatur, menyajikan teori terkait, tinjauan literatur sistematis, penelitian terdahulu, dan kerangka teoretis.
3. Bab 3, Metodologi Penelitian, menyajikan desain penelitian, tahapan penelitian, serta metode pengumpulan dan analisis data.
4. Bab 4, Hasil dan Pembahasan, menyajikan hasil analisis dan pembahasannya.
5. Bab 5, Kesimpulan dan Saran, menjawab pertanyaan penelitian dan memberikan saran.

---

## Catatan untuk penulis (bukan bagian bab)

1. **Angka di Bab 1 berasal dari sampel analisis.** Angka 1.398 proyek, pembagian 43,1%/32,3%, dan 445 proyek lintas situs berasal dari sampel setelah S1–S5. Ini masih bisa diterima untuk angka deskriptif, tetapi penguji bisa bertanya mengapa Bab 1 memakai saringan yang baru didefinisikan di Bab 3. Pertanyaan itu terhindar bila angka dihitung ulang pada 1.690 proyek yang lolos S1–S3.
2. **"Tidak pernah diukur" sekarang menjadi akar masalah.** Buktinya adalah N1-19 dan pola agregasi di PMP. Bila dokumen proses OKR tidak memuat langkah yang membandingkan estimasi dengan realisasi, kutip juga dokumen itu; itulah dukungan independen yang paling kuat.
3. **Tidak ada hasil Bab 4 di sini.** Draf ini sengaja tidak memuat temuan P1/P2, hasil estimasi ulang *Epic*, dan analisis jumlah *assignee*, supaya perumusan masalah tidak bergantung pada hasil.
4. **Kedalaman Gambar 1.1.** Peta pikiran punya sampai lima tingkat di bawah cabang manajemen proyek. `build_diagrams.py` saat ini mendukung empat tingkat (akar, cabang, kelompok, daun). Pilihannya: perluas generator, atau gabungkan "komunikasi terkendala" dan "bahasa Mandarin" menjadi satu daun.
5. **Istilah yang perlu didaftarkan di `consistency.yaml`:** deviasi (*deviation*), meleset (*missed*, ≥25%), estimasi terlalu rendah/tinggi (*underestimation*/*overestimation*; istilah Inggris miring hanya pada kemunculan pertama).
6. **Yang dibuang dari Bab 1 saat ini:** pembuka panjang tentang penilaian ahli, akibat pada moral dan *turnover* (N1-14, N1-16), tiga baris Tabel 1.1 yang isinya sama, simpul netral ("pekerjaan dibagi lintas situs", "estimasi berupa penilaian ahli"), dan butir wawancara di ruang lingkup.
7. **Mengapa latar belakang mendahulukan kasus.** Bab 1 saat ini dibuka dengan literatur umum tentang estimasi *effort* dan penilaian ahli, baru kemudian sampai ke kasus. Draf ini dibuka dengan gejala di XYZ dan membangun teka-teki (rata-rata tim menunjukkan rencana hampir tepat; data tingkat proyek menunjukkan tiga dari empat proyek meleset) sebelum literatur masuk. Literatur lalu masuk di tempat ia berguna: untuk membenarkan faktor kandidat dan menyatakan kesenjangan pengetahuan. Penilaian ahli tetap punya satu sitasi di paragraf tentang cara rencana dibuat; rinciannya tetap di Bab 2. Periksa terhadap `gaya-ka-mti`: bila pola MTI mewajibkan paragraf pembuka yang umum, tambahkan satu atau dua kalimat sebelum "Rencana yang tampak dapat diselesaikan", jangan lebih.
8. **Pembatas klaim yang sengaja dipertahankan.** Bukti *release rate* hanya dari tim seorang PM pada satu triwulan, dan penelitian ini tidak menguji apakah proyek yang meleset menyebabkan *release rate* rendah. Latar belakang menyatakannya dalam dua kalimat pendek. Bila keduanya dibuang, masalahnya menjadi dilebih-lebihkan.
9. **Penerjemahan.** Teks naskah berbahasa Indonesia sebaiknya dihasilkan dari draf ini lewat `penulis-naskah` (dengan `naskah-id` dan `gaya-ka-mti`). Gambar 1.1 dan Subbab 1.2 harus diubah bersamaan supaya Gate 2 lolos.
