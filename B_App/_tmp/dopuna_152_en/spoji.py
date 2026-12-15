"""Spajanje: postojeći en-GB popisi (izvoz_152_en.json) + odgovori modela (odgovori/<model>/paket_NN.txt).
Samo čita datoteke. Izlaz: spoj/<sifra>.json – postojeći odgovori (s kodom i pv) + kandidati (novi, nisu u postojećem popisu).
Kandidat koji se po imenu/aliasu poklapa s postojećim odgovorom → njegovi novi aliasi idu u 'novi_aliasi' tog odgovora.
Pokretanje: py -X utf8 _tmp/dopuna_152_en/spoji.py [model ...]   (zadano: gemini)"""
import json, re, sys, glob, unicodedata
from pathlib import Path

OVDJE = Path(__file__).parent


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower().strip())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('ß', 'ss').replace('&', ' and ')
    s = re.sub(r"[’'`´]", '', s)
    s = re.sub(r'[^a-z0-9+#]+', ' ', s).strip()
    s = re.sub(r'^(the|a|an) ', '', s)
    return s


def modeli_odgovori(model):
    po = {}
    for f in sorted(glob.glob(str(OVDJE / 'odgovori' / model / 'paket_*.txt'))):
        t = open(f, encoding='utf-8').read()
        for b in re.findall(r'```json\s*(.*?)```', t, re.S):
            d = json.loads(b)
            if d['question_code'] == '08.01.01':
                continue
            po.setdefault(d['question_code'], []).extend(d['answers'])
    return po


def main():
    modeli = sys.argv[1:] or ['gemini']
    sve = json.loads((OVDJE / 'izvoz_152_en.json').read_text(encoding='utf-8'))
    izlaz = OVDJE / 'spoj'
    izlaz.mkdir(exist_ok=True)
    mo = {m: modeli_odgovori(m) for m in modeli}
    ukupno = {'postojeci': 0, 'kandidati': 0, 'novi_aliasi': 0}
    for q in sve:
        k = q['question_code']
        post = [{'code': a['code'], 'name': a['name'], 'aliases': a['aliases'], 'pv': a['monthly_views'], 'novi_aliasi': []}
                for a in q['answers']]
        kljuc = {}
        for i, a in enumerate(post):
            for s in [a['name']] + a['aliases']:
                kljuc.setdefault(norm(s), i)
        kand, kkljuc = [], {}
        for m in modeli:
            for red in mo[m].get(k, []):
                red = [s for s in red if isinstance(s, str) and s.strip()]
                if not red:
                    continue
                pogodak = next((kljuc[norm(s)] for s in red if norm(s) in kljuc), None)
                if pogodak is not None:
                    a = post[pogodak]
                    poznati = {norm(s) for s in [a['name']] + a['aliases'] + a['novi_aliasi']}
                    for s in red:
                        if norm(s) not in poznati and norm(s) not in kljuc:
                            a['novi_aliasi'].append(s); poznati.add(norm(s))
                    continue
                kp = next((kkljuc[norm(s)] for s in red if norm(s) in kkljuc), None)
                if kp is not None:   # dvojnik među kandidatima – spoji aliase
                    c = kand[kp]
                    for s in red:
                        if norm(s) not in kkljuc:
                            c['aliases'].append(s); kkljuc[norm(s)] = kp
                    c['modeli'] = sorted(set(c['modeli']) | {m})
                    continue
                kand.append({'name': red[0], 'aliases': red[1:], 'modeli': [m]})
                for s in red:
                    kkljuc.setdefault(norm(s), len(kand) - 1)
        for i, c in enumerate(kand):
            c['i'] = i
        out = {'question_code': k, 'question': q['question'], 'note': q['note'], 'postojeci': post, 'kandidati': kand}
        (izlaz / f'{k}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
        ukupno['postojeci'] += len(post)
        ukupno['kandidati'] += len(kand)
        ukupno['novi_aliasi'] += sum(len(a['novi_aliasi']) for a in post)
    print(ukupno)


if __name__ == '__main__':
    main()
