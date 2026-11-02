# Draft: Pertanyaan Penelitian dan Tujuan Penelitian (Bab 1)

Status: usulan kata-kata, belum dimasukkan ke `bab1.tex` (2026-11-03). Dasar: keputusan penulis
2026-11-03 (dua PP; PP1 tetap; PP2 diperluas dengan ukuran selisih estimasi--realisasi dari
literatur; Tujuan 2 mengikuti PP2), `results.md`, `plan.md` bagian "Decisions after full text",
dan aturan penyelarasan PP--Tujuan di `karya-akhir/gates/consistency.yaml`.

Teks *sebelum* disalin apa adanya dari `karya-akhir/src/01-body/bab1.tex` (baris 34, 199--200,
210--211). Teks *sesudah* memakai markup naskah (`\f{}`, `--`, `\parencite{}`). Catatan ditulis
dalam bahasa Inggris, satu baris per butir.

Istilah yang dipakai untuk "measures of the estimate--actual gap": **ukuran selisih
estimasi--realisasi**. Alasannya: Bab 1 sudah memakai "selisih estimasi dan realisasi" (baris 58),
"perbandingan estimasi--realisasi" (baris 156), dan "umpan balik estimasi--realisasi" (baris 120,
149, 162, 231) sehingga frasa ini tidak menambah istilah baru.

## PP1

**Sebelum** (bab1.tex baris 199):

> Bagaimana keterkaitan komposisi tim lintas situs dengan kemunculan dan besaran \f{effort} tambahan pada proyek pengembangan perangkat lunak global di perusahaan XYZ?

**Sesudah:** tidak berubah.

Note: No edit needed; the relative size (actual minus estimate, divided by estimate) belongs in the
operational definition, not in the question, so PP1 keeps "kemunculan dan besaran" as is.

## PP2

**Sebelum** (bab1.tex baris 200):

> Bagaimana temuan tentang keterkaitan komposisi tim lintas situs dengan \f{effort} tambahan dapat dimanfaatkan untuk memperbaiki praktik \f{effort estimation} pada perencanaan kapasitas tim di perusahaan XYZ?

**Sesudah, alternatif A** (dianjurkan):

> Bagaimana temuan tentang keterkaitan komposisi tim lintas situs dengan \f{effort} tambahan, beserta ukuran selisih estimasi--realisasi yang tepat menurut literatur, dapat dimanfaatkan untuk memperbaiki praktik \f{effort estimation} pada perencanaan kapasitas tim di perusahaan XYZ?

Note: Adds the second input (appropriate gap measures from the literature) as a parenthetical
"beserta …" so the subject–verb line "temuan … dapat dimanfaatkan" stays intact; 33 words, still one
question; "keterkaitan" kept, no causal word, all five gate concepts unchanged.

**Sesudah, alternatif B** (menamai umpan balik):

> Bagaimana temuan tentang keterkaitan komposisi tim lintas situs dengan \f{effort} tambahan, beserta ukuran selisih estimasi--realisasi yang tepat menurut literatur, dapat dimanfaatkan sebagai umpan balik untuk memperbaiki praktik \f{effort estimation} pada perencanaan kapasitas tim di perusahaan XYZ?

Note: Same as A plus "sebagai umpan balik", which ties PP2 to the root cause named in Rumusan Masalah
(baris 149: tidak adanya umpan balik estimasi--realisasi) and to Manfaat Praktis b; costs two words
and, for parallelism, "umpan balik" should then also appear in Tujuan 2 (see B below).

Pilihan nyata antara A dan B: apakah mekanisme "umpan balik" disebut di dalam pertanyaan (B) atau
cukup di Rumusan Masalah dan Bab 3 (A). A lebih ringkas; B lebih eksplisit menautkan PP2 ke akar
masalah.

## Tujuan 1

**Sebelum** (bab1.tex baris 210):

> Menganalisis keterkaitan komposisi tim lintas situs dengan kemunculan dan besaran \f{effort} tambahan pada proyek pengembangan perangkat lunak global di perusahaan XYZ berdasarkan data historis sistem manajemen proyek internal (PMP) dan Jira.

**Sesudah:** tidak berubah.

Note: Tujuan 1 moves only if PP1 moves; PP1 is unchanged.

## Tujuan 2

**Sebelum** (bab1.tex baris 211):

> Merumuskan rekomendasi perbaikan praktik \f{effort estimation} pada perencanaan kapasitas tim di perusahaan XYZ berdasarkan temuan tentang keterkaitan komposisi tim lintas situs dengan \f{effort} tambahan, yang ditafsirkan melalui wawancara konfirmasi.

**Sesudah, mengikuti PP2 alternatif A:**

> Merumuskan rekomendasi perbaikan praktik \f{effort estimation} pada perencanaan kapasitas tim di perusahaan XYZ berdasarkan temuan tentang keterkaitan komposisi tim lintas situs dengan \f{effort} tambahan, yang ditafsirkan melalui wawancara konfirmasi, serta ukuran selisih estimasi--realisasi yang tepat menurut literatur.

Note: Appends the second basis with "serta" after the existing relative clause so the two inputs of
PP2 (findings, interpreted through confirmation interviews; gap measures from the literature) both
appear under "berdasarkan"; concepts and order mirror PP2 A, so the PP--Tujuan alignment check stays
clean.

**Sesudah, mengikuti PP2 alternatif B:**

> Merumuskan rekomendasi perbaikan praktik \f{effort estimation} pada perencanaan kapasitas tim di perusahaan XYZ berdasarkan temuan tentang keterkaitan komposisi tim lintas situs dengan \f{effort} tambahan, yang ditafsirkan melalui wawancara konfirmasi, serta ukuran selisih estimasi--realisasi yang tepat menurut literatur, sebagai umpan balik bagi estimasi berikutnya.

Note: Same as A plus the closing "sebagai umpan balik bagi estimasi berikutnya", mirroring the
"sebagai umpan balik" of PP2 B; the longest of the four sentences (45 words), so A is preferred unless
the feedback framing is wanted in the question itself.

## Definisi operasional besaran *effort* tambahan relatif terhadap estimasi awal

**Sebelum** (bab1.tex baris 34, definisi di Bab 1):

> Apabila realisasi melampaui estimasi awal tersebut, selisihnya disebut \f{effort} tambahan.

Konteks (bab3.tex baris 78--79, definisi operasional yang berlaku sekarang; disalin untuk rujukan,
bukan bagian yang diminta):

> \f{Effort} tambahan muncul apabila realisasi lebih besar daripada estimasi OKR, dan besarannya adalah selisih realisasi dikurangi estimasi dalam orang-hari apabila selisih itu positif.
> Apabila besaran dirangkum secara relatif, pembaginya adalah estimasi, bukan realisasi, karena ukuran relatif terhadap realisasi menghargai estimasi yang terlalu rendah dan tidak menghasilkan bias nol bahkan bagi estimasi yang tepat secara rata-rata \parencite{jorgensen2022}.

**Sesudah** (satu kalimat usulan; tempat yang paling tepat adalah Subbab 3.2.2 menggantikan kalimat
"Apabila besaran dirangkum secara relatif, …" di atas; definisi Bab 1 baris 34 dapat tetap seperti
semula karena hanya menamai konsepnya):

> Besaran \f{effort} tambahan dinyatakan relatif terhadap estimasi awal, yaitu selisih realisasi dikurangi estimasi dibagi estimasi, $(\text{realisasi} - \text{estimasi})/\text{estimasi}$, bukan dibagi realisasi \parencite{jorgensen2022}.

Note: Restates size as (actual − estimate)/estimate per the author's P2 decision in one 24-word
sentence; the math form follows the `\text{realisasi}/\text{estimasi}` style of kriteria I10
(bab3.tex baris 283).

Kalimat alasan yang sudah ada di Bab 3 dapat mengikutinya sebagai kalimat kedua, cukup disesuaikan
subjeknya (opsional, bukan bagian yang diminta):

> Pembagi realisasi dihindari karena ukuran itu menghargai estimasi yang terlalu rendah dan tidak menghasilkan bias nol bahkan bagi estimasi yang tepat secara rata-rata \parencite{jorgensen2022}.

Note: Keeps the reason already stated in bab3.tex baris 79 word for word except for the new
subject, so no new claim is introduced.

Catatan rujukan: keputusan penulis menyebut "Jørgensen 2023" (versi jurnal, *Information and Software
Technology*, studi SLR nomor 5). Kunci yang ada di `references.bib` hanya `jorgensen2022`, versi
prosiding EMSA 2022 dari makalah yang sama (lihat komentar di `references.bib` baris 615), dan Bab 3
baris 79 sudah menyitirnya untuk klaim ini. Draf memakai `jorgensen2022`. Bila versi jurnal yang
ingin disitir: [PERLU RUJUKAN: Jørgensen 2023, Information and Software Technology, versi jurnal dari
`jorgensen2022`; entri bib belum ada, verifikasi lewat Crossref sebelum ditambahkan].

## Tempat lain yang perlu disesuaikan bila PP2/Tujuan 2 berubah (belum diubah)

- `bab1.tex` baris 170: "Pertanyaan penelitian kedua mengubah umpan balik tersebut menjadi praktik,
  yaitu cara memanfaatkannya pada estimasi berikutnya." Masih cocok dengan A maupun B; bila B dipilih,
  kalimat ini sudah memakai kata "umpan balik" yang sama.
- `bab2.tex` baris 439: parafrasa PP2 ("tentang pemanfaatan temuan mengenai keterkaitan itu untuk
  memperbaiki praktik effort estimation") perlu ditambah "beserta ukuran selisih estimasi--realisasi";
  subbab pengukuran Jørgensen yang akan ditulis di Bab 2 menjadi sumbernya.
- `bab3.tex` baris 31 (Tabel ringkasan, baris "Tujuan penelitian") dan baris 37 ("Hasil penelitian"):
  tambahkan masukan kedua yang sama.
- `bab3.tex` baris 483: K7 dipetakan ke PP2; pemetaan tetap berlaku.
- `bab3.tex` baris 311 dan 406 (variabel terikat bagian 2 = logaritma natural besaran dalam
  orang-hari) serta baris 78 (definisi A): bila besaran didefinisikan relatif, kalimat-kalimat ini
  perlu keputusan penulis tentang apakah variabel terikat model bagian 2 ikut berubah ("same model"
  pada `plan.md`) atau ukuran relatif hanya dipakai untuk rangkuman deskriptif.
- Abstrak di `thesis.tex` tidak memuat parafrasa PP2 (dicek dengan grep "dimanfaatkan|rekomendasi
  perbaikan"); tidak perlu diubah karena alasan ini.
- `gates/consistency.yaml`: daftar `rq_tujuan_concepts` tidak perlu ditambah; "ukuran selisih
  estimasi--realisasi" muncul di PP2 dan Tujuan 2 sekaligus pada kedua alternatif.
