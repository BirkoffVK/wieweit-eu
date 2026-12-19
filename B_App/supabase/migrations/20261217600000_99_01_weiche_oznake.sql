-- Sprint 99-01: oznake Skretnice (A_Doku/AC_Sprint/Sprint-99/99_Sprint_Skretnica_kvaliteta_tvrdnji.md)
--   duell_fragen.weiche_grund  null = neocijenjeno | ok | odaje (pitanje odaje odgovor) | bez_distraktora (nijedan uvjerljiv)
--   duell_optionen.weiche      null = neocijenjeno | true = distraktor ide u Skretnicu | false = preočit (samo klasični duel)
-- Ocjena se upisuje na izvoru (ed_02: GB, DE, HR; ed_03: GB3) i prenosi po tablici weiche_prijenos.
-- Stupci bez zadane vrijednosti = samo promjena kataloga (bez prepisivanja tablice); lock_timeout da igrači ne čekaju.
set lock_timeout = '5s';

alter table public.duell_fragen add column if not exists weiche_grund text
  check (weiche_grund in ('ok', 'odaje', 'bez_distraktora'));
alter table public.duell_optionen add column if not exists weiche boolean;

alter table public.weiche_fragen drop constraint if exists weiche_fragen_grund_check;
alter table public.weiche_fragen add constraint weiche_fragen_grund_check
  check (grund in ('nicht_dazu', 'verweis', 'odaje', 'bez_distraktora'));

reset lock_timeout;

-- osvježenje uzima ocjenu s pitanja (prije je grund računalo samo iz vrste i teksta, pa bi ocjena nestala pri svakom osvježenju)
create or replace function public.weiche_fragen_auffrischen(p_jezik text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_n int;
begin
  insert into public.weiche_fragen (frage_id, jezik, bereich, grund, aktualisiert)
  select f.id, public.duell_quelle_jezik(f.zielgruppe), f.bereich,
         case when f.typ = 'nicht_dazu' then 'nicht_dazu'
              when public.weiche_verweis((select t.text from public.duell_texte t where t.code = f.id and t.sprache = f.sprache)) then 'verweis'
              when f.weiche_grund in ('odaje', 'bez_distraktora') then f.weiche_grund end,
         now()
    from public.duell_fragen f
   where f.aktiv and f.bereich is not null and public.duell_quelle_jezik(f.zielgruppe) is not null
     and (p_jezik is null or public.duell_quelle_jezik(f.zielgruppe) = p_jezik)
  on conflict (frage_id) do update set jezik = excluded.jezik, bereich = excluded.bereich, grund = excluded.grund, aktualisiert = now();
  delete from public.weiche_fragen w
   where (p_jezik is null or w.jezik = p_jezik)
     and not exists (select 1 from public.duell_fragen f where f.id = w.frage_id and f.aktiv);
  select count(*) into v_n from public.weiche_fragen where grund is null and (p_jezik is null or jezik = p_jezik);
  return jsonb_build_object('fragen', v_n);
end;
$$;
revoke all on function public.weiche_fragen_auffrischen(text) from public, anon;

-- obitelji: odakle se ocjena prenosi (17. 12.: provjereno po šiframa i položaju točnog odgovora)
--   nr    = prijevod, isti redoslijed opcija → pitanje se prenosi kad je točan odgovor na istom mjestu, distraktori po broju
--   tekst = ista jezična varijanta s izmiješanim redoslijedom → pitanje kad je točan odgovor isti tekst, distraktori po tekstu
-- red: manji prije (cilj iz reda 1 smije biti izvor u redu 2). Ne pogođeno (lokalizirano pitanje) ostaje null = kao dosad.
create table if not exists public.weiche_prijenos (
  edition  text not null,
  red      smallint not null default 1,
  izvor    text not null,      -- prefiks šifre, npr. GB3
  izvor_zg text not null,
  cilj     text not null,
  cilj_zg  text not null,
  nacin    text not null check (nacin in ('nr', 'tekst')),
  primary key (edition, cilj, izvor)
);
alter table public.weiche_prijenos enable row level security;

insert into public.weiche_prijenos (edition, red, izvor, izvor_zg, cilj, cilj_zg, nacin)
select 'ed_02', 1, 'GB', 'en-GB', p, zg, 'nr' from (values
  ('AM','hy-AM'),('AU','en-AU'),('AZ','az-AZ'),('BG','bg-BG'),('CA','en-CA'),('CZ','cs-CZ'),('DK','da-DK'),('EE','et-EE'),
  ('ES','es-ES'),('FI','fi-FI'),('GE','ka-GE'),('GR','el-GR'),('HU','hu-HU'),('IE','ga-IE'),('IS','is-IS'),('LT','lt-LT'),
  ('LU','lb-LU'),('LV','lv-LV'),('MT','mt-MT'),('NL','nl-NL'),('NO','nb-NO'),('PL','pl-PL'),('PT','pt-PT'),('RO','ro-RO'),
  ('RU','ru-RU'),('SE','sv-SE'),('SK','sk-SK'),('TR','tr-TR'),('UA','uk-UA'),('US','en-US')) v(p, zg)
union all select 'ed_02', 1, 'DE', 'de-DE', 'AT', 'de-AT', 'tekst'
union all select 'ed_02', 1, 'DE', 'de-DE', 'CH', 'de-CH', 'tekst'
union all select 'ed_02', 2, 'CH', 'de-CH', 'FR', 'fr-FR', 'nr'
union all select 'ed_02', 2, 'CH', 'de-CH', 'IT', 'it-IT', 'nr'
union all select 'ed_02', 1, 'HR', 'hr-HR', p, zg, 'nr' from (values ('MK','mk-MK'),('SI','sl-SI'),('XK','sq-XK')) v(p, zg)
union all select 'ed_02', 1, 'HR', 'hr-HR', p, zg, 'tekst' from (values ('RS','sr-RS'),('BA','bs-BA')) v(p, zg)
union all select 'ed_03', 1, 'GB3', 'en-GB', p || '3', zg, 'nr' from (values
  ('AM','hy-AM'),('AT','de-AT'),('AU','en-AU'),('AZ','az-AZ'),('BA','bs-BA'),('BG','bg-BG'),('CA','en-CA'),('CH','de-CH'),
  ('CZ','cs-CZ'),('DE','de-DE'),('DK','da-DK'),('EE','et-EE'),('ES','es-ES'),('FI','fi-FI'),('FR','fr-FR'),('GE','ka-GE'),
  ('GR','el-GR'),('HR','hr-HR'),('HU','hu-HU'),('IE','ga-IE'),('IS','is-IS'),('IT','it-IT'),('LT','lt-LT'),('LU','lb-LU'),
  ('LV','lv-LV'),('MK','mk-MK'),('MT','mt-MT'),('NL','nl-NL'),('NO','nb-NO'),('PL','pl-PL'),('PT','pt-PT'),('RO','ro-RO'),
  ('RS','sr-RS'),('RU','ru-RU'),('SE','sv-SE'),('SI','sl-SI'),('SK','sk-SK'),('TR','tr-TR'),('UA','uk-UA'),('US','en-US'),
  ('XK','sq-XK')) v(p, zg)
union all select 'ed_03', 2, 'DE3', 'de-DE', 'AT3', 'de-AT', 'tekst'
union all select 'ed_03', 2, 'DE3', 'de-DE', 'CH3', 'de-CH', 'tekst'
union all select 'ed_03', 2, 'HR3', 'hr-HR', 'RS3', 'sr-RS', 'tekst'
union all select 'ed_03', 2, 'HR3', 'hr-HR', 'BA3', 'bs-BA', 'tekst'
on conflict do nothing;

-- prijenos ocjene s izvora na ciljeve jednog izdanja (po paru izvor → cilj, filtar po zielgruppe + edition; ~12.000 pitanja po paru)
--   p_cilj_zg: samo jedna ciljna skupina; p_pregazi: prepiši i već upisanu ocjenu cilja (nakon ponovne ocjene izvora)
create or replace function public.weiche_prenesi(p_edition text, p_cilj_zg text default null, p_pregazi boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' set enable_seqscan = off as $$   -- velike tablice samo preko indeksa
declare
  r record;
  v_f int; v_o int;
  v_out jsonb := '[]'::jsonb;
begin
  perform pg_advisory_xact_lock(hashtext('weiche_prenesi'));
  create temp table if not exists _wp (s_id text primary key, t_id text, s_spr text, t_spr text) on commit drop;
  for r in select * from public.weiche_prijenos p
            where p.edition = p_edition and (p_cilj_zg is null or p.cilj_zg = p_cilj_zg)
            order by p.red, p.cilj loop
    truncate _wp;
    insert into _wp
    select s.id, t.id, s.sprache, t.sprache
      from public.duell_fragen s
      cross join lateral (select t.id, t.sprache from public.duell_fragen t       -- po primarnom ključu, nikad cijela tablica
                           where t.id = r.cilj || '-' || substr(s.id, length(r.izvor) + 2)
                             and t.aktiv and (p_pregazi or t.weiche_grund is null) offset 0) t
     where s.zielgruppe = r.izvor_zg and s.edition = p_edition and s.weiche_grund is not null
       and case r.nacin
             when 'nr' then
               (select o.nr from public.duell_optionen o where o.frage_id = s.id and o.richtig limit 1)
             = (select o.nr from public.duell_optionen o where o.frage_id = t.id and o.richtig limit 1)
             else
               (select x.text from public.duell_optionen o join public.duell_texte x on x.code = o.code and x.sprache = s.sprache
                 where o.frage_id = s.id and o.richtig limit 1)
             = (select x.text from public.duell_optionen o join public.duell_texte x on x.code = o.code and x.sprache = t.sprache
                 where o.frage_id = t.id and o.richtig limit 1)
           end;
    analyze _wp;
    update public.duell_fragen t set weiche_grund = s.weiche_grund
      from _wp w join public.duell_fragen s on s.id = w.s_id
     where t.id = w.t_id;
    get diagnostics v_f = row_count;
    if r.nacin = 'nr' then
      update public.duell_optionen ot set weiche = os.weiche
        from _wp w join public.duell_optionen os on os.frage_id = w.s_id and not os.richtig
       where ot.frage_id = w.t_id and ot.nr = os.nr and not ot.richtig;
    else
      update public.duell_optionen ot set weiche = os.weiche
        from _wp w
        join public.duell_optionen os on os.frage_id = w.s_id and not os.richtig
        join public.duell_texte ts on ts.code = os.code and ts.sprache = w.s_spr
        join public.duell_optionen o2 on o2.frage_id = w.t_id and not o2.richtig
        join public.duell_texte tt on tt.code = o2.code and tt.sprache = w.t_spr and tt.text = ts.text
       where ot.code = o2.code;
    end if;
    get diagnostics v_o = row_count;
    v_out := v_out || jsonb_build_object('izvor', r.izvor, 'cilj', r.cilj, 'nacin', r.nacin, 'fragen', v_f, 'opcije', v_o);
  end loop;
  return v_out;
end;
$$;
revoke all on function public.weiche_prenesi(text, text, boolean) from public, anon, authenticated;
