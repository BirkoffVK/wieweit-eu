# Duel ed_02 za jezike bez duela (Kresimir 14. 12. 2026: „pusti sve, kvalitetu provjeravamo kada bude gotovo, prilagodi upute“).
# Izvor: en-GB ed_02 (13.160 pitanja bez britanske geografije, laender:GB) → Haiku Batch po jeziku → duell_fragen / _optionen / _texte
# na nacionalnoj skupini jezika (duel ide po jeziku: spieler_duell_jezik bira skupinu sa sprache = jezik igrača).
#   py -X utf8 prevedi.py posalji [jezici] [--da]   – procjena / slanje (bez jezika: svi)
#   py -X utf8 prevedi.py stanje | preuzmi
#   py -X utf8 prevedi.py spoji                     – izlaz/<j>/NNN.txt → final/<j>.json + izvjestaj.txt (+ paketi za ponovo)
#   py -X utf8 prevedi.py sql [jezici]              – final → supabase/migrations/20261214500000_duel_<j>_NN.sql
import datetime, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
ir.D = D
P = 60
MIG = D.parent.parent / 'supabase' / 'migrations'

# kod jezika (sprache): skupina, ISO (prefiks šifre), jezik, zemlja, grad, opis, pismo, egzonimi
L = {
    'es': ('es-ES', 'ES', 'Spanish', 'Spain', 'Madrid', 'standard European Spanish (Spain), tú-form addressing the player.', 'Latin.', 'Londres, Múnich, Colonia, Viena, Ginebra, Venecia, Florencia, Moscú'),
    'pt': ('pt-PT', 'PT', 'European Portuguese', 'Portugal', 'Lisboa', 'European Portuguese (Portugal, not Brazilian): comboio, autocarro, telemóvel, equipa.', 'Latin.', 'Londres, Munique, Colónia, Viena, Genebra, Veneza, Florença, Moscovo'),
    'nl': ('nl-NL', 'NL', 'Dutch', 'the Netherlands', 'Amsterdam', 'standard Dutch as used in the Netherlands.', 'Latin.', 'Londen, München, Keulen, Wenen, Genève, Venetië, Parijs, Brussel, Moskou'),
    'da': ('da-DK', 'DK', 'Danish', 'Denmark', 'København', 'standard Danish (rigsdansk).', 'Latin (æ, ø, å).', 'London, München, Köln, Wien, Genève, Venedig, Rom, Moskva'),
    'sv': ('sv-SE', 'SE', 'Swedish', 'Sweden', 'Stockholm', 'standard Swedish (rikssvenska).', 'Latin (å, ä, ö).', 'London, München, Köln, Wien, Genève, Venedig, Rom, Moskva'),
    'nb': ('nb-NO', 'NO', 'Norwegian Bokmål', 'Norway', 'Oslo', 'Norwegian Bokmål (not Nynorsk, not Danish).', 'Latin (æ, ø, å).', 'London, München, Köln, Wien, Genève, Venezia, Roma, Moskva'),
    'fi': ('fi-FI', 'FI', 'Finnish', 'Finland', 'Helsinki', 'standard Finnish (yleiskieli).', 'Latin (ä, ö).', 'Lontoo, München, Köln, Wien, Geneve, Venetsia, Rooma, Tukholma, Moskova'),
    'is': ('is-IS', 'IS', 'Icelandic', 'Iceland', 'Reykjavík', 'standard Icelandic.', 'Latin (þ, ð, æ, ö).', 'Lundúnir, München, Köln, Vín, Genf, Feneyjar, Róm, Kaupmannahöfn, Moskva'),
    'ga': ('ga-IE', 'IE', 'Irish (Gaeilge)', 'Ireland', 'Baile Átha Cliath', 'standard Irish (An Caighdeán Oifigiúil).', 'Latin (á, é, í, ó, ú).', 'Londain, München, Köln, Vín, An Róimh, Páras, An Bhruiséil, Moscó'),
    'mt': ('mt-MT', 'MT', 'Maltese', 'Malta', 'Valletta', 'standard Maltese (not English, not Italian).', 'Latin (ċ, ġ, ħ, ż, għ).', 'Londra, Monaku, Kolonja, Vjenna, Ġinevra, Venezja, Ruma, Pariġi, Moska'),
    'lb': ('lb-LU', 'LU', 'Luxembourgish', 'Luxembourg', 'Lëtzebuerg', 'Luxembourgish (Lëtzebuergesch) in the official spelling, not German.', 'Latin (ë, é).', 'London, München, Köln, Wien, Genf, Venedeg, Roum, Paräis, Bréissel'),
    'pl': ('pl-PL', 'PL', 'Polish', 'Poland', 'Warszawa', 'standard Polish.', 'Latin (ą, ć, ę, ł, ń, ó, ś, ź, ż).', 'Londyn, Monachium, Kolonia, Wiedeń, Genewa, Wenecja, Rzym, Moskwa'),
    'cs': ('cs-CZ', 'CZ', 'Czech', 'the Czech Republic', 'Praha', 'standard Czech (spisovná čeština).', 'Latin (č, ř, š, ž, ů …).', 'Londýn, Mnichov, Kolín nad Rýnem, Vídeň, Ženeva, Benátky, Řím, Moskva'),
    'sk': ('sk-SK', 'SK', 'Slovak', 'Slovakia', 'Bratislava', 'standard Slovak (not Czech).', 'Latin (č, ľ, š, ž, ô, ä …).', 'Londýn, Mníchov, Kolín nad Rýnom, Viedeň, Ženeva, Benátky, Rím, Moskva'),
    'hu': ('hu-HU', 'HU', 'Hungarian', 'Hungary', 'Budapest', 'standard Hungarian.', 'Latin (ő, ű …).', 'London, München, Köln, Bécs, Genf, Velence, Róma, Moszkva'),
    'ro': ('ro-RO', 'RO', 'Romanian', 'Romania', 'București', 'standard Romanian.', 'Latin with ș and ț (comma below).', 'Londra, München, Köln, Viena, Geneva, Veneția, Roma, Moscova'),
    'bg': ('bg-BG', 'BG', 'Bulgarian', 'Bulgaria', 'София', 'standard Bulgarian (not Russian, not Macedonian).', 'Cyrillic only; brands, abbreviations and symbols stay in Latin.', 'Лондон, Мюнхен, Кьолн, Виена, Женева, Венеция, Рим, Москва'),
    'el': ('el-GR', 'GR', 'Greek', 'Greece', 'Αθήνα', 'standard Modern Greek.', 'Greek alphabet with accents; brands, abbreviations and symbols stay in Latin.', 'Λονδίνο, Μόναχο, Κολωνία, Βιέννη, Γενεύη, Βενετία, Ρώμη, Μόσχα'),
    'tr': ('tr-TR', 'TR', 'Turkish', 'Türkiye', 'İstanbul', 'standard Turkish.', 'Latin (ç, ğ, ı, İ, ö, ş, ü).', 'Londra, Münih, Köln, Viyana, Cenevre, Venedik, Roma, Moskova'),
    'uk': ('uk-UA', 'UA', 'Ukrainian', 'Ukraine', 'Київ', 'standard Ukrainian (not Russian, no Russianisms).', 'Cyrillic only (і, ї, є, ґ); brands, abbreviations and symbols stay in Latin.', 'Лондон, Мюнхен, Кельн, Відень, Женева, Венеція, Рим, Київ'),
    'ru': ('ru-RU', 'RU', 'Russian', 'Russian-speaking communities in Europe', 'Рига', 'standard Russian.', 'Cyrillic only; brands, abbreviations and symbols stay in Latin.', 'Лондон, Мюнхен, Кёльн, Вена, Женева, Венеция, Рим, Киев'),
    'et': ('et-EE', 'EE', 'Estonian', 'Estonia', 'Tallinn', 'standard Estonian.', 'Latin (õ, ä, ö, ü, š, ž).', 'London, München, Köln, Viin, Genf, Veneetsia, Rooma, Moskva'),
    'lv': ('lv-LV', 'LV', 'Latvian', 'Latvia', 'Rīga', 'standard Latvian.', 'Latin (ā, č, ē, ģ, ī, ķ, ļ, ņ, š, ū, ž).', 'Londona, Minhene, Ķelne, Vīne, Ženēva, Venēcija, Roma, Maskava'),
    'lt': ('lt-LT', 'LT', 'Lithuanian', 'Lithuania', 'Vilnius', 'standard Lithuanian.', 'Latin (ą, č, ę, ė, į, š, ų, ū, ž).', 'Londonas, Miunchenas, Kelnas, Viena, Ženeva, Venecija, Roma, Maskva'),
    'az': ('az-AZ', 'AZ', 'Azerbaijani', 'Azerbaijan', 'Bakı', 'standard Azerbaijani (not Turkish).', 'Latin (ə, ğ, ı, ö, ş, ü, ç, x, q).', 'London, Münxen, Köln, Vyana, Cenevrə, Venesiya, Roma, Moskva'),
    'hy': ('hy-AM', 'AM', 'Eastern Armenian', 'Armenia', 'Երևան', 'standard Eastern Armenian (reformed orthography).', 'Armenian alphabet only; brands, abbreviations and symbols stay in Latin.', 'Լոնդոն, Մյունխեն, Քյոլն, Վիեննա, Ժնև, Վենետիկ, Հռոմ, Մոսկվա'),
    'ka': ('ka-GE', 'GE', 'Georgian', 'Georgia', 'თბილისი', 'standard Georgian.', 'Georgian alphabet (Mkhedruli) only; brands, abbreviations and symbols stay in Latin.', 'ლონდონი, მიუნხენი, კიოლნი, ვენა, ჟენევა, ვენეცია, რომი, მოსკოვი'),
}


def izvor():
    t = (D / 'izvor' / 'duel.json').read_text(encoding='utf-8')
    return json.loads(t[t.index('{'):])['rows']


def cisto(s):
    return (s or '').replace('\t', ' ').replace('\n', ' ').strip()


def blok(r):
    return '\n'.join(['\t'.join(['Q', r['id'], cisto(r['frage'])])]
                     + ['\t'.join([str(o['nr']), '*' if o['r'] else '-', cisto(o['t']), cisto(o['e'])]) for o in r['opt']])


def upute(j):
    zg, iso, jez, zem, grad, opis, pismo, mjesta = L[j]
    t = (D / 'upute.md').read_text(encoding='utf-8')
    for k, v in {'JEZIK': jez, 'ZEMLJA': zem, 'GRAD': grad, 'OPIS': opis, 'PISMO': pismo, 'MJESTA': mjesta}.items():
        t = t.replace('{' + k + '}', v)
    return t


def paketi():
    R = izvor()
    return [R[i:i + P] for i in range(0, len(R), P)]


def posalji(jj, args):
    pk = paketi()
    if '--ponovo' in args:  # samo pitanja iz izvjestaja (nedostaju / neispravna), novi paketi p01…
        po = json.loads((D / 'ponovo.json').read_text(encoding='utf-8'))
        R = {x['id']: x for x in izvor()}
        kr = 'p' + datetime.datetime.now().strftime('%H%M')
        pk_j = {j: [[R[c] for c in po.get(j, [])[i:i + P]] for i in range(0, len(po.get(j, [])), P)] for j in jj}
    else:
        kr, pk_j = '', {j: pk for j in jj}
    req = []
    for j in jj:
        up = upute(j)
        for i, d in enumerate(pk_j[j], 1):
            cid = f'{j}__{kr}{i:03d}'
            req.append({'custom_id': cid, 'params': {'model': ir.MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'low'},
                        'system': up, 'messages': [{'role': 'user', 'content': '\n\n'.join(blok(x) for x in d)}]}})
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    usd = tu / 1e6 * ir.CIJENA[0] + 1.6 * tu / 1e6 * ir.CIJENA[1]
    print(f'Haiku duel {len(jj)} jezika: {len(req)} zahtjeva ≈ {tu / 1e6:.1f} M ulaz ≈ {usd:.2f} $ (procjena)')
    if '--da' not in args:
        print('Nije poslano (bez --da).'); return
    import anthropic
    c = anthropic.Anthropic(api_key=ir.kljuc())
    st = ir.stanje_dat()
    for i in range(0, len(req), 5000):  # više batcheva radi veličine (≤ 256 MB, ≤ 100k zahtjeva)
        b = c.messages.batches.create(requests=req[i:i + 5000])
        st.append({'id': b.id, 'ime': f'duel_{i // 5000 + 1}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req[i:i + 5000]),
                   'procjena_usd': round(usd * len(req[i:i + 5000]) / len(req), 3), 'poslano': datetime.datetime.now().isoformat(timespec='seconds'),
                   'preuzeto': False, 'izlaz': 'izlaz_batch'})
        print(f'Poslano: {b.id} ({len(req[i:i + 5000])})')
    (D / 'batch').mkdir(exist_ok=True)
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def preuzmi():
    ir.preuzmi()
    for f in sorted((D / 'izlaz_batch').glob('*__*.txt')):
        j, n = f.stem.split('__')
        (D / 'izlaz' / j).mkdir(parents=True, exist_ok=True)
        (D / 'izlaz' / j / f'{n}.txt').write_text(f.read_text(encoding='utf-8'), encoding='utf-8')


def parsiraj(txt):
    res, cur = {}, None
    for l in txt.replace('⇥', '\t').splitlines():
        l = l.rstrip('\r')
        if not l.strip() or l.startswith('```'):
            continue
        m = re.match(r'^\?\s*(GB-[\d.]+-\d{3})\s*(.*)$', l)
        if m:
            res[m.group(1)] = {'st': '?', 'razlog': m.group(2).strip()}; cur = None; continue
        f = l.split('\t')
        if f[0].strip() == 'Q' and len(f) >= 3:
            cur = {'st': 'T', 'q': ' '.join(x.strip() for x in f[2:] if x.strip()), 'opt': {}}; res[f[1].strip()] = cur; continue
        f[0] = f[0].strip().rstrip('*').strip()
        if cur is not None and f[0] in ('1', '2', '3', '4') and len(f) >= 2:
            f = [f[0]] + [x for x in f[1:] if x.strip()]  # prazna polja (dvostruki TAB) van
            if len(f) >= 3 and f[1].strip() in ('*', '-'):
                f = [f[0]] + f[2:]
            if len(f) < 2:
                continue
            cur['opt'][int(f[0])] = (f[1].strip(), f[2].strip() if len(f) > 2 else '')
    return res


def spoji():
    pk = paketi()
    (D / 'final').mkdir(exist_ok=True)
    izv, ponovo = [], {}
    for j in L:
        if not (D / 'izlaz' / j).exists():
            continue
        out, br = [], {'ok': 0, '?': 0, 'nedostaje': 0, 'neispravno': 0}
        res = {}
        for f in sorted((D / 'izlaz' / j).glob('*.txt')):  # 001.txt … pa ponovljeni p…; ispravan odgovor ima prednost
            for c, r in parsiraj(f.read_text(encoding='utf-8')).items():
                if c not in res or (r['st'] == 'T' and sorted(r['opt']) == [1, 2, 3, 4] and r['q'] and all(t for t, _ in r['opt'].values())):
                    res[c] = r
        fal = []
        for i, d in enumerate(pk, 1):
            los = 0
            for x in d:
                r = res.get(x['id'])
                if r is None:
                    br['nedostaje'] += 1; los += 1; fal.append(x['id'])
                elif r['st'] == '?':
                    br['?'] += 1
                elif sorted(r['opt']) != [1, 2, 3, 4] or not r['q'] or any(not t for t, _ in r['opt'].values()):
                    br['neispravno'] += 1; los += 1; fal.append(x['id'])
                else:
                    br['ok'] += 1
                    out.append({'izvor': x['id'], 'text': r['q'][:1000],
                                'o': [[n, r['opt'][n][0][:300], r['opt'][n][1] or None, next(o['r'] for o in x['opt'] if o['nr'] == n)] for n in (1, 2, 3, 4)]})
        ponovo[j] = fal
        (D / 'final' / f'{j}.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
        izv.append(f'{j}\t' + ' · '.join(f'{k} {v}' for k, v in br.items()))
    (D / 'izvjestaj.txt').write_text('\n'.join(izv) + '\n', encoding='utf-8')
    (D / 'ponovo.json').write_text(json.dumps(ponovo), encoding='utf-8')
    print('\n'.join(izv)); print(f'pitanja za ponovo: {sum(len(v) for v in ponovo.values())}')


def J(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$ex$' not in s
    return s


def sql(jj):
    for j in jj:
        zg, iso = L[j][0], L[j][1]
        for f in MIG.glob(f'20261214500000_duel_{j}_*.sql'):
            f.unlink()
        Q = json.loads((D / 'final' / f'{j}.json').read_text(encoding='utf-8'))
        redovi = [{'id': iso + q['izvor'][2:], 'izvor': q['izvor'], 'text': q['text'], 'o': q['o']} for q in Q]
        dio, vel, n = [], 0, 0
        for r in redovi + [None]:
            if r is not None:
                g = len(J(r).encode('utf-8')) + 1
            if dio and (r is None or vel + g > 850_000):
                n += 1
                (MIG / f'20261214500000_duel_{j}_{n:02d}.sql').write_text(
                    f"-- {zg}: Duel {len(dio)} pitanja (struktura iz en-GB ed_02, prijevod Haiku Batch 14. 12. 2026). Izvor: B_App/_tmp/duel_jezici/prevedi.py\n"
                    f"drop table if exists pg_temp.x;\n"
                    f"create temp table x as select * from jsonb_to_recordset($ex${J(dio)}$ex$::jsonb) as x(id text, izvor text, text text, o jsonb);\n"
                    f"insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)\n"
                    f"select x.id, f.liga, replace(f.paket, 'en-GB', '{zg}'), f.typ, f.bereich, f.schwierigkeit, f.quelle, f.test, true, f.thema, '{j}', f.katalog_code, f.edition,\n"
                    f"  coalesce(f.pruefung, '{{}}'::jsonb) || jsonb_build_object('{zg}', 'prijevod iz en-GB (Haiku Batch 14. 12. 2026)', 'izvor_gb', x.izvor),\n"
                    f"  '{zg}'\n"
                    f"  from x join public.duell_fragen f on f.id = x.izvor\n"
                    f"on conflict (id) do nothing;\n"
                    f"insert into public.duell_optionen (code, frage_id, nr, richtig)\n"
                    f"select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.o) e\n"
                    f"on conflict (code) do nothing;\n"
                    f"insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
                    f"select x.id, '{j}', x.text, null, 'ki' from x\n"
                    f"union all select x.id || '-' || (e->>0), '{j}', e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.o) e\n"
                    f"on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();\n",
                    encoding='utf-8')
                dio, vel = [], 0
            if r is not None:
                dio.append(r); vel += g
        print(f'{zg}: {len(redovi)} pitanja, {n} SQL datoteka')


if __name__ == '__main__':
    a = sys.argv[1:]
    jj = [x for x in (a[1].split(',') if len(a) > 1 and not a[1].startswith('--') else L)]
    {'posalji': lambda: posalji(jj, a), 'preuzmi': preuzmi, 'stanje': ir.stanje, 'spoji': spoji, 'sql': lambda: sql(jj)}[a[0]]()
