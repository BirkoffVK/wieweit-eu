# IR produljenje (Kresimir 14. 12. 2026): Sonnet agenti (pretplata) dopisuju odgovore → ovdje spajanje, čišćenje, SQL osnovnog jezika
# i Haiku Batch prijevod novih odgovora na ostale jezike regije (Kresimir: „prijevod Haiku Batch, skuplje u pretplati“).
#   py -X utf8 spoji.py <REG,...> pripremi        – izlaz/<REG>_*.txt → novi/<REG>.json (+ krivo/<REG>.txt) – bez baze
#   py -X utf8 spoji.py <REG,...> sql             – novi/<REG>.json → migrations (osnovni jezik + kopije)
#   py -X utf8 spoji.py <REG,...> prevedi [--da]  – Haiku Batch na dodatne jezike
#   py -X utf8 spoji.py <REG,...> prijevod_sql    – izlaz_prijevod → migrations
#   py -X utf8 spoji.py stanje | preuzmi
import datetime
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

D = Path(__file__).parent
T = D.parent
sys.path.insert(0, str(T / 'ir_dach_pitanja'))
sys.path.insert(0, str(T / 'ir_regije'))
import ir  # noqa: E402
import regija  # noqa: E402

ir.D = D
PV = {5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400}
DANAS = '2026-12-14'
MIG = T.parent / 'supabase' / 'migrations'

# regija → (izvor, osnovni jezik, final json osnovnog jezika, prijevod {jezik: opis}, kopije {jezik: (iz, funkcija)})
SS = lambda s: s.replace('ß', 'ss')
R = {
    'DACH': ('de-DACH', 'de', T / 'ir_dach_pitanja/final/de.json',
             {'chf': 'Swiss French (Romandie)', 'chi': 'Swiss Italian (Ticino)'}, {'at': ('de', None), 'chd': ('de', SS)}),
    'EXYU': ('hr-EXYU', 'hr', T / 'ir_exyu_pitanja/final/hr.json',
             {'sr': 'Serbian (Latin script, ekavian)', 'bs': 'Bosnian (Latin, ijekavian)', 'sl': 'Slovenian', 'mk': 'Macedonian (Cyrillic)',
              'sq': 'Albanian as used in Kosovo'}, {}),
}
for k, c in regija.REG.items():
    R[k] = (c['zg'], c['jez'], T / 'ir_regije' / k / 'final' / f'{c["jez"]}.json', c['prevedi'], {j: (iz, None) for j, iz in c['kopija'].items()})


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn').replace('đ', 'd').replace('ß', 'ss')
    return re.sub(r'[^\w]', '', s)


def baza(sql):
    p = D / '_q.sql'
    p.write_text(sql, encoding='utf-8')
    out = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--yes', '-f', str(p)], cwd=T.parent, capture_output=True, text=True,
                         encoding='utf-8', shell=True).stdout
    return json.loads(out[out.index('{'):])['rows']


def pripremi(reg):
    zg, jez, fin, _, _ = R[reg]
    post = {}  # postojeće iz baze: code → (max nr, set normiranih naziva i aliasa)
    for r in baza(f"select a.frage_code c, max(split_part(a.code, '_', 2)::int) m, json_agg(json_build_object('n', t.name, 'a', t.aliase)) l "
                  f"from katalog_antworten a join katalog_antworten_text t on t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = '{jez}' "
                  f"where a.zielgruppe = '{zg}' group by 1;"):
        s = set()
        for x in r['l']:
            s.add(norm(x['n'])); s.update(norm(a) for a in (x['a'] or []))
        post[r['c']] = [r['m'], s]
    van = {}
    for red in (D / 'ciscenje.txt').read_text(encoding='utf-8').splitlines():
        if red and not red.startswith('#') and '\t' in red:
            k, n = red.split('\t', 1); van.setdefault(k, set()).add(norm(n))
    novi, krivo, cur = [], [], None
    for f in sorted((D / 'izlaz').glob(f'{reg}_*.txt')):
        for red in f.read_text(encoding='utf-8').splitlines():
            s = red.split('\t')
            if s[0].strip() == 'Q':
                cur = s[1].strip() if len(s) > 1 and s[1].strip() in post else None; continue
            if not cur or not s[0].strip():
                continue
            if s[0].strip() == 'KRIVO':
                krivo.append(f'{cur}\t' + '\t'.join(s[1:])); continue
            if len(s) < 3 or not re.fullmatch(r'[1-5]', s[2].strip()):
                continue
            ime = s[0].strip()[:200]
            ali = [a.strip() for a in s[1].split(';') if a.strip() and norm(a) != norm(ime)]
            nn = norm(ime)
            if not nn or '?' in ime or '…' in ime or nn in post[cur][1] or nn in van.get(cur, ()):
                continue
            post[cur][1].add(nn); post[cur][1].update(norm(a) for a in ali)
            post[cur][0] += 1
            novi.append({'code': cur, 'nr': f'{post[cur][0]:03d}', 'name': ime, 'aliase': ali, 'pv': PV[int(s[2].strip())]})
    (D / 'novi').mkdir(exist_ok=True)
    (D / 'novi' / f'{reg}.json').write_text(json.dumps(novi, ensure_ascii=False, indent=0), encoding='utf-8')
    (D / 'novi' / f'{reg}_krivo.txt').write_text('\n'.join(krivo) + '\n', encoding='utf-8')
    print(f'{reg}: {len(novi)} novih odgovora za {len({x["code"] for x in novi})} pitanja · KRIVO {len(krivo)}')


def zapisi(ime, tab, rows):
    lit = lambda o: "$j$" + json.dumps(o, ensure_ascii=False) + "$j$"
    n = 0
    for i in range(0, len(rows), 2500):
        n += 1
        dio = rows[i:i + 2500]; st = list(dio[0].keys())
        (MIG / f'{ime}_{n:02d}.sql').write_text(
            f'-- IR produljenje lista (Sonnet agenti + Claude, {DANAS}): {tab} ({len(dio)})\ninsert into public.{tab} ({", ".join(st)})\n'
            f'select {", ".join(st)} from jsonb_populate_recordset(null::public.{tab}, {lit(dio)}::jsonb)\non conflict do nothing;\n', encoding='utf-8')
    return n


def sql(reg):
    zg, jez, _, _, kop = R[reg]
    novi = json.loads((D / 'novi' / f'{reg}.json').read_text(encoding='utf-8'))
    an = [{'zielgruppe': zg, 'edition': '02', 'code': f'{x["code"]}_{x["nr"]}', 'frage_code': x['code'], 'status': 'Aktivno', 'aktiv': True,
           'jackpot': False, 'qa': '00', 'version': 1, 'quelle_sprache': jez} for x in novi]
    at = []
    for j, (iz, fn) in [(jez, (jez, None)), *[(k, v) for k, v in kop.items() if v[0] == jez]]:
        f = fn or (lambda s: s)
        at += [{'zielgruppe': zg, 'edition': '02', 'code': f'{x["code"]}_{x["nr"]}', 'sprache': j, 'name': f(x['name']), 'aliase': [f(a) for a in x['aliase']],
                'pv_monat': x['pv'], 'pv_quelle': 'schaetzung', 'pv_hinweis': f'Sonnet produljenje, poznatost 1–5, {DANAS}', 'qa': '00', 'version': 1}
               for x in novi]
    a = zapisi(f'20261214450000_ir_prod_{reg.lower()}_a', 'katalog_antworten', an)
    b = zapisi(f'20261214450000_ir_prod_{reg.lower()}_b', 'katalog_antworten_text', at)
    print(f'{reg}: {len(an)} odgovora, {len(at)} tekstova ({jez} + {", ".join(kop) or "–"}) → {a + b} SQL')


UP = """You translate answers of a quiz list from {izvor} into {jezik} – for players of the Interrail game "{regija}".
For each question you get its text (for context) and numbered answers. Rules: each answer = the name a speaker of this language really uses
(places, brands, dishes, people: usual form in this language; otherwise the original). Aliases = other usual spellings in this language.
Add nothing, leave nothing out, keep the numbers. Every number exactly once.
Output (only this, tab between fields):
Q\\t<code>
<number>\\t<name>\\t<alias1; alias2>
"""


def ima_prijevod(reg, j):
    ima, q = set(), None
    for f in sorted((D / 'izlaz_prijevod').glob(f'{reg}__{j}__*.txt')):
        for red in f.read_text(encoding='utf-8').splitlines():
            s = red.split('	')
            if s[0] == 'Q' and len(s) >= 2:
                q = s[1].strip()
            elif q and re.fullmatch(r'\d{3}', s[0].strip()) and len(s) >= 2 and s[1].strip():
                ima.add(f'{q}_{s[0].strip()}')
    return ima


def prevedi(regs, args):
    req = []
    fali = '--fali' in args  # samo odgovori bez prijevoda (ponovno slanje)
    for reg in regs:
        zg, jez, fin, prev, _ = R[reg]
        q = {x['code']: x['frage'] for x in json.loads(fin.read_text(encoding='utf-8'))}
        sve = json.loads((D / 'novi' / f'{reg}.json').read_text(encoding='utf-8'))
        for j, opis in prev.items():
            ima = ima_prijevod(reg, j) if fali else set()
            novi = [x for x in sve if f'{x["code"]}_{x["nr"]}' not in ima]
            if not novi:
                continue
            po = {}
            for x in novi:
                po.setdefault(x['code'], []).append(x)
            kodovi = list(po)
            paket, n, k = [], 0, 0
            for c in kodovi + [None]:
                if c is None or (n + len(po[c]) > 250 and paket):
                    k += 1
                    txt = '\n\n'.join(f'Q\t{cc}\t{q.get(cc, "")}\n' + '\n'.join(f'{x["nr"]}\t{x["name"]}\t{"; ".join(x["aliase"])}' for x in po[cc]) for cc in paket)
                    req.append({'custom_id': f'{reg}__{j}__{"f" if fali else ""}{k:03d}', 'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                                'system': UP.format(izvor=jez, jezik=opis, regija=reg), 'messages': [{'role': 'user', 'content': txt}]}})
                    paket, n = [], 0
                if c is not None:
                    paket.append(c); n += len(po[c])
    regija.D = D
    regija.batch(req, 'prijevod_prod_' + '_'.join(regs).lower(), 'izlaz_prijevod', args, ti_po=0)


def prijevod_sql(reg):
    zg, jez, _, prev, _ = R[reg]
    novi = {f'{x["code"]}_{x["nr"]}': x for x in json.loads((D / 'novi' / f'{reg}.json').read_text(encoding='utf-8'))}
    at, fali = [], {}
    for j in prev:
        tr, q = {}, None
        for f in sorted((D / 'izlaz_prijevod').glob(f'{reg}__{j}__*.txt')):
            for red in f.read_text(encoding='utf-8').splitlines():
                s = red.split('\t')
                if s[0] == 'Q' and len(s) >= 2:
                    q = s[1].strip()
                elif q and re.fullmatch(r'\d{3}', s[0].strip()) and len(s) >= 2 and s[1].strip():
                    tr[f'{q}_{s[0].strip()}'] = (s[1].strip()[:200], [a.strip() for a in (s[2] if len(s) > 2 else '').split(';') if a.strip()])
        fali[j] = sum(1 for k in novi if k not in tr)
        at += [{'zielgruppe': zg, 'edition': '02', 'code': k, 'sprache': j, 'name': tr[k][0], 'aliase': [a for a in tr[k][1] if a != tr[k][0]],
                'pv_monat': x['pv'], 'pv_quelle': 'schaetzung', 'pv_hinweis': f'Sonnet produljenje + Haiku prijevod, {DANAS}', 'qa': '00', 'version': 1}
               for k, x in novi.items() if k in tr]
    _, _, _, _, kop = R[reg]
    at += [dict(r, sprache=j) for j, (iz, _) in kop.items() if iz in prev for r in at if r['sprache'] == iz]  # npr. at = de
    n = zapisi(f'20261214460000_ir_prod_{reg.lower()}_prijevod', 'katalog_antworten_text', at) if at else 0
    print(f'{reg}: {len(at)} prijevoda → {n} SQL · bez prijevoda {fali}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] in ('stanje', 'preuzmi'):
        {'stanje': ir.stanje, 'preuzmi': ir.preuzmi}[a[0]](); sys.exit()
    regs, korak = a[0].split(','), a[1]
    if korak == 'prevedi':
        prevedi(regs, a)
    else:
        for r in regs:
            {'pripremi': pripremi, 'sql': sql, 'prijevod_sql': prijevod_sql}[korak](r)
