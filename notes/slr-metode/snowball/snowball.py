"""One round of backward and forward snowballing via the Semantic Scholar Graph API (no key)."""
import json, time, urllib.request, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SEEDS = {  # record id -> DOI
 'tawosi2022relation':'10.1145/3544902.3546238','ahmed2026when':'10.3233/faia260719',
 'jrgensen2022when':'10.1016/j.infsof.2021.106784','jrgensen2023improved':'10.1016/j.infsof.2023.107157',
 'jorgensen2025analyzin':'10.1109/wsese66602.2025.00007','m2025assessin':'10.1109/icetecc65365.2025.11070271',
 'alghamdi2025cumulati':'10.12732/ijam.v38i1s.4','iqbal2022influenc':'10.1145/3530019.3531331',
 'souidi2024systemat':'10.1007/978-3-031-70411-6_53','souidi2025planning':'10.1007/978-981-96-0644-3_7',
 'ahmed2023systemat':'10.11591/ijeecs.v32.i3.pp1485-1494','mehmood2021software':'10.24088/ijbea-2021-63001'}
F = 'title,abstract,year,venue,externalIds,authors,publicationTypes'
def get(url):
    for i in range(8):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'thesis-slr/1.0'}), timeout=60))
        except Exception as e:
            code = getattr(e, 'code', None)
            if code == 404: return None
            time.sleep(10 * (i + 1))
    return None
def main():
  cache = HERE / 'raw.json'
  done = json.loads(cache.read_text()) if cache.exists() else {}
  for sid, doi in SEEDS.items():
      for direction, key in (('citations', 'citingPaper'),):
          tag = f'{sid}|{direction}'
          if tag in done: continue
          rows, off = [], 0
          while True:
              j = get(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}/{direction}?fields={F}&limit=500&offset={off}')
              if not j: break
              rows += [d[key] for d in (j.get('data') or []) if d.get(key)]
              if j.get('next'): off = j['next']; time.sleep(3)
              else: break
          done[tag] = rows
          cache.write_text(json.dumps(done))
          print(f'{sid:24} {direction:10} {len(rows)}', flush=True)
          time.sleep(3)


if __name__ == '__main__':
    main()
