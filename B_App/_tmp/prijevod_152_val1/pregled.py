# Claudeova provjera spojeno.json: miješana pisma (bg/el), hrvatska slova u tr/nl/ro, test pomaka, bg/el nazivi samo latinicom.
#   py -X utf8 pregled.py            – izvještaj
#   py -X utf8 pregled.py popravi    – miješana pisma: latinična slova istog izgleda → ćirilica / grčko (zapisuje spojeno.json)
import json, re, sys, difflib, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
src = {r['code']: r for r in json.load(open(D / 'izvor' / 'en.json', encoding='utf-8'))}
sp = json.load(open(D / 'spojeno.json', encoding='utf-8'))
CIR, GRC, LAT = '[Ѐ-ӿ]', '[Ͱ-Ͽἀ-῿]', '[A-Za-z]'
L2C = dict(zip('aeopcxyKMHTBAEOPCXk', 'аеорсхуКМНТВАЕОРСХк'))
L2G = dict(zip('aoeikntuvxyABEHIKMNOPTXYZ', 'αοεικντυνχυΑΒΕΗΙΚΜΝΟΡΤΧΥΖ'))
C2G = dict(zip('аеорсхуКМНТВАЕОРСХкиτ', 'αεορσχυΚΜΝΤΒΑΕΟΡΣΧκιτ'))


def popravi_rijec(j, w):
    if j == 'bg' and re.search(CIR, w) and re.search(LAT, w):
        return ''.join(L2C.get(c, c) for c in w)
    if j == 'el':
        if re.search(GRC, w) and re.search(LAT, w):
            w = ''.join(L2G.get(c, c) for c in w)
        if re.search(GRC, w) and re.search(CIR, w):
            w = ''.join(C2G.get(c, c) for c in w)
    return w


def popravi_tekst(j, t):
    return ' '.join(popravi_rijec(j, w) for w in str(t).split(' '))


def n(t):
    t = unicodedata.normalize('NFKD', (t or '').lower())
    return ''.join(c for c in t if not unicodedata.combining(c))


if len(sys.argv) > 1 and sys.argv[1] == 'popravi':
    br = 0
    for c, v in sp.items():
        if v.get('frage'):
            for j in ('bg', 'el'):
                novo = popravi_tekst(j, v['frage'][j])
                br += novo != v['frage'][j]; v['frage'][j] = novo
        for k, a in v['ant'].items():
            for j in ('bg', 'el'):
                novo = [popravi_tekst(j, t) for t in a[j]]
                br += novo != a[j]; a[j] = novo
    json.dump(sp, open(D / 'spojeno.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('popravljeno', br)
    sys.exit()

mijes, hr, pomak, lat_bg, lat_el, isto_bg = [], [], [], [], [], []
for c, r in src.items():
    ant = r['ant']
    for i, a in enumerate(ant):
        t = sp.get(c, {}).get('ant', {}).get(a[0])
        if not t:
            continue
        for j in ('bg', 'el'):
            for x in t[j]:
                for w in str(x).split():
                    if (j == 'bg' and re.search(CIR, w) and (re.search(LAT, w) or re.search(GRC, w))) or \
                       (j == 'el' and re.search(GRC, w) and (re.search(LAT, w) or re.search(CIR, w))):
                        mijes.append(f'{a[0]}\t{j}\t{x}')
        for j in ('tr', 'nl', 'ro'):
            for x in t[j]:
                if re.search('[čćđžšČĆĐŽŠ]', str(x)) and not re.search('[čćđžš]', a[1].lower()):
                    hr.append(f'{a[0]}\t{j}\t{x}\t(en {a[1]})')
        # pomak: nl/ro naziv sličniji susjednom engleskom nazivu nego svom
        if 0 < i < len(ant) - 1:
            for j in ('nl', 'ro'):
                x = n(t[j][0])
                s0 = difflib.SequenceMatcher(None, x, n(a[1])).ratio()
                s1 = max(difflib.SequenceMatcher(None, x, n(ant[i - 1][1])).ratio(), difflib.SequenceMatcher(None, x, n(ant[i + 1][1])).ratio())
                if s1 > 0.85 and s0 < 0.5:
                    pomak.append(f'{a[0]}\t{j}\t{t[j][0]}\t(en {a[1]})')
        if not re.search(CIR, t['bg'][0]):
            lat_bg.append(a[0])
            if n(t['bg'][0]) == n(a[1]):
                isto_bg.append(a[0])
        if not re.search(GRC, t['el'][0]):
            lat_el.append(a[0])
print('miješana pisma', len(mijes)); [print('  ', x) for x in mijes[:15]]
print('hrvatska slova u tr/nl/ro', len(hr)); [print('  ', x) for x in hr]
print('mogući pomak', len(pomak)); [print('  ', x) for x in pomak[:30]]
print('bg naziv bez ćirilice', len(lat_bg), '(isto kao engleski', len(isto_bg), ') · el naziv bez grčkog', len(lat_el))
json.dump({'lat_bg': lat_bg, 'lat_el': lat_el}, open(D / 'latinica_bg_el.json', 'w', encoding='utf-8'))
