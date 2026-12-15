# IR-EXYU (87-12, Kresimir 13. 12. 2026): pitanja iz IR-DACH kao osnova (predlosci.py: A opće, B predložak, VAN otpada → C nova).
# Haiku 5.5 Batch slaže liste za Ex-Yu (hr), Claude pregledava; prijevod sr, bs, sl, mk, sq poslije.
#   py -X utf8 exyu.py posalji [--da]     – liste (A + B, 4 pitanja po zahtjevu) + nova pitanja (C, jedna podgrupa po zahtjevu)
#   py -X utf8 exyu.py stanje | preuzmi
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402  (ključ, model, cijena, stanje / preuzmi s drugim folderom)
from predlosci import B, VAN  # noqa: E402

D = Path(__file__).parent
ir.D = D  # batch/stanje.json i izlaz u ovom folderu
PAKET = 4


def zahtjevi():
    dach = json.loads((D / 'izvor' / 'dach_de.json').read_text(encoding='utf-8'))
    osn = json.loads((D / 'izvor' / 'osnova.json').read_text(encoding='utf-8'))
    ime = {g['kod']: g['name'] for g in osn['gruppen']}
    req = []
    upute_l = (D / 'upute' / 'liste.md').read_text(encoding='utf-8')
    lst = [x for x in dach if x['code'] not in VAN]
    for i in range(0, len(lst), PAKET):
        dio = lst[i:i + PAKET]
        txt = '\n\n'.join(f'Šifra: {x["code"]}\nNjemački: {x["frage"]}\n' + (f'Hrvatski: {B[x["code"]]}' if x['code'] in B else 'Hrvatski: (prevedi)')
                          for x in dio)
        req.append({'custom_id': f'l__{i // PAKET + 1:03d}',
                    'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'high'}, 'system': upute_l,
                               'messages': [{'role': 'user', 'content': txt}]}})
    upute_n = (D / 'upute' / 'nova.md').read_text(encoding='utf-8')
    for pod in sorted({c[:5] for c in VAN}):
        postoje = sorted({f['frage'] for f in osn['fragen'] if f['code'].startswith(pod + '.')} |
                         {x['frage'] for x in dach if x['code'].startswith(pod + '.')})
        txt = (f'Grupa {pod[:2]}: {ime.get(pod[:2], "")}\nPodgrupa {pod}: {ime.get(pod, "")}\n\nPostojeća pitanja (ne ponavljaj; njemački):\n'
               + '\n'.join(f'- {v}' for v in postoje))
        req.append({'custom_id': f'n__{pod.replace(".", "_")}',
                    'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'high'}, 'system': upute_n,
                               'messages': [{'role': 'user', 'content': txt}]}})
    return req


def posalji(args):
    req = zahtjevi()
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    ti = 6500 * len(req)  # po DACH-u: ≈ 6.500 izlaznih tokena po podgrupi / paketu
    usd = tu / 1e6 * ir.CIJENA[0] + ti / 1e6 * ir.CIJENA[1]
    print(f'Haiku ({ir.MODEL}) Ex-Yu: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + ≈ {ti / 1e6:.2f} M izlaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=ir.kljuc())
    b = c.messages.batches.create(requests=req)
    (D / 'batch').mkdir(exist_ok=True)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'exyu_liste_nova_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'stanje': ir.stanje, 'preuzmi': ir.preuzmi}[a[0] if a else 'stanje']()
