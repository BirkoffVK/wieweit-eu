import csv, sys, collections
K = sys.argv[1]
S = sys.argv[2]
def rd(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
hr = rd(K + '/08_hr.tsv'); de = rd(K + '/08_de.tsv')
H = {r['nr']: r for r in hr}; D = {r['nr']: r for r in de}
mp = {}
for l in open(S + '/map.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l: continue
    p = l.split('|'); mp[p[0]] = (p[1], p[2] if len(p) > 2 else '')
do = []
for l in open(S + '/de_only.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l: continue
    p = l.split('|'); do.append(p)
out = []; used_hr = collections.Counter(); used_de = collections.Counter()
spoji_hr = set()
for v in mp.values():
    for s in v[1].split(','):
        if s.startswith('hr:'): spoji_hr.add(s[3:])
pairs = dop_de = dop_hr = 0
for r in hr:
    n = r['nr']
    if n in spoji_hr:
        continue
    if n not in mp:
        print('NEMA MAPE', n, r['lema']); continue
    used_hr[n] += 1
    d, sp = mp[n]
    for s in sp.split(','):
        if s.startswith('hr:'): used_hr[s[3:]] += 1
        elif s.startswith('de:'): used_de[s[3:]] += 1
    zn = r['znacenje']
    if d.isdigit():
        x = D[d]; used_de[d] += 1; pairs += 1
        if not zn and x['znacenje'] and x['znacenje'] != r['lema']: zn = x['znacenje']
        out.append([n, d, r['lema'], r['oblik'], x['lema'], x['oblik'], r['vrsta'], r['en'], zn, sp, ''])
    else:
        lem, ob = d.split('/'); dop_de += 1
        out.append([n, '', r['lema'], r['oblik'], lem, ob, r['vrsta'], r['en'], zn, sp, ''])
for p in do:
    n, hw, sp, zn = p[0], p[1], p[2], p[3]
    x = D[n]; used_de[n] += 1; dop_hr += 1
    for s in sp.split(','):
        if s.startswith('de:'): used_de[s[3:]] += 1
    lem, ob = hw.split('/')
    if not zn and x['znacenje'] and x['znacenje'] != lem: zn = x['znacenje']
    out.append(['', n, lem, ob, x['lema'], x['oblik'], x['vrsta'], x['en'], zn, sp, ''])
for n in H:
    if used_hr[n] != 1: print('HR', n, used_hr[n])
for n in D:
    if used_de[n] != 1: print('DE', n, D[n]['lema'], used_de[n])
for n in used_de:
    if n not in D: print('DE nepoznat', n)
for n in used_hr:
    if n not in H: print('HR nepoznat', n)
with open(K + '/08_izlaz.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena\n')
    for o in out:
        assert all('\t' not in c and '"' not in c for c in o)
        f.write('\t'.join(o) + '\n')
print('redaka', len(out), 'parova', pairs, 'dopisano de', dop_de, 'dopisano hr', dop_hr)
