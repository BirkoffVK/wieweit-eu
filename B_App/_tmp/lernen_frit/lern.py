# Lernen fr (opći francuski) / it (opći talijanski) iz njemačkog (+ engleski opis značenja), Haiku Batch.  (Claude, 11. 12. 2026)
#   py -X utf8 lern.py posalji --pilot [--da]   pilot: 100 pojmova (50 glagola + 50 imenica A1) po jeziku
#   py -X utf8 lern.py posalji [--da]           ostali pojmovi, paketi po 100
#   py -X utf8 lern.py posalji --dopuna [--da]  samo pojmovi koji nedostaju, paketi po 20
#   py -X utf8 lern.py stanje | preuzmi | provjera
# Izvor: izvor/*.json (baza, sprache = de, 11. 12.). Izlaz Haikua: izlaz/<custom_id>.tsv; nalazi: provjera/<jezik>_nalazi.tsv
# Švicarski oblici (septante, natel …) ne dobivaju poseban redak: idu u napomenu („CH: …“).
import datetime, json, os, re, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)
VEL = 100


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

JEZIK = {
    'fr': ('standard French (fr)',
           '- Display form of a noun WITH its article like the German ("die Frau" → "la femme", "das Wasser" → "l\'eau", "die Leute" → "les gens"); '
           'lemma without article. Mark: le = masculine, la = feminine (also with l\'), pl = plural-only, se = reflexive verb ("sich befinden" → "se trouver"); '
           'empty for every other word.\n'
           '- Standard French as taught in school. If Switzerland (Romandie) commonly uses another word or form, put it in the note as "CH: <form>" '
           '(septante, huitante, nonante, natel, déjeuner/dîner/souper for the three meals, panosse, cornet …). Never use a Swiss form as the main word.\n'
           '- Typical learner misspellings in French: missing or wrong accent (é/è/ê), missing silent letters or doubled consonants (apeler, adresse/addresse), '
           'ç/c, -ent/-ant, wrong gender agreement letters.'),
    'it': ('standard Italian (it)',
           '- Display form of a noun WITH its article like the German ("die Frau" → "la donna", "der Rucksack" → "lo zaino", "das Wasser" → "l\'acqua", '
           '"die Leute" → "la gente"); lemma without article. Mark: il = masculine (also with lo/l\'), la = feminine (also with l\'), pl = plural-only, '
           'si = reflexive verb ("sich befinden" → "trovarsi"); empty for every other word.\n'
           '- Standard Italian as taught in school. If Ticino commonly uses another word or form, put it in the note as "CH: <form>" '
           '(azione for an offer in shops, natel, licenza di condurre, autopostale …). Never use a Swiss form as the main word.\n'
           '- Typical learner misspellings in Italian: single/double consonant (machina/macchina, palla/pala), missing accent (citta, perche), c/ch and g/gh '
           'before e/i, gli/li, sc/sci.'),
}

UPUTA = '''You translate learning content for a vocabulary module from GERMAN into {JEZIK}. The English "meaning" line explains exactly which concept is meant (to choose the right word when the German word has several meanings) – translate the concept, not the English.

Rules:
1. Same meaning and same building blocks as the German (person, object, action, place, order of ideas). Add nothing, omit nothing. Natural, simple {JEZIK} for learners (level A1–B2 as given), never word-for-word German.
{OPIS}
2. W line: display form and lemma of the target word in {JEZIK}, the mark (see above), exactly 3 WRONG spellings of the lemma (plausible learner mistakes of this language, never an existing correct word, never random letter deletions), and the note translated into {JEZIK} (empty if the German is empty; you may add "CH: …" as described).
   The German word list may contain several codes for the same German word with different meanings (see "meaning"); then choose the {JEZIK} word for exactly that meaning.
3. S line: the sentence with exactly ONE gap {…} containing only the target word form (at most 3 words, 4 only if the {JEZIK} word itself has 4), like the German gap. The three distractors keep their codes and order; give each distractor in the SAME grammatical form as the gap (same number, person, tense, gender, with an article only if the gap has one). Distractors must stay clearly wrong in meaning. If a distractor would be ungrammatical, replace its code with another code of the same part of speech from the lexicon list and write ablenker in the flag column.
4. F line: the description in {JEZIK} with exactly the same content; it must not contain the target word or its root.
5. Every concept of this package has a normal {JEZIK} word (sky, month, week, family, without, between …): translate ALL of them – never skip one.
6. The German content has already been reviewed by humans and is in use. Never refuse and never comment: if an item looks imperfect, simply produce the best natural {JEZIK} version (you may pick better distractors, flag ablenker).
7. The mark column contains ONLY one of the listed marks or is empty – never an article form like l', lo, les, un, never m/f.
8. Self-check: every S line has exactly one {…} gap (curly braces are mandatory), three distractors, no distractor equal to the gap form; no German word left anywhere.

Input blocks:
### <code> | <part of speech> | <level> | meaning: <English explanation>
W de: <display> | lemma: <lemma> | mark: <mark> | wrong: <w1>|<w2>|<w3> | note: <note>
S <sentence id> de: <sentence with {gap}> | <code>:<form>|<code>:<form>|<code>:<form>
F <question id> de: <description>
LEX lines at the end: <code> = <German word> (<English meaning>) – words of the distractor codes.

Output ONLY these TAB-separated lines, in input order, nothing else (no header, no comments, no code fences):
W<TAB><code><TAB><display><TAB><lemma><TAB><mark or empty><TAB><wrong1>|<wrong2>|<wrong3><TAB><note or empty>
S<TAB><sentence id><TAB><sentence with {gap}><TAB><code1>:<form1>|<code2>:<form2>|<code3>:<form3><TAB><ablenker or empty>
F<TAB><question id><TAB><description>'''

FORMA = ('\n\nFORMAT REMINDER: every output line uses real TAB characters between fields (never spaces, never the text "\\t"), '
         'starts with W, S or F, and you output ALL concepts of this package – no comments, no "continues in the same format".')


def blok(k):
    b, w = B[k], W[k]
    out = [f"### {k} | {b['vrsta']} | {b['zone'] or ''} | meaning: {b['meaning']}",
           f"W de: {w['anzeige']} | lemma: {w['lema']} | mark: {w['oblik'] or ''} | wrong: {'|'.join(w['falsch'] or [])} | note: {w['napomena'] or ''}"]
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


def pilot_kodovi():
    gl = [k for k in KODOVI if B[k]['vrsta'] == 'glagol' and B[k]['zone'] == 'A1' and k in F][:50]
    im = [k for k in KODOVI if B[k]['vrsta'] == 'imenica' and B[k]['zone'] == 'A1' and k in F][:50]
    return gl + im


def paketi(pilot):
    if pilot:
        return [('pilot', pilot_kodovi())]
    ost = KODOVI                      # 11. 12.: bez pilota (Kresimir) – svi pojmovi
    return [(f'p{i // VEL + 1:02d}', ost[i:i + VEL]) for i in range(0, len(ost), VEL)]


def paketi_dopune(jez, vel=20):
    kk = nedostaje(jez, s_losima=True)
    return [(f'dop{i // vel + 1:02d}', kk[i:i + vel]) for i in range(0, len(kk), vel)]


def zahtjevi(pilot, dopuna=False):
    req = []
    for jez, (ime, opis) in JEZIK.items():
        for p, kk in (paketi_dopune(jez) if dopuna else paketi(pilot)):
            req.append({'custom_id': f'{jez}__{p}', 'params': {
                'model': MODEL, 'max_tokens': 64000, 'thinking': {'type': 'disabled'}, 'output_config': {'effort': 'low'},
                'system': UPUTA.replace('{JEZIK}', ime).replace('{OPIS}', opis),
                'messages': [{'role': 'user', 'content': f'Translate these {len(kk)} concepts into {ime}:\n\n' + paket(kk) + FORMA}]}})
    return req


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    pilot, dopuna = '--pilot' in args, '--dopuna' in args
    req = zahtjevi(pilot, dopuna)
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    zi = sum(len(r['params']['messages'][0]['content']) for r in req) * 0.62
    tu, ti = zn / 3.0, zi / 2.6
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}): {len(req)} zahtjeva ≈ {tu / 1e3:.0f} k ulaz + {ti / 1e3:.0f} k izlaz tokena ≈ {usd:.3f} $ (gornja granica ×1,5 = {1.5 * usd:.3f} $)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'{"pilot" if pilot else "dopuna" if dopuna else "sve"}_{datetime.datetime.now():%Y%m%d_%H%M}'
    with open(D / 'batch' / f'zahtjevi_{ime}.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'ime': ime, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id} ({b.processing_status})')


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored}{"  (preuzeto)" if s["preuzeto"] else ""}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']:
            continue
        if c.messages.batches.retrieve(s['id']).processing_status != 'ended':
            print(s['ime'], 'još nije gotovo.'); continue
        ul = iz = 0; greske = []
        (D / 'izlaz').mkdir(exist_ok=True)
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto')
            (D / 'izlaz' / (f'{r.custom_id}_{s["ime"]}.tsv' if '__dop' in r.custom_id else f'{r.custom_id}.tsv')).write_text(
                ''.join(b.text for b in m.content if b.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def redak(l):
    """Ispravlja česta odstupanja oblika: tekst '\\t', bez oznake W, F bez 'F-'. Redak bez tabulatora → None."""
    l = l.replace('\\t', '\t').strip('\r')
    if '\t' not in l:
        return None
    d = l.split('\t')
    if re.match(r'^W-\d\d-\d{4}$', d[0]):
        d = ['W'] + d
    if d[0] == 'F' and len(d) > 1 and re.match(r'^W-\d\d-\d{4}-\d$', d[1]):
        d[1] = 'F-' + d[1]
    return d


def citaj_izlaz(jez):
    red = {'W': {}, 'S': {}, 'F': {}, '?': {}}
    dat = sorted((D / 'izlaz').glob(f'{jez}__*.tsv')) if (D / 'izlaz').exists() else []
    dat = [x for x in dat if '__dop' not in x.name] + [x for x in dat if '__dop' in x.name]   # dopune zadnje (pregaze)
    for p in dat:
        for l in p.read_text(encoding='utf-8').splitlines():
            d = redak(l)
            if d and d[0] in red and len(d) >= 3:
                red[d[0]][d[1]] = d
    return red


def losi(jez, red):
    """Kodovi s greškom koja traži ponovni prijevod: oznaka, imenica bez roda, rečenica bez praznine, W bez polja."""
    out = set()
    for k, d in red['W'].items():
        if len(d) < 6:
            out.add(k)
    for sid, d in red['S'].items():
        if len(d) < 4 or not re.search(r'\{[^}]*\}', d[2]) or DE_RIJEC.search(d[2]):
            out.add(sid.rsplit('-S', 1)[0])
    for k, d in red['W'].items():
        if DE_RIJEC.search(d[2]):
            out.add(k)
    for fid, d in red['F'].items():
        if DE_RIJEC.search(d[2]):
            out.add(fid[2:-2])
    return out


def nedostaje(jez, s_losima=False):
    red = citaj_izlaz(jez)
    lo = losi(jez, red) if s_losima else set()
    return [k for k in KODOVI if (k not in red['?'] or (s_losima and k not in red['W'])) and (k in lo or k not in red['W'] or any(r['satz_id'] not in red['S'] for r in S.get(k, []))
                                                         or any(r['frage_id'] not in red['F'] for r in F.get(k, [])))]


DE_RIJEC = re.compile(r'\b(der|die|das|und|nicht|ist|ein|eine|mit|für|auf)\b|[äöüß]')
OZNAKE = {'fr': {'', 'le', 'la', 'pl', 'se'}, 'it': {'', 'il', 'la', 'pl', 'si'}}


def provjera():
    (D / 'provjera').mkdir(exist_ok=True)
    for jez in JEZIK:
        red = citaj_izlaz(jez)
        if not red['W']:
            continue
        nal = []
        def n(sifra, vrsta, txt):
            nal.append(f'{sifra}\t{vrsta}\t{txt}')
        for k, d in red['W'].items():
            if len(d) < 7:
                n(k, 'W polja', '|'.join(d)); continue
            krivo = [x for x in d[5].split('|') if x]
            if len(krivo) != 3 or d[3] in krivo:
                n(k, 'W krivi zapisi', d[5])
            if d[4].strip() not in OZNAKE[jez]:
                n(k, 'W oznaka', d[4])
            if W.get(k, {}).get('oblik') in ('der', 'die', 'das') and d[4].strip() not in ('le', 'la', 'il', 'pl'):
                n(k, 'W imenica bez roda', f"{W[k]['anzeige']} → {d[2]} [{d[4]}]")
            if DE_RIJEC.search(d[2]):
                n(k, 'W njemački?', d[2])
        for sid, d in red['S'].items():
            if len(d) < 4:
                n(sid, 'S polja', '|'.join(d)); continue
            gaps = re.findall(r'\{([^}]*)\}', d[2])
            if len(gaps) != 1 or len(gaps[0].split()) > 4:
                n(sid, 'S praznina', d[2]); continue
            ab = [x.split(':', 1) for x in d[3].split('|') if ':' in x]
            if len(ab) != 3 or any(f.strip() == gaps[0].strip() for _, f in ab):
                n(sid, 'S distraktori', d[3])
            if DE_RIJEC.search(d[2]):
                n(sid, 'S njemački?', d[2])
            if len(d) > 4 and d[4].strip():
                n(sid, 'S zamjena distraktora', d[3])
        for fid, d in red['F'].items():
            if DE_RIJEC.search(d[2]):
                n(fid, 'F njemački?', d[2])
        for k, d in red['?'].items():
            n(k, '? bez prijevoda', d[2])
        (D / 'provjera' / f'{jez}_nalazi.tsv').write_text('\n'.join(nal) + '\n', encoding='utf-8')
        print(f"{jez}: W {len(red['W'])} · S {len(red['S'])} · F {len(red['F'])} · ? {len(red['?'])} · nedostaje {len(nedostaje(jez))} · "
              f"nalaza {len(nal)}  {dict(Counter(x.split(chr(9))[1] for x in nal))}")


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi, 'provjera': provjera}[a[0]]()
