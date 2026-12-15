# 87-12 (Kresimir 14. 12. 2026: „IR pitanja – može u Haiku Batch“): IR pitanja za sljedeće regije po uputi
# A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md, po uzoru na ../ir_exyu_pitanja (DACH pitanja kao osnova: A opće → nova lista,
# B predložak → prilagodba regiji (primjer Ex-Yu), VAN → nova pitanja C za tu podgrupu). Haiku 5.5 Batch, Claude pregledava.
#   py -X utf8 regija.py <REG> posalji [--da]   – liste (A + B, 4 pitanja po zahtjevu) + nova pitanja (C, jedna podgrupa po zahtjevu)
#   py -X utf8 regija.py <REG> pregled          – izlaz → <REG>/pitanja.json + popis za pregled
#   py -X utf8 regija.py <REG> final            – <REG>/odabir.py (Claudeov pregled) → final/<jez>.json (šifre, pv, leichtigkeit)
#   py -X utf8 regija.py <REG> prevedi [--da]   – Haiku Batch na dodatne jezike (kopije: chf = fr, chi = it)
#   py -X utf8 regija.py <REG> spoji | sql
#   py -X utf8 regija.py stanje | preuzmi
import datetime
import importlib.util
import json
import re
import sys
from pathlib import Path

D = Path(__file__).parent
EX = D.parent / 'ir_exyu_pitanja'
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
sys.path.insert(0, str(EX))
import ir  # noqa: E402
from predlosci import B as EXYU_B, VAN as EXYU_VAN  # noqa: E402

ir.D = D
PAKET = 4
ED = '02'
PV = {5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400, 0: 400}
DANAS = '2026-12-14'

REG = {
    'BRIT': dict(zg='en-BRIT', jez='en', naziv='Interrail – Britanski otoci', blok=100,
                 regija_en='British Isles', jezik='British English', glagol='Name',
                 zemlje='Great Britain (England, Scotland, Wales), Northern Ireland and the Republic of Ireland',
                 jezici='English', prevedi={}, kopija={}),
    'FR': dict(zg='fr-FRMC', jez='fr', naziv='Interrail – Francuska i Monako', blok=115,
               regija_en='France and Monaco', jezik='French (as spoken in France)', glagol='Cite',
               zemlje='France (with Corsica), Monaco and French-speaking Switzerland (Geneva, Vaud, Neuchâtel, Jura, Fribourg, Valais)',
               jezici='French (France and Switzerland)', prevedi={}, kopija={'chf': 'fr'}),
    'APEN': dict(zg='it-APEN', jez='it', naziv='Interrail – Apenini i Malta', blok=130,
                 regija_en='Apennines and Malta', jezik='Italian', glagol='Cita',
                 zemlje='Italy, San Marino, Vatican City, Malta and Italian-speaking Switzerland (Ticino)',
                 jezici='Italian, Maltese and English', kopija={'chi': 'it'},
                 prevedi={'mt': 'Maltese (questions start with "Semmi")', 'en': 'English as used in Malta (questions start with "Name")'}),
    # ca (Katalonija, Andora) još nije u tablici jezici – kasnije
    'IBER': dict(zg='es-IBER', jez='es', naziv='Interrail – Iberija', blok=145,
                 regija_en='Iberia', jezik='Spanish (Spain)', glagol='Nombra',
                 zemlje='Spain (with the Balearic and Canary Islands), Portugal (with the Azores and Madeira), Andorra and Gibraltar',
                 jezici='Spanish, Portuguese, Catalan and English', kopija={},
                 prevedi={'pt': 'European Portuguese (questions start with "Nomeia")', 'en': 'British English as used in Gibraltar (questions start with "Name")',
                          'ca': 'Catalan (questions start with "Anomena")'}),
    'V4': dict(zg='pl-V4', jez='pl', naziv='Interrail – Srednja Europa (V4)', blok=160,
               regija_en='Central Europe (V4)', jezik='Polish', glagol='Wymień',
               zemlje='Poland, the Czech Republic, Slovakia and Hungary', jezici='Polish, Czech, Slovak and Hungarian', kopija={},
               prevedi={'cs': 'Czech (questions start with "Jmenuj")', 'sk': 'Slovak (questions start with "Vymenuj")',
                        'hu': 'Hungarian (questions start with "Nevezz meg")'}),
    'NORD': dict(zg='sv-NORD', jez='sv', naziv='Interrail – Sjever i Baltik', blok=175,
                 regija_en='Nordics and Baltics', jezik='Swedish', glagol='Nämn',
                 zemlje='Sweden, Norway, Denmark (with the Faroe Islands), Finland (with Åland), Iceland, Estonia, Latvia and Lithuania',
                 jezici='Swedish, Norwegian, Danish, Finnish, Icelandic, Estonian, Latvian and Lithuanian', kopija={},
                 prevedi={'nb': 'Norwegian Bokmål (questions start with "Nevn")', 'da': 'Danish (questions start with "Nævn")',
                          'fi': 'Finnish (questions start with "Mainitse")', 'is': 'Icelandic (questions start with "Nefndu")',
                          'et': 'Estonian (questions start with "Nimeta")', 'lv': 'Latvian (questions start with "Nosauc")',
                          'lt': 'Lithuanian (questions start with "Įvardyk")'}),
    'JIE': dict(zg='ro-JIE', jez='ro', naziv='Interrail – Jugoistok', blok=190,
                regija_en='Southeast Europe', jezik='Romanian', glagol='Numește',
                zemlje='Romania, Moldova, Bulgaria, Greece and Albania', jezici='Romanian, Bulgarian, Greek and Albanian', kopija={},
                prevedi={'bg': 'Bulgarian (questions start with "Назови")', 'el': 'Greek (questions start with "Ανέφερε")',
                         'sq': 'Albanian as spoken in Albania (questions start with "Përmend")'}),
    # lb (Luksemburg) još nije u tablici jezici – kasnije
    'BENELUX': dict(zg='nl-BENELUX', jez='nl', naziv='Interrail – Benelux', blok=205,
                    regija_en='Benelux', jezik='Dutch (Netherlands)', glagol='Noem',
                    zemlje='the Netherlands, Belgium and Luxembourg', jezici='Dutch, French, German and Luxembourgish', kopija={},
                    prevedi={'fr': 'French as used in Belgium (questions start with "Cite")', 'de': 'German (questions start with "Nenne")',
                             'lb': 'Luxembourgish (questions start with "Nenn")'}),
    # O11 (Kresimir 14. 12.): Simplon = Turska + turska dijaspora u DE, FR, NL, AT, BE (bez CH); šifra regije IR-TR
    'TR': dict(zg='tr-SIMPLON', jez='tr', naziv='Interrail – Simplon', blok=235,
               regija_en='Simplon (Türkiye and the Turkish diaspora)', jezik='Turkish',
               glagol='a natural Turkish imperative (e.g. "… söyle" / "… say" at the end of the sentence)',
               zemlje=('Türkiye together with the large Turkish communities in Germany, France, the Netherlands, Austria and Belgium '
                       '(questions about Türkiye and Turkish life that Turks in Türkiye and Turks in these countries both know)'),
               jezici='Turkish, German, French and Dutch', kopija={'at': 'de'},
               prevedi={'de': 'German (questions start with "Nenne")', 'fr': 'French (questions start with "Cite")',
                        'nl': 'Dutch (questions start with "Noem")'}),
    # ka, hy, az u tablici jezici od 14. 12. (Kresimir: „dodaj njih i ruski“)
    'ISTOK': dict(zg='uk-ISTOK', jez='uk', naziv='Interrail – Istok i Kavkaz', blok=220,
                  regija_en='East and Caucasus', jezik='Ukrainian', glagol='Назви',
                  zemlje='Ukraine, Georgia, Armenia and Azerbaijan', jezici='Ukrainian, Georgian, Armenian and Azerbaijani', kopija={},
                  prevedi={'ka': 'Georgian (Mkhedruli script; questions start with "დაასახელე")', 'hy': 'Eastern Armenian (Armenian script; questions start with "Նշիր")',
                           'az': 'Azerbaijani (Latin script; questions start with "Adını çək")'}),
}


def cfg(r):
    c = dict(REG[r], kod=r, ir=f'IR-{r}')
    c['dir'] = D / r
    return c


def upute(c, ime):
    t = (D / ime).read_text(encoding='utf-8')
    for k, v in {'REGIJA_EN': c['regija_en'], 'ZEMLJE': c['zemlje'], 'JEZICI': c['jezici'], 'JEZIK': c['jezik'], 'GLAGOL': c['glagol']}.items():
        t = t.replace('{' + k + '}', v)
    return t


def zahtjevi(c):
    dach = json.loads((EX / 'izvor' / 'dach_de.json').read_text(encoding='utf-8'))
    osn = json.loads((EX / 'izvor' / 'osnova.json').read_text(encoding='utf-8'))
    ime = {g['kod']: g['name'] for g in osn['gruppen']}
    req = []
    ul = upute(c, 'upute_liste.md')
    lst = [x for x in dach if x['code'] not in EXYU_VAN]
    for i in range(0, len(lst), PAKET):
        dio = lst[i:i + PAKET]
        txt = '\n\n'.join(f'Code: {x["code"]}\nGerman: {x["frage"]}\n' +
                          (f'Adapted for former Yugoslavia (example): {EXYU_B[x["code"]]}' if x['code'] in EXYU_B else 'Adapted example: (none – general question)')
                          for x in dio)
        req.append({'custom_id': f'{c["kod"]}__l__{i // PAKET + 1:03d}',
                    'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'high'}, 'system': ul,
                               'messages': [{'role': 'user', 'content': txt}]}})
    un = upute(c, 'upute_nova.md')
    for pod in sorted({x[:5] for x in EXYU_VAN}):
        postoje = sorted({f['frage'] for f in osn['fragen'] if f['code'].startswith(pod + '.')} |
                         {x['frage'] for x in dach if x['code'].startswith(pod + '.')})
        txt = (f'Group {pod[:2]}: {ime.get(pod[:2], "")}\nSubgroup {pod}: {ime.get(pod, "")}\n\nExisting questions in other games (do not repeat):\n'
               + '\n'.join(f'- {v}' for v in postoje))
        req.append({'custom_id': f'{c["kod"]}__n__{pod.replace(".", "_")}',
                    'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'high'}, 'system': un,
                               'messages': [{'role': 'user', 'content': txt}]}})
    return req


def batch(req, ime, izlaz, args, ti_po=6500):
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    ti = ti_po * len(req) if ti_po else tu * 1.2
    usd = tu / 1e6 * ir.CIJENA[0] + ti / 1e6 * ir.CIJENA[1]
    print(f'Haiku ({ir.MODEL}) {ime}: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + ≈ {ti / 1e6:.2f} M izlaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    cl = anthropic.Anthropic(api_key=ir.kljuc())
    b = cl.messages.batches.create(requests=req)
    (D / 'batch').mkdir(exist_ok=True)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'{ime}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': izlaz})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def posalji(regije, args):
    req = [r for x in regije for r in zahtjevi(cfg(x))]
    batch(req, 'ir_' + '_'.join(regije).lower(), 'izlaz', args)


def citaj(c):
    out = []
    for f in sorted((D / 'izlaz').glob(f'{c["kod"]}__*.txt')):
        q = None
        for red in f.read_text(encoding='utf-8').splitlines():
            if not red.strip() or red.startswith('```'):
                continue
            p = red.split('\t')
            if p[0] == 'X':
                continue
            if p[0] == 'Q':
                q = {'code': p[1].strip() if len(p) > 1 else '', 'datoteka': f.stem, 'frage': p[2].strip() if len(p) > 2 else '',
                     'grenzen': p[3].strip() if len(p) > 3 else '', 'antworten': []}
                out.append(q)
            elif q is not None and p[0].strip():
                try:
                    b = int((p[2] if len(p) > 2 else '').strip() or 0)
                except ValueError:
                    b = 0
                ime = p[0].strip()
                q['antworten'].append({'name': ime[:200], 'aliase': [a.strip() for a in (p[1] if len(p) > 1 else '').split(';') if a.strip() and a.strip() != ime],
                                       'b': b, 'j': len(p) > 3 and p[3].strip().upper() == 'J'})
    return out


def pregled(c):
    pit = citaj(c)
    c['dir'].mkdir(exist_ok=True)
    (c['dir'] / 'pitanja.json').write_text(json.dumps(pit, ensure_ascii=False, indent=1), encoding='utf-8')
    red = []
    for i, q in enumerate(pit):
        o = []
        if len(q['antworten']) < 10:
            o.append(f'MALO ({len(q["antworten"])})')
        imena = [a['name'].lower() for a in q['antworten']]
        if len(set(imena)) < len(imena):
            o.append('DUPLO')
        red.append(f'{i:3d} {q["code"]} [{len(q["antworten"])}] {q["frage"]} | {q["grenzen"][:90]} => '
                   f'{", ".join(a["name"] for a in q["antworten"][:6])}' + (f'   ⚠ {"; ".join(o)}' if o else ''))
    (c['dir'] / 'pregled.txt').write_text('\n'.join(red) + '\n', encoding='utf-8')
    print(f'{c["kod"]}: {len(pit)} pitanja, {sum(len(q["antworten"]) for q in pit)} odgovora → {c["dir"].name}/pregled.txt')


def j2(ant):
    j = [a for a in ant if a['j']][:2]
    for a in sorted((a for a in ant if not a['j']), key=lambda a: -a['b'] if a['b'] <= 3 else -1):
        if len(j) >= 2:
            break
        j.append(a)
    for a in ant:
        a['j'] = any(a is x for x in j)
    return ant


def sifre(c, q):
    """Isto pitanje = ista šifra (A: šifra IR-DACH 70+); B (prilagođeno) i C (novo) dobivaju blok regije (npr. 100+) po podgrupi."""
    dach_staro = json.loads((EX / 'izvor' / 'dach_de.json').read_text(encoding='utf-8'))
    dach_novo = json.loads((D.parent / 'ir_dach_pitanja' / 'final' / 'de.json').read_text(encoding='utf-8'))
    preko = {s['code']: n['code'] for s, n in zip(dach_staro, dach_novo)}
    po, out, uzeto = {}, [], set()
    for x in sorted(q, key=lambda x: x['code']):
        k = x['code']
        if k in preko and k not in EXYU_B and not x.get('prilagodeno') and preko[k] not in uzeto:
            out.append(preko[k]); uzeto.add(preko[k])
        else:
            pod = k[:5]
            po[pod] = po.get(pod, c['blok'] - 1) + 1
            out.append(f'{pod}.{po[pod]}')
    return sorted(q, key=lambda x: x['code']), out


def final(c):
    p = c['dir'] / 'odabir.py'
    if p.exists():
        spec = importlib.util.spec_from_file_location('odabir', p)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        pit = m.odabir(json.loads((c['dir'] / 'pitanja.json').read_text(encoding='utf-8')))
    else:
        pit = json.loads((c['dir'] / 'pitanja.json').read_text(encoding='utf-8'))
    pit = [x for x in pit if x['antworten']]
    q, sif = sifre(c, pit)
    out = []
    for x, kod in zip(q, sif):
        ant, vid = [], set()
        for a in x['antworten']:
            if a['name'].lower() not in vid:
                vid.add(a['name'].lower()); ant.append(dict(a))
        ant = j2(ant)
        top = sorted((a['b'] for a in ant), reverse=True)[:5]
        out.append({'code': kod, 'gruppe': kod[:2], 'untergruppe': kod[:5], 'frage': x['frage'], 'grenzen': x['grenzen'],
                    'leichtigkeit': max(1, min(10, round(2 * sum(top) / max(len(top), 1)))),
                    'antworten': [{'nr': f'{i + 1:03d}', 'name': a['name'], 'aliase': a['aliase'], 'pv': PV.get(a['b'], 400), 'j': a['j']}
                                  for i, a in enumerate(ant)]})
    dup = len(out) - len({x['code'] for x in out})
    (c['dir'] / 'final').mkdir(exist_ok=True)
    (c['dir'] / 'final' / f'{c["jez"]}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{c["kod"]} {c["jez"]}: {len(out)} pitanja, {sum(len(x["antworten"]) for x in out)} odgovora, duple šifre {dup}')


UPUTE_P = """You translate quiz questions and answer lists from {izvor} into {jezik} – for players of the Interrail game "{regija}".
Game: "Name …" – the player types one answer. Rules:
1. Translate question and limits naturally and briefly; all questions start with the same verb form.
2. Each answer: the name a speaker of this language really uses (places, brands, dishes: usual form in this language; otherwise the original).
   Aliases = other usual spellings in this language. No aliases in other languages.
3. Add nothing, leave nothing out, keep the order. Every number exactly once.
Output (only this, tab between fields):
Q\\t<code>\\t<question>\\t<limits>
<number>\\t<name>\\t<alias1; alias2>
"""


def prevedi(c, args):
    p = json.loads((c['dir'] / 'final' / f'{c["jez"]}.json').read_text(encoding='utf-8'))
    req = []
    samo = args[args.index('--jez') + 1].split(',') if '--jez' in args else None
    for j, opis in c['prevedi'].items():
        if samo and j not in samo:
            continue
        for i in range(0, len(p), 6):
            dio = p[i:i + 6]
            txt = '\n\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' +
                              '\n'.join(f'{a["nr"]}\t{a["name"]}\t{"; ".join(a["aliase"])}' for a in x['antworten']) for x in dio)
            req.append({'custom_id': f'{c["kod"]}__{j}__{i // 6 + 1:03d}',
                        'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                                   'system': UPUTE_P.format(izvor=c['jezik'], jezik=opis, regija=c['regija_en']),
                                   'messages': [{'role': 'user', 'content': txt}]}})
    if not req:
        print('Nema jezika za prijevod.'); return
    batch(req, f'prijevod_{c["kod"].lower()}', 'izlaz_prijevod', args, ti_po=0)


def tr_citaj(c, j):
    tr, q = {}, None
    for f in sorted((D / 'izlaz_prijevod').glob(f'{c["kod"]}__{j}__*.txt')):
        for red in f.read_text(encoding='utf-8').splitlines():
            s = red.split('\t')
            if s[0] == 'Q' and len(s) >= 3:
                q = s[1].strip(); tr[q] = {'frage': s[2].strip(), 'grenzen': s[3].strip() if len(s) > 3 else '', 'a': {}}
            elif q and re.fullmatch(r'\d{3}', s[0].strip()) and len(s) >= 2 and s[1].strip():
                tr[q]['a'][s[0].strip()] = {'name': s[1].strip(), 'aliase': [x.strip() for x in (s[2] if len(s) > 2 else '').split(';') if x.strip()]}
    return tr


def glagol(opis):
    m = re.search(r'start with "([^"]+)"', opis)
    return m.group(1) if m else ''


def dopuni(c, args):
    """Ponovo samo pitanja bez prijevoda, s odgovorima koji nedostaju ili s pogrešnim početkom (neprevedeno)."""
    p = json.loads((c['dir'] / 'final' / f'{c["jez"]}.json').read_text(encoding='utf-8'))
    req = []
    for j, opis in c['prevedi'].items():
        tr, g = tr_citaj(c, j), glagol(opis)
        los = [x for x in p if x['code'] not in tr or any(a['nr'] not in tr[x['code']]['a'] for a in x['antworten'])
               or (g and not tr[x['code']]['frage'].startswith(g))]
        for i in range(0, len(los), 3):
            dio = los[i:i + 3]
            txt = '\n\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' +
                              '\n'.join(f'{a["nr"]}\t{a["name"]}\t{"; ".join(a["aliase"])}' for a in x['antworten']) for x in dio)
            req.append({'custom_id': f'{c["kod"]}__{j}__d{i // 3 + 1:02d}',
                        'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                                   'system': UPUTE_P.format(izvor=c['jezik'], jezik=opis, regija=c['regija_en']) +
                                             (f'\nEvery question MUST start with "{g}".' if g else ''),
                                   'messages': [{'role': 'user', 'content': txt}]}})
        print(f'{c["kod"]} {j}: {len(los)} pitanja ponovo')
    if req:
        batch(req, f'dopuna_{c["kod"].lower()}', 'izlaz_prijevod', args, ti_po=0)


NORM = {'fr': [('Citez', 'Cite')], 'lv': [('Nosauciet', 'Nosauc')], 'sq': [('Emërto', 'Përmend')]}  # isti početni glagol u svim pitanjima


def spoji(c):
    F = c['dir'] / 'final'
    p = json.loads((F / f'{c["jez"]}.json').read_text(encoding='utf-8'))
    for j in c['prevedi']:
        tr, q = {}, None
        for f in sorted((D / 'izlaz_prijevod').glob(f'{c["kod"]}__{j}__*.txt')):
            for red in f.read_text(encoding='utf-8').splitlines():
                s = red.split('\t')
                if s[0] == 'Q' and len(s) >= 3:
                    q = s[1].strip(); tr[q] = {'frage': s[2].strip(), 'grenzen': s[3].strip() if len(s) > 3 else '', 'a': {}}
                elif q and re.fullmatch(r'\d{3}', s[0].strip()) and len(s) >= 2 and s[1].strip():
                    tr[q]['a'][s[0].strip()] = {'name': s[1].strip(), 'aliase': [x.strip() for x in (s[2] if len(s) > 2 else '').split(';') if x.strip()]}
        out, fq, fa = [], [], 0
        for x in p:
            t = tr.get(x['code'])
            if not t:
                fq.append(x['code']); continue
            ant = []
            for a in x['antworten']:
                ta = t['a'].get(a['nr'])
                if not ta:
                    fa += 1; continue
                ant.append(dict(a, name=ta['name'][:200], aliase=[y for y in ta['aliase'] if y != ta['name']]))
            fr = t['frage']
            for staro, novo in NORM.get(j, []):
                if fr.startswith(staro + ' '):
                    fr = novo + fr[len(staro):]
            out.append(dict(x, frage=fr, grenzen=t['grenzen'], antworten=ant))
        (F / f'{j}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'{j}: {len(out)} pitanja · bez prijevoda {len(fq)} {fq[:5]} · odgovora bez prijevoda {fa} · počeci {sorted({x["frage"].split(" ")[0] for x in out})[:5]}')


def sql(c):
    F = c['dir'] / 'final'
    osn = json.loads((F / f'{c["jez"]}.json').read_text(encoding='utf-8'))
    jez = {c['jez']: osn}
    for j in c['prevedi']:
        if (F / f'{j}.json').exists():
            jez[j] = json.loads((F / f'{j}.json').read_text(encoding='utf-8'))
    for j, izv in c['kopija'].items():
        jez[j] = jez[izv]
    zg, razina = c['zg'], f'ir:{c["ir"]}'
    fr, ft, an, at = [], [], [], []
    for x in osn:
        fr.append({'zielgruppe': zg, 'edition': ED, 'code': x['code'], 'gruppe': x['gruppe'], 'untergruppe': x['untergruppe'], 'razina': razina,
                   'typ': 'offen', 'komplett': False, 'kurzliste': False, 'leichtigkeit': x['leichtigkeit'], 'aktiv': True, 'freigabe': False,
                   'status': 'bereit', 'status_katalog': 'Spremno', 'qa': '00', 'version': 1, 'antworten_art': 'universal', 'geltung': razina,
                   'quelle': f'haiku + claude {DANAS} ({c["ir"]}, 87-12)', 'quelle_sprache': c['jez'], 'stand': DANAS, 'meta': {}})
        for a in x['antworten']:
            an.append({'zielgruppe': zg, 'edition': ED, 'code': f'{x["code"]}_{a["nr"]}', 'frage_code': x['code'], 'status': 'Aktivno', 'aktiv': True,
                       'jackpot': a['j'], 'qa': '00', 'version': 1, 'quelle_sprache': c['jez']})
    for j, l in jez.items():
        for x in l:
            ft.append({'zielgruppe': zg, 'edition': ED, 'code': x['code'], 'sprache': j, 'frage': x['frage'], 'grenzen': x['grenzen'] or None,
                       'qa': '00', 'version': 1})
            for a in x['antworten']:
                at.append({'zielgruppe': zg, 'edition': ED, 'code': f'{x["code"]}_{a["nr"]}', 'sprache': j, 'name': a['name'], 'aliase': a['aliase'],
                           'pv_monat': a['pv'], 'pv_quelle': 'schaetzung', 'pv_hinweis': f'Haiku / Claude poznatost 1–5, {DANAS}', 'qa': '00', 'version': 1})
    lit = lambda o: "$j$" + json.dumps(o, ensure_ascii=False) + "$j$"
    mig = D.parent.parent / 'supabase' / 'migrations'
    dodatni = [j for j in jez if j != c['jez']]
    izvor = (f'-- 87-12 {c["ir"]}: izvor pitanja {zg} (osnovni {c["jez"]}, dodatni {", ".join(dodatni) or "–"}), izdanje {ED}\n'
             f'insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)\n'
             f"values ('{zg}', '{c['jez']}', '{c['ir']}', '{c['naziv']}', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), "
             f"array[{', '.join(repr(j) for j in dodatni)}]::text[])\non conflict (id) do nothing;\n")
    pref = f'20261214360000_ir_{c["kod"].lower()}_pitanja'
    (mig / f'{pref}_00_izvor.sql').write_text(izvor, encoding='utf-8')
    n = 0
    for tab, rows in [('katalog_fragen', fr), ('katalog_fragen_text', ft), ('katalog_antworten', an), ('katalog_antworten_text', at)]:
        for i in range(0, len(rows), 2500):
            n += 1
            dio = rows[i:i + 2500]
            st = list(dio[0].keys())
            s = (f'-- 87-12 {c["ir"]}: {tab} ({len(dio)} redaka) – Haiku Batch + Claudeov pregled {DANAS}, bez odobrenja\n'
                 f'insert into public.{tab} ({", ".join(st)})\nselect {", ".join(st)} from jsonb_populate_recordset(null::public.{tab}, {lit(dio)}::jsonb)\n'
                 'on conflict do nothing;\n')
            (mig / f'{pref}_{n:02d}.sql').write_text(s, encoding='utf-8')
    print(f'{c["kod"]}: {len(osn)} pitanja, {len(an)} odgovora × {len(jez)} jezika → {n + 1} SQL datoteka')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('stanje', 'preuzmi'):
        {'stanje': ir.stanje, 'preuzmi': ir.preuzmi}[a[0] if a else 'stanje'](); sys.exit()
    regije, korak = a[0].split(','), a[1]
    if korak == 'posalji':
        posalji(regije, a)
    else:
        for r in regije:
            c = cfg(r)
            {'pregled': lambda: pregled(c), 'final': lambda: final(c), 'prevedi': lambda: prevedi(c, a), 'dopuni': lambda: dopuni(c, a), 'spoji': lambda: spoji(c),
             'sql': lambda: sql(c)}[korak]()
