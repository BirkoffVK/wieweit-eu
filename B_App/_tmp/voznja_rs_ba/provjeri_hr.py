# Skriptna provjera: hrvatske riječi koje su ostale u sr/bs nazivima i tekstovima pitanja (final/). Aliasi se ne provjeravaju (hr oblik smije ostati alias).
#   py -X utf8 provjeri_hr.py
import json, re, sys
from pathlib import Path
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
ZAJEDNO = r'tisuć|kemij|kemijsk|nogomet|zrakoplov|tjed[na]|povijes|sustav|obitelj|glazb|kazališ|sveučiliš|računal|tvornic|točn|ljekarn|kruh|vlak|kolodvor|odvjetnik|tipkovnic|zaslon|žarulj|perilic|hladnjak|kuhal|\bkava\b|rajčic|krumpir|žlic|\bštakor|\btko\b|\bšto\b|europ|nadnevak|ravnatelj|knjižnic|stroj'
SR = ZAJEDNO + r'|ije|\bmje|mlje|vje[^r]|\bdje|\bsje|ljet|bjel|cvjet|\bcijev|\bpje|\btje|\bnje[gm]u'
PRAVILA = {'sr-RS': ('sr', re.compile(SR, re.I)), 'bs-BA': ('bs', re.compile(ZAJEDNO, re.I))}
for g, (jez, rx) in PRAVILA.items():
    k = {t: json.loads((D / 'final' / g / f'{t}.json').read_text(encoding='utf-8')) for t in ('katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text')}
    akt = {r['code'] for r in k['katalog_antworten'] if r['status'] == 'Aktivno'}
    nalazi = [(r['code'], r['frage']) for r in k['katalog_fragen_text'] if r['sprache'] == jez and rx.search(r['frage'])]
    nalazi += [(r['code'], r['name']) for r in k['katalog_antworten_text'] if r['sprache'] == jez and r['code'] in akt and rx.search(r['name'] or '')]
    c = Counter(m.group(0).lower() for _, t in nalazi for m in rx.finditer(t))
    (D / f'provjera_hr_{g}.txt').write_text('\n'.join(f'{a}\t{b}' for a, b in nalazi) + '\n', encoding='utf-8')
    print(f'{g}: {len(nalazi)} redaka · ' + ', '.join(f'{a} {b}' for a, b in c.most_common(40)))
