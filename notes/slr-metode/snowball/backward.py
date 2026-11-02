"""Backward snowballing: resolve every reference of every seed to Crossref metadata, keep 2021-2026."""
import json, re, time, urllib.request, urllib.parse, sys, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import slr
HERE = Path(__file__).resolve().parent
MD = {'ahmed2026when': 'references/md/candidates/slr-2026/Ahmed - 2026 - When Do Story Points Reflect Development Effort An Empirical Analysis Across Agile Projects.md',
      'alghamdi2025cumulati': 'references/md/candidates/slr-2026/Alghamdi - 2025 - Cumulative Delay Duration Equation (CDDE) for Measuring Software Project Delays and Cost Impact.md'}
def cr(url):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'thesis-slr/1.0'}), timeout=60))['message']
        except Exception as e:
            if getattr(e, 'code', None) == 404: return None
            time.sleep(3 * (i + 1))
def meta(m):
    y = (m.get('issued', {}).get('date-parts') or [[None]])[0][0]
    return dict(title=(m.get('title') or [''])[0], year=y, doi=m.get('DOI', '').lower(),
                venue=(m.get('container-title') or [''])[0],
                authors='; '.join(f"{a.get('family','')}, {a.get('given','')}" for a in m.get('author', [])),
                abstract=re.sub('<[^>]+>', '', m.get('abstract', '')))
refs = json.loads((HERE / 'crossref_refs.json').read_text())
items = []
for sid, rs in refs.items():
    for r in rs or []:
        items.append((sid, r.get('DOI'), r.get('unstructured') or ' '.join(str(r.get(k, '')) for k in ('author', 'year', 'article-title', 'journal-title'))))
for sid, p in MD.items():
    txt = Path(p).read_text()
    sec = txt[txt.lower().rfind('references'):]
    for line in sec.splitlines():
        m = re.match(r'^-?\s*\[\d+\]\s*(.+)', line.strip())
        if m: items.append((sid, None, html.unescape(m.group(1))))
out, seen = [], {}
for i, (sid, doi, text) in enumerate(items):
    yr = re.findall(r'\b(19[5-9]\d|20[0-2]\d)\b', text or '')
    if not doi and yr and max(int(y) for y in yr) < 2021:     # cited text clearly older than 2021
        out.append(dict(seed=sid, ref=text[:200], status='older than 2021 (from citation text)')); continue
    if doi:
        m = cr('https://api.crossref.org/works/' + urllib.parse.quote(doi))
    else:
        j = cr('https://api.crossref.org/works?rows=1&query.bibliographic=' + urllib.parse.quote(text[:300]))
        m = (j or {}).get('items', [None])[0] if j else None
        if m and slr.norm_title((m.get('title') or [''])[0])[:40] not in slr.norm_title(text):
            m = None                                              # top hit does not match the cited title
    if not m:
        out.append(dict(seed=sid, ref=(text or doi or '')[:200], status='unresolved')); continue
    d = meta(m); d.update(seed=sid, ref=(text or '')[:200])
    d['status'] = 'in range' if d['year'] and 2021 <= d['year'] <= 2026 else 'outside 2021-2026'
    out.append(d)
    time.sleep(0.2)
(HERE / 'backward.json').write_text(json.dumps(out, indent=1))
from collections import Counter
print(len(items), 'references;', Counter(o['status'] for o in out))
