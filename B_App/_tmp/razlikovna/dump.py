# 92-02/04/07: nazivi i aliasi aktivnih odgovora glavne skupine svakog jezika sadržaja → daten/<skupina>_<jezik>.json (samo čitanje)
#   {pitanje: [[code, name, [aliase]], …]};  py -X utf8 dump.py [skupina:jezik …]
import json, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
B = D.parent.parent
(D / 'daten').mkdir(exist_ok=True)

def upit(sql):
    f = D / 'dump.sql'
    f.write_text(sql, encoding='utf-8')
    r = subprocess.run('npx supabase db query --remote --yes -f "' + str(f) + '"', capture_output=True, text=True, encoding='utf-8', cwd=B, shell=True)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']

R = json.loads((D / 'rezultati.json').read_text(encoding='utf-8'))
po = {}
for k, x in R.items():
    zg, j = k.split(':')
    if j not in po or x['n'] > R[po[j]]['n']: po[j] = k
for k in sys.argv[1:] or sorted(po.values()):
    zg, j = k.split(':')
    out = D / 'daten' / f'{zg}_{j}.json'
    if out.exists(): continue
    Q, od = {}, ''
    while True:
        rows = upit(f"""set enable_nestloop = off;
          select a.edition || ':' || a.frage_code q, t.code c, t.name n, coalesce(t.aliase, '{{}}') a
            from public.katalog_antworten_text t
            join public.katalog_antworten a on a.zielgruppe = t.zielgruppe and a.edition = t.edition and a.code = t.code and a.aktiv
           where t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.code > '{od}' order by t.code limit 8000""")
        for r in rows: Q.setdefault(r['q'], []).append([r['c'], r['n'], r['a']])
        if len(rows) < 8000: break
        od = rows[-1]['c']
    out.write_text(json.dumps(Q, ensure_ascii=False), encoding='utf-8')
    print(k, sum(map(len, Q.values())), flush=True)
