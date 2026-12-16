# Usporedba Claudeovih dopuna (odgovori/claude/<šifra>.txt, „naziv|alias|…“) s postojećim odgovorima iz baze (izvoz.json).
# Ispisuje po pitanju: postojećih, predloženih, novih (bez podudaranja naziva/aliasa nakon normalizacije); --popis ispisuje nove.
import json, sys, glob, re, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
reg = Path(sys.argv[1]); popis = '--popis' in sys.argv
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"^(il|lo|la|i|gli|le|l')\s*", '', s); return re.sub(r'[^a-z0-9+#]+', ' ', s).strip()
iz = {q['question_code']: q for q in json.load(open(reg / 'izvoz.json', encoding='utf-8'))}
uk = [0, 0, 0]
for f in sorted(glob.glob(str(reg / 'odgovori/claude/*.txt'))):
    c = Path(f).stem
    if c not in iz: continue
    ima = set()
    for a in iz[c]['answers']: ima |= {norm(x) for x in [a['name']] + (a.get('aliases') or [])}
    pred = [l.split('|') for l in Path(f).read_text(encoding='utf-8').splitlines() if l.strip()]
    novo = [p for p in pred if not any(norm(x) in ima for x in p)]
    uk[0] += len(iz[c]['answers']); uk[1] += len(pred); uk[2] += len(novo)
    print(f"{c}  postoji {len(iz[c]['answers']):4}  predloženo {len(pred):4}  novo {len(novo):4}  {iz[c]['question'][:50]}")
    if popis: print('   ', ' · '.join(p[0] for p in novo))
print('UKUPNO postoji', uk[0], 'predloženo', uk[1], 'novo', uk[2])
