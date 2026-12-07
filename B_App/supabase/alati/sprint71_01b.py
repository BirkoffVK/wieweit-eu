# Sprint 71-01b (Kresimir 7. 12. 2026): šifra pitanja i odgovora jedinstvena UNUTAR ciljne skupine (preduvjet za kopiranje u skupinu, 71-04b).
#   * zielgruppe i u katalog_fragen_text, katalog_antworten_text, katalog_objave (iz roditelja)
#   * ključevi (edition, code[, …]) → (edition, zielgruppe, code[, …]); strani ključevi s ON DELETE/UPDATE CASCADE
#   * globalni code_uidx → (zielgruppe, code); broj nove šifre odgovora i dalje globalan po pitanju (ista šifra = isti odgovor u svim skupinama)
#   * okidač: redak bez skupine dobiva skupinu roditelja samo ako je jednoznačna, inače greška (nikad tiho u krivu skupinu)
#   * sve funkcije i pogledi spajaju i po skupini; funkcije koje primaju kat_id traže pitanje izravno po kat_id (nosi skupinu)
# Ulaz: definicije iz baze (pg_get_functiondef / pg_get_viewdef). Poziv: python sprint71_01b.py <fdefs.json>
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, '..', 'migrations', '20261207170000_sprint71_01b_skupina_u_kljucu.sql')
t = open(sys.argv[1], encoding='utf-8').read()
defs = {r['proname']: r['d'].replace('\r\n', '\n') for r in json.loads(t[t.index('{'):])['rows']}


def zamijeni(d, staro, novo, n=1):
    assert d.count(staro) == n, (staro[:80], d.count(staro))
    return d.replace(staro, novo)


# opći spojevi: x.edition = y.edition and x.code = y.code / frage_code → + skupina
JOIN = [
    (r'(\w+)\.edition = (\w+)\.edition and \1\.code = \2\.code\b', r'\1.edition = \2.edition and \1.zielgruppe = \2.zielgruppe and \1.code = \2.code'),
    (r'(\w+)\.edition = (\w+)\.edition and \1\.code = \2\.frage_code\b', r'\1.edition = \2.edition and \1.zielgruppe = \2.zielgruppe and \1.code = \2.frage_code'),
    (r'(\w+)\.edition = (\w+)\.edition and \1\.frage_code = \2\.code\b', r'\1.edition = \2.edition and \1.zielgruppe = \2.zielgruppe and \1.frage_code = \2.code'),
]


def spojevi(d):
    n = 0
    for rx, rep in JOIN:
        d, k = re.subn(rx, rep, d)
        n += k
    k = d.count('on conflict (edition, code, sprache)')
    d = d.replace('on conflict (edition, code, sprache)', 'on conflict (edition, zielgruppe, code, sprache)')
    return d, n + k


funcs = {}
for name in ['admin_code_info', 'admin_ed_antwort_neu', 'admin_ed_antwort_speichern', 'admin_ed_frage', 'admin_ed_frage_speichern',
             'admin_ed_fragen', 'admin_fragen_uebersicht', 'admin_uebersetzen_stand', 'tag_erstellen']:
    d, n = spojevi(defs[name])
    assert n > 0, name
    funcs[name] = d

# --- posebno po funkciji ---
d = funcs['admin_code_info']
d = zamijeni(d, "'qa', t.qa, 'edition', t.edition)", "'qa', t.qa, 'edition', t.edition, 'zielgruppe', t.zielgruppe)", 2)
funcs['admin_code_info'] = d

d = funcs['admin_ed_antwort_neu']
d = zamijeni(d, "where a.edition = p_edition and a.frage_code = p_frage_code", "where a.edition = p_edition and a.zielgruppe = p_zielgruppe and a.frage_code = p_frage_code")
d = zamijeni(d, "-- sljedeći broj: nikad ponovno iskorišten (i isključeni odgovori zadržavaju svoje šifre)",
             "-- sljedeći broj: nikad ponovno iskorišten (i isključeni odgovori zadržavaju svoje šifre); 71-01b: preko SVIH skupina – ista šifra = isti odgovor")
d = zamijeni(d, "insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)\n  values (p_edition, v_code,",
             "insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)\n  values (p_edition, p_zielgruppe, v_code,")
funcs['admin_ed_antwort_neu'] = d

d = funcs['admin_ed_antwort_speichern']
d = zamijeni(d, "where a.edition = p_edition and a.frage_code = v_fc", "where a.edition = p_edition and a.zielgruppe = p_zielgruppe and a.frage_code = v_fc")
d = zamijeni(d, "insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)\n  values (p_edition, p_code,",
             "insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)\n  values (p_edition, p_zielgruppe, p_code,")
d = zamijeni(d, "where edition = p_edition and code = p_code and sprache <> v_sp", "where edition = p_edition and zielgruppe = p_zielgruppe and code = p_code and sprache <> v_sp")
funcs['admin_ed_antwort_speichern'] = d

d = funcs['admin_ed_frage_speichern']
d = zamijeni(d, "insert into public.katalog_fragen_text (edition, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)\n  values (p_edition, p_code,",
             "insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)\n  values (p_edition, p_zielgruppe, p_code,")
funcs['admin_ed_frage_speichern'] = d

d = funcs['tag_erstellen']
d = zamijeni(d, "insert into public.katalog_objave (edition, code, spiel, tag, datum)\n  select f.edition, f.code,",
             "insert into public.katalog_objave (edition, zielgruppe, code, spiel, tag, datum)\n  select f.edition, f.zielgruppe, f.code,")
funcs['tag_erstellen'] = d

# --- funkcije koje primaju kat_id: pitanje izravno po kat_id ---
GLAVA = {n: defs[n][:defs[n].index('AS $function$')] for n in defs if 'AS $function$' in defs[n]}
TIJELO = {
'fragen_texte': """
  select coalesce(jsonb_object_agg(q.id, jsonb_strip_nulls(jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))), '{}'::jsonb)
    from unnest(coalesce(p_ids, '{}')) as q (id)
    join public.katalog_fragen f on f.kat_id = q.id
    join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = left(p_sprache, 2)
   where cardinality(p_ids) <= 2000;
""",
'katalog_frage_text': """
  select t.frage
    from public.katalog_fragen f
    join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache
   where p_question is not null and f.kat_id = p_question;
""",
'katalog_antwort_kod': """
  select a.code
    from public.katalog_fragen f
    join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code
    join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
   where f.kat_id = p_question
     and (t.name = p_name or p_name = any (t.aliase))
   order by (t.name = p_name) desc
   limit 1;
""",
'katalog_kod_der_frage': """
  select exists (
    select 1 from public.katalog_fragen f
      join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code
     where f.kat_id = p_question and a.code = p_kod);
""",
'katalog_antwort_neu': """
declare
  v_ed text;
  v_zg text;
  v_fc text;
  v_kod text;
  v_nr int;
begin
  if p_question is null or coalesce(btrim(p_name), '') = '' then return null; end if;
  select f.edition, f.zielgruppe, f.code into v_ed, v_zg, v_fc from public.katalog_fragen f where f.kat_id = p_question;
  if v_fc is null then return null; end if;
  -- 1. već postoji (naziv ili alias, na jeziku upisa)
  v_kod := public.katalog_antwort_kod(p_question, p_name, p_sprache);
  if v_kod is not null then return v_kod; end if;
  -- 2. sljedeća slobodna šifra preko svih skupina (ista šifra = isti odgovor); zaključavanje po pitanju
  perform pg_advisory_xact_lock(hashtext('katalog_antwort:' || v_fc));
  select coalesce(max(nullif(substring(a.code from '_(\\d+)$'), '')::int), 0) + 1 into v_nr
    from public.katalog_antworten a where a.frage_code = v_fc;
  v_kod := v_fc || '_' || lpad(v_nr::text, 3, '0');
  insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, aktiv, quelle_sprache)
  values (v_ed, v_zg, v_kod, v_fc, 'Aktivno', false, 'spieler', true, p_sprache);
  insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_quelle, qa)
  values (v_ed, v_zg, v_kod, p_sprache, btrim(p_name),
          case when p_upis is not null and lower(btrim(p_upis)) <> lower(btrim(p_name)) then array[btrim(p_upis)] else '{}' end,
          'spieler', 'neu');
  return v_kod;
end;
""",
'tag_sprache_texte': """
  with tag as (
    select c.full_day from public.daily_offer_content c where c.daily_offer_id = p_offer
  ), fragen as (
    select f ->> 'id' as id, f -> 'antworten' as antworten from tag, jsonb_array_elements(coalesce(tag.full_day -> 'fragen', '[]'::jsonb)) f
  ), kods as (
    select distinct fragen.id as q, a ->> 'k' as k from fragen, jsonb_array_elements(coalesce(fragen.antworten, '[]'::jsonb)) a where a ->> 'k' is not null
  )
  select jsonb_build_object(
    'fragen', public.fragen_texte((select array_agg(id) from fragen), p_sprache),
    'antworten', coalesce((select jsonb_object_agg(x.code, jsonb_build_object('name', x.name, 'aliase', to_jsonb(x.aliase)))
                             from (select distinct on (t.code) t.code, t.name, t.aliase
                                     from kods
                                     join public.katalog_fragen f on f.kat_id = kods.q
                                     join public.katalog_antworten_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = kods.k
                                    where t.sprache = left(p_sprache, 2)
                                    order by t.code) x), '{}'::jsonb)
  );
""",
}
for n, b in TIJELO.items():
    funcs[n] = GLAVA[n] + 'AS $function$' + b + '$function$'

# katalog_antwort_text: samo šifra odgovora (povijest, lige, moderacija) – opcionalno pitanje za točnu skupinu;
# bez pitanja: skupina na jeziku upita prednost, pa novije izdanje
KAT_ANTWORT_TEXT = """drop function if exists public.katalog_antwort_text(text, text);
create or replace function public.katalog_antwort_text(p_kod text, p_sprache text, p_question text default null)
returns text
language sql stable security definer set search_path = ''
as $function$
  select t.name
    from public.katalog_antworten_text t
    left join public.zielgruppen z on z.id = t.zielgruppe
    left join public.katalog_fragen f on f.kat_id = p_question
   where p_kod is not null and t.code = p_kod and t.sprache = p_sprache
     and (p_question is null or (t.edition = f.edition and t.zielgruppe = f.zielgruppe))
   order by (z.sprache = p_sprache) desc nulls last, t.edition desc
   limit 1;
$function$;
"""
assert 'STABLE' in defs['katalog_antwort_text'] or 'stable' in defs['katalog_antwort_text'], 'katalog_antwort_text volatilnost'

# prijevod (Übersetzung): stavka = šifra (jednom, i ako je u više skupina); upis u SVE skupine s tom šifrom kojima taj jezik nedostaje
d = defs['admin_uebersetzen_offen']
a0 = d.index("  if p_art = 'katalog_antwort' then")
a1 = d.index("  elsif p_art = 'duell' then")
KAT_OFFEN = """  if p_art = 'katalog_antwort' then
    -- po pitanju (pitanje jednom kao naslov); cijela pitanja dok se ne skupi ~limit odgovora
    -- 71-01b: šifra jednom i kad je u više skupina (izvor: de-DE prednost); upis ide u sve skupine kojima jezik nedostaje
    return coalesce((
      select jsonb_agg(jsonb_build_object(
               'code', q.code, 'frage', q.texte,
               'antworten', q.antworten) order by q.code)
        from (
          select q0.*, sum(q0.n) over (order by q0.code) as kum
            from (
              select distinct on (f.code) f.code,
                     (select jsonb_object_agg(t.sprache, t.frage) from public.katalog_fragen_text t
                       where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte,
                     o.antworten, o.n
                from public.katalog_fragen f
                cross join lateral (
                  select count(*) as n,
                         jsonb_agg(jsonb_build_object('code', a.code,
                           'texte', (select jsonb_object_agg(t.sprache, t.name) from public.katalog_antworten_text t
                                      where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache in ('de', 'hr', 'en')))
                           order by a.code) as antworten
                    from public.katalog_antworten a
                   where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.aktiv and a.status <> 'Neaktivno'
                     and not exists (select 1 from public.katalog_antworten_text t
                                      where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache)) o
               where f.aktiv and o.n > 0 and (p_nach is null or f.code > p_nach)
               order by f.code, (f.zielgruppe = 'de-DE') desc, f.zielgruppe) q0) q
       where q.kum - q.n < v_lim), '[]'::jsonb);

  elsif p_art = 'katalog_frage' then
    return coalesce((
      select jsonb_agg(jsonb_build_object('code', x.code, 'texte', x.texte) order by x.code)
        from (select distinct on (f.code) f.code,
                     (select jsonb_object_agg(t.sprache, jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))
                        from public.katalog_fragen_text t
                       where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte
                from public.katalog_fragen f
               where f.aktiv and (p_nach is null or f.code > p_nach)
                 and not exists (select 1 from public.katalog_fragen_text t
                                  where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache)
               order by f.code, (f.zielgruppe = 'de-DE') desc, f.zielgruppe limit v_lim) x), '[]'::jsonb);

"""
assert "elsif p_art = 'katalog_frage' then" in d[a0:a1]
funcs['admin_uebersetzen_offen'] = d[:a0] + KAT_OFFEN + d[a1:]

d = defs['admin_uebersetzung_speichern']
d = zamijeni(d, """    insert into public.katalog_antworten_text as t (edition, code, sprache, name, qa)
    select a.edition, a.code, p_sprache, btrim(z ->> 'text'), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_antworten a on a.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, code, sprache) do update set name = excluded.name, qa = 'ki', version = t.version + 1, geaendert = now();""",
"""    -- 71-01b: u sve skupine s tom šifrom kojima jezik nedostaje (prilagođeni tekst druge skupine se ne prepisuje)
    insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, qa)
    select a.edition, a.zielgruppe, a.code, p_sprache, btrim(z ->> 'text'), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_antworten a on a.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, zielgruppe, code, sprache) do nothing;""")
d = zamijeni(d, """    insert into public.katalog_fragen_text as t (edition, code, sprache, frage, grenzen, qa)
    select f.edition, f.code, p_sprache, btrim(z ->> 'text'), nullif(btrim(coalesce(z ->> 'erklaerung', '')), ''), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_fragen f on f.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, code, sprache) do update set frage = excluded.frage, grenzen = excluded.grenzen, qa = 'ki', version = t.version + 1, geaendert = now();""",
"""    insert into public.katalog_fragen_text as t (edition, zielgruppe, code, sprache, frage, grenzen, qa)
    select f.edition, f.zielgruppe, f.code, p_sprache, btrim(z ->> 'text'), nullif(btrim(coalesce(z ->> 'erklaerung', '')), ''), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_fragen f on f.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, zielgruppe, code, sprache) do nothing;""")
funcs['admin_uebersetzung_speichern'] = d

# --- pogledi ---
v = defs['katalog_fragen_spiel']
v = zamijeni(v, "SELECT a.edition,\n            a.frage_code AS code,", "SELECT a.edition,\n            a.zielgruppe,\n            a.frage_code AS code,")
v = zamijeni(v, "JOIN katalog_fragen f0 ON (((f0.edition = a.edition) AND (f0.code = a.frage_code))))",
             "JOIN katalog_fragen f0 ON (((f0.edition = a.edition) AND (f0.zielgruppe = a.zielgruppe) AND (f0.code = a.frage_code))))")
v = zamijeni(v, "JOIN katalog_antworten_text t ON (((t.edition = a.edition) AND (t.code = a.code) AND",
             "JOIN katalog_antworten_text t ON (((t.edition = a.edition) AND (t.zielgruppe = a.zielgruppe) AND (t.code = a.code) AND")
v = zamijeni(v, "GROUP BY a.edition, a.frage_code", "GROUP BY a.edition, a.zielgruppe, a.frage_code")
v = zamijeni(v, "SELECT f_1.edition,\n            f_1.code,", "SELECT f_1.edition,\n            f_1.zielgruppe,\n            f_1.code,")
v = zamijeni(v, "LEFT JOIN top5 p ON (((p.edition = f_1.edition) AND (p.code = f_1.code))))",
             "LEFT JOIN top5 p ON (((p.edition = f_1.edition) AND (p.zielgruppe = f_1.zielgruppe) AND (p.code = f_1.code))))")
v = zamijeni(v, "LEFT JOIN rang r ON (((r.edition = f.edition) AND (r.code = f.code))))",
             "LEFT JOIN rang r ON (((r.edition = f.edition) AND (r.zielgruppe = f.zielgruppe) AND (r.code = f.code))))")
VIEW_F = v.rstrip().rstrip(';') + ';\n'

v = defs['katalog_antworten_spiel']
v = zamijeni(v, "SELECT a_1.edition,\n            a_1.frage_code,", "SELECT a_1.edition,\n            a_1.zielgruppe,\n            a_1.frage_code,")
v = zamijeni(v, "PARTITION BY a_1.edition, a_1.frage_code", "PARTITION BY a_1.edition, a_1.zielgruppe, a_1.frage_code")
v = zamijeni(v, "JOIN katalog_antworten_text t ON (((t.edition = a_1.edition) AND (t.code = a_1.code) AND",
             "JOIN katalog_antworten_text t ON (((t.edition = a_1.edition) AND (t.zielgruppe = a_1.zielgruppe) AND (t.code = a_1.code) AND")
v = zamijeni(v, "        END AS seltenheit\n   FROM a", "        END AS seltenheit,\n    zielgruppe\n   FROM a")
VIEW_A = v.rstrip().rstrip(';') + ';\n'

# provjera: nijedan spoj samo po (edition, code) bez skupine
for n, d in funcs.items():
    for m in re.finditer(r'(\w+)\.edition = (\w+)\.edition and \1\.(?:code|frage_code) = ', d):
        assert False, (n, m.group(0))
for v in (VIEW_F, VIEW_A):
    assert not re.search(r'\(\((\w+)\.edition = (\w+)\.edition\) AND \(\1\.(?:code|frage_code)', v), v[:60]

DDL = """
-- 1) skupina u tekstovima i objavama (iz roditelja)
alter table public.katalog_fragen_text    add column if not exists zielgruppe text references public.zielgruppen (id);
alter table public.katalog_antworten_text add column if not exists zielgruppe text references public.zielgruppen (id);
alter table public.katalog_objave         add column if not exists zielgruppe text references public.zielgruppen (id);
update public.katalog_fragen_text t    set zielgruppe = f.zielgruppe from public.katalog_fragen f    where f.edition = t.edition and f.code = t.code and t.zielgruppe is null;
update public.katalog_antworten_text t set zielgruppe = a.zielgruppe from public.katalog_antworten a where a.edition = t.edition and a.code = t.code and t.zielgruppe is null;
update public.katalog_objave t         set zielgruppe = f.zielgruppe from public.katalog_fragen f    where f.edition = t.edition and f.code = t.code and t.zielgruppe is null;
alter table public.katalog_fragen_text    alter column zielgruppe set not null;
alter table public.katalog_antworten_text alter column zielgruppe set not null;
alter table public.katalog_objave         alter column zielgruppe set not null;

-- 2) ključevi sa skupinom
alter table public.katalog_fragen_text    drop constraint katalog_fragen_text_edition_code_fkey;
alter table public.katalog_antworten      drop constraint katalog_antworten_edition_frage_code_fkey;
alter table public.katalog_antworten_text drop constraint katalog_antworten_text_edition_code_fkey;
alter table public.katalog_objave         drop constraint katalog_objave_edition_code_fkey;
alter table public.katalog_fragen         drop constraint katalog_fragen_pkey,         add constraint katalog_fragen_pkey         primary key (edition, zielgruppe, code);
alter table public.katalog_antworten      drop constraint katalog_antworten_pkey,      add constraint katalog_antworten_pkey      primary key (edition, zielgruppe, code);
alter table public.katalog_fragen_text    drop constraint katalog_fragen_text_pkey,    add constraint katalog_fragen_text_pkey    primary key (edition, zielgruppe, code, sprache);
alter table public.katalog_antworten_text drop constraint katalog_antworten_text_pkey, add constraint katalog_antworten_text_pkey primary key (edition, zielgruppe, code, sprache);
alter table public.katalog_objave         drop constraint katalog_objave_pkey,         add constraint katalog_objave_pkey         primary key (edition, zielgruppe, code, spiel, tag);
alter table public.katalog_fragen_text    add constraint katalog_fragen_text_frage_fkey     foreign key (edition, zielgruppe, code)
  references public.katalog_fragen (edition, zielgruppe, code) on delete cascade on update cascade;
alter table public.katalog_antworten      add constraint katalog_antworten_frage_fkey       foreign key (edition, zielgruppe, frage_code)
  references public.katalog_fragen (edition, zielgruppe, code) on delete cascade on update cascade;
alter table public.katalog_antworten_text add constraint katalog_antworten_text_antwort_fkey foreign key (edition, zielgruppe, code)
  references public.katalog_antworten (edition, zielgruppe, code) on delete cascade on update cascade;
alter table public.katalog_objave         add constraint katalog_objave_frage_fkey          foreign key (edition, zielgruppe, code)
  references public.katalog_fragen (edition, zielgruppe, code) on delete cascade on update cascade;

-- 3) šifra jedinstvena unutar skupine
drop index if exists public.katalog_fragen_code_uidx;
drop index if exists public.katalog_antworten_code_uidx;
create unique index katalog_fragen_code_uidx    on public.katalog_fragen (zielgruppe, code);
create unique index katalog_antworten_code_uidx on public.katalog_antworten (zielgruppe, code);
drop index if exists public.katalog_antworten_frage;
drop index if exists public.katalog_antworten_frage_idx;
create index katalog_antworten_frage_idx on public.katalog_antworten (edition, zielgruppe, frage_code);
create index if not exists katalog_antworten_frage_code_idx on public.katalog_antworten (frage_code);

-- 4) redak bez skupine: skupina roditelja samo ako je jednoznačna (stari pozivi), inače greška
drop trigger if exists katalog_antworten_zielgruppe on public.katalog_antworten;
drop function if exists public.katalog_antworten_zielgruppe_setzen();
create or replace function public.katalog_zielgruppe_setzen()
returns trigger language plpgsql set search_path = ''
as $$
declare
  v text[];
begin
  if new.zielgruppe is null then
    if tg_table_name = 'katalog_antworten' then
      select array_agg(f.zielgruppe) into v from public.katalog_fragen f where f.edition = new.edition and f.code = new.frage_code;
    elsif tg_table_name = 'katalog_antworten_text' then
      select array_agg(a.zielgruppe) into v from public.katalog_antworten a where a.edition = new.edition and a.code = new.code;
    else
      select array_agg(f.zielgruppe) into v from public.katalog_fragen f where f.edition = new.edition and f.code = new.code;
    end if;
    if cardinality(v) > 1 then raise exception 'katalog: skupina nije jednoznačna (% %) – navedi zielgruppe', new.edition, new.code; end if;
    new.zielgruppe := v[1];
  end if;
  return new;
end;
$$;
create trigger katalog_zielgruppe before insert on public.katalog_antworten      for each row execute function public.katalog_zielgruppe_setzen();
create trigger katalog_zielgruppe before insert on public.katalog_antworten_text for each row execute function public.katalog_zielgruppe_setzen();
create trigger katalog_zielgruppe before insert on public.katalog_fragen_text    for each row execute function public.katalog_zielgruppe_setzen();
create trigger katalog_zielgruppe before insert on public.katalog_objave         for each row execute function public.katalog_zielgruppe_setzen();
"""

sql = f"""-- Sprint 71-01b (Kresimir 7. 12. 2026): šifra pitanja i odgovora jedinstvena unutar ciljne skupine (preduvjet za 71-04b kopiranje u skupinu).
-- Skripta: supabase/alati/sprint71_01b.py (definicije funkcija iz baze). Jedna transakcija.
--   * zielgruppe i u tekstovima pitanja/odgovora i objavama; ključevi (edition, zielgruppe, code); kaskada pri brisanju i promjeni
--   * code_uidx po skupini; broj nove šifre odgovora globalan po pitanju (ista šifra = isti odgovor u svim skupinama)
--   * funkcije i pogledi spajaju i po skupini; kat_id funkcije traže pitanje po kat_id (nosi skupinu)
--   * Übersetzung: šifra jednom; upis u sve skupine s tom šifrom kojima jezik nedostaje (postojeći tekst se ne prepisuje)
--   * katalog_antwort_text(šifra, jezik[, kat_id]) – s pitanjem točna skupina, bez njega skupina na jeziku upita
begin;
{DDL}
-- 5) pogledi
{VIEW_F}{VIEW_A}
-- 6) funkcije
{chr(10).join(f'-- {n}{chr(10)}{d.rstrip()};{chr(10)}' for n, d in sorted(funcs.items()))}
{KAT_ANTWORT_TEXT}revoke all on function public.katalog_antwort_text(text, text, text) from public, anon, authenticated;
grant execute on function public.katalog_antwort_text(text, text, text) to service_role;

commit;
notify pgrst, 'reload schema';
select public.katalog_stufen_aktualisieren() as stufen;
"""
open(OUT, 'w', encoding='utf-8', newline='\n').write(sql)
print(os.path.basename(OUT), len(sql), 'funkcija', len(funcs) + 1)
