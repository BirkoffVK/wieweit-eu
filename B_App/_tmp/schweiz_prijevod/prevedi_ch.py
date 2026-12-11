# Švicarska: chd → chf, chi (Duel + Vožnja) preko Anthropic Batch API-ja (Haiku 5.5). Ključ: %USERPROFILE%\.anthropic_wieweit_key.
# Ista pitanja i iste šifre u sva tri jezika; Haiku samo prevodi, „?“ = ne može se vjerno prevesti (izbaciti iz sva tri).
#
#   py prevedi_ch.py posalji duel|voznja [--pilot] [--da] [chf chi]   – procjena (bez --da samo procjena) i slanje
#   py prevedi_ch.py stanje | preuzmi
#   py prevedi_ch.py spoji duel|voznja [--pilot]                     – final/<vrsta>_<jezik>[_pilot].tsv + izvjestaj
import json, os, re, sys, datetime
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)      # $/M tokena, Batch (−50 %)
PAKET = {'duel': 50, 'voznja': 1, 'kolodvori': 45}                    # duel: pitanja po zahtjevu; voznja: 1 pitanje (sa svim odgovorima)
PILOT = {'duel': 200, 'voznja': ['01.02.17', '01.03.21', '03.02.07', '09.02.01', '12.02.02', '13.02.01', '20.02.07', '24.04.05']}

JEZICI = {
    'chf': {
        'JEZIK': 'švicarski francuski', 'OZNAKA': 'fr-CH', 'REGIJA': 'Romandiji (Ženeva, Lausanne, Neuchâtel, Fribourg, Sion)',
        'GRAD': 'Lausanne', 'JEZIK_LOK': 'francuskom',
        'OPIS_JEZIKA': 'standardni francuski kakav se piše u Romandiji (ne francuski iz Francuske gdje se Švicarska razlikuje). '
                       'Brojevi: septante i nonante (ne soixante-dix, quatre-vingt-dix); 80 = quatre-vingts (huitante je samo regionalan).',
        'PRIMJERI_MJESTA': 'Genève, Lausanne, Bâle, Zurich, Berne, Lucerne, Saint-Gall, Coire, Soleure, Schaffhouse, Fribourg, Bienne, Lugano, Locarno',
        'PRIMJERI_INST': 'Conseil fédéral, Conseil national, CFF, RTS, La Poste, canton, commune, syndic',
        'SVICARSKE_RIJECI': 'gdje se uporaba jasno razlikuje, švicarski oblik: déjeuner (doručak), dîner (ručak), souper (večera), natel (mobitel, '
                            'smije i portable), linge (ručnik), panosse (krpa za pod), cornet (vrećica), bancomat, action (akcija u trgovini), '
                            'gymnase / maturité (gimnazija / matura), votation, chef-lieu, foehn (sušilo za kosu). Ne dijalekt.',
    },
    'chi': {
        'JEZIK': 'švicarski talijanski', 'OZNAKA': 'it-CH', 'REGIJA': 'Ticinu i talijanskom Graubündenu (Lugano, Bellinzona, Locarno, Mendrisio)',
        'GRAD': 'Lugano', 'JEZIK_LOK': 'talijanskom',
        'OPIS_JEZIKA': 'standardni talijanski kakav se piše u Ticinu (švicarska upravna i svakodnevna leksika gdje se razlikuje od Italije). Ne dijalekt.',
        'PRIMJERI_MJESTA': 'Zurigo, Ginevra, Basilea, Berna, Losanna, Lucerna, San Gallo, Coira, Soletta, Sciaffusa, Friburgo, Neuchâtel, Bienne, Lugano',
        'PRIMJERI_INST': 'Consiglio federale, Consiglio nazionale, FFS, RSI, La Posta, cantone, comune, municipio, sindaco',
        'SVICARSKE_RIJECI': 'gdje se uporaba jasno razlikuje, švicarski oblik: Natel (mobitel, smije i cellulare), azione (akcija u trgovini), '
                            'licenza di condurre (vozačka), autopostale, bancomat, classe/docente, maturità, votazione, capoluogo, '
                            'riattazione (renovacija), autosilo (garaža). Ne dijalekt.',
    },
}


def ucitaj(p):
    s = p.read_text(encoding='utf-8')
    return json.loads(s[s.index('{'):])['rows']


def duel_izvor():
    return ucitaj(D / 'izvor' / 'duel.json')


def voznja_izvor():
    return [r for r in ucitaj(D / 'izvor' / 'voznja.json') if r['ant']]


def stavke(vrsta, pilot):
    if vrsta == 'kolodvori':                       # 45 kolodvora karte CH (netz_texte, sprache chd)
        return [dict(r, code=r['ort']) for r in ucitaj(D / 'izvor' / 'kolodvori.json')]
    if vrsta == 'duel':
        sve = duel_izvor()
        if not pilot:
            return sve
        k = max(1, len(sve) // PILOT['duel'])
        return sve[::k][:PILOT['duel']]
    sve = voznja_izvor()
    return [r for r in sve if r['code'] in PILOT['voznja']] if pilot else sve


def cisto(s):
    return (s or '').replace('\t', ' ').replace('\n', ' ').strip()


def blok(vrsta, r):
    if vrsta == 'kolodvori':
        return '\t'.join(['K', r['ort'], r['land'], cisto(r['text'])])
    if vrsta == 'duel':
        head = ['Q', r['id'], cisto(r['frage'])] + ([f'NAPOMENA: {r["napomena"]}'] if r.get('napomena') else [])
        return '\n'.join(['\t'.join(head)] + ['\t'.join([str(o['nr']), '*' if o['r'] else '-', cisto(o['t']), cisto(o['e'])]) for o in r['opt']])
    return '\n'.join(['\t'.join(['Q', r['code'], cisto(r['frage']), cisto(r['grenzen'])])]
                     + ['\t'.join(['A', a['c'], cisto(a['n']), ' | '.join(cisto(x) for x in (a['a'] or []))]) for a in r['ant']])


def upute(vrsta, j):
    t = (D / 'upute' / f'{vrsta}.md').read_text(encoding='utf-8')
    for k, v in JEZICI[j].items():
        t = t.replace('{' + k + '}', v)
    return t


def ponovo_sifre(vrsta, j):
    """Šifre koje u final/<vrsta>_<j>_izvjestaj.tsv nedostaju ili su neispravne/nepotpune."""
    p = D / 'final' / f'{vrsta}_{j}_izvjestaj.tsv'
    return {l.split('\t')[0] for l in p.read_text(encoding='utf-8').splitlines()[1:]
            if l.split('\t')[1:2] and l.split('\t')[1] in ('nedostaje', 'neispravno', 'nepotpuno')}


def zahtjevi(vrsta, jezici, pilot, ponovo=False):
    req = []
    sve = stavke(vrsta, pilot)
    n = PAKET[vrsta] if not ponovo else min(PAKET[vrsta], 20)
    for j in jezici:
        sysp = upute(vrsta, j)
        its = sve
        if ponovo:
            ps = ponovo_sifre(vrsta, j)
            its = [x for x in sve if (x['id'] if vrsta == 'duel' else x['code']) in ps]
            print(f'  {j}: ponovo {len(its)}')
        for i in range(0, len(its), n):
            dio = its[i:i + n]
            tijelo = f'Jezik: {j}. Obradi sve ({len(dio)}) ispod.\n\n' + '\n\n'.join(blok(vrsta, x) for x in dio)
            req.append({'custom_id': f'{vrsta}__{j}__{"p" + datetime.datetime.now().strftime("%H%M") + "_" if ponovo else ""}{i // n + 1:04d}',
                        'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                                   'system': sysp, 'messages': [{'role': 'user', 'content': tijelo}]}})
    return req


def procjena(req):
    tu = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req) / 3.0
    ti = tu * 1.35                                      # pilot 11. 12.: izlaz ≈ 1,3–1,4 × ulaz
    return tu, ti, tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(a):
    vrsta, pilot, da = a[0], '--pilot' in a, '--da' in a
    jezici = [x for x in a[1:] if not x.startswith('--')] or list(JEZICI)
    req = zahtjevi(vrsta, jezici, pilot, '--ponovo' in a)
    tu, ti, usd = procjena(req)
    print(f'{vrsta} {",".join(jezici)}{" PILOT" if pilot else ""}: {len(req)} zahtjeva ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz ≈ {usd:.3f} $')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'{vrsta}_{"pilot_" if pilot else ""}{"_".join(jezici)}_{datetime.datetime.now():%Y%m%d_%H%M}'
    with open(D / 'batch' / f'zahtjevi_{ime}.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if not da:
        print('Samo procjena (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'vrsta': vrsta, 'pilot': pilot, 'jezici': jezici, 'zahtjeva': len(req), 'ime': ime,
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'procjena_usd': round(usd, 3)})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id} ({b.processing_status})')


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(f'{s["ime"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored}{"  (preuzeto)" if s["preuzeto"] else ""}')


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
            vrsta, j, n = r.custom_id.split('__')
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens + (m.usage.cache_read_input_tokens or 0) + (m.usage.cache_creation_input_tokens or 0)
            iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: max_tokens')
            p = D / 'izlaz' / vrsta / j
            p.mkdir(parents=True, exist_ok=True)
            (p / f'{n}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $' + (f' · greške {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def parsiraj_duel(txt):
    res, cur = {}, None
    for l in txt.replace('⇥', '\t').splitlines():
        l = l.rstrip('\r')
        if not l.strip() or l.startswith('```'):
            continue
        m = re.match(r'^\?\s*(CH-[\d.]+-\d{3})\s*(.*)$', l)
        if m:
            res[m.group(1)] = {'st': '?', 'razlog': m.group(2).strip()}; cur = None; continue
        f = l.split('\t')
        if f[0] == 'Q' and len(f) >= 3:
            # status smije biti prije ili iza pitanja, s „STATUS:“ ili bez njega; bez statusa = T
            st, q = '', []
            for x in f[2:]:
                x = x.strip()
                m = re.fullmatch(r'(?:STATUS\s*:?\s*)?([TP?]?)', x)
                if not st and x.startswith('?') and len(x) > 1:     # „Q⇥šifra⇥? razlog“
                    st = '?'; q.append(x[1:].strip())
                elif m and not st and (x.startswith('STATUS') or len(x) <= 1):
                    st = m.group(1) or 'T'
                elif x:
                    q.append(x)
            cur = {'st': st or 'T', 'q': ' '.join(q), 'opt': {}}; res[f[1].strip()] = cur
            if cur['st'] == '?':
                res[f[1].strip()] = {'st': '?', 'razlog': cur['q']}; cur = None
            continue
        f[0] = f[0].strip().rstrip('*').strip()                 # „1*“ → „1“
        if cur is not None and f[0] in ('1', '2', '3', '4') and len(f) >= 2:
            if f[1].strip() in ('*', '-') and len(f) >= 3:     # model je ponovio oznaku točnog odgovora iz ulaza
                f = [f[0]] + f[2:]
            cur['opt'][int(f[0])] = (f[1].strip(), f[2].strip() if len(f) > 2 else '')
    return res


def parsiraj_voznja(txt):
    res, cur = {}, None
    for l in txt.replace('⇥', '\t').splitlines():
        f = l.rstrip('\r').split('\t')
        if f[0] == 'Q' and len(f) >= 3:
            cur = {'frage': f[2].strip(), 'grenzen': f[3].strip() if len(f) > 3 else '', 'ant': {}}; res[f[1].strip()] = cur
        elif f[0] == 'A' and cur is not None and len(f) >= 3:
            cur['ant'][f[1].strip()] = (f[2].strip(), [x.strip() for x in (f[3] if len(f) > 3 else '').split('|') if x.strip()])
    return res


def izlaz(vrsta, j):
    res = {}
    for f in sorted((D / 'izlaz' / vrsta / j).glob('*.txt')):
        res.update((parsiraj_duel if vrsta == 'duel' else parsiraj_voznja)(f.read_text(encoding='utf-8')))
    return res


def spoji_kolodvori():
    its = stavke('kolodvori', False)
    for j in JEZICI:
        res = {}
        for f in sorted((D / 'izlaz' / 'kolodvori' / j).glob('*.txt')):
            for l in f.read_text(encoding='utf-8').replace('⇥', '\t').splitlines():
                p = l.rstrip('\r').split('\t')
                if p[0] == 'K' and len(p) >= 4:               # K⇥ort⇥naziv⇥tekst
                    res[p[1].strip()] = (p[2].strip(), p[3].strip())
        fali = [x['ort'] for x in its if x['ort'] not in res or not res[x['ort']][1]]
        red = [f'{x["ort"]}\t{res[x["ort"]][0]}\t{res[x["ort"]][1]}' for x in its if x['ort'] not in fali]
        (D / 'final' / f'kolodvori_{j}.tsv').write_text('ort\tnaziv\ttekst\n' + '\n'.join(red) + '\n', encoding='utf-8')
        print(f'kolodvori {j}: {len(red)}/{len(its)}' + (f' · nedostaje {fali}' if fali else ''))


def spoji(a):
    vrsta, pilot = a[0], '--pilot' in a
    if vrsta == 'kolodvori':
        return spoji_kolodvori()
    its = stavke(vrsta, pilot)
    (D / 'final').mkdir(exist_ok=True)
    for j in JEZICI:
        if not (D / 'izlaz' / vrsta / j).exists():
            continue
        res, red, izv, br = izlaz(vrsta, j), [], [], {}
        for x in its:
            code = x['id'] if vrsta == 'duel' else x['code']
            r = res.get(code)
            if vrsta == 'duel':
                if r is None:
                    st = 'nedostaje'
                elif r['st'] == '?':
                    st = '?'; izv.append(f'{code}\t?\t{r.get("razlog") or r.get("q", "")}')
                elif sorted(r['opt']) != [1, 2, 3, 4] or not r['q'] or any(not t for t, _ in r['opt'].values()):
                    st = 'neispravno'; izv.append(f'{code}\tneispravno\t{len(r["opt"])} odgovora')
                else:
                    st = r['st'] or 'T'
                    red.append('\t'.join(['Q', code, st, r['q']]))
                    red += ['\t'.join([str(n), '*' if next(o['r'] for o in x['opt'] if o['nr'] == n) else '-', *r['opt'][n]]) for n in (1, 2, 3, 4)]
                if st == 'nedostaje':
                    izv.append(f'{code}\tnedostaje\t')
            else:
                if r is None:
                    st = 'nedostaje'; izv.append(f'{code}\tnedostaje\t')
                else:
                    sifre = [y['c'] for y in x['ant']]
                    fali = [s for s in sifre if s not in r['ant'] or not r['ant'][s][0]]
                    st = 'ok' if not fali else 'nepotpuno'
                    if fali:
                        izv.append(f'{code}\tnepotpuno\t{len(fali)} odgovora bez prijevoda: {" ".join(fali[:10])}')
                    red.append('\t'.join(['Q', code, r['frage'], r['grenzen']]))
                    red += ['\t'.join(['A', s, r['ant'][s][0], ' | '.join(r['ant'][s][1])]) for s in sifre if s in r['ant'] and r['ant'][s][0]]
            br[st] = br.get(st, 0) + 1
        suf = '_pilot' if pilot else ''
        (D / 'final' / f'{vrsta}_{j}{suf}.tsv').write_text('\n'.join(red) + '\n', encoding='utf-8')
        (D / 'final' / f'{vrsta}_{j}{suf}_izvjestaj.tsv').write_text('šifra\tstanje\tnapomena\n' + '\n'.join(izv) + '\n', encoding='utf-8')
        print(f'{vrsta} {j}: {len(its)} → {br}')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a[1:]), 'stanje': stanje, 'preuzmi': preuzmi, 'spoji': lambda: spoji(a[1:])}[a[0]]()
