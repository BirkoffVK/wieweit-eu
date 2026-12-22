"""Završna zakrpa KO → jedan SQL za sve jezike (samo tekst i objašnjenja). Pokrenuti NAKON svih datoteka duel_ko; ako neki jezik još nije u bazi, stane s greškom.
py -X utf8 tools/izdanje/duel_zakrpa_sql.py <mapa s finalima prije zakrpe>"""
import json, sys
from pathlib import Path
B = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(B / '_tmp' / 'duel_152'))
from tr import L
D = B / 'content/izdanja/ed_04/duel/ko'; ID = {'en': 'GB', 'us': 'US', 'au': 'AU', 'cae': 'CA'}
cit = lambda p: {q['c']: q for q in json.loads(Path(p).read_text(encoding='utf-8'))}
k = lambda q: (q['q'], [(o['t'], o['e']) for o in q['o']])
R = []
for j in ['en'] + sorted(f.stem for f in (D / 'prijevod/final').glob('*.json')):
    a, b = (cit(D / 'gotovo_prije_zakrpe.json'), cit(D / 'gotovo_en-GB.json')) if j == 'en' else (cit(Path(sys.argv[1]) / f'{j}.json'), cit(D / f'prijevod/final/{j}.json'))
    for c, q in b.items():
        if k(q) != k(a[c]):
            i = f"{ID.get(j) or L[j][1]}4-{c.replace('_', '-')}"; R.append([i, j, q['q'].strip(), None])
            R += [[f'{i}-{n}', j, o['t'].strip(), (o['e'] or '').strip() or None] for n, o in enumerate(q['o'], 1)]
t = ',\n'.join(json.dumps(r, ensure_ascii=False) for r in R); assert '$ex$' not in t
(B / 'supabase/migrations/20261223200000_ed04_duel_zakrpa.sql').write_text(f"""-- Duel ed_04 KO: završna zakrpa ({len(R) // 5} pitanja u svim jezicima). Pokrenuti nakon 20261223100000_ed04_duel_ko_*. Izvor: tools/izdanje/duel_zakrpa_sql.py
begin;
create temp table x on commit drop as select e->>0 code, e->>1 sprache, e->>2 t, e->>3 er from jsonb_array_elements($ex$[{t}]$ex$::jsonb) e;
do $$ declare n int; begin
  select count(*) into n from x where not exists (select 1 from public.duell_texte d where d.code = x.code and d.sprache = x.sprache);
  if n > 0 then raise exception 'Nedostaje % tekstova: prvo pokreni sve datoteke duel_ko', n; end if;
end $$;
update public.duell_texte d set text = x.t, erklaerung = x.er, version = d.version + 1, geaendert = now()
  from x where d.code = x.code and d.sprache = x.sprache and (d.text, d.erklaerung) is distinct from (x.t, x.er);
commit;
""", encoding='utf-8'); print(len(R) // 5, 'pitanja', len(R), 'tekstova')
