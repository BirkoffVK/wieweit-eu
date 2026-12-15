# 87-11 (Kresimir 14. 12. 2026: „šalji“): Haiku Batch prijevod nacionalnog seta na dodatne jezike zemlje (BE fr/de, LU fr/de, MT mt).
#   py -X utf8 prijevod_batch.py posalji be:fr,be:de,lu:fr,lu:de,mt:mt [--da]
#   py -X utf8 prijevod_batch.py preuzmi        – prijevod_izlaz/<k>__<jez>_<n>.txt → <k>/prijevod/izlaz/<jez>_<n>.txt; zatim node prijevod.mjs <k> <jez>
import datetime, json, sys
from pathlib import Path
D = Path(__file__).parent
sys.path.insert(0, str(D.parent.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
ir.D = D
P = 25
J = {('be', 'fr'): ('the national Belgian ride', 'Dutch (Flemish)', 'Belgian French', 'Cite'),
     ('be', 'de'): ('the national Belgian ride', 'Dutch (Flemish)', 'German as used in East Belgium', 'Nenne'),
     ('lu', 'fr'): ('the national Luxembourg ride', 'Luxembourgish', 'French as used in Luxembourg', 'Cite'),
     ('lu', 'de'): ('the national Luxembourg ride', 'Luxembourgish', 'German as used in Luxembourg', 'Nenne'),
     ('mt', 'mt'): ('the national Maltese ride', 'English (Malta)', 'Maltese', 'Semmi')}
UP = '''You translate quiz questions and answer lists of **{ime}** from {od} into **{na}**.
Game: "Name …" – the player types one answer.

Rules:
1. Translate question and limits naturally and briefly. Questions always start with "{gl} …".
2. Each answer: the name a {na} speaker in this country really uses (places, rivers, institutions, dishes: the usual form in {na};
   proper names without such a form stay in the original: people, bands, brands, songs and titles stay as they are known locally).
   Aliases = other usual spellings in {na} (also without diacritics) and the original name.
3. Add nothing, remove nothing, do not change the order. Every number exactly once.

Output (only this, tab between fields, no ```):
Q	<code>	<question>	<limits>
<number>	<name>	<alias1; alias2>
'''


def zahtjevi(k, jez):
    ime, od, na, gl = J[(k, jez)]
    out = json.loads((D / k / 'final.json').read_text(encoding='utf-8'))
    req = []
    for i in range(0, len(out), P):
        txt = '\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' + '\n'.join(f'{a["nr"]}\t{a["name"]}\t{"; ".join(a["aliase"])}' for a in x['antworten'])
                        for x in out[i:i + P])
        req.append({'custom_id': f'{k}__{jez}_{i // P + 1}', 'params': {'model': ir.MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'low'},
                    'system': UP.format(ime=ime, od=od, na=na, gl=gl), 'messages': [{'role': 'user', 'content': txt}]}})
    return req


def posalji(par, args):
    req = [r for p in par.split(',') for r in zahtjevi(*p.split(':'))]
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    usd = tu / 1e6 * ir.CIJENA[0] + 1.3 * tu / 1e6 * ir.CIJENA[1]
    print(f'Haiku prijevod {par}: {len(req)} zahtjeva ≈ {tu / 1e6:.2f} M ulaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'prijevod_{par.replace(",", "_").replace(":", "-")}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req),
               'procjena_usd': round(usd, 3), 'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'prijevod_izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def preuzmi():
    ir.preuzmi()
    for f in sorted((D / 'prijevod_izlaz').glob('*__*.txt')):
        k, n = f.stem.split('__')
        (D / k / 'prijevod' / 'izlaz').mkdir(parents=True, exist_ok=True)
        (D / k / 'prijevod' / 'izlaz' / f'{n}.txt').write_text(f.read_text(encoding='utf-8'), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a[1], a), 'preuzmi': preuzmi, 'stanje': ir.stanje}[a[0]]()
