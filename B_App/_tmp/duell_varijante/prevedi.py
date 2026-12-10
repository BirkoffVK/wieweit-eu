# Duel ed_02 → varijante skupina (de-AT, de-CH iz de-DE; sr-RS, bs-BA iz hr-HR) preko Anthropic Batch API-ja.
# Haiku prevodi / prilagođava, Sonnet pregledava i vraća samo ispravke. Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje).
#
#   py prevedi.py razvrstaj                         – bez modela: izvor → ulaz/<grupa>/ (geo.tsv, rad.tsv, pilot.tsv)
#   py prevedi.py posalji prijevod [--pilot] [--ponovo] [--da] [grupe…]   – Haiku batch (--ponovo: samo nedostajuća / neispravna)
#   py prevedi.py posalji pregled  [--pilot] [--da] [grupe…]   – Sonnet batch (nakon preuzetog prijevoda)
#   py prevedi.py stanje                            – stanje batcheva
#   py prevedi.py preuzmi                           – rezultati → izlaz/<grupa>/<korak>/NNN.txt + trošak
#   py prevedi.py spoji [--pilot] [grupe…]          – final/<grupa>/fragen.tsv (+ sr: fragen_cyr.tsv) + izvjestaj.txt
import json, os, re, sys, datetime
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

D = Path(__file__).resolve().parent
TMP = D.parent
IZVOR = {'deDE': TMP / 'duell_ed02_deDE', 'hrHR': TMP / 'duell_ed02_hrHR'}

# geo = pitanja Kataloga vezana uz zemlju izvora → u varijanti se ne prevode (neaktivna dok skupina ne dobije svoj Katalog)
GRUPE = {
    'de-AT': {'izvor': 'deDE', 'geo': ['01.02.07', '01.03.08', '01.05.11', '01.05.12', '04.03.09']},
    'de-CH': {'izvor': 'deDE', 'geo': ['01.02.07', '01.03.08', '01.05.11', '01.05.12', '04.03.09']},
    'sr-RS': {'izvor': 'hrHR', 'geo': ['01.02.13', '01.03.18', '01.04.13', '01.05.19']},
    'bs-BA': {'izvor': 'hrHR', 'geo': ['01.02.13', '01.03.18', '01.04.13', '01.05.19']},
}
MODEL = {'prijevod': 'claude-haiku-5-5', 'pregled': 'claude-sonnet-5-5', 'dorada': 'claude-sonnet-5-5'}
EFFORT = {'prijevod': 'low', 'pregled': 'medium', 'dorada': 'low'}
CIJENA = {'claude-haiku-5-5': (0.05, 0.25), 'claude-sonnet-5-5': (1.0, 5.0)}   # $/M tokena, Batch (−50 %)
PAKET = 50          # pitanja po zahtjevu
PILOT = 300         # pitanja po grupi u pilotu


def citaj_fragen(p):
    out, cur = [], None
    for l in p.read_text(encoding='utf-8').splitlines():
        if not l.strip():
            continue
        f = l.split('\t')
        if f[0] == 'Q':
            cur = {'code': f[1], 'typ': f[2], 'vrsta': f[3], 'tezina': f[4], 'q': f[5], 'opt': []}
            out.append(cur)
        elif f[0] in ('R', 'F') and cur is not None:
            cur['opt'].append((f[0], f[1], f[2] if len(f) > 2 else ''))
    return out


def blok(it, q=None, status=None):
    head = ['Q', it['code']] + ([status] if status else []) + [q if q is not None else it['q']]
    return '\n'.join(['\t'.join(head)] + ['\t'.join(o) for o in it['opt']])


def ausschluss(izv):
    p = IZVOR[izv] / 'ausschluss.tsv'
    if not p.exists():
        return set()
    return {l.split('\t')[0] for l in p.read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')}


def razvrstaj():
    for g, cfg in GRUPE.items():
        izv = cfg['izvor']
        fr = citaj_fragen(IZVOR[izv] / 'final' / 'fragen.tsv')
        ex = ausschluss(izv)
        fr = [x for x in fr if x['code'] not in ex]
        geo = [x for x in fr if x['code'].split('_')[0] in cfg['geo']]
        rad = [x for x in fr if x['code'].split('_')[0] not in cfg['geo']]
        u = D / 'ulaz' / g
        u.mkdir(parents=True, exist_ok=True)
        (u / 'geo.tsv').write_text('\n'.join(x['code'] for x in geo) + '\n', encoding='utf-8')
        (u / 'rad.tsv').write_text('\n'.join(x['code'] for x in rad) + '\n', encoding='utf-8')
        korak = max(1, len(rad) // PILOT)
        (u / 'pilot.tsv').write_text('\n'.join(x['code'] for x in rad[::korak][:PILOT]) + '\n', encoding='utf-8')
        print(f'{g}: izvor {izv} {len(fr)} · geo (izostavljeno) {len(geo)} · za obradu {len(rad)} · pilot {min(PILOT, len(rad[::korak]))}')


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def stavke(g, pilot):
    cfg = GRUPE[g]
    sve = {x['code']: x for x in citaj_fragen(IZVOR[cfg['izvor']] / 'final' / 'fragen.tsv')}
    lista = (D / 'ulaz' / g / ('pilot.tsv' if pilot else 'rad.tsv')).read_text(encoding='utf-8').split()
    return [sve[c] for c in lista]


# ---------- izlaz modela ----------
def parsiraj(txt):
    """Vraća {code: ('=',) | ('X', razlog) | ('B', status, q, [(R/F, text, obj)…])}."""
    # tolerantno: „⇥“ umjesto TAB-a; zaglavlje „Q⇥šifra⇥S⇥pitanje“, „Q šifra pitanje“, „J šifra“ + pitanje u sljedećem retku …
    CODE = r'\d\d\.\d\d\.\d\d_\d{3}'
    res, cur = {}, None
    for l in txt.replace('⇥', '\t').splitlines():
        l = l.rstrip('\r')
        if not l.strip() or l.startswith('```'):
            continue
        m = re.match(rf'^=\s*({CODE})', l)
        if m:
            res[m.group(1)] = ('=',); cur = None; continue
        m = re.match(rf'^X\s+({CODE})\s*(.*)$', l)
        if m:
            res[m.group(1)] = ('X', m.group(2).strip()); cur = None; continue
        f = l.split('\t')
        if f[0].strip() in ('R', 'F') and len(f) >= 2:
            if cur is not None:
                cur[2].append((f[0].strip(), f[1].strip(), f[2].strip() if len(f) > 2 else ''))
            continue
        m = re.match(rf'^\s*(?:Q\s*)?({CODE})(.*)$', l)
        if m:
            ostatak = [t for t in re.split(r'\t', m.group(2)) if t.strip()]
            if ostatak and ostatak[0].strip() == 'X':      # „Q⇥šifra⇥X⇥razlog“ = izbaci
                res[m.group(1)] = ('X', ' '.join(ostatak[1:]).strip()); cur = None; continue
            status = ''
            if ostatak and re.fullmatch(r'[\s:=]*(STATUS\s*)?[JPTK][\s:=]*', ostatak[0]):
                status = re.sub(r'[^JPTK]', '', ostatak.pop(0).replace('STATUS', ''))
            q = '\t'.join(ostatak).strip()
            m2 = re.match(r'^([JPTK])\s+(.*)$', q) if not status else None   # „Q šifra T pitanje“ bez TAB-a
            if m2:
                status, q = m2.group(1), m2.group(2)
            cur = [status or 'T', q, []]; res[m.group(1)] = cur; continue
        m = re.match(rf'^([JPTK])\s+({CODE})\s*(.*)$', l)       # „J šifra“ (+ pitanje u istom ili sljedećem retku)
        if m:
            cur = [m.group(1), m.group(3).strip(), []]; res[m.group(2)] = cur; continue
        if cur is not None and not cur[1]:
            cur[1] = l.strip()
    return {k: (('B',) + tuple(v) if isinstance(v, list) else v) for k, v in res.items()}


def izlaz_grupe(g, korak):
    res = {}
    p = D / 'izlaz' / g / korak
    if p.exists():
        for f in sorted(p.glob('*.txt')):
            res.update(parsiraj(f.read_text(encoding='utf-8')))
    return res


def strojno(g, s):
    """Strojne izmjene po skupini (pouzdanije od modela): de-CH ß → ss."""
    return s.replace('ß', 'ss') if g == 'de-CH' else s


def strojno_it(g, it):
    """Izvorno pitanje sa strojnim izmjenama (za '=' i za prikaz u pregledu)."""
    return dict(it, q=strojno(g, it['q']), opt=[(o[0], strojno(g, o[1]), strojno(g, o[2])) for o in it['opt']])


# ---------- zahtjevi ----------
def zahtjevi(korak, grupe, pilot, ponovo=False):
    req = []
    for g in grupe:
        upute = (D / 'upute' / f'{g}.md').read_text(encoding='utf-8')
        if korak == 'dorada':
            upute = (D / 'upute' / 'dorada.md').read_text(encoding='utf-8')
            kand = set((D / 'final' / g / 'dorada_kandidati.tsv').read_text(encoding='utf-8').split())
            its = [x for x in citaj_fragen(D / 'final' / g / 'fragen.tsv') if x['code'] in kand]
            for i in range(0, len(its), PAKET):
                dio = its[i:i + PAKET]
                req.append({'custom_id': f'{g}__dorada__{i // PAKET + 1:03d}',
                            'params': {'model': MODEL[korak], 'max_tokens': 32000, 'output_config': {'effort': EFFORT[korak]},
                                       'system': upute, 'messages': [{'role': 'user', 'content':
                                       f'Skupina: {g}. Doradi {len(dio)} pitanja ispod; vrati samo promijenjena.\n\n'
                                       + '\n\n'.join('\n'.join(['\t'.join(['Q', x['code'], x['q']])] + ['\t'.join(o) for o in x['opt']]) for x in dio)}]}})
            continue
        if korak == 'pregled':
            upute = (D / 'upute' / 'pregled.md').read_text(encoding='utf-8') + '\n\n---\n# Pravila prijevoda za ovu skupinu (za usporedbu)\n\n' + upute
        its = stavke(g, pilot)
        if ponovo:   # samo pitanja koja u izlazu nedostaju ili nemaju 1 R + 3 F
            gotovo = izlaz_grupe(g, korak)
            def ok(r):
                return r is not None and (r[0] in ('=', 'X') or (len(r[3]) == 4 and sum(o[0] == 'R' for o in r[3]) == 1 and r[2]))
            its = [x for x in its if not ok(gotovo.get(x['code']))]
            print(f'  {g}: ponovo {len(its)} pitanja')
        if korak == 'pregled':
            prev = izlaz_grupe(g, 'prijevod')
            nedost = [x['code'] for x in its if x['code'] not in prev]
            if nedost:
                print(f'  ⚠ {g}: {len(nedost)} pitanja bez prijevoda (npr. {nedost[:3]}) – idu u pregled kao „nedostaje“')
        for i in range(0, len(its), PAKET):
            dio = its[i:i + PAKET]
            if korak == 'prijevod':
                tijelo = f'Skupina: {g}. Obradi svih {len(dio)} pitanja ispod.\n\n' + '\n\n'.join(blok(x) for x in dio)
            else:
                parovi = []
                for x in dio:
                    r = prev.get(x['code'])
                    if r is None:
                        t = 'NEDOSTAJE'
                    elif r[0] == '=':
                        t = blok(strojno_it(g, x), status='=')
                    elif r[0] == 'X':
                        t = f'X {x["code"]} {r[1]}'
                    else:
                        t = '\n'.join(['\t'.join(['Q', x['code'], r[1], strojno(g, r[2])])]
                                      + ['\t'.join((o[0], strojno(g, o[1]), strojno(g, o[2]))) for o in r[3]])
                    parovi.append(f'### IZVOR\n{blok(x)}\n### PRIJEVOD\n{t}')
                tijelo = f'Skupina: {g}. Pregledaj {len(dio)} parova ispod. Vrati SAMO ispravke.\n\n' + '\n\n'.join(parovi)
            req.append({
                'custom_id': f'{g}__{korak}__{"p" if ponovo else ""}{i // PAKET + 1:03d}{datetime.datetime.now():%H%M}' if ponovo else f'{g}__{korak}__{i // PAKET + 1:03d}',
                'params': {
                    'model': MODEL[korak], 'max_tokens': 32000,
                    'output_config': {'effort': EFFORT[korak]},
                    'system': upute,
                    'messages': [{'role': 'user', 'content': tijelo}],
                },
            })
    return req


def procjena(req, korak):
    zn_ul = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tok_ul = zn_ul / 3.0
    tok_iz = tok_ul * (0.9 if korak == 'prijevod' else 0.25) + 1500 * len(req)   # + promišljanje
    ci, co = CIJENA[MODEL[korak]]
    return tok_ul, tok_iz, tok_ul / 1e6 * ci + tok_iz / 1e6 * co


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    korak = args[0]
    pilot = '--pilot' in args
    da = '--da' in args
    grupe = [a for a in args[1:] if not a.startswith('--')] or list(GRUPE)
    req = zahtjevi(korak, grupe, pilot, '--ponovo' in args)
    tu, ti, usd = procjena(req, korak)
    print(f'{korak} ({MODEL[korak]}), grupe {", ".join(grupe)}{" – PILOT" if pilot else ""}: {len(req)} zahtjeva, '
          f'≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'{korak}_{"pilot_" if pilot else ""}{"_".join(grupe)}_{datetime.datetime.now():%Y%m%d_%H%M}'
    with open(D / 'batch' / f'zahtjevi_{ime}.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if not da and input('Poslati? (da/ne) ').strip().lower() != 'da':
        print('Nije poslano.'); return
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    b = c.messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'korak': korak, 'pilot': pilot, 'grupe': grupe, 'zahtjeva': len(req), 'ime': ime,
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
        model = MODEL[s['korak']]
        for r in c.messages.batches.results(s['id']):
            g, korak, n = r.custom_id.split('__')
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens + (m.usage.cache_read_input_tokens or 0) + (m.usage.cache_creation_input_tokens or 0)
            iz += m.usage.output_tokens
            txt = ''.join(bl.text for bl in m.content if bl.type == 'text')
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto (max_tokens)')
            p = D / 'izlaz' / g / korak
            p.mkdir(parents=True, exist_ok=True)
            (p / f'{n}.txt').write_text(txt, encoding='utf-8')
        ci, co = CIJENA[model]
        usd = ul / 1e6 * ci + iz / 1e6 * co
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} tokena · {usd:.2f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


# ---------- ćirilica → latinica (bez iznimki) ----------
CYR = dict(zip('абвгдђежзијклљмнњопрстћуфхцчџшАБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШ',
               ['a', 'b', 'v', 'g', 'd', 'đ', 'e', 'ž', 'z', 'i', 'j', 'k', 'l', 'lj', 'm', 'n', 'nj', 'o', 'p', 'r', 's', 't', 'ć', 'u', 'f', 'h', 'c', 'č', 'dž', 'š',
                'A', 'B', 'V', 'G', 'D', 'Đ', 'E', 'Ž', 'Z', 'I', 'J', 'K', 'L', 'Lj', 'M', 'N', 'Nj', 'O', 'P', 'R', 'S', 'T', 'Ć', 'U', 'F', 'H', 'C', 'Č', 'Dž', 'Š']))


def lat(s):
    out = []
    for i, ch in enumerate(s):
        t = CYR.get(ch, ch)
        if len(t) == 2 and t[1] in 'jž' and t[0].isupper():   # Љ/Њ/Џ: sve velikim ako je i susjed velik (ЉУБАВ → LJUBAV)
            nxt = s[i + 1] if i + 1 < len(s) else ''
            if nxt.isupper():
                t = t.upper()
        out.append(t)
    return ''.join(out)


def spoji(args):
    pilot = '--pilot' in args
    grupe = [a for a in args if not a.startswith('--')] or list(GRUPE)
    for g in grupe:
        its = stavke(g, pilot)
        pr, pg = izlaz_grupe(g, 'prijevod'), izlaz_grupe(g, 'pregled')
        for c, v in izlaz_grupe(g, 'dorada').items():      # dorada (jezik) ima prednost pred pregledom
            if v[0] == 'B' and len(v[3]) == 4 and sum(o[0] == 'R' for o in v[3]) == 1 and v[2]:
                pg[c] = v
        cyr = GRUPE[g].get('cyr')
        redovi, redovi_cyr, izv = [], [], []
        brojac = {}
        for x in its:
            r = pg.get(x['code'])
            if r is not None and r[0] == 'B' and (len(r[3]) != 4 or sum(o[0] == 'R' for o in r[3]) != 1 or not r[2]):
                r = None                                   # nepotpun blok iz pregleda (komentar) → vrijedi prijevod
            izvor_odluke = 'pregled' if r is not None else 'prijevod'
            r = r or pr.get(x['code'])
            if r is None:
                st = 'nedostaje'
            elif r[0] == '=':
                st = '='
            elif r[0] == 'X':
                st = 'X'
            else:
                st = r[1]
            kljuc_b = f'{st}{"*" if izvor_odluke == "pregled" else ""}'
            brojac[kljuc_b] = brojac.get(kljuc_b, 0) + 1
            if r is None or r[0] == 'X':
                izv.append(f'{x["code"]}\t{st}\t{izvor_odluke}\t{r[1] if r else ""}')
                continue
            if r[0] == '=':
                q, opt = x['q'], x['opt']
            else:
                q, opt = r[2], r[3]
                if len(opt) != 4 or sum(1 for o in opt if o[0] == 'R') != 1:
                    izv.append(f'{x["code"]}\tneispravno\t{izvor_odluke}\t{len(opt)} odgovora'); continue
                opt = [o for o in opt if o[0] == 'R'] + [o for o in opt if o[0] == 'F']
            q, opt = strojno(g, q), [(o[0], strojno(g, o[1]), strojno(g, o[2])) for o in opt]
            if izvor_odluke == 'pregled':
                izv.append(f'{x["code"]}\tispravljeno\tpregled\t')
            base = ['Q', x['code'], x['typ'], x['vrsta'], x['tezina']]
            if cyr:
                redovi_cyr.append('\t'.join(base + [q]))
                redovi_cyr += ['\t'.join(o) for o in opt]
                q, opt = lat(q), [(o[0], lat(o[1]), lat(o[2])) for o in opt]
            redovi.append('\t'.join(base + [q]))
            redovi += ['\t'.join(o) for o in opt]
        f = D / 'final' / g
        f.mkdir(parents=True, exist_ok=True)
        suf = '_pilot' if pilot else ''
        (f / f'fragen{suf}.tsv').write_text('\n'.join(redovi) + '\n', encoding='utf-8')
        if cyr:
            (f / f'fragen{suf}_cyr.tsv').write_text('\n'.join(redovi_cyr) + '\n', encoding='utf-8')
        (f / f'izvjestaj{suf}.tsv').write_text('šifra\tstanje\tkorak\tnapomena\n' + '\n'.join(izv) + '\n', encoding='utf-8')
        n_ok = sum(1 for l in redovi if l.startswith('Q\t'))
        n_isp = sum(1 for l in izv if '\tpregled\t' in l)
        print(f'{g}: {len(its)} pitanja → {n_ok} u final · Sonnet promijenio {n_isp} ({100 * n_isp / max(1, len(its)):.1f} %) · {brojac}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__ or open(__file__, encoding='utf-8').read().split('import')[0]); sys.exit()
    {'razvrstaj': lambda: razvrstaj(), 'posalji': lambda: posalji(a[1:]), 'stanje': lambda: stanje(),
     'preuzmi': lambda: preuzmi(), 'spoji': lambda: spoji(a[1:])}[a[0]]()
