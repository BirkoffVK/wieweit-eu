"""Završna zakrpa izvora (KO): zakrpa_en.txt → gotovo_en-GB.json, bez promjene položaja točnog odgovora.  py -X utf8 tools/izdanje/duel_zakrpa.py 04 ko
Redak: šifra|pitanje|4 × odgovor~objašnjenje; „=“ ostaje isto, prazan odgovor prije ~ znači samo novo objašnjenje. Ispis: zakrpa_sada.txt (blokovi za prevoditelje)."""
import json, sys
from pathlib import Path
d = Path(f'content/izdanja/ed_{sys.argv[1]}/duel/{sys.argv[2]}')
Q = json.loads((d / 'gotovo_prije_zakrpe.json').read_text(encoding='utf-8')); po = {q['c']: q for q in Q}; B = []
for l in (d / 'zakrpa_en.txt').read_text(encoding='utf-8').splitlines():
    s = l.split('|')
    if len(s) != 6: sys.exit('Neispravno: ' + l)
    q = po[s[0]]; prom = []
    if s[1] != '=': q['q'] = s[1]; prom.append('pitanje')
    for n, (o, x) in enumerate(zip(q['o'], s[2:]), 1):
        if x == '=': continue
        t, e = x.split('~'); prom.append(f"{n}{' odgovor' if t else ''}{' objašnjenje' if e else ''}")
        o['t'] = t or o['t']; o['e'] = e or o['e']
    assert len({o['t'].lower() for o in q['o']}) == 4 and sum(o['r'] for o in q['o']) == 1, s[0]
    B.append(f"Q\t{q['c']}\t{q['q']}\n" + '\n'.join(f"{n}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for n, o in enumerate(q['o'], 1)) + '\nPromijenjeno: ' + ', '.join(prom))
(d / 'gotovo_en-GB.json').write_text(json.dumps(Q, ensure_ascii=False, indent=0), encoding='utf-8')
(d / 'zakrpa_sada.txt').write_text('\n\n'.join(B), encoding='utf-8'); print(len(B), 'pitanja')
