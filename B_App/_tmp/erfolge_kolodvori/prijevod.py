# Prijevod Erfolga (sve jezike sučelja) i tekstova kolodvora (sr, bs) – Haiku Batch, rezultat samo na disk (final/).
# Metoda: A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md. Upis u bazu tek kad baza bude slobodna.
#   py -X utf8 prijevod.py posalji [--da] | stanje | preuzmi | spoji
import datetime, json, os, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)          # batch $/M ulaz, izlaz
POLJA_E = ['name', 'text', 'text_eins', 'hinweis']
KRUG1 = {'ro-RO', 'sk-SK', 'sl-SI', 'fi-FI'}

JEZICI = {  # kod → naziv za uputu
    'bg-BG': 'Bulgarian', 'cs-CZ': 'Czech', 'da-DK': 'Danish', 'el-GR': 'Greek', 'es-ES': 'European Spanish', 'et-EE': 'Estonian',
    'fi-FI': 'Finnish', 'fr-FR': 'French (France)', 'ga-IE': 'Irish (Gaeilge)', 'hu-HU': 'Hungarian', 'is-IS': 'Icelandic',
    'it-IT': 'Italian', 'la-VA': 'Latin', 'lt-LT': 'Lithuanian', 'lv-LV': 'Latvian', 'mk-MK': 'Macedonian (Cyrillic)',
    'mt-MT': 'Maltese', 'nb-NO': 'Norwegian Bokmål', 'nl-NL': 'Dutch', 'pl-PL': 'Polish', 'pt-BR': 'Brazilian Portuguese',
    'pt-PT': 'European Portuguese', 'ro-RO': 'Romanian', 'sk-SK': 'Slovak', 'sl-SI': 'Slovenian', 'sq-AL': 'Albanian',
    'sr-RS': 'Serbian (Latin script, ekavian)', 'sv-SE': 'Swedish', 'tr-TR': 'Turkish', 'uk-UA': 'Ukrainian',
    'bs-BA': 'Bosnian (Latin script, ijekavian)',
}
KOLODVORI = {'sr': 'Serbian (Latin script, ekavian)', 'bs': 'Bosnian (Latin script, ijekavian)'}

UPUTA_E = '''Translate the achievement texts of a daily train quiz game from ENGLISH into {JEZIK}. The target language is {JEZIK} – every field you write must be in {JEZIK}.
Never answer in German or English (except names such as "Elo"). The German original after each English line (prefixed DE) is only there to resolve doubts about meaning.
Input: lines "id<TAB>name<TAB>text<TAB>text_eins<TAB>hinweis" (English), each followed by a "DE ..." line.
Output: exactly one line per id, in the same order: id<TAB>name<TAB>text<TAB>text_eins<TAB>hinweis, all in {JEZIK}. Do not output the DE lines, no header, no comments.
- The id stays exactly as it is (never translate the id). Always write all 4 tabs; an empty field stays empty.
- Keep placeholders such as {{n}} exactly.
- name: short (1–3 words), like a badge title. text / text_eins: short, natural, friendly; informal "you" where the language has it.
- hinweis is a hint for a secret achievement: short and a little mysterious.
- Translate the meaning, not word by word; add nothing. Terms: station, quiz duel, friends' league, souvenir (collectible), ticket, rail points.'''

UPUTA_K = '''You translate short station texts of a daily train quiz game from Croatian into {JEZIK}.
Input: one line per station, tab-separated: ort (id), name, text. name is the station's name in Croatian if it differs from the local name (an exonym), otherwise empty.
Rules:
- Output exactly one line per input line, tab-separated: ort, name, text. Same ids, same order, nothing else.
- name: the usual {JEZIK} name of the place if Croatian uses an exonym (e.g. Frankfurt na Majni); empty stays empty.
- text: translate the meaning in natural {JEZIK}; keep the playful tone, numbers, names and facts exactly; add nothing, leave nothing out.'''


def citaj(n):
    return json.loads((D / 'izvor' / f'{n}.json').read_text(encoding='utf-8'))


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def cisto(s):
    return (s or '').replace('\t', ' ').replace('\n', ' ').strip()


def zahtjevi(erfolge_samo=False):
    fam = citaj('erfolg_familien')
    en = {r['familie']: r for r in citaj('erfolg_texte') if r['sprache'] == 'en-GB'}
    ulaz = []
    for f in fam:                                    # izvor engleski, njemački samo za značenje (1. krug: Haiku je s njemačkim izvorom pisao njemački)
        e = en.get(f['id'], f)
        ulaz.append('\t'.join([f['id']] + [cisto(e.get(p) if f[p] else '') for p in POLJA_E]))
        ulaz.append('DE ' + '\t'.join([f['id']] + [cisto(f[p]) for p in POLJA_E]))
    req = [{'custom_id': f'e__{k}', 'params': {'model': MODEL, 'max_tokens': 8000, 'output_config': {'effort': 'low'},
            'system': UPUTA_E.format(JEZIK=j), 'messages': [{'role': 'user', 'content': '\n'.join(ulaz)}]}} for k, j in JEZICI.items()]
    if erfolge_samo:                                 # 2. krug: samo Erfolgi (kolodvori su gotovi)
        return [dict(r, custom_id=r['custom_id'].replace('e__', 'e2__')) for r in req]
    nt = citaj('netz_texte')
    for karta in sorted({r['karta'] for r in nt}):
        hr = [r for r in nt if r['karta'] == karta and r['sprache'] == 'hr']
        sad = '\n'.join('\t'.join([r['ort'], cisto(r['name']), cisto(r['text'])]) for r in hr)
        for k, j in KOLODVORI.items():
            req.append({'custom_id': f'k__{karta}_{k}', 'params': {'model': MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                        'system': UPUTA_K.format(JEZIK=j), 'messages': [{'role': 'user', 'content': sad}]}})
    return req


UPUTA_E3 = '''Translate into {JEZIK}. Each input line is: number<TAB>name<TAB>text<TAB>text_eins<TAB>hinweis, in English.
Output one line per input line, same order: number<TAB>name<TAB>text<TAB>text_eins<TAB>hinweis – translated into {JEZIK}.
Every word you write must be {JEZIK}. Keep the number and placeholders like {{n}} unchanged; always write all 4 tabs; empty fields stay empty.
These are achievement badges of a train quiz game: name = short badge title (1–3 words); text = short and friendly, informal "you"; hinweis = short mysterious hint.'''
TRECI = ['bg-BG', 'da-DK', 'hu-HU', 'lt-LT', 'el-GR']


def zahtjevi3():
    """3. krug: samo engleski, šifre kao brojevi (u 1. i 2. krugu Haiku je za ove jezike prepisivao njemački)."""
    fam = citaj('erfolg_familien')
    en = {r['familie']: r for r in citaj('erfolg_texte') if r['sprache'] == 'en-GB'}
    sad = '\n'.join('\t'.join([str(i)] + [cisto(en.get(f['id'], f).get(p) if f[p] else '') for p in POLJA_E]) for i, f in enumerate(fam, 1))
    return [{'custom_id': f'e3__{k}', 'params': {'model': MODEL, 'max_tokens': 8000, 'output_config': {'effort': 'low'},
             'system': UPUTA_E3.format(JEZIK=JEZICI[k]),
             'messages': [{'role': 'user', 'content': f'Translate these {len(fam)} lines into {JEZICI[k]}:\n\n' + sad}]}} for k in TRECI]


def stanje_dat():
    p = D / 'batch' / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(args):
    req = zahtjevi3() if '--treci' in args else zahtjevi('--erfolge' in args)
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    zi = sum(len(r['params']['messages'][0]['content']) * (0.6 if r['custom_id'][0] == 'e' else 1.15) for r in req)  # EN redci se ne vraćaju
    tu, ti = zn / 3.0, zi / 2.2 + 300 * len(req)                    # konzervativno: ne-latinična pisma i dijakritika troše više tokena
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    ne, nk = sum(r['custom_id'][0] == 'e' for r in req), sum(r['custom_id'][0] == 'k' for r in req)
    print(f'Haiku ({MODEL}): {len(req)} zahtjeva (Erfolgi {ne} jezika, kolodvori {nk}) ≈ {tu / 1e3:.0f} k ulaz + {ti / 1e3:.0f} k izlaz tokena '
          f'≈ {usd:.3f} $ (procjena; s pouke en varijanti ×3 = {3 * usd:.3f} $)')
    (D / 'batch').mkdir(exist_ok=True)
    ime = f'{"erfolge3" if "--treci" in args else "erfolge2" if "--erfolge" in args else "erfolge_kolodvori"}_{datetime.datetime.now():%Y%m%d_%H%M}'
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
        print(f'{s["id"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored}{"  (preuzeto)" if s["preuzeto"] else ""}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']:
            continue
        if c.messages.batches.retrieve(s['id']).processing_status != 'ended':
            print('Još nije gotovo.'); continue
        ul = iz = 0; greske = []
        (D / 'izlaz').mkdir(exist_ok=True)
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto')
            (D / 'izlaz' / f'{r.custom_id}.tsv').write_text(''.join(b.text for b in m.content if b.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 3), 'greske': greske})
        print(f'preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $' + (f' · greške: {greske}' if greske else ''))
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def spoji():
    """izlaz/ → final/erfolg_texte.json + final/netz_texte.json (retci kao u bazi) + nalazi.txt za Claudeov pregled."""
    fam = {f['id']: f for f in citaj('erfolg_familien')}
    nalazi, et, kt = [], [], []
    for k in JEZICI:
        p = D / 'izlaz' / f'e2__{k}.tsv'
        if k in KRUG1 or not p.exists():                # krug 2 za ove jezike prekinut nakon prvog retka → krug 1 (+ ispravci)
            p = D / 'izlaz' / f'e__{k}.tsv'
        if (D / 'izlaz' / f'e3__{k}.tsv').exists():
            p = D / 'izlaz' / f'e3__{k}.tsv'
        if not p.exists():
            nalazi.append(f'{k}: nema izlaza'); continue
        vid = set()
        redci = [l for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith(('EN ', 'DE '))]
        ids = list(fam)
        for j, l in enumerate(redci):
            d = (l.split('\t') + [''] * 5)[:5]
            if d[0].isdigit() and 0 < int(d[0]) <= len(ids):     # 3. krug: brojevi umjesto šifri
                d[0] = ids[int(d[0]) - 1]
            if d[0] not in fam and len(redci) == len(ids):       # model je preveo i šifru (ga-IE: fahrten → turas) → po redoslijedu
                d[0] = ids[j]
            if d[0] not in fam or d[0] in vid:
                continue
            vid.add(d[0]); f = fam[d[0]]
            vr = [x.strip() for x in d[1:] if x.strip()]
            izv = [p_ for p_ in POLJA_E if f[p_]]
            if len(vr) == len(izv):                             # prazno polje bez tabulatora → vrijednosti po poljima izvora
                red = {'familie': d[0], 'sprache': k, **{p_: None for p_ in POLJA_E}, **dict(zip(izv, vr))}
            else:
                red = {'familie': d[0], 'sprache': k, **{p_: (d[i + 1].strip() or None) for i, p_ in enumerate(POLJA_E)}}
            for p_ in POLJA_E:
                if bool(f[p_]) != bool(red[p_]):
                    nalazi.append(f'{k} {d[0]} {p_}: prazno/puno ne odgovara izvoru')
                if f[p_] and set(re.findall(r'\{\w+\}', f[p_])) != set(re.findall(r'\{\w+\}', red[p_] or '')):
                    nalazi.append(f'{k} {d[0]} {p_}: zamjenski znak {{n}} ne odgovara')
            et.append(red)
        if len(vid) != len(fam):
            nalazi.append(f'{k}: {len(fam) - len(vid)} Erfolga nedostaje: {sorted(set(fam) - vid)}')
    if (D / 'ispravci_erfolge.json').exists():                    # Claudeov pregled
        isp = {(x['familie'], x['sprache']): x for x in json.loads((D / 'ispravci_erfolge.json').read_text(encoding='utf-8'))}
        for r in et:
            r.update({k_: v for k_, v in isp.get((r['familie'], r['sprache']), {}).items() if k_ in POLJA_E})
    # de-CH: skripta (ß → ss), bez modela
    for f in fam.values():
        if any('ß' in (f[p_] or '') for p_ in POLJA_E):
            et.append({'familie': f['id'], 'sprache': 'de-CH', **{p_: (f[p_] or '').replace('ß', 'ss') or None for p_ in POLJA_E}})
    nt = citaj('netz_texte')
    for karta in sorted({r['karta'] for r in nt}):
        hr = {r['ort']: r for r in nt if r['karta'] == karta and r['sprache'] == 'hr'}
        for k in KOLODVORI:
            p = D / 'izlaz' / f'k__{karta}_{k}.tsv'
            if not p.exists():
                nalazi.append(f'{karta} {k}: nema izlaza'); continue
            vid = set()
            for l in p.read_text(encoding='utf-8').splitlines():
                d = (l.split('\t') + [''] * 3)[:3]
                if d[0] not in hr or d[0] in vid:
                    continue
                vid.add(d[0])
                if not d[2].strip():
                    nalazi.append(f'{karta} {k} {d[0]}: prazan tekst')
                kt.append({'karta': karta, 'ort': d[0], 'sprache': k, 'gruss': '', 'text': d[2].strip(),
                           'name': d[1].strip() or None, 'qa': 'ki'})
            if len(vid) != len(hr):
                nalazi.append(f'{karta} {k}: {len(hr) - len(vid)} kolodvora nedostaje: {sorted(set(hr) - vid)}')
    isp = {(x['karta'], x['ort'], x['sprache']): x['text'] for x in json.loads((D / 'ispravci_kolodvori.json').read_text(encoding='utf-8'))} \
        if (D / 'ispravci_kolodvori.json').exists() else {}
    for r in kt:                                                 # Claudeov pregled: ćirilica u sr, kroatizmi u bs
        r['text'] = isp.get((r['karta'], r['ort'], r['sprache']), r['text'])
    (D / 'final').mkdir(exist_ok=True)
    (D / 'final' / 'erfolg_texte.json').write_text(json.dumps(et, ensure_ascii=False, indent=0), encoding='utf-8')
    (D / 'final' / 'netz_texte.json').write_text(json.dumps(kt, ensure_ascii=False, indent=0), encoding='utf-8')
    (D / 'final' / 'nalazi.txt').write_text('\n'.join(nalazi) + '\n', encoding='utf-8')
    print(f'Erfolgi: {len(et)} redaka · kolodvori: {len(kt)} redaka · nalaza: {len(nalazi)}')


if __name__ == '__main__':
    a = sys.argv[1:] or ['?']
    {'posalji': lambda: posalji(a), 'stanje': stanje, 'preuzmi': preuzmi, 'spoji': spoji}.get(a[0], lambda: print(__doc__))()
