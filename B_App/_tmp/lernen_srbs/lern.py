# Lernen sr-RS / bs-BA iz hrvatskog (+ engleski opis značenja), Haiku Batch.  (Claude, 11. 12. 2026)
#   py -X utf8 lern.py posalji --pilot [--da]   pilot: 100 pojmova (50 glagola + 50 imenica A1) po jeziku
#   py -X utf8 lern.py posalji [--da]           svi pojmovi (bez pilota), paketi po 100
#   py -X utf8 lern.py posalji --dopuna [--da]  samo pojmovi koji nedostaju, paketi po 20
#   py -X utf8 lern.py stanje | preuzmi | provjera
# Izvor: izvor/*.json (baza, sprache = hr, 11. 12.). Izlaz Haikua: izlaz/<custom_id>.tsv; nalazi: provjera/<jezik>_nalazi.tsv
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
S = {}
for r in citaj('saetze'):
    S.setdefault(r['kod'], []).append(r)
F = {}
for r in citaj('fragen'):
    F.setdefault(r['kod'], []).append(r)
KODOVI = [k for k in sorted(B) if k in W]

JEZIK = {
    'sr': ('Serbian (sr-RS, Serbia) – EKAVIAN, LATIN script',
           '- Ekavian: every Croatian ije/je from jat becomes e (mlijeko → mleko, vrijeme → vreme, dijete → dete, lijep → lep, rijeka → reka, '
           'htjeti → hteti, vidjeti → videti, sjesti → sesti). Latin script only, never Cyrillic.\n'
           '- Serbian vocabulary where it differs: vlak → voz, kruh → hleb, tjedan → nedelja, tisuća → hiljada, kava → kafa, kemija → hemija, '
           'povijest → istorija, glazba → muzika, zrakoplov → avion, zračna luka → aerodrom, nogomet → fudbal, kazalište → pozorište, '
           'kolodvor → stanica, siječanj/veljača… → januar/februar…, -irati often → -ovati (organizirati → organizovati, rezervirati → rezervisati), '
           'sveučilište → univerzitet, ured → kancelarija, obitelj → porodica, uho → uvo, kat → sprat, tvornica → fabrika, mrkva → šargarepa, '
           'rajčica → paradajz, krumpir → krompir, juha → supa.\n'
           '- Typical learner misspellings in Serbian: č/ć, dž/đ, missing diacritics (c for č/ć, s for š, z for ž, dj for đ), '
           'Croatian ijekavian form instead of ekavian (mlijeko for mleko), doubled consonants.'),
    'bs': ('Bosnian (bs-BA, Bosnia and Herzegovina) – IJEKAVIAN, Latin script',
           '- Ijekavian like Croatian (mlijeko, vrijeme, dijete, rijeka) – never ekavian.\n'
           '- Bosnian vocabulary where it differs from Croatian: vlak → voz, kruh → hljeb, tjedan → sedmica, tisuća → hiljada, kava → kahva or kafa, '
           'kemija → hemija, povijest → historija, glazba → muzika, zrakoplov → avion, zračna luka → aerodrom, nogomet → fudbal, '
           'kazalište → pozorište, kolodvor → stanica, siječanj/veljača… → januar/februar…, -irati often → -isati/-ovati (rezervirati → rezervisati, '
           'organizirati → organizovati), sveučilište → univerzitet, obitelj → porodica, tvornica → fabrika, rajčica → paradajz, '
           'krumpir → krompir, juha → supa, lahko/mehko forms are allowed but standard forms (lako, meko) are preferred.\n'
           '- Typical learner misspellings in Bosnian: č/ć, dž/đ, missing diacritics, ije/je confusion (mlijeko/mljeko, dijete/djete), '
           'missing or extra h (kahva/kava, hudovica), doubled consonants.'),
}

UPUTA = '''You adapt learning content for a vocabulary module from CROATIAN into {JEZIK}. The English "meaning" line only explains what the concept is (to choose the right word) – never translate from English.

Rules:
1. Same meaning and same building blocks as the Croatian (person, object, action, place, order of ideas). Add nothing, omit nothing. Change ONLY what {JEZIK} really does differently:
{OPIS}
   Many words and sentences are identical to Croatian – then copy them unchanged. Do not "improve" style.
   But every Croatian-only word MUST be replaced – a learner of this language must never see a Croatian word. The list REQUIRED at the end of the input names the ones in this package.
2. W line: display form and lemma of the target word in {JEZIK} (normally the same; keep a capital letter or a fixed phrase like the Croatian has), grammar mark (m, z, s = gender; svrs, nesvrs, dvovidni = aspect; empty if Croatian is empty – change it only if the gender/aspect really differs), exactly 3 WRONG spellings (plausible learner mistakes of this language, never an existing correct word, never random letter deletions), and the note translated (empty if empty).
3. S line: the sentence with exactly ONE gap {…} containing only the target word form (at most 3 words), exactly like the Croatian gap. Keep the infinitive where Croatian has an infinitive (never change "želim sresti" into "da + present"). The three distractors keep their codes and order; give each distractor in the SAME grammatical form as the gap (same case, person, tense, gender). Distractors must stay clearly wrong in meaning. If a distractor would be ungrammatical, replace its code with another code of the same part of speech from the lexicon list and write ablenker in the flag column.
4. F line: the description in {JEZIK} with exactly the same content; it must not contain the target word or its root.
5. Self-check: every S line has exactly one {…} gap of at most 3 words, three distractors, no distractor equal to the gap form.

Input blocks:
### <code> | <part of speech> | <level> | meaning: <English explanation>
W hr: <display> | lemma: <lemma> | mark: <mark> | wrong: <w1>|<w2>|<w3> | note: <note>
S <sentence id> hr: <sentence with {gap}> | <code>:<form>|<code>:<form>|<code>:<form>
F <question id> hr: <description>
LEX lines at the end: <code> = <Croatian word> (<English meaning>) – words of the distractor codes.

Output ONLY these TAB-separated lines, in input order, nothing else (no header, no comments, no code fences):
W<TAB><code><TAB><display><TAB><lemma><TAB><mark or empty><TAB><wrong1>|<wrong2>|<wrong3><TAB><note or empty>
S<TAB><sentence id><TAB><sentence with {gap}><TAB><code1>:<form1>|<code2>:<form2>|<code3>:<form3><TAB><ablenker or empty>
F<TAB><question id><TAB><description>'''


def blok(k):
    b, w = B[k], W[k]
    out = [f"### {k} | {b['vrsta']} | {b['zone'] or ''} | meaning: {b['meaning']}",
           f"W hr: {w['anzeige']} | lemma: {w['lema']} | mark: {w['oblik'] or ''} | wrong: {'|'.join(w['falsch'] or [])} | note: {w['napomena'] or ''}"]
    lex = set()
    for s in S.get(k, []):
        out.append(f"S {s['satz_id']} hr: {s['satz']} | " + '|'.join(f"{a['kod']}:{a['form']}" for a in s['ablenker']))
        lex |= {a['kod'] for a in s['ablenker']}
    for f in F.get(k, []):
        out.append(f"F {f['frage_id']} hr: {f['text']}")
    return '\n'.join(out), lex


def paket(kodovi):
    dijelovi, lex = [], set()
    for k in kodovi:
        t, l = blok(k); dijelovi.append(t); lex |= l
    lex -= set(kodovi)
    dijelovi.append('\n'.join(f"LEX {k} = {W[k]['lema'] if k in W else '?'} ({B[k]['meaning'] if k in B else ''})" for k in sorted(lex)))
    return '\n\n'.join(dijelovi)


# hr osnova → (sr, bs): obavezne zamjene, navode se po paketu kad se pojave u tekstu
ZAMJENE = {
    'vlak': ('voz', 'voz'), 'kruh': ('hleb', 'hljeb'), 'tjed': ('nedelj-', 'sedmic-'), 'tisuć': ('hiljad-', 'hiljad-'),
    'kav': ('kaf-', 'kahv-/kaf-'), 'kemij': ('hemij-', 'hemij-'), 'povijes': ('istorij-', 'historij-'), 'glazb': ('muzik-', 'muzik-'),
    'zrakoplov': ('avion', 'avion'), 'nogomet': ('fudbal', 'fudbal'), 'kazališ': ('pozorišt-', 'pozorišt-'), 'kolodvor': ('stanic-', 'stanic-'),
    'sveučiliš': ('univerzitet', 'univerzitet'), 'obitelj': ('porodic-', 'porodic-'), 'tvornic': ('fabrik-', 'fabrik-'),
    'rajčic': ('paradajz', 'paradajz'), 'krumpir': ('krompir', 'krompir'), 'juh': ('sup-', 'sup-'), 'uh': ('uv- (uvo)', 'uh- (uho)'),
    'ured': ('kancelarij-', 'kancelarij-'), 'mrkv': ('šargarep-', 'mrkv-'), 'tko': ('ko', 'ko'), 'netko': ('neko', 'neko'),
    'nitko': ('niko', 'niko'), 'dobiv': ('dobij-', 'dobij-'), 'kuhar': ('kuvar', 'kuhar'), 'kuha': ('kuva-', 'kuha-'),
    'siječ': ('januar', 'januar'), 'veljač': ('februar', 'februar'), 'ožuj': ('mart', 'mart'), 'travanj': ('april', 'april'), 'travnj': ('april', 'april'),
    'svib': ('maj', 'maj'), 'lipanj': ('jun', 'juni'), 'lipnj': ('jun', 'juni'), 'srpanj': ('jul', 'juli'), 'srpnj': ('jul', 'juli'),
    'kolovoz': ('avgust', 'august'), 'rujan': ('septembar', 'septembar'), 'rujn': ('septembar', 'septembar'), 'listopad': ('oktobar', 'oktobar'),
    'studen': ('novembar', 'novembar'), 'prosin': ('decembar', 'decembar'), 'zračn': ('vazdušn-/aerodrom', 'zračn-/aerodrom'),
    'kat': ('sprat', 'sprat'), 'točk': ('tačk-', 'tačk-'), 'točn': ('tačn-', 'tačn-'),
    'gospodin': ('gospodin', 'gospodin'), 'stoljeć': ('vek-', 'stoljeć-'), 'tijekom': ('tokom', 'tokom'), 'otok': ('ostrv-', 'otok/ostrv-'),
    'zrak': ('vazduh', 'zrak'), 'ljekarn': ('apotek-', 'apotek-'), 'liječnik': ('lekar', 'ljekar'),
}
RIJEC = re.compile(r'[a-zčćđšž]+', re.I)


def zamjene_u(tekst, jez):
    i = 0 if jez == 'sr' else 1
    nadjeno = {}
    tekst = re.sub(r'\| wrong: [^|]*\|[^|]*\|[^|]*', '', tekst)        # krivi zapisi se ne broje
    for r in set(RIJEC.findall(tekst.lower())):
        for o, z in ZAMJENE.items():
            if r.startswith(o) and (len(o) > 3 or r == o or len(r) - len(o) <= 2) and z[i].split(' ')[0].rstrip('-') != o:
                nadjeno.setdefault(r, z[i])
    return nadjeno


def pilot_kodovi():
    gl = [k for k in KODOVI if B[k]['vrsta'] == 'glagol' and B[k]['zone'] == 'A1' and k in F][:50]
    im = [k for k in KODOVI if B[k]['vrsta'] == 'imenica' and B[k]['zone'] == 'A1' and k in F][:50]
    return gl + im


def paketi(pilot):
    if pilot:
        return [('pilot', pilot_kodovi())]
    pk = set(pilot_kodovi())
    ost = [k for k in KODOVI if k not in pk]
    return [(f'p{i // VEL + 1:02d}', ost[i:i + VEL]) for i in range(0, len(ost), VEL)]


def obavezno(tekst, jez):
    z = zamjene_u(tekst, jez)
    if not z:
        return ''
    return ('\n\nREQUIRED: these Croatian words occur in this package and are NOT used in this language – replace them everywhere '
            '(W, S, F lines and distractors), inflected correctly (Croatian word → required stem):\n' +
            '\n'.join(f'{k} → {v}' for k, v in sorted(z.items())))


FORMA = ('\n\nFORMAT REMINDER: every output line uses real TAB characters between fields (never spaces, never the text "\\t"), '
         'starts with W, S or F, and you output ALL concepts of this package – no comments, no "continues in the same format".')


def paketi_dopune(jez, vel=20):
    kk = nedostaje(jez)
    return [(f'dop{i // vel + 1:02d}', kk[i:i + vel]) for i in range(0, len(kk), vel)]


def zahtjevi(pilot, dopuna=False):
    req = []
    for jez, (ime, opis) in JEZIK.items():
        for p, kk in (paketi_dopune(jez) if dopuna else paketi(pilot)):
            req.append({'custom_id': f'{jez}__{p}', 'params': {
                'model': MODEL, 'max_tokens': 64000, 'thinking': {'type': 'disabled'}, 'output_config': {'effort': 'low'},
                'system': UPUTA.replace('{JEZIK}', ime).replace('{OPIS}', opis),
                'messages': [{'role': 'user', 'content': f'Adapt these {len(kk)} concepts into {ime}:\n\n' + paket(kk) + obavezno(paket(kk), jez) + (FORMA if dopuna else '')}]}})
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
    pilot = '--pilot' in args
    dopuna = '--dopuna' in args
    req = zahtjevi(pilot, dopuna)
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    zi = sum(len(r['params']['messages'][0]['content']) for r in req) * 0.62     # izlaz ≈ hr dio ulaza (bez opisa, LEX, oznaka)
    tu, ti = zn / 3.0, zi / 2.6
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'Haiku ({MODEL}): {len(req)} zahtjeva ≈ {tu / 1e3:.0f} k ulaz + {ti / 1e3:.0f} k izlaz tokena ≈ {usd:.3f} $ (×3 = {3 * usd:.3f} $)')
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
            (D / 'izlaz' / (f'{r.custom_id}_{s["ime"]}.tsv' if '__dop' in r.custom_id else f'{r.custom_id}.tsv')).write_text(''.join(b.text for b in m.content if b.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


HR_RIJECI = re.compile(r'\b(vlak\w*|kruh\w*|tjed\w*|tisuć\w*|kemij\w*|povijes\w*|glazb\w*|zrakoplov\w*|nogomet\w*|kazališ\w*|kolodvor\w*|'
                       r'sveučiliš\w*|obitelj\w*|tvornic\w*|rajčic\w*|krumpir\w*|juh[aeiu]|siječ\w*|veljač\w*|ožuj\w*|travanj\w*|svib\w*|lipanj\w*|'
                       r'srpanj\w*|kolovoz\w*|rujan\w*|listopad\w*|studen\w*|prosin\w*)\b', re.I)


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
    red = {'W': {}, 'S': {}, 'F': {}}
    dat = sorted((D / 'izlaz').glob(f'{jez}__*.tsv'))
    dat = [x for x in dat if '__dop' not in x.name] + [x for x in dat if '__dop' in x.name]   # dopune zadnje (pregaze)
    for p in dat:
        for l in p.read_text(encoding='utf-8').splitlines():
            d = redak(l)
            if d and d[0] in red and len(d) >= 3:
                red[d[0]][d[1]] = d
    return red


def nedostaje(jez):
    """Kodovi kojima nedostaje W, neka S ili F (po izvoru)."""
    red = citaj_izlaz(jez)
    out = []
    for k in KODOVI:
        if k not in red['W'] or any(r['satz_id'] not in red['S'] for r in S.get(k, [])) or any(r['frage_id'] not in red['F'] for r in F.get(k, [])):
            out.append(k)
    return out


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
            if len(krivo) != 3 or d[2] in krivo:
                n(k, 'W krivi zapisi', d[5])
            if jez == 'sr' and re.search(r'ije|(?<![aeiou])je', d[2]) and 'je' in W[k]['anzeige']:
                n(k, 'W jat?', f"{W[k]['anzeige']} → {d[2]}")
            if jez == 'bs' and 'ije' in W[k]['anzeige'] and 'ije' not in d[2] and 'je' not in d[2]:
                n(k, 'W ekavica?', f"{W[k]['anzeige']} → {d[2]}")
            if HR_RIJECI.search(d[2]):
                n(k, 'W hr riječ', d[2])
        for sid, d in red['S'].items():
            if len(d) < 4:
                n(sid, 'S polja', '|'.join(d)); continue
            gaps = re.findall(r'\{([^}]*)\}', d[2])
            if len(gaps) != 1 or len(gaps[0].split()) > 3:
                n(sid, 'S praznina', d[2]); continue
            ab = [x.split(':', 1) for x in d[3].split('|') if ':' in x]
            if len(ab) != 3 or any(f.strip() == gaps[0].strip() for _, f in ab):
                n(sid, 'S distraktori', d[3])
            if HR_RIJECI.search(d[2]):
                n(sid, 'S hr riječ', d[2])
            if jez == 'sr' and re.search(r'\b\w*ije\w*\b', d[2]):
                n(sid, 'S ije?', d[2])
            if len(d) > 4 and d[4].strip():
                n(sid, 'S zamjena distraktora', d[3])
        for fid, d in red['F'].items():
            if HR_RIJECI.search(d[2]):
                n(fid, 'F hr riječ', d[2])
            if jez == 'sr' and re.search(r'\b\w*ije\w*\b', d[2]):
                n(fid, 'F ije?', d[2])
        # potpunost
        trazeno = {'W': set(), 'S': set(), 'F': set()}
        for p in (D / 'izlaz').glob(f'{jez}__*.tsv'):
            ime = p.stem.split('__')[1]
            for _, kk in paketi(ime == 'pilot'):
                pass
        (D / 'provjera' / f'{jez}_nalazi.tsv').write_text('\n'.join(nal) + '\n', encoding='utf-8')
        print(f"{jez}: W {len(red['W'])} · S {len(red['S'])} · F {len(red['F'])} · nalaza {len(nal)}  {dict(Counter(x.split(chr(9))[1] for x in nal))}")


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi, 'provjera': provjera}[a[0]]()
