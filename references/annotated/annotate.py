#!/usr/bin/env python3
"""Highlight and comment every source PDF of the proposal with the passage each citation relies on.

Covers all keys with a PDF in references/rujukan-proposal/ (sources.json, written by extract_citations.py).
Every note names the proposal page and its Bab/Subbab (numbered, from the .aux), e.g.
"Proposal hlm. 14 — Bab 2, Subbab 2.1.5 Koordinasi Lintas Situs".

Inputs (all in references/annotated/):
  citations.json   every citation of the keys in the manuscript: id, key, file:line, section, sentence, thesis page
  sources.json     key -> source PDF path
  quotes-*.json    per citation id: source page, verbatim quote, verdict (didukung / sebagian / tidak ditemukan), note

Output: references/annotated/<key> - <source name>.pdf (PDFs are git-ignored). Each copy gets
  - a first page "Dipakai di proposal" listing every use, linking to the highlight and to the thesis page;
  - a highlight on each quoted passage (yellow = didukung, orange = sebagian) whose comment names the thesis
    page, chapter/section, file:line, the thesis sentence and the note;
  - a margin label "Proposal hlm. N" next to each highlight that opens karya-akhir/thesis.pdf on that page.

Run (repo root) after rebuilding the thesis:  .venv/bin/python references/annotated/annotate.py
The thesis pages are taken from citations.json; re-run the extractor when the manuscript changes.
"""
from __future__ import annotations

import glob
import textwrap
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
THESIS = ROOT / "karya-akhir/thesis.pdf"
YELLOW, ORANGE, RED = (1, 0.92, 0.3), (1, 0.6, 0.2), (1, 0.45, 0.45)
CHAP = {"bab1": "Bab 1", "bab2": "Bab 2", "bab3": "Bab 3", "bab4": "Bab 4", "bab5": "Bab 5", "lampiran": "Lampiran"}


def lokasi(c: dict) -> str:
    """'Bab 2, Subbab 2.1.5 Koordinasi Lintas Situs (Tabel ...)' dari data sitasi."""
    bab = CHAP.get(c["chapter"], c["chapter"])
    sub = (c.get("subsection") or "").split(" › ")[-1]
    sec = c.get("section") or ""
    if c["chapter"] == "lampiran":
        teks = " › ".join(x for x in (sec, c.get("subsection")) if x) or bab
    elif sec.startswith("Gambar"):
        teks = f"{bab}, {sec}"
    elif sub or sec:
        teks = f"{bab}, Subbab {sub or sec}"
    else:
        teks = bab
    if c.get("table"):
        teks += f" (tabel: {c['table']})"
    return teks


def warna(verdict: str):
    return {"didukung": YELLOW, "sebagian": ORANGE}.get(verdict, RED)


def norm(w: str) -> str:
    w = unicodedata.normalize("NFKC", w).lower()
    return re.sub(r"[^\w%]+", "", w)


def find_quads(page: pymupdf.Page, quote: str) -> list[pymupdf.Quad]:
    """Locate the quote as a word sequence (tolerates line breaks, hyphenation, ligatures)."""
    words = page.get_text("words")  # x0, y0, x1, y1, word, block, line, wno
    # merge hyphenated line ends: "estima-" + "tion"
    toks, rects = [], []
    i = 0
    while i < len(words):
        w = words[i]
        t, r = w[4], [pymupdf.Rect(w[:4])]
        while t.endswith("-") and i + 1 < len(words) and words[i + 1][6] != w[6]:
            i += 1
            t, r = t[:-1] + words[i][4], r + [pymupdf.Rect(words[i][:4])]
        toks.append(norm(t))
        rects.append(r)
        i += 1
    q = [norm(x) for x in re.split(r"\s+", quote.replace("-\n", "")) if norm(x)]
    if not q:
        return []
    keep = [i for i, t in enumerate(toks) if t]
    T = [toks[i] for i in keep]
    n = len(q)

    def find(seq, start=0):
        m = len(seq)
        for i in range(start, len(T) - m + 1):
            if T[i:i + m] == seq:
                return i
        return -1

    best = None
    i = find(q)
    if i >= 0:
        best = (i, i + n)
    else:  # anchor on the first and last words (the quote was verified on its first and last ~8 words)
        for k in (8, 6, 5, 4):
            if n < 2 * k:
                continue
            i = find(q[:k])
            if i < 0:
                continue
            j = find(q[-k:], i + k)
            if j >= 0 and (j + k - i) <= 2 * n:
                best = (i, j + k)
                break
    if not best:
        return []
    s, e = keep[best[0]], keep[best[1] - 1] + 1
    quads = []
    for r in [r for rs in rects[s:e] for r in rs]:
        quads.append(r.quad)
    return quads


def lines_to_quads(quads: list[pymupdf.Quad]) -> list[pymupdf.Quad]:
    """One quad per text line, so the highlight is not a ragged set of word boxes."""
    rows = defaultdict(list)
    for q in quads:
        r = q.rect
        rows[round((r.y0 + r.y1) / 2 / 3)].append(r)
    out = []
    for _, rs in sorted(rows.items()):
        u = rs[0]
        for r in rs[1:]:
            u |= r
        out.append(u.quad)
    return out


def main() -> None:
    cites = {c["id"]: c for c in json.loads((HERE / "citations.json").read_text())}
    # a citation whose sentence was not found in the PDF takes the page of the previous one in the same file
    prev = {}
    for c in cites.values():
        if c["pdf_page_index"] is None and c["file"] in prev:
            c["pdf_page_index"], c["page_label"] = prev[c["file"]]
        prev[c["file"]] = (c["pdf_page_index"], c["page_label"])
    sources = json.loads((HERE / "sources.json").read_text())
    quotes = {}
    for f in sorted(glob.glob(str(HERE / "quotes-*.json"))):
        for q in json.loads(Path(f).read_text()):
            if q.get("id"):
                quotes[q["id"]] = q
    thesis_rel = None
    report = []
    for key, src in sources.items():
        uses = [c for c in cites.values() if c["key"] == key]
        if not uses:
            continue
        srcpath = ROOT / src
        out = HERE / (srcpath.stem + ".pdf" if srcpath.stem.startswith(key + " - ") else f"{key} - {srcpath.stem}.pdf")
        thesis_rel = Path("../../karya-akhir/thesis.pdf")
        doc = pymupdf.open(srcpath)
        # group uses by (page, quote): one highlight per passage
        groups: dict[tuple, list] = defaultdict(list)
        missing = []
        for c in uses:
            q = quotes.get(c["id"])
            if not q or not q.get("quote") or not q.get("page"):
                missing.append((c, q))
                continue
            groups[(q["page"], q["quote"])].append((c, q))
        placed = []  # (src page index, rect, uses)
        notfound = []
        for (pg, text), items in sorted(groups.items()):
            order = [pg - 1] + [i for i in range(doc.page_count) if i != pg - 1]
            quads = []
            for i in order:  # halaman yang disebut dulu, lalu halaman lain
                page = doc[i]
                quads = find_quads(page, text) or page.search_for(text[:60], quads=True)
                if quads:
                    pg = i + 1
                    break
            if not quads:
                notfound.extend(items)
                continue
            quads = lines_to_quads(quads)
            worst = max((q["verdict"] for _, q in items), key=lambda v: {"didukung": 0, "sebagian": 1}.get(v, 2))
            body = []
            for c, q in items:
                body.append(
                    f"Proposal hlm. {c['page_label']} — {lokasi(c)}\n"
                    f"({c['file'].split('/')[-1]}:{c['line']}, {c['id']})\n"
                    f"Kalimat proposal: \u201c{c['sentence']}\u201d\n[{q['verdict']}] {q.get('note', '')}"
                )
            annot = page.add_highlight_annot(quads)
            annot.set_colors(stroke=warna(worst))
            annot.set_info(title="Dipakai di proposal", subject=", ".join(c["id"] for c, _ in items),
                           content="\n\n".join(body))
            annot.update(opacity=0.45)
            top = quads[0].rect
            placed.append((pg - 1, top, items))
            for _, q in items:
                q["page"] = pg
            # margin labels with a link that opens the thesis on that page
            labels = sorted({(c["pdf_page_index"], c["page_label"]) for c, _ in items if c["pdf_page_index"] is not None})
            right = page.rect.x1 - 4
            left_margin = top.x0 < page.rect.width / 2 and page.rect.x1 - max(q.rect.x1 for q in quads) < 40
            for n, (pidx, lab) in enumerate(labels):
                y = top.y0 + n * 9
                rect = (pymupdf.Rect(2, y, 60, y + 8) if left_margin else pymupdf.Rect(right - 58, y, right, y + 8))
                fa = page.add_freetext_annot(rect, f"Proposal hlm. {lab}", fontsize=6, text_color=(0.75, 0.25, 0),
                                             fill_color=(1, 1, 0.85), border_width=0)
                fa.set_info(title="Dipakai di proposal")
                fa.update()
                page.insert_link({"kind": pymupdf.LINK_GOTOR, "from": rect, "file": str(thesis_rel),
                                  "page": pidx, "to": pymupdf.Point(0, 0)})
        # index pages at the front: lay out once to count pages, then write with the final page offset
        rows = sorted(placed, key=lambda t: (t[0], t[1].y0))
        extra = [(c, q) for c, q in missing] + notfound
        entries = []
        for sp, rect, items in rows:
            for c, q in items:
                sent = c["sentence"] if len(c["sentence"]) < 240 else c["sentence"][:237] + "…"
                head = (f"Sumber hlm. {sp + 1}  |  Proposal hlm. {c['page_label']}  ({lokasi(c)}; {q['verdict']})")
                if len(head) > 150:
                    head = head[:147] + "…"
                entries.append(("row", sp, rect, c, q, head, textwrap.wrap(sent, 125)))
        if extra:
            entries.append(("title", "Tidak disorot (kutipan tidak ditemukan atau belum dicocokkan):"))
            for c, q in extra:
                entries.append(("miss", f"{c['id']}  Proposal hlm. {c['page_label']}  {lokasi(c)[:60]}  "
                                f"[{(q or {}).get('verdict', 'belum dicocokkan')}] {((q or {}).get('note') or '')[:110]}"))
        W, H = doc[0].rect.width, doc[0].rect.height

        def layout(write, npages):
            pno, y = 0, 72
            page = write(pno, None)
            if page:
                page.insert_text((40, 40), f"Dipakai di proposal: {key}", fontsize=13, fontname="helv")
                page.insert_text((40, 56), "Kuning = didukung, jingga = sebagian, merah = tidak ditemukan. Klik 'Sumber hlm.' "
                                 "untuk ke sorotan; klik 'Proposal hlm.' untuk membuka karya-akhir/thesis.pdf.",
                                 fontsize=7, fontname="helv")
            for e in entries:
                need = 10 + 9 * len(e[6]) + 4 if e[0] == "row" else 12
                if y + need > H - 36:
                    pno, y = pno + 1, 40
                    page = write(pno, None)
                if not page:
                    y += need
                    continue
                if e[0] == "row":
                    _, sp, rect, c, q, head, sl = e
                    page.insert_text((40, y), head, fontsize=7, fontname="helv",
                                     color=(0.6, 0.3, 0) if q["verdict"] != "didukung" else (0, 0, 0))
                    a = page.search_for(f"Sumber hlm. {sp + 1}", clip=pymupdf.Rect(30, y - 9, W, y + 3))
                    if a:
                        page.insert_link({"kind": pymupdf.LINK_GOTO, "from": a[0], "page": sp + npages,
                                          "to": pymupdf.Point(rect.x0, max(0, rect.y0 - 20))})
                    b = page.search_for(f"Proposal hlm. {c['page_label']}", clip=pymupdf.Rect(30, y - 9, W, y + 3))
                    if b and c["pdf_page_index"] is not None:
                        page.insert_link({"kind": pymupdf.LINK_GOTOR, "from": b[0], "file": str(thesis_rel),
                                          "page": c["pdf_page_index"], "to": pymupdf.Point(0, 0)})
                    y += 10
                    for t in sl:
                        page.insert_text((48, y), t, fontsize=7, fontname="helv", color=(0.3, 0.3, 0.3))
                        y += 9
                    y += 4
                elif e[0] == "title":
                    page.insert_text((40, y + 4), e[1], fontsize=8, fontname="helv", color=(0.7, 0, 0))
                    y += 12
                else:
                    page.insert_text((40, y), e[1], fontsize=7, fontname="helv", color=(0.5, 0, 0))
                    y += 12
            return pno + 1

        npages = layout(lambda pno, _: None, 0)
        for k in range(npages):
            doc.new_page(k, width=W, height=H)
        layout(lambda pno, _: doc[pno], npages)
        doc.save(out, garbage=3, deflate=True)
        report.append((key, len(uses), sum(len(v) for v in groups.values()) - len(notfound), len(extra), out.name))
    for r in report:
        print(f"{r[0]:<18} {r[1]:>3} sitasi di proposal, {r[2]:>3} disorot, {r[3]:>2} tidak disorot -> {r[4]}")


if __name__ == "__main__":
    main()
