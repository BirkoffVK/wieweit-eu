# Duel ed_02: en-GB → en-US, en-CA, en-AU. Metoda: A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md
# Baza se rekonstruira (Sprint 77) → ništa se ne upisuje; rezultat ostaje na disku (duell/final/<grupa>.json), SQL tek nakon reorganizacije.
# Haiku samo prilagođava (riječi, sadržaj vezan uz UK); pravopis radi skripta. Bez Sonnet pregleda – pregled radi Claude.
#
#   py -X utf8 duel.py kopiraj              – bez modela: duell/kopija/<grupa>.json (pravopis US/CA, šifre US-/CA-/AU-) + izvjestaj_kopija.txt
#   py -X utf8 duel.py posalji [--da]       – Haiku batch, jedan zahtjev po paketu za sve tri skupine (ispiše procjenu)
#   py -X utf8 duel.py stanje
#   py -X utf8 duel.py preuzmi              – duell/izlaz/NNN.txt + stvarni trošak
#   py -X utf8 duel.py spoji                – duell/prijedlozi/<grupa>.tsv + sazetak.txt (kopija se NE mijenja)
import json, os, re, sys, datetime
from pathlib import Path
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
from pravopis import uskladi
import voznja

R = Path(__file__).resolve().parent
D = R / 'duell'
GRUPE = {'en-US': 'US', 'en-CA': 'CA', 'en-AU': 'AU'}
KRATKO = {'US': 'en-US', 'CA': 'en-CA', 'AU': 'en-AU'}
GEO = set(voznja.GEO)        # britanska geografija (5 pitanja Kataloga) → ne kopira se
MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)
PAKET = 40                   # pitanja po zahtjevu


def citaj(t):
    return json.loads((D / 'izvor' / f'{t}.json').read_text(encoding='utf-8'))['rows']


def pitanja():
    """en-GB izvor kao popis pitanja s 4 opcije (redoslijed nr)."""
    fr = citaj('duell_fragen')
    tx = {r['code']: r for r in citaj('duell_texte') if r['sprache'] == 'en'}
    op = defaultdict(list)
    for o in citaj('duell_optionen'):
        op[o['frage_id']].append(o)
    out = []
    for f in fr:
        q = {'id': f['id'], 'katalog_code': f['katalog_code'], 'meta': {k: v for k, v in f.items() if k not in ('geladen',)},
             'text': tx[f['id']]['text'], 'opcije': []}
        for o in sorted(op[f['id']], key=lambda o: o['nr']):
            t = tx[o['code']]
            q['opcije'].append({'nr': o['nr'], 'richtig': o['richtig'], 'text': t['text'], 'erklaerung': t['erklaerung']})
        out.append(q)
    return out


def kopiraj():
    izv = pitanja()
    izvj = [f'izvor en-GB: {len(izv)} pitanja · izostavljeno (britanska geografija {", ".join(sorted(GEO))}): '
            f'{sum(q["katalog_code"] in GEO for q in izv)}']
    for g, k in GRUPE.items():
        out, prom = [], Counter()
        for q in izv:
            if q['katalog_code'] in GEO:
                continue
            n = json.loads(json.dumps(q))
            n['id'] = k + n['id'][2:]
            n['meta'].update(id=n['id'], zielgruppe=g, paket=n['meta']['paket'].replace('en-GB', g))
            for o in [n] + n['opcije']:
                for p in ('text', 'erklaerung'):
                    v = uskladi(o.get(p), g)
                    if v != o.get(p):
                        o[p] = v; prom[p] += 1
            out.append(n)
        (D / 'kopija').mkdir(parents=True, exist_ok=True)
        (D / 'kopija' / f'{g}.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
        loši = [q['id'] for q in out if len(q['opcije']) != 4 or sum(o['richtig'] for o in q['opcije']) != 1]
        izvj.append(f'{g}: {len(out)} pitanja · pravopis: tekst {prom["text"]}, objašnjenje {prom["erklaerung"]} · '
                    f'neispravnih (≠ 4 opcije / ≠ 1 točan) {len(loši)} · duple šifre {len(out) - len({q["id"] for q in out})}')
    (D / 'izvjestaj_kopija.txt').write_text('\n'.join(izvj) + '\n', encoding='utf-8')
    print('\n'.join(izvj))


# ---------- Haiku ----------
def blokovi():
    out = []
    for q in pitanja():
        if q['katalog_code'] in GEO:
            continue
        red = [f'Q\t{q["id"]}\t{q["text"]}']
        for o in q['opcije']:
            red.append(f'{o["nr"]}\t{"R" if o["richtig"] else "F"}\t{o["text"]}\t{o["erklaerung"] or ""}')
        out.append((q['id'], '\n'.join(red)))
    return out


def zahtjevi(ponovo=False):
    upute = (R / 'upute' / 'duel.md').read_text(encoding='utf-8')
    bl = blokovi()
    pak, pre, mt = PAKET, 'd', 16000
    if ponovo:                       # samo pitanja bez odgovora modela (prekinuti paketi), manji paketi
        src = D / 'prijedlozi' / 'nedostaje_ponovo.txt'
        if not src.exists():
            src.write_text((D / 'prijedlozi' / 'nedostaje.txt').read_text(encoding='utf-8'), encoding='utf-8')
        ned = set(src.read_text(encoding='utf-8').split())
        bl = [b for b in bl if b[0] in ned]
        pak, pre, mt = 15, 'p', 32000
    return [{'custom_id': f'{pre}__{i // pak + 1:03d}',
             'params': {'model': MODEL, 'max_tokens': mt, 'output_config': {'effort': 'low'}, 'system': upute,
                        'messages': [{'role': 'user', 'content': f'Obradi svih {len(bl[i:i + pak])} pitanja ispod (za US, CA i AU).\n\n'
                                      + '\n\n'.join(b for _, b in bl[i:i + pak])}]}}
            for i in range(0, len(bl), pak)]


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    req = zahtjevi('--ponovo' in args)
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.2
    ti = tu * 0.12 + 1200 * len(req)
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}), duel en-US + en-CA + en-AU: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena)')
    (D / 'batch').mkdir(parents=True, exist_ok=True)
    ime = f'duel_en_{"ponovo_" if "--ponovo" in args else ""}{datetime.datetime.now():%Y%m%d_%H%M}'
    with open(D / 'batch' / f'zahtjevi_{ime}.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=voznja.kljuc())
    b = c.messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'ime': ime, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id} ({b.processing_status})')


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=voznja.kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id'])
        rc = b.request_counts
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored} · '
              f'isteklo {rc.expired}{"  (preuzeto)" if s["preuzeto"] else ""}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=voznja.kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']:
            continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print(f'{s["ime"]}: još nije gotovo ({b.processing_status})'); continue
        ul = iz = 0; greske = []
        for r in c.messages.batches.results(s['id']):
            n = r.custom_id.replace('p__', 'p_').split('__')[-1]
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


def spoji():
    """Izlaz → prijedlozi/<grupa>.tsv (vrsta, pitanje, red 0–4, staro, novo). Kopija se ne dira.
    Pravila čitanja: vrijedi ZADNJI blok za pitanje u datoteci (Haiku se ponekad sam ispravi); redak X bez šifre dobiva
    sljedeće pitanje paketa koje još nije viđeno (po redoslijedu ulaza); X⇥šifra⇥… također vrijedi."""
    izv = {q['id']: q for q in pitanja() if q['katalog_code'] not in GEO}
    bl = [c for c, _ in blokovi()]
    paketi = {f'{i // PAKET + 1:03d}': bl[i:i + PAKET] for i in range(0, len(bl), PAKET)}
    np = D / 'prijedlozi' / 'nedostaje_ponovo.txt'
    if np.exists():
        ned = set(np.read_text(encoding='utf-8').split())
        bp = [c for c in bl if c in ned]
        paketi.update({f'p_{i // 15 + 1:03d}': bp[i:i + 15] for i in range(0, len(bp), 15)})
    blok = {}                    # qid → popis (vrsta, grupe, red, novo)
    vidjeno, losi = set(), []
    for p in sorted((D / 'izlaz').glob('*.txt')):
        redoslijed = paketi.get(p.stem, [])
        lok, cur, zadnji = {}, None, -1
        def uzmi(q):
            nonlocal zadnji
            if q in redoslijed:
                zadnji = max(zadnji, redoslijed.index(q))
        for l in p.read_text(encoding='utf-8').splitlines():
            l = l.replace('⇥', '\t').strip()
            if not l or l.startswith('```'):
                continue
            m = re.match(r'^=\s*(GB-[\d.]+-\d+)\b', l)
            if m:
                q = m.group(1); vidjeno.add(q); lok[q] = []; uzmi(q); cur = None; continue
            f = [x.strip() for x in l.split('\t')]
            if f[0] == 'Q' and len(f) >= 2:
                cur = f[1] if f[1] in izv else None
                if cur is None:
                    losi.append(f'{p.name}: nepoznata šifra {f[1]}'); continue
                vidjeno.add(cur); lok[cur] = []; uzmi(cur); continue
            if f[0] == 'X' and len(f) >= 2 and f[1].startswith('GB-'):
                q = f[1]
                if q in izv:
                    vidjeno.add(q); uzmi(q); lok[q] = [('X', f[2] if len(f) > 2 else 'ALL', '', f[-1])]; cur = None
                continue
            if f[0] == 'X' and cur is None:
                q = next((c for c in redoslijed[zadnji + 1:] if c not in lok), None)
                if q is None:
                    losi.append(f'{p.name}: X bez pitanja: {l[:100]}'); continue
                vidjeno.add(q); uzmi(q); lok[q] = [('X', f[1] if len(f) > 1 else 'ALL', '', f[2] if len(f) > 2 else '')]; continue
            if cur is None or len(f) < 2 or not voznja.grupe_iz(f[1]):
                losi.append(f'{p.name}: {l[:120]}'); continue
            if f[0] in ('T', 'E') and len(f) >= 4 and f[2] in ('0', '1', '2', '3', '4') and f[3]:
                if f[0] == 'E' and f[2] == '0':
                    continue
                lok[cur].append((f[0], f[1], f[2], f[3]))
            elif f[0] == 'X':
                lok[cur].append(('X', f[1], '', f[2] if len(f) > 2 else ''))
            else:
                losi.append(f'{p.name}: {l[:120]}')
        for q, v in lok.items():
            # X uz izmjene T/E iste skupine = Haikuov komentar izmjene, ne isključenje
            imaju = {g for vr, gr, i, no in v if vr in ('T', 'E') for g in (voznja.grupe_iz(gr) or list(GRUPE))}
            nv = []
            for vr, gr, i, no in v:
                if vr == 'X':
                    ost = [g for g in (voznja.grupe_iz(gr) or list(GRUPE)) if g not in imaju]
                    if not ost:
                        continue
                    gr = ','.join(GRUPE[g] for g in ost)
                nv.append((vr, gr, i, no))
            lok[q] = nv
        blok.update({q: v for q, v in lok.items() if v})
    red = {g: [] for g in GRUPE}
    cnt = {g: Counter() for g in GRUPE}
    for qid in sorted(blok):
        q = izv[qid]
        for vrsta, gr, i, novo in blok[qid]:
            gr = voznja.grupe_iz(gr) or list(GRUPE)
            if vrsta == 'X':
                for g in gr:
                    red[g].append(('X', qid, '', q['text'], novo)); cnt[g]['X'] += 1
                continue
            j = int(i)
            staro = q['text'] if j == 0 else (q['opcije'][j - 1]['text' if vrsta == 'T' else 'erklaerung'] or '')
            for g in gr:
                red[g].append((vrsta, qid, i, staro, novo)); cnt[g][vrsta] += 1
    (D / 'prijedlozi').mkdir(parents=True, exist_ok=True)
    nedostaje = sorted(set(izv) - vidjeno)
    sazetak = []
    for g in GRUPE:
        (D / 'prijedlozi' / f'{g}.tsv').write_text('vrsta\tpitanje\tred\tstaro\tnovo\n' + '\n'.join('\t'.join(r) for r in red[g]) + '\n',
                                                  encoding='utf-8')
        c = cnt[g]
        sazetak.append(f'{g}: pitanja s izmjenom {len({r[1] for r in red[g]})} · tekst {c["T"]} · objašnjenje {c["E"]} · isključiti {c["X"]}')
    sazetak.append(f'pitanja bez odgovora modela: {len(nedostaje)} · nečitljivih redaka {len(losi)}')
    sazetak += ['   ' + x for x in losi[:40]]
    (D / 'prijedlozi' / 'nedostaje.txt').write_text('\n'.join(nedostaje) + '\n', encoding='utf-8')
    (D / 'prijedlozi' / 'sazetak.txt').write_text('\n'.join(sazetak) + '\n', encoding='utf-8')
    print('\n'.join(sazetak))


if __name__ == '__main__':
    a = sys.argv[1:] or ['?']
    {'kopiraj': kopiraj, 'posalji': lambda: posalji(a[1:]), 'stanje': stanje, 'preuzmi': preuzmi,
     'spoji': spoji}.get(a[0], lambda: print(open(__file__, encoding='utf-8').read()[:1200]))()
