"""Ispis engleskih KO pitanja po šifri: py -X utf8 tools/izdanje/duel_vidi.py 08.05.30_027 …"""
import json, sys
from pathlib import Path
G = {q['c']: q for q in json.loads((Path(__file__).resolve().parents[2] / 'content/izdanja/ed_04/duel/ko/gotovo_en-GB.json').read_text(encoding='utf-8'))}
for c in sys.argv[1:]:
    q = G[c]; print(c, q['q']); [print('   ', '*' if o['r'] else '-', o['t'], '|', o['e']) for o in q['o']]
