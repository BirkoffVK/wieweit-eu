# Provjera duela 27 jezika (Kresimir 14. 12. 2026: „napravi provjere 1 i 2“).
#   py -X utf8 provjera.py auto                 – 1: pismo, engleski ostaci, brojevi, prazni / dvostruki odgovori → final/<j>.json bez sumnjivih + provjera/auto.txt
#   py -X utf8 provjera.py natrag [--da]        – 2a: uzorak 100 po jeziku → Haiku povratni prijevod na engleski (bez izvora)
#   py -X utf8 provjera.py usporedi [--da]      – 2b: izvor en-GB ↔ povratni prijevod → Haiku označi samo razlike (značenje, točan odgovor)
#   py -X utf8 provjera.py preuzmi | izvjestaj  – provjera/izvjestaj.txt (postotak grešaka po jeziku)
import datetime, json, random, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
from prevedi import L, izvor  # noqa: E402
ir.D = D
PR = D / 'provjera'
PR.mkdir(exist_ok=True)
N = 100
PISMO = {'bg': r'[Ѐ-ӿ]', 'uk': r'[Ѐ-ӿ]', 'ru': r'[Ѐ-ӿ]', 'el': r'[Ͱ-Ͽἀ-῿]',
         'hy': r'[԰-֏]', 'ka': r'[Ⴀ-ჿ]'}
EN = re.compile(r'\b(the|which|what|of the|is a|are|this|these|called|known as|who|where)\b', re.I)


def slova(t, j):
    s = re.findall(r'[^\W\d_]', t)
    if not s:
        return 1.0
    p = PISMO.get(j, r'[A-Za-zÀ-ɏəḀ-ỿ]')
    return sum(1 for c in s if re.match(p, c)) / len(s)


def auto():
    R = {x['id']: x for x in izvor()}
    izv = []
    for j in L:
        f = D / 'final' / f'{j}.json'
        Q = json.loads(f.read_text(encoding='utf-8'))
        dobri, los = [], {}
        for q in Q:
            src = R[q['izvor']]
            ods = [o[1].strip().lower() for o in q['o']]
            razlog = None
            if slova(q['text'], j) < (0.35 if j in PISMO else 0.9):
                razlog = 'pismo'
            elif j not in ('mt', 'ga') and j not in PISMO and len(EN.findall(q['text'])) >= 2:
                razlog = 'engleski'
            elif set(re.findall(r'\b\d{3,}(?![\d.,]?\d|s\b)', src['frage'].replace(',', ''))) - set(re.findall(r'\d{3,}', re.sub(r'(?<=\d)[ .,\u00a0\u202f](?=\d{3})', '', q['text']))):  # godine / brojevi (desetljeća 1950s ne)
                razlog = 'broj'
            elif len(set(ods)) < 4 or any(not x for x in ods):
                razlog = 'odgovori'
            elif j not in PISMO and q['text'].strip().lower() == src['frage'].strip().lower():
                razlog = 'neprevedeno'
            if razlog:
                los.setdefault(razlog, []).append(q['izvor'])
            else:
                dobri.append(q)
        (PR / f'auto_{j}.json').write_text(json.dumps(los, ensure_ascii=False, indent=0), encoding='utf-8')
        f.write_text(json.dumps(dobri, ensure_ascii=False), encoding='utf-8')
        izv.append(f'{j}\t{len(Q)} → {len(dobri)}\t' + ' · '.join(f'{k} {len(v)}' for k, v in los.items()))
    (PR / 'auto.txt').write_text('\n'.join(izv) + '\n', encoding='utf-8')
    print('\n'.join(izv))


def uzorak(j):
    p = PR / f'uzorak_{j}.json'
    if not p.exists():
        Q = json.loads((D / 'final' / f'{j}.json').read_text(encoding='utf-8'))
        random.seed(14122026 + len(j) + ord(j[0]) * 31 + ord(j[1]))
        p.write_text(json.dumps(random.sample(Q, min(N, len(Q))), ensure_ascii=False), encoding='utf-8')
    return json.loads(p.read_text(encoding='utf-8'))


def blok(q):
    return '\n'.join([f'Q\t{q["izvor"]}\t{q["text"]}'] + [f'{o[0]}\t{"*" if o[3] else "-"}\t{o[1]}' for o in q['o']])


def salji(req, ime, args):
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    usd = zn / 3e6 * ir.CIJENA[0] + zn / 3e6 * 1.3 * ir.CIJENA[1]
    print(f'{ime}: {len(req)} zahtjeva ≈ {zn / 3e6:.2f} M ulaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'{ime}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'provjera/izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def natrag(args):
    up = ('Translate these quiz questions literally into English (back-translation for a quality check). Keep codes, numbers, order and the '
          '*/- marks. Translate answers as they are written (names: give the English form). Output only the same format, TAB-separated:\n'
          'Q<TAB>code<TAB>question\n1<TAB>*|-<TAB>answer\n… (4 answer lines per question). No comments.')
    req = [{'custom_id': f'natrag__{j}', 'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'}, 'system': up,
            'messages': [{'role': 'user', 'content': '\n\n'.join(blok(q) for q in uzorak(j))}]}} for j in L]
    salji(req, 'provjera_natrag', args)


def usporedi(args):
    R = {x['id']: x for x in izvor()}
    up = ('You check translations of a multiple-choice quiz. For each code you get the ORIGINAL English question with 4 answers (* = correct) and a '
          'BACK-TRANSLATION into English of the translated version. Report ONLY real errors: different meaning of the question, the correct answer '
          'changed or no longer correct, a wrong answer became correct or ambiguous, an answer is missing or nonsense. Ignore wording, synonyms, '
          'name forms and small style differences.\nOutput one line per error: code<TAB>error type (meaning|correct|ambiguous|nonsense)<TAB>short reason. '
          'If there are no errors at all output only: NONE')
    req = []
    for j in L:
        f = PR / 'izlaz' / f'natrag__{j}.txt'
        if not f.exists():
            continue
        nat = {}
        cur = None
        for l in f.read_text(encoding='utf-8').splitlines():
            s = l.split('\t')
            if s[0] == 'Q' and len(s) >= 3:
                cur = s[1].strip(); nat[cur] = [s[2].strip()]
            elif cur and s[0].strip() in '1234' and len(s) >= 3 and s[0].strip():
                nat[cur].append(f'{s[0].strip()} {s[1].strip()} {s[2].strip()}')
        txt = []
        for c, v in nat.items():
            if c in R:
                o = R[c]
                txt.append(f'### {c}\nORIGINAL: {o["frage"]}\n' + '\n'.join(f'{x["nr"]} {"*" if x["r"] else "-"} {x["t"]}' for x in o['opt'])
                           + f'\nBACK: {v[0]}\n' + '\n'.join(v[1:]))
        req.append({'custom_id': f'usporedi__{j}', 'params': {'model': ir.MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'medium'}, 'system': up,
                    'messages': [{'role': 'user', 'content': '\n\n'.join(txt)}]}})
    salji(req, 'provjera_usporedi', args)


def izvjestaj():
    red = []
    for j in L:
        f = PR / 'izlaz' / f'usporedi__{j}.txt'
        nf = PR / 'izlaz' / f'natrag__{j}.txt'
        if not f.exists():
            continue
        n = sum(1 for l in nf.read_text(encoding='utf-8').splitlines() if l.startswith('Q\t'))
        gr = [l for l in f.read_text(encoding='utf-8').splitlines() if re.match(r'^GB-[\d.]+-\d{3}\t', l)]
        vrste = {}
        for l in gr:
            v = l.split('\t')[1].strip().lower(); vrste[v] = vrste.get(v, 0) + 1
        red.append((len(gr) / max(n, 1), f'{j}\t{n} u uzorku\tgrešaka {len(gr)} ({100 * len(gr) / max(n, 1):.0f} %)\t' + ' · '.join(f'{k} {v}' for k, v in vrste.items())))
    out = '\n'.join(x[1] for x in sorted(red))
    (PR / 'izvjestaj.txt').write_text(out + '\n', encoding='utf-8')
    print(out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] not in ('puna', 'puna_primijeni'):
        {'auto': auto, 'natrag': lambda: natrag(a), 'usporedi': lambda: usporedi(a), 'preuzmi': ir.preuzmi, 'izvjestaj': izvjestaj,
         'stanje': ir.stanje}[a[0]]()


# 3: puna dvojezična provjera (Kresimir 14. 12.: „provjeravati što god hoćeš, ali samo s Haiku“) – izvor + prijevod, Haiku označi stvarne greške
#   py -X utf8 provjera.py puna [--da]  ·  py -X utf8 provjera.py puna_primijeni   (final/<j>.json bez označenih, popis u provjera/puna_<j>.tsv)
PP = 100


def puna(args):
    R = {x['id']: x for x in izvor()}
    req = []
    for j in L:
        jez = L[j][2]
        up = (f'You check a {jez} translation of an English multiple-choice quiz (4 answers, * = correct). For each code you get the ORIGINAL and the '
              f'{jez.upper()} version. Report ONLY real errors that a {jez}-speaking player would notice: meaning of the question changed; correct answer '
              'changed, wrong or not the same thing; a wrong answer became correct too (ambiguous); garbled or non-existent words or names; text left in '
              f'English or another language instead of {jez}; the question gives away the answer. Normal {jez} forms of names, synonyms and free wording '
              'are fine.\nOutput one line per error: code<TAB>type (meaning|correct|ambiguous|garbled|language|giveaway)<TAB>short reason in English. '
              'Nothing else. If there are no errors output only: NONE')
        Q = json.loads((D / 'final' / f'{j}.json').read_text(encoding='utf-8'))
        for i in range(0, len(Q), PP):
            txt = []
            for q in Q[i:i + PP]:
                o = R[q['izvor']]
                txt.append(f'### {q["izvor"]}\nORIGINAL: {o["frage"]}\n' + '\n'.join(f'{x["nr"]} {"*" if x["r"] else "-"} {x["t"]}' for x in o['opt'])
                           + f'\n{jez.upper()}: {q["text"]}\n' + '\n'.join(f'{x[0]} {"*" if x[3] else "-"} {x[1]}' for x in q['o']))
            req.append({'custom_id': f'puna__{j}__{i // PP + 1:03d}', 'params': {'model': ir.MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                        'system': up, 'messages': [{'role': 'user', 'content': '\n\n'.join(txt)}]}})
    salji(req, 'provjera_puna', args)


def puna_primijeni():
    red = []
    for j in L:
        oz = {}
        for f in sorted((PR / 'izlaz').glob(f'puna__{j}__*.txt')):
            for l in f.read_text(encoding='utf-8').splitlines():
                s = l.split('\t')
                if re.match(r'^GB-[\d.]+-\d{3}$', s[0].strip()) and len(s) >= 2:
                    oz[s[0].strip()] = (s[1].strip().lower(), s[2].strip() if len(s) > 2 else '')
        p = D / 'final' / f'{j}.json'
        Q = json.loads(p.read_text(encoding='utf-8'))
        ost = [q for q in Q if q['izvor'] not in oz]
        n_pak = len(list((PR / 'izlaz').glob(f'puna__{j}__*.txt')))
        (PR / f'puna_{j}.tsv').write_text(''.join(f'{c}\t{v[0]}\t{v[1]}\n' for c, v in oz.items()), encoding='utf-8')
        p.write_text(json.dumps(ost, ensure_ascii=False), encoding='utf-8')
        vr = {}
        for v in oz.values():
            vr[v[0]] = vr.get(v[0], 0) + 1
        red.append(f'{j}\t{len(Q)} → {len(ost)}\t(-{100 * (len(Q) - len(ost)) / max(len(Q), 1):.1f} %, paketa {n_pak})\t' + ' · '.join(f'{k} {v}' for k, v in sorted(vr.items(), key=lambda x: -x[1])))
    (PR / 'puna.txt').write_text('\n'.join(red) + '\n', encoding='utf-8')
    print('\n'.join(red))


if __name__ == '__main__' and sys.argv[1] in ('puna', 'puna_primijeni'):
    {'puna': lambda: puna(sys.argv), 'puna_primijeni': puna_primijeni}[sys.argv[1]]()
