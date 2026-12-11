# Vožnja (Katalog) ed_02: de-DE → de-AT, de-CH. Sprint 77.
# Kopija iz baze (izvor/*.json, read-only izvoz) → skripte → Haiku batch (samo prilagodba vokabulara) → pregled.
# Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje). Samo Haiku; Sonnet ne.
#
#   py -X utf8 voznja.py kopiraj              – bez modela: kopija/<grupa>/*.json + oznake.tsv + izvjestaj_kopija.txt
#   py -X utf8 voznja.py posalji [--da]       – Haiku batch za obje skupine (ispiše procjenu)
#   py -X utf8 voznja.py stanje
#   py -X utf8 voznja.py preuzmi              – izlaz/<grupa>/NNN.txt + stvarni trošak
#   py -X utf8 voznja.py spoji                – prijedlozi/<grupa>.tsv + sazetak.txt (kopija se NE mijenja)
import json, os, re, sys, datetime
from pathlib import Path
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
GRUPE = {'de-AT': 'deat', 'de-CH': 'dech'}
# samo njemačka geografija → ne kopira se (čeka lokalna pitanja skupine)
GEO = {'01.02.07': 'Schleswig-Holstein', '01.03.08': 'Hansestadt', '01.05.11': 'Nordsee', '01.05.12': 'Ostsee', '04.03.09': 'Watt'}
# kopira se, ali tekst treba preformulirati (Haiku predlaže)
PREFORMULIRATI = {'05.06.08': 'Hotelkette in Deutschland', '18.03.03': 'außerhalb Deutschlands'}
MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)        # $/M tokena, Haiku 5.5 u Batchu (−50 %)
PAKET = 4                    # pitanja po zahtjevu


def citaj(t):
    return json.loads((D / 'izvor' / f'{t}.json').read_text(encoding='utf-8'))['rows']


def ss(s):
    return s.replace('ß', 'ss') if isinstance(s, str) else s


def kopiraj():
    izv = {t: citaj(t) for t in TABLICE}
    for g, kratko in GRUPE.items():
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
                    r['kat_id'] = r['kat_id'].replace('kat_dede_', f'kat_{kratko}_')
                if g == 'de-CH' and r.get('sprache') == 'de':
                    if t == 'katalog_fragen_text':
                        r['frage'] = ss(r['frage'])
                    if t == 'katalog_antworten_text':
                        stari = r['name'] or ''
                        al = list(r['aliase'] or [])
                        if 'ß' in stari:
                            r['name'] = ss(stari)
                            al.append(stari)                       # stari oblik ostaje alias (prepoznavanje)
                        al += [ss(a) for a in al if 'ß' in a and ss(a) not in al and ss(a) != r['name']]
                        r['aliase'] = al
                nove.append(r)
            out[t] = nove
        p = D / 'kopija' / g
        p.mkdir(parents=True, exist_ok=True)
        for t, rows in out.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        print(f'{g}: ' + ' · '.join(f'{t.replace("katalog_", "")} {len(r)}' for t, r in out.items()))
    provjere(izv)


def provjere(izv):
    linije = []
    fr = {r['code']: r for r in izv['katalog_fragen']}
    ft = {r['code']: r['frage'] for r in izv['katalog_fragen_text'] if r['sprache'] == 'de'}
    linije.append('# Oznake (de-AT, de-CH)\nšifra\toznaka\tpitanje')
    for c, n in GEO.items():
        linije.append(f'{c}\tIZOSTAVLJENO (njemačka geografija: {n})\t{ft.get(c, "")}')
    for c, n in PREFORMULIRATI.items():
        linije.append(f'{c}\tPREFORMULIRATI ({n})\t{ft.get(c, "")}')
    for c, r in sorted(fr.items()):
        if 'land:DE' in (r.get('geltung') or '') or 'Deutschland' in ft.get(c, '') and c not in GEO and c not in PREFORMULIRATI:
            if c not in GEO and c not in PREFORMULIRATI:
                linije.append(f'{c}\tPROVJERITI (Deutschland / land:DE)\t{ft.get(c, "")}')
    (D / 'oznake.tsv').write_text('\n'.join(linije) + '\n', encoding='utf-8')

    # provjere kopije
    izvj = []
    for g in GRUPE:
        k = {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        kod_f = Counter(r['code'] for r in k['katalog_fragen'])
        kod_a = Counter(r['code'] for r in k['katalog_antworten'])
        frage_bez = set(kod_f) - {r['code'] for r in k['katalog_fragen_text'] if r['sprache'] == 'de'}
        ant_bez = set(kod_a) - {r['code'] for r in k['katalog_antworten_text'] if r['sprache'] == 'de'}
        siroti = {r['frage_code'] for r in k['katalog_antworten']} - set(kod_f)
        dup = defaultdict(list)
        for r in k['katalog_antworten_text']:
            if r['sprache'] == 'de':
                dup[(r['code'].split('_')[0], (r['name'] or '').strip().lower())].append(r['code'])
        dups = {kk: v for kk, v in dup.items() if len(v) > 1}
        ostalo_ss = sum('ß' in (r.get('name') or '') + (r.get('frage') or '') for t in ('katalog_fragen_text', 'katalog_antworten_text')
                        for r in k[t] if r.get('sprache') == 'de')
        izvj.append(f'{g}: pitanja {len(kod_f)} · odgovori {len(kod_a)} (aktivni {sum(r["status"] == "Aktivno" for r in k["katalog_antworten"])}) · '
                    f'duple šifre pitanja {sum(v > 1 for v in kod_f.values())} / odgovora {sum(v > 1 for v in kod_a.values())} · '
                    f'pitanja bez de teksta {len(frage_bez)} · odgovori bez de teksta {len(ant_bez)} · odgovori bez pitanja {len(siroti)} · '
                    f'isti naziv dvaput u pitanju {len(dups)} · ß u de tekstu {ostalo_ss}')
        if dups:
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
    k = {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
    ft = {r['code']: r['frage'] for r in k['katalog_fragen_text'] if r['sprache'] == 'de'}
    akt = {r['code'] for r in k['katalog_antworten'] if r['status'] == 'Aktivno'}
    po = defaultdict(list)
    for r in k['katalog_antworten_text']:
        if r['sprache'] == 'de' and r['code'] in akt:
            po[r['code'].split('_')[0]].append(r)
    out = []
    for c in sorted(ft):
        red = [f'Q\t{c}\t{ft[c]}' + ('\t[PREFORMULIRATI]' if c in PREFORMULIRATI else '')]
        for r in sorted(po[c], key=lambda r: r['code']):
            red.append(f'{r["code"].split("_")[1]}\t{r["name"]}' + (f'\t{"; ".join(r["aliase"])}' if r['aliase'] else ''))
        out.append((c, '\n'.join(red)))
    return out


def zahtjevi():
    req = []
    for g in GRUPE:
        upute = (D / 'upute' / f'{g}.md').read_text(encoding='utf-8')
        bl = blokovi(g)
        for i in range(0, len(bl), PAKET):
            dio = bl[i:i + PAKET]
            req.append({'custom_id': f'{g}__{i // PAKET + 1:03d}',
                        'params': {'model': MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                                   'system': upute,
                                   'messages': [{'role': 'user', 'content':
                                                 f'Skupina: {g}. Obradi svih {len(dio)} pitanja ispod.\n\n' + '\n\n'.join(b for _, b in dio)}]}})
    return req


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    req = zahtjevi()
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    ti = tu * 0.15 + 800 * len(req)
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}), de-AT + de-CH: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'prilagodba_{datetime.datetime.now():%Y%m%d_%H%M}'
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
    """Izlaz → prijedlozi/<grupa>.tsv (vrsta, pitanje, odgovor, staro, novo). Kopija se ne dira."""
    (D / 'prijedlozi').mkdir(exist_ok=True)
    sazetak = []
    for g in GRUPE:
        k = {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in ('katalog_fragen_text', 'katalog_antworten_text')}
        ft = {r['code']: r['frage'] for r in k['katalog_fragen_text'] if r['sprache'] == 'de'}
        at = {r['code']: r for r in k['katalog_antworten_text'] if r['sprache'] == 'de'}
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
                f = l.split('\t')
                if f[0] == 'Q' and len(f) >= 2:
                    cur = f[1].strip(); vidjeno.add(cur); cnt['Q'] += 1; continue
                if cur is None:
                    losi.append(f'{p.name}: {l[:100]}'); continue
                if f[0] == 'T' and len(f) >= 2:
                    red.append(('T', cur, '', ft.get(cur, ''), f[1])); cnt['T'] += 1
                elif f[0] == 'A' and len(f) >= 3:
                    kod = f'{cur}_{f[1].strip()}'
                    if kod not in at:
                        losi.append(f'{p.name}: nepoznat odgovor {kod}'); continue
                    stari = set(a.lower() for a in at[kod]['aliase'] or []) | {(at[kod]['name'] or '').lower()}
                    novi = [a.strip() for a in f[2].split(';') if a.strip() and a.strip().lower() not in stari]
                    if novi:
                        red.append(('A', cur, kod, at[kod]['name'], '; '.join(novi))); cnt['A'] += 1
                elif f[0] == 'N' and len(f) >= 2:
                    red.append(('N', cur, '', '', '; '.join(x for x in f[1:] if x))); cnt['N'] += 1
                elif f[0] == 'X' and len(f) >= 2:
                    kod = f'{cur}_{f[1].strip()}'
                    red.append(('X', cur, kod, at.get(kod, {}).get('name', '?'), f[2] if len(f) > 2 else '')); cnt['X'] += 1
                else:
                    losi.append(f'{p.name}: {l[:100]}')
        nedostaje = sorted(set(ft) - vidjeno)
        (D / 'prijedlozi' / f'{g}.tsv').write_text('vrsta\tpitanje\todgovor\tstaro\tnovo\n' + '\n'.join('\t'.join(r) for r in red) + '\n', encoding='utf-8')
        sazetak.append(f'{g}: pitanja bez izmjene {cnt["="]} · s prijedlozima {cnt["Q"]} · nedostaje {len(nedostaje)} · '
                       f'tekst pitanja {cnt["T"]} · novi aliasi (odgovora) {cnt["A"]} · novi odgovori {cnt["N"]} · za isključiti {cnt["X"]} · '
                       f'nečitljivih redaka {len(losi)}')
        if nedostaje:
            sazetak.append('   nedostaje: ' + ', '.join(nedostaje))
        sazetak += ['   ' + x for x in losi[:20]]
    (D / 'prijedlozi' / 'sazetak.txt').write_text('\n'.join(sazetak) + '\n', encoding='utf-8')
    print('\n'.join(sazetak))


if __name__ == '__main__':
    a = sys.argv[1:] or ['?']
    {'kopiraj': lambda: kopiraj(), 'posalji': lambda: posalji(a[1:]), 'stanje': lambda: stanje(),
     'preuzmi': lambda: preuzmi(), 'spoji': lambda: spoji()}.get(a[0], lambda: print(__doc__ or open(__file__, encoding='utf-8').read()[:900]))()
