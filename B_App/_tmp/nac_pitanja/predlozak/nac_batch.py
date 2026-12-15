# 87-11 (Kresimir 14. 12. 2026: „idemo sa 17 zemalja koje imaju izvor, pusti Haiku u batch“): nacionalna pitanja ed_03 iz HR predloška.
# Haiku Batch prilagođava 174 HR pitanja zemlji (6 paketa) + jedan zahtjev za nova pitanja tipična za zemlju; obrada kao prije:
# <k>/izlaz/*.txt → parse.mjs → sirovo.json → bauen.mjs final / sql (ZEMLJA mapa u bauen.mjs).
#   py -X utf8 nac_batch.py posalji <k,…> [--da]   – bez --da samo procjena
#   py -X utf8 nac_batch.py stanje | preuzmi
import datetime
import json
import sys
from pathlib import Path

D = Path(__file__).parent
sys.path.insert(0, str(D.parent.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402

ir.D = D

Z = {
    'bg': ('Bulgaria', 'Bulgarian', 'Назови'), 'cz': ('the Czech Republic', 'Czech', 'Jmenuj'), 'dk': ('Denmark', 'Danish', 'Nævn'),
    'gr': ('Greece', 'Greek', 'Ανέφερε'), 'es': ('Spain', 'Spanish (Spain)', 'Nombra'), 'fi': ('Finland', 'Finnish', 'Mainitse'),
    'hu': ('Hungary', 'Hungarian', 'Nevezz meg'), 'is': ('Iceland', 'Icelandic', 'Nefndu'), 'no': ('Norway', 'Norwegian Bokmål', 'Nevn'),
    'nl': ('the Netherlands', 'Dutch', 'Noem'), 'pl': ('Poland', 'Polish', 'Wymień'), 'pt': ('Portugal', 'European Portuguese', 'Nomeia'),
    'ro': ('Romania', 'Romanian', 'Numește'), 'sk': ('Slovakia', 'Slovak', 'Vymenuj'), 'se': ('Sweden', 'Swedish', 'Nämn'),
    'tr': ('Türkiye', 'Turkish', 'a natural Turkish imperative (verb at the end, e.g. "… say")'), 'ua': ('Ukraine', 'Ukrainian', 'Назви'),
    'ie': ('Ireland', 'Irish English', 'Name'), 'be': ('Belgium (Flanders, Wallonia and Brussels – the whole country)', 'Dutch (Flemish usage)', 'Noem'),
    'lu': ('Luxembourg', 'Luxembourgish', 'Nennt'), 'ee': ('Estonia', 'Estonian', 'Nimeta'), 'lv': ('Latvia', 'Latvian', 'Nosauc'),
    'lt': ('Lithuania', 'Lithuanian', 'Įvardyk'), 'al': ('Albania', 'Albanian', 'Përmend'), 'md': ('Moldova', 'Romanian as used in Moldova', 'Numește'),
    'me': ('Montenegro', 'Montenegrin (Latin script, ijekavian)', 'Navedi'), 'mt': ('Malta', 'Maltese English', 'Name'),
    'ge': ('Georgia', 'Georgian', 'დაასახელე'), 'am': ('Armenia', 'Eastern Armenian', 'Նշիր'), 'az': ('Azerbaijan', 'Azerbaijani (Latin script)', 'Adlandır'),
}
PAKETA = 6


def upute(ime, k):
    z, j, g = Z[k]
    return (D / ime).read_text(encoding='utf-8').replace('{ZEMLJA}', z).replace('{JEZIK}', j).replace('{GLAGOL}', g)


def zahtjevi(k):
    hr = json.loads((D.parent / 'hr' / 'final' / 'hr.json').read_text(encoding='utf-8'))
    n = -(-len(hr) // PAKETA)
    req = []
    for i in range(PAKETA):
        dio = hr[i * n:(i + 1) * n]
        txt = '\n'.join(f'PRILAGODI\t{x["code"][:5]}\t{x["frage"]}\t[{x["grenzen"]}]' for x in dio)
        req.append({'custom_id': f'{k}__{i + 1}', 'params': {'model': ir.MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'low'},
                    'system': upute('upute_batch.md', k), 'messages': [{'role': 'user', 'content': txt}]}})
    txt = 'Existing questions (Croatian template, will be adapted):\n' + '\n'.join(f'- {x["code"][:5]} {x["frage"]}' for x in hr)
    req.append({'custom_id': f'{k}__7', 'params': {'model': ir.MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'low'},
                'system': upute('upute_batch_nova.md', k), 'messages': [{'role': 'user', 'content': txt}]}})
    return req


def posalji(kk, args):
    req = [r for k in kk for r in zahtjevi(k)]
    if '--prazni' in args:  # ponovno samo zahtjevi bez upotrebljivog izlaza (prvi pokušaj: effort high → sav max_tokens na razmišljanje)
        def prazan(cid):
            f = D / 'batch_izlaz' / f'{cid}.txt'
            return not f.exists() or sum(1 for l in f.read_text(encoding='utf-8').splitlines() if l.startswith('Q	')) < 3
        prek = {g.split(':')[0] for st in ir.stanje_dat() for g in st.get('greske', []) if 'max_tokens' in g}
        req = [r for r in req if prazan(r['custom_id']) or r['custom_id'] in prek]
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu, ti = zn / 3.0, 6500 * len(req)
    usd = tu / 1e6 * ir.CIJENA[0] + ti / 1e6 * ir.CIJENA[1]
    print(f'Haiku ({ir.MODEL}) nacionalna {",".join(kk)}: {len(req)} zahtjeva ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    (D / 'batch').mkdir(exist_ok=True)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'nac_{"_".join(kk)}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'batch_izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def rasporedi():
    """batch_izlaz/<k>__<n>.txt → <k>/izlaz/<n>.txt (za parse.mjs)"""
    for f in sorted((D / 'batch_izlaz').glob('*__*.txt')):
        k, n = f.stem.split('__')
        (D / k / 'izlaz').mkdir(parents=True, exist_ok=True)
        (D / k / 'izlaz' / f'{n}.txt').write_text(f.read_text(encoding='utf-8'), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'posalji':
        posalji(a[1].split(','), a)
    elif a[0] == 'preuzmi':
        ir.preuzmi(); rasporedi()
    else:
        ir.stanje()
