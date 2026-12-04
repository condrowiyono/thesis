#!/usr/bin/env python3
"""Daftar setiap sitasi di naskah: kunci, file:baris, bab, subbab bernomor, kalimat, halaman tesis.

Semua kunci yang dikutip ikut (bukan hanya Jørgensen/Tawosi seperti versi 13 November), termasuk sitasi di
diagram TikZ (Gambar 1.1, 2.1, 3.1). Nomor subbab diambil dari .aux bab hasil build terakhir.

Keluaran: references/annotated/citations.json dan sources.json (kunci -> PDF di references/rujukan-proposal/).
Jalankan dari root repo setelah ./build.sh:  .venv/bin/python references/annotated/extract_citations.py
"""
import collections
import glob
import json
import re
import unicodedata
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
KA = ROOT / "karya-akhir"
FILES = [KA / f"src/01-body/bab{i}.tex" for i in range(1, 6)] + [KA / "src/99-backMatter/lampiran.tex"]
DIAGRAMS = {  # diagram -> (bab, gambar)
    "analisis-akar-masalah": ("bab1", "Gambar 1.1 Analisis Akar Masalah"),
    "kerangka-teoretis": ("bab2", "Gambar 2.1 Kerangka Teoretis"),
    "alur-penelitian": ("bab3", "Gambar 3.1 Alur Penelitian"),
}
bib = (KA / "config/references.bib").read_text(encoding="utf-8")


def surname_year(k):
    m = re.search(r"@\w+\{" + re.escape(k) + r",(.*?)\n\}", bib, re.S)
    b = m.group(1)
    a = re.search(r"author\s*=\s*\{(.*)\},", b).group(1)
    a = a.replace("{\\o}", "ø").replace("\\o ", "ø").replace("\\o", "ø").replace('\\"o', "ö").replace('{\\"u}', "ü")
    y = re.search(r"(?:year|date)\s*=\s*\{(\d{4})", b).group(1)
    names = [n.split(",")[0].strip("{} ") for n in re.split(r"\s+and\s+", a)]
    return names, y


def plain(s):
    s = re.sub(r"(?<!\\)%.*", "", s)

    def cite(m):
        out = []
        for k in m.group(2).split(","):
            k = k.strip()
            try:
                n, y = surname_year(k)
                out.append((n[0] + (" dkk." if len(n) > 2 else (" dan " + n[1] if len(n) == 2 else "")), y))
            except Exception:
                out.append((k, ""))
        if m.group(1) == "text":
            return "; ".join(f"{a} ({y})" for a, y in out)
        return "(" + "; ".join(f"{a}, {y}" for a, y in out) + ")"

    s = re.sub(r"\\(text|paren)cite\{([^}]*)\}", cite, s)
    for _ in range(2):
        s = re.sub(r"\\(f|bo|textit|emph|textbf|mbox|text)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"~?\\ref\{[^}]*\}", "", s)
    s = s.replace("--", "–").replace("\\%", "%").replace("``", "“").replace("''", "”").replace("~", " ")
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^]]*\])?", " ", s)
    s = re.sub(r"[{}&]", " ", s).replace("\\\\", " ")
    return re.sub(r"\s+", " ", s).strip()


def split_sent(line):
    return re.split(r"(?<=[.?!])\s+(?=[A-Z\\])", line)


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower().replace("ﬁ", "fi").replace("ﬂ", "fl")
    return re.sub(r"[^a-z0-9%]+", " ", s).strip()


def toc_numbers():
    """(level, judul ternormalisasi) -> daftar nomor, urut kemunculan, dari .aux bab."""
    out = collections.defaultdict(list)
    for aux in sorted(glob.glob(str(KA / "src/01-body/bab*.aux"))) + sorted(glob.glob(str(KA / "src/99-backMatter/*.aux"))):
        for m in re.finditer(r"\\contentsline \{(chapter|section|subsection|subsubsection)\}\{\\numberline \{([^}]*)\}(.*?)\}\{",
                             Path(aux).read_text(encoding="utf-8", errors="ignore")):
            out[(m.group(1), norm(plain(m.group(3)))[:50])].append(m.group(2))
    return out


TOC = toc_numbers()
doc = pymupdf.open(KA / "thesis.pdf")
pages = [norm(re.sub(r"-\n(?=[a-z])", "", p.get_text())) for p in doc]


def find_page(txt):
    w = norm(re.sub(r"\([^)]*\d{4}[^)]*\)", "", txt)).split()
    for n in (8, 6, 5, 4):
        for i in range(0, max(1, len(w) - n + 1)):
            q = " ".join(w[i : i + n])
            hits = [j for j, pg in enumerate(pages) if q in pg]
            if len(hits) == 1:
                return hits[0]
    return None


def heading(level, title):
    lst = TOC.get((level, norm(plain(title))[:50]))
    num = lst.pop(0) if lst else ""
    return f"{num} {plain(title)}".strip()


CITE = re.compile(r"\\(?:text|paren)?cite\w*\{([^}]*)\}")
out, cid, nlamp = [], 0, 0
for f in FILES:
    chap = f.stem
    sec = sub = subsub = ""
    caption = ""
    for ln, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("%"):
            continue
        lb = re.search(r"\\begin\{lampiranBab\}\{(.*)\}", line)
        if lb:
            nlamp += 1
            sec, sub, subsub = f"Lampiran {nlamp} {plain(lb.group(1))}", "", ""
            continue
        m = re.search(r"\\(section|subsection|subsubsection)\*?\{(.*)\}", line)
        if m and chap == "lampiran" and m.group(1) == "section":
            sub, subsub = plain(m.group(2)), ""
        elif m:
            if m.group(1) == "section":
                sec, sub, subsub = heading("section", m.group(2)), "", ""
            elif m.group(1) == "subsection":
                sub, subsub = heading("subsection", m.group(2)), ""
            else:
                subsub = heading("subsubsection", m.group(2))
        cap = re.search(r"\\(?:UIlongtable)?caption\{(.*)", line)
        if cap:
            caption = plain(cap.group(1))[:80]
        if re.search(r"\\end\{(table|figure|longtable|UIlongtable)", line):
            caption = ""
        if not CITE.search(line):
            continue
        for s in split_sent(line):
            ks = [k.strip() for c in CITE.findall(s) for k in c.split(",")]
            for k in dict.fromkeys(ks):
                cid += 1
                p = plain(s)
                pg = find_page(p)
                out.append(dict(id=f"C{cid:03d}", key=k, file=str(f.relative_to(ROOT)), line=ln, chapter=chap,
                                section=sec, subsection=" › ".join(x for x in (sub, subsub) if x),
                                table=caption, sentence=p[:900], pdf_page_index=pg,
                                page_label=doc[pg].get_label() if pg is not None else None))

# Diagram: kalimat = teks simpul yang memuat sitasi.
for name, (chap, fig) in DIAGRAMS.items():
    f = KA / f"assets/diagrams/{name}.tex"
    for ln, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for c in CITE.finditer(line):
            node = re.search(r"\{([^{}]*(?:\{[^{}]*\}[^{}]*)*" + re.escape(c.group(0)) + r"[^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", line)
            p = plain(node.group(1) if node else line)
            pg = find_page(p)
            if pg is None:  # teks simpul TikZ sering tak terbaca utuh: pakai halaman yang memuat keterangan gambar
                cap = norm(fig)
                hits = [j for j, t in enumerate(pages) if cap in t and "daftar gambar" not in t]
                pg = hits[0] if hits else None
            for k in [x.strip() for x in c.group(1).split(",")]:
                cid += 1
                out.append(dict(id=f"C{cid:03d}", key=k, file=str(f.relative_to(ROOT)), line=ln, chapter=chap,
                                section=fig, subsection="", table="", sentence=p[:900], pdf_page_index=pg,
                                page_label=doc[pg].get_label() if pg is not None else None))

# Sitasi yang kalimatnya tidak ditemukan di PDF memakai halaman sitasi sebelumnya di file yang sama.
prev = {}
for c in out:
    if c["pdf_page_index"] is None and c["file"] in prev:
        c["pdf_page_index"], c["page_label"] = prev[c["file"]]
    prev[c["file"]] = (c["pdf_page_index"], c["page_label"])

here = Path(__file__).resolve().parent
json.dump(out, open(here / "citations.json", "w"), ensure_ascii=False, indent=1)

# quotes-*.json menyimpan kunci dan kalimat naskah; ID sitasi bergeser saat naskah berubah, jadi petakan ulang
# ID menurut kalimat (sama persis dulu, lalu kemiripan >= 0,85). Kutipan tanpa padanan diberi id null.
import difflib

bebas = {c["id"]: c for c in out}
semua_q = {f: json.loads(Path(f).read_text(encoding="utf-8")) for f in sorted(glob.glob(str(here / "quotes-*.json")))}
antre = [q for qs in semua_q.values() for q in qs if q.get("sentence")]
for ambang in (1.0, 0.85):
    for q in antre:
        if q.get("_ok"):
            continue
        calon = [(difflib.SequenceMatcher(None, q["sentence"], c["sentence"]).ratio(), c["id"])
                 for c in bebas.values() if c["key"] == q["key"]]
        calon = [x for x in calon if x[0] >= ambang]
        if calon:
            q["id"] = max(calon)[1]
            q["_ok"] = True
            del bebas[q["id"]]
yatim = 0
for f, qs in semua_q.items():
    for q in qs:
        if q.get("sentence") and not q.pop("_ok", False):
            q["id"], yatim = None, yatim + 1
    Path(f).write_text(json.dumps(qs, ensure_ascii=False, indent=1), encoding="utf-8")
print("kutipan tanpa padanan kalimat naskah:", yatim, "| sitasi tanpa kutipan:",
      sorted(c["id"] + " " + c["key"] for c in bebas.values()))
sources = {}
for pdf in sorted(glob.glob(str(ROOT / "references/rujukan-proposal/*.pdf"))):
    sources[Path(pdf).name.split(" - ")[0]] = str(Path(pdf).relative_to(ROOT))
json.dump(sources, open(here / "sources.json", "w"), ensure_ascii=False, indent=1)
cnt = collections.Counter(o["key"] for o in out)
print(len(out), "sitasi;", len(cnt), "kunci;", "tanpa halaman:", sum(o["pdf_page_index"] is None for o in out))
print("tanpa PDF sumber:", sorted(set(cnt) - set(sources)))
print(cnt.most_common())
