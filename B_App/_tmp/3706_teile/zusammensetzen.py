# sastavlja migraciju 37-06 iz dijelova + katalog iz content/erfolge.yaml + kartica igrača iz 37-03
import yaml, json, re, os
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
d = yaml.safe_load(open(os.path.join(B, 'content', 'erfolge.yaml'), encoding='utf-8'))
q = lambda s: 'null' if s is None else "'" + str(s).replace("'", "''") + "'"
def arr(xs, typ): return "'{" + ",".join(str(x) for x in xs) + "}'::" + typ
rows = []
for i, f in enumerate(d['familien'], 1):
    st = f['stufen']; pu = f.get('punkte') or d['stufen_punkte'][:len(st)]
    assert len(pu) == len(st), f['id']
    rows.append(f"  ({q(f['id'])}, {q(f['gruppe'])}, {i}, {q(f['name'])}, {q(f['text'])}, {q(f.get('hinweis'))}, {q(f['metrik'])}, "
                f"{q(f.get('scope', 'global'))}, {arr(st, 'numeric[]')}, {arr(pu, 'integer[]')}, {q(f.get('ikona'))}, "
                f"{'true' if f.get('geheim') else 'false'}, {'false' if f.get('aktiv') is False else 'true'})")
seed = ("insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, hinweis, metrik, scope, stufen, punkte, ikona, geheim, aktiv) values\n"
        + ",\n".join(rows) + "\non conflict (id) do nothing;\n\n"
        + "-- izvori Bahnpunkte, razina, zamjena (odluke 26. 11. vrijede i za postojeće ključeve)\n"
        + "update public.fortschritt_konfig set punkte = punkte || " + q(json.dumps(d['punkte'])) + "::jsonb, geladen = now() where id = 1;")
k = open(os.path.join(B, 'supabase', 'migrations', '20261125160000_sprint37_03_spieler_karte.sql'), encoding='utf-8').read()
a = k.index('create or replace function public.spieler_karte(p_user uuid)')
e = k.index('grant execute on function public.spieler_karte(uuid) to authenticated;') + len('grant execute on function public.spieler_karte(uuid) to authenticated;')
karte = k[a:e]
alt = re.search(r"'abzeichen', coalesce\(\(select jsonb_agg\(jsonb_build_object\('emoji', er\.emoji, 'name', er\.name\) order by t\.o\)\s+from unnest\(pr\.abzeichen\) with ordinality t\(x, o\)\s+join public\.erfolge er on er\.id = split_part\(t\.x, '@', 1\)\), '\[\]'::jsonb\),", karte)
assert alt, 'abzeichen u spieler_karte nije pronađen'
karte = karte[:alt.start()] + "'abzeichen', public.abzeichen_info(p_user)," + karte[alt.end():]
teile = ''.join(open(os.path.join(os.path.dirname(__file__), n), encoding='utf-8').read() for n in ('3706_a.sql', '3706_b.sql', '3706_c.sql', '3706_d.sql'))
teile = teile.replace('-- @@SEED@@', seed).replace('-- @@SPIELER_KARTE@@', karte)
ziel = os.path.join(B, 'supabase', 'migrations', '20261127100000_sprint37_06_erfolge.sql')
open(ziel, 'w', encoding='utf-8').write(teile)
print(ziel, len(teile.splitlines()), 'redaka;', len(rows), 'obitelji')
