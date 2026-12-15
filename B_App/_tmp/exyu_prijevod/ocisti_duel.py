# Čišćenje final/duel_<j>.tsv nakon spajanja (Claudeov pregled):
#   izbacuje pitanje koje je ostalo na hrvatskom (pitanje = izvor ili počinje hrvatskom upitnom riječi),
#   mk: pitanje bez ćirilice; sl/sq: ćirilično slovo zamijenjeno latiničnim.
#   py -X utf8 ocisti_duel.py [--suho]   → final/duel_<j>.tsv (+ .roh kopija prije čišćenja), razlog u _izvjestaj.tsv
import re, sys
from pathlib import Path
import prevedi as p

D = Path(__file__).parent
SUHO = '--suho' in sys.argv
HR_UPIT = re.compile(r'^(Koj[aieuo]\w*|Što|Tko|Gdje|Kada|Zašto|Čime|Čiji\w*|Kakv\w*|Kolik\w*|Kamo|Odakle)\b')
CIR2LAT = str.maketrans('еаорсухкмтвЕАОРСХКМТВ', 'eaopcyxkmtbEAOPCXKMTB')
CIR = re.compile(r'[Ѐ-ӿ]')


def bloki(txt):
    out, cur = [], None
    for l in txt.splitlines():
        if l.startswith('Q\t'):
            cur = [l]; out.append(cur)
        elif cur is not None and l.strip():
            cur.append(l)
    return out


for j in ('sl', 'mk', 'sq'):
    f = D / 'final' / f'duel_{j}.tsv'
    izvor = {r['id']: r for r in p.duel_pitanja(j)}
    ostaje, izbaceno, ispravljeno = [], [], 0
    for b in bloki(f.read_text(encoding='utf-8')):
        _, code, q = b[0].split('\t')[:3]
        hr = p.cisto(izvor[code]['frage']) if code in izvor else ''
        razlog = ''
        if q.strip() == hr.strip():
            razlog = 'pitanje nije prevedeno'
        elif j != 'mk' and HR_UPIT.match(q) and not (j == 'sl' and q.startswith('Kako')):
            razlog = 'pitanje na hrvatskom'
        elif j == 'mk' and not CIR.search(q):
            razlog = 'pitanje latinicom'
        hr_obj = {p.cisto(o['e']) for o in izvor.get(code, {}).get('opt', []) if len(p.cisto(o['e'])) > 25}
        if False and sum(1 for l in b[1:] if l.split('\t')[-1] in hr_obj) >= 2:
            razlog = 'objašnjenja nisu prevedena'
        if razlog:
            izbaceno.append(f'{code}\tpregled\t{razlog}'); continue
        if j != 'mk' and CIR.search('\n'.join(b)):
            b = [l.translate(CIR2LAT) for l in b]; ispravljeno += 1
        ostaje.append('\n'.join(b))
    print(f'{j}: ostaje {len(ostaje)}, izbačeno {len(izbaceno)}, ćirilica ispravljena u {ispravljeno}')
    for x in izbaceno[:12]:
        print('   ', x)
    if not SUHO:
        roh = f.with_suffix('.roh')
        if not roh.exists():
            roh.write_text(f.read_text(encoding='utf-8'), encoding='utf-8')
        f.write_text('\n'.join(ostaje) + '\n', encoding='utf-8')
        iz = D / 'final' / f'duel_{j}_izvjestaj.tsv'
        iz.write_text(iz.read_text(encoding='utf-8').rstrip('\n') + '\n' + '\n'.join(izbaceno) + '\n', encoding='utf-8')
