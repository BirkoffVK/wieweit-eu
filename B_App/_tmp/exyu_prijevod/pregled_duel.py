# Pregled final/duel_<j>.tsv: miješana pisma, njemački i hrvatski ostaci.
#   py -X utf8 pregled_duel.py            → ispis sumnjivih redaka po jeziku
import re, sys
from pathlib import Path

D = Path(__file__).parent
CIR = re.compile(r'[Ѐ-ӿ]')
LAT = re.compile(r'[A-Za-zčćšžđČĆŠŽĐ]{3,}')
NJEM = re.compile(r'\b(Impressum|Kita|Bahnhof|Gymnasium|Abitur|Bundesland|Landkreis|Stammtisch|Feierabend|Brotzeit|Weißwurst|Brezel|Schnitzel|Kindergeld|Rathaus|Gemeinde|Verein|Tschüss|Servus|Grüezi|ß|ä|ö|ü)', re.I)
HR = re.compile(r'\b(što|koji|koja|koje|kojem|nije|jest|hrvatsk\w*|općin\w*|žup\w*|tko|gdje|zašto|kako)\b', re.I)


def provjeri(j):
    f = D / 'final' / f'duel_{j}.tsv'
    if not f.exists():
        print(j, 'nema datoteke'); return
    n = 0
    for i, l in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        polja = l.split('\t')
        tekst = ' '.join(polja[2:]) if polja[0] == 'Q' else ' '.join(polja[2:])
        razlog = []
        if j == 'mk':
            lat = [w for w in LAT.findall(tekst) if not re.fullmatch(r'[A-Z][a-z]?\d*|[A-Z0-9]+', w)]
            if lat:
                razlog.append('latinica: ' + ' '.join(lat[:5]))
        elif CIR.search(tekst):
            razlog.append('ćirilica')
        m = NJEM.search(tekst)
        if m:
            razlog.append('njemački: ' + m.group(0))
        if j in ('sl', 'sq'):
            h = HR.findall(tekst)
            if h:
                razlog.append('hrvatski?: ' + ' '.join(h[:3]))
        if razlog:
            n += 1
            print(f'{j}\t{i}\t{"; ".join(razlog)}\t{l[:160]}')
    print(f'# {j}: {n} sumnjivih', file=sys.stderr)


for j in (sys.argv[1:] or ['sl', 'mk', 'sq']):
    provjeri(j)
