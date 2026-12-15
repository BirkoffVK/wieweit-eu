# 87-10: odabrana.json → final/de.json (šifre GG.PP.QQ, poredak) + chd (ß → ss, stari oblik alias) + prijevod chf / chi (Haiku Batch) + SQL.
#   py -X utf8 bauen.py de                       – final/de.json, final/chd.json
#   py -X utf8 bauen.py prevedi [--da]           – Haiku Batch chf + chi (bez --da samo procjena); preuzimanje: ir.py preuzmi → izlaz_prijevod/
#   py -X utf8 bauen.py spoji                    – izlaz_prijevod/*.txt → final/chf.json, final/chi.json (provjera šifri)
#   py -X utf8 bauen.py sql                      – final/* → ../../supabase/migrations/20261213200000_ir_dach_pitanja_NN.sql
import datetime
import json
import re
import sys
from pathlib import Path

import ir

D = Path(__file__).parent
F = D / 'final'
ZG, ED, RAZINA = 'de-DACH', '02', 'ir:IR-DACH'
PV = {5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400, 0: 400}  # poznatost (Haiku 1–5) → procjena pregleda (relativno unutar pitanja)
PAKET = 6


def de():
    q = json.loads((D / 'odabrana.json').read_text(encoding='utf-8'))
    po = {}
    out = []
    for x in sorted(q, key=lambda x: (x['pod'], x['idx'])):
        po[x['pod']] = po.get(x['pod'], 0) + 1
        code = f'{x["pod"]}.{69 + po[x["pod"]]:02d}'  # pravilo šifri IR (13. 12.): IR pitanja od 70 naviše – osnova zauzima ≤ 29
        top = sorted((a['b'] for a in x['antworten']), reverse=True)[:5]
        out.append({'code': code, 'gruppe': x['pod'][:2], 'untergruppe': x['pod'], 'frage': x['frage'], 'grenzen': x['grenzen'],
                    'leichtigkeit': max(1, min(10, round(2 * sum(top) / max(len(top), 1)))),
                    'antworten': [{'nr': f'{i + 1:03d}', 'name': a['name'], 'aliase': a['aliase'], 'pv': PV.get(a['b'], 400), 'j': a['j']}
                                  for i, a in enumerate(x['antworten'])]})
    F.mkdir(exist_ok=True)
    (F / 'de.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    ss = lambda s: s.replace('ß', 'ss')
    chd = [dict(p, frage=ss(p['frage']), grenzen=ss(p['grenzen']),
                antworten=[dict(a, name=ss(a['name']), aliase=list(dict.fromkeys(([a['name']] if 'ß' in a['name'] else []) + [ss(x) for x in a['aliase']])))
                           for a in p['antworten']]) for p in out]
    (F / 'chd.json').write_text(json.dumps(chd, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'de: {len(out)} pitanja, {sum(len(p["antworten"]) for p in out)} odgovora; chd: ß → ss')


UPUTE_PRIJEVOD = """Du übersetzt Quizfragen und ihre Antwortlisten aus dem Deutschen ins {jezik} – für Spieler in der Schweiz ({regija}).
Spiel: „Nenne …“ – der Spieler tippt eine Antwort. Regeln:
1. Frage und Grenzen natürlich und kurz übersetzen (Schweizer {jezik}).
2. Jede Antwort: der Name, den ein {jezik_sprecher} wirklich verwendet. Ortsnamen, Personen, Marken: übliche {jezik}e Form (z. B. Genf → Genève / Ginevra, Wien → Vienne / Vienna);
   gibt es keine eigene Form, bleibt der Originalname. Aliase = andere übliche Schreibweisen in dieser Sprache. Keine deutschen Aliase.
3. Nichts hinzufügen, nichts weglassen, nicht umsortieren. Jede Nummer genau einmal.
Ausgabe (nur das, Tabulator zwischen den Feldern):
Q\t<Code>\t<Frage>\t<Grenzen>
<Nr>\t<Name>\t<Alias1; Alias2>
"""
JEZICI = {'chf': ('Französische', 'Romandie', 'französischsprachiger Schweizer'), 'chi': ('Italienische', 'Tessin', 'italienischsprachiger Schweizer')}


def prevedi(args):
    p = json.loads((F / 'de.json').read_text(encoding='utf-8'))
    req = []
    for j, (jezik, regija, sprecher) in JEZICI.items():
        sys_t = UPUTE_PRIJEVOD.format(jezik=jezik.replace('ische', 'isch'), regija=regija, jezik_sprecher=sprecher)
        for i in range(0, len(p), PAKET):
            dio = p[i:i + PAKET]
            txt = '\n\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' +
                              '\n'.join(f'{a["nr"]}\t{a["name"]}\t{"; ".join(a["aliase"])}' for a in x['antworten']) for x in dio)
            req.append({'custom_id': f'{j}__{i // PAKET + 1:03d}',
                        'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'}, 'system': sys_t,
                                   'messages': [{'role': 'user', 'content': txt}]}})
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0; ti = tu * 1.1
    usd = tu / 1e6 * ir.CIJENA[0] + ti / 1e6 * ir.CIJENA[1]
    print(f'Haiku prijevod chf + chi: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz ≈ {usd:.2f} $')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=ir.kljuc())
    b = c.messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'prijevod_chf_chi_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'izlaz_prijevod'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def spoji():
    p = json.loads((F / 'de.json').read_text(encoding='utf-8'))
    for j in JEZICI:
        tr = {}
        q = None
        for f in sorted((D / 'izlaz_prijevod').glob(f'{j}__*.txt')):
            for red in f.read_text(encoding='utf-8').splitlines():
                s = red.split('\t')
                if s[0] == 'Q' and len(s) >= 3:
                    q = s[1].strip(); tr[q] = {'frage': s[2].strip(), 'grenzen': s[3].strip() if len(s) > 3 else '', 'a': {}}
                elif q and re.fullmatch(r'\d{3}', s[0].strip()) and len(s) >= 2 and s[1].strip():
                    tr[q]['a'][s[0].strip()] = {'name': s[1].strip(), 'aliase': [x.strip() for x in (s[2] if len(s) > 2 else '').split(';') if x.strip()]}
        out, fali_q, fali_a = [], [], 0
        for x in p:
            t = tr.get(x['code'])
            if not t:
                fali_q.append(x['code']); continue
            ant = []
            for a in x['antworten']:
                ta = t['a'].get(a['nr'])
                if not ta:
                    fali_a += 1; continue
                ant.append(dict(a, name=ta['name'][:200], aliase=[y for y in ta['aliase'] if y != ta['name']]))
            out.append(dict(x, frage=t['frage'], grenzen=t['grenzen'], antworten=ant))
        (F / f'{j}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'{j}: {len(out)} pitanja · bez prijevoda pitanja {len(fali_q)} {fali_q[:5]} · odgovora bez prijevoda {fali_a}')


def sql():
    de_ = json.loads((F / 'de.json').read_text(encoding='utf-8'))
    jez = {j: json.loads((F / f'{j}.json').read_text(encoding='utf-8')) for j in ['de', 'chd', 'chf', 'chi'] if (F / f'{j}.json').exists()}
    danas = '2026-12-13'
    fr, ft, an, at = [], [], [], []
    for x in de_:
        fr.append({'zielgruppe': ZG, 'edition': ED, 'code': x['code'], 'gruppe': x['gruppe'], 'untergruppe': x['untergruppe'], 'razina': RAZINA,
                   'typ': 'offen', 'komplett': False, 'kurzliste': False, 'leichtigkeit': x['leichtigkeit'], 'aktiv': True, 'freigabe': False,
                   'status': 'bereit', 'status_katalog': 'Spremno', 'qa': '00', 'version': 1, 'antworten_art': 'universal', 'geltung': RAZINA,
                   'quelle': f'haiku {danas} (IR-DACH, 87-10)', 'quelle_sprache': 'de', 'stand': danas, 'meta': {}})
        for a in x['antworten']:
            an.append({'zielgruppe': ZG, 'edition': ED, 'code': f'{x["code"]}_{a["nr"]}', 'frage_code': x['code'], 'status': 'Aktivno', 'aktiv': True,
                       'jackpot': a['j'], 'qa': '00', 'version': 1, 'quelle_sprache': 'de'})
    for j, l in jez.items():
        for x in l:
            ft.append({'zielgruppe': ZG, 'edition': ED, 'code': x['code'], 'sprache': j, 'frage': x['frage'], 'grenzen': x['grenzen'] or None,
                       'qa': '00', 'version': 1})
            for a in x['antworten']:
                at.append({'zielgruppe': ZG, 'edition': ED, 'code': f'{x["code"]}_{a["nr"]}', 'sprache': j, 'name': a['name'], 'aliase': a['aliase'],
                           'pv_monat': a['pv'], 'pv_quelle': 'schaetzung', 'pv_hinweis': f'Haiku poznatost 1–5, {danas}', 'qa': '00', 'version': 1})
    lit = lambda o: "$j$" + json.dumps(o, ensure_ascii=False) + "$j$"
    dijelovi = [('katalog_fragen', fr), ('katalog_fragen_text', ft), ('katalog_antworten', an), ('katalog_antworten_text', at)]
    mig = D.parent.parent / 'supabase' / 'migrations'
    n = 0
    for tab, rows in dijelovi:
        for i in range(0, len(rows), 2500):
            n += 1
            dio = rows[i:i + 2500]
            stupci = list(dio[0].keys())
            s = (f'-- 87-10 IR-DACH: {tab} ({len(dio)} redaka) – nova pitanja (Haiku Batch + Claudeov pregled 13. 12. 2026), bez odobrenja\n'
                 f'insert into public.{tab} ({", ".join(stupci)})\nselect {", ".join(stupci)} from jsonb_populate_recordset(null::public.{tab}, {lit(dio)}::jsonb)\n'
                 'on conflict do nothing;\n')
            (mig / f'20261213200000_ir_dach_pitanja_{n:02d}.sql').write_text(s, encoding='utf-8')
            print(f'{n:02d} {tab}: {len(dio)} redaka, {len(s.encode()) / 1e6:.2f} MB')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'de': de, 'prevedi': lambda: prevedi(a), 'spoji': spoji, 'sql': sql}[a[0]]()
