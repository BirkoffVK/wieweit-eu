# Duel ed_03 (152): engleske varijante iz en-GB (Kresimir 15. 12. 2026: „prvo sve engleske varijante“) – Haiku Batch prilagodba.
#   py -X utf8 var.py posalji [us,au,cae] [--da]  ·  preuzmi | stanje  ·  spoji  ·  sql [us,au,cae]
import datetime, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
from pr import BEREICH, J, MIG  # noqa: E402
ir.D = D
P = 100
V = {'us': ('en-US', 'US', 'American English (USA)', 'US spelling (color, center, -ize) and US words (soccer, gas, apartment, cookie, fall, French fries, subway, truck)'),
     'au': ('en-AU', 'AU', 'Australian English', 'Australian spelling (colour, centre, -ise) and Australian words where they differ (football → soccer for association football, petrol, ute, lolly)'),
     'cae': ('en-CA', 'CA', 'Canadian English', 'Canadian spelling (colour, centre, -ize) and Canadian words (soccer, gas, apartment, washroom)')}
UP = ('You adapt multiple-choice quiz questions from British English to {J} for players in {Z}. Change only spelling and vocabulary: {W}. '
      'Keep facts, the correct answer, the wrong answers, numbers and order exactly. Names of places and people stay. If a question only works '
      'in Britain or would be wrong or confusing for players in {Z}, output `?<TAB>code` instead.\n'
      'Input and output format (TAB-separated, every code exactly once, same order, no comments):\nQ<TAB>code<TAB>question\n'
      '1<TAB>*|-<TAB>option<TAB>explanation\n… 4 lines')
ZEMLJA = {'us': 'the USA', 'au': 'Australia', 'cae': 'Canada'}


def blok(q):
    return '\n'.join([f"Q\t{q['c']}\t{q['q']}"] + [f"{i + 1}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for i, o in enumerate(q['o'])])


def posalji(jj, a):
    Q = json.loads((D / 'final' / 'en_ok.json').read_text(encoding='utf-8'))
    req = []
    for j in jj:
        up = UP.replace('{J}', V[j][2]).replace('{W}', V[j][3]).replace('{Z}', ZEMLJA[j])
        for i in range(0, len(Q), P):
            req.append({'custom_id': f'{j}__{i // P + 1:03d}', 'params': {'model': ir.MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                        'system': up, 'messages': [{'role': 'user', 'content': '\n\n'.join(blok(q) for q in Q[i:i + P])}]}})
    zn = sum(len(r['params']['messages'][0]['content']) + len(r['params']['system']) for r in req)
    usd = zn / 3.5e6 * ir.CIJENA[0] + zn / 3.5e6 * ir.CIJENA[1]
    print(f'Haiku varijante {jj}: {len(req)} zahtjeva ≈ {zn / 3.5e6:.2f} M ulaz ≈ {usd:.2f} $ (procjena; stvarno često 2–3 ×)')
    if '--da' not in a:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'duel152_var_{"_".join(jj)}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'var/izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def citaj(j):
    res = {}
    for f in sorted((D / 'var' / 'izlaz').glob(f'{j}__*.txt')):
        cur = None
        for l in f.read_text(encoding='utf-8').splitlines():
            s = l.rstrip('\r').split('\t')
            if s[0].strip() == '?' and len(s) >= 2:
                res[s[1].strip()] = None; cur = None; continue
            if s[0] == 'Q' and len(s) >= 3:
                cur = {'q': s[2].strip(), 'o': {}}; res[s[1].strip()] = cur; continue
            if cur is not None and s[0].strip() in ('1', '2', '3', '4') and len(s) >= 3:
                f2 = [x for x in s[1:] if x.strip()]
                if f2 and f2[0].strip() in ('*', '-'):
                    f2 = f2[1:]
                if f2:
                    cur['o'][int(s[0])] = (f2[0].strip(), f2[1].strip() if len(f2) > 1 else '')
    return res


def spoji(jj):
    Q = json.loads((D / 'final' / 'en_ok.json').read_text(encoding='utf-8'))
    for j in jj:
        r = citaj(j)
        out, br = [], {'ok': 0, '?': 0, 'nedostaje': 0, 'neispravno': 0}
        for q in Q:
            x = r.get(q['c'], 'X')
            if x == 'X':
                br['nedostaje'] += 1
            elif x is None:
                br['?'] += 1
            elif sorted(x['o']) != [1, 2, 3, 4] or not x['q']:
                br['neispravno'] += 1
            else:
                br['ok'] += 1
                out.append({**q, 'q': x['q'], 'o': [{**o, 't': x['o'][i + 1][0], 'e': x['o'][i + 1][1] or o['e']} for i, o in enumerate(q['o'])]})
        (D / 'final' / f'{j}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
        print(j, br)


def sql(jj):
    t = (D / 'izvor' / 'liste.json').read_text(encoding='utf-8')
    pv = {y['c']: (y['pv'] or 0) for x in json.loads(t[t.index('{'):])['rows'] for y in (x['ant'] or [])}
    for j in jj:
        zg, iso = V[j][0], V[j][1]
        Q = json.loads((D / 'final' / f'{j}.json').read_text(encoding='utf-8'))
        n, rows = {}, []
        for q in Q:
            k = q['lista']; n[k] = n.get(k, 0) + 1
            rows.append({'id': f'{iso}3-{k}-{n[k]:03d}', 'kat': k, 'thema': q['gruppe'], 'bereich': BEREICH[q['gruppe']],
                         'schw': 'leicht' if pv.get(q['c'], 0) >= 8000 else 'mittel', 'izvor': q['c'], 'stil': q['stil'], 'text': q['q'],
                         'o': [[i + 1, o['t'], o['e'] or None, o['r']] for i, o in enumerate(q['o'])]})
        for f in MIG.glob(f'*_duel152_{j}_*.sql'):
            f.unlink()
        dio, vel, br = [], 0, 0
        for r in rows + [None]:
            g = len(J(r).encode('utf-8')) if r else 0
            if dio and (r is None or vel + g > 800_000):
                br += 1
                (MIG / f'20261215180000_duel152_{j}_{br:02d}.sql').write_text(
                    f"-- Duel ed_03 {zg} iz 152 zajedničkih pitanja ({len(dio)}; prilagodba en-GB Haiku Batch, 15. 12. 2026). Izvor: B_App/_tmp/duel_152/var.py\n"
                    f"drop table if exists pg_temp.x;\n"
                    f"create temp table x as select * from jsonb_to_recordset($ex${J(dio)}$ex$::jsonb) as x(id text, kat text, thema text, bereich text, schw text, izvor text, stil text, text text, o jsonb);\n"
                    "insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)\n"
                    f"select x.id, 'de', 'ed_03_{zg}_' || x.thema, 'dazu', x.bereich, x.schw, 'duell-ed_03-152', false, true, x.thema, '{j}', x.kat, 'ed_03',\n"
                    f"  jsonb_build_object('haiku_gen', x.stil, 'izvor_gb', x.izvor), '{zg}' from x\n"
                    "on conflict (id) do nothing;\n"
                    "insert into public.duell_optionen (code, frage_id, nr, richtig)\n"
                    "select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.o) e\n"
                    "on conflict (code) do nothing;\n"
                    "insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
                    f"select x.id, '{j}', x.text, null, 'ki' from x\n"
                    f"union all select x.id || '-' || (e->>0), '{j}', e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.o) e\n"
                    "on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();\n"
                    f"insert into public.duell_izdanje_status (zielgruppe, edition, status) values ('{zg}', 'ed_03', 'fertig') on conflict do nothing;\n",
                    encoding='utf-8')
                dio, vel = [], 0
            if r:
                dio.append(r); vel += g
        print(f'{zg}: {len(rows)} pitanja → {br} SQL datoteka')


if __name__ == '__main__':
    a = sys.argv[1:]
    jj = a[1].split(',') if len(a) > 1 and not a[1].startswith('--') else list(V)
    {'posalji': lambda: posalji(jj, a), 'preuzmi': ir.preuzmi, 'stanje': ir.stanje, 'spoji': lambda: spoji(jj), 'sql': lambda: sql(jj)}[a[0]]()
