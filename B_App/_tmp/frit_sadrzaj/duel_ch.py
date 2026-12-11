# fr-FR / it-IT duel: švicarska pitanja (chf/chi) → prilagodba Francuskoj / Italiji ili izbacivanje. Samo Haiku 5.5 Batch.
#   py -X utf8 duel_ch.py kandidati | posalji | stanje | preuzmi
import json, os, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent; I = D / 'izvor'
CH = re.compile(r'Schweiz|schweizer|Kanton|SBB|Eidgen|Bundesrat|Franken|CHF|Zürich|Bern\b|Basel|Genf|Luzern|Tessin|Wallis|Graubünden|Romandie|Röstigraben|Nationalrat|Ständerat|Landsgemeinde|Gotthard|Matterhorn|Jungfrau|Eiger|Rigi|Pilatus|Säntis|Vierwaldstätter|Zürichsee|Bodensee|Genfersee|Lago Maggiore|Lugano|Locarno|Zermatt|St\. Moritz|Davos|Swiss|Migros|Coop|Postauto|Super League|Nati\b|Rösti|Fondue|Raclette|Toblerone|Rivella|Ovomaltine|Appenzell|Emmental|Gruyère|Sechseläuten|Fasnacht|Bundesfeier|1\. August|Rütli|Tell\b|Helvet|Swatch|Rolex|Nestlé|Lindt|Kantonal|Gemeinde', re.I)
CILJ = {'chf': ('fr-FR', 'French as spoken in France', 'France', 'French'), 'chi': ('it-IT', 'Italian as spoken in Italy', 'Italy', 'Italian')}
PAKET = 10
def ucitaj():
    S = json.load(open(I / 'duel_struktura.json', encoding='utf-8'))
    akt = sorted({r['id'] for r in S if r['aktiv']})
    T = {s: {r['code']: r for r in json.load(open(I / f'duel_{s}.json', encoding='utf-8'))} for s in ('chd', 'chf', 'chi')}
    R = {r['code']: r['richtig'] for r in S}
    return akt, T, R
def kandidati():
    akt, T, R = ucitaj()
    k = [i for i in akt if any(CH.search((T['chd'].get(c) or {}).get('text') or '') for c in [i] + [f'{i}-{n}' for n in range(1, 5)])]
    return k, T, R
def stavka(i, s, T, R):
    q = T[s][i]; o = [T[s].get(f'{i}-{n}', {}).get('text') for n in range(1, 5)]
    tocno = [n for n in range(1, 5) if R.get(f'{i}-{n}')]
    return f"ID {i}\nQ: {q['text']}\n" + ''.join(f"{n}: {o[n-1]}\n" for n in range(1, 5)) + f"CORRECT: {tocno[0] if tocno else '?'}\nEXPL: {q.get('erklaerung') or ''}\n"
UPUTA = """You adapt multiple-choice quiz questions written for Swiss players ({src}) into questions for players in {land}, in {jez}.
For EACH item decide:
- K = keep: the question does not depend on Switzerland (e.g. Swiss brands or dishes known everywhere, general knowledge). The text will only be converted to {jez2} wording by us.
- A = adapt: the question is about Switzerland (cantons, Swiss cities, SBB, Federal Council, Swiss lakes, Swiss customs, Swiss shops…). Rewrite it as the equivalent question about {land}: same difficulty, exactly 4 options, exactly one correct, facts must be TRUE. Write everything in {jez}.
- D = drop: it cannot be adapted sensibly.
Output format, one line per item, fields separated by TAB, nothing else:
ID<TAB>K
ID<TAB>D
ID<TAB>A<TAB>question<TAB>option1<TAB>option2<TAB>option3<TAB>option4<TAB>number of correct option (1-4)<TAB>short explanation
"""
def zahtjevi():
    k, T, R = kandidati()
    for s, (g, jez, land, jez2) in CILJ.items():
        ids = [i for i in k if i in T[s]]
        for n in range(0, len(ids), PAKET):
            dio = ids[n:n + PAKET]
            t = UPUTA.format(src='Swiss ' + ('French' if s == 'chf' else 'Italian'), land=land, jez=jez, jez2=jez2) + '\nItems:\n\n' + '\n'.join(stavka(i, s, T, R) for i in dio)
            yield {'custom_id': f'{s}__{n // PAKET:03d}', 'params': {'model': 'claude-haiku-5-5', 'max_tokens': 4000, 'thinking': {'type': 'disabled'},
                   'messages': [{'role': 'user', 'content': t}]}}
def klijent():
    import anthropic
    return anthropic.Anthropic(api_key=(Path(os.path.expanduser('~')) / '.anthropic_wieweit_key').read_text().strip())
a = sys.argv[1]
if a == 'kandidati':
    z = list(zahtjevi()); zn = sum(len(x['params']['messages'][0]['content']) for x in z)
    print(len(z), 'zahtjeva,', zn, 'znakova ≈', zn // 3.5, 'tokena ulaz')
elif a == 'posalji':
    b = klijent().messages.batches.create(requests=list(zahtjevi())); (D / 'duel_batch_id.txt').write_text(b.id); print(b.id)
elif a == 'stanje':
    b = klijent().messages.batches.retrieve((D / 'duel_batch_id.txt').read_text().strip()); print(b.processing_status, b.request_counts)
elif a == 'preuzmi':
    out, uk = {}, [0, 0]
    for r in klijent().messages.batches.results((D / 'duel_batch_id.txt').read_text().strip()):
        if r.result.type != 'succeeded': out[r.custom_id] = None; continue
        m = r.result.message; out[r.custom_id] = ''.join(b.text for b in m.content if b.type == 'text')
        uk[0] += m.usage.input_tokens; uk[1] += m.usage.output_tokens
    (D / 'duel_izlaz.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(uk, f"{(uk[0] * 0.05 + uk[1] * 0.25) / 1e6:.4f} $", sum(v is None for v in out.values()), 'neuspjelih')
