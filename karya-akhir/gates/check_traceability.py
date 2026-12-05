#!/usr/bin/env python3
"""Gate 1 (telusur): can every citation in the Karya Akhir be traced to a source we have read?

Checks, across the whole document (chapters, appendix, generated-figure specs):
1. every cited key exists in config/references.bib (error);
2. every cited key has a full text in references/md/ (warn otherwise: its claim cannot be checked);
3. every reference in the Referensi column of Tabel panduan wawancara (tab:panduanKonfirmasi) has a row in the traceability workbook
   (data/wawancara/telusur-literatur-pertanyaan-wawancara.xlsx, kept by hand: question -> reference -> claim -> quoted evidence with page) whose verdict is not "Tidak ditemukan"
   (error) or "Belum dapat diperiksa" (warn).

Usage (repo root):  .venv/bin/python karya-akhir/gates/check_traceability.py [--no-fail]
Writes notes/gates/telusur-<date>.md; exits 1 when an error remains.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KA = ROOT / "karya-akhir"
SOURCES = ["src/01-body/bab*.tex", "src/99-backMatter/*.tex", "diagrams/*.yaml"]
WORKBOOK = ROOT / "data/wawancara/telusur-literatur-pertanyaan-wawancara.xlsx"
FIND: list[tuple[str, str, str, str]] = []   # severity, rule, where, message


def ascii_fold(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def bib_entries() -> dict[str, dict]:
    out = {}
    text = (KA / "config/references.bib").read_text()
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", text, re.S):
        body = m.group(3)
        f = lambda k: (re.search(rf"\b{k}\s*=\s*\{{(.*)\}},?\s*\n", body) or [None, ""])[1]
        out[m.group(2).strip()] = dict(author=f("author"), year=f("year"), title=f("title"))
    return out


def cited_keys() -> dict[str, list[str]]:
    keys: dict[str, list[str]] = {}
    for pattern in SOURCES:
        for path in sorted(glob.glob(str(KA / pattern))):
            rel = str(Path(path).relative_to(ROOT))
            for n, line in enumerate(Path(path).read_text().splitlines(), 1):
                line = re.sub(r"(?<!\\)%.*$", "", line) if path.endswith(".tex") else line
                groups = re.findall(r"\\(?:text|paren|nptext)cites?\{([^}]*)\}", line)
                groups += re.findall(r"cite:\s*\[([^\]]*)\]", line)
                for g in groups:
                    for k in g.split(","):
                        if k.strip():
                            keys.setdefault(k.strip(), []).append(f"{rel}:{n}")
    return keys


def full_text(entry: dict) -> str | None:
    """Markdown in references/md/ whose file name starts with '<first author family> ... - <year> - <title>'."""
    fam = ascii_fold(re.sub(r"[{}\\\"']", "", entry["author"].split(" and ")[0].split(",")[0]))
    title = re.sub(r"\\[a-zA-Z]+\s*", "", entry["title"])  # drop LaTeX commands such as \textit
    title = ascii_fold(re.sub(r"[{}\\:?/]", "", title))[:40]
    for md in glob.glob(str(ROOT / "references/md/**/*.md"), recursive=True):
        name = ascii_fold(Path(md).stem)
        parts = name.split(" - ")
        if len(parts) >= 3 and parts[0].startswith(fam) and parts[1] == entry["year"] and parts[2][:25] == title[:25]:
            return str(Path(md).relative_to(ROOT))
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-fail", action="store_true")
    args = ap.parse_args()
    bib, cited = bib_entries(), cited_keys()

    have, missing_text = [], []
    for key in sorted(cited):
        if key not in bib:
            FIND.append(("error", "kunci-bib", cited[key][0], f"\"{key}\" dikutip tetapi tidak ada di references.bib"))
            continue
        md = full_text(bib[key])
        (have if md else missing_text).append((key, md))
    for key, _ in missing_text:
        FIND.append(("warn", "teks-lengkap", cited[key][0],
                     f"\"{key}\" ({len(cited[key])}x dikutip) belum punya teks lengkap di references/md/; klaimnya belum dapat diverifikasi"))

    # Tabel panduan wawancara (tab:panduanKonfirmasi) references vs the workbook
    bab3 = (KA / "src/01-body/bab3.tex").read_text()
    pairs = set()
    for m in re.finditer(r"^\s*(K\d+) & .*? & .*? & (.*?) \\\\(?: \\hline)?\s*$", bab3, re.M):   # last row has no \hline
        for g in re.findall(r"\\textcite\{([^}]*)\}", m.group(2)):
            for k in g.split(","):
                pairs.add((m.group(1), k.strip()))
    rows = {}
    if WORKBOOK.exists():
        from openpyxl import load_workbook
        ws = load_workbook(WORKBOOK, read_only=True)["Matriks Telusur"]
        hdr = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
        ik, ikey, iv, ist = hdr.index("Kode"), hdr.index("Kunci Bib"), hdr.index("Penilaian Claude"), hdr.index("Status Uji")
        for r in ws.iter_rows(min_row=2, values_only=True):
            rows[(r[ik], r[ikey])] = (r[iv], r[ist])
    elif pairs:
        FIND.append(("error", "workbook", str(WORKBOOK.relative_to(ROOT)), "workbook telusur belum dibangun"))
    for k, key in sorted(pairs):
        v = rows.get((k, key))
        where = "karya-akhir/src/01-body/bab3.tex (Tabel panduan wawancara (tab:panduanKonfirmasi))"
        if v is None:
            FIND.append(("error", "tabel-3.15", where, f"{k} merujuk \"{key}\" tetapi belum ada baris di workbook telusur"))
        elif v[0] == "Tidak ditemukan":
            FIND.append(("error", "tabel-3.15", where, f"{k} \"{key}\": klaim tidak ditemukan di sumber"))
        elif v[0] == "Belum dapat diperiksa":
            FIND.append(("warn", "tabel-3.15", where, f"{k} \"{key}\": belum dapat diperiksa (teks lengkap belum ada)"))

    counts = {s: sum(f[0] == s for f in FIND) for s in ("error", "warn")}
    today = dt.date.today().isoformat()
    out = ROOT / "notes/gates" / f"telusur-{today}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    md = [f"# Gate 1: telusur ({today})", "",
          f"{len(cited)} kunci dikutip; {len(have)} punya teks lengkap di references/md/, {len(missing_text)} belum. "
          f"Hasil: **{counts['error']} error**, {counts['warn']} warn.", "",
          "| Tingkat | Aturan | Lokasi (kutipan pertama) | Temuan |", "|---|---|---|---|"]
    md += [f"| {s} | {r} | `{w}` | {m} |" for s, r, w, m in FIND]
    md += ["", "## Kunci dengan teks lengkap", ""] + [f"- `{k}`: {p}" for k, p in have]
    out.write_text("\n".join(md) + "\n")
    print(f"Gate 1 telusur: {len(cited)} keys, {len(have)} with full text; "
          f"{counts['error']} error, {counts['warn']} warn -> {out.relative_to(ROOT)}")
    for s, r, w, m in FIND:
        if s == "error":
            print(f"  [error] {r:14} {w:50} {m}")
    sys.exit(1 if counts["error"] and not args.no_fail else 0)


if __name__ == "__main__":
    main()
