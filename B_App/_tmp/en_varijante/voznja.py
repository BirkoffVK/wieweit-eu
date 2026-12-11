# Vožnja (Katalog) ed_02: en-GB → en-US, en-CA, en-AU. Metoda: A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md
# Baza se rekonstruira (Sprint 77) → ništa se ne upisuje; rezultat ostaje na disku (final/<grupa>/*.json), SQL tek nakon reorganizacije.
# Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje). Samo Haiku; Sonnet ne.
#
#   py -X utf8 voznja.py kopiraj              – bez modela: voznja/kopija/<grupa>/*.json (pravopis US/CA) + izvjestaj_kopija.txt
#   py -X utf8 voznja.py posalji [--da]       – JEDAN Haiku zahtjev po paketu za sve tri skupine (ispiše procjenu)
#   py -X utf8 voznja.py stanje
#   py -X utf8 voznja.py preuzmi              – voznja/izlaz/NNN.txt + stvarni trošak
#   py -X utf8 voznja.py spoji                – voznja/prijedlozi/<grupa>.tsv + sazetak.txt (kopija se NE mijenja)
import json, os, re, sys, datetime
from pathlib import Path
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
from pravopis import uskladi

R = Path(__file__).resolve().parent
D = R / 'voznja'
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
GRUPE = {'en-US': 'enus', 'en-CA': 'enca', 'en-AU': 'enau'}
KRATKO = {'US': 'en-US', 'CA': 'en-CA', 'AU': 'en-AU'}
# lokalna pitanja en-GB (britanska geografija) → ne kopiraju se; Claude piše 5 lokalnih po skupini (korak 5)
GEO = {'01.01.15': 'Thames', '01.02.14': 'Scotland', '01.03.19': 'English cathedral', '04.01.12': 'UK lake', '04.06.12': 'UK river'}
# kopira se, ali tekst je vezan uz UK / Njemačku → Haiku predlaže T po skupini
PREFORMULIRATI = {'03.05.10': 'Tube station', '05.06.08': 'hotel chain in the UK', '18.03.03': 'outside Germany',
                  '18.02.05': 'football club from England (US/CA: soccer)'}
# ručno: naziv koji pravopis namjerno ne mijenja (Tyre s velikim slovom = grad), a ovdje je guma
RUCNO_NAZIV = {('en-US', '19.06.06_026'): 'Tire', ('en-US', '19.06.06_075'): 'Tire',
               ('en-CA', '19.06.06_026'): 'Tire', ('en-CA', '19.06.06_075'): 'Tire'}
MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)        # $/M tokena, Haiku 5.5 u Batchu (−50 %)
PAKET = 4                    # pitanja po zahtjevu


def citaj(t):
    return json.loads((D / 'izvor' / f'{t}.json').read_text(encoding='utf-8'))['rows']


def kopiraj():
    izv = {t: citaj(t) for t in TABLICE}
    izvj = []
    for g, kratko in GRUPE.items():
        out, prom = {}, Counter()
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
                    r['kat_id'] = r['kat_id'].replace('kat_engb_', f'kat_{kratko}_')
                if r.get('sprache') == 'en':
                    if t == 'katalog_fragen_text':
                        for p in ('frage', 'grenzen'):
                            n = uskladi(r.get(p), g)
                            if n != r.get(p):
                                r[p] = n; prom[f'tekst pitanja ({p})'] += 1
                    if t == 'katalog_antworten_text':
                        stari = r['name'] or ''
                        al = list(r['aliase'] or [])
                        novo = RUCNO_NAZIV.get((g, r['code']), uskladi(stari, g))
                        if novo != stari:
                            r['name'] = novo
                            if stari.lower() not in {a.lower() for a in al}:
                                al.append(stari)            # britanski oblik ostaje alias (prepoznavanje)
                            prom['naziv odgovora'] += 1
                        for a in list(al):
                            na = uskladi(a, g)
                            if na != a and na.lower() not in {x.lower() for x in al} and na.lower() != r['name'].lower():
                                al.append(na); prom['dodan alias (pravopis)'] += 1
                        r['aliase'] = al
                nove.append(r)
            out[t] = nove
        p = D / 'kopija' / g
        p.mkdir(parents=True, exist_ok=True)
        for t, rows in out.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        print(f'{g}: ' + ' · '.join(f'{t.replace("katalog_", "")} {len(r)}' for t, r in out.items())
              + ' | pravopis: ' + (', '.join(f'{k} {v}' for k, v in prom.items()) or '–'))
        izvj.append(provjera(g, out) + ' | pravopis: ' + (', '.join(f'{k} {v}' for k, v in prom.items()) or '–'))
    (D / 'izvjestaj_kopija.txt').write_text('\n'.join(izvj) + '\n', encoding='utf-8')
    print('\n'.join(izvj))


def provjera(g, k):
    kod_f = Counter(r['code'] for r in k['katalog_fragen'])
    kod_a = Counter(r['code'] for r in k['katalog_antworten'])
    frage_bez = set(kod_f) - {r['code'] for r in k['katalog_fragen_text'] if r['sprache'] == 'en'}
    ant_bez = set(kod_a) - {r['code'] for r in k['katalog_antworten_text'] if r['sprache'] == 'en'}
    siroti = {r['frage_code'] for r in k['katalog_antworten']} - set(kod_f)
    dup = defaultdict(list)
    akt = {r['code'] for r in k['katalog_antworten'] if r['status'] == 'Aktivno'}
    for r in k['katalog_antworten_text']:
        if r['sprache'] == 'en' and r['code'] in akt:
            dup[(r['code'].split('_')[0], (r['name'] or '').strip().lower())].append(r['code'])
    dups = {kk: v for kk, v in dup.items() if len(v) > 1}
    return (f'{g}: pitanja {len(kod_f)} · odgovori {len(kod_a)} (aktivni {len(akt)}) · duple šifre {sum(v > 1 for v in kod_f.values())}/'
            f'{sum(v > 1 for v in kod_a.values())} · pitanja bez en {len(frage_bez)} · odgovori bez en {len(ant_bez)} · '
            f'odgovori bez pitanja {len(siroti)} · isti en naziv dvaput (aktivni) {len(dups)}')


# ---------- Haiku ----------
def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def blokovi():
    """Ulaz = en-GB izvor (britanski pravopis); isti blok vrijedi za sve tri skupine."""
    izv = {t: citaj(t) for t in TABLICE}
    ft = {r['code']: r['frage'] for r in izv['katalog_fragen_text'] if r['sprache'] == 'en' and r['code'] not in GEO}
    akt = {r['code'] for r in izv['katalog_antworten'] if r['status'] == 'Aktivno'}
    po = defaultdict(list)
    for r in izv['katalog_antworten_text']:
        if r['sprache'] == 'en' and r['code'] in akt:
            po[r['code'].split('_')[0]].append(r)
    out = []
    for c in sorted(ft):
        red = [f'Q\t{c}\t{ft[c]}' + ('\t[PREFORMULIRATI]' if c in PREFORMULIRATI else '')]
        for r in sorted(po[c], key=lambda r: r['code']):
            red.append(f'{r["code"].split("_")[1]}\t{r["name"]}' + (f'\t{"; ".join(r["aliase"])}' if r['aliase'] else ''))
        out.append((c, '\n'.join(red)))
    return out


def zahtjevi():
    upute = (R / 'upute' / 'voznja.md').read_text(encoding='utf-8')
    bl = blokovi()
    req = []
    for i in range(0, len(bl), PAKET):
        dio = bl[i:i + PAKET]
        req.append({'custom_id': f'v__{i // PAKET + 1:03d}',
                    'params': {'model': MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                               'system': upute,
                               'messages': [{'role': 'user', 'content':
                                             f'Obradi svih {len(dio)} pitanja ispod (za US, CA i AU).\n\n' + '\n\n'.join(b for _, b in dio)}]}})
    return req


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    req = zahtjevi()
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    ti = tu * 0.25 + 1200 * len(req)
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}), Vožnja en-US + en-CA + en-AU: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena)')
    (D / 'batch').mkdir(parents=True, exist_ok=True)
    ime = f'voznja_en_{datetime.datetime.now():%Y%m%d_%H%M}'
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
            n = r.custom_id.split('__')[1]
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens + (m.usage.cache_read_input_tokens or 0) + (m.usage.cache_creation_input_tokens or 0)
            iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto (max_tokens)')
            (D / 'izlaz').mkdir(parents=True, exist_ok=True)
            (D / 'izlaz' / f'{n}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} tokena · {usd:.3f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def grupe_iz(s):
    s = s.strip().upper()
    if s in ('ALL', 'SVE', '*'):
        return list(KRATKO.values())
    return [KRATKO[x.strip()] for x in s.split(',') if x.strip() in KRATKO]


def spoji():
    """Izlaz → prijedlozi/<grupa>.tsv (vrsta, pitanje, odgovor, staro, novo). Kopija se ne dira."""
    izv = {t: citaj(t) for t in ('katalog_fragen_text', 'katalog_antworten_text')}
    ft = {r['code']: r['frage'] for r in izv['katalog_fragen_text'] if r['sprache'] == 'en' and r['code'] not in GEO}
    at = {r['code']: r for r in izv['katalog_antworten_text'] if r['sprache'] == 'en'}
    red = {g: [] for g in GRUPE}
    cnt = {g: Counter() for g in GRUPE}
    vidjeno, losi, cur = set(), [], None
    for p in sorted((D / 'izlaz').glob('*.txt')):
        for l in p.read_text(encoding='utf-8').splitlines():
            l = l.replace('⇥', '\t').strip()
            if not l or l.startswith('```'):
                continue
            m = re.match(r'^=\s*(\d\d\.\d\d\.\d\d)\s*$', l)
            if m:
                vidjeno.add(m.group(1)); cur = None; continue
            f = [x.strip() for x in l.split('\t')]
            if f[0] == 'Q' and len(f) >= 2:
                cur = f[1]; vidjeno.add(cur); continue
            if cur is None or len(f) < 3 or not grupe_iz(f[1]):
                losi.append(f'{p.name}: {l[:120]}'); continue
            gr = grupe_iz(f[1])
            if f[0] == 'T':
                for g in gr:
                    red[g].append(('T', cur, '', ft.get(cur, ''), f[2])); cnt[g]['T'] += 1
            elif f[0] in ('M', 'A', 'X') and len(f) >= 3:
                kod = f'{cur}_{f[2]}'
                if kod not in at:
                    losi.append(f'{p.name}: nepoznat odgovor {kod}'); continue
                novo = f[3] if len(f) > 3 else ''
                if f[0] == 'A':
                    stari = set(a.lower() for a in at[kod]['aliase'] or []) | {(at[kod]['name'] or '').lower()}
                    novi = [a.strip() for a in novo.split(';') if a.strip() and a.strip().lower() not in stari]
                    if not novi:
                        continue
                    novo = '; '.join(novi)
                for g in gr:
                    red[g].append((f[0], cur, kod, at[kod]['name'], novo)); cnt[g][f[0]] += 1
            elif f[0] == 'N':
                for g in gr:
                    red[g].append(('N', cur, '', '', '; '.join(x for x in f[2:] if x))); cnt[g]['N'] += 1
            else:
                losi.append(f'{p.name}: {l[:120]}')
    (D / 'prijedlozi').mkdir(parents=True, exist_ok=True)
    nedostaje = sorted(set(ft) - vidjeno)
    sazetak = []
    for g in GRUPE:
        (D / 'prijedlozi' / f'{g}.tsv').write_text('vrsta\tpitanje\todgovor\tstaro\tnovo\n' + '\n'.join('\t'.join(r) for r in red[g]) + '\n',
                                                  encoding='utf-8')
        c = cnt[g]
        sazetak.append(f'{g}: tekst pitanja {c["T"]} · glavni naziv {c["M"]} · novi aliasi {c["A"]} · novi odgovori {c["N"]} · isključiti {c["X"]}')
    sazetak.append(f'pitanja bez odgovora modela: {len(nedostaje)}' + (f' ({", ".join(nedostaje)})' if nedostaje else '')
                   + f' · nečitljivih redaka {len(losi)}')
    sazetak += ['   ' + x for x in losi[:30]]
    (D / 'prijedlozi' / 'sazetak.txt').write_text('\n'.join(sazetak) + '\n', encoding='utf-8')
    print('\n'.join(sazetak))


if __name__ == '__main__':
    a = sys.argv[1:] or ['?']
    {'kopiraj': kopiraj, 'posalji': lambda: posalji(a[1:]), 'stanje': stanje, 'preuzmi': preuzmi,
     'spoji': spoji}.get(a[0], lambda: print(open(__file__, encoding='utf-8').read()[:1200]))()
