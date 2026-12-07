# Sprint 70-01 (7. 12. 2026): generator po ciljnoj skupini.
# SQL se slaže iz zadnjih verzija funkcija u migrations/Done/ (zamjene se provjeravaju – svaka točno jednom).
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DONE = os.path.join(H, '..', 'migrations', 'Done')
OUT = os.path.join(H, '..', 'migrations', '20261207110000_sprint70_01_generator_zielgruppe.sql')

def fn(datei, name):
    s = open(os.path.join(DONE, datei), encoding='utf-8').read().replace('\r\n', '\n')
    m = re.search(r'create or replace function public\.' + name + r'\(.*?\n\$\$;\n', s, re.S)
    assert m, name
    return m.group(0)

def rep(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

pe = fn('20261204140000_sprint61_01_tag_pakete.sql', 'pakete_erzeugen')
pe = rep(pe, "public.pakete_erzeugen(p_spiel text default 'de', p_seed double precision default null)",
             "public.pakete_erzeugen(p_spiel text, p_zielgruppe text, p_seed double precision default null)")
pe = rep(pe, "    raise exception 'nepoznata igra %', p_spiel;\n  end if;",
             "    raise exception 'nepoznata igra %', p_spiel;\n  end if;\n"
             "  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then\n"
             "    raise exception 'nepoznata ciljna skupina %', p_zielgruppe;\n  end if;")
pe = rep(pe, "from public.tag_pakete where spiel = p_spiel;",
             "from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe;")
pe = rep(pe, "     where bereich = any (c_bereiche) and stufe in ('leicht', 'mittel', 'schwer');",
             "     where bereich = any (c_bereiche) and stufe in ('leicht', 'mittel', 'schwer') and zielgruppe = p_zielgruppe;")
pe = rep(pe, "insert into public.tag_pakete (spiel, runde, nr, fragen) values (p_spiel, v_runde, v_nr, v_paket);",
             "insert into public.tag_pakete (spiel, zielgruppe, runde, nr, fragen) values (p_spiel, p_zielgruppe, v_runde, v_nr, v_paket);")
pe = rep(pe, "raise exception 'nijedan paket – nema dovoljno pitanja (bereit + freigabe) po područjima i težini';",
             "raise exception 'nijedan paket – ciljna skupina % nema dovoljno pitanja (bereit + freigabe) po područjima i težini', p_zielgruppe;")

te = fn('20261205140000_sprint63_03a_antwort_kod.sql', 'tag_erstellen')
te = rep(te, "  v_versuch int := 0;\nbegin\n",
             "  v_versuch int := 0;\n  v_zg text;\nbegin\n"
             "  select zielgruppe into v_zg from public.spiele where id = p_spiel;\n"
             "  if v_zg is null then return 'keine_zielgruppe'; end if;\n")
te = rep(te, "select fragen into v_paket from public.tag_pakete where spiel = p_spiel order by runde, nr offset v_tr.tag - 1 limit 1;",
             "select fragen into v_paket from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg order by runde, nr offset v_tr.tag - 1 limit 1;")
te = rep(te, "    perform public.pakete_erzeugen(p_spiel);", "    perform public.pakete_erzeugen(p_spiel, v_zg);")

sql = f"""-- Sprint 70-01 (odluke Kresimira 7. 12. 2026): generator paketa po CILJNOJ SKUPINI.
-- Svako pitanje (s odgovorima) pripada jednoj ciljnoj skupini; generator se pokreće posebno za svaku skupinu i
-- uzima samo njezina pitanja. Težina (leicht/mittel/schwer) računa se UNUTAR skupine (4/7 · 2/7 · 1/7).
-- Budući paketi se zamjenjuju (pakete_ersetzen), prošli dani ostaju kakvi jesu.
--   zielgruppen               – 12 ciljnih skupina (jezik + područje), aktiv = generator smije raditi
--   katalog_fragen.zielgruppe – pripadnost pitanja (ed_02 → de-DE); ed_01 bez skupine (ne ulazi u nove pakete)
--   spiele.zielgruppe         – čije pakete igra koristi za dane (de → de-DE)
--   tag_pakete.zielgruppe     – paketi po skupini; PK (spiel, zielgruppe, runde, nr)
--   pakete_erzeugen(spiel, zielgruppe[, seed]) · pakete_erzeugen(spiel[, seed]) = omotač (skupina iz spiele)
--   pakete_ersetzen(spiel, zielgruppe) – briše neiskorištene pakete i slaže novi krug
--   tag_erstellen                  – uzima paket skupine svoje igre
begin;

create table if not exists public.zielgruppen (
  id         text primary key,          -- npr. de-DE, hr-DACH
  sprache    text not null,             -- de | hr | sr | bs | en
  gebiet     text not null,             -- DE, AT, CH, HR, RS, BA, DACH, GB, US, AU
  name       text not null,
  sortierung int  not null default 0,
  aktiv      boolean not null default false,
  angelegt   timestamptz not null default now()
);
comment on table public.zielgruppen is 'Sprint 70-01: ciljne skupine (jezik + područje); svaka je zasebna igra s vlastitim pitanjima i paketima';
alter table public.zielgruppen enable row level security;
drop policy if exists zielgruppen_lesen on public.zielgruppen;
create policy zielgruppen_lesen on public.zielgruppen for select using (true);
grant select on public.zielgruppen to anon, authenticated;

insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, aktiv) values
  ('de-DE',   'de', 'DE',   'Deutsch – Deutschland',        1, true),
  ('de-AT',   'de', 'AT',   'Deutsch – Österreich',         2, false),
  ('de-CH',   'de', 'CH',   'Deutsch – Schweiz',            3, false),
  ('hr-HR',   'hr', 'HR',   'Hrvatski – Hrvatska',          4, false),
  ('sr-RS',   'sr', 'RS',   'Srpski – Srbija',              5, false),
  ('bs-BA',   'bs', 'BA',   'Bosanski – BiH',               6, false),
  ('hr-DACH', 'hr', 'DACH', 'Hrvatski – dijaspora DACH',    7, false),
  ('sr-DACH', 'sr', 'DACH', 'Srpski – dijaspora DACH',      8, false),
  ('bs-DACH', 'bs', 'DACH', 'Bosanski – dijaspora DACH',    9, false),
  ('en-GB',   'en', 'GB',   'English – United Kingdom',    10, false),
  ('en-US',   'en', 'US',   'English – United States',     11, false),
  ('en-AU',   'en', 'AU',   'English – Australia',         12, false)
on conflict (id) do nothing;

alter table public.katalog_fragen add column if not exists zielgruppe text references public.zielgruppen (id);
update public.katalog_fragen set zielgruppe = 'de-DE' where edition = '02';
create index if not exists katalog_fragen_zielgruppe_idx on public.katalog_fragen (zielgruppe);

alter table public.spiele add column if not exists zielgruppe text references public.zielgruppen (id);
update public.spiele set zielgruppe = 'de-DE' where id = 'de' and zielgruppe is null;

alter table public.tag_pakete add column if not exists zielgruppe text not null default 'de-DE' references public.zielgruppen (id);
alter table public.tag_pakete drop constraint if exists tag_pakete_pkey;
alter table public.tag_pakete add primary key (spiel, zielgruppe, runde, nr);

-- pogled: težina unutar skupine (partition by zielgruppe); stupci edition/zielgruppe na kraju
create or replace view public.katalog_fragen_spiel as
with top5 as (
  select a.edition, a.frage_code as code,
         (array_agg(t.pv_monat order by t.pv_monat desc))[1:5] as pv
    from public.katalog_antworten a
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = 'de'
   where t.pv_monat is not null
   group by a.edition, a.frage_code
),
rang as (
  select f.edition, f.code,
         (row_number() over (partition by f.zielgruppe
                             order by f.leichtigkeit desc,
                                      coalesce(p.pv[cardinality(p.pv) / 2 + 1], 0) desc,
                                      f.code) - 0.5)
         / count(*) over (partition by f.zielgruppe) as p
    from public.katalog_fragen f
    left join top5 p on p.edition = f.edition and p.code = f.code
   where f.leichtigkeit is not null and f.status = 'bereit' and f.freigabe and f.aktiv
)
select f.kat_id,
       f.edition,
       f.code,
       coalesce(f.bereich, g.bereich) as bereich,
       coalesce(f.meta ->> 'schwierigkeit',
                case when r.p is null then 'mittel'
                     when r.p < 4.0 / 7 then 'leicht'
                     when r.p < 6.0 / 7 then 'mittel'
                     else 'schwer' end) as stufe,
       f.untergruppe as basis,
       f.kurzliste,
       coalesce(f.typ, 'geschlossen') as typ,
       f.zielgruppe
  from public.katalog_fragen f
  left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
  left join rang r on r.edition = f.edition and r.code = f.code
 where f.status = 'bereit' and f.freigabe and f.aktiv;
comment on view public.katalog_fragen_spiel is 'Sprint 70-01: pitanja koja smiju u igru – područje, težina unutar ciljne skupine, podgrupa, skupina';

-- ───────── generator po skupini (iz 61-01, uz filtar skupine) ─────────
{pe}revoke all on function public.pakete_erzeugen(text, text, double precision) from public, anon, authenticated;
grant execute on function public.pakete_erzeugen(text, text, double precision) to service_role;

-- stari poziv (admin, tag_erstellen prije 70-01): skupina iz spiele
create or replace function public.pakete_erzeugen(p_spiel text default 'de', p_seed double precision default null)
returns int language sql security definer set search_path = ''
as $$ select public.pakete_erzeugen(p_spiel, (select zielgruppe from public.spiele where id = p_spiel), p_seed) $$;

-- zamjena budućih paketa: dani koji već postoje (daily_offers) zadržavaju svoje pakete (prvih N po redu), ostali se brišu
create or replace function public.pakete_ersetzen(p_spiel text, p_zielgruppe text)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_genutzt int;
begin
  select coalesce(max(t.tag), 0) into v_genutzt
    from public.tag_trassen t
    join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
   where t.spiel = p_spiel;
  delete from public.tag_pakete p
   using (select runde, nr, row_number() over (order by runde, nr) as pos
            from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
   where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos > v_genutzt;
  perform public.katalog_stufen_aktualisieren();
  return public.pakete_erzeugen(p_spiel, p_zielgruppe);
end;
$$;
revoke all on function public.pakete_ersetzen(text, text) from public, anon, authenticated;
grant execute on function public.pakete_ersetzen(text, text) to service_role;

-- ───────── dan: paket skupine svoje igre (iz 63-03a) ─────────
{te}
commit;

-- prvi krug za de-DE (budući paketi zamijenjeni, prošli dani ostaju):
select public.pakete_ersetzen('de', 'de-DE') as pakete_de_DE;
"""
open(OUT, 'w', encoding='utf-8', newline='\n').write(sql)
print(os.path.basename(OUT), len(sql))
print('zagrade', sql.count('(') - sql.count(')'))
