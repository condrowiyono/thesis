#!/usr/bin/env python3
"""DRAFT Gate 3 (keselarasan / alignment): do Bab 1, Bab 2 and Bab 3 form one chain?

Not wired into anything yet (plan: notes/rework/plan-gate.md). The chain is

    M (masalah, Bab 1) -> PP / Tujuan (Bab 1) -> T (teori/konsep, Bab 2) + C (mekanisme kandidat, Bab 2)
      -> P (proposisi, Bab 2 kerangka) -> E (elemen metode, Bab 3) -> R (hasil, Bab 4) -> S (simpulan, Bab 5)

The map of items and links lives in a YAML file (karya-akhir/gates/alignment.yaml once the author approves it).
Until then the map can be read from the first ```yaml fenced block of a Markdown file (plan-gate.md).
Every item names the LaTeX label where it lives (`where`) and a regex that must match there (`anchor`), so a
declared item that the text no longer contains is reported. Every declared link is also checked for visible
evidence in the text (a cite key or a term of the linked item inside the linking item's section), so "used"
means "used in the prose", not only "declared in YAML".

Usage (repo root):
  .venv/bin/python karya-akhir/gates/check_alignment_draft.py [--map PATH] [--out PATH] [--scenario kuantitatif] [--no-fail]
Exits 1 while an error remains (unless --no-fail).
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KA = ROOT / "karya-akhir"
CHAPTER_OF = {"masalah": "bab1", "pp": "bab1", "teori": "bab2", "mekanisme": "bab2", "proposisi": "bab2",
              "metode": "bab3", "hasil": "bab4", "simpulan": "bab5"}
SECTIONING = re.compile(r"^\s*\\(chapter|section|subsection|subsubsection)\*?\{")
LEVEL = {"chapter": 0, "section": 1, "subsection": 2, "subsubsection": 3}
FIND: list[tuple[str, str, str, str]] = []  # severity, rule, item, message


def add(sev, rule, item, msg):
    FIND.append((sev, rule, item, msg))


# --- loading ---------------------------------------------------------------------------------------------
def load_map(path: Path) -> dict:
    text = path.read_text()
    if path.suffix == ".md":
        m = re.search(r"```yaml\n(.*?)```", text, re.S)
        if not m:
            sys.exit(f"no ```yaml block in {path}")
        text = m.group(1)
    return yaml.safe_load(text)


def load_chapters(files: dict) -> dict[str, list[str]]:
    out = {}
    for key, rel in files.items():
        p = ROOT / rel
        out[key] = [re.sub(r"(?<!\\)%.*$", "", l) for l in p.read_text().splitlines()] if p.exists() else []
    return out


def plain(s: str) -> str:
    for _ in range(3):
        s = re.sub(r"\\(?:f|bo|textit|textbf|emph)\{([^{}]*)\}", r"\1", s)
    s = s.replace("~", " ").replace("--", "–")
    return re.sub(r"\s+", " ", s)


def scope(lines: list[str], label: str) -> str | None:
    """Text governed by \\label{label}: a sectioning unit up to the next unit of the same or higher level,
    or the float / longtable / equation that holds the label."""
    pat = re.compile(r"\\(?:UIlongtable)?label\{" + re.escape(label) + r"\}")
    idx = next((i for i, l in enumerate(lines) if pat.search(l)), None)
    if idx is None:
        return None
    if label.startswith(("sec:", "bab:", "appendix:")):
        start = next((i for i in range(idx, -1, -1) if SECTIONING.match(lines[i])), idx)
        lvl = LEVEL[SECTIONING.match(lines[start]).group(1)]
        end = next((j for j in range(start + 1, len(lines))
                    if SECTIONING.match(lines[j]) and LEVEL[SECTIONING.match(lines[j]).group(1)] <= lvl), len(lines))
        return "\n".join(lines[start:end])
    start = next((i for i in range(idx, -1, -1) if re.search(r"\\begin\{(table|figure|equation)|\\UIlongtablecaption", lines[i])), idx)
    end = next((j for j in range(idx, len(lines)) if re.search(r"\\end\{(table|figure|equation|UIlongtable)\}", lines[j])), idx)
    return "\n".join(lines[start:end + 1])


def cites(text: str) -> set[str]:
    return {k.strip() for g in re.findall(r"\\(?:text|paren)cites?\{([^}]*)\}", text) for k in g.split(",") if k.strip()}


# --- checks ----------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", default=str(HERE / "alignment.yaml"))
    ap.add_argument("--out", default=None, help="report path (default notes/gates/alignment-<date>.md)")
    ap.add_argument("--scenario", choices=["campuran", "kuantitatif"], default="campuran",
                    help="kuantitatif: drop method elements marked mixed_only and report what becomes orphaned")
    ap.add_argument("--no-fail", action="store_true")
    args = ap.parse_args()

    mp = load_map(Path(args.map))
    files = mp.get("files", {f"bab{i}": f"karya-akhir/src/01-body/bab{i}.tex" for i in range(1, 6)})
    doc = load_chapters(files)
    bib = set(re.findall(r"^@\w+\{([^,]+),", (KA / "config/references.bib").read_text(), re.M))
    items: dict[str, dict] = {}
    for kind in CHAPTER_OF:
        for iid, it in (mp.get(kind) or {}).items():
            it = dict(it or {})
            it["kind"] = kind
            items[iid] = it
    if args.scenario == "kuantitatif":
        dropped = [i for i, it in items.items() if it.get("mixed_only")]
        for i in dropped:
            items.pop(i)
        add("info", "skenario", "-", f"skenario kuantitatif: {', '.join(dropped) or 'tidak ada'} dikeluarkan")

    # 1. every item exists where the map says, in the right chapter, and its anchor matches there
    text_of: dict[str, str] = {}
    for iid, it in items.items():
        chap = CHAPTER_OF[it["kind"]]
        if it.get("status") == "pending":
            if not "".join(doc.get(chap, [])).strip() or not it.get("where"):
                add("info", "tertunda", iid, f"{it['kind']} {iid} belum ditulis ({chap})")
                continue
        wheres = it.get("where") or []
        wheres = [wheres] if isinstance(wheres, str) else wheres
        parts = []
        for w in wheres:
            found = [(k, s) for k in doc if (s := scope(doc[k], w)) is not None]
            if not found:
                add("error", "lokasi", iid, f"label \"{w}\" tidak ditemukan di naskah")
                continue
            k, s = found[0]
            if k != chap:
                add("error", "lingkup-bab", iid, f"{it['kind']} {iid} harus ada di {chap}, ditemukan di {k} ({w})")
            parts.append(s)
        text_of[iid] = plain("\n".join(parts))
        if parts and it.get("anchor") and not re.search(it["anchor"], text_of[iid]):
            add("error", "jangkar", iid, f"jangkar /{it['anchor']}/ tidak ditemukan di {', '.join(wheres)}")
        for key in it.get("keys", []):
            if key not in bib:
                add("warn", "kunci-bib", iid, f"\"{key}\" belum ada di references.bib (verifikasi Crossref lalu tambahkan)")
            elif parts and key not in cites("\n".join(parts)):
                add("warn", "kunci-bib", iid, f"\"{key}\" dicantumkan pada peta tetapi tidak dikutip di {', '.join(wheres)}")

    def evidence(src: str, dst: str) -> bool:
        """Is dst visibly present in src's text (a cite key, a term or the item code)?"""
        t, d = text_of.get(src, ""), items.get(dst, {})
        if not t:
            return True  # src pending or missing; already reported
        if any(k in cites(t) or re.search(rf"\b{k}\b", t) for k in d.get("keys", [])):
            return True
        if any(re.search(x, t, re.I) for x in d.get("terms", [])):
            return True
        return bool(re.search(rf"\b{re.escape(dst)}\b", t))

    def links(iid, field):
        v = items[iid].get(field) or []
        return [v] if isinstance(v, str) else v

    def ref_ok(iid, field, kinds):
        for dst in links(iid, field):
            if dst not in items:
                add("error", "rujukan", iid, f"{field}: {dst} tidak ada di peta" +
                    (" (dikeluarkan pada skenario ini)" if args.scenario == "kuantitatif" else ""))
            elif items[dst]["kind"] not in kinds:
                add("error", "rujukan", iid, f"{field}: {dst} bukan {'/'.join(kinds)}")

    of = lambda kind: [i for i, it in items.items() if it["kind"] == kind]
    for i in items:
        ref_ok(i, "pp", ["pp"]); ref_ok(i, "resolved_by", ["teori", "mekanisme"])
        ref_ok(i, "uses", ["teori", "mekanisme"]); ref_ok(i, "tests", ["proposisi"])
        ref_ok(i, "derived_from", ["teori", "mekanisme"]); ref_ok(i, "addresses", ["masalah"])
        ref_ok(i, "answers", ["proposisi", "pp"])

    users = lambda dst, field, kind: [e for e in of(kind) if dst in links(e, field)]

    # 2. every masalah: >=1 PP, resolved by >=1 T, addressed by >=1 E (E.addresses or via shared T)
    for m in of("masalah"):
        if not links(m, "pp"):
            add("error", "M-PP", m, "masalah tidak dipetakan ke PP mana pun")
        ts = links(m, "resolved_by")
        if not ts:
            add("error", "M-T", m, "masalah tidak diselesaikan teori Bab 2 mana pun (resolved_by kosong)")
        for t in ts:
            if t in items and not any(re.search(x, text_of.get(t, ""), re.I) for x in items[m].get("terms", [])) \
                    and items[m].get("terms"):
                add("warn", "M-T-bukti", m, f"{t} tidak menyebut istilah masalah {m} ({items[m]['terms']})")
        es = users(m, "addresses", "metode")
        if not es:
            add("error", "M-E", m, "masalah tidak ditangani elemen metode Bab 3 mana pun (addresses)")

    # 3. every theory / mechanism used by >=1 E, with visible evidence
    for t in of("teori") + of("mekanisme"):
        es = users(t, "uses", "metode")
        if not es:
            add("error", "T-E", t, f"{items[t]['kind']} Bab 2 tidak dipakai elemen metode Bab 3 mana pun")
        if not users(t, "resolved_by", "masalah") and not users(t, "derived_from", "proposisi"):
            add("warn", "T-M", t, "tidak menjawab masalah Bab 1 dan tidak menurunkan proposisi (latar saja?)")
    for e in of("metode"):
        for t in links(e, "uses"):
            if t in items and not evidence(e, t):
                add("warn", "E-T-bukti", e, f"menyatakan memakai {t}, tetapi teks {e} tidak mengutip/menyebutnya")

    # 4. every E traces to a PP and to a masalah
    for e in of("metode"):
        if not links(e, "pp") and not items[e].get("context_ok"):
            add("error", "E-PP", e, "elemen metode tidak menjawab PP mana pun (context_ok bila hanya konteks/masalah)")
        if not links(e, "uses") and not items[e].get("no_theory_ok"):
            add("warn", "E-T", e, "elemen metode tanpa dasar teori Bab 2 (beri no_theory_ok bila memang sengaja)")

    # 5. PP <-> Tujuan (count and concepts); every PP has a masalah and an E
    def items_after(lines, label):
        i = next((n for n, l in enumerate(lines) if f"\\label{{{label}}}" in l), None)
        out = []
        for l in lines[(i or 0) + 1:] if i is not None else []:
            if SECTIONING.match(l):
                break
            if (m := re.match(r"\s*\\item\s+(.*)", l)):
                out.append(plain(m.group(1)).lower())
        return out
    pps, tuj = items_after(doc["bab1"], mp.get("pp_label", "sec:pertanyaanPenelitian")), \
        items_after(doc["bab1"], mp.get("tujuan_label", "sec:tujuanPenelitian"))
    if len(pps) != len(tuj) or len(pps) != len(of("pp")):
        add("error", "PP-Tujuan", "PP", f"{len(pps)} PP di naskah, {len(tuj)} tujuan, {len(of('pp'))} PP di peta")
    for n, p in enumerate(sorted(of("pp")), 0):
        q, t = (pps[n] if n < len(pps) else ""), (tuj[n] if n < len(tuj) else "")
        for c in items[p].get("concepts", []):
            if not re.search(c, q, re.I):
                add("error", "PP-konsep", p, f"PP{n + 1} tidak memuat konsep /{c}/")
            if not re.search(c, t, re.I):
                add("error", "PP-konsep", p, f"Tujuan {n + 1} tidak memuat konsep /{c}/")
        if not users(p, "pp", "masalah"):
            add("error", "PP-M", p, "PP tidak berakar pada masalah Bab 1")
        if not users(p, "pp", "metode"):
            add("error", "PP-E", p, "PP tidak dijawab elemen metode Bab 3")

    # 6. propositions: defined in kerangka, derived from T, answer a PP, tested by >=1 E that names them
    for p in of("proposisi"):
        if not links(p, "derived_from"):
            add("error", "P-T", p, "proposisi tanpa dasar teori (derived_from)")
        if not links(p, "pp"):
            add("error", "P-PP", p, "proposisi tidak menjawab PP")
        es = users(p, "tests", "metode")
        if not es:
            add("error", "P-E", p, "proposisi tidak diuji elemen metode Bab 3 mana pun")
        for e in es:
            if text_of.get(e) and not re.search(rf"\b{p}\b", text_of[e]):
                add("warn", "P-E-bukti", e, f"menguji {p} menurut peta, tetapi teksnya tidak menyebut {p}")
        if not users(p, "answers", "hasil"):
            add("info", "P-R", p, "belum ada hasil Bab 4 yang menjawab proposisi ini")

    # 7. Bab 2 coverage: every Teori Terkait subsection and every Bab 2 cite key belongs to a T (no hidden theory)
    claimed_labels = {w for it in items.values() if it["kind"] in ("teori", "mekanisme", "proposisi")
                      for w in ([it.get("where")] if isinstance(it.get("where"), str) else it.get("where") or [])}
    for n, l in enumerate(doc["bab2"]):
        if re.match(r"\s*\\(sub)?section\{", l):
            lbl = next((re.search(r"\\label\{([^}]+)\}", x).group(1) for x in doc["bab2"][n:n + 3]
                        if re.search(r"\\label\{", x)), None)
            if lbl and lbl not in claimed_labels and lbl not in mp.get("bab2_structural_labels", []):
                add("warn", "bab2-tanpa-T", lbl, "subbab Bab 2 tidak dipetakan ke T/C/P mana pun (teori yatim?)")
    claimed_keys = {k for it in items.values() if it["kind"] in ("teori", "mekanisme") for k in it.get("keys", [])}
    claimed_keys |= set(mp.get("bab2_background_keys", []))
    for k in sorted(cites("\n".join(doc["bab2"])) - claimed_keys):
        add("warn", "bab2-kunci-tanpa-T", k, "dikutip di Bab 2 tetapi tidak termasuk T mana pun")
    for k in mp.get("slr_included", []):
        if k not in claimed_keys:
            add("error", "slr", k, "studi terpilih SLR tidak dipakai T mana pun")
        if k not in cites("\n".join(doc["bab2"])):
            add("error", "slr", k, "studi terpilih SLR tidak dikutip di Bab 2")

    # 8. probes: every K code of the interview guide is an E probe, and every declared probe exists
    k_def = set(re.findall(r"^\s*(K\d+)\s*&", "\n".join(doc["bab3"]), re.M))
    k_used = {k for e in of("metode") for k in links(e, "probes")}
    for k in sorted(k_def - k_used, key=lambda x: int(x[1:])):
        add("error", "K-E", k, "pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)")
    for k in sorted(k_used - k_def, key=lambda x: int(x[1:])):
        add("warn", "K-E", k, "probe di peta belum ada di Tabel panduan wawancara")

    # 9. downstream (Bab 4/5) once written
    for s in of("simpulan"):
        if not links(s, "answers"):
            add("error", "S-PP", s, "simpulan tidak menjawab PP")

    report(mp, items, users, links, args)


def report(mp, items, users, links, args):
    sev = {"error": 0, "warn": 1, "info": 2}
    FIND.sort(key=lambda f: (sev[f[0]], f[1], f[2]))
    counts = {s: sum(f[0] == s for f in FIND) for s in sev}
    today = dt.date.today().isoformat()
    out = Path(args.out) if args.out else ROOT / "notes/gates" / f"alignment-{today}.md"
    of = lambda kind: [i for i, it in items.items() if it["kind"] == kind]
    mark = lambda ok: "x" if ok else " "
    md = [f"# Gate 3: keselarasan ({today}, skenario {args.scenario})", "",
          f"Peta: `{args.map}`. Hasil: **{counts['error']} error**, {counts['warn']} warn, {counts['info']} info.", "",
          "## Masalah -> PP -> Teori -> Metode", "", "| M | Masalah | PP | Teori (resolved_by) | Elemen metode |", "|---|---|---|---|---|"]
    for m in of("masalah"):
        es = users(m, "addresses", "metode")
        md.append(f"| {m} | {items[m].get('text', '')} | {', '.join(links(m, 'pp')) or '**-**'} | "
                  f"{', '.join(links(m, 'resolved_by')) or '**-**'} | {', '.join(es) or '**-**'} |")
    tc = of("teori") + of("mekanisme")
    md += ["", "## Teori x elemen metode (x = dipakai)", "",
           "| T/C | " + " | ".join(of("metode")) + " | jumlah |", "|---|" + "---|" * (len(of("metode")) + 1)]
    for t in tc:
        row = [mark(t in links(e, "uses")) for e in of("metode")]
        n = row.count("x")
        md.append(f"| {t} {items[t].get('title', '')} | " + " | ".join(row) + f" | {n if n else '**0**'} |")
    md += ["", "## Proposisi", "", "| P | PP | Diturunkan dari | Diuji oleh | Hasil Bab 4 |", "|---|---|---|---|---|"]
    for p in of("proposisi"):
        md.append(f"| {p} | {', '.join(links(p, 'pp'))} | {', '.join(links(p, 'derived_from'))} | "
                  f"{', '.join(users(p, 'tests', 'metode')) or '**-**'} | {', '.join(r + (' (tertunda)' if items[r].get('status') == 'pending' else '') for r in users(p, 'answers', 'hasil')) or '**-**'} |")
    md += ["", "## Elemen metode", "", "| E | Elemen | PP | Teori | Proposisi | Probe | Hanya campuran |", "|---|---|---|---|---|---|---|"]
    for e in of("metode"):
        it = items[e]
        md.append(f"| {e} | {it.get('title', '')} | {', '.join(links(e, 'pp')) or '**-**'} | {', '.join(links(e, 'uses')) or '-'} | "
                  f"{', '.join(links(e, 'tests')) or '-'} | {', '.join(links(e, 'probes')) or '-'} | {'ya' if it.get('mixed_only') else ''} |")
    md += ["", "## Temuan", "", "| Tingkat | Aturan | Butir | Temuan |", "|---|---|---|---|"]
    md += [f"| {s} | {r} | {i} | {m.replace('|', '/')} |" for s, r, i, m in FIND]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md) + "\n")
    print(f"Gate 3 keselarasan ({args.scenario}): {counts['error']} error, {counts['warn']} warn, {counts['info']} info -> {out}")
    for s, r, i, m in FIND:
        if s != "info":
            print(f"  [{s}] {r:18} {i:24} {m}")
    sys.exit(1 if counts["error"] and not args.no_fail else 0)


if __name__ == "__main__":
    main()
