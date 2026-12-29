# Duel ed_NN (KO) → SQL za upis: engleski izvor ili prijevod, jezik po jezik.
#   py -X utf8 tools/izdanje/duel_sql.py 04 ko en de hr …     → supabase/migrations/20261223_…_ed04_duel_ko_<j>_NN.sql
# Pitanja se upisuju NEAKTIVNA, izdanje „in_arbeit“; uključuje ih Kresimir u čarobnjaku (Duel i Skretnica › Izdanja).
# Datoteke se smiju pokrenuti više puta: tekst, točan odgovor i oznake Skretnice se osvježe, uključenost (aktiv) i statistika ostaju.
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
B = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(B / '_tmp' / 'duel_152'))
from tr import L  # noqa: E402  (jezik → skupina, zemlja)
from pr import BEREICH  # noqa: E402
ed, razina, *jj = sys.argv[1:]
assert razina == 'ko'
D = B / 'content' / 'izdanja' / f'ed_{ed}' / 'duel' / razina
MIG = B / 'supabase' / 'migrations'
G = json.loads((D / 'gotovo_en-GB.json').read_text(encoding='utf-8'))
ID = {'en': ('en-GB', 'GB'), 'us': ('en-US', 'US'), 'au': ('en-AU', 'AU'), 'cae': ('en-CA', 'CA'), 'mxs': ('es-MX', 'MX'), 'caf': ('fr-CAE', 'CAE'),
      'ars': ('es-AR', 'AR'), 'cls': ('es-CL', 'CL'), 'cos': ('es-CO', 'CO'), 'pes': ('es-PE', 'PE'), 'ves': ('es-VE', 'VE')}
VRIJEME = {'mxs': '20261228120000', 'caf': '20261228120000', **{v: '20261228221000' for v in ('ars', 'cls', 'cos', 'pes', 'ves')}}   # ostali su upisani 23. 12.
TEKST = ('chf', 'chi')   # Švicarska: ista pitanja kao chd, dodaje se samo tekst (chd ide prije, abecedno)
for n, j in enumerate(jj):
    zg, iso = ID.get(j) or L[j][:2]
    P = {q['c']: q for q in (G if j == 'en' else json.loads((D / 'prijevod' / 'final' / f'{j}.json').read_text(encoding='utf-8')))}
    assert len(P) == len(G) and set(P) == {q['c'] for q in G}, f'{j}: nedostaju pitanja'
    rows = []
    for g in G:
        q = P[g['c']]
        assert [o['r'] for o in q['o']] == [o['r'] for o in g['o']] and sum(o['r'] for o in q['o']) == 1 and len(q['o']) == 4, (j, g['c'])
        assert q['q'].strip() and all(o['t'].strip() for o in q['o']) and len({o['t'].strip().casefold() for o in q['o']}) == 4, (j, g['c'], 'prazno ili isti odgovori')
        o = [[i + 1, x['t'].strip(), (x['e'] or '').strip() or None, x['r'], None if x['r'] else bool(y['weiche'])] for i, (x, y) in enumerate(zip(q['o'], g['o']))]
        rows.append({'id': f"{iso}{int(ed)}-{g['c'].replace('_', '-')}", 'kat': g['lista'], 'thema': g['gruppe'], 'bereich': BEREICH[g['gruppe']], 'izvor': g['c'],
                     'wg': 'ok' if any(x[4] for x in o) else 'bez_distraktora', 'text': q['q'].strip(), 'o': o})
    assert len({r['id'] for r in rows}) == len(rows)
    for f in MIG.glob(f'*_ed{ed}_duel_{razina}_{j}_*.sql'):
        f.unlink()
    dijelovi, dio, vel = [], [], 0
    for r in rows:
        t = json.dumps(r, ensure_ascii=False)
        assert '$ex$' not in t
        g = len(t.encode('utf-8')) + 2
        if vel + g > 800_000:
            dijelovi.append(dio); dio, vel = [], 0
        dio.append(t); vel += g
    dijelovi.append(dio)
    for i, d in enumerate(dijelovi, 1):
        (MIG / f'{VRIJEME.get(j, "20261223100000")}_ed{ed}_duel_{razina}_{j}_{i:02d}.sql').write_text(
            f"-- Duel ed_{ed} KO {zg} {i}/{len(dijelovi)}: {len(d)} pitanja, neaktivno. Izvor: B_App/tools/izdanje/duel_sql.py\n"
            "begin;\n"
            "create temp table x on commit drop as select * from jsonb_to_recordset($ex$[" + ',\n'.join(d) + "]$ex$::jsonb)\n"
            "  as x(id text, kat text, thema text, bereich text, izvor text, wg text, text text, o jsonb);\n"
            + ("" if j in TEKST else
            f"insert into public.duell_izdanje_status (zielgruppe, edition, status) values ('{zg}', 'ed_{ed}', 'in_arbeit') on conflict do nothing;\n"
            "insert into public.duell_fragen as f (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe, weiche_grund)\n"
            f"select x.id, 'de', 'ed_{ed}_{zg}_' || x.thema, 'dazu', x.bereich, 'leicht', 'duell-ed_{ed}-ko', false, false, x.thema, '{j}', x.kat, 'ed_{ed}',\n"
            f"  jsonb_build_object('izvor_gb', x.izvor, 'razina', '{razina}'), '{zg}', x.wg from x\n"
            "on conflict (id) do update set weiche_grund = excluded.weiche_grund;\n"
            "insert into public.duell_optionen as p (code, frage_id, nr, richtig, weiche)\n"
            "select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean, (e->>4)::boolean from x, jsonb_array_elements(x.o) e\n"
            "on conflict (code) do update set richtig = excluded.richtig, weiche = excluded.weiche;\n"
            ) +
            "insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
            f"select x.id, '{j}', x.text, null, 'ki' from x\n"
            f"union all select x.id || '-' || (e->>0), '{j}', e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.o) e\n"
            "on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now()\n"
            "  where (t.text, t.erklaerung) is distinct from (excluded.text, excluded.erklaerung);\n"
            "commit;\n", encoding='utf-8')
    print(f'{j} {zg}: {len(rows)} pitanja, {len(dijelovi)} datoteka, bez distraktora za Skretnicu {sum(r["wg"] != "ok" for r in rows)}')
