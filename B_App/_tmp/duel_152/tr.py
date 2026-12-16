# Duel ed_03 (152): prijevod en-GB → jezici (Kresimir 15. 12. 2026: prvi krug 21 jezik – veliki, DACH, Ex-YU, Simplon; jezik po jezik uz „da“).
# Upute: ../duel_jezici/upute.md (prijevod s britanskog engleskog, `?` za igru riječi i usko britansko). Samo Haiku.
#   py -X utf8 tr.py posalji <j,…> [--ponovo] [--da]   ·   preuzmi | stanje
#   py -X utf8 tr.py spoji <j,…>                        – tr/izlaz → tr/final/<j>.json (+ nedostaju u tr/ponovo.json)
#   py -X utf8 tr.py auto <j,…>                         – pismo, engleski, brojevi, odgovori
#   py -X utf8 tr.py puna <j,…> [--da] · primijeni <j,…>   – dvojezična Haiku provjera cijelog seta
#   py -X utf8 tr.py sql <j,…>                          – upis (de-CH: samo pitanja ispravna na chd + chf + chi)
import datetime, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
T = D / 'tr'
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
sys.path.insert(0, str(D.parent / 'duel_jezici'))
import ir  # noqa: E402
from prevedi import L as L27  # noqa: E402
from pr import BEREICH, J, MIG  # noqa: E402
ir.D = D
P = 80
L = {
    'de': ('de-DE', 'DE', 'German', 'Germany', 'Berlin', 'standard German (Germany), du-form.', 'Latin.', 'London, München, Köln, Wien, Genf, Venedig, Rom, Moskau'),
    'at': ('de-AT', 'AT', 'Austrian German', 'Austria', 'Wien', 'Austrian standard German (Jänner, Paradeiser, Erdäpfel, Sackerl where natural), du-form.', 'Latin.', 'London, München, Köln, Wien, Genf, Venedig, Rom, Moskau'),
    'chd': ('de-CH', 'CH', 'Swiss Standard German', 'Switzerland', 'Zürich', 'Swiss Standard German: never ß (always ss), Swiss words where natural (Velo, Trottoir), du-form.', 'Latin, no ß.', 'London, München, Köln, Wien, Genf, Venedig, Rom, Moskau'),
    'chf': ('de-CH', 'CH', 'Swiss French', 'Switzerland (French-speaking)', 'Genève', 'French as used in Switzerland (septante, nonante), tu-form.', 'Latin.', 'Londres, Munich, Cologne, Vienne, Zurich, Venise, Rome, Moscou'),
    'chi': ('de-CH', 'CH', 'Swiss Italian', 'Switzerland (Italian-speaking)', 'Lugano', 'Italian as used in Ticino, tu-form.', 'Latin.', 'Londra, Monaco di Baviera, Colonia, Vienna, Ginevra, Zurigo, Venezia, Mosca'),
    'hr': ('hr-HR', 'HR', 'Croatian', 'Croatia', 'Zagreb', 'standard Croatian (ijekavian), no Serbian forms.', 'Latin (č, ć, đ, š, ž).', 'London, München, Köln, Beč, Ženeva, Venecija, Rim, Moskva'),
    'sr': ('sr-RS', 'RS', 'Serbian', 'Serbia', 'Beograd', 'standard Serbian, ekavian (reka, mleko), no Croatian forms.', 'Latin script only (č, ć, đ, š, ž).', 'London, Minhen, Keln, Beč, Ženeva, Venecija, Rim, Moskva'),
    'bs': ('bs-BA', 'BA', 'Bosnian', 'Bosnia and Herzegovina', 'Sarajevo', 'standard Bosnian (ijekavian), Bosnian words where they differ.', 'Latin (č, ć, đ, š, ž).', 'London, Minhen, Keln, Beč, Ženeva, Venecija, Rim, Moskva'),
    'sl': ('sl-SI', 'SI', 'Slovenian', 'Slovenia', 'Ljubljana', 'standard Slovenian, no Croatian forms (mesto, kruh, mleko, vlak).', 'Latin (č, š, ž).', 'London, München, Köln, Dunaj, Ženeva, Benetke, Rim, Moskva'),
    'mk': ('mk-MK', 'MK', 'Macedonian', 'North Macedonia', 'Скопје', 'standard Macedonian, no Serbian or Bulgarian forms.', 'Cyrillic only; brands, abbreviations and symbols stay in Latin.', 'Лондон, Минхен, Келн, Виена, Женева, Венеција, Рим, Москва'),
    'sq': ('sq-XK', 'XK', 'Albanian', 'Kosovo', 'Prishtinë', 'standard Albanian (gjuha standarde).', 'Latin (ç, ë).', 'Londër, Mynih, Këln, Vjenë, Gjenevë, Venecia, Romë, Moskë'),
    'fr': ('fr-FR', 'FR', 'French', 'France', 'Paris', 'standard French (France), tu-form.', 'Latin.', 'Londres, Munich, Cologne, Vienne, Genève, Venise, Rome, Moscou'),
    'it': ('it-IT', 'IT', 'Italian', 'Italy', 'Roma', 'standard Italian, tu-form.', 'Latin.', 'Londra, Monaco di Baviera, Colonia, Vienna, Ginevra, Venezia, Roma, Mosca'),
    **L27,   # 15. 12.: svi jezici iz duel_jezici (prvi krug: tr, es, pt, pl, nl; drugi: ostali)
}
PISMO = {'mk': '[Ѐ-ӿ]', 'bg': '[Ѐ-ӿ]', 'uk': '[Ѐ-ӿ]', 'ru': '[Ѐ-ӿ]', 'el': '[Ͱ-Ͽἀ-῿]', 'hy': '[԰-֏]', 'ka': '[Ⴀ-ჿ]'}
EN = re.compile(r'\b(the|which|what|of the|is a|are|this|these|called|known as|who|where)\b', re.I)


def src():
    return {q['c']: q for q in json.loads((D / 'final' / 'en_ok.json').read_text(encoding='utf-8'))}


def blok(q):
    return '\n'.join([f"Q\t{q['c']}\t{q['q']}"] + [f"{i + 1}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for i, o in enumerate(q['o'])])


def upute(j):
    zg, iso, jez, zem, grad, opis, pismo, mjesta = L[j]
    t = (D.parent / 'duel_jezici' / 'upute.md').read_text(encoding='utf-8')
    for k, v in {'JEZIK': jez, 'ZEMLJA': zem, 'GRAD': grad, 'OPIS': opis, 'PISMO': pismo, 'MJESTA': mjesta}.items():
        t = t.replace('{' + k + '}', v)
    return t


def salji(req, ime, izlaz, a, faktor_izlaz):
    zn = sum(len(r['params']['messages'][0]['content']) + len(r['params']['system']) for r in req)
    usd = zn / 3.2e6 * ir.CIJENA[0] + faktor_izlaz * zn / 3.2e6 * ir.CIJENA[1]
    print(f'{ime}: {len(req)} zahtjeva ≈ {zn / 3.2e6:.2f} M ulaz ≈ {usd:.2f} $ (procjena; stvarno često 2–3 ×)')
    if '--da' not in a:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'{ime}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': izlaz})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def posalji(jj, a):
    S = list(src().values())
    po = json.loads((T / 'ponovo.json').read_text(encoding='utf-8')) if '--ponovo' in a else None
    kr = 'p' + datetime.datetime.now().strftime('%H%M') if po else ''
    req = []
    for j in jj:
        Q = [q for q in S if q['c'] in set(po.get(j, []))] if po else S
        for i in range(0, len(Q), P):
            req.append({'custom_id': f'{j}__{kr}{i // P + 1:03d}', 'params': {'model': ir.MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'low'},
                        'system': upute(j), 'messages': [{'role': 'user', 'content': '\n\n'.join(blok(q) for q in Q[i:i + P])}]}})
    salji(req, f'duel152_tr_{"_".join(jj)}', 'tr/izlaz', a, 1.6)


def parsiraj(txt):
    res, cur = {}, None
    for l in txt.replace('⇥', '\t').splitlines():
        l = l.rstrip('\r')
        if not l.strip() or l.startswith('```'):
            continue
        m = re.match(r'^\?\s*(\d\d\.\d\d\.\d\d_\d{3})\s*(.*)$', l)
        if m:
            res[m.group(1)] = None; cur = None; continue
        f = l.split('\t')
        if f[0].strip() == 'Q' and len(f) >= 3:
            cur = {'q': ' '.join(x.strip() for x in f[2:] if x.strip()), 'o': {}}; res[f[1].strip()] = cur; continue
        n = f[0].strip().rstrip('*').strip()
        if cur is not None and n in ('1', '2', '3', '4'):
            f2 = [x for x in f[1:] if x.strip()]
            if f2 and f2[0].strip() in ('*', '-'):
                f2 = f2[1:]
            if f2:
                cur['o'][int(n)] = (f2[0].strip(), f2[1].strip() if len(f2) > 1 else '')
    return res


def spoji(jj):
    S = src()
    po = json.loads((T / 'ponovo.json').read_text(encoding='utf-8')) if (T / 'ponovo.json').exists() else {}
    (T / 'final').mkdir(parents=True, exist_ok=True)
    for j in jj:
        res = {}
        for f in sorted((T / 'izlaz').glob(f'{j}__*.txt')):
            for c, r in parsiraj(f.read_text(encoding='utf-8')).items():
                if c not in res or (r and sorted(r['o']) == [1, 2, 3, 4]):
                    res[c] = r
        out, br, fal = [], {'ok': 0, '?': 0, 'nedostaje': 0, 'neispravno': 0}, []
        for c, q in S.items():
            r = res.get(c, 'X')
            if r == 'X':
                br['nedostaje'] += 1; fal.append(c)
            elif r is None:
                br['?'] += 1
            elif sorted(r['o']) != [1, 2, 3, 4] or not r['q'] or any(not t for t, _ in r['o'].values()):
                br['neispravno'] += 1; fal.append(c)
            else:
                br['ok'] += 1
                out.append({**q, 'q': r['q'][:1000], 'o': [{**o, 't': r['o'][i + 1][0][:300], 'e': r['o'][i + 1][1]} for i, o in enumerate(q['o'])]})
        po[j] = fal
        (T / 'final' / f'{j}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
        print(j, br)
    (T / 'ponovo.json').write_text(json.dumps(po), encoding='utf-8')


def slova(t, j):
    s = re.findall(r'[^\W\d_]', t)
    if not s:
        return 1.0
    p = PISMO.get(j, '[A-Za-zÀ-ɏəḀ-ỿ]')
    return sum(1 for c in s if re.match(p, c)) / len(s)


def auto(jj):
    S = src()
    for j in jj:
        f = T / 'final' / f'{j}.json'
        Q = json.loads(f.read_text(encoding='utf-8'))
        dobri, los = [], {}
        for q in Q:
            s = S[q['c']]
            ods = [o['t'].strip().lower() for o in q['o']]
            razlog = None
            if slova(q['q'], j) < (0.35 if j in PISMO else 0.9):
                razlog = 'pismo'
            elif len(EN.findall(q['q'])) >= 2:
                razlog = 'engleski'
            elif set(re.findall(r'\b\d{3,}(?![\d.,]?\d|s\b)', s['q'].replace(',', ''))) - set(re.findall(r'\d{3,}', re.sub(r'(?<=\d)[ .,  ’\'](?=\d{3})', '', q['q']))):
                razlog = 'broj'
            elif len(set(ods)) < 4:
                razlog = 'odgovori'
            elif q['q'].strip().lower() == s['q'].strip().lower():
                razlog = 'neprevedeno'
            (los.setdefault(razlog, []).append(q['c']) if razlog else dobri.append(q))
        f.write_text(json.dumps(dobri, ensure_ascii=False, indent=1), encoding='utf-8')
        print(j, f'{len(Q)} → {len(dobri)}', {k: len(v) for k, v in los.items()})


def puna(jj, a):
    S = src()
    req = []
    for j in jj:
        jez = L[j][2]
        up = (f'You check a {jez} translation of an English multiple-choice quiz (4 options, * = correct). For each code you get the ORIGINAL and the '
              f'{jez.upper()} version. Report ONLY real errors a {jez}-speaking player would notice: meaning changed; correct answer changed or wrong; '
              'a wrong option became correct too (ambiguous); garbled or non-existent words or names; text left in English or another language; '
              f'the question gives away the answer. Normal {jez} name forms, synonyms and free wording are fine.\n'
              'Output one line per error: code<TAB>type (meaning|correct|ambiguous|garbled|language|giveaway)<TAB>short reason in English. If none: NONE')
        Q = json.loads((T / 'final' / f'{j}.json').read_text(encoding='utf-8'))
        for i in range(0, len(Q), 100):
            txt = '\n\n'.join(f"### {q['c']}\nORIGINAL: {S[q['c']]['q']}\n" + '\n'.join(f"{'*' if o['r'] else '-'} {o['t']}" for o in S[q['c']]['o'])
                              + f"\n{jez.upper()}: {q['q']}\n" + '\n'.join(f"{'*' if o['r'] else '-'} {o['t']}" for o in q['o']) for q in Q[i:i + 100])
            req.append({'custom_id': f'puna__{j}__{i // 100 + 1:03d}', 'params': {'model': ir.MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                        'system': up, 'messages': [{'role': 'user', 'content': txt}]}})
    salji(req, f'duel152_puna_{"_".join(jj)}', 'tr/provjera', a, 0.15)


def primijeni(jj):
    for j in jj:
        oz = {}
        for f in sorted((T / 'provjera').glob(f'puna__{j}__*.txt')):
            for l in f.read_text(encoding='utf-8').splitlines():
                s = l.split('\t')
                if len(s) >= 2 and re.fullmatch(r'\d\d\.\d\d\.\d\d_\d{3}', s[0].strip()) and s[1].strip().lower() not in ('none', 'n/a', '-', ''):
                    oz[s[0].strip()] = (s[1].strip().lower(), s[2].strip() if len(s) > 2 else '')
        p = T / 'final' / f'{j}.json'
        Q = json.loads(p.read_text(encoding='utf-8'))
        ok = [q for q in Q if q['c'] not in oz]
        p.write_text(json.dumps(ok, ensure_ascii=False, indent=1), encoding='utf-8')
        (T / f'oznake_{j}.tsv').write_text(''.join(f'{c}\t{v[0]}\t{v[1]}\n' for c, v in oz.items()), encoding='utf-8')
        vr = {}
        for v in oz.values():
            vr[v[0]] = vr.get(v[0], 0) + 1
        print(j, f'{len(Q)} → {len(ok)}', dict(sorted(vr.items(), key=lambda x: -x[1])))


def sql(jj):
    t = (D / 'izvor' / 'liste.json').read_text(encoding='utf-8')
    pv = {y['c']: (y['pv'] or 0) for x in json.loads(t[t.index('{'):])['rows'] for y in (x['ant'] or [])}
    for j in jj:
        if j in ('chf', 'chi'):
            continue                                   # dio de-CH (upis uz chd)
        zg, iso = L[j][0], L[j][1]
        Q = json.loads((T / 'final' / f'{j}.json').read_text(encoding='utf-8'))
        dodatni = {}
        if j == 'chd':                                 # Švicarska 1:1: samo pitanja ispravna na sva tri jezika
            for x in ('chf', 'chi'):
                dodatni[x] = {q['c']: q for q in json.loads((T / 'final' / f'{x}.json').read_text(encoding='utf-8'))}
            Q = [q for q in Q if all(q['c'] in d for d in dodatni.values())]
        n, rows = {}, []
        for q in Q:
            k = q['lista']; n[k] = n.get(k, 0) + 1
            r = {'id': f'{iso}3-{k}-{n[k]:03d}', 'kat': k, 'thema': q['gruppe'], 'bereich': BEREICH[q['gruppe']],
                 'schw': 'leicht' if pv.get(q['c'], 0) >= 8000 else 'mittel', 'izvor': q['c'], 'stil': q['stil'],
                 'tx': [[j, q['q'], [[i + 1, o['t'], o['e'] or None, o['r']] for i, o in enumerate(q['o'])]]]}
            for x, d in dodatni.items():
                r['tx'].append([x, d[q['c']]['q'], [[i + 1, o['t'], o['e'] or None, o['r']] for i, o in enumerate(d[q['c']]['o'])]])
            rows.append(r)
        for f in MIG.glob(f'*_duel152_{j}_*.sql'):
            f.unlink()
        dio, vel, br = [], 0, 0
        for r in rows + [None]:
            g = len(J(r).encode('utf-8')) if r else 0
            if dio and (r is None or vel + g > 800_000):
                br += 1
                (MIG / f'20261215190000_duel152_{j}_{br:02d}.sql').write_text(
                    f"-- Duel ed_03 {zg} iz 152 zajedničkih pitanja ({len(dio)}; prijevod en-GB Haiku Batch + Haiku provjere, 15. 12. 2026). Izvor: B_App/_tmp/duel_152/tr.py\n"
                    "drop table if exists pg_temp.x;\n"
                    f"create temp table x as select * from jsonb_to_recordset($ex${J(dio)}$ex$::jsonb) as x(id text, kat text, thema text, bereich text, schw text, izvor text, stil text, tx jsonb);\n"
                    "insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)\n"
                    f"select x.id, 'de', 'ed_03_{zg}_' || x.thema, 'dazu', x.bereich, x.schw, 'duell-ed_03-152', false, true, x.thema, '{j}', x.kat, 'ed_03',\n"
                    f"  jsonb_build_object('haiku_gen', x.stil, 'izvor_gb', x.izvor), '{zg}' from x\n"
                    "on conflict (id) do nothing;\n"
                    "insert into public.duell_optionen (code, frage_id, nr, richtig)\n"
                    "select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.tx->0->2) e\n"
                    "on conflict (code) do nothing;\n"
                    "insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
                    "select x.id, s->>0, s->>1, null, 'ki' from x, jsonb_array_elements(x.tx) s\n"
                    "union all select x.id || '-' || (e->>0), s->>0, e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.tx) s, jsonb_array_elements(s->2) e\n"
                    "on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();\n"
                    f"insert into public.duell_izdanje_status (zielgruppe, edition, status) values ('{zg}', 'ed_03', 'fertig') on conflict do nothing;\n",
                    encoding='utf-8')
                dio, vel = [], 0
            if r:
                dio.append(r); vel += g
        print(f'{zg}: {len(rows)} pitanja → {br} SQL datoteka')


if __name__ == '__main__':
    a = sys.argv[1:]
    jj = a[1].split(',') if len(a) > 1 and not a[1].startswith('--') else []
    {'posalji': lambda: posalji(jj, a), 'preuzmi': ir.preuzmi, 'stanje': ir.stanje, 'spoji': lambda: spoji(jj), 'auto': lambda: auto(jj),
     'puna': lambda: puna(jj, a), 'primijeni': lambda: primijeni(jj), 'sql': lambda: sql(jj)}[a[0]]()
