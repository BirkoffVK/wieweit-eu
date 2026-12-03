import sys
from collections import Counter
base = sys.argv[1]
seen = set(); rows = []
for l in open(base + '/_de02/raw.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l:
        continue
    p = l.split('|')
    assert len(p) == 4, l
    k = (p[0], p[3])
    if k in seen:
        print('dup', k); continue
    seen.add(k); rows.append(p)
rows.sort(key=lambda r: r[2])
with open(base + '/de_02.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('lema\tvrsta\toblik\trazina\tcestoca\tznacenje\tvidski_par\n')
    for r in rows:
        f.write(f"{r[0]}\tglagol\t\t{r[1]}\t{r[2]}\t{r[3]}\t\n")
c = Counter(r[0] for r in rows)
print(len(rows), Counter(r[2] for r in rows))
for r in rows:
    if c[r[0]] > 1 and not r[3]:
        print('nomeaning', r)
