# Pregled vala 2 (es, pt, brp): test pomaka, strana slova, miješanje es/pt
import json, re, difflib, unicodedata, sys
src = json.load(open('izvor/en.json', encoding='utf-8')); sp = json.load(open('spojeno.json', encoding='utf-8'))
def n(t): return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
sim = lambda a, b: difflib.SequenceMatcher(None, n(a), n(b)).ratio()
STRANA = re.compile(r'[čćđšžłőűßøåæœČĆĐŠŽŁ]')
pom, slova, mjes = [], [], []
for r in src:
    A = r['ant']
    for i, a in enumerate(A):
        t = sp[r['code']]['ant'][a[0]]
        for j in ('es', 'pt', 'brp'):
            v = t[j][0]
            # pomak: prijevod sličniji susjedu nego svom
            own = sim(v, a[1])
            for k in (i - 1, i + 1):
                if 0 <= k < len(A) and sim(v, A[k][1]) > 0.85 and own < 0.5:
                    pom.append((a[0], j, a[1], v, A[k][1]))
            if STRANA.search(v) and not STRANA.search(a[1] + ' '.join(a[2] or [])):
                slova.append((a[0], j, a[1], v))
            if j == 'es' and re.search(r'[ãõçê]', v) and not re.search(r'[ãõçê]', a[1]): mjes.append((a[0], j, a[1], v))
            if j != 'es' and re.search(r'ñ', v) and 'ñ' not in a[1]: mjes.append((a[0], j, a[1], v))
print('pomak', len(pom)); [print(' ', *x) for x in pom]
print('strana slova', len(slova)); [print(' ', *x) for x in slova]
print('es/pt miješano', len(mjes)); [print(' ', *x) for x in mjes]
