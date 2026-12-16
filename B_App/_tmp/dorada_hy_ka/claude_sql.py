# Druga dorada hy/ka (15. 12. 2026): claude/izlaz/<j>_NN.txt („broj⇥naziv“ ili „broj⇥?“) → SQL update naziva + lista nepoznatih.
# Novi naziv na armenskom / gruzijskom pismu; aliasi = stari aliasi + stari latinični naziv (igrač i dalje pogađa latinicom) + latinični zapis novog naziva.
# „?“ = Claude ne zna pouzdano → claude/nepoznato.md (ostaje latinicom dok se ne odluči).
import json, re, sys, glob
from pathlib import Path
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/B_U_26/wieweit-eu/B_App/_tmp/prijevod_152_val3d')
from sql_bauen import lat_hy, lat_ka
D = Path(__file__).resolve().parent
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PIS = {'hy': re.compile('[\u0530-\u058f]'), 'ka': re.compile('[\u10a0-\u10ff]')}
LAT = {'hy': lat_hy, 'ka': lat_ka}
STRANO = re.compile('[A-Za-zА-Яа-яЁё]')
mapa = json.load(open(D / 'claude/mapa.json', encoding='utf-8'))
st = {(x['j'], x['c']): x for x in json.load(open(D / 'izvor/stavke.json', encoding='utf-8'))}
upd = {'hy': [], 'ka': []}; nep = defaultdict(list); los = []; vidjeno = set()
for f in sorted(glob.glob(str(D / 'claude/izlaz/*.txt'))):
    pak = Path(f).stem; j = pak[:2]
    for red in Path(f).read_text(encoding='utf-8').splitlines():
        p = red.split('\t')
        k = f'{pak}_{p[0]}'
        if k not in mapa: los.append(('nema šifre', red)); continue
        c = mapa[k]; x = st[(j, c)]; vidjeno.add(k); n = p[1].strip()
        if n == '?': nep[j].append(x); continue
        if STRANO.search(n) or not (PIS[j].search(n) or re.fullmatch(r"[\d'\" ]+", n)): los.append((k, red)); continue
        lat = LAT[j](n) if PIS[j].search(n) else ''
        stari = [a for a in (x['a'] or []) if a != n]
        alias = list(dict.fromkeys(stari + [x['n']] + ([lat] if lat and lat.lower() != n.lower() else [])))
        upd[j].append({'code': c, 'name': n, 'aliase': [a for a in alias if a != n]})
fali = [k for k in mapa if k not in vidjeno]
print('bez odgovora:', len(fali), fali[:10]); print('loše:', len(los), los[:10])
for f in OUT.glob('20261215100000_dorada2_hyka_*'): f.unlink()
for i, (j, zg) in enumerate((('hy', 'hy-AM'), ('ka', 'ka-GE')), 1):
    s = ('-- Druga dorada hy/ka: preostali latinični nazivi → Claude ručno (bez Batcha), 15. 12. 2026. '
         'Izvor: B_App/_tmp/dorada_hy_ka/claude_sql.py – ne uređivati ručno.\n'
         f"update public.katalog_antworten_text t set name = x.name, aliase = x.aliase, qa = '00', geaendert = now()\n"
         f'  from jsonb_to_recordset($ex${json.dumps(upd[j], ensure_ascii=False)}$ex$::jsonb) as x(code text, name text, aliase text[])\n'
         f"  where t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.code = x.code;\n")
    p = OUT / f'20261215100000_dorada2_hyka_{i:02d}_{j}.sql'; p.write_text(s, encoding='utf-8')
    print(j, 'prevedeno', len(upd[j]), 'nepoznato', len(nep[j]), p.name, round(p.stat().st_size / 1024), 'KB')
# lista nepoznatih
L = ['# Nepoznato – hy/ka nazivi koje Claude nije pouzdano preveo (15. 12. 2026)', '',
     'Ostaju latinicom u bazi dok se ne odluči. Stupci: šifra - engleski - ruski.', '']
for j, ime in (('hy', 'Armenski (hy-AM)'), ('ka', 'Gruzijski (ka-GE)')):
    po = defaultdict(list)
    for x in nep[j]: po[(x['f'], x['q'])].append(x)
    L += [f'## {ime}: {len(nep[j])} naziva u {len(po)} pitanja', '']
    for (fr, q), xs in sorted(po.items()):
        L.append(f'### {fr} – {q} ({len(xs)})')
        L += [f'- `{x["c"]}` - {x["en"]} - {x["ru"] if x["ru"] != x["en"] else ""}' for x in xs]
        L.append('')
(D / 'claude/nepoznato.md').write_text('\n'.join(L), encoding='utf-8')
