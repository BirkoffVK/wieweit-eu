import csv
from collections import Counter
K = "C:/Users/novar/AppData/Local/Temp/claude/c--B-U-26-wieweit-eu/bdb28de7-6954-4205-9f86-25ac4d199da7/scratchpad/lern/kod/"
S = "C:/Users/novar/AppData/Local/Temp/claude/c--B-U-26-wieweit-eu/bdb28de7-6954-4205-9f86-25ac4d199da7/scratchpad/lern/skripte05/"


def rd(f):
    with open(K + f, encoding='utf-8') as fh:
        r = list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))
    return {int(x['nr']): x for x in r}, [int(x['nr']) for x in r]


HR, hro = rd('05_hr.tsv')
DE, deo = rd('05_de.tsv')
H = open(S + 'H.txt', encoding='utf-8').read()
D = open(S + 'D.txt', encoding='utf-8').read()


def opts(parts):
    o = {}
    for p in parts:
        k, v = p.split('=', 1)
        o[k] = v
    return o


out = []
usedh = []
usedd = []


def spo(sp):
    for s in sp.split(',') if sp else []:
        lang, n = s.split(':')
        (usedh if lang == 'hr' else usedd).append(int(n))


for ln in H.strip().splitlines():
    p = ln.split('|')
    hn = int(p[0])
    o = opts(p[2:])
    h = HR[hn]
    usedh.append(hn)
    if p[1].isdigit():
        dn = int(p[1])
        d = DE[dn]
        usedd.append(dn)
        row = [str(hn), str(dn), h['lema'], h['oblik'], d['lema'], d['oblik'], h['vrsta'],
               o.get('en', h['en']), o.get('zn', h['znacenje'])]
    else:
        l, ob = p[1].split(',')
        row = [str(hn), '', h['lema'], h['oblik'], l, ob, h['vrsta'], o.get('en', h['en']),
               o.get('zn', h['znacenje'])]
    sp = o.get('sp', '')
    spo(sp)
    row += [sp, o.get('nap', '')]
    out.append(row)
for ln in D.strip().splitlines():
    p = ln.split('|')
    dn = int(p[0])
    o = opts(p[2:])
    d = DE[dn]
    usedd.append(dn)
    l, ob = p[1].split(',')
    sp = o.get('sp', '')
    spo(sp)
    out.append(['', str(dn), l, ob, d['lema'], d['oblik'], d['vrsta'], o.get('en', d['en']),
                o.get('zn', d['znacenje']), sp, o.get('nap', '')])
ch = Counter(usedh)
cd = Counter(usedd)
print('hr missing', [n for n in hro if ch[n] == 0])
print('hr dup', [n for n in ch if ch[n] > 1])
print('hr unknown', [n for n in ch if n not in HR])
print('de missing', [n for n in deo if cd[n] == 0])
print('de dup', [n for n in cd if cd[n] > 1])
print('de unknown', [n for n in cd if n not in DE])
hrrows = [r for r in out if r[0]]
derows = sorted([r for r in out if not r[0]], key=lambda r: deo.index(int(r[1])))
with open(K + '05_izlaz.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena\n')
    for r in hrrows + derows:
        f.write('\t'.join(r) + '\n')
print('rows', len(out), 'pairs', sum(1 for r in out if r[0] and r[1]),
      'dopis_hr', sum(1 for r in out if not r[0]), 'dopis_de', sum(1 for r in out if not r[1]))
