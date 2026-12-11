# Provjere jezika nad final/: ćirilica, jat (sr), ekavica (bs), hrvatske riječi. Ispis: provjera/<jez>_jezik.tsv
import json, re, collections, importlib.util
from pathlib import Path

D = Path(__file__).parent
s = importlib.util.spec_from_file_location('l', D / 'lern.py'); L = importlib.util.module_from_spec(s); s.loader.exec_module(L)
TOK = re.compile(r'[A-Za-zČĆĐŠŽčćđšž]+')
CIR = re.compile(r'[Ѐ-ӿ]')


def tekstovi(jez):
    w = json.loads((D / 'final' / f'{jez}_woerter.json').read_text(encoding='utf-8'))
    sa = json.loads((D / 'final' / f'{jez}_saetze.json').read_text(encoding='utf-8'))
    fr = json.loads((D / 'final' / f'{jez}_fragen.json').read_text(encoding='utf-8'))
    out = []
    for x in w:
        out.append(('W', x['kod'], 'anzeige', x['anzeige']))
        out.append(('W', x['kod'], 'lema', x['lema']))
        if x['napomena']:
            out.append(('W', x['kod'], 'napomena', x['napomena']))
    for x in sa:
        out.append(('S', x['satz_id'], 'satz', x['satz']))
        out.append(('S', x['satz_id'], 'ablenker', ' '.join(a['form'] for a in x['ablenker'])))
    for x in fr:
        out.append(('F', x['frage_id'], 'text', x['text']))
    return out


hr_vok = collections.Counter()
for r in L.W.values():
    hr_vok.update(t.lower() for t in TOK.findall(r['anzeige']))
for rows in L.S.values():
    for r in rows:
        hr_vok.update(t.lower() for t in TOK.findall(r['satz']))
for rows in L.F.values():
    for r in rows:
        hr_vok.update(t.lower() for t in TOK.findall(r['text']))

NE_JAT = {'nije', 'pije', 'bije', 'vije', 'lije', 'šije', 'krije', 'mije', 'grije', 'ranije', 'kasnije', 'više', 'manje', 'dalje', 'bolje',
          'gore', 'je', 'jer', 'jedan', 'jedna', 'jedno', 'jest', 'jesti', 'jezik', 'jezero', 'jesen', 'jelo', 'jaje', 'zdravlje', 'zemlje',
          'vreme', 'polje', 'more', 'mesto', 'pre', 'posle', 'pored', 'gde'}
for jez in ('sr', 'bs'):
    T = tekstovi(jez)
    vok = collections.Counter(t.lower() for *_, x in T for t in TOK.findall(x))
    nal = []
    for v, i, polje, x in T:
        if CIR.search(x):
            nal.append(f'{v}\t{i}\tćirilica\t{polje}: {x}')
        m = L.HR_RIJECI.search(x)
        if m:
            nal.append(f'{v}\t{i}\thr riječ ({m.group(0)})\t{polje}: {x}')
        for t in TOK.findall(x):
            tl = t.lower()
            if jez == 'sr' and tl not in NE_JAT:
                for a, b in (('ije', 'e'), ('je', 'e')):
                    if a in tl:
                        kand = tl.replace(a, b, 1)
                        if vok.get(kand, 0) >= 2 and kand != tl:
                            nal.append(f'{v}\t{i}\tjat ({t} → {kand}?)\t{polje}: {x}'); break
            if jez == 'bs' and tl not in hr_vok and vok.get(tl, 0) < 5:
                for a, b in (('e', 'ije'), ('e', 'je')):
                    if a in tl:
                        kand = tl.replace(a, b, 1)
                        if hr_vok.get(kand, 0) >= 2:
                            nal.append(f'{v}\t{i}\tekavica ({t} → {kand}?)\t{polje}: {x}'); break
    (D / 'provjera' / f'{jez}_jezik.tsv').write_text('\n'.join(nal) + '\n', encoding='utf-8')
    print(jez, dict(collections.Counter(re.sub(r' \(.*', '', l.split('\t')[2]) for l in nal)))
