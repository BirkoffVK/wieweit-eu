# Popravak nepotpunih stavki Lernena fr/it (Claude, 11. 12. 2026): rečenice i opisi koji nedostaju, riječi s < 3 kriva zapisa.
#   py -X utf8 popravak.py posalji [--da]   → batch; izlaz: izlaz/<jez>__dopP<tip><nn>_<ime>.tsv (čita ga sastavi.py)
# Ulaz je ono što nedostaje u final/ (nakon sastavi.py) u odnosu na de izvor.
import datetime, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lern  # noqa: E402

D = lern.D
IME = {'fr': 'standard French', 'it': 'standard Italian'}

UPUTA = '''You fix items of a {JEZIK} vocabulary-learning module. Every item must be answered; never refuse, never comment. Output ONLY TAB-separated lines, one per item, in input order, no header.

Item types:
K <code> | word: <{JEZIK} lemma> → output: K<TAB><code><TAB><w1>|<w2>|<w3>
  Exactly 3 WRONG spellings of the {JEZIK} word: plausible learner mistakes of {JEZIK} (accents, single/double consonants, silent letters), never a correct existing word, never German, all different from the correct word and from each other.
S <sentence id> | word: <{JEZIK} word> | German model: <German sentence with {gap}> | distractor words: <code>=<{JEZIK} word>; <code>=<…>; <code>=<…>
  → output: S<TAB><sentence id><TAB><{JEZIK} sentence with exactly ONE {…} gap holding the form of the word><TAB><code>:<form>|<code>:<form>|<code>:<form><TAB>
  Same meaning as the German model, natural {JEZIK}. The curly braces are mandatory. Each distractor in the same grammatical form as the gap, clearly wrong in meaning, never equal to the gap. Keep the three codes and their order.
F <question id> | word: <{JEZIK} word> | German model: <German description>
  → output: F<TAB><question id><TAB><{JEZIK} description>
  Same content as the German description, but it must NOT contain the word, its root or any word of the same family – check every FORBIDDEN string, also as part of a longer word (photo → not \"appareil photo\", frites → not \"frits\"). Paraphrase instead.'''


def final(jez, n):
    return json.loads((D / 'final' / f'{jez}_{n}.json').read_text(encoding='utf-8'))


def stavke(jez):
    W = {w['kod']: w for w in final(jez, 'woerter')}
    imaS = {s['satz_id'] for s in final(jez, 'saetze')}
    imaF = {f['frage_id'] for f in final(jez, 'fragen')}
    K = [f"K {k} | word: {w['lema']}" for k, w in sorted(W.items()) if len(w['falsch']) < 3]
    S = []
    for k, lst in sorted(lern.S.items()):
        for s in lst:
            if s['satz_id'] in imaS or k not in W:
                continue
            ab, vid = [], {W[k]['lema'].lower()}
            for x in s['ablenker']:
                c = x['kod']
                if c not in W or W[c]['lema'].lower() in vid:        # ista riječ dvaput / bez prijevoda → drugi pojam iste vrste
                    c = next((z for z in sorted(W) if z != k and lern.B.get(z, {}).get('vrsta') == lern.B[k]['vrsta']
                              and W[z]['lema'].lower() not in vid and z[2:4] == k[2:4] and z > s['satz_id'][:9]), None) \
                        or next(z for z in sorted(W) if lern.B.get(z, {}).get('vrsta') == lern.B[k]['vrsta'] and W[z]['lema'].lower() not in vid)
                vid.add(W[c]['lema'].lower())
                ab.append(f"{c}={W[c]['anzeige']}")
            ab = '; '.join(ab)
            S.append(f"S {s['satz_id']} | word: {W[k]['anzeige']} | German model: {s['satz']} | distractor words: {ab}")
    F = []
    for k, lst in sorted(lern.F.items()):
        for f in lst:
            if f['frage_id'] not in imaF and k in W:
                lw = W[k]['lema']
                zab = sorted({lw, lw[:max(4, len(lw) - 2)] + '…'})
                F.append(f"F {f['frage_id']} | word: {W[k]['anzeige']} | FORBIDDEN in the description (also inside other words): {', '.join(zab)} | German model: {f['text']}")
    return {'K': K, 'S': S, 'F': F}


VEL = {'K': 150, 'S': 40, 'F': 50}


def zahtjevi():
    req = []
    for jez, ime in IME.items():
        for tip, lst in stavke(jez).items():
            for i in range(0, len(lst), VEL[tip]):
                dio = lst[i:i + VEL[tip]]
                req.append({'custom_id': f'{jez}__dopP{tip}{i // VEL[tip] + 1:02d}', 'params': {
                    'model': lern.MODEL, 'max_tokens': 32000, 'thinking': {'type': 'disabled'}, 'output_config': {'effort': 'low'},
                    'system': UPUTA.replace('{JEZIK}', ime),
                    'messages': [{'role': 'user', 'content': f'{len(dio)} items:\n\n' + '\n'.join(dio)}]}})
    return req


if __name__ == '__main__':
    a = sys.argv[1:]
    for jez in IME:
        print(jez, {t: len(v) for t, v in stavke(jez).items()})
    req = zahtjevi()
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu, ti = zn / 3.0, sum(len(r['params']['messages'][0]['content']) for r in req) / 3.0
    usd = tu / 1e6 * lern.CIJENA[0] + ti / 1e6 * lern.CIJENA[1]
    print(f'{len(req)} zahtjeva ≈ {tu / 1e3:.0f} k ulaz + {ti / 1e3:.0f} k izlaz ≈ {usd:.3f} $')
    if '--da' in a:
        import anthropic
        b = anthropic.Anthropic(api_key=lern.kljuc()).messages.batches.create(requests=req)
        st = lern.stanje_dat()
        st.append({'id': b.id, 'ime': f'dopuna_popravak_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
                   'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
        (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
        print('Poslano:', b.id)
