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
REG['v4'] = ('pl-V4', 'pl', 'V4 + Ukraine (PL, CZ, SK, HU, UA)', {
    'cs': 'Czech; translate common nouns (plants, animals, dishes, objects, games) into Czech, use the usual Czech form of places and historical names (Varšava, Krakov), keep proper names and brands; never leave Polish common nouns',
    'sk': 'Slovak; translate common nouns (plants, animals, dishes, objects, games) into Slovak, use the usual Slovak form of places and historical names (Varšava, Krakov), keep proper names and brands; never leave Polish common nouns',
    'hu': 'Hungarian; translate common nouns (plants, animals, dishes, objects, games) into Hungarian, use the usual Hungarian form of places and historical names (Varsó, Krakkó), keep proper names and brands; never leave Polish common nouns',
    'uk': 'Ukrainian in CYRILLIC script; translate common nouns into Ukrainian, write places and people in their usual Ukrainian Cyrillic form; never leave Polish words or Latin script as the name (brands written in Latin may stay Latin)'})
REG['iber'] = ('es-IBER', 'es', 'IBER (Spain, Portugal, Andorra, Gibraltar)', {
    'pt': 'European Portuguese (Portugal); translate common nouns (plants, animals, dishes, objects, games) into Portuguese, use the usual Portuguese form of places and historical names (Sevilha, Corunha), keep proper names and brands; never leave Spanish common nouns',
    'en': 'British English as used in Gibraltar (questions start with "Name"); translate common nouns into English, use the usual English form of places and historical names (Seville, Corunna), keep proper names, brands and Spanish dish names that English speakers use (paella, tapas); never leave Spanish common nouns'})
REG['benelux'] = ('nl-BENELUX', 'nl', 'BENELUX (Netherlands, Belgium, Luxembourg)', {
    'fr': 'French as used in Belgium and Luxembourg; translate common nouns (plants, animals, dishes, objects, games) into French, use the usual French form of places and historical names (Anvers, Bois-le-Duc, Malines), keep proper names and brands; never leave Dutch common nouns',
    'de': 'Standard German as used in Luxembourg and East Belgium; translate common nouns (plants, animals, dishes, objects, games) into German, use the usual German form of places and historical names (Antwerpen, Lüttich, Herzogenbusch), keep proper names and brands; never leave Dutch common nouns',
    'lb': 'Luxembourgish (Lëtzebuergesch, current official spelling); translate common nouns (plants, animals, dishes, objects, games) into Luxembourgish, use the usual Luxembourgish form of places (Lëtzebuerg, Esch-Uelzecht), keep proper names and brands; never leave Dutch common nouns'})
REG['nord'] = ('sv-NORD', 'sv', 'NORD (Nordic and Baltic countries: SE, NO, DK, FI, IS, EE, LV, LT)', {
    'nb': 'Norwegian Bokmål; translate common nouns (plants, animals, dishes, objects, games) into Norwegian, use the usual Norwegian form of places and historical names, keep proper names and brands; never leave Swedish common nouns',
    'da': 'Danish; translate common nouns (plants, animals, dishes, objects, games) into Danish, use the usual Danish form of places and historical names, keep proper names and brands; never leave Swedish common nouns',
    'fi': 'Finnish; translate common nouns (plants, animals, dishes, objects, games) into Finnish, use the usual Finnish form of places and historical names (Tukholma, Kööpenhamina), keep proper names and brands; never leave Swedish common nouns',
    'is': 'Icelandic; translate common nouns (plants, animals, dishes, objects, games) into Icelandic, use the usual Icelandic form of places and historical names (Stokkhólmur, Kaupmannahöfn), keep proper names and brands; never leave Swedish common nouns',
    'et': 'Estonian; translate common nouns (plants, animals, dishes, objects, games) into Estonian, use the usual Estonian form of places and historical names (Stockholm, Kopenhaagen), keep proper names and brands; never leave Swedish common nouns',
    'lv': 'Latvian; translate common nouns (plants, animals, dishes, objects, games) into Latvian, use the usual Latvian form of places and people (Stokholma, Kopenhāgena; Latvian spelling of foreign personal names with the original as alias), keep brands; never leave Swedish common nouns',
    'lt': 'Lithuanian; translate common nouns (plants, animals, dishes, objects, games) into Lithuanian, use the usual Lithuanian form of places and people (Stokholmas, Kopenhaga; Lithuanian form of foreign personal names with the original as alias), keep brands; never leave Swedish common nouns'})
REG['jie'] = ('ro-JIE', 'ro', 'JIE (South-East Europe: RO, MD, BG, GR, AL)', {
    'bg': 'Bulgarian (Cyrillic); translate common nouns (plants, animals, dishes, objects, games) into Bulgarian, use the usual Bulgarian form of places and people (Букурещ, Солун, Тирана), keep brands; Latin-script original as alias; never leave Romanian common nouns',
    'el': 'Modern Greek (Greek script); translate common nouns (plants, animals, dishes, objects, games) into Greek, use the usual Greek form of places and people (Βουκουρέστι, Σόφια, Τίρανα), keep brands; Latin-script original as alias; never leave Romanian common nouns',
    'sq': 'Albanian (standard, Latin script); translate common nouns (plants, animals, dishes, objects, games) into Albanian, use the usual Albanian form of places and people (Bukuresht, Selanik, Sofje), keep brands; never leave Romanian common nouns'})
REG['istok_az'] = ('az-ISTOK', 'az', 'Caucasus (AZ, GE, AM)', {
    'ka': 'Georgian (Georgian script); translate common nouns (plants, animals, dishes, objects, games) into Georgian, use the usual Georgian form of places and people (ბაქო, ერევანი, განჯა), keep brands; Latin-script original as alias; never leave Azerbaijani common nouns',
    'hy': 'Armenian (Armenian script, Eastern Armenian); translate common nouns (plants, animals, dishes, objects, games) into Armenian, use the usual Armenian form of places and people (Բաքու, Թբիլիսի, Գյանջա), keep brands; Latin-script original as alias; never leave Azerbaijani common nouns'})
REG['simplon'] = ('tr-SIMPLON', 'tr', 'Simplon (Turkey and the Turkish community in DE, AT, NL, BE, FR)', {
    'de': 'Standard German (Germany); translate common nouns (plants, animals, dishes, objects, games) into German, use the usual German form of places and people (Istanbul, Izmir, Antalya), keep brands and Turkish dish names German speakers use (Döner, Baklava, Lahmacun); never leave Turkish common nouns',
    'fr': 'French (France and Belgium); translate common nouns (plants, animals, dishes, objects, games) into French, use the usual French form of places and people (Istanbul, Smyrne/Izmir, Ankara), keep brands and Turkish dish names French speakers use (kebab, baklava); never leave Turkish common nouns',
    'nl': 'Dutch (Netherlands and Flanders); translate common nouns (plants, animals, dishes, objects, games) into Dutch, use the usual Dutch form of places and people (Istanboel, Izmir, Ankara), keep brands and Turkish dish names Dutch speakers use (döner, baklava, lahmacun); never leave Turkish common nouns'})
IZVOR_IME = {'nl': 'Dutch', 'es': 'Spanish', 'it': 'Italian', 'de': 'German', 'hr': 'Croatian', 'pl': 'Polish', 'sv': 'Swedish', 'ro': 'Romanian', 'az': 'Azerbaijani', 'tr': 'Turkish'}
ED = '03' if sys.argv[2] in ('v4', 'iber', 'benelux', 'nord', 'jie', 'istok_az', 'simplon') else '02'   # V4: izdanje 03 (16. 12.)
UP_PIT = """You translate quiz questions of the Interrail game "V4 + Ukraine" from Polish into Ukrainian (Cyrillic). Each question has its code, the question
and the rules ("what counts"). Translate both naturally, as a Ukrainian quiz would say it (question starts with "Назви"). Keep the meaning and limits exactly.
Output (only this, one line per question, tab between fields):
<code>\t<question>\t<rules>
"""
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


def novi(j=None):
    """Novi odgovori (dopuna) iz sql_ir: spojeno.json + max.json → isti kodovi kao u bazi."""
    if reg in ('iber', 'benelux', 'nord', 'jie', 'istok_az', 'simplon'):   # novi iz upisa 17. 12. (sql_<reg>.mjs → upis_novi.json)
        po = {}
        for x in json.loads((OV / reg / 'upis_novi.json').read_text(encoding='utf-8')):
            po.setdefault(x['f'], []).append({'nr': x['c'].rsplit('_', 1)[1], 'name': x['n'], 'aliase': (x['a'] or [])[:5]})
        return po
    if reg == 'v4':   # cs/sk/hu: novi iz upisa 16. 12.; uk: cijela liga (ukrajinski još nema)
        po = {}
        if j == 'uk':
            for x in json.loads((OV / 'v4' / 'uk_sve.json').read_text(encoding='utf-8')):
                po.setdefault(x['f'], []).append({'nr': x['c'].rsplit('_', 1)[1], 'name': x['n'], 'aliase': (x['a'] or [])[:5]})
        else:
            fx = OV / 'v4' / 'fali_csskhu.json'   # 14. 12. Sonnet produljenje bez cs/sk/hu
            for x in json.loads((OV / 'v4' / 'upis_novi.json').read_text(encoding='utf-8')) + (json.loads(fx.read_text(encoding='utf-8')) if fx.exists() else []):
                po.setdefault(x['f'], []).append({'nr': x['c'].rsplit('_', 1)[1], 'name': x['n'], 'aliase': x['a']})
        return po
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
                if reg in ('istok_az', 'v4') and len(s) >= 4 and s[2].strip(): s = [s[0], s[2], s[3]]   # tu je Haiku vratio i izvorni naziv: nr, izvor, prijevod, aliasi (exyu/jie: 2. stupac je prijevod)
                out[f'{q}_{s[0].strip()}'] = (s[1].strip()[:200], [a.strip() for a in (s[2] if len(s) > 2 else '').split(';') if a.strip()])
    return out


def stanje_dat():
    p = D / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def kljuc():
    return (Path.home() / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def posalji():
    fr = {p['code']: p['frage'] for p in json.loads((OV / reg / 'poznatost' / 'ulaz.json').read_text(encoding='utf-8'))}
    req = []
    if reg == 'v4' and '--fali' not in sys.argv:   # pitanja na ukrajinski
        pit = json.loads((OV / reg / 'poznatost' / 'ulaz.json').read_text(encoding='utf-8'))
        for k in range(0, len(pit), 20):
            txt = '\n'.join(f'{p["code"]}\t{p["frage"]}\t{p["grenzen"]}' for p in pit[k:k + 20])
            req.append({'custom_id': f'ukpit__{k // 20 + 1:03d}', 'params': {'model': MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                        'system': UP_PIT, 'messages': [{'role': 'user', 'content': txt}]}})
    for j, opis in prev.items():
        po = novi(j)
        gotovo = ima(j) if '--fali' in sys.argv else {}
        paket, n, k = [], 0, 0
        kod = [c for c in po if any(f'{c}_{x["nr"]}' not in gotovo for x in po[c])]
        for c in kod + [None]:
            if c is None or (n + len(po[c]) > 200 and paket):
                if paket:
                    k += 1
                    txt = '\n\n'.join(f'Q\t{cc}\t{fr.get(cc, "")}\n' + '\n'.join(
                        f'{x["nr"]}\t{x["name"]}\t{"; ".join(x["aliase"])}' for x in po[cc] if f'{cc}_{x["nr"]}' not in gotovo) for cc in paket)
                    req.append({'custom_id': f'{j}__{"f" + datetime.datetime.now().strftime("%H%M%S") if "--fali" in sys.argv else ""}{k:03d}', 'params': {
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
    for j in prev:
        po = novi(j)
        tr = ima(j); red, fali = [], 0
        for c, xs in po.items():
            for x in xs:
                k = f'{c}_{x["nr"]}'
                if k not in tr: fali += 1; red.append(f'{k}\t{x["name"]}\t???\t'); continue
                red.append(f'{k}\t{x["name"]}\t{tr[k][0]}\t{"; ".join(tr[k][1])}')
        (D / f'{j}.tsv').write_text('\n'.join(red), encoding='utf-8')
        print(j, len(red), 'fali', fali)


def sql():
    isp = {}
    for j in prev:   # ručni ispravci pregleda: ispravci_<j>.tsv (kod, naziv, aliasi; naziv '-' = izbaci prijevod → odgovor ostaje bez retka)
        f = D / f'ispravci_{j}.tsv'
        if f.exists():
            for l in f.read_text(encoding='utf-8').splitlines():
                s = l.split('\t')
                if len(s) >= 2: isp[(j, s[0])] = (s[1], [a.strip() for a in (s[2] if len(s) > 2 else '').split(';') if a.strip()])
    pref = f'{ {"v4": "20261216235500", "iber": "20261217032000", "benelux": "20261217042000", "nord": "20261217122000", "jie": "20261217142000", "istok_az": "20261217212000", "simplon": "20261217222000"}.get(reg, "20261215160000")}_ir_{reg}_prijevod'
    for f in MIG.glob(pref + '_*.sql'): f.unlink()
    dijelovi = []
    for j in prev:
        po = novi(j)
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
                f"select '{ED}', '{zg}', x.c, '{j}', x.n, coalesce(x.a, '{{}}'), i.pv_monat, i.pv_quelle, i.pv_hinweis, 1, '00'\n"
                f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, n text, a text[])\n"
                f"join public.katalog_antworten_text i on i.edition = '{ED}' and i.zielgruppe = '{zg}' and i.code = x.c and i.sprache = '{jez}'\n"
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
                        f"where t.edition = '{ED}' and t.zielgruppe = '{zg}' and t.sprache = 'en' and t.code = x.c;\n")
        print('en popravak', len(rows))
    dijelovi.append(''.join(
        f"update public.katalog_antworten_text t set pv_monat = i.pv_monat, pv_quelle = i.pv_quelle, pv_hinweis = i.pv_hinweis, geaendert = now()\n"
        f"from public.katalog_antworten_text i where i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = '{jez}'\n"
        f"and t.edition = '{ED}' and t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.pv_monat is distinct from i.pv_monat;\n" for j in prev))
    for i, s in enumerate(dijelovi, 1):
        p = MIG / f'{pref}_{i:02d}.sql'
        p.write_text(f'-- IR {zg}: prijevod dopune (Haiku Batch + pregled Claude) i pv s {jez} na ostale jezike. Generira _tmp/dopuna_ir/prijevod_ir.py\nbegin;\n{s}commit;\n', encoding='utf-8')
        print(p.name, p.stat().st_size // 1024, 'KB')


{'posalji': posalji, 'stanje': stanje, 'preuzmi': preuzmi, 'tsv': tsv, 'sql': sql}[cmd]()
