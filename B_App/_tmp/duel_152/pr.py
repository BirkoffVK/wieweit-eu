# Duel ed_03 (152): Haiku provjera engleskog izvora i upis u bazu (en-GB, edition ed_03).
#   py -X utf8 pr.py provjera [--da]     – final/en.json → Haiku označi stvarne greške (paketi po 100)
#   py -X utf8 pr.py preuzmi | stanje
#   py -X utf8 pr.py primijeni           – provjera/izlaz → final/en_ok.json (bez označenih) + provjera/oznake.tsv
#   py -X utf8 pr.py sql                 – final/en_ok.json → supabase/migrations/…_duel152_en_NN.sql
import datetime, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
ir.D = D
P = 100
MIG = D.parent.parent / 'supabase' / 'migrations'
BEREICH = {'01': 'geografie', '02': 'geografie', '03': 'offen', '04': 'natur', '05': 'geografie', '06': 'alltag', '07': 'alltag', '08': 'essen',
           '09': 'essen', '10': 'wissenschaft', '11': 'essen', '12': 'alltag', '13': 'kultur', '14': 'kultur', '15': 'sport', '16': 'wissenschaft',
           '17': 'offen', '18': 'sport', '19': 'sport', '20': 'natur', '21': 'natur', '22': 'wissenschaft', '23': 'offen', '24': 'kultur'}
UP = ('You check multiple-choice quiz questions (4 options, * = correct) for players all over Europe. Report ONLY real errors: a fact in the '
      'question or the correct option is wrong or doubtful; the marked option is not correct; another option is also correct (ambiguous); the '
      'question gives away the answer; it only makes sense in Britain (British-only brand, dish, TV, custom); an option is nonsense or obviously '
      'not the same kind of thing. Normal wording and easy questions are fine.\n'
      'Output one line per error: code<TAB>type (fact|correct|ambiguous|giveaway|british|option)<TAB>short reason. If no errors: NONE')


def provjera(a):
    Q = json.loads((D / 'final' / 'en.json').read_text(encoding='utf-8'))
    req = []
    for i in range(0, len(Q), P):
        txt = '\n\n'.join(f"### {q['c']}\n{q['q']}\n" + '\n'.join(f"{'*' if o['r'] else '-'} {o['t']}" for o in q['o']) for q in Q[i:i + P])
        req.append({'custom_id': f'pr__{i // P + 1:03d}', 'params': {'model': ir.MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                    'system': UP, 'messages': [{'role': 'user', 'content': txt}]}})
    zn = sum(len(r['params']['messages'][0]['content']) + len(UP) for r in req)
    usd = zn / 3.5e6 * ir.CIJENA[0] + len(req) * 1500 / 1e6 * ir.CIJENA[1]
    print(f'Haiku provjera en: {len(Q)} pitanja, {len(req)} zahtjeva ≈ {zn / 3.5e6:.2f} M ulaz ≈ {usd:.2f} $ (procjena; stvarno često 2–3 ×)')
    if '--da' not in a:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'duel152_provjera_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'provjera/izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def primijeni():
    Q = json.loads((D / 'final' / 'en.json').read_text(encoding='utf-8'))
    oz = {}
    for f in sorted((D / 'provjera' / 'izlaz').glob('pr__*.txt')):
        for l in f.read_text(encoding='utf-8').splitlines():
            s = l.split('\t')
            if len(s) >= 2 and re.fullmatch(r'\d\d\.\d\d\.\d\d_\d{3}', s[0].strip()) and s[1].strip().lower() not in ('none', 'ok', ''):
                oz[s[0].strip()] = (s[1].strip().lower(), s[2].strip() if len(s) > 2 else '')
    ok = [q for q in Q if q['c'] not in oz]
    (D / 'final' / 'en_ok.json').write_text(json.dumps(ok, ensure_ascii=False, indent=1), encoding='utf-8')
    (D / 'provjera' / 'oznake.tsv').write_text(''.join(f'{c}\t{v[0]}\t{v[1]}\n' for c, v in oz.items()), encoding='utf-8')
    vr = {}
    for v in oz.values():
        vr[v[0]] = vr.get(v[0], 0) + 1
    print(f'{len(Q)} → {len(ok)} (−{len(Q) - len(ok)}):', dict(sorted(vr.items(), key=lambda x: -x[1])))


def J(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$ex$' not in s
    return s


def sql():
    t = (D / 'izvor' / 'liste.json').read_text(encoding='utf-8')
    pv = {y['c']: (y['pv'] or 0) for x in json.loads(t[t.index('{'):])['rows'] for y in (x['ant'] or [])}
    Q = json.loads((D / 'final' / 'en_ok.json').read_text(encoding='utf-8'))
    n = {}
    rows = []
    for q in Q:
        k = q['lista']
        n[k] = n.get(k, 0) + 1
        rows.append({'id': f'GB3-{k}-{n[k]:03d}', 'kat': k, 'thema': q['gruppe'], 'bereich': BEREICH[q['gruppe']],
                     'schw': 'leicht' if pv.get(q['c'], 0) >= 8000 else 'mittel', 'izvor': q['c'], 'stil': q['stil'], 'text': q['q'],
                     'o': [[i + 1, o['t'], o['e'] or None, o['r']] for i, o in enumerate(q['o'])]})
    for f in MIG.glob('*_duel152_en_*.sql'):
        f.unlink()
    dio, vel, br = [], 0, 0
    for r in rows + [None]:
        g = len(J(r).encode('utf-8')) if r else 0
        if dio and (r is None or vel + g > 800_000):
            br += 1
            (MIG / f'20261215170000_duel152_en_{br:02d}.sql').write_text(
                f"-- Duel ed_03 en-GB iz 152 zajedničkih pitanja ({len(dio)} pitanja; Haiku Batch + Haiku provjera, 15. 12. 2026). Izvor: B_App/_tmp/duel_152/pr.py\n"
                f"drop table if exists pg_temp.x;\n"
                f"create temp table x as select * from jsonb_to_recordset($ex${J(dio)}$ex$::jsonb) as x(id text, kat text, thema text, bereich text, schw text, izvor text, stil text, text text, o jsonb);\n"
                "insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)\n"
                "select x.id, 'de', 'ed_03_en-GB_' || x.thema, 'dazu', x.bereich, x.schw, 'duell-ed_03-152', false, true, x.thema, 'en', x.kat, 'ed_03',\n"
                "  jsonb_build_object('haiku_gen', x.stil, 'haiku_provjera', 'ok', 'izvor_odgovor', x.izvor), 'en-GB' from x\n"
                "on conflict (id) do nothing;\n"
                "insert into public.duell_optionen (code, frage_id, nr, richtig)\n"
                "select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.o) e\n"
                "on conflict (code) do nothing;\n"
                "insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
                "select x.id, 'en', x.text, null, 'ki' from x\n"
                "union all select x.id || '-' || (e->>0), 'en', e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.o) e\n"
                "on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();\n",
                encoding='utf-8')
            dio, vel = [], 0
        if r:
            dio.append(r); vel += g
    print(f'{len(rows)} pitanja → {br} SQL datoteka')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'provjera': lambda: provjera(a), 'preuzmi': ir.preuzmi, 'stanje': ir.stanje, 'primijeni': primijeni, 'sql': sql}[a[0]]()
