# Duel pitanja iz odgovora Interrail lista → dopuna duela JEDNOG jezika (duel postoji samo po jeziku, ne po igri; odluka Krešimira 27. 12. 2026.).
#   py -X utf8 tools/izdanje/duel_dopuna_sql.py 04 [mapa_s_dup]   → supabase/migrations/20261227200000_ed04_duel_dopuna_<j>_NN.sql + duel/dopuna_izostavljeno.json
# Bez prijevoda: svaka regija puni samo jezik na kojem je napisana. mapa_s_dup: dup_<j>.json, pitanja koja u bazi već postoje (preskaču se).
# Upis je NEAKTIVAN; datoteke se smiju pokrenuti više puta (aktiv i statistika ostaju).
import json, sys
from pathlib import Path
B = Path(__file__).resolve().parents[2]
ed = sys.argv[1]; DUP = Path(sys.argv[2])
D = B / 'content' / 'izdanja' / f'ed_{ed}' / 'duel'
MIG = B / 'supabase' / 'migrations'
R = {'DACH': 'de-DE', 'IBER': 'es-ES', 'FR': 'fr-FR', 'BRIT': 'en-GB', 'APEN': 'it-IT', 'EXYU': 'hr-HR', 'NORD': 'sv-SE', 'BENELUX': 'nl-NL', 'JIE': 'ro-RO', 'V4': 'pl-PL', 'TR': 'tr-TR', 'ISTOK': 'az-AZ'}
van, uk = {}, 0
for reg, zg in sorted(R.items(), key=lambda x: x[1]):
    j, iso = zg.split('-')
    G = json.loads((D / f'ir-{reg}' / 'gotovo.json').read_text(encoding='utf-8'))
    dup = {x[0]: x[3] for x in json.loads((DUP / f'dup_{j}.json').read_text(encoding='utf-8'))}
    van[j] = dup
    rows = []
    for q in G:
        if q['c'] in dup:
            continue
        o = [[i + 1, x['t'], x['e'] or None, x['r'], None if x['r'] else bool(x['weiche'])] for i, x in enumerate(q['o'])]
        assert len(o) == 4 and sum(x[3] for x in o) == 1 and q['q'] and all(x[1] for x in o) and len({x[1].casefold() for x in o}) == 4, (j, q['c'])
        rows.append({'id': f"{iso}{int(ed)}-{reg}-{q['c'].replace('_', '-')}", 'kat': q['lista'], 'thema': q['gruppe'], 'bereich': q['bereich'], 'izvor': q['c'],
                     'wg': 'ok' if any(x[4] for x in o) else 'bez_distraktora', 'text': q['q'], 'o': o})
    assert len({r['id'] for r in rows}) == len(rows) == len(G) - len(dup)
    dijelovi, dio, vel = [], [], 0
    for r in rows:
        t = json.dumps(r, ensure_ascii=False); assert '$ex$' not in t
        g = len(t.encode('utf-8')) + 2
        if vel + g > 800_000:
            dijelovi.append(dio); dio, vel = [], 0
        dio.append(t); vel += g
    dijelovi.append(dio); uk += len(rows)
    for i, d in enumerate(dijelovi, 1):
        (MIG / f'20261227200000_ed{ed}_duel_dopuna_{j}_{i:02d}.sql').write_text(
            f"-- Duel, dopuna jezika {j} ({zg}) {i}/{len(dijelovi)}: {len(d)} pitanja, neaktivno. Izvor: B_App/tools/izdanje/duel_dopuna_sql.py\n"
            "begin;\n"
            "create temp table x on commit drop as select * from jsonb_to_recordset($ex$[" + ',\n'.join(d) + "]$ex$::jsonb)\n"
            "  as x(id text, kat text, thema text, bereich text, izvor text, wg text, text text, o jsonb);\n"
            f"insert into public.duell_izdanje_status (zielgruppe, edition, status) values ('{zg}', 'ed_{ed}', 'in_arbeit') on conflict do nothing;\n"
            "insert into public.duell_fragen as f (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe, weiche_grund)\n"
            f"select x.id, 'de', 'ed_{ed}_{zg}_' || x.thema, 'dazu', x.bereich, 'leicht', 'duell-ed_{ed}-ir', false, false, x.thema, '{j}', x.kat, 'ed_{ed}',\n"
            f"  jsonb_build_object('izvor', x.izvor, 'razina', 'ir', 'regija', '{reg}'), '{zg}', x.wg from x\n"
            "on conflict (id) do update set weiche_grund = excluded.weiche_grund;\n"
            "insert into public.duell_optionen as p (code, frage_id, nr, richtig, weiche)\n"
            "select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean, (e->>4)::boolean from x, jsonb_array_elements(x.o) e\n"
            "on conflict (code) do update set richtig = excluded.richtig, weiche = excluded.weiche;\n"
            "insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
            f"select x.id, '{j}', x.text, null, 'ki' from x\n"
            f"union all select x.id || '-' || (e->>0), '{j}', e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.o) e\n"
            "on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now()\n"
            "  where (t.text, t.erklaerung) is distinct from (excluded.text, excluded.erklaerung);\n"
            "commit;\n", encoding='utf-8')
    print(f'{j} {zg}: {len(rows)} pitanja (već u bazi {len(dup)}), {len(dijelovi)} datoteka, bez distraktora za Skretnicu {sum(r["wg"] != "ok" for r in rows)}')
(D / 'dopuna_izostavljeno.json').write_text(json.dumps(van, ensure_ascii=False, indent=0), encoding='utf-8')
print('ukupno', uk)
