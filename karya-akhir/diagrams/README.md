# Diagrams

Manuscript diagrams are drawn from plain-text YAML specs, not from image files, so they can be edited like code
and always match the thesis font and bibliography.

| File | Role |
|---|---|
| `<name>.yaml` | The spec you edit: boxes (position, width, text, citations), group frames, arrows, legend |
| `build_diagrams.py` | Turns each spec into TikZ; the spec format is documented at the top of this script |
| `../assets/diagrams/<name>.tex` | Generated `tikzpicture` (do not edit by hand), pulled in with `\input{...}` |
| `preview/` | Standalone PDF/PNG previews (git-ignored) |

Current diagrams: `analisis-akar-masalah.yaml` → Gambar 1.1 (`fig:akarMasalah`); `kerangka-teoretis.yaml` → Gambar 2.x
(Subbab 2.4, `fig:kerangkaTeoretis`); `alur-penelitian.yaml` → Gambar 3.1 (Subbab 3.2, `fig:alurPenelitian`);
`penyusunan-rekomendasi.yaml` → diagram alir di Subbab 3.5.5 (`fig:penyusunanRekomendasi`).

## Edit loop

```sh
# from the repo root
.venv/bin/python karya-akhir/diagrams/build_diagrams.py kerangka-teoretis --preview   # ~10 s
open karya-akhir/diagrams/preview/kerangka-teoretis.png
cd karya-akhir && ./build.sh                                                          # full thesis
```

The preview compiles the figure alone with the same Docker TeX image as `build.sh`; citations are shown as
plain author–year labels taken from `config/references.bib`. In the thesis they are real `\textcite`
citations. The script warns when a figure is wider than the 15 cm text block.

## Rules

- Box and label text is manuscript prose: write it in Bahasa Indonesia under the `naskah-id` skill (or let the
  `penulis-naskah` agent edit the string values), and keep it consistent with the chapter text.
- Every `\textcite` key in a spec must be argued in the chapter text; the claim each key supports is recorded in
  `data/wawancara/telusur-literatur-pertanyaan-wawancara.xlsx`.
- Font sizes go in the spec's `font:` fields (they become TikZ `font=` keys). A size command inside box text
  breaks the line spacing of wrapped lines.
- TikZ libraries are loaded once in `thesis.tex` (`arrows.meta, fit, backgrounds, positioning, calc`).
