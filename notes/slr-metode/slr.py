"""SLR record pipeline: ingest database exports, deduplicate, build the screening workbook, compute kappa.

Exports go in notes/slr-metode/exports/, either flat as <database>_<strand>[n].<ext>
(semanticscholar_A.csv) or in one folder per database whose file names start with the strand
(scopus/A.csv, science_direct/a5-1.txt, ais/b.txt). Folder names: see FOLDERS.
Formats: RIS, BibTeX (.bib), CSV (Scopus, IEEE, generic), ScienceDirect plain-text export,
EndNote/Refer (.txt with %T lines, AIS eLibrary). The .txt format is detected from the content.

AIS eLibrary's %D is the upload date, not the publication year, so the year is inferred from the
conference slug in the URL (icis2022, hicss-55) or the journal volume, and journal years are checked
against Crossref (cached in ais_years.json).

    .venv/bin/python notes/slr-metode/slr.py ingest      # -> records.csv, screening.xlsx, counts.md
    .venv/bin/python notes/slr-metode/slr.py blind ta R2  # blind sheet for one reviewer -> blind/ta_R2.xlsx
    .venv/bin/python notes/slr-metode/slr.py merge ta R2  # read blind/ta_R2.xlsx (or .csv) back into screening.xlsx
    add --calib to blind/merge for the fixed 50-record calibration batch (calibration_ids.txt), or
    --part=k/n for part k of n of the remaining records
    .venv/bin/python notes/slr-metode/slr.py kappa ta     # agreement on the title/abstract stage
    .venv/bin/python notes/slr-metode/slr.py kappa ft     # agreement on the full-text stage

ingest never overwrites decisions: if screening.xlsx exists, decisions already typed are carried
over by record id.
"""
import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
EXPORTS = HERE / "exports"
RECORDS = HERE / "records.csv"
SHEET = HERE / "screening.xlsx"
COUNTS = HERE / "counts.md"
YEARS = range(2021, 2027)
DATABASES = ["scopus", "ieee", "acm", "sciencedirect", "aisel", "semanticscholar", "snowball"]
FOLDERS = {"scopus": "scopus", "ieee": "ieee", "acm": "acm", "science_direct": "sciencedirect",
           "sciencedirect": "sciencedirect", "ais": "aisel", "aisel": "aisel",
           "semanticscholar": "semanticscholar", "snowball": "snowball"}
AIS_YEARS = HERE / "ais_years.json"

REVIEWERS = ["R1", "R2", "AI"]   # R1 author, R2 team-mate or second agent, AI assistant screener
DECISION_COLS = [f"{r}_{f}" for r in REVIEWERS for f in ("decision", "code", "reason")]
STAGES = {"ta": "title_abstract", "ft": "full_text"}


# ---------------------------------------------------------------------------------------------
# parsers
# ---------------------------------------------------------------------------------------------
def parse_ris(text):
    recs, cur = [], defaultdict(list)
    for line in text.splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", line)
        if not m:
            continue
        tag, val = m.group(1), m.group(2).strip()
        if tag == "ER":
            recs.append(cur)
            cur = defaultdict(list)
        else:
            cur[tag].append(val)
    if cur:
        recs.append(cur)
    out = []
    for r in recs:
        g = lambda *tags: next((r[t][0] for t in tags if r.get(t)), "")
        out.append(dict(
            title=g("TI", "T1", "CT"),
            authors="; ".join(r.get("AU", []) + r.get("A1", [])),
            year=(g("PY", "Y1", "DA") or "")[:4],
            venue=g("T2", "JO", "JF", "BT", "J2"),
            doi=g("DO"),
            abstract=g("AB", "N2"),
            keywords="; ".join(r.get("KW", [])),
            doctype=g("TY"),
            url=g("UR"),
        ))
    return out


def parse_bib(text):
    out = []
    for entry in re.split(r"\n(?=@)", "\n" + text):
        m = re.match(r"\s*@(\w+)\s*\{", entry)
        if not m:
            continue
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|\"[^\"]*\"|\d+)", entry):
            fields[fm.group(1).lower()] = fm.group(2).strip("{}\"").replace("{", "").replace("}", "")
        out.append(dict(
            title=fields.get("title", ""),
            authors=fields.get("author", "").replace(" and ", "; "),
            year=fields.get("year", "")[:4],
            venue=fields.get("journal") or fields.get("booktitle") or fields.get("journaltitle", ""),
            doi=fields.get("doi", ""),
            abstract=fields.get("abstract", ""),
            keywords=fields.get("keywords", ""),
            doctype=m.group(1).lower(),
            url=fields.get("url", ""),
        ))
    return out


CSV_MAP = {   # canonical field -> candidate column names (Scopus, IEEE, generic)
    "title": ["Title", "Document Title", "title"],
    "authors": ["Authors", "Author full names", "authors"],
    "year": ["Year", "Publication Year", "year"],
    "venue": ["Source title", "Publication Title", "venue"],
    "doi": ["DOI", "doi"],
    "abstract": ["Abstract", "abstract"],
    "keywords": ["Author Keywords", "keywords"],
    "keywords2": ["Index Keywords", "IEEE Terms", "INSPEC Controlled Terms"],
    "doctype": ["Document Type", "Document Identifier", "doctype"],
    "url": ["Link", "PDF Link", "url"],
}


def parse_csv(text):
    rows = list(csv.DictReader(text.splitlines()))
    out = []
    for row in rows:
        row = {k.strip("﻿ \""): v for k, v in row.items() if k}
        g = lambda f: next((row[c] for c in CSV_MAP[f] if row.get(c)), "")
        kw = "; ".join(x for x in (g("keywords"), g("keywords2")) if x)
        out.append(dict(title=g("title"), authors=g("authors"), year=g("year")[:4], venue=g("venue"),
                        doi=g("doi"), abstract=g("abstract"), keywords=kw, doctype=g("doctype"), url=g("url")))
    return out


def parse_sd_text(text):
    """ScienceDirect 'Export citation to text': one record per blank-line-separated block."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        head = [l for l in lines if not re.match(r"^(Abstract|Keywords):", l)]
        get = lambda pref: next((l[len(pref):].strip() for l in lines if l.startswith(pref)), "")
        year = next((l.rstrip(",") for l in head if re.fullmatch(r"\d{4},?", l)), "")
        doi = next((re.sub(r"[.,]$", "", l) for l in head if "doi.org/" in l), "")
        out.append(dict(
            title=head[1].rstrip(",") if len(head) > 1 else "",
            authors=head[0].rstrip(","),
            year=year,
            venue=head[2].rstrip(",") if len(head) > 2 else "",
            doi=doi, abstract=get("Abstract:"), keywords=get("Keywords:"),
            doctype="", url=next((l.strip("()") for l in head if "sciencedirect.com" in l), ""),
        ))
    return out


AIS_JOURNAL_OFFSET = {   # publication year = volume + offset (volume 1 year - 1)
    "misq": 1976, "jais": 1999, "cais": 1998, "jit": 1985, "ajis": 1992, "ijispm": 2012,
    "jise": 1989, "sjis": 1988, "thci": 2008, "pajais": 2008, "misqe": 2001, "trr": 2014,
    "bise": 1958,
}
AIS_NON_PAPERS = {"institutedirectory", "homepage_gallery", "digitalacademy", "misq_gallery"}


def parse_refer(text):
    """EndNote/Refer export (%T title, %A author, %B source, %D date, %V volume, %U url, %X abstract)."""
    out = []
    for block in re.split(r"\n\s*\n(?=%)", text.strip()):
        tags = defaultdict(list)
        for line in block.splitlines():
            m = re.match(r"^%(\S)\s?(.*)$", line)
            if m:
                tags[m.group(1)].append(m.group(2).strip())
            elif tags.get("X") and line.strip():
                tags["X"][-1] += " " + line.strip()
        if not tags.get("T"):
            continue
        url = tags.get("U", [""])[0]
        out.append(dict(
            title=tags["T"][0], authors="; ".join(tags.get("A", [])),
            year="", year_upload=(tags.get("D", [""])[0])[:4],
            venue=tags.get("B", tags.get("J", [""]))[0], doi="",
            abstract=" ".join(tags.get("X", [])), keywords="; ".join(tags.get("K", [])),
            doctype="", url=url, volume=tags.get("V", [""])[0],
        ))
    return out


def ais_year(r, cache):
    """Return (year, source) for an AIS eLibrary record."""
    m = re.match(r"https?://aisel\.aisnet\.org/([^/]+)/", r.get("url", ""))
    slug = m.group(1) if m else ""
    if slug in AIS_NON_PAPERS:
        return "", "not a paper"
    if mh := re.match(r"hicss-(\d+)", slug):
        return str(1967 + int(mh.group(1))), "slug"
    if my := re.search(r"(19|20)\d{2}", slug):
        return my.group(0), "slug"
    if mb := re.search(r"\((19|20)\d{2}\)", r.get("venue", "")):
        return mb.group(0).strip("()"), "source"
    key = norm_title(r["title"])
    if key in cache:
        return cache[key], "crossref"
    vol = re.search(r"/vol(\d+)/", r.get("url", ""))
    if vol and slug in AIS_JOURNAL_OFFSET:
        v = int(vol.group(1))
        return str(v if v > 1900 else v + AIS_JOURNAL_OFFSET[slug]), "volume"
    return "", "unknown"


def crossref_years(titles):
    """Look up publication years for AIS journal records; cached so it runs once."""
    import json, time, urllib.parse, urllib.request
    cache = json.loads(AIS_YEARS.read_text()) if AIS_YEARS.exists() else {}
    todo = [t for t in titles if norm_title(t) not in cache]
    for i, t in enumerate(todo):
        url = ("https://api.crossref.org/works?rows=3&select=title,issued&query.bibliographic="
               + urllib.parse.quote(t))
        try:
            items = json.load(urllib.request.urlopen(urllib.request.Request(
                url, headers={"User-Agent": "thesis-slr/1.0"}), timeout=30))["message"]["items"]
        except Exception:
            continue
        for it in items:
            if norm_title((it.get("title") or [""])[0]) == norm_title(t):
                cache[norm_title(t)] = str(it["issued"]["date-parts"][0][0])
                break
        if i % 20 == 19:
            AIS_YEARS.write_text(json.dumps(cache, indent=1))
        time.sleep(0.2)
    AIS_YEARS.write_text(json.dumps(cache, indent=1))
    return cache


# Concept blocks of search-strings.md, used to re-apply the string where a database's own
# Boolean handling failed (AIS eLibrary returned near-unfiltered lists).
BLOCK_E = ["effort estimation", "cost estimation", "estimation error", "estimation accuracy",
           "estimation bias", "effort overrun", "cost overrun", "actual effort"]
BLOCK_G = ["global software", "distributed", "offshore", "multi site", "multisite", "time zone",
           "cross team", "virtual team", "geographically dispersed"]
BLOCK_M = ["regression", "correlation", "statistical model", "mixed effects", "multilevel",
           "error measure", "accuracy measure", "bias measure", "estimation bias"]
BLOCK_D = ["software", "information system"]
# Every record is checked against the full string on title/abstract/keywords only (Kitchenham's
# TAK fields). Needed because IEEE "All Metadata" also matches index terms and venue names, the
# ScienceDirect split drops the domain block in A1/A2/A5, and AIS ignored the Boolean query.
# AIS is IS by definition, so block D is not required there.
NO_DOMAIN_BLOCK = {"aisel"}


def matches(text, terms):
    t = " " + re.sub(r"[^a-z0-9]+", " ", text.lower()) + " "
    return any(" " + term in t for term in terms)   # prefix match: "virtual team" also hits "virtual teams"


def strands_matched(r):
    """Strands whose string (E AND D AND G, or E AND D AND M) the record meets on title/abstract/keywords."""
    text = " ".join((r.get("title", ""), r.get("abstract", ""), r.get("keywords", "")))
    if not matches(text, BLOCK_E):
        return []
    if r["database"] not in NO_DOMAIN_BLOCK and not matches(text, BLOCK_D):
        return []
    return [st for st, block in (("A", BLOCK_G), ("B", BLOCK_M)) if matches(text, block)]


def parse_txt(text):
    head = text.lstrip("\ufeff \n")[:200]
    if head.startswith("%"):
        return parse_refer(text)
    if re.match(r"TY  -", head):
        return parse_ris(text)
    return parse_sd_text(text)


PARSERS = {".ris": parse_ris, ".txt": parse_txt, ".nbib": parse_ris, ".bib": parse_bib, ".csv": parse_csv}


# ---------------------------------------------------------------------------------------------
# normalisation and deduplication
# ---------------------------------------------------------------------------------------------
def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", d)
    return d.rstrip(".")


def norm_title(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def ingest():
    files = sorted(p for p in EXPORTS.rglob("*") if p.is_file() and p.suffix.lower() in PARSERS)
    if not files:
        sys.exit(f"no exports in {EXPORTS}")
    raw, per_file = [], []
    for p in files:
        rel = p.relative_to(EXPORTS)
        if len(rel.parts) > 1:
            db = FOLDERS.get(rel.parts[0].lower())
            strand = p.stem[:1].upper()
        else:
            m = re.match(r"^([a-z]+)_([AB])", p.stem)
            db, strand = (m.group(1), m.group(2)) if m else (None, None)
        if db not in DATABASES or strand not in ("A", "B"):
            sys.exit(f"cannot tell database/strand of {rel}: folder in {sorted(FOLDERS)}, file name starting with A or B")
        recs = PARSERS[p.suffix.lower()](p.read_text(encoding="utf-8-sig", errors="replace"))
        for k, r in enumerate(recs):
            r.update(database=db, strand=strand, source_file=str(rel), src=f"{rel}#{k}")
        raw += recs
        per_file.append((str(rel), db, strand, len(recs)))

    # AIS eLibrary: infer the publication year (its %D is the upload date)
    ais = [r for r in raw if r["database"] == "aisel"]
    if ais:
        journal = [r["title"] for r in ais
                   if ais_year(r, {})[1] in ("volume", "unknown")]
        cache = crossref_years(journal)
        for r in ais:
            r["year"], r["year_source"] = ais_year(r, cache)

    n_post = Counter()
    kept = []
    for r in raw:
        hit = strands_matched(r)
        if not hit:
            n_post[r["database"]] += 1
            continue
        for st in hit:                 # the record counts for every strand whose string it meets
            kept.append({**r, "strand": st})
    raw_all, raw = raw, kept

    df = pd.DataFrame(raw).fillna("")
    for c in ("year_source", "year_upload", "volume"):
        if c not in df:
            df[c] = ""
    n_raw = len(raw_all)
    unknown = df[(df["database"] == "aisel") & (df["year"] == "")]
    if len(unknown):
        unknown[["title", "url", "year_source", "year_upload"]].to_csv(HERE / "ais_year_unknown.csv", index=False)
    df["doi"] = df["doi"].map(norm_doi)
    df["year_num"] = pd.to_numeric(df["year"], errors="coerce")
    out_of_range = df[~df["year_num"].isin(YEARS)]
    df = df[df["year_num"].isin(YEARS)].copy()
    df["tkey"] = df["title"].map(norm_title)
    df = df[df["tkey"] != ""]

    # group duplicates: same DOI, or same normalised title + year
    groups, key_to_gid = [], {}
    for idx, r in df.iterrows():
        keys = [k for k in (("doi", r["doi"]) if r["doi"] else None, ("t", r["tkey"], int(r["year_num"]))) if k]
        gid = next((key_to_gid[k] for k in keys if k in key_to_gid), None)
        if gid is None:
            gid = len(groups)
            groups.append([])
        groups[gid].append(idx)
        for k in keys:
            key_to_gid[k] = gid

    merged = []
    for members in groups:
        sub = df.loc[members]
        best = sub.loc[sub["abstract"].str.len().idxmax()]          # keep the record with the longest abstract
        rec = {c: best[c] for c in ("title", "authors", "year", "venue", "doi", "abstract", "keywords", "doctype", "url")}
        rec["year"] = str(int(best["year_num"]))
        rec["databases"] = "; ".join(sorted(set(sub["database"])))
        rec["strands"] = "; ".join(sorted(set(sub["strand"])))
        rec["n_hits"] = len(sub)
        merged.append(rec)

    out = pd.DataFrame(merged).sort_values(["title"]).reset_index(drop=True)
    out.insert(0, "id", [record_id(r) for _, r in out.iterrows()])
    # make ids unique
    dup = out["id"].duplicated(keep=False)
    if dup.any():
        out.loc[dup, "id"] = out.loc[dup, "id"] + "-" + out[dup].groupby("id").cumcount().astype(str)
    out.to_csv(RECORDS, index=False)
    write_sheet(out)
    # a record meeting both strand strings appears twice in df; count source records, not rows
    write_counts(per_file, n_raw, n_post, out_of_range.drop_duplicates("src"), df["src"].nunique(), out)
    print(f"{n_raw} records read, {sum(n_post.values())} removed by the title/abstract/keyword check, "
          f"{out_of_range['src'].nunique()} outside 2021-2026, {df['src'].nunique()} in range, "
          f"{len(out)} after deduplication -> {SHEET.name}, {COUNTS.name}")


def record_id(r):
    first = re.split(r"[,;\s]+", (r["authors"] or "anon").strip())[0]
    first = norm_title(first).replace(" ", "")[:12] or "anon"
    word = next((w for w in norm_title(r["title"]).split() if len(w) > 3), "x")
    return f"{first}{r['year']}{word[:8]}"


# ---------------------------------------------------------------------------------------------
# workbook
# ---------------------------------------------------------------------------------------------
def write_sheet(df):
    old = {}
    if SHEET.exists():
        for stage in STAGES:
            try:
                old[stage] = pd.read_excel(SHEET, sheet_name=stage, dtype=str).fillna("").set_index("id")
            except ValueError:
                pass
    with pd.ExcelWriter(SHEET, engine="openpyxl") as xw:
        base = df[["id", "title", "abstract", "keywords", "venue", "year", "doi", "databases", "strands"]]
        for stage in STAGES:
            s = base.copy()
            for c in DECISION_COLS + ["final", "final_code", "note"]:
                s[c] = ""
            if stage in old:
                for c in DECISION_COLS + ["final", "final_code", "note"]:
                    if c in old[stage].columns:
                        s[c] = s["id"].map(old[stage][c]).astype(object).fillna("")
            if stage == "ft":       # full text only for records included at title/abstract
                inc = set(base["id"]) if "ta" not in old else set(old["ta"].index[old["ta"]["final"].str.lower() == "include"])
                s = s[s["id"].isin(inc)] if "ta" in old else s.iloc[0:0]
            s.to_excel(xw, sheet_name=stage, index=False)
        pd.DataFrame({
            "code": ["I1", "I2", "I3", "E1", "E2", "E3", "E4", "E5"],
            "criterion": [
                "Peer-reviewed primary study, journal or conference, English, 2021-2026",
                "IS or SE domain: software development or IS work, published in an IS/SE (or computing) venue",
                "A: estimation error/overrun related to team distribution or cross-team work; "
                "B: estimated and actual effort with a measurement or statistical analysis of the gap",
                "Full text not obtainable",
                "Pure prediction benchmark of estimation techniques, no analysis of what explains the deviation",
                "Outside IS/SE (construction, energy, health, general project management)",
                "Grey literature (thesis, preprint): background only",
                "Secondary study (SLR, mapping): snowballing seed, not primary evidence",
            ]}).to_excel(xw, sheet_name="criteria", index=False)
        pd.DataFrame({"field": ["decision", "code", "reason"],
                      "values": ["include | exclude | unsure",
                                 "criterion code that decided it (E2, E3, I3 …)",
                                 "one line; for full text, cite the page"]}).to_excel(xw, sheet_name="howto", index=False)


def write_counts(per_file, n_raw, n_post, oor, n_in, out):
    lines = ["# SLR record counts", "", "| File | Database | Strand | Records |", "|---|---|---|---|"]
    lines += [f"| {f} | {d} | {s} | {n} |" for f, d, s, n in per_file]
    by_db = Counter(d for _, d, _, n in per_file for _ in range(n))
    lines += ["", f"- Records retrieved: {n_raw} ({', '.join(f'{k} {v}' for k, v in by_db.items())})",
              f"- Removed by checking the full search string on title/abstract/keywords only: "
              + (", ".join(f"{k} {v}" for k, v in n_post.items()) or "none"),
              f"- Outside 2021-2026 or year unknown (removed): {len(oor)} ("
              + ", ".join(f"{k} {v}" for k, v in oor["database"].value_counts().items()) + ")",
              f"- Duplicates removed: {n_in - len(out)}",
              f"- Unique records for title/abstract screening: {len(out)}",
              f"- Of which found by strand A only / B only / both: "
              f"{(out['strands'] == 'A').sum()} / {(out['strands'] == 'B').sum()} / {(out['strands'] == 'A; B').sum()}"]
    COUNTS.write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------------------------------------
# agreement
# ---------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------
# blind sheets per reviewer
# ---------------------------------------------------------------------------------------------
BLIND = HERE / "blind"
BLIND_COLS = ["id", "title", "abstract", "keywords", "venue", "year", "doi"]


CALIB = HERE / "calibration_ids.txt"


def calibration_ids(n=50, seed=20261102):
    """Fixed random sample for the calibration round, stratified by strand; written once."""
    if CALIB.exists():
        return CALIB.read_text().split()
    s = pd.read_excel(SHEET, sheet_name="ta", dtype=str).fillna("")
    share = s["strands"].value_counts(normalize=True)
    ids = []
    for st, frac in share.items():
        k = max(1, round(n * frac))
        ids += s[s["strands"] == st].sample(n=min(k, (s["strands"] == st).sum()), random_state=seed)["id"].tolist()
    ids = ids[:n]
    CALIB.write_text("\n".join(ids) + "\n")
    return ids


def blind(stage, reviewer, calib=False, part=None, nparts=1):
    """Blind sheet for one reviewer: the calibration batch, or part k of n of the remaining records."""
    s = pd.read_excel(SHEET, sheet_name=stage, dtype=str).fillna("")
    if calib:
        s = s[s["id"].isin(calibration_ids())]
    elif part is not None:
        rest = s[~s["id"].isin(calibration_ids())].reset_index(drop=True)
        s = rest[rest.index % nparts == part - 1]
    b = s[BLIND_COLS].copy()
    for f in ("decision", "code", "reason"):
        b[f] = ""
    BLIND.mkdir(exist_ok=True)
    out = BLIND / f"{stage}{'_calib' if calib else ''}{f'_part{part}' if part else ''}_{reviewer}.xlsx"
    if out.exists():
        sys.exit(f"{out.name} exists; merge it or delete it first")
    with pd.ExcelWriter(out, engine="openpyxl") as xw:
        b.to_excel(xw, sheet_name=stage, index=False)
        pd.read_excel(SHEET, sheet_name="criteria").to_excel(xw, sheet_name="criteria", index=False)
        pd.read_excel(SHEET, sheet_name="howto").to_excel(xw, sheet_name="howto", index=False)
    print(f"{len(b)} records -> {out}")


def merge(stage, reviewer, calib=False, part=None, nparts=1):
    tag = f"{stage}{'_calib' if calib else ''}{f'_part{part}' if part else ''}_{reviewer}"
    src = next((p for p in (BLIND / f"{tag}.csv", BLIND / f"{tag}.xlsx") if p.exists()), None)
    if src is None:
        sys.exit(f"no blind/{tag}.xlsx or .csv")
    b = (pd.read_excel(src, dtype=str) if src.suffix == ".xlsx" else pd.read_csv(src, dtype=str, comment="#")).fillna("")
    b["decision"] = b["decision"].str.strip().str.lower()
    bad = b[~b["decision"].isin(["", "include", "exclude", "unsure"])]
    if len(bad):
        sys.exit(f"invalid decisions for ids {bad['id'].tolist()[:10]}")
    sheets = pd.read_excel(SHEET, sheet_name=None, dtype=str)
    s = sheets[stage].fillna("")
    m = b.set_index("id")
    for f in ("decision", "code", "reason"):
        new = s["id"].map(m[f]).astype(object).fillna("")
        s[f"{reviewer}_{f}"] = new.where(new != "", s[f"{reviewer}_{f}"])
    sheets[stage] = s
    with pd.ExcelWriter(SHEET, engine="openpyxl") as xw:
        for name, df in sheets.items():
            df.to_excel(xw, sheet_name=name, index=False)
    done = (b["decision"] != "").sum()
    print(f"merged {done} decisions from {src.name} into {SHEET.name} ({stage}, {reviewer})")


def cohen_kappa(a, b):
    labels = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[l] * cb[l] for l in labels) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0, po


def kappa(stage):
    s = pd.read_excel(SHEET, sheet_name=stage, dtype=str).fillna("")
    for x, y in (("R1", "R2"), ("R1", "AI"), ("R2", "AI")):
        both = s[(s[f"{x}_decision"] != "") & (s[f"{y}_decision"] != "")]
        if both.empty:
            print(f"{x} vs {y}: no overlap yet")
            continue
        # 'unsure' counts as include (send to the next stage), the usual conservative rule
        f = lambda v: "include" if v.strip().lower() in ("include", "unsure") else "exclude"
        k, po = cohen_kappa(both[f"{x}_decision"].map(f).tolist(), both[f"{y}_decision"].map(f).tolist())
        print(f"{x} vs {y}: n={len(both)}  agreement={po:.2f}  kappa={k:.2f}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "ingest":
        ingest()
    elif cmd == "kappa" and len(sys.argv) > 2 and sys.argv[2] in STAGES:
        kappa(sys.argv[2])
    elif cmd in ("blind", "merge") and len(sys.argv) > 3 and sys.argv[2] in STAGES and sys.argv[3] in REVIEWERS:
        part = next((a.split("=")[1] for a in sys.argv if a.startswith("--part=")), None)
        k, n = (int(x) for x in part.split("/")) if part else (None, 1)
        (blind if cmd == "blind" else merge)(sys.argv[2], sys.argv[3], calib="--calib" in sys.argv, part=k, nparts=n)
    else:
        sys.exit(__doc__)
