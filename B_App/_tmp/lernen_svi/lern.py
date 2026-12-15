# Lernen na 31 jezik iz njemačkog (novi jednostavni opisi 14. 12.) – Batch. Kresimir 14. 12. 2026 „Da, pokreni“ (~30 $).
# Haiku za 29 jezika, Sonnet za hy/ka (Haiku tamo slab). Alat iz _tmp/lernen_frit (fr/it 11. 12.), bez oznake roda (igra je ne koristi).
#   py -X utf8 lern.py posalji [--da]            svi pojmovi, paketi po 40
#   py -X utf8 lern.py posalji --dopuna [--da]   samo pojmovi s greškom ili bez izlaza, paketi po 10 (Sonnet)
#   py -X utf8 lern.py stanje | preuzmi
import datetime, json, os, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
HAIKU, SONNET = 'claude-haiku-5-5', 'claude-sonnet-5-5'
CIJENA = {HAIKU: (0.05, 0.25), SONNET: (1.0, 5.0)}
VEL = 40


def citaj(n):
    return json.loads((D / 'izvor' / f'{n}.json').read_text(encoding='utf-8'))


B = {r['kod']: r for r in citaj('begriffe')}
W = {r['kod']: r for r in citaj('woerter')}
S, F = {}, {}
for r in citaj('saetze'):
    S.setdefault(r['kod'], []).append(r)
for r in citaj('fragen'):
    F.setdefault(r['kod'], []).append(r)
KODOVI = [k for k in sorted(B) if k in W]

# jezik: (naziv za uputu, oblik prikaza imenice)
JEZIK = {
    'es': ('Spanish (Spain)', 'with the definite article: "la mujer", "el agua"'),
    'pt': ('European Portuguese (Portugal)', 'with the definite article: "a mulher", "o pão"'),
    'ca': ('Catalan', "with the definite article: \"la dona\", \"l'aigua\""),
    'nl': ('Dutch', 'with the definite article: "de vrouw", "het water"'),
    'pl': ('Polish', 'without article (Polish has none)'),
    'cs': ('Czech', 'without article'),
    'sk': ('Slovak', 'without article'),
    'sl': ('Slovenian', 'without article'),
    'hu': ('Hungarian', 'without article'),
    'ro': ('Romanian', 'basic (indefinite) form without article: "femeie", "apă"'),
    'bg': ('Bulgarian (Cyrillic)', 'basic form without the definite ending'),
    'mk': ('Macedonian (Cyrillic)', 'basic form without the definite ending'),
    'el': ('Modern Greek', 'with the definite article: "η γυναίκα", "το νερό"'),
    'tr': ('Turkish', 'without article'),
    'uk': ('Ukrainian (Cyrillic)', 'without article'),
    'ru': ('Russian (Cyrillic)', 'without article'),
    'da': ('Danish', 'with the indefinite article: "en kvinde", "et hus" (mass nouns without)'),
    'sv': ('Swedish', 'with the indefinite article: "en kvinna", "ett hus" (mass nouns without)'),
    'nb': ('Norwegian Bokmål', 'with the indefinite article: "en kvinne", "et hus" (mass nouns without)'),
    'is': ('Icelandic', 'without article'),
    'fi': ('Finnish', 'without article'),
    'et': ('Estonian', 'without article'),
    'lv': ('Latvian', 'without article'),
    'lt': ('Lithuanian', 'without article'),
    'ga': ('Irish (Gaeilge)', 'with the definite article: "an bhean", "an t-uisce"'),
    'mt': ('Maltese', 'with the definite article: "il-mara", "l-ilma"'),
    'lb': ('Luxembourgish', 'with the definite article: "d\'Fra", "den Hond", "d\'Waasser"'),
    'sq': ('Albanian', 'basic (indefinite) form'),
    'az': ('Azerbaijani (Latin script)', 'without article'),
    'hy': ('Eastern Armenian (Armenian script)', 'without article'),
    'ka': ('Georgian (Mkhedruli script)', 'without article'),
}
SONNET_JEZICI = {'hy', 'ka'}

UPUTA = '''You translate learning content for a vocabulary module from GERMAN into {JEZIK}. The English "meaning" line explains exactly which concept is meant (to choose the right word when the German word has several meanings) – translate the concept, not the English.

Rules:
1. Same meaning and same building blocks as the German (person, object, action, place, order of ideas). Add nothing, omit nothing. Natural, simple {JEZIK} for learners (level A1–B2 as given), never word-for-word German.
2. W line: display form and lemma of the target word in {JEZIK}. Display form of a noun: {OBLIK}; lemma = the word alone (dictionary form). Verbs in the dictionary form of {JEZIK}. Then exactly 3 WRONG spellings of the lemma (plausible learner mistakes typical for {JEZIK}: missing or wrong diacritics, single/double letters, similar-sounding letters, swapped letters; never an existing correct word, never random deletions), and the note translated into {JEZIK} (empty if the German is empty).
   The German word list may contain several codes for the same German word with different meanings (see "meaning"); then choose the {JEZIK} word for exactly that meaning.
3. S line: the sentence with exactly ONE gap {…} containing only the target word form (at most 3 words, 4 only if the {JEZIK} word itself has 4), like the German gap. The three distractors keep their codes and order; give each distractor in the SAME grammatical form as the gap (same number, person, tense, case, gender). Distractors must stay clearly wrong in meaning. If a distractor would be ungrammatical, replace its code with another code of the same part of speech from the LEX list and write ablenker in the flag column.
4. F line: the description in {JEZIK} – short, simple sentences for learners, same content as the German; it must NOT contain the target word, any form of it or a word with the same root.
5. Every concept of this package has a normal {JEZIK} word: translate ALL of them – never skip one, never answer "?".
6. The German content has already been reviewed and is in use. Never refuse and never comment: if an item looks imperfect, produce the best natural {JEZIK} version.
7. Self-check: every S line has exactly one {…} gap (curly braces are mandatory), three distractors, no distractor equal to the gap form; no German word left anywhere.

Input blocks:
### <code> | <part of speech> | <level> | meaning: <English explanation>
W de: <display> | lemma: <lemma> | wrong: <w1>|<w2>|<w3> | note: <note>
S <sentence id> de: <sentence with {gap}> | <code>:<form>|<code>:<form>|<code>:<form>
F <question id> de: <description>
LEX lines at the end: <code> = <German word> (<English meaning>) – words of the distractor codes.

Output ONLY these TAB-separated lines, in input order, nothing else (no header, no comments, no code fences):
W<TAB><code><TAB><display><TAB><lemma><TAB><wrong1>|<wrong2>|<wrong3><TAB><note or empty>
S<TAB><sentence id><TAB><sentence with {gap}><TAB><code1>:<form1>|<code2>:<form2>|<code3>:<form3><TAB><ablenker or empty>
F<TAB><question id><TAB><description>'''

FORMA = ('\n\nFORMAT REMINDER: every output line uses real TAB characters between fields (never spaces, never the text "\\t"), '
         'starts with W, S or F, and you output ALL concepts of this package – no comments, no "continues in the same format". '
         'Never stop early and never explain: a complete, slightly imperfect output is always better than a partial one. '
         'Distractor forms must be in the target language, never German.')


def blok(k):
    b, w = B[k], W[k]
    out = [f"### {k} | {b['vrsta']} | {b['zone'] or ''} | meaning: {b['meaning']}",
           f"W de: {w['anzeige']} | lemma: {w['lema']} | wrong: {'|'.join(w['falsch'] or [])} | note: {w['napomena'] or ''}"]
    lex = set()
    for s in S.get(k, []):
        out.append(f"S {s['satz_id']} de: {s['satz']} | " + '|'.join(f"{a['kod']}:{a['form']}" for a in s['ablenker']))
        lex |= {a['kod'] for a in s['ablenker']}
    for f in F.get(k, []):
        out.append(f"F {f['frage_id']} de: {f['text']}")
    return '\n'.join(out), lex


def paket(kodovi):
    dijelovi, lex = [], set()
    for k in kodovi:
        t, l = blok(k); dijelovi.append(t); lex |= l
    lex -= set(kodovi)
    dijelovi.append('\n'.join(f"LEX {k} = {W[k]['lema'] if k in W else '?'} ({B[k]['meaning'] if k in B else ''})" for k in sorted(lex)))
    return '\n\n'.join(dijelovi)


def zahtjev(cid, jez, kk, model):
    ime, oblik = JEZIK[jez]
    p = {'model': model, 'max_tokens': 64000 if model == HAIKU else 32000, 'output_config': {'effort': 'low'},
         'system': UPUTA.replace('{JEZIK}', ime).replace('{OBLIK}', oblik),
         'messages': [{'role': 'user', 'content': f'Translate these {len(kk)} concepts into {ime}:\n\n' + paket(kk) + FORMA}]}
    if model == HAIKU:
        p['thinking'] = {'type': 'disabled'}
    return {'custom_id': cid, 'params': p}


def zahtjevi(dopuna=False, jezici=None):
    req = []
    for jez in (jezici or JEZIK):
        if dopuna:
            import sastavi
            kk_sve = sastavi.za_dopunu(jez)
            stari = len(list((D / 'izlaz').glob(f'{jez}__dop*')))
            br = f'{datetime.datetime.now():%H%M}'
            for i in range(0, len(kk_sve), 10):
                req.append(zahtjev(f'{jez}__dop{br}_{i // 10 + 1:03d}', jez, kk_sve[i:i + 10], SONNET if '--sonnet' in sys.argv else HAIKU))
        else:
            model = SONNET if jez in SONNET_JEZICI else HAIKU
            for i in range(0, len(KODOVI), VEL):
                req.append(zahtjev(f'{jez}__p{i // VEL + 1:03d}', jez, KODOVI[i:i + VEL], model))
    return req


def kljuc():
    return (Path(os.path.expanduser('~')) / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def procjena(req):
    usd = 0; tu = ti = 0
    for r in req:
        m = r['params']['model']
        u = (len(r['params']['system']) + len(r['params']['messages'][0]['content'])) / 3.0
        i = len(r['params']['messages'][0]['content']) * 0.62 / 2.6 * (1.0 if m == HAIKU else 1.4)   # Sonnet: + razmišljanje
        tu += u; ti += i
        usd += u / 1e6 * CIJENA[m][0] + i / 1e6 * CIJENA[m][1]
    return tu, ti, usd


def posalji(args):
    dopuna = '--dopuna' in args
    jez = [a for a in args if a in JEZIK] or None
    req = zahtjevi(dopuna, jez)
    tu, ti, usd = procjena(req)
    n_h = sum(r['params']['model'] == HAIKU for r in req)
    print(f'{len(req)} zahtjeva (Haiku {n_h}, Sonnet {len(req) - n_h}) ≈ {tu / 1e6:.1f} M ulaz + {ti / 1e6:.1f} M izlaz ≈ {usd:.2f} $')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    (D / 'batch').mkdir(exist_ok=True)
    st = stanje_dat()
    for i in range(0, len(req), 2000):                     # batch do 256 MB – dijeli po 2.000 zahtjeva
        dio = req[i:i + 2000]
        b = c.messages.batches.create(requests=dio)
        st.append({'id': b.id, 'ime': f'{"dopuna" if dopuna else "sve"}_{datetime.datetime.now():%Y%m%d_%H%M}_{i // 2000 + 1}',
                   'zahtjeva': len(dio), 'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
        print('Poslano:', b.id, len(dio))
    st[-1]['procjena_usd'] = round(usd, 2)
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} - u radu {rc.processing} - greška {rc.errored}{"  (preuzeto)" if s["preuzeto"] else ""}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    (D / 'izlaz').mkdir(exist_ok=True)
    for s in st:
        if s['preuzeto']:
            continue
        if c.messages.batches.retrieve(s['id']).processing_status != 'ended':
            print(s['ime'], 'još nije gotovo.'); continue
        usd = 0; greske = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message; u = m.usage; cj = CIJENA[HAIKU if 'haiku' in m.model else SONNET]
            usd += u.input_tokens / 1e6 * cj[0] + u.output_tokens / 1e6 * cj[1]
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto')
            (D / 'izlaz' / f'{r.custom_id}.tsv').write_text(''.join(b.text for b in m.content if b.type == 'text'), encoding='utf-8')
        s.update({'preuzeto': True, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto - {usd:.2f} $' + (f' - greške ({len(greske)}): {greske[:10]}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi}[a[0]]()
