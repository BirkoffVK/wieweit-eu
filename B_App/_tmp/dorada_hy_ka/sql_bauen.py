# izlaz/*.txt (Sonnet Batch) → SQL update naziva hy-AM / ka-GE: novi naziv na armenskom/gruzijskom, aliasi = Sonnetovi + latinični zapis;
# stari engleski naziv ostaje alias samo kad je i ruski isti (vlastito ime / marka). Redak „šifra⇥engleski⇥prijevod“ (Sonnet ponovio ulaz) → 3. stupac.
import json, re, sys, glob
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/B_U_26/wieweit-eu/B_App/_tmp/prijevod_152_val3d')
from sql_bauen import lat_hy, lat_ka
D = Path(__file__).resolve().parent
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PIS = {'hy': re.compile('[԰-֏]'), 'ka': re.compile('[Ⴀ-ჿ]')}
LAT = {'hy': lat_hy, 'ka': lat_ka}
STRANO = re.compile('[A-Za-zА-Яа-яЁё\u4e00-\u9fff]')
st = {(x['j'], x['c']): x for x in json.load(open(D / 'izvor/stavke.json', encoding='utf-8'))}
upd = {'hy': [], 'ka': []}; ostaje = {'hy': 0, 'ka': 0}; los = []
for f in sorted(glob.glob(str(D / 'izlaz/*.txt'))):
    j = Path(f).name[:2]
    for red in Path(f).read_text(encoding='utf-8').splitlines():
        p = [x.strip() for x in red.replace('⇥', '\t').split('\t')]
        if len(p) < 2 or (j, p[0]) not in st: continue
        x = st[(j, p[0])]
        if p[1] == '=': ostaje[j] += 1; continue
        n, al = p[1], p[2:]
        if not PIS[j].search(n) and len(p) > 2 and PIS[j].search(p[2]): n, al = p[2], p[3:]
        if not PIS[j].search(n) or STRANO.search(n): los.append(red); continue
        als = [a.strip() for s in al for a in s.split(';') if PIS[j].search(a) and not STRANO.search(a) and a.strip() != n]
        lat = LAT[j](n)
        dod = als + ([lat] if lat and lat.lower() != n.lower() else [])
        if x['ru'] == x['en'] or x['en'] in (x['a'] or []): dod.append(x['n'])
        stari = [a for a in (x['a'] or []) if a != n]
        alias = list(dict.fromkeys(stari + dod))
        upd[j].append({'code': p[0], 'name': n, 'aliase': alias})
for f in OUT.glob('20261214285000_dorada_hyka_*'): f.unlink()
for i, (j, zg) in enumerate((('hy', 'hy-AM'), ('ka', 'ka-GE')), 1):
    s = ('-- Dorada hy/ka: engleski nazivi nakon Haiku prijevoda → Sonnet 5.5 Batch + Claudeov pregled, 14. 12. 2026. '
         'Izvor: B_App/_tmp/dorada_hy_ka/sql_bauen.py – ne uređivati ručno.\n'
         f'update public.katalog_antworten_text t set name = x.name, aliase = x.aliase, qa = \'00\', geaendert = now()\n'
         f'  from jsonb_to_recordset($ex${json.dumps(upd[j], ensure_ascii=False)}$ex$::jsonb) as x(code text, name text, aliase text[])\n'
         f"  where t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.code = x.code;\n")
    (OUT / f'20261214285000_dorada_hyka_{i:02d}_{j}.sql').write_text(s, encoding='utf-8')
    print(j, 'prevedeno', len(upd[j]), 'ostaje latinicom', ostaje[j])
print('izbačeno (miješano pismo)', len(los)); print('\n'.join(los[:15]))
