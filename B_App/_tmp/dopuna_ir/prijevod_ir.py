# Prijevod dopune IR lige na dodatne jezike regije (Haiku Batch, bez razmišljanja). Dogovor Kresimir 15. 12. 2026.
# Prompt = isti kao 14. 12. (_tmp/ir_produljenje/spoji.py UP) da stari i novi prijevodi budu složeni jednako.
#   py -X utf8 prijevod_ir.py posalji apen [--da] [--fali]
#   py -X utf8 prijevod_ir.py stanje apen | preuzmi apen
#   py -X utf8 prijevod_ir.py tsv apen      – prijevodi/<jezik>.tsv za pregled (kod, it, prijevod, aliasi)
#   py -X utf8 prijevod_ir.py sql apen      – novi retci en/mt (pv iz it) + pv s it na en/mt za sve odgovore lige
import json, sys, re, datetime
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
OV = Path(__file__).parent
MIG = OV.parent.parent / 'supabase' / 'migrations'
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)
REG = {'apen': ('it-APEN', 'it', 'APEN', {'en': 'English as used in Malta (questions start with "Name"); write English, never Maltese',
                                          'mt': 'Maltese (questions start with "Semmi"); translate common nouns (plants, animals, dishes, characters, games) into Maltese, keep proper names'})}
REG['dach'] = ('de-DACH', 'de', 'DACH', {
    'chf': 'French as used in French-speaking Switzerland (Romandie); translate common nouns (plants, animals, dishes, objects, games) into French, keep proper names and brands; never leave German common nouns',
    'chi': 'Italian as used in Italian-speaking Switzerland (Ticino); translate common nouns (plants, animals, dishes, objects, games) into Italian, keep proper names and brands; never leave German common nouns'})
REG['exyu'] = ('hr-EXYU', 'hr', 'EXYU (former Yugoslavia: HR, RS, BA, SI, ME, MK, XK)', {
    'sr': 'Serbian, Latin script, ekavian (questions start with "Navedi"); use the usual Serbian word (paradajz, šargarepa, hleb); keep proper names',
    'bs': 'Bosnian, Latin script, ijekavian (questions start with "Navedi"); use the usual Bosnian word (paradajz, mrkva, hljeb); keep proper names',
    'sl': 'Slovenian (questions start with "Navedi"/"Naštej"); translate common nouns (plants, animals, dishes, objects, games) into Slovenian, keep proper names and brands; never leave Croatian common nouns',
    'mk': 'Macedonian in CYRILLIC script; translate common nouns into Macedonian, write proper names in Macedonian Cyrillic transliteration; add the Latin original as alias for brands and foreign names; never leave Croatian words or Latin script as the name',
    'sq': 'Albanian as used in Kosovo; translate common nouns (plants, animals, dishes, objects, games) into Albanian, keep proper names and brands; never leave Croatian common nouns'})
IZVOR_IME = {'it': 'Italian', 'de': 'German', 'hr': 'Croatian'}
cmd, reg = sys.argv[1], sys.argv[2]
zg, jez, ime, prev = REG[reg]
D = OV / reg / 'prijevod'
(D / 'izlaz').mkdir(parents=True, exist_ok=True)
UP = """You translate answers of a quiz list from {izvor} into {jezik} – for players of the Interrail game "{regija}".
For each question you get its text (for context) and numbered answers. Rules: each answer = the name a speaker of this language really uses
(places, brands, dishes, people: usual form in this language; otherwise the original). Aliases = other usual spellings in this language.
Add nothing, leave nothing out, keep the numbers. Every number exactly once.
Output (only this, tab between fields):
Q\\t<code>
<number>\\t<name>\\t<alias1; alias2>
"""


def novi():
    """Novi odgovori (dopuna) iz sql_ir: spojeno.json + max.json → isti kodovi kao u bazi."""
    d = json.loads((OV / reg / ('konacno.json' if reg in ('dach', 'exyu') else 'spojeno.json')).read_text(encoding='utf-8'))
    mx = json.loads((OV / reg / 'max.json').read_text(encoding='utf-8'))
    po = {}
    for k in sorted(d):
        n = mx[k]
        for a in d[k]['novi']:
            if reg not in ('dach', 'exyu') and a[-1] != '@claude': continue
            n += 1
            po.setdefault(k, []).append({'nr': f'{n:03d}', 'name': a[0], 'aliase': a[1:-1][:5]})
    return po


def ima(j):
    out, q = {}, None
    for f in sorted((D / 'izlaz').glob(f'{j}__*.txt')):
        for red in f.read_text(encoding='utf-8').splitlines():
            s = red.split('\t')
            if s[0].strip() == 'Q' and len(s) >= 2:
                q = s[1].strip()
            elif q and re.fullmatch(r"\d{3,4}", s[0].strip()) and len(s) >= 2 and s[1].strip():
                out[f'{q}_{s[0].strip()}'] = (s[1].strip()[:200], [a.strip() for a in (s[2] if len(s) > 2 else '').split(';') if a.strip()])
    return out


def stanje_dat():
    p = D / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def kljuc():
    return (Path.home() / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def posalji():
    po = novi()
    fr = {p['code']: p['frage'] for p in json.loads((OV / reg / 'poznatost' / 'ulaz.json').read_text(encoding='utf-8'))}
    req = []
    for j, opis in prev.items():
        gotovo = ima(j) if '--fali' in sys.argv else {}
        paket, n, k = [], 0, 0
        kod = [c for c in po if any(f'{c}_{x["nr"]}' not in gotovo for x in po[c])]
        for c in kod + [None]:
            if c is None or (n + len(po[c]) > 200 and paket):
                if paket:
                    k += 1
                    txt = '\n\n'.join(f'Q\t{cc}\t{fr.get(cc, "")}\n' + '\n'.join(
                        f'{x["nr"]}\t{x["name"]}\t{"; ".join(x["aliase"])}' for x in po[cc] if f'{cc}_{x["nr"]}' not in gotovo) for cc in paket)
                    req.append({'custom_id': f'{j}__{"f" if "--fali" in sys.argv else ""}{k:03d}', 'params': {
                        'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                        'system': UP.format(izvor=IZVOR_IME[jez], jezik=opis, regija=ime), 'messages': [{'role': 'user', 'content': txt}]}})
                paket, n = [], 0
            if c is not None:
                paket.append(c); n += len(po[c])
    if 'en' in prev and (D / 'en_popravak.json').exists() and '--fali' not in sys.argv:   # stari en retci na malteškom → ponovno it → en
        po2 = {}
        for x in json.loads((D / 'en_popravak.json').read_text(encoding='utf-8')):
            po2.setdefault(x['f'], []).append({'nr': x['c'].split('_')[1], 'name': x['n'], 'aliase': x['a'] or []})
        kl = list(po2)
        for k in range(0, len(kl), 12):
            txt = '\n\n'.join(f'Q\t{cc}\t{fr.get(cc, "")}\n' + '\n'.join(f'{x["nr"]}\t{x["name"]}\t{"; ".join(x["aliase"])}' for x in po2[cc]) for cc in kl[k:k + 12])
            req.append({'custom_id': f'enfix__{k // 12 + 1:03d}', 'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                        'system': UP.format(izvor='Italian', jezik=prev['en'], regija=ime), 'messages': [{'role': 'user', 'content': txt}]}})
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.2; ti = tu * 3
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'{MODEL}: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz ≈ {usd:.3f} $')
    if '--da' not in sys.argv:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = stanje_dat(); st.append({'id': b.id, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
                                   'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')
    print('Poslano:', b.id)


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(s['id'], b.processing_status, f'ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']: continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print('još nije gotovo'); continue
        ul = iz = 0; gr = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                gr.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message; ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens': gr.append(f'{r.custom_id}: max_tokens')
            (D / 'izlaz' / f'{r.custom_id}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update(preuzeto=True, ulaz=ul, izlaz=iz, usd=round(usd, 4), greske=gr)
        print(f'preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $', gr)
    (D / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')


def tsv():
    po = novi()
    for j in prev:
        tr = ima(j); red, fali = [], 0
        for c, xs in po.items():
            for x in xs:
                k = f'{c}_{x["nr"]}'
                if k not in tr: fali += 1; red.append(f'{k}\t{x["name"]}\t???\t'); continue
                red.append(f'{k}\t{x["name"]}\t{tr[k][0]}\t{"; ".join(tr[k][1])}')
        (D / f'{j}.tsv').write_text('\n'.join(red), encoding='utf-8')
        print(j, len(red), 'fali', fali)


def sql():
    po = novi()
    isp = {}
    for j in prev:   # ručni ispravci pregleda: ispravci_<j>.tsv (kod, naziv, aliasi; naziv '-' = izbaci prijevod → odgovor ostaje bez retka)
        f = D / f'ispravci_{j}.tsv'
        if f.exists():
            for l in f.read_text(encoding='utf-8').splitlines():
                s = l.split('\t')
                if len(s) >= 2: isp[(j, s[0])] = (s[1], [a.strip() for a in (s[2] if len(s) > 2 else '').split(';') if a.strip()])
    pref = f'20261215160000_ir_{reg}_prijevod'
    for f in MIG.glob(pref + '_*.sql'): f.unlink()
    dijelovi = []
    for j in prev:
        tr = ima(j); rows = []
        for c, xs in po.items():
            for x in xs:
                k = f'{c}_{x["nr"]}'
                v = isp.get((j, k), tr.get(k))
                if not v or v[0] == '-': continue
                tal = {s.lower() for s in [x['name']] + x['aliase']}   # bez miješanja jezika: oblici izvora nisu aliasi dodatnih jezika
                rows.append({'c': k, 'n': v[0], 'a': [a for a in v[1] if a.lower() != v[0].lower() and a.lower() not in tal][:5]})
        for i in range(0, len(rows), 3000):
            data = json.dumps(rows[i:i + 3000], ensure_ascii=False).replace("'", "''")
            dijelovi.append(
                f"insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)\n"
                f"select '02', '{zg}', x.c, '{j}', x.n, coalesce(x.a, '{{}}'), i.pv_monat, i.pv_quelle, i.pv_hinweis, 1, '00'\n"
                f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, n text, a text[])\n"
                f"join public.katalog_antworten_text i on i.edition = '02' and i.zielgruppe = '{zg}' and i.code = x.c and i.sprache = '{jez}'\n"
                f"on conflict (edition, zielgruppe, code, sprache) do nothing;\n")
        print(j, len(rows), 'prijevoda')
    fx = D / 'en_popravak.json'
    if 'en' in prev and fx.exists():   # stari en retci na malteškom → novi engleski prijevod
        tr, q = {}, None
        for f in sorted((D / 'izlaz').glob('enfix__*.txt')):
            for red in f.read_text(encoding='utf-8').splitlines():
                s = red.split('\t')
                if s[0].strip() == 'Q' and len(s) >= 2: q = s[1].strip()
                elif q and re.fullmatch(r"\d{3,4}", s[0].strip()) and len(s) >= 2 and s[1].strip():
                    tr[f'{q}_{s[0].strip()}'] = (s[1].strip()[:200], [a.strip() for a in (s[2] if len(s) > 2 else '').split(';') if a.strip()])
        rows = []
        for x in json.loads(fx.read_text(encoding='utf-8')):
            v = isp.get(('en', x['c']), tr.get(x['c']))
            if not v or v[0] == '-' or v[0] == x['en']: continue
            tal = {s.lower() for s in [x['n']] + (x['a'] or [])}
            rows.append({'c': x['c'], 'n': v[0], 'a': [a for a in v[1] if a.lower() != v[0].lower() and a.lower() not in tal][:5]})
        (D / 'en_popravak_promjene.tsv').write_text('\n'.join(f"{r['c']}\t{r['n']}\t{'; '.join(r['a'])}" for r in rows), encoding='utf-8')
        data = json.dumps(rows, ensure_ascii=False).replace("'", "''")
        dijelovi.append(f"update public.katalog_antworten_text t set name = x.n, aliase = coalesce(x.a, '{{}}'), geaendert = now()\n"
                        f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, n text, a text[])\n"
                        f"where t.edition = '02' and t.zielgruppe = '{zg}' and t.sprache = 'en' and t.code = x.c;\n")
        print('en popravak', len(rows))
    dijelovi.append(''.join(
        f"update public.katalog_antworten_text t set pv_monat = i.pv_monat, pv_quelle = i.pv_quelle, pv_hinweis = i.pv_hinweis, geaendert = now()\n"
        f"from public.katalog_antworten_text i where i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = '{jez}'\n"
        f"and t.edition = '02' and t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.pv_monat is distinct from i.pv_monat;\n" for j in prev))
    for i, s in enumerate(dijelovi, 1):
        p = MIG / f'{pref}_{i:02d}.sql'
        p.write_text(f'-- IR {zg}: prijevod dopune (Haiku Batch + pregled Claude) i pv s {jez} na ostale jezike. Generira _tmp/dopuna_ir/prijevod_ir.py\nbegin;\n{s}commit;\n', encoding='utf-8')
        print(p.name, p.stat().st_size // 1024, 'KB')


{'posalji': posalji, 'stanje': stanje, 'preuzmi': preuzmi, 'tsv': tsv, 'sql': sql}[cmd]()
