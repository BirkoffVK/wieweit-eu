import sys, os, json, importlib
sys.path.insert(0, os.path.join(os.getcwd(), '_claude'))
sys.path.insert(0, os.path.join(os.getcwd(), '_claude', 'qa169_gen'))
import batch_tool as b
from W import W
pk, mod, out = sys.argv[1], sys.argv[2], sys.argv[3]
d = importlib.import_module(mod)
p, rows, _ = b.load(pk)
res = []
for ix, r in enumerate(rows):
    if ix not in d.QE: continue
    q, e = d.QE[ix]
    rep = d.REPL.get(ix, {})
    wr = []
    for w in r[5]:
        n = rep.get(w[0], w[0])
        wr.append([n, W[n]])
    sw={1:'leicht','1':'leicht',2:'mittel','2':'mittel',3:'schwer','3':'schwer'}.get(r[2],r[2])
    res.append([r[0], r[1], sw, q or r[3], e, wr, r[6]])
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(res), 'rows ->', out)
