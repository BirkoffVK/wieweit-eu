import csv
from collections import Counter
d = 'C:/Users/novar/AppData/Local/Temp/claude/c--B-U-26-wieweit-eu/bdb28de7-6954-4205-9f86-25ac4d199da7/scratchpad/lern/'
def rd(f): return list(csv.DictReader(open(d + 'kod/' + f, encoding='utf-8'), delimiter='\t'))
hr = rd('04_hr.tsv'); de = rd('04_de.tsv')
H = {r['nr']: r for r in hr}; D = {r['nr']: r for r in de}
mp = {}
for line in open(d + 'skripte04/map.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if not line: continue
    body, _, nap = line.partition('|')
    p = body.strip().split(' ', 1)
    rest = p[1]
    spoji = []
    toks = rest.split(' ')
    # spoji tokens at end
    while toks and (toks[-1].startswith('hr:') or toks[-1].startswith('de:')):
        spoji.insert(0, toks.pop())
    mp[p[0]] = (' '.join(toks), ','.join(spoji), nap.strip())
mdе = {}
for line in open(d + 'skripte04/map_de.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if not line: continue
    nr, w = line.split(' ', 1)
    mdе[nr] = w
cols = ['hr_nr', 'de_nr', 'hr_lema', 'hr_oblik', 'de_lema', 'de_oblik', 'vrsta', 'en', 'znacenje', 'spoji_nr', 'napomena']
out = []
used_de = []; used_hr = []
for r in hr:
    nr = r['nr']
    if nr not in mp: continue  # merged via spoji
    tgt, spoji, nap = mp[nr]
    used_hr.append(nr)
    for s in spoji.split(','):
        if s.startswith('hr:'): used_hr.append(s[3:])
        if s.startswith('de:'): used_de.append(s[3:])
    if tgt.startswith('='):
        out.append([nr, '', r['lema'], r['oblik'], tgt[1:], '', r['vrsta'], r['en'], r['znacenje'], spoji, nap])
    else:
        e = D[tgt]; used_de.append(tgt)
        out.append([nr, tgt, r['lema'], r['oblik'], e['lema'], e['oblik'], r['vrsta'], r['en'], r['znacenje'] or e['znacenje'], spoji, nap])
for e in de:
    if e['nr'] in used_de: continue
    w = mdе[e['nr']]
    nap = 'imenica' if e['nr'] == '1861' else ''
    out.append(['', e['nr'], w, '', e['lema'], e['oblik'], e['vrsta'], e['en'], e['znacenje'], '', nap])
    used_de.append(e['nr'])
assert sorted(used_hr) == sorted(H), set(H) ^ set(used_hr)
c = Counter(used_de); assert all(v == 1 for v in c.values()) and set(c) == set(D)
extra = set(mdе) - {x[1] for x in out if not x[0]}
assert not extra, extra
for row in out:
    for x in row: assert '\t' not in x and '"' not in x and '\n' not in x
with open(d + 'kod/04_izlaz.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('\t'.join(cols) + '\n')
    for row in out: f.write('\t'.join(row) + '\n')
pairs = sum(1 for x in out if x[0] and x[1])
print('redaka', len(out), 'parova', pairs, 'dopisano hr', sum(1 for x in out if not x[0]), 'dopisano de', sum(1 for x in out if not x[1]))
