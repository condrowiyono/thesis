"""Build the working tables in data/interim/ from the raw PMP/Jira export.

Two stages:

  pivot   Read the July 2026 export (raw/pmp_okr_data/) and save what the new export lacks, keyed by
          Jira key: the project workflow status and the developer/tester assignee lists.
          Output: interim/pivot_ekspor_lama.csv. Run once, before the old export is removed.

  build   Read raw/export-20261204/ and the pivot table, keep cycles up to 2026/Q2, take the project
          status from the December 2026 PMP status query (raw/status-pmp-20261204/, the projects with an
          estimate and a realisasi) and otherwise from the pivot, fill missing assignees from the pivot,
          clean assignees against the current membership, and write:
            interim/okr_epic_2024Q3_2026Q2.csv   one row per project x Epic, with added columns
            interim/status_belum_ada.csv         projects with no status yet (to query by hand)
            interim/assignee_dibuang.csv         assignee entries dropped by the cleaning

  jira    Read the Jira changelog of the Epics and their Tasks (raw/jira-20261204/) and write one row per Epic
          to interim/jira_epic.csv:
            epic_start, epic_span   first entry into Developing (or a later status) and the working days from
                                    there to the first entry into UAT (or later) of the Epic
            n_task, n_task_dev      Tasks of the Epic, and those that ever entered Developing
            inprog, effort, resol   the three proxies of Tawosi et al. (2022), summed over the Tasks of the Epic:
                                    In-Progress Time (time in Developing), Effort Time (time in Developing,
                                    1st/2nd Review, Integration and Testing) and Resolution Time (from creation to
                                    the first entry into UAT Deployment or later; summed over the n_task_resol
                                    Tasks that reached it)
            n_task_bulk             Tasks with a day of three or more status changes
            total_last_change       last change of Total BE/DE, FE or QA Effort (empty: never changed after
                                    the Epic was created)
            total_fixed             1 if no Total field changed on or after epic_start (realisasi stayed the
                                    value planned before development), 0 if one did, empty if no epic_start
            be_first_is_estimate    1 if the first Total BE/DE value equals Estimate Dev Effort at that time
          Working days count the 24 hours of Monday to Friday; all times are +0800. A Task still in a
          status at the end of the pull counts up to the end of the day of the pull's latest change.

Assignee cleaning (current membership, raw/export-20261204/2_membership.csv):
  an e-mail matches the member e-mail exactly, otherwise its local part (before "@");
  a name from the old export matches a member name exactly (case-insensitive), otherwise a local part.
  A match is kept only when every candidate person has one known site; otherwise the entry is dropped.

Usage:
  .venv/bin/python data/build_interim.py pivot
  .venv/bin/python data/build_interim.py build
  .venv/bin/python data/build_interim.py jira
"""

import ast
import collections
import csv
import glob
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent
RAW_OLD = DATA / "raw" / "pmp_okr_data"
RAW_NEW = DATA / "raw" / "export-20261204"
RAW_STATUS = DATA / "raw" / "status-pmp-20261204" / "1_status_pmp.csv"
RAW_JIRA = DATA / "raw" / "jira-20261204"
INTERIM = DATA / "interim"
PIVOT = INTERIM / "pivot_ekspor_lama.csv"
LAST_CYCLE = "2026/Q2"


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(path, header, rows):
    INTERIM.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def split_old(value):
    """Old export lists: 'a; b' (names or e-mail local parts), sometimes '[]'."""
    if not value or value == "[]":
        return []
    return [x.strip() for x in value.split(";") if x.strip()]


def split_new(value):
    """New export lists: Python-style list of e-mails, e.g. "['a@x', 'b@y']"."""
    if not value:
        return []
    return [str(x).strip() for x in ast.literal_eval(value) if str(x).strip()]


# --------------------------------------------------------------------------- pivot

def pivot():
    rows = []
    for p in sorted(glob.glob(str(RAW_OLD / "*" / "*" / "okr_projects_jira.csv"))):
        quarter = Path(p).parent.name                      # e.g. 2025Q3
        cycle = quarter[:4] + "/" + quarter[4:]            # -> 2025/Q3
        for r in read(p):
            rows.append([r["Team ID"], cycle, r["Project Name"], r["Related JIRA"], r["Jira Key"],
                         r["Status"], "; ".join(split_old(r["Dev List"])), "; ".join(split_old(r["QA List"]))])
    write(PIVOT, ["team_id", "cycle", "project_name", "related_jira", "jira_key", "status",
                  "dev_list", "qa_list"], rows)
    print(f"pivot: {len(rows)} rows -> {PIVOT.relative_to(DATA)}")


# --------------------------------------------------------------------------- build

class Members:
    def __init__(self, rows):
        self.by_email = collections.defaultdict(set)
        self.by_local = collections.defaultdict(set)
        self.by_name = collections.defaultdict(set)
        self.site = collections.defaultdict(set)
        for r in rows:
            email = r["email"].strip().lower()
            if not email:
                continue
            self.by_email[email].add(email)
            self.by_local[email.split("@")[0]].add(email)
            if r["name"].strip():
                self.by_name[r["name"].strip().lower()].add(email)
            if r["location"].strip():
                self.site[email].add(r["location"].strip())

    def match(self, entry):
        """Return (canonical e-mail, site) or None."""
        e = entry.strip().lower()
        for cands in (self.by_email.get(e), self.by_local.get(e.split("@")[0]) if "@" in e else None,
                      self.by_name.get(e), self.by_local.get(e)):
            if not cands:
                continue
            sites = set().union(*(self.site[c] for c in cands))
            if all(self.site[c] for c in cands) and len(sites) == 1:
                return sorted(cands)[0], sites.pop()
            return None                                    # ambiguous or site unknown
        return None


def build():
    if not PIVOT.exists():
        sys.exit("run 'pivot' first")
    epic = [r for r in read(RAW_NEW / "1_okr_epic.csv") if r["Cycle"] <= LAST_CYCLE]
    members = Members(read(RAW_NEW / "2_membership.csv"))
    old = read(PIVOT)

    # status lookups, most recent cycle wins
    old.sort(key=lambda r: r["cycle"])
    st_name, st_related, st_key = {}, {}, {}
    lists_key = collections.defaultdict(lambda: (set(), set()))
    for r in old:
        if r["status"]:
            st_name[(r["team_id"], r["cycle"], r["project_name"])] = r["status"]
            if r["related_jira"]:
                st_related[r["related_jira"]] = r["status"]
            if r["jira_key"]:
                st_key[r["jira_key"]] = r["status"]
        if r["jira_key"]:
            lists_key[r["jira_key"]][0].update(split_old(r["dev_list"]))
            lists_key[r["jira_key"]][1].update(split_old(r["qa_list"]))

    # project status: the December 2026 PMP query, else (pivot) same team+cycle+name, else Related JIRA,
    # else any Epic key of the project
    st_pmp = {r["Project ID"]: r["Status"] for r in read(RAW_STATUS) if r["Status"]} if RAW_STATUS.exists() else {}
    keys_of = collections.defaultdict(set)
    for r in epic:
        if r["Jira Key"]:
            keys_of[r["Project ID"]].add(r["Jira Key"])
    status_of = {}
    for r in epic:
        pid = r["Project ID"]
        if pid in status_of:
            continue
        s, how = st_pmp.get(pid), "pmp_desember"
        if not s:
            s, how = st_name.get((r["Team ID"], r["Cycle"], r["Project Name"])), "nama"
        if not s and r["Related JIRA"]:
            s, how = st_related.get(r["Related JIRA"]), "related_jira"
        if not s:
            for k in sorted(keys_of[pid]):
                if k in st_key:
                    s, how = st_key[k], "jira_key"
                    break
        status_of[pid] = (s or "", how if s else "")

    dropped = collections.Counter()
    out = []
    header = list(epic[0].keys()) + ["project_status", "project_status_match", "assignee_source",
                                     "dev_clean", "qa_clean", "dev_sites", "qa_sites"]
    for r in epic:
        dev, qa = split_new(r["Dev List"]), split_new(r["QA List"])
        source = "ekspor_baru" if (dev or qa) else ""
        if not source and r["Jira Key"] in lists_key:
            d, q = lists_key[r["Jira Key"]]
            if d or q:
                dev, qa, source = sorted(d), sorted(q), "ekspor_lama"
        clean = []
        for lst in (dev, qa):
            emails, sites = [], set()
            for a in lst:
                m = members.match(a)
                if m:
                    if m[0] not in emails:
                        emails.append(m[0])
                    sites.add(m[1])
                else:
                    dropped[(a, source)] += 1
            clean.append((emails, sites))
        st, how = status_of[r["Project ID"]]
        out.append([r[c] for c in epic[0].keys()] + [
            st, how, source,
            "; ".join(clean[0][0]), "; ".join(clean[1][0]),
            "; ".join(sorted(clean[0][1])), "; ".join(sorted(clean[1][1]))])
    write(INTERIM / "okr_epic_2024Q3_2026Q2.csv", header, out)

    missing = {}
    for r in epic:
        if r["Is Deleted"] != "True" and not status_of[r["Project ID"]][0]:
            m = missing.setdefault(r["Project ID"], [r["Project ID"], r["Team ID"], r["Cycle"],
                                                     r["Related JIRA"], set()])
            if r["Jira Key"]:
                m[4].add(r["Jira Key"])
    write(INTERIM / "status_belum_ada.csv", ["project_id", "team_id", "cycle", "related_jira", "jira_keys"],
          [m[:4] + ["; ".join(sorted(m[4]))] for m in missing.values()])
    write(INTERIM / "assignee_dibuang.csv", ["assignee", "sumber", "jumlah_baris"],
          [[a, s, n] for (a, s), n in dropped.most_common()])

    projects = {r["Project ID"] for r in epic}
    with_status = sum(1 for p in projects if status_of[p][0])
    how = collections.Counter(status_of[p][1] for p in projects if status_of[p][0])
    src = collections.Counter(o[header.index("assignee_source")] for o in out if o[header.index("Jira Key")])
    print(f"build: {len(out)} rows, {len(projects)} projects up to {LAST_CYCLE}")
    print(f"  project status found: {with_status} ({dict(how)}); without status (not deleted): {len(missing)}")
    print(f"  Epic rows by assignee source: {dict(src)}")
    print(f"  assignee entries dropped: {sum(dropped.values())} ({len(dropped)} distinct)")


EPIC_RANK = ["WAITING", "FEASIBILITY STUDY", "PRD", "TECH DESIGN", "DEVELOPING", "INTEGRATION", "TESTING", "UAT",
             "STAGING", "REGRESSION", "DELIVERING", "LIVE TESTING", "DONE"]
TASK_RANK = ["WAITING", "PRD", "TECH DESIGN", "DEVELOPING", "1ST REVIEW", "2ND REVIEW", "INTEGRATION", "TESTING",
             "UAT DEPLOYMENT", "UAT", "UAT VERIFICATION", "STAGING", "REGRESSION", "DELIVERING", "LIVE TESTING",
             "DONE"]
IN_PROGRESS = {"DEVELOPING", "1ST REVIEW", "2ND REVIEW", "INTEGRATION", "TESTING"}
TOTAL_FIELDS = ["Total BE/DE Effort (Days)", "Total FE Effort (Days)", "Total QA Effort (Days)"]


def meta_export_time():
    """Export time of the Jira pull: the latest change it holds (no meta file came with it)."""
    import pandas as pd
    t = pd.read_csv(RAW_JIRA / "3d_task_changelog_status.csv", usecols=["created"])["created"].dropna()
    return pd.to_datetime(t.str[:19]).max().ceil("D")


def jira():
    import numpy as np
    import pandas as pd

    def span(g, ranks, start_status, end_status):
        """First entry into start_status or later, then first entry into end_status or later."""
        rank = g["to"].str.upper().map({s: i for i, s in enumerate(ranks)})
        t = g["t"].to_numpy()
        s_ix = np.flatnonzero(rank.to_numpy() >= ranks.index(start_status))
        if not len(s_ix):
            return pd.NaT, np.nan
        start = t[s_ix[0]]
        if not isinstance(start, np.datetime64):
            start = np.datetime64(start)
        e_ix = np.flatnonzero((rank.to_numpy() >= ranks.index(end_status)) & (t > start))
        if not len(e_ix):
            return pd.Timestamp(start), np.nan
        return pd.Timestamp(start), np.busday_count(start.astype("datetime64[D]"), t[e_ix[0]].astype("datetime64[D]"))

    ep = pd.read_csv(RAW_JIRA / "3a_epic_changelog.csv", dtype=str, keep_default_na=False)
    ch = pd.read_csv(RAW_JIRA / "3b_children.csv", dtype=str, keep_default_na=False)
    tk = pd.read_csv(RAW_JIRA / "3d_task_changelog_status.csv", dtype=str, keep_default_na=False)
    def prep(d):
        d = d[d["created"] != ""].copy()
        d["t"] = pd.to_datetime(d["created"].str[:19])
        d["hid"] = pd.to_numeric(d["history_id"])
        return d.sort_values(["key", "t", "hid"])
    ep, tk = prep(ep), prep(tk)

    # Tasks: the three time proxies of Tawosi et al. (2022), in working days (24-hour weekdays)
    def wdays(a, b):
        if pd.isna(a) or pd.isna(b) or b <= a:
            return 0.0
        da, db = a.normalize(), b.normalize()
        if da == db:
            return (b - a) / DAY if a.weekday() < 5 else 0.0
        first = ((da + DAY) - a) / DAY if a.weekday() < 5 else 0.0
        last = (b - db) / DAY if b.weekday() < 5 else 0.0
        return first + float(np.busday_count((da + DAY).date(), db.date())) + last

    DAY = pd.Timedelta(days=1)
    END = pd.Timestamp(meta_export_time())
    tasks = ch[ch["issuetype"] == "Task"][["key", "epic_link", "created"]].copy()
    tasks["created_t"] = pd.to_datetime(tasks["created"].str[:19])
    created = dict(zip(tasks["key"], tasks["created_t"]))
    trows = {}
    for k, g in tk.groupby("key", sort=False):
        to = g["to"].str.upper().to_numpy()
        t = list(g["t"]) + [END]
        inprog = sum(wdays(t[i], t[i + 1]) for i in range(len(to)) if to[i] == "DEVELOPING")
        effort = sum(wdays(t[i], t[i + 1]) for i in range(len(to)) if to[i] in IN_PROGRESS)
        rank = [TASK_RANK.index(x) if x in TASK_RANK else -1 for x in to]
        done = [t[i] for i in range(len(to)) if rank[i] >= TASK_RANK.index("UAT DEPLOYMENT")]
        resol = wdays(created[k], done[0]) if done else np.nan
        trows[k] = (inprog, effort, resol, int((g["t"].dt.date.value_counts() >= 3).any()),
                    int("DEVELOPING" in set(to)))
    cols = ["inprog", "effort", "resol", "bulk", "dev"]
    for i, c in enumerate(cols):
        tasks[c] = tasks["key"].map(lambda k: trows.get(k, (0.0, 0.0, np.nan, 0, 0))[i])
    tagg = tasks.groupby("epic_link").agg(n_task=("key", "size"), n_task_dev=("dev", "sum"),
                                          n_task_resol=("resol", "count"), inprog=("inprog", "sum"),
                                          effort=("effort", "sum"), resol=("resol", "sum"),
                                          n_task_bulk=("bulk", "sum"))

    # Epics
    st = ep[ep["field"] == "status"]
    tot = ep[ep["field"].isin(TOTAL_FIELDS)]
    est_dev = ep[ep["field"] == "Estimate Dev Effort (Days)"]
    out = []
    for k in sorted(set(ep["key"])):
        g = st[st["key"] == k]
        start, sp = span(g, EPIC_RANK, "DEVELOPING", "UAT") if len(g) else (pd.NaT, np.nan)
        tg = tot[tot["key"] == k]
        last = tg["t"].max() if len(tg) else pd.NaT
        fixed = "" if pd.isna(start) else int(pd.isna(last) or last < start)
        be = tg[tg["field"] == "Total BE/DE Effort (Days)"]
        first_eq = ""
        if len(be):
            b0 = be.iloc[0]
            prev = est_dev[(est_dev["key"] == k) & (est_dev["t"] <= b0["t"])]
            if len(prev):
                try:
                    first_eq = int(abs(float(b0["to"]) - float(prev.iloc[-1]["to"])) < 1e-9)
                except ValueError:
                    first_eq = ""
        a = tagg.loc[k] if k in tagg.index else None
        f = lambda c, nd=3: "" if a is None else round(float(a[c]), nd)
        out.append([k, "" if pd.isna(start) else start.isoformat(), "" if pd.isna(sp) else int(sp),
                    0 if a is None else int(a["n_task"]), 0 if a is None else int(a["n_task_dev"]),
                    0 if a is None else int(a["n_task_resol"]), f("inprog"), f("effort"),
                    "" if a is None or a["n_task_resol"] == 0 else round(float(a["resol"]), 3),
                    0 if a is None else int(a["n_task_bulk"]),
                    "" if pd.isna(last) else last.isoformat(), fixed, first_eq])
    write(INTERIM / "jira_epic.csv", ["jira_key", "epic_start", "epic_span", "n_task", "n_task_dev", "n_task_resol",
                                      "inprog", "effort", "resol", "n_task_bulk", "total_last_change",
                                      "total_fixed", "be_first_is_estimate"], out)
    print(f"jira: {len(out)} Epics; Tasks {len(tasks)} (entered Developing {int(tasks['dev'].sum())}, "
          f"reached UAT Deployment {tasks['resol'].notna().sum()}, bulk {int(tasks['bulk'].sum())})")

if __name__ == "__main__":
    {"pivot": pivot, "build": build, "jira": jira}[sys.argv[1] if len(sys.argv) > 1 else ""]()
