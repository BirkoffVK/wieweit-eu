# -*- coding: utf-8 -*-
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batch_tool as b
from qa161_data1 import E1, D1
from qa161_data2 import E2, Q2, R2, E3, Q3, R3
from qa161_data3 import E4, Q4, R4
from qa161_data4 import E5, Q5, R5

def parse(s):
    d = {}
    for ln in s.strip().splitlines():
        k, v = ln.split('|', 1); d[k.strip()] = v.strip()
    return d

PK = [
 ('duell_de_06_06_10', parse(E1), {}, []),
 ('duell_de_07_01_01', parse(E2), parse(Q2), R2),
 ('duell_de_07_01_02', parse(E3), parse(Q3), R3),
 ('duell_de_07_01_03', parse(E4), parse(Q4), R4),
 ('duell_de_07_01_04', parse(E5), parse(Q5), R5),
]
pre1 = 'Was passt zu dieser Beschreibung: '
for pk, E, Q, R in PK:
    p, rows, an = b.load(pk)
    beg = {i[0]: i[2] for i in p['items']}
    out = []
    for r in rows:
        k = r[0][-6:]
        t = beg[r[0]]
        q = r[3]
        if pk.endswith('06_06_10'):
            d = D1.get(k[-3:])
            if d is None:
                d = q.split(':', 1)[1].strip().rstrip('?')
            q = 'Welcher Vorbereitungsschritt bedeutet: ' + d + '?'
        elif k in Q:
            q = Q[k]
        e = E.get(k, r[4])
        wr = []
        for w in r[5]:
            term, ex = w
            if pk.endswith('06_06_10'):
                m = re.match(r'Bei diesem Arbeitsschritt geht es um Folgendes: (.*)$', ex)
                if m: ex = f'{term} bedeutet: {m.group(1)} Das ist hier ein anderer Schritt.'
            elif pk.endswith('07_01_01'):
                m = re.match(r'Wer diesen Beruf ausübt, (.*)$', ex)
                if m: ex = f'Wer als {term} arbeitet, {m.group(1)}'
            elif pk.endswith('07_01_02'):
                m = re.match(r'Bei diesem Beruf (\S+) man (.*)$', ex)
                if m: ex = f'Wer als {term} arbeitet, {m.group(1)} {m.group(2)}'
            for (rk, old, new, nex) in R:
                if rk == k and term == old:
                    term, ex = new, nex
            wr.append([term, ex])
        out.append([r[0], r[1], r[2], q, e, wr, r[6]])
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'qa161_{pk}.json')
    json.dump(out, open(fn, 'w', encoding='utf-8'), ensure_ascii=False)
    print(pk, len(out), fn)
