# Vožnja (Katalog) ed_02: hr-HR → sr-RS, bs-BA (bliski jezik). 10. 12. 2026.
# Metoda: A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md. Uzorak: _tmp/voznja_varijante/.
# Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje). Samo Haiku; Sonnet ne.
#
#   py -X utf8 voznja.py kopiraj              – bez modela: kopija/<grupa>/*.json (+ redak sr/bs = kopija hr) + izvjestaj_kopija.txt
#   py -X utf8 voznja.py posalji [--da]       – Haiku batch za obje skupine (bez --da samo procjena)
#   py -X utf8 voznja.py stanje
#   py -X utf8 voznja.py preuzmi              – izlaz/<grupa>/NNN.txt + stvarni trošak
#   py -X utf8 voznja.py spoji                – prijedlozi/<grupa>.tsv + sazetak.txt (kopija se NE mijenja)
import json, os, re, sys, datetime
from pathlib import Path
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
GRUPE = {'sr-RS': ('srrs', 'sr'), 'bs-BA': ('bsba', 'bs')}
# hrvatska geografija → ne kopira se (lokalna pitanja skupine dopisuje Claude)
GEO = {'01.02.12': 'Dalmacija', '01.02.13': 'Istra/Kvarner', '01.03.18': 'sjedište županije', '01.04.13': 'Slavonija',
       '01.05.19': 'hrvatska obala'}
# 01.01.14 „Sava ili Drava“ → bez Drave, s rijekama zemlje (Kresimir 10. 12.)
RIJEKE = {
    'sr-RS': {'hr': 'Navedi grad na Savi, Drini ili Moravi.', 'de': 'Nenne eine Stadt an der Save, Drina oder Morava.',
              'en': 'Name a town on the Sava, Drina or Morava.'},
    'bs-BA': {'hr': 'Navedi grad na Savi, Drini, Bosni, Vrbasu, Uni ili Neretvi.',
              'de': 'Nenne eine Stadt an der Save, Drina, Bosna, Vrbas, Una oder Neretva.',
              'en': 'Name a town on the Sava, Drina, Bosna, Vrbas, Una or Neretva.'},
}
SAMO_DRAVA = {'Maribor', 'Osijek', 'Varaždin', 'Ptuj', 'Villach', 'Spittal an der Drau', 'Lienz', 'Dravograd', 'Ormož', 'Belišće',
              'Donji Miholjac', 'Barcs', 'Legrad', 'Ruše'}
MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)        # $/M tokena, Haiku 5.5 u Batchu (−50 %), kao u _tmp/voznja_varijante
PAKET = 200                  # najviše odgovora po zahtjevu (pitanja se ne dijele)


def citaj(t):
    return json.loads((D / 'izvor' / f'{t}.json').read_text(encoding='utf-8'))['rows']


def ucitaj(g, tablice=TABLICE):
    return {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in tablice}


def kopiraj():
    izv = {t: citaj(t) for t in TABLICE}
    drava = {r['code'] for r in izv['katalog_antworten_text']
             if r['sprache'] == 'hr' and r['code'].startswith('01.01.14_') and r['name'] in SAMO_DRAVA}
    for g, (kratko, jez) in GRUPE.items():
        out = {}
        for t, rows in izv.items():
            nove = []
            for r in rows:
                fc = r.get('frage_code') or r['code'].split('_')[0]
                if fc in GEO:
                    continue
                r = dict(r)
                r['zielgruppe'] = g
                r['qa'] = '00'
                r.pop('geaendert', None)
                if t == 'katalog_fragen':
                    r['kat_id'] = r['kat_id'].replace('kat_hrhr_', f'kat_{kratko}_')
                if t == 'katalog_antworten' and r['code'] in drava:
                    r['status'] = 'Neaktivno'
                if t == 'katalog_fragen_text' and r['code'] == '01.01.14':
                    r['frage'] = RIJEKE[g][r['sprache']]
                nove.append(r)
                if t.endswith('_text') and r['sprache'] == 'hr':
                    s = dict(r, sprache=jez, aliase=list(r.get('aliase') or []))   # polazište: hrvatski tekst, Haiku predlaže razlike
                    nove.append(s)
            out[t] = nove
        p = D / 'kopija' / g
        p.mkdir(parents=True, exist_ok=True)
        for t, rows in out.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        print(f'{g}: ' + ' · '.join(f'{t.replace("katalog_", "")} {len(r)}' for t, r in out.items()) + f' · Drava isključeno {len(drava)}')
    provjere()


def provjere():
    izvj = []
    for g, (_, jez) in GRUPE.items():
        k = ucitaj(g)
        kod_f = Counter(r['code'] for r in k['katalog_fragen'])
        kod_a = Counter(r['code'] for r in k['katalog_antworten'])
        tekst = lambda t, j: {r['code'] for r in k[t] if r['sprache'] == j}
        siroti = {r['frage_code'] for r in k['katalog_antworten']} - set(kod_f)
        dup = defaultdict(list)
        for r in k['katalog_antworten_text']:
            if r['sprache'] == jez:
                dup[(r['code'].split('_')[0], (r['name'] or '').strip().lower())].append(r['code'])
        dups = {kk: v for kk, v in dup.items() if len(v) > 1}
        izvj.append(f'{g}: pitanja {len(kod_f)} · odgovori {len(kod_a)} (aktivni {sum(r["status"] == "Aktivno" for r in k["katalog_antworten"])}) · '
                    f'duple šifre pitanja {sum(v > 1 for v in kod_f.values())} / odgovora {sum(v > 1 for v in kod_a.values())} · '
                    f'pitanja bez {jez} teksta {len(set(kod_f) - tekst("katalog_fragen_text", jez))} · '
                    f'odgovori bez {jez} teksta {len(set(kod_a) - tekst("katalog_antworten_text", jez))} · odgovori bez pitanja {len(siroti)} · '
                    f'isti naziv dvaput u pitanju {len(dups)}')
        izvj += [f'   dup {kk[0]} „{kk[1]}“: {", ".join(v)}' for kk, v in list(dups.items())[:30]]
    (D / 'izvjestaj_kopija.txt').write_text('\n'.join(izvj) + '\n', encoding='utf-8')
    print('\n'.join(izvj))


# ---------- Haiku ----------
def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def blokovi(g):
    jez = GRUPE[g][1]
    k = ucitaj(g)
    ft = {r['code']: r['frage'] for r in k['katalog_fragen_text'] if r['sprache'] == jez}
    akt = {r['code'] for r in k['katalog_antworten'] if r['status'] == 'Aktivno'}
    po = defaultdict(list)
    for r in k['katalog_antworten_text']:
        if r['sprache'] == jez and r['code'] in akt:
            po[r['code'].split('_')[0]].append(r)
    out = []
    for c in sorted(ft):
        red = [f'Q\t{c}\t{ft[c]}']
        for r in sorted(po[c], key=lambda r: r['code']):
            red.append(f'{r["code"].split("_")[1]}\t{r["name"]}' + (f'\t{"; ".join(r["aliase"])}' if r['aliase'] else ''))
        out.append((c, len(red) - 1, '\n'.join(red)))
    return out


def zahtjevi():
    req = []
    for g in GRUPE:
        upute = (D / 'upute' / f'{g}.md').read_text(encoding='utf-8')
        paketi, cur, n = [], [], 0
        for b in blokovi(g):
            if cur and n + b[1] > PAKET:
                paketi.append(cur); cur, n = [], 0
            cur.append(b); n += b[1]
        if cur:
            paketi.append(cur)
        for i, dio in enumerate(paketi, 1):
            req.append({'custom_id': f'{g}__{i:03d}',
                        'params': {'model': MODEL, 'max_tokens': 24000, 'output_config': {'effort': 'low'},
                                   'system': upute,
                                   'messages': [{'role': 'user', 'content':
                                                 f'Skupina: {g}. Obradi svih {len(dio)} pitanja ispod.\n\n' + '\n\n'.join(b for _, _, b in dio)}]}})
    return req


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    req = zahtjevi()
    udio = {'sr-RS': 0.45, 'bs-BA': 0.15}          # procjena: udio odgovora koji se mijenja (sr: ekavica + fonetski zapis stranih imena)
    tu = ti = 0
    for g in GRUPE:
        rg = [r for r in req if r['custom_id'].startswith(g)]
        zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in rg)
        odg = sum(r['params']['messages'][0]['content'].count('\n') for r in rg)
        tu_g, ti_g = zn / 3.0, odg * udio[g] * 14 + 300 * len(rg)
        print(f'  {g}: {len(rg)} zahtjeva · ≈ {tu_g / 1e3:.0f}k ulaz · {ti_g / 1e3:.0f}k izlaz tokena')
        tu += tu_g; ti += ti_g
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}), sr-RS + bs-BA: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'prijevod_{datetime.datetime.now():%Y%m%d_%H%M}'
    with open(D / 'batch' / f'zahtjevi_{ime}.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    b = c.messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'ime': ime, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id} ({b.processing_status})')


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id'])
        rc = b.request_counts
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored} · '
              f'isteklo {rc.expired}{"  (preuzeto)" if s["preuzeto"] else ""}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']:
            continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print(f'{s["ime"]}: još nije gotovo ({b.processing_status})'); continue
        ul = iz = 0; greske = []
        for r in c.messages.batches.results(s['id']):
            g, n = r.custom_id.split('__')
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens + (m.usage.cache_read_input_tokens or 0) + (m.usage.cache_creation_input_tokens or 0)
            iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto (max_tokens)')
            p = D / 'izlaz' / g
            p.mkdir(parents=True, exist_ok=True)
            (p / f'{n}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} tokena · {usd:.3f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def spoji():
    """Izlaz → prijedlozi/<grupa>.tsv (vrsta, pitanje, odgovor, staro, novo). Kopija se ne dira.
    Vrste: T tekst pitanja · R novi naziv odgovora (stari ostaje alias) · A novi aliasi · N novi odgovor."""
    (D / 'prijedlozi').mkdir(exist_ok=True)
    sazetak = []
    for g, (_, jez) in GRUPE.items():
        k = ucitaj(g, ('katalog_fragen_text', 'katalog_antworten_text'))
        ft = {r['code']: r['frage'] for r in k['katalog_fragen_text'] if r['sprache'] == jez}
        at = {r['code']: r for r in k['katalog_antworten_text'] if r['sprache'] == jez}
        red, vidjeno, cnt, losi = [], set(), Counter(), []
        cur = None
        for p in sorted((D / 'izlaz' / g).glob('*.txt')):
            for l in p.read_text(encoding='utf-8').splitlines():
                l = l.replace('⇥', '\t').strip()
                if not l or l.startswith('```'):
                    continue
                m = re.match(r'^=\s*(\d\d\.\d\d\.\d\d)\s*$', l)
                if m:
                    vidjeno.add(m.group(1)); cnt['='] += 1; cur = None; continue
                f = [x.strip() for x in l.split('\t')]
                if f[0] == 'Q' and len(f) >= 2:
                    cur = f[1]; vidjeno.add(cur); cnt['Q'] += 1; continue
                if cur is None:
                    losi.append(f'{p.name}: {l[:100]}'); continue
                if f[0] == 'T' and len(f) >= 2:
                    if f[1] != ft.get(cur):
                        red.append(('T', cur, '', ft.get(cur, ''), f[1])); cnt['T'] += 1
                elif re.fullmatch(r'\d{1,3}', f[0]) and len(f) >= 2:
                    kod = f'{cur}_{f[0].zfill(3)}'
                    if kod not in at:
                        losi.append(f'{p.name}: nepoznat odgovor {kod}'); continue
                    if f[1] and f[1] != at[kod]['name']:
                        red.append(('R', cur, kod, at[kod]['name'], f[1])); cnt['R'] += 1
                elif f[0] == 'A' and len(f) >= 3:
                    kod = f'{cur}_{f[1].zfill(3)}'
                    if kod not in at:
                        losi.append(f'{p.name}: nepoznat odgovor {kod}'); continue
                    stari = set(a.lower() for a in at[kod]['aliase'] or []) | {(at[kod]['name'] or '').lower()}
                    novi = [a.strip() for a in f[2].split(';') if a.strip() and a.strip().lower() not in stari]
                    if novi:
                        red.append(('A', cur, kod, at[kod]['name'], '; '.join(novi))); cnt['A'] += 1
                elif f[0] == 'N' and len(f) >= 2:
                    red.append(('N', cur, '', '', '; '.join(x for x in f[1:] if x))); cnt['N'] += 1
                else:
                    losi.append(f'{p.name}: {l[:100]}')
        nedostaje = sorted(set(ft) - vidjeno)
        (D / 'prijedlozi' / f'{g}.tsv').write_text('vrsta\tpitanje\todgovor\tstaro\tnovo\n' + '\n'.join('\t'.join(r) for r in red) + '\n', encoding='utf-8')
        sazetak.append(f'{g}: pitanja bez izmjene {cnt["="]} · s prijedlozima {cnt["Q"]} · nedostaje {len(nedostaje)} · '
                       f'tekst pitanja {cnt["T"]} · novi nazivi {cnt["R"]} · novi aliasi (odgovora) {cnt["A"]} · novi odgovori {cnt["N"]} · '
                       f'nečitljivih redaka {len(losi)}')
        if nedostaje:
            sazetak.append('   nedostaje: ' + ', '.join(nedostaje))
        sazetak += ['   ' + x for x in losi[:20]]
    (D / 'prijedlozi' / 'sazetak.txt').write_text('\n'.join(sazetak) + '\n', encoding='utf-8')
    print('\n'.join(sazetak))


if __name__ == '__main__':
    a = sys.argv[1:] or ['?']
    {'kopiraj': lambda: kopiraj(), 'posalji': lambda: posalji(a[1:]), 'stanje': lambda: stanje(),
     'preuzmi': lambda: preuzmi(), 'spoji': lambda: spoji()}.get(a[0], lambda: print(open(__file__, encoding='utf-8').read()[:900]))()
