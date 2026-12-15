# Varijante 152 zajednička pitanja: es-ES → es-MX/AR/CL/CO/PE/VE (mxs, ars, cls, cos, pes, ves), fr-FR → fr-BE (bef). 14. 12. 2026.
# Postupak kao voznja_varijante (de-AT/CH): kopija izvora (izvor/<zg>.json iz baze, samo čitanje) → Haiku batch (samo prilagodba:
# regionalni aliasi, malo novih odgovora, tekst pitanja) → pregled → SQL (kopija u bazi + izmjene).
# Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje). Samo Haiku.
#
#   py -X utf8 var.py posalji [--da]   – procjena; s --da šalje batch
#   py -X utf8 var.py stanje
#   py -X utf8 var.py preuzmi          – izlaz/<oznaka>/NNN.txt + stvarni trošak
import json, os, sys, datetime
from pathlib import Path
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)        # $/M tokena, Haiku 5.5 u Batchu (−50 %)
PAKET = 4                    # pitanja po zahtjevu
# oznaka: (izvor, zielgruppe, gebiet, naziv skupine, zemlja hr, zemlja na jeziku)
VARIJANTE = {
    'mxs': ('es-ES', 'es-MX', 'MX', 'Español – México', 'Meksiko', 'México'),
    'ars': ('es-ES', 'es-AR', 'AR', 'Español – Argentina', 'Argentina', 'Argentina'),
    'cls': ('es-ES', 'es-CL', 'CL', 'Español – Chile', 'Čile', 'Chile'),
    'cos': ('es-ES', 'es-CO', 'CO', 'Español – Colombia', 'Kolumbija', 'Colombia'),
    'pes': ('es-ES', 'es-PE', 'PE', 'Español – Perú', 'Peru', 'Perú'),
    'ves': ('es-ES', 'es-VE', 'VE', 'Español – Venezuela', 'Venezuela', 'Venezuela'),
    'bef': ('fr-FR', 'fr-BE', 'BE', 'Français – Belgique', 'Belgija', 'Belgique'),
}


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def izvor(zg):
    return json.loads((D / 'izvor' / f'{zg}.json').read_text(encoding='utf-8'))


def blokovi(zg):
    d = izvor(zg)
    po = defaultdict(list)
    for a in d['antworten']:
        po[a['f']].append(a)
    out = []
    for f in sorted(d['fragen'], key=lambda x: x['code']):
        c = f['code']
        red = [f'Q\t{c}\t{f["frage"]}']
        for a in sorted(po[c], key=lambda a: a['code']):
            red.append(f'{a["code"].split("_")[1]}\t{a["n"]}' + (f'\t{"; ".join(a["a"])}' if a['a'] else ''))
        out.append((c, '\n'.join(red)))
    return out


def zahtjevi():
    req, bl = [], {}
    for v, (zg, *_r) in VARIJANTE.items():
        upute = (D / 'upute' / f'{v}.md').read_text(encoding='utf-8')
        b = bl.setdefault(zg, blokovi(zg))
        for i in range(0, len(b), PAKET):
            dio = b[i:i + PAKET]
            req.append({'custom_id': f'{v}__{i // PAKET + 1:03d}',
                        'params': {'model': MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                                   'system': upute,
                                   'messages': [{'role': 'user', 'content':
                                                 f'Obradi svih {len(dio)} pitanja ispod.\n\n' + '\n\n'.join(x for _, x in dio)}]}})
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
    print(f'Haiku ({MODEL}), {", ".join(VARIJANTE)}: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena '
          f'≈ {usd:.2f} $ (procjena; stvarno obično 2,5–3 × ≈ {usd * 3:.2f} $)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'varijante_{datetime.datetime.now():%Y%m%d_%H%M}'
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
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} - u radu {rc.processing} - greška {rc.errored} - '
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
            if m.stop_reason != 'end_turn':
                greske.append(f'{r.custom_id}: {m.stop_reason}')
            p = D / 'izlaz' / g
            p.mkdir(parents=True, exist_ok=True)
            (p / f'{n}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto - ulaz {ul:,} - izlaz {iz:,} tokena - {usd:.3f} $' + (f' - greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:] or ['posalji']
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi}[a[0]]()
