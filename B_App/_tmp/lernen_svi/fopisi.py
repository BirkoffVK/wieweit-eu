# Opisi (F) ponovno: glavni prijevod (lern.py) uzeo je STARE njemačke opise (izvor izvezen prije upisa novih 14. 12.).
# Ovdje se samo opisi prevode iz NOVIH jednostavnih opisa (de + en iz baze, izvor/fragen_novo.json), Haiku Batch, 100 po zahtjevu.
# Izlaz: izlaz/<jezik>__fnew_NNN.tsv – sastavi.py ih čita zadnje (imaju prednost za F).
#   py -X utf8 fopisi.py posalji [--da] [jezici…]
import json, sys, datetime
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lern, sastavi  # noqa: E402

D = lern.D
NOVO = json.loads((D / 'izvor' / 'fragen_novo.json').read_text(encoding='utf-8'))
VEL = 100
UPUTA = '''You translate short word descriptions for a vocabulary game for language learners into {JEZIK}. The player reads the description and picks the right word out of four.
For each line you get: id, the TARGET word in {JEZIK} (the answer), the German description and the same description in English.
Write the description in {JEZIK}:
- same content as the German/English, simple words and short simple sentences (learner level A1–B1), natural {JEZIK}, not word-for-word;
- it must NOT contain the target word, any form of it or a word with the same root (use another word or "this", "it");
- IMPORTANT: check every line – the target word or a word from the same family must not appear (earlier attempts failed exactly here);
- keep a blank ___ if the German has one;
- if the target word is empty, just translate the description.
Output ONLY one line per input line, in input order: F<TAB><id><TAB><description>. Real TAB characters, no comments, never stop early.'''


def zahtjevi(jezici, samo=False):
    req = []
    for jez in jezici:
        ime = lern.JEZIK[jez][0]
        wo = {w['kod']: w['lema'] for w in sastavi.obradi(jez)[0]}
        if samo:                       # samo opisi s greškom (tražena riječ u opisu, njemački, nema)
            red = sastavi.citaj_izlaz(jez); ob = sastavi.obradi(jez)
            kr = {f['frage_id'] for f in ob[2] if f.get('korijen')}
            ok = {f['frage_id'] for f in ob[2]}
            lista = [x for x in NOVO if x['frage_id'] in kr or x['frage_id'] not in ok]
        else:
            lista = NOVO
        redovi = [f"{x['frage_id']}\t{wo.get(x['kod'], '')}\t{x['de']}\t{x['en'] or ''}" for x in lista]
        for i in range(0, len(redovi), VEL):
            son = '--sonnet' in sys.argv
            req.append({'custom_id': f'{jez}__{"fnewzz" if son else "fnewz" if samo else "fnew"}_{i // VEL + 1:03d}', 'params': {
                'model': lern.SONNET if son else lern.HAIKU, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                **({} if son else {'thinking': {'type': 'disabled'}}),
                'system': UPUTA.replace('{JEZIK}', ime),
                'messages': [{'role': 'user', 'content': 'id<TAB>target<TAB>German<TAB>English\n' + '\n'.join(redovi[i:i + VEL])}]}})
    return req


def posalji(a):
    jez = [x for x in a if x in lern.JEZIK] or list(lern.JEZIK)
    req = zahtjevi(jez, '--samo' in a)
    tu = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req) / 3
    ti = sum(r['params']['messages'][0]['content'].count('\n') for r in req) * 45
    usd = tu / 1e6 * 0.05 + ti / 1e6 * 0.25
    if '--sonnet' in a:
        usd = tu / 1e6 * 1.0 + ti * 2 / 1e6 * 5.0
    print(f'{len(req)} zahtjeva ≈ {tu / 1e6:.1f} M ulaz + {ti / 1e6:.1f} M izlaz ≈ {usd:.2f} $')
    if '--da' not in a:
        return
    import anthropic
    c = anthropic.Anthropic(api_key=lern.kljuc())
    st = lern.stanje_dat()
    for i in range(0, len(req), 2000):
        b = c.messages.batches.create(requests=req[i:i + 2000])
        st.append({'id': b.id, 'ime': f'fnew_{datetime.datetime.now():%Y%m%d_%H%M}_{i // 2000 + 1}', 'zahtjeva': len(req[i:i + 2000]),
                   'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
        print('Poslano:', b.id)
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    posalji(sys.argv[2:] if sys.argv[1:2] == ['posalji'] else sys.argv[1:])
