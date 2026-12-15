# IR-EXYU (87-12): odabrana.json → final/hr.json + prijevod sr, bs, sl, mk, sq (Haiku Batch) + SQL. Po uzoru na ../ir_dach_pitanja/bauen.py.
#   py -X utf8 bauen.py hr                 – final/hr.json (leichtigkeit, pv procjena)
#   py -X utf8 bauen.py prevedi [--da]     – Haiku Batch sr, bs, sl, mk, sq; preuzimanje: exyu.py preuzmi → izlaz_prijevod/
#   py -X utf8 bauen.py spoji              – izlaz_prijevod → final/<jezik>.json
#   py -X utf8 bauen.py sql                – migrations/20261213210000_ir_exyu_pitanja_NN.sql
import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402

D = Path(__file__).parent
ir.D = D
F = D / 'final'
ZG, ED, RAZINA = 'hr-EXYU', '02', 'ir:IR-EXYU'
PV = {5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400, 0: 400}
PAKET = 6
JEZICI = {
    'sr': 'srpski (latinica, ekavica – npr. mleko, hleb, reka; srpski nazivi: hemija, vazduh, fudbal)',
    'bs': 'bosanski (latinica, ijekavica; bosanski oblici – npr. historija, hljeb, kahva gdje je uobičajeno)',
    'sl': 'slovenski',
    'mk': 'makedonski (ćirilica)',
    'sq': 'albanski (kako se govori na Kosovu)',
}
UPUTE = """Prevodiš pitanja i liste odgovora kviza s hrvatskog na {jezik} – za igrače iz regije bivše Jugoslavije.
Igra: „Navedi …“ – igrač upiše odgovor. Pravila:
1. Pitanje i granice prevedi prirodno i kratko. Pitanja počinju glagolom „Navedi“ u tom jeziku (isti oblik u svim pitanjima).
2. Svaki odgovor: naziv koji govornik tog jezika stvarno koristi (vlastita imena, mjesta, marke – uobičajeni oblik u tom jeziku;
   ako ga nema, izvorni naziv). Aliasi = drugi uobičajeni zapisi u tom jeziku. Bez aliasa na drugim jezicima.
3. Ništa ne dodaj, ništa ne izostavi, ne mijenjaj redoslijed. Svaki broj točno jednom.
Izlaz (samo to, tabulator između polja):
Q\\t<šifra>\\t<pitanje>\\t<granice>
<broj>\\t<naziv>\\t<alias1; alias2>
"""


def sifre(q):
    """Pravilo šifri IR (Kresimir 13. 12. 2026, A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md): isto pitanje = ista šifra, različito = različita.
    Opće pitanje preuzeto iz IR-DACH (A) dobiva šifru DACH pitanja (70+); predložak (B) i nova pitanja (C) dobivaju 85+ po podgrupi."""
    from predlosci import B
    dach_staro = json.loads((D / 'izvor' / 'dach_de.json').read_text(encoding='utf-8'))
    dach_novo = json.loads((D.parent / 'ir_dach_pitanja' / 'final' / 'de.json').read_text(encoding='utf-8'))
    preko = {s['code']: n['code'] for s, n in zip(dach_staro, dach_novo)}  # isti redoslijed
    po, out = {}, {}
    for x in sorted(q, key=lambda x: x['code']):
        c = x['code']
        if c in preko and c not in B:
            out[c] = preko[c]
        else:
            pod = c[:5]
            po[pod] = po.get(pod, 84) + 1
            out[c] = f'{pod}.{po[pod]}'
    return out


def hr():
    q = json.loads((D / 'odabrana.json').read_text(encoding='utf-8'))
    sif = sifre(q)
    out = []
    for x in q:
        x = dict(x, code=sif[x['code']])
        top = sorted((a['b'] for a in x['antworten']), reverse=True)[:5]
        out.append({'code': x['code'], 'gruppe': x['code'][:2], 'untergruppe': x['code'][:5], 'frage': x['frage'], 'grenzen': x['grenzen'],
                    'leichtigkeit': max(1, min(10, round(2 * sum(top) / max(len(top), 1)))),
                    'antworten': [{'nr': f'{i + 1:03d}', 'name': a['name'], 'aliase': a['aliase'], 'pv': PV.get(a['b'], 400), 'j': a['j']}
                                  for i, a in enumerate(x['antworten'])]})
    F.mkdir(exist_ok=True)
    (F / 'hr.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'hr: {len(out)} pitanja, {sum(len(p["antworten"]) for p in out)} odgovora')


def prevedi(args):
    p = json.loads((F / 'hr.json').read_text(encoding='utf-8'))
    req = []
    for j, opis in JEZICI.items():
        for i in range(0, len(p), PAKET):
            dio = p[i:i + PAKET]
            txt = '\n\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' +
                              '\n'.join(f'{a["nr"]}\t{a["name"]}\t{"; ".join(a["aliase"])}' for a in x['antworten']) for x in dio)
            req.append({'custom_id': f'{j}__{i // PAKET + 1:03d}',
                        'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'}, 'system': UPUTE.format(jezik=opis),
                                   'messages': [{'role': 'user', 'content': txt}]}})
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0; ti = tu * 1.2
    usd = tu / 1e6 * ir.CIJENA[0] + ti / 1e6 * ir.CIJENA[1]
    print(f'Haiku prijevod {", ".join(JEZICI)}: {len(req)} zahtjeva ≈ {usd:.2f} $')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=ir.kljuc())
    b = c.messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'prijevod_exyu_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'izlaz_prijevod'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def spoji():
    p = json.loads((F / 'hr.json').read_text(encoding='utf-8'))
    for j in JEZICI:
        tr, q = {}, None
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
        pocetci = sorted({x['frage'].split(' ')[0] for x in out})
        print(f'{j}: {len(out)} pitanja · bez prijevoda {len(fali_q)} {fali_q[:5]} · odgovora bez prijevoda {fali_a} · počeci: {pocetci[:6]}')


def sql():
    osn = json.loads((F / 'hr.json').read_text(encoding='utf-8'))
    jez = {j: json.loads((F / f'{j}.json').read_text(encoding='utf-8')) for j in ['hr', *JEZICI] if (F / f'{j}.json').exists()}
    danas = '2026-12-13'
    fr, ft, an, at = [], [], [], []
    for x in osn:
        fr.append({'zielgruppe': ZG, 'edition': ED, 'code': x['code'], 'gruppe': x['gruppe'], 'untergruppe': x['untergruppe'], 'razina': RAZINA,
                   'typ': 'offen', 'komplett': False, 'kurzliste': False, 'leichtigkeit': x['leichtigkeit'], 'aktiv': True, 'freigabe': False,
                   'status': 'bereit', 'status_katalog': 'Spremno', 'qa': '00', 'version': 1, 'antworten_art': 'universal', 'geltung': RAZINA,
                   'quelle': f'haiku + claude {danas} (IR-EXYU, 87-12)', 'quelle_sprache': 'hr', 'stand': danas, 'meta': {}})
        for a in x['antworten']:
            an.append({'zielgruppe': ZG, 'edition': ED, 'code': f'{x["code"]}_{a["nr"]}', 'frage_code': x['code'], 'status': 'Aktivno', 'aktiv': True,
                       'jackpot': a['j'], 'qa': '00', 'version': 1, 'quelle_sprache': 'hr'})
    for j, l in jez.items():
        for x in l:
            ft.append({'zielgruppe': ZG, 'edition': ED, 'code': x['code'], 'sprache': j, 'frage': x['frage'], 'grenzen': x['grenzen'] or None,
                       'qa': '00', 'version': 1})
            for a in x['antworten']:
                at.append({'zielgruppe': ZG, 'edition': ED, 'code': f'{x["code"]}_{a["nr"]}', 'sprache': j, 'name': a['name'], 'aliase': a['aliase'],
                           'pv_monat': a['pv'], 'pv_quelle': 'schaetzung', 'pv_hinweis': f'Haiku / Claude poznatost 1–5, {danas}', 'qa': '00', 'version': 1})
    lit = lambda o: "$j$" + json.dumps(o, ensure_ascii=False) + "$j$"
    mig = D.parent.parent / 'supabase' / 'migrations'
    n = 0
    for tab, rows in [('katalog_fragen', fr), ('katalog_fragen_text', ft), ('katalog_antworten', an), ('katalog_antworten_text', at)]:
        for i in range(0, len(rows), 2500):
            n += 1
            dio = rows[i:i + 2500]
            stupci = list(dio[0].keys())
            s = (f'-- 87-12 IR-EXYU: {tab} ({len(dio)} redaka) – nova pitanja (Haiku Batch + Claudeov pregled i dopuna 13. 12. 2026), bez odobrenja\n'
                 f'insert into public.{tab} ({", ".join(stupci)})\nselect {", ".join(stupci)} from jsonb_populate_recordset(null::public.{tab}, {lit(dio)}::jsonb)\n'
                 'on conflict do nothing;\n')
            (mig / f'20261213210000_ir_exyu_pitanja_{n:02d}.sql').write_text(s, encoding='utf-8')
            print(f'{n:02d} {tab}: {len(dio)} redaka, {len(s.encode()) / 1e6:.2f} MB')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'hr': hr, 'prevedi': lambda: prevedi(a), 'spoji': spoji, 'sql': sql}[a[0]]()
