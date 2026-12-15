# Pregled vala 3: pomak, tuđa slova po jeziku, miješana pisma u riječi, ćirilični jezici bez ćirilice
import json, re, difflib, unicodedata, sys, collections
src = json.load(open('izvor/en.json', encoding='utf-8')); sp = json.load(open('spojeno.json', encoding='utf-8'))
J = json.loads(re.search(r"JEZICI = (\[.*\])", open('prevedi.py', encoding='utf-8').read()).group(1).replace("'", '"'))
def n(t): return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
sim = lambda a, b: difflib.SequenceMatcher(None, n(a), n(b)).ratio()
CIR = re.compile('[Ѐ-ӿ]'); LAT = re.compile('[A-Za-zÀ-ɏ]')
NE = {'pl': 'čšžđřěůťďňľĺŕ', 'cs': 'ćđłąężźőűľĺŕ', 'sk': 'ćđłąężźőűřěů', 'hu': 'čćđšžłąężźřěůťďňľ',
      'sv': 'čćđšžæøðþ', 'nb': 'čćđšžäöðþ', 'da': 'čćđšžäöðþ', 'fi': 'čćđžæøðþ', 'is': 'čćđšžäø',
      'et': 'ćđčłąęāēīņ', 'lv': 'ćđõäöüąęėįů', 'lt': 'ćđõäöüāēīķļņģ', 'ga': 'čćđšžäöüøåħġċż', 'mt': 'čćđšžäöüøåáíóú',
      'et': 'čćđæøðþ', 'lv': 'ćđäöüõæøðþ', 'lt': 'ćđäöüõæø', 'ga': 'čćđšžäöüæø', 'mt': 'čćđšžäöüæø', 'az': 'čćđšžæø'}
CIRJ = {'uk', 'ru'}; ARM = re.compile('[԰-֏]'); GEO = re.compile('[Ⴀ-ჿ]'); GRC = re.compile('[Ͱ-Ͽ]')
pom, tuda, mjes, bezpisma = [], [], [], collections.Counter()
lat_cir = {}
for r in src:
    A = r['ant']
    for i, a in enumerate(A):
        t = sp[r['code']]['ant'][a[0]]; izv = a[1] + ' ' + ' '.join(a[2] or [])
        for j in J:
            v = t[j][0]
            own = sim(v, a[1])
            for k in (i - 1, i + 1):
                if 0 <= k < len(A) and sim(v, A[k][1]) > 0.85 and own < 0.5: pom.append((a[0], j, a[1], v, A[k][1]))
            if j in NE:
                s = [c for c in v.lower() if c in NE[j] and c not in izv.lower()]
                if s: tuda.append((a[0], j, a[1], v))
                if CIR.search(v): mjes.append((a[0], j, a[1], v))
            for x in t[j]:
                for w in re.findall(r'\w+', x):
                    if sum(bool(R.search(w)) for R in (CIR, LAT, ARM, GEO, GRC)) > 1: mjes.append((a[0], j, a[1], x)); break
                if j != 'ru' and CIR.search(x) or j in ('ru', 'az') and (ARM.search(x) or GEO.search(x)) or j == 'hy' and GEO.search(x) or j == 'ka' and ARM.search(x):
                    mjes.append((a[0], j, a[1], x))
            if j in CIRJ and not CIR.search(v): bezpisma[j] += 1; lat_cir.setdefault(j, []).append(a[0])
            if j == 'hy' and not ARM.search(v): bezpisma[j] += 1; lat_cir.setdefault(j, []).append(a[0])
            if j == 'ka' and not GEO.search(v): bezpisma[j] += 1; lat_cir.setdefault(j, []).append(a[0])
print('pomak', len(pom)); [print(' ', *x) for x in pom[:40]]
print('tuđa slova', len(tuda)); [print(' ', *x) for x in tuda[:80]]
mjes = list(dict.fromkeys(mjes)); print('miješano pismo', len(mjes)); [print(' ', *x) for x in mjes[:200]]
print('bez svog pisma', dict(bezpisma))
json.dump(lat_cir, open('bez_pisma.json', 'w', encoding='utf-8'))
