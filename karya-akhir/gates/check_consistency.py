#!/usr/bin/env python3
"""Gate 2 (konsistensi): check that the whole Karya Akhir says the same thing everywhere.

Scope is the whole document, not one chapter: title, abstract and keywords, Bab 1-5, the appendix, the generated
figure specs and the Bab 4 figure texts (file list and term rules in consistency.yaml). Two kinds of checks:

1. Term rules (consistency.yaml `terms`): a non-canonical wording anywhere in scope is reported with file:line.
2. Cross-document checks (below): title <-> keywords, research questions <-> tujuan (count and concepts),
   unit of analysis and period, codes cited anywhere (N1-xx, K1-K9, P1/P2) exist where they are defined,
   chapter names in the sistematika match the chapter titles, citations in figure specs are argued in the text.

Usage (repo root):  .venv/bin/python karya-akhir/gates/check_consistency.py [--no-fail]
Writes notes/gates/konsistensi-<date>.md and prints a summary; exits 1 when an `error` remains.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CFG = yaml.safe_load((HERE / "consistency.yaml").read_text())
SEV_ORDER = {"error": 0, "warn": 1, "info": 2}
FINDINGS: list[dict] = []


def add(sev, rule, where, msg, excerpt=""):
    FINDINGS.append(dict(sev=sev, rule=rule, where=where, msg=msg, excerpt=excerpt.strip()[:220]))


# --- loading ---------------------------------------------------------------------------------------------
def flatten_json(obj, prefix=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from flatten_json(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from flatten_json(v, f"{prefix}[{i}]")
    elif isinstance(obj, str):
        yield prefix, obj


def load() -> dict[str, list[tuple[str, int, str]]]:
    """key -> [(relative path, line number, text)], comments removed."""
    out = {}
    for key, pattern in CFG["files"].items():
        rows = []
        for path in sorted(glob.glob(str(ROOT / pattern))):
            rel = str(Path(path).relative_to(ROOT))
            if path.endswith(".json"):
                for i, (k, v) in enumerate(flatten_json(json.load(open(path))), 1):
                    rows.append((f"{rel}#{k}", i, v))
                continue
            for n, line in enumerate(Path(path).read_text().splitlines(), 1):
                if path.endswith(".tex"):
                    line = re.sub(r"(?<!\\)%.*$", "", line)
                elif path.endswith((".yaml", ".yml")):
                    line = re.sub(r"^\s*#.*$", "", line)
                if line.strip():
                    rows.append((rel, n, line))
        out[key] = rows
    return out


DOC = load()


def lines(keys):
    keys = list(DOC) if keys == "all" else keys
    for k in keys:
        for rel, n, text in DOC.get(k, []):
            yield k, rel, n, text


def plain(s: str) -> str:
    for _ in range(3):
        s = re.sub(r"\\(?:f|bo|textit|textbf|emph|textcolor\{[^}]*\})\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\rev\{[^{}]*\}\{([^{}]*)\}", r"\1", s)  # penanda revisi: \rev{R-xx}{teks}
    s = s.replace("~", " ").replace("\\%", "%").replace("--", "–")
    return re.sub(r"\s+", " ", s).strip()


def tex_of(key: str) -> str:
    return "\n".join(t for _, _, t in DOC.get(key, []))


def braced(text: str, macro: str) -> str | None:
    i = text.find("\\" + macro + "{")
    if i < 0:
        return None
    j, depth = i + len(macro) + 2, 1
    start = j
    while j < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        j += 1
    return text[start:j - 1]


def section_items(key: str, label: str) -> list[str]:
    """\\item texts after \\label{label}, up to the next \\section; the sentences when the section has no list."""
    rows = DOC[key]
    idx = next((i for i, (_, _, t) in enumerate(rows) if f"\\label{{{label}}}" in t), None)
    if idx is None:
        return []
    items = []
    for _, _, t in rows[idx + 1:]:
        if re.match(r"\s*\\section\{", t):
            break
        m = re.match(r"\s*\\item\s+(.*)", t)
        if m:
            items.append(plain(m.group(1)))
    if not items:  # subbab berbentuk narasi (tanpa daftar butir): kalimat-kalimatnya menjadi butir
        for _, _, t in rows[idx + 1:]:
            if re.match(r"\s*\\section\{", t):
                break
            if t.strip() and not t.lstrip().startswith(("%", "\\begin", "\\end")):
                items.append(plain(t))
    return items


TRANSCRIPT_FROM = next((n for _, n, t in DOC.get("lampiran", []) if "appendix:transkripN1" in t), 10**9)


# --- 1. term rules -----------------------------------------------------------------------------------------
def check_terms():
    for r in CFG["terms"]:
        pat = re.compile(r["find"])
        allow = [re.compile(a) for a in r.get("allow", [])]
        for key, rel, n, t in lines(r.get("in", "all")):
            # Transkrip wawancara konfirmasi (Lampiran 4-7) memuat ucapan narasumber apa adanya (DECISIONS.md §6).
            if key == "lampiran" and n >= TRANSCRIPT_FROM:
                continue
            if pat.search(t) and not any(a.search(t) for a in allow):
                add(r.get("severity", "warn"), f"istilah:{r['id']}", f"{rel}:{n}",
                    f"pakai \"{r['use']}\" — {r['why']}", plain(t))


# --- 2. cross-document checks ----------------------------------------------------------------------------
def check_alignment():
    A = CFG["alignment"]
    settings, thesis = tex_of("settings"), tex_of("thesis")
    title = plain(braced(settings, "judul") or "").lower()
    for c in A["title_constructs"]:
        if c not in title:
            add("error", "judul", "karya-akhir/config/settings.tex", f"judul tidak memuat konstruk \"{c}\"", title)

    kw = plain(braced(thesis, "katakunci") or "").lower()
    for c in A["keywords_from_title"]:
        if c not in kw:
            add("warn", "kata-kunci", "karya-akhir/thesis.tex", f"kata kunci tidak memuat \"{c}\"", kw)

    rqs = section_items("bab1", "sec:pertanyaanPenelitian")
    tuj = section_items("bab1", "sec:tujuanPenelitian")
    where = "karya-akhir/src/01-body/bab1.tex"
    if len(rqs) != len(tuj):
        add("error", "pp-tujuan", where, f"{len(rqs)} pertanyaan penelitian tetapi {len(tuj)} tujuan")
    for i, (q, t) in enumerate(zip(rqs, tuj), 1):
        ql, tl = q.lower(), t.lower()
        for c in A["rq_tujuan_concepts"]:
            if c in ql and c not in tl:
                add("warn", "pp-tujuan", where, f"PP{i} menyebut \"{c}\", tujuan {i} tidak", t)
            if c in tl and c not in ql:
                add("warn", "pp-tujuan", where, f"tujuan {i} menyebut \"{c}\", PP{i} tidak", q)
    rel_word = A["association_word"]
    for label, text in [("judul", title)] + [(f"PP{i}", q.lower()) for i, q in enumerate(rqs, 1)] + \
                       [(f"tujuan {i}", t.lower()) for i, t in enumerate(tuj, 1)]:
        if "komposisi" in text and rel_word not in text:
            used = re.findall(r"\b(hubungan|keterkaitan|pengaruh|asosiasi)\b", text)
            add("warn", "kata-relasi", where if label != "judul" else "karya-akhir/config/settings.tex",
                f"{label} memakai \"{', '.join(sorted(set(used))) or '?'}\", bukan \"{rel_word}\"", text)
        for w in A["forbidden_relation_words"]:
            if re.search(rf"\b{w}\b", text) and "komposisi" in text:
                add("warn", "kata-relasi", where, f"{label} memakai \"{w}\" (menyiratkan sebab-akibat)", text)

    # unit of analysis and period, stated where the scope is defined
    scope = " ".join(section_items("bab1", "sec:ruangLingkup")).lower()
    if A["unit_of_analysis"].lower() not in scope:
        add("error", "unit-analisis", where, f"Ruang Lingkup tidak menyebut unit analisis \"{A['unit_of_analysis']}\"", scope)
    period_pat = re.compile(r"triwulan\s+\w+\s+(?:tahun\s+)?2024\W+(?:\w+\W+){0,3}?triwulan\s+\w+\s+(?:tahun\s+)?2026", re.I)
    period_allow = [re.compile(x) for x in A.get("period_allow", [])]
    for _, rel, n, t in lines("all"):
        if any(x.search(t) for x in period_allow):
            continue
        for m in period_pat.finditer(plain(t)):
            phrase = re.sub(r"\s+", " ", m.group(0)).lower()
            if phrase != A["period"].lower():
                add("warn", "periode", f"{rel}:{n}", f"periode ditulis \"{phrase}\"; baku: \"{A['period']}\"")

    # codes cited anywhere must exist where they are defined
    lamp = tex_of("lampiran")
    n1_defined = set(re.findall(r"\(N1-(\d\d)\)", lamp))
    k_defined = set(re.findall(r"^\s*(K\d+)\s*&", tex_of("bab3"), re.M))
    p_defined = set(re.findall(r"\\bo\{(P\d)\b", tex_of("bab2")))
    for key, rel, n, t in lines("all"):
        if key == "lampiran":
            continue
        for a_, b_ in re.findall(r"N1-(\d\d)(?:\s*(?:–|--|-)\s*N1-(\d\d))?", t):
            for x in range(int(a_), int(b_ or a_) + 1):
                if f"{x:02d}" not in n1_defined:
                    add("error", "kode-N1", f"{rel}:{n}", f"N1-{x:02d} dikutip tetapi tidak ada di transkrip Lampiran", plain(t))
        for a_, b_ in re.findall(r"\bK(\d+)(?:\s*(?:–|--)\s*K(\d+))?\b", t):
            for x in range(int(a_), int(b_ or a_) + 1):
                if f"K{x}" not in k_defined:
                    add("error", "kode-K", f"{rel}:{n}", f"K{x} dikutip tetapi tidak ada di Tabel panduan wawancara", plain(t))
        for p in re.findall(r"\bP(\d)\b", t):
            if f"P{p}" not in p_defined:
                add("error", "proposisi", f"{rel}:{n}", f"P{p} dikutip tetapi tidak didefinisikan di Subbab 2.4", plain(t))
    for p in A["propositions"]:
        if p not in p_defined:
            add("error", "proposisi", "karya-akhir/src/01-body/bab2.tex", f"{p} tidak didefinisikan di Subbab 2.4")
        used_in_bab3 = re.search(rf"\b{p}\b", tex_of("bab3"))
        if not used_in_bab3:
            add("warn", "proposisi", "karya-akhir/src/01-body/bab3.tex", f"{p} tidak dihubungkan ke model atau kriteria di Bab 3")

    # chapter names in the sistematika must match the chapter titles
    names = dict(re.findall(r"\\Var\{\\bab(\w+)\}\{([^}]*)\}", settings))
    num = {"Satu": 1, "Dua": 2, "Tiga": 3, "Empat": 4, "Lima": 5}
    expected = {num[k]: v.upper() for k, v in names.items() if k in num}
    for rel, n, t in DOC["bab1"]:
        m = re.search(r"BAB~\\ref\{bab:(\d)\}\s+(.+?)\\\\", t)
        if m and m.group(2).strip().upper() != expected.get(int(m.group(1)), "").upper():
            add("error", "sistematika", f"{rel}:{n}",
                f"Sistematika menyebut \"{m.group(2).strip()}\" untuk Bab {m.group(1)}, judul babnya \"{expected.get(int(m.group(1)))}\"")

    # citations used in generated figures must be argued in the chapters
    body = "\n".join(tex_of(k) for k in ("bab1", "bab2", "bab3", "bab4", "bab5"))
    body_keys = {k.strip() for grp in re.findall(r"\\(?:text|paren)cite\{([^}]*)\}", body) for k in grp.split(",")}
    for _, rel, n, t in lines(["diagrams"]):
        for grp in re.findall(r"(?:\\textcite\{([^}]*)\}|cite:\s*\[([^\]]*)\])", t):
            for k in ",".join(grp).split(","):
                k = k.strip()
                if k and k not in body_keys:
                    add("warn", "sitasi-gambar", f"{rel}:{n}", f"\"{k}\" dikutip di gambar tetapi tidak di teks bab")

    # chapter scope: a chapter may not reference labels defined in a later chapter (e.g. Bab 2 is literature only)
    defined = {}
    for key in ("bab1", "bab2", "bab3", "bab4", "bab5"):
        for lbl in re.findall(r"\\(?:UIlongtable)?label\{([^}]+)\}", tex_of(key)):
            defined[lbl] = key
    for src, later in A.get("chapter_scope", {}).items():
        for _, rel, n, t in lines([src]):
            for lbl in re.findall(r"\\(?:eq)?ref\{([^}]+)\}", t):
                if defined.get(lbl) in later or (lbl.startswith("bab:") and f"bab{lbl[4:]}" in later):
                    add("error", "lingkup-bab", f"{rel}:{n}",
                        f"merujuk \"{lbl}\" dari {defined.get(lbl, lbl)}; {src} tidak boleh memuat isi bab berikutnya", plain(t))

    # section scope: a file may not \ref a label inside, or cite a key cited in, a forbidden section
    # (e.g. Bab 1 never links to Subbab 2.2, Metode Pemilihan Literatur)
    chapter_of = {k: [t for _, _, t in DOC.get(k, [])] for k in ("bab1", "bab2", "bab3", "bab4", "bab5")}
    unit = re.compile(r"\s*\\(chapter|section)\*?\{")
    for src, secs in A.get("section_scope", {}).items():
        for sec in secs:
            home = next((k for k, ts in chapter_of.items() if any(f"\\label{{{sec}}}" in t for t in ts)), None)
            if home is None:
                add("warn", "lingkup-subbab", src, f"label \"{sec}\" tidak ditemukan; aturan section_scope tidak dapat diperiksa")
                continue
            ts = chapter_of[home]
            i = next(i for i, t in enumerate(ts) if f"\\label{{{sec}}}" in t)
            start = next((j for j in range(i, -1, -1) if unit.match(ts[j])), i)
            end = next((j for j in range(start + 1, len(ts)) if unit.match(ts[j])), len(ts))
            body = "\n".join(ts[start:end])
            labels = set(re.findall(r"\\(?:UIlongtable)?label\{([^}]+)\}", body)) | {sec}
            keys = {k.strip() for g in re.findall(r"\\(?:text|paren)?cites?\{([^}]*)\}", body)
                    for k in g.split(",") if k.strip()}
            for _, rel, n, t in lines([src]):
                hit = [l for l in re.findall(r"\\(?:eq)?ref\{([^}]+)\}", t) if l in labels]
                hit += [k.strip() for g in re.findall(r"\\(?:text|paren)?cites?\{([^}]*)\}", t)
                        for k in g.split(",") if k.strip() in keys]
                for h in hit:
                    add("error", "lingkup-subbab", f"{rel}:{n}",
                        f"merujuk \"{h}\" dari subbab {sec}; {src} tidak boleh bersandar pada subbab itu", plain(t))

    # open markers (informational)
    for kind in ("TODO (revisi)", "TODO (isi)", "TODO (konversi)"):
        count = 0
        for k, pattern in CFG["files"].items():
            for path in glob.glob(str(ROOT / pattern)):
                if path.endswith(".tex"):
                    count += Path(path).read_text().count(kind)
        if count:
            add("info", "penanda", "naskah", f"{count} penanda \"% {kind}\" masih terbuka")
    return rqs, tuj, title


# --- report ------------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-fail", action="store_true", help="exit 0 even when errors remain")
    args = ap.parse_args()
    check_terms()
    rqs, tuj, title = check_alignment()
    FINDINGS.sort(key=lambda f: (SEV_ORDER[f["sev"]], f["rule"], f["where"]))
    counts = {s: sum(f["sev"] == s for f in FINDINGS) for s in SEV_ORDER}
    today = dt.date.today().isoformat()
    out = ROOT / "notes" / "gates" / f"konsistensi-{today}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    md = [f"# Gate 2: konsistensi ({today})", "",
          f"Lingkup: {', '.join(CFG['files'])}. Hasil: **{counts['error']} error**, {counts['warn']} warn, {counts['info']} info.",
          "", "## Rantai inti yang dibandingkan", "", f"- Judul: {title}"]
    md += [f"- PP{i}: {q}" for i, q in enumerate(rqs, 1)] + [f"- Tujuan {i}: {t}" for i, t in enumerate(tuj, 1)]
    md += ["", "## Temuan", "", "| Tingkat | Aturan | Lokasi | Temuan | Kutipan |", "|---|---|---|---|---|"]
    for f in FINDINGS:
        esc = lambda s: s.replace("|", "\\|")
        md.append(f"| {f['sev']} | {f['rule']} | `{f['where']}` | {esc(f['msg'])} | {esc(f['excerpt'])} |")
    out.write_text("\n".join(md) + "\n")
    print(f"Gate 2 konsistensi: {counts['error']} error, {counts['warn']} warn, {counts['info']} info -> {out.relative_to(ROOT)}")
    for f in FINDINGS:
        if f["sev"] != "info":
            print(f"  [{f['sev']}] {f['rule']:16} {f['where']:48} {f['msg']}")
    sys.exit(1 if counts["error"] and not args.no_fail else 0)


if __name__ == "__main__":
    main()
