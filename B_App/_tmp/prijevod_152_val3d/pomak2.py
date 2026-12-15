# Jači test pomaka: naziv sličniji tuđem odgovoru (EN ili es iz vala 2) u istom paketu nego svom
import json, difflib, unicodedata, re, sys, collections
src = json.load(open('izvor/en.json', encoding='utf-8')); sp = json.load(open('spojeno.json', encoding='utf-8'))
es = json.load(open('../prijevod_152_val2/spojeno.json', encoding='utf-8'))
J = [j for j in json.loads(re.search(r"JEZICI = (\[.*\])", open('prevedi.py', encoding='utf-8').read()).group(1).replace("'", '"'))]
def n(t): return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
paketi = json.load(open('paketi.json', encoding='utf-8'))
q2p = {q: p for p, qs in paketi.items() for q in qs} if isinstance(paketi, dict) else {}
ref = {}
for r in src:
    for a in r['ant']:
        e = es[r['code']]['ant'][a[0]]
        ref[a[0]] = [n(a[1])] + [n(x) for x in (a[2] or [])] + [n(x) for x in e['es'] + e['pt']]
po = collections.defaultdict(list)
for r in src:
    for a in r['ant']: po[q2p.get(r['code'], r['code'])].append(a[0])
sim = lambda x, ys: max((difflib.SequenceMatcher(None, x, y).ratio() for y in ys), default=0)
lat = [j for j in J if j not in ('uk', 'ru', 'hy', 'ka')]
out = collections.Counter(); ex = []
for p, kod in po.items():
    idx = {}
    for k in kod:
        for v in ref[k]: idx.setdefault(v, set()).add(k)
    for k in kod:
        t = sp[k.rsplit('_', 1)[0]]['ant'][k]
        for j in lat:
            v = n(t[j][0])
            if len(v) < 4: continue
            if sim(v, ref[k]) >= 0.6: continue
            tudji = [o for o in idx.get(v, ()) if o != k]
            if not tudji:
                bl = difflib.get_close_matches(v, list(idx), n=1, cutoff=0.85)
                tudji = [o for o in idx.get(bl[0], ()) if o != k] if bl else []
            if tudji: out[k.rsplit('_', 1)[0]] += 1; ex.append((k, j, t[j][0], tudji[0]))
print(sum(out.values()), dict(out.most_common(30)))
for x in ex[:40]: print(' ', *x)
json.dump(ex, open('pomak2.json', 'w', encoding='utf-8'), ensure_ascii=False)
