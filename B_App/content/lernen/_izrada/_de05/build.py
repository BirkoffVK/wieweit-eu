import collections, os
d = os.path.dirname(os.path.abspath(__file__))
rows = [l.rstrip('\n').split('|') for l in open(os.path.join(d, 'raw.txt'), encoding='utf-8') if l.strip()]
print('bad', [r for r in rows if len(r) != 5])
c = collections.Counter((r[0], r[4]) for r in rows)
print('dup', [k for k, v in c.items() if v > 1])
m = collections.defaultdict(list)
for r in rows:
    m[r[0]].append(r)
print('missing meaning', [k for k, v in m.items() if len(v) > 1 and any(not x[4] for x in v)])
rows.sort(key=lambda r: int(r[3]))
out = os.path.join(os.path.dirname(d), 'de_05.tsv')
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write('lema\tvrsta\toblik\trazina\tcestoca\tznacenje\tvidski_par\n')
    for r in rows:
        f.write('\t'.join([r[0], 'imenica', r[1], r[2], r[3], r[4], '']) + '\n')
print(len(rows), collections.Counter(r[3] for r in rows))
