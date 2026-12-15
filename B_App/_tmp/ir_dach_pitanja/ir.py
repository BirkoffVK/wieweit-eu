# 87-10 (Kresimir 13. 12. 2026): nova pitanja za Interrail DACH – iste grupe i podgrupe kao osnova, nova pitanja i nove otvorene liste
# (bez granice broja odgovora), tema cijela regija. Haiku 5.5 Batch sastavlja, Claude pregledava u chatu.
# Ključ: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje).
#   py -X utf8 ir.py posalji --grupe 01 [--da]   – jedan zahtjev po podgrupi; bez --da samo procjena
#   py -X utf8 ir.py stanje | preuzmi
import datetime
import json
import os
import sys
from pathlib import Path

D = Path(__file__).parent
MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)  # $/M tokena, Haiku 5.5 u Batchu (−50 %)


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def osnova():
    return json.loads((D / 'izvor' / 'osnova.json').read_text(encoding='utf-8'))


def zahtjevi(grupe):
    o = osnova()
    upute = (D / 'upute' / 'ir-dach.md').read_text(encoding='utf-8')
    ime = {g['kod']: g['name'] for g in o['gruppen']}
    req = []
    for pod in sorted(k for k in ime if len(k) == 5 and (not grupe or k[:2] in grupe)):
        vorhanden = sorted({f['frage'] for f in o['fragen'] if f['code'].startswith(pod + '.')})
        txt = (f'Gruppe {pod[:2]}: {ime.get(pod[:2], "")}\nUntergruppe {pod}: {ime[pod]}\n\n'
               'Vorhandene Fragen in dieser Untergruppe (nicht wiederholen):\n'
               + ('\n'.join(f'- {v}' for v in vorhanden) if vorhanden else '- (keine)'))
        req.append({'custom_id': pod.replace('.', '_'),
                    'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'high'},
                               'system': upute, 'messages': [{'role': 'user', 'content': txt}]}})
    return req


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    grupe = args[args.index('--grupe') + 1].split(',') if '--grupe' in args else []
    req = zahtjevi(grupe)
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    ti = 12000 * len(req)  # izlaz: liste bez granice – gruba pretpostavka do pilota (≈ 12k tokena po podgrupi)
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}): {len(req)} podgrupa, ≈ {tu / 1e6:.3f} M ulaz + ≈ {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.2f} $ (procjena; stvarno nakon pilota)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'ir_dach_{"_".join(grupe) or "sve"}_{datetime.datetime.now():%Y%m%d_%H%M}'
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
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored}'
              f'{"  (preuzeto)" if s["preuzeto"] else ""}')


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
        cilj = D / s.get('izlaz', 'izlaz')  # prijevod (bauen.py prevedi) → izlaz_prijevod
        cilj.mkdir(exist_ok=True)
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens + (m.usage.cache_read_input_tokens or 0) + (m.usage.cache_creation_input_tokens or 0)
            iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto (max_tokens)')
            (cilj / f'{r.custom_id}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 4), 'greske': greske})
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} tokena · {usd:.4f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi}[a[0] if a else 'stanje']()
