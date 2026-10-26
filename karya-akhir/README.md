# Karya Akhir (LaTeX)

Naskah Karya Akhir MTI Fasilkom UI dalam format LaTeX, memakai kelas dokumen
`uithesis` v3.0.0 (sumber: submodul `../latex-ta-ui`, direktori `example/`).

## Struktur

```
thesis.tex                 berkas utama (abstrak, kata pengantar, urutan bab)
config/settings.tex        judul, penulis, pembimbing, nama bab, dsb.
config/references.bib      daftar pustaka (biblatex APA, diproses biber)
config/glossary.tex        daftar istilah/akronim (opsional)
config/hyphenation.tex     pemenggalan kata bahasa Indonesia
src/01-body/bab1.tex ...   isi bab
src/99-backMatter/lampiran.tex
assets/pics/               gambar
uithesis.cls, *.png        kelas dokumen dan logo Makara (salinan dari template)
build.sh                   kompilasi lewat Docker
```

## Kompilasi

Dengan Docker (tidak perlu TeX lokal):

```sh
./build.sh          # menghasilkan thesis.pdf
./build.sh clean    # menghapus berkas bantu
```

Dengan TeX Live lokal (MacTeX):

```sh
latexmk -pdf -interaction=nonstopmode thesis.tex
```

Dengan Overleaf: unggah seluruh direktori ini sebagai proyek baru dan setel
berkas utama ke `thesis.tex`.

## Konvensi penulisan

- Istilah asing ditulis `\f{...}` (miring); teks tebal `\bo{...}`.
- Sitasi: `\textcite{kunci}` untuk sitasi naratif ("Alqahtani dkk. (2024) mencatat ...")
  dan `\parencite{kunci}` untuk sitasi dalam kurung.
- Rujukan silang memakai `\ref` dengan label `bab:N`, `sec:namaCamelCase`,
  `tab:...`, `fig:...`, `appendix:...`.
- `\todo{...}` menandai bagian yang belum diisi; komentar `% TODO (konversi): ...`
  menandai kejanggalan yang dibawa dari naskah DOCX dan perlu diputuskan.
