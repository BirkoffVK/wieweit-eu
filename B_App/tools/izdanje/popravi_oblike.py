# Nac izvan Europe, nakon zadnji_pregled primijeni: „Grad, Država“ → „Grad“ (puni oblik = alias), „Prezime, Ime“ → „Ime Prezime“; dvostruki se spajaju.  py -X utf8 tools/izdanje/popravi_oblike.py US CA AU MX
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding='utf-8'); from zajednicko import norm  # noqa: E402
B = Path(__file__).resolve().parents[2] / 'content/izdanja/ed_04/nac'
MJESTA = {'US': {'K0102_01', 'K0102_02', 'K0102_03', 'K0103_01', 'K0103_02', 'K0206_01'}}
OSOBE = {'CA': {'K1802_01'}, 'AU': {'D1905_02'}}
VAN = {'CA': {'K1401_01': ['Blue Jays games (Sweet Caroline in the eighth inning)']}, 'MX': {'K1606_01': ['Liverpool (tarjeta)', 'Coppel (tarjeta)']}}
for z in sys.argv[1:]:
    p = B / f'nac-{z}' / 'kandidati/dopunjeno.json'; K = json.loads(p.read_text(encoding='utf-8')); n = sp = 0
    for q in K:
        out, ima = [], {}
        for a in q['antworten']:
            if a['name'] in VAN.get(z, {}).get(q['id'], []): n += 1; continue
            s = a['name'].split(', ')
            if len(s) == 2 and a['name'] != 'Washington, D.C.' and q['id'] in MJESTA.get(z, ()):
                a['aliase'] = [a['name']] + [x for x in a['aliase'] if norm(x) != norm(s[0])]; a['name'] = s[0]; n += 1
            elif len(s) == 2 and q['id'] in OSOBE.get(z, ()):
                a['name'] = f'{s[1]} {s[0]}'; a['aliase'] = [x for x in a['aliase'] if norm(x) != norm(a['name']) and ', ' not in x]; n += 1
            b = ima.get(norm(a['name']))
            if b: b['aliase'] += [x for x in a['aliase'] if norm(x) not in {norm(y) for y in b['aliase'] + [b['name']]}]; b['b'] = max(b['b'], a['b']); b['j'] = b['j'] or a['j']; sp += 1; continue
            ima[norm(a['name'])] = a; out.append(a)
        q['antworten'] = out
    p.write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding='utf-8'); print(z, 'popravljeno', n, 'spojeno dvostrukih', sp)
