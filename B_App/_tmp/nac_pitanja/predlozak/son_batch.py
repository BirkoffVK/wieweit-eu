# 87-11 (Kresimir 14. 12. 2026: „pusti jednog agenta na Sonnetu u batch za samo jedan jezik – provjeri i odmah produži“):
# Sonnet Batch (API kredit) za jednu zemlju: provjera + produljenje u jednom prolazu, paketi po ≈ 28 pitanja.
#   py -X utf8 son_batch.py posalji <k> [--da]    – procjena / slanje
#   py -X utf8 son_batch.py stanje | preuzmi
#   py -X utf8 son_batch.py primijeni <k>          – sonnet_izlaz → <k>/sirovo.json (kopija sirovo_haiku.json), KRIVO / VAN / FRAGE / GR / novi
import datetime
import json
import re
import sys
from pathlib import Path

D = Path(__file__).parent
sys.path.insert(0, str(D.parent.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
from nac_batch import Z  # noqa: E402

ir.D = D
MODEL = 'claude-sonnet-5-5'
CIJENA = (1.5, 7.5)  # $/M tokena, Sonnet u Batchu (−50 %) – gruba vrijednost za procjenu, stvarni trošak iz usage
P = 28
VAN_DA = (r'duplic|dupl|ismétl|дубл|повтор|opakov|gentag|upprep|herhaling|tekrar|διπλ|επανάλ|duplicat|'
          r'cerrad|fechad|zárt|закрит|uzavř|uzavret|lukket|sluten|gesloten|kapalı|κλειστ|închis|closed|'
          r'nacional|nemzeti|націон|národn|nasjonal|nationell|nationaal|ulusal|εθνικ|naționa|national|'
          r'extranj|estrangeir|külföld|іноземн|cizí|zahranič|udenland|utländ|buitenland|yabancı|ξέν|străin|foreign|chorwac|hrvat|croat')
KRIVO_NE = (r'verific|verifi|ellenőr|перевір|ověř|overen|bekräft|controle|doğrula|επαλη|neprovjer|'
            r'clar|clear|jasn|egyértel|ясн|tydelig|tydlig|duidelijk|açık|σαφ|vag|'
            r'dudos|duvid|kétes|сумнів|pochybn|tvivl|tvivel|twijfel|şüph|αμφίβ|îndoiel|doubt|uncertain|nesigur|incert|bizonytalan|невпевн|usikker|osäker|onzeker|emin değil')


def zahtjevi(k):
    z, j, g = Z[k]
    up = (D / 'upute_sonnet.md').read_text(encoding='utf-8').replace('{ZEMLJA}', z).replace('{JEZIK}', j).replace('{GLAGOL}', g)
    Q = json.loads((D / k / 'sirovo.json').read_text(encoding='utf-8'))
    req = []
    for i in range(0, len(Q), P):
        txt = '\n\n'.join(f'Q\t{n}\t{q["frage"]}\t[{q["gr"]}]\nCurrent: ' + ', '.join(a['n'] + (f' ({a["al"]})' if a['al'] else '') for a in q['a'])
                          for n, q in enumerate(Q[i:i + P], start=i))
        req.append({'custom_id': f'{k}__s{i // P + 1}', 'params': {'model': MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'low'},
                    'system': up, 'messages': [{'role': 'user', 'content': txt}]}})
    return req


def posalji(k, args):
    req = [r for x in k.split(',') for r in zahtjevi(x)]
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu, ti = zn / 3.0, 9000 * len(req)
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Sonnet ({MODEL}) {k}: {len(req)} zahtjeva ≈ {tu / 1e6:.2f} M ulaz + ≈ {ti / 1e6:.2f} M izlaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'sonnet_{k.replace(",", "_")}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'sonnet_izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def primijeni(k):
    sir = D / k / 'sirovo.json'
    if not (D / k / 'sirovo_haiku.json').exists():
        (D / k / 'sirovo_haiku.json').write_text(sir.read_text(encoding='utf-8'), encoding='utf-8')
    Q = json.loads((D / k / 'sirovo_haiku.json').read_text(encoding='utf-8'))
    van, novo, krivo, i = set(), 0, 0, None
    for f in sorted((D / 'sonnet_izlaz').glob(f'{k}__s*.txt')):
        for red in f.read_text(encoding='utf-8').splitlines():
            s = red.split('\t')
            if s[0] == 'Q' and len(s) > 1 and s[1].strip().isdigit():
                i = int(s[1]); i = i if i < len(Q) else None; continue
            if i is None or not s[0].strip():
                continue
            q, t = Q[i], s[0].strip()
            if t == 'VAN':
                # Kresimir: široke liste su dobre – VAN samo duplikat / zatvoren skup / nije nacionalno (strano)
                if re.search(VAN_DA, red, re.I) and not re.search(r'zostaje|przyjęte|stays|kept|keep', red, re.I):
                    van.add(i)
            elif t == 'FRAGE' and len(s) > 1 and s[1].strip():
                q['frage'] = s[1].strip()
            elif t == 'GR' and len(s) > 1 and s[1].strip():
                q['gr'] = s[1].strip()
            elif t == 'KRIVO' and len(s) > 1 and not re.search(r'nie jest błędn|ale nie jest|not wrong|is not incorrect', red, re.I)                     and not re.search(KRIVO_NE, red, re.I):
                n0 = len(q['a']); q['a'] = [a for a in q['a'] if a['n'].lower() != s[1].strip().lower()]; krivo += n0 - len(q['a'])
            elif len(s) >= 3 and re.fullmatch(r'[1-5]', s[2].strip()):
                ime = s[0].strip()[:200]
                ima = {a['n'].lower() for a in q['a']} | {x.strip().lower() for a in q['a'] for x in (a['al'] or '').split(';')}
                if ime.lower() not in ima and '?' not in ime:
                    q['a'].append({'n': ime, 'al': s[1].strip(), 'b': int(s[2].strip()), 'j': False}); novo += 1
    out = [q for n, q in enumerate(Q) if n not in van]
    sir.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{k}: {len(Q)} → {len(out)} pitanja (VAN {len(van)}) · KRIVO {krivo} · novih {novo} · ukupno odgovora {sum(len(q["a"]) for q in out)}')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a[1], a), 'primijeni': lambda: primijeni(a[1]), 'preuzmi': ir.preuzmi, 'stanje': ir.stanje}[a[0]]()
