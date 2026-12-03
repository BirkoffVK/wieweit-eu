import csv
from collections import Counter
d = 'C:/Users/novar/AppData/Local/Temp/claude/c--B-U-26-wieweit-eu/bdb28de7-6954-4205-9f86-25ac4d199da7/scratchpad/lern/'
def rd(f): return list(csv.DictReader(open(d + 'kod/' + f, encoding='utf-8'), delimiter='\t'))
hr = rd('04_hr.tsv'); de = rd('04_de.tsv')
hrn = {r['nr'] for r in hr}; den = {r['nr'] for r in de}
used_hr = []; used_de = []
for line in open(d + 'skripte04/map.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if not line: continue
    p = line.split('|')[0].split(' ')
    used_hr.append(p[0])
    if not p[1].startswith('='): used_de.append(p[1])
    for x in p[2:]:
        if x.startswith('hr:'): used_hr += x[3:].split(',')
        if x.startswith('de:'): used_de += x[3:].split(',')
print('hr missing', sorted(hrn - set(used_hr), key=int)); print('hr extra', set(used_hr) - hrn)
print('hr dup', [k for k, v in Counter(used_hr).items() if v > 1])
print('de dup', [k for k, v in Counter(used_de).items() if v > 1]); print('de extra', set(used_de) - den)
for r in de:
    if r['nr'] not in used_de: print(r['nr'], r['lema'], r['znacenje'], r['en'], sep='\t')
