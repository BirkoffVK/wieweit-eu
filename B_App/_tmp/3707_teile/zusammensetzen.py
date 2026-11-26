# sastavlja migraciju 37-07 (katalog v2) iz content/erfolge.yaml + dijelova
import yaml, json, os
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(H, '..', '..'))
d = yaml.safe_load(open(os.path.join(B, 'content', 'erfolge.yaml'), encoding='utf-8'))
q = lambda s: 'null' if s is None else "'" + str(s).replace("'", "''") + "'"
arr = lambda xs, t: "'{" + ",".join(str(x) for x in xs) + "}'::" + t
rows = []
for i, f in enumerate(d['familien'], 1):
    st = f['stufen']; assert len(st) == 8, f['id']; pu = f.get('punkte') or d['stufen_punkte'][:8]
    rows.append((f, i, st, pu, None))
for i, f in enumerate(d['teile'], 101):
    assert len(f['stufen']) == 1, f['id']
    rows.append((dict(f, gruppe='geheim'), i, f['stufen'], [0], 'andenken'))
vals = ",\n".join(f"  ({q(f['id'])}, {q(f['gruppe'])}, {i}, {q(f['name'])}, {q(f['text'])}, {q(f.get('text_eins'))}, {q(f.get('hinweis'))}, {q(sa)}, "
                  f"{q(f['metrik'])}, 'global', {arr(st, 'numeric[]')}, {arr(pu, 'integer[]')}, {q(f.get('ikona'))}, "
                  f"{'true' if f.get('geheim') else 'false'}, {'false' if f.get('aktiv') is False else 'true'})" for f, i, st, pu, sa in rows)
katalog = f"""insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, text_eins, hinweis, sammlung, metrik, scope, stufen, punkte, ikona, geheim, aktiv) values
{vals}
on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
  text_eins = excluded.text_eins, hinweis = excluded.hinweis, sammlung = excluded.sammlung, metrik = excluded.metrik, scope = excluded.scope,
  stufen = excluded.stufen, punkte = excluded.punkte, ikona = excluded.ikona, geheim = excluded.geheim, aktiv = excluded.aktiv, geaendert = now();
update public.erfolg_familien set aktiv = false, geaendert = now() where id in ({", ".join(q(x) for x in d['ausgemustert'])});
"""
kopf = """-- Wie weit? – Sprint 37-07 (odluke Kresimira 26. 11. 2026): katalog Erfolga v2.
--   - uniformnost: svaki Erfolg ima točno 8 razina (Holz … Diamant); 15 aktivnih Erfolga (+ Werber kad bude praćenja pozivnica)
--   - zbirka „Andenken“: 22 stavke (jednokratni koraci + 11 tajnih), zbirka je jedan Erfolg s 8 razina;
--     broji zbroj svih događaja stavki: 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000 (37-07b)
--   - izbačeno: Erobert, Duelle gespielt, Mitspieler, Freundesligen, Frühzug, Pendlerzug, Mittags-/Feierabendzug (→ „Pünktlich“);
--     Regio-Reisender, Landesmeister, Mitautor, Perfektes Duell, Volle Zehn, Gründer, Herausforderer, Großer Tag, Tagesbester → stavke zbirke
--   - Bahnhöfe: zajedno za sve lige (333 kolodvora); „Text bei 1“ (text_eins)
--   - pragovi iz simulacije prosječnog igrača: ~13 % nakon 10 dana, ~41 % nakon 3 mjeseca, ~67 % nakon godinu
--   - dosegnute razine i značke se brišu (testni podaci) – zatim admin → Erfolge → „Alle neu berechnen“
-- Dokument: A_Doku/AC_Sprint/37-07_Sprint_Erfolge_Katalog_v2.md. Pokretanje: SQL Editor → Run (nakon 37-06b). Idempotentno.

alter table public.erfolg_familien add column if not exists text_eins text;
alter table public.erfolg_familien add column if not exists sammlung text references public.erfolg_familien (id) on delete set null;
alter table public.erfolg_familien drop constraint if exists erfolg_familien_check;
alter table public.erfolg_familien add constraint erfolg_familien_check
  check (cardinality(punkte) = cardinality(stufen) and (case when sammlung is null then cardinality(stufen) between 1 and 8 else cardinality(stufen) = 1 end));

-- ───────────────────────── katalog v2 (content/erfolge.yaml) ─────────────────────────
"""
reset = """
-- novi pragovi → stare razine i značke ne vrijede (testni podaci)
delete from public.erfolg_stufen_erreicht;
update public.profiles set abzeichen = '{}' where cardinality(abzeichen) > 0;

-- ───────────────────────── izračun ─────────────────────────
"""
teile = [open(os.path.join(H, n), encoding='utf-8').read() for n in ('b_fortschritt.sql', 'c_rpc.sql', 'd_admin.sql')]
out = kopf + katalog + reset + teile[0] + "\n-- ───────────────────────── za igru (RPC) ─────────────────────────\n" + teile[1] + "\n" + teile[2]
z = os.path.join(B, 'supabase', 'migrations', '20261127120000_sprint37_07_katalog.sql')
open(z, 'w', encoding='utf-8').write(out)
print(z, len(out.splitlines()), 'redaka;', len(rows), 'redaka kataloga')

# ── 37-07b: zbirka broji zbroj svih događaja (za bazu na kojoj je 37-07 već pokrenut) ──
an = next(f for f in d['familien'] if f['id'] == 'andenken')
kopf_b = f"""-- Wie weit? – Sprint 37-07b (odluka Kresimira 26. 11. 2026): zbirka „Andenken“ broji SVE događaje.
--   - svaki put kad se stavka dogodi (ponoćna vožnja, remi, Punktlandung …) zbirka dobiva +1; jednokratni koraci
--     (3 Freundesligen, sve Regio-lige, savezna zemlja) broje se jednom
--   - razine zbirke: 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000 (simulacija: ~7 nakon 10 dana, ~70 nakon 3 mj., ~270 nakon godinu)
--   - popis stavki u igri pokazuje koliko puta (×N)
-- Dokument: A_Doku/AC_Sprint/37-07_Sprint_Erfolge_Katalog_v2.md (odj. 6). Pokretanje: SQL Editor → Run (nakon 37-07). Idempotentno.
--   Zatim admin → Erfolge → „Alle neu berechnen“.

update public.erfolg_familien
   set stufen = {arr(an['stufen'], 'numeric[]')}, text = {q(an['text'])}, text_eins = {q(an.get('text_eins'))}, geaendert = now()
 where id = 'andenken';

-- stari pragovi zbirke ne vrijede – razine zbirke i njihovi Bahnpunkte slažu se ponovno („Alle neu berechnen“); značka zbirke ostaje
delete from public.erfolg_stufen_erreicht where familie = 'andenken';

-- ───────────────────────── izračun ─────────────────────────
"""
out_b = kopf_b + teile[0] + "\n-- ───────────────────────── za igru (RPC) ─────────────────────────\n" + teile[1]
zb = os.path.join(B, 'supabase', 'migrations', '20261127130000_sprint37_07b_andenken_zaehlen.sql')
open(zb, 'w', encoding='utf-8').write(out_b)
print(zb, len(out_b.splitlines()), 'redaka')
