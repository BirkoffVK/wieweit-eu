# Duel pitanja za zemlje izvan Europe (SAD, Kanada, Meksiko, Australija): zaključane mape nac-*/ir-* → dopuna duela JEDNOG jezika, bez prijevoda (27. 12. 2026.).
#   py -X utf8 tools/izdanje/duel_svijet_sql.py 04 <vrijeme> [jezik …]   → supabase/migrations/<vrijeme>_ed04_duel_svijet_<j>_NN.sql
# Preskače ono što već postoji: isti točan odgovor i preklapanje riječi pitanja ≥ 0,5 s aktivnim duelom tog jezika, s ed_04 u bazi ili s ranijom mapom. Upis je NEAKTIVAN i smije se ponoviti.
import json, re, sys
from pathlib import Path
B = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(B / 'tools' / 'izdanje')); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import norm, upit  # noqa: E402
ed, VR = sys.argv[1:3]; SAMO = sys.argv[3:]
D = B / 'content' / 'izdanja' / f'ed_{ed}' / 'duel'; MIG = B / 'supabase' / 'migrations'
J = {'us': ('en-US', ['nac-US', 'ir-US-NE', 'ir-US-MW', 'ir-US-SE', 'ir-US-SC', 'ir-US-MT', 'ir-US-PAC']), 'cae': ('en-CA', ['nac-CA', 'ir-CA-ON', 'ir-CA-W']),
     'au': ('en-AU', ['nac-AU', 'ir-AU-E', 'ir-AU-SW']), 'mxs': ('es-MX', ['nac-MX', 'ir-MXCA', 'nac-GT', 'nac-SV', 'nac-HN', 'nac-NI', 'nac-CR', 'nac-PA']), 'caf': ('fr-CAE', ['ir-CA-E']),
     # Latinska Amerika i Novi Zeland (28. 12. 2026.): mapa ide u duel svog jezika; es i en su zajednički bazeni (zemlja piše u pitanju)
     'ars': ('es-AR', ['ir-KONUS', 'nac-AR', 'nac-UY', 'nac-PY']), 'cls': ('es-CL', ['nac-CL']), 'cos': ('es-CO', ['ir-ANDI', 'nac-CO', 'nac-EC']), 'pes': ('es-PE', ['nac-PE', 'nac-BO']),
     'ves': ('es-VE', ['nac-VE']), 'es': ('es-ES', ['ir-KARIB', 'nac-CU']), 'en': ('en-GB', ['nac-NZ'])}
ZAK = json.loads((D / 'svijet_zakrpa.json').read_text(encoding='utf-8'))   # izbačena pitanja i sitne zamjene teksta (proste i uvredljive riječi)
PON = set(json.loads((D / 'svijet_ponavlja_ko.json').read_text(encoding='utf-8'))) if (D / 'svijet_ponavlja_ko.json').exists() else set()   # isto pitanje postoji u zajedničkih 8.497 (mxs, caf)
MALO = re.compile(r'(?:k\.d\.|dvsn|nib|adidas|deadmau5|will\.i\.am|trivago|bell hooks|e\.l\.f\.|a-ha|lululemon|amiibo)\b|\S*[A-Z0-9@/._]')          # marke malim slovom ostaju (eBay, iPod, k.d. lang)
veliko = lambda t: t if not t[:1].islower() or MALO.match(t.split()[0] if ' ' in t and not t.startswith('bell hooks') else t) else t[0].upper() + t[1:]
rij = lambda t: {w for w in norm(t).split() if len(w) > 3}
van, uk = {}, 0
for j, (zg, MAPE) in J.items():
    if SAMO and j not in SAMO: continue
    post = {}
    for x in upit(f"select t.text q, ot.text o from public.duell_fragen f join public.duell_texte t on t.code = f.id and t.sprache = f.sprache join public.duell_optionen p on p.frage_id = f.id and p.richtig "
                  f"join public.duell_texte ot on ot.code = p.code and ot.sprache = f.sprache where f.sprache = '{j}' and f.quelle <> 'duell-ed_{ed}-svijet'"):
        post.setdefault(norm(x['o']), []).append(rij(x['q']))
    rows, dup = [], []
    for m in MAPE:
        for q in json.loads((D / m / 'gotovo.json').read_text(encoding='utf-8')):
            k = f"{m} {q['c']}"
            if k in ZAK['van']: continue
            if j == 'caf': q['q'] = re.sub(r'\s+([?!;])', r'\1', q['q'])      # Quebec: bez razmaka ispred ? ! ;
            q['q'] = q['q'].replace('MAS*H', 'M*A*S*H')                       # bez_kurziva u duel.py pokvari taj naslov
            for x in q['o']:
                x['t'], x['e'] = x['t'].replace('MAS*H', 'M*A*S*H'), (x['e'] or '').replace('MAS*H', 'M*A*S*H')
                x['t'] = veliko(ZAK['odgovor'].get(k, {}).get(x['t'], x['t']))
                for a, b in ZAK['tekst'].get(m, {}).items(): x['t'], x['e'] = x['t'].replace(a, b), (x['e'] or '').replace(a, b)
            for a, b in ZAK.get('svuda', {}).get(m, []):                      # zamjena i u pitanju i u objašnjenju, redom (npr. concha → caparazón u ars)
                q['q'] = q['q'].replace(a, b)
                for x in q['o']: x['t'], x['e'] = x['t'].replace(a, b), (x['e'] or '').replace(a, b)
            o = [[i + 1, x['t'], x['e'] or None, x['r'], None if x['r'] else bool(x['weiche'])] for i, x in enumerate(q['o'])]
            assert len(o) == 4 and sum(x[3] for x in o) == 1 and q['q'] and all(x[1] for x in o) and len({x[1].casefold() for x in o}) == 4, (m, q['c'])
            assert '*' not in q['q'].replace('Q*bert', '').replace('Sagittarius A*', '').replace('M*A*S*H', '').replace('*NSYNC', ''), (m, q['c'], q['q'])
            r = rij(q['q']); t = norm(next(x[1] for x in o if x[3]))
            if any(r and p and len(r & p) / len(r | p) >= 0.5 for p in post.get(t, [])): dup.append(f"{m} {q['c']}"); continue
            post.setdefault(t, []).append(r); Z = ('NAC' if m.startswith('nac') else m[3:].split('-')[-1])
            if f"{zg[3:]}{int(ed)}-{Z}-{q['c'].replace('_', '-')}" in PON: van.setdefault(j, []).append(k); continue
            rows.append({'id': f"{zg[3:]}{int(ed)}-{Z}-{q['c'].replace('_', '-')}", 'kat': q['lista'], 'thema': q['gruppe'], 'bereich': q['bereich'], 'izvor': q['c'], 'raz': m.split('-')[0], 'reg': m.split('-', 1)[1],
                         'wg': 'ok' if any(x[4] for x in o) else 'bez_distraktora', 'text': q['q'], 'o': o})
    van[j] = dup; assert len({r['id'] for r in rows}) == len(rows)
    dijelovi, dio, vel = [], [], 0
    for r in rows:
        t = json.dumps(r, ensure_ascii=False); assert '$ex$' not in t
        g = len(t.encode('utf-8')) + 2
        if vel + g > 800_000:
            dijelovi.append(dio); dio, vel = [], 0
        dio.append(t); vel += g
    dijelovi.append(dio); uk += len(rows)
    for i, d in enumerate(dijelovi, 1):
        (MIG / f'{VR}_ed{ed}_duel_svijet_{j}_{i:02d}.sql').write_text(
            f"-- Duel, dopuna jezika {j} ({zg}) {i}/{len(dijelovi)}: {len(d)} pitanja, neaktivno. Izvor: B_App/tools/izdanje/duel_svijet_sql.py\n"
            "begin;\n"
            "create temp table x on commit drop as select * from jsonb_to_recordset($ex$[" + ',\n'.join(d) + "]$ex$::jsonb)\n"
            "  as x(id text, kat text, thema text, bereich text, izvor text, raz text, reg text, wg text, text text, o jsonb);\n"
            f"insert into public.duell_izdanje_status (zielgruppe, edition, status) values ('{zg}', 'ed_{ed}', 'in_arbeit') on conflict do nothing;\n"
            "insert into public.duell_fragen as f (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe, weiche_grund)\n"
            f"select x.id, 'de', 'ed_{ed}_{zg}_' || x.thema, 'dazu', x.bereich, 'leicht', 'duell-ed_{ed}-svijet', false, false, x.thema, '{j}', x.kat, 'ed_{ed}',\n"
            f"  jsonb_build_object('izvor', x.izvor, 'razina', x.raz, 'regija', x.reg), '{zg}', x.wg from x\n"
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
stari = json.loads((D / 'svijet_izostavljeno.json').read_text(encoding='utf-8')) if (D / 'svijet_izostavljeno.json').exists() else {}   # 28. 12.: jezici izvan ovog pokretanja ostaju zapisani
(D / 'svijet_izostavljeno.json').write_text(json.dumps({**stari, **van}, ensure_ascii=False, indent=0), encoding='utf-8')
print('ukupno', uk)
