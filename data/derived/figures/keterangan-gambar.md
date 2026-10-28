# Keterangan gambar analisis deskriptif (bahan Bab 4)

Teks berikut sama dengan isi `teks-gambar.json` (kunci `caption` dan `keterangan`). Tanda `*…*` menandai istilah asing yang dicetak miring (`\f{}` di LaTeX). Angka mengikuti format Indonesia dan tidak boleh diubah.

Pilihan istilah yang dipakai konsisten di semua gambar:

- "satu situs" dan "lintas situs"; "*effort* tambahan"; satuan "orang-hari";
- "triwulan" (label sumbu `TW3 2024` dan seterusnya), bukan "kuartal";
- interval kepercayaan 95% disingkat "IK 95%"; selisih rerata terstandar disingkat "SMD"; kepanjangan keduanya ditulis pada kemunculan pertama di Bab 4;
- situs ditulis Tiongkok, Singapura, dan Indonesia; gabungan enam tim kecil diberi kode KECIL;
- pada gambar hasil model (Gambar 9–10): "efek marginal rata-rata (*average marginal effect*, AME)" pada kemunculan pertama, lalu "AME"; "poin persentase"; "model dua-bagian" dengan bagian "kemunculan" dan "besaran"; label spesifikasi pendek berawalan S1–S5; "galat baku terkelompok per tim"; "efek tetap tim dan triwulan";
- pada gambar uji ketahanan (Gambar 11–12): "uji ketahanan"; "*leave-one-team-out*" dengan padanan "mengeluarkan satu tim setiap kali" pada kemunculan pertama; "spesifikasi utama S4"; "sampel alternatif"; "penanganan jumlah *assignee*"; "jumlah *assignee* dalam kelompok" untuk *bands*; "ambang kemunculan *effort* tambahan" untuk *outcome threshold*; "proyek yang sudah diserahkan" untuk *delivered*; "pencocokan nama berkeyakinan rendah" untuk *low-confidence name matches*.

Gambar hasil olahan sendiri tidak diberi baris sumber, mengikuti contoh Karya Akhir dan Bab 1–3.

## Gambar 1: Alur Seleksi Sampel Proyek OKR

- Berkas: `05-inclusion-flow.png`
- Kunci JSON: `fig1_inclusion_flow`
- Judul gambar: Alur Seleksi Sampel Proyek OKR

Gambar ini menunjukkan jumlah proyek OKR yang tersisa setelah setiap kriteria inklusi diterapkan secara berurutan, dari 7.462 proyek pada data awal hingga 1.536 proyek (20,6%) pada sampel akhir yang mencakup 17 tim dan delapan triwulan. Pengurangan terbesar terjadi pada kriteria status I4 (pengembangan dan QA selesai), yang mengeluarkan 5.212 proyek yang belum dimulai, dibatalkan, masih dalam desain awal, atau masih dalam pengembangan. Kriteria lainnya masing-masing mengurangi sampel dalam jumlah yang jauh lebih kecil.

## Gambar 2: Distribusi Rasio Realisasi terhadap Estimasi OKR

- Berkas: `05-ratio-distribution.png`
- Kunci JSON: `fig2_ratio_distribution`
- Judul gambar: Distribusi Rasio Realisasi terhadap Estimasi OKR

Histogram ini memperlihatkan sebaran rasio realisasi *effort* terhadap estimasi OKR pada 1.536 proyek dalam skala logaritmik; garis vertikal pada 1× menandai realisasi yang sama dengan estimasi. Realisasi melebihi estimasi pada 44% proyek (673 proyek), berada di bawah estimasi pada 52% proyek, dan tepat sama pada 4,3% proyek, dengan median rasio 0,93. Pada 673 proyek yang mengalami *effort* tambahan, besarannya bermedian 5,0 orang-hari (rentang antarkuartil 2,0–12,0 orang-hari) dan, secara relatif, bermedian 67% dari estimasi awal.

## Gambar 3: Kemunculan *Effort* Tambahan menurut Komposisi Situs

- Berkas: `05-extra-by-composition.png`
- Kunci JSON: `fig3_extra_by_composition`
- Judul gambar: Kemunculan *Effort* Tambahan menurut Komposisi Situs

Gambar ini membandingkan proporsi proyek yang mengalami *effort* tambahan menurut komposisi situs *assignee* beserta interval kepercayaan 95% (IK 95%); garis abu-abu menandai rerata sampel 43,8%, dan hanya kombinasi situs dengan n ≥ 20 yang ditampilkan. Proyek lintas situs mengalami *effort* tambahan pada 53,0% kasus (n = 383), sedangkan proyek satu situs pada 40,8% (n = 1.153); selisihnya +12,2 poin persentase (IK 95% +6,5 hingga +17,9; uji khi-kuadrat *p* < 0,001). Di antara proyek satu situs, proporsinya 41% pada Tiongkok (n = 1.103), 19% pada Singapura (n = 21), dan 38% pada Indonesia (n = 29); di antara proyek lintas situs, 47% pada Tiongkok+Singapura (n = 265), 65% pada Tiongkok+Indonesia (n = 79), dan 71% pada Tiongkok+Singapura+Indonesia (n = 38). Perbandingan ini belum disesuaikan dengan variabel kontrol apa pun sehingga belum dapat dibaca sebagai keterkaitan bersih komposisi situs dengan *effort* tambahan.

## Gambar 4: Distribusi Kumulatif Besaran *Effort* Tambahan

- Berkas: `05-extra-size-ecdf.png`
- Kunci JSON: `fig4_extra_size_ecdf`
- Judul gambar: Distribusi Kumulatif Besaran *Effort* Tambahan

Kurva distribusi kumulatif empiris ini menggambarkan besaran *effort* tambahan pada 673 proyek yang mengalaminya, dipisahkan antara proyek satu situs dan lintas situs pada skala logaritmik. Setiap titik pada kurva menyatakan proporsi proyek yang *effort* tambahannya tidak melebihi nilai pada sumbu mendatar. Median besaran adalah 6,0 orang-hari pada proyek lintas situs dan 5,0 orang-hari pada proyek satu situs, dan kedua kurva berdekatan di sebagian besar rentang nilai; uji Mann–Whitney tidak menunjukkan perbedaan yang signifikan (*p* = 0,2). Empat nilai di bawah 0,25 orang-hari berada di luar skala dan tidak digambar.

## Gambar 5: Keseimbangan Kovariat antara Proyek Lintas Situs dan Satu Situs

- Berkas: `05-covariate-balance.png`
- Kunci JSON: `fig5_covariate_balance`
- Judul gambar: Keseimbangan Kovariat antara Proyek Lintas Situs dan Satu Situs

Gambar ini menampilkan selisih rerata terstandar (*standardised mean difference*, SMD) setiap kovariat antara proyek lintas situs dan satu situs; nilai positif berarti rerata kovariat lebih tinggi pada proyek lintas situs, dan wilayah berarsir menandai |SMD| < 0,1, batas keseimbangan yang dipakai dalam penelitian ini. Kovariat yang berada di luar batas tersebut adalah ukuran tugas (+0,20), estimasi FE (+0,15), jumlah *assignee* (+0,14), jumlah *Epic* (−0,14), dan indeks triwulan (−0,12), sedangkan *assignee* di luar tim pemilik (+0,09), estimasi QA (+0,05), estimasi BE (+0,03), dan estimasi *native* (−0,03) berada di dalam wilayah seimbang. Kovariat dengan |SMD| > 0,1 perlu disesuaikan dalam model agar perbandingan kedua kelompok tidak tercampur dengan perbedaan karakteristik proyek.

## Gambar 6: Kemunculan *Effort* Tambahan menurut Jumlah *Assignee* dan Komposisi Situs

- Berkas: `05-extra-by-assignees.png`
- Kunci JSON: `fig6_extra_by_assignees`
- Judul gambar: Kemunculan *Effort* Tambahan menurut Jumlah *Assignee* dan Komposisi Situs

Gambar ini menunjukkan proporsi proyek dengan *effort* tambahan menurut jumlah *assignee* pada proyek, dipisahkan antara proyek satu situs dan lintas situs beserta IK 95%, untuk strata dengan n ≥ 10. Strata satu *assignee* hanya ada pada kelompok satu situs (9%) karena proyek lintas situs mensyaratkan sedikitnya dua *assignee*. Proporsi meningkat seiring bertambahnya jumlah *assignee* pada kedua kelompok: 31% berbanding 33% pada dua *assignee*, 48% berbanding 49% pada 3–4 *assignee*, 54% berbanding 63% pada 5–7 *assignee*, dan 66% berbanding 85% pada delapan *assignee* atau lebih (satu situs berbanding lintas situs). Perbandingan ini belum disesuaikan; selisih antara kedua kelompok hampir nol pada 2–4 *assignee* dan baru tampak pada tim yang lebih besar sehingga jumlah *assignee* perlu diperhitungkan sebelum keterkaitan komposisi situs ditafsirkan.

## Gambar 7: Proporsi Lintas Situs dan Kemunculan *Effort* Tambahan menurut Tim

- Berkas: `05-teams.png`
- Kunci JSON: `fig7_teams`
- Judul gambar: Proporsi Lintas Situs dan Kemunculan *Effort* Tambahan menurut Tim

Panel kiri menampilkan proporsi proyek lintas situs pada setiap kelompok efek tetap tim, dan panel kanan menampilkan proporsi proyek dengan *effort* tambahan beserta IK 95% pada kelompok yang sama; garis abu-abu menandai rerata sampel 43,8%. Sebelas kelompok tim ditampilkan, dengan enam tim kecil digabung menjadi satu kelompok KECIL. Pekerjaan lintas situs terpusat pada beberapa tim, yaitu T13 (84%), T15 (65%), T01 (35%), dan T18 (30%), sedangkan tim lainnya di bawah 12%; proporsi *effort* tambahan berkisar dari 29% (T15) hingga 58% (T01). Tim dengan proporsi lintas situs tinggi tidak selalu memiliki proporsi *effort* tambahan yang tinggi, misalnya T15 yang terendah dan T01 yang tertinggi sehingga perbedaan antartim perlu diserap oleh efek tetap tim dalam model.

## Gambar 8: Kemunculan *Effort* Tambahan menurut Triwulan

- Berkas: `05-quarters.png`
- Kunci JSON: `fig8_quarters`
- Judul gambar: Kemunculan *Effort* Tambahan menurut Triwulan

Gambar ini menampilkan proporsi proyek dengan *effort* tambahan per triwulan dari triwulan ketiga 2024 hingga triwulan kedua 2026 (delapan triwulan), dipisahkan antara proyek satu situs dan lintas situs. Proporsi pada proyek lintas situs berada di atas proyek satu situs pada tujuh dari delapan triwulan; satu-satunya pengecualian adalah triwulan ketiga 2024 (34% berbanding 37%), dan selisih terbesar terjadi pada triwulan ketiga 2025 (63% berbanding 47%). Selisih antara kedua kelompok tampak pada hampir semua periode pengamatan, bukan hanya pada satu triwulan tertentu.

## Gambar 9: Hasil Model Dua-Bagian menurut Spesifikasi

- Berkas: `06-model-effects.png`
- Kunci JSON: `fig9_model_effects`
- Judul gambar: Hasil Model Dua-Bagian menurut Spesifikasi

Panel kiri menampilkan efek marginal rata-rata (*average marginal effect*, AME) komposisi lintas situs terhadap probabilitas *effort* tambahan dari regresi logistik dalam poin persentase, dan panel kanan menampilkan selisih relatif besaran *effort* tambahan pada 673 proyek yang mengalaminya dari regresi linear pada skala logaritmik; keduanya disertai IK 95% dengan galat baku terkelompok per tim (17 tim) pada sampel utama 1.536 proyek. Kelima spesifikasi menambahkan variabel kontrol secara kumulatif: S2 ukuran tugas berupa ln(estimasi), S3 ln(jumlah *assignee*), S4 efek tetap tim dan triwulan, serta S5 keterlibatan *assignee* di luar tim pemilik dan ln(jumlah *Epic*); S4 adalah spesifikasi utama Bab 3 dan ditandai warna jingga. Pada bagian kemunculan, AME sebesar +12,2 poin persentase pada S1 (IK 95% +4,3 hingga +20,2; *p* = 0,003) dan +13,8 pada S2 (+6,2 hingga +21,4; *p* < 0,001) melemah menjadi +6,9 setelah jumlah *assignee* dimasukkan pada S3 (−2,9 hingga +16,7; *p* = 0,166), lalu +9,2 pada S4 (−0,4 hingga +18,8; *p* = 0,061) dan +9,0 pada S5 (−0,3 hingga +18,3; *p* = 0,057) sehingga keterkaitan ini tidak memenuhi kriteria konsistensi Bab 3, yaitu arah yang sama dan *p* < 0,05 pada S2–S4. Pada bagian besaran, selisih relatifnya +15% pada S1 (IK 95% −9% hingga +46%), +2% pada S2, +5% pada S3, +10% pada S4 (−13% hingga +41%; *p* = 0,40), dan +12% pada S5 tanpa satu pun yang signifikan; seluruh keterkaitan ini bersifat deskriptif dan bukan hubungan sebab-akibat.

## Gambar 10: Keterkaitan Kombinasi Situs dengan Kemunculan *Effort* Tambahan pada Spesifikasi S4

- Berkas: `06-site-combinations.png`
- Kunci JSON: `fig10_site_combinations`
- Judul gambar: Keterkaitan Kombinasi Situs dengan Kemunculan *Effort* Tambahan pada Spesifikasi S4

Gambar ini menampilkan AME setiap kombinasi situs terhadap probabilitas *effort* tambahan, dalam poin persentase beserta IK 95%, dari model logistik S4 (ukuran tugas, ln(jumlah *assignee*), efek tetap tim dan triwulan; galat baku terkelompok per tim) yang memakai kombinasi situs sebagai pengganti indikator lintas situs, dengan seluruh proyek satu situs sebagai acuan. Selisihnya +3,5 poin persentase pada Tiongkok+Singapura (IK 95% −7,1 hingga +14,1; *p* = 0,52; n = 265), +13,3 pada Tiongkok+Indonesia (+1,4 hingga +25,2; *p* = 0,029; n = 79), dan +16,7 pada tiga situs (+2,7 hingga +30,6; *p* = 0,019; n = 39), yaitu 38 proyek tiga situs ditambah satu-satunya proyek Singapura+Indonesia. Keterkaitan ini tampak pada kombinasi yang melibatkan situs Indonesia, sedangkan proyek Tiongkok+Singapura hanya sedikit berbeda dari proyek satu situs. Karena jumlah klaster hanya 17, nilai *p* ini masih perlu dikonfirmasi dengan uji permutasi, dan keterkaitan yang tampak bukan hubungan sebab-akibat.

## Gambar 11: Uji Ketahanan Keterkaitan Lintas Situs dengan Kemunculan *Effort* Tambahan

- Berkas: `07-robustness.png`
- Kunci JSON: `fig11_robustness`
- Judul gambar: Uji Ketahanan Keterkaitan Lintas Situs dengan Kemunculan *Effort* Tambahan

Gambar ini menampilkan AME komposisi lintas situs terhadap probabilitas *effort* tambahan, dalam poin persentase beserta IK 95%, dari model logistik S4 (ukuran tugas, ln(jumlah *assignee*), efek tetap tim dan triwulan; galat baku terkelompok per tim) yang diestimasi ulang pada sepuluh pilihan alternatif, yaitu lima sampel alternatif, tiga penanganan jumlah *assignee*, dan dua ambang kemunculan *effort* tambahan; baris teratas berwarna jingga adalah spesifikasi utama S4 (+9,2; IK 95% −0,4 hingga +18,8; *p* = 0,061; n = 1.536), dan garis abu-abu menandai nilainya. Pada sampel alternatif, estimasinya +10,5 bila proyek yang masih dalam pengembangan disertakan (+2,0 hingga +19,0; *p* = 0,015; n = 1.808), +7,1 bila hanya proyek yang sudah diserahkan (−4,3 hingga +18,6; *p* = 0,22; n = 1.207), +8,7 bila cukup satu situs *assignee* yang diketahui (*p* = 0,057; n = 1.675), +10,0 tanpa pencocokan nama berkeyakinan rendah (*p* = 0,055; n = 1.482), dan +9,1 tanpa kriteria rasio I10 (*p* = 0,059; n = 1.560). Pada penanganan jumlah *assignee*, estimasinya +25,0 tanpa kontrol jumlah *assignee* (+15,9 hingga +34,1; *p* < 0,001), +9,0 dengan jumlah *assignee* dalam kelompok (+0,1 hingga +18,0; *p* = 0,049), dan +11,4 pada proyek dengan ≥ 2 *assignee* saja (+1,1 hingga +21,7; *p* = 0,030; n = 1.348); pada ambang kemunculan, +8,8 untuk *effort* tambahan ≥ 0,5 orang-hari (*p* = 0,060) dan +10,3 untuk ≥ 1 orang-hari (+1,7 hingga +18,9; *p* = 0,019). Estimasi tetap positif dan berkisar dari +7,1 hingga +11,4 poin persentase pada semua uji kecuali model tanpa kontrol jumlah *assignee* (+25,0), yang jauh lebih besar dan sejalan dengan jumlah *assignee* yang menyerap sebagian keterkaitan tersebut; signifikansi pada taraf 0,05 berbeda-beda antaruji, dan seluruh keterkaitan ini bersifat deskriptif, bukan sebab-akibat.

## Gambar 12: Uji *Leave-One-Team-Out* pada Spesifikasi S4

- Berkas: `07-leave-one-team-out.png`
- Kunci JSON: `fig12_leave_one_team_out`
- Judul gambar: Uji *Leave-One-Team-Out* pada Spesifikasi S4

Gambar ini menampilkan AME komposisi lintas situs terhadap probabilitas *effort* tambahan, dalam poin persentase beserta IK 95%, dari model logistik S4 yang diestimasi ulang 17 kali dengan mengeluarkan satu tim setiap kali (*leave-one-team-out*) dari 17 tim berkode T01–T18; garis jingga menandai estimasi pada sampel penuh, yaitu +9,2 poin persentase. Tanda estimasi tetap positif pada ke-17 iterasi, dari +7,0 tanpa T02 hingga +13,9 tanpa T01, tetapi signifikan pada taraf 0,05 hanya pada dua dari 17 iterasi, yaitu tanpa T01 (*p* = 0,001) dan tanpa T14 (*p* = 0,046). Kriteria *leave-one-team-out* Bab 3, yaitu arah tidak pernah berubah dan tetap signifikan pada sekurang-kurangnya 15 dari 17 iterasi, dengan demikian terpenuhi untuk arah tetapi tidak untuk signifikansi. Tidak ada satu tim pun yang menentukan arah hasil, dan keterkaitan ini tetap bersifat deskriptif, bukan sebab-akibat.
