# Dorada hy-AM / ka-GE (14. 12. 2026, Kresimir „pusti u batch“): odgovori koji su nakon Haiku prijevoda ostali na engleskom (bez armenskog /
# gruzijskog pisma) → Sonnet 5.5 Batch prevodi na oblik koji bi igrač upisao, ili „=“ (ostaje latinicom: marka, kratica).
#   py -X utf8 dorada.py posalji [--da]  |  stanje  |  preuzmi
# Izvor: izvor/stavke.json (izvoz iz baze, samo čitanje). Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje).
import json, os, sys, datetime
from pathlib import Path
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
MODEL = 'claude-sonnet-5-5'
CIJENA = (1.0, 5.0)          # $/M tokena, Sonnet 5.5 u Batchu (−50 %)
PAKET = 120                  # stavki po zahtjevu
JEZIK = {'hy': 'armenski (armensko pismo)', 'ka': 'gruzijski (gruzijsko pismo, mkhedruli)'}

UPUTA = """Ti si izvorni govornik jezika: {jezik}. Igra „WieWeit? – Quiz“: igrač dobije pitanje i upisuje odgovor; upis se uspoređuje s popisom
odgovora. Dolje su odgovori koji su ostali na engleskom. Za svaki napiši naziv **kako bi ga igrač u toj zemlji stvarno upisao na svom jeziku i pismu**.

Pravila:
1. Opći pojmovi (životinje, biljke, hrana, alati, zanimanja, sportovi …): uobičajena riječ na tom jeziku, ne opis i ne doslovna kalkovana fraza.
2. Vlastita imena (osobe, mjesta, djela, likovi, klubovi): ustaljeni oblik na tom jeziku i pismu (npr. kako ga piše Wikipedia na tom jeziku).
3. Marke, kratice i nazivi koje tamo svi pišu latinicom (iPhone, BMW, USB, Wi-Fi, NASA, PlayStation): napiši `=`.
4. Ako ne znaš ustaljeni oblik i nisi siguran: `=` (bolje ostaviti nego izmisliti).
5. Najviše 2 aliasa – samo stvarne druge riječi ili oblike koje ljudi koriste (ne prijevod na drugi jezik, ne latinicu).
Ruski oblik je samo pomoć za značenje, ne prepisuj ga.

Ulaz: redak `šifra⇥engleski naziv⇥ruski oblik`, grupirano po pitanju (redak `# pitanje`).
Izlaz: za SVAKU šifru točno jedan redak `šifra⇥naziv⇥alias; alias` ili `šifra⇥=`. ⇥ je TAB. Bez uvoda, komentara i markdowna."""


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def zahtjevi():
    st = json.loads((D / 'izvor' / 'stavke.json').read_text(encoding='utf-8'))
    req = []
    for j in JEZIK:
        po = defaultdict(list)
        for x in st:
            if x['j'] == j:
                po[x['f']].append(x)
        redovi, n = [], 0
        def zatvori():
            nonlocal redovi, n
            if redovi:
                req.append({'custom_id': f'{j}__{len(req) + 1:03d}',
                            'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                                       'system': UPUTA.format(jezik=JEZIK[j]),
                                       'messages': [{'role': 'user', 'content': '\n'.join(redovi)}]}})
            redovi, n = [], 0
        for f in sorted(po):
            L = po[f]
            for i in range(0, len(L), PAKET):
                if n + len(L[i:i + PAKET]) > PAKET:
                    zatvori()
                redovi.append(f'# {L[0]["q"]}')
                for x in L[i:i + PAKET]:
                    redovi.append(f'{x["c"]}\t{x["en"]}\t{x["ru"] or ""}'); n += 1
        zatvori()
    return req


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    req = zahtjevi()
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    stavki = sum(r['params']['messages'][0]['content'].count('\n') + 1 for r in req)
    tu = zn / 2.5
    ti = stavki * 25 * 2.5          # odgovor ~25 tokena po stavci + razmišljanje
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Sonnet ({MODEL}), hy + ka: {len(req)} zahtjeva, {stavki} redaka, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena)')
    with open(D / 'batch' / 'zahtjevi.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    b = c.messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id} ({b.processing_status})')


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(f'{s["id"]}  {b.processing_status}  ok {rc.succeeded} - u radu {rc.processing} - greška {rc.errored}{"  (preuzeto)" if s["preuzeto"] else ""}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']:
            continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print(f'{s["id"]}: još nije gotovo ({b.processing_status})'); continue
        ul = iz = 0; greske = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason != 'end_turn':
                greske.append(f'{r.custom_id}: {m.stop_reason}')
            (D / 'izlaz' / f'{r.custom_id}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["id"]}: preuzeto - ulaz {ul:,} - izlaz {iz:,} tokena - {usd:.3f} $' + (f' - greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:] or ['posalji']
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi}[a[0]]()
