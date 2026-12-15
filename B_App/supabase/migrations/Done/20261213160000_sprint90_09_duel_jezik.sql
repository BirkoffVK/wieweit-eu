-- Sprint 90-09 (O3): jezik duela = jezik sučelja igrača. Dosad igre.jezik igre igrača – za igru s više jezika (CH, sutra IR) krivo:
-- Austrijanac u IR-DACH (osnovni de) mora dobiti duel „at“. Novo:
--  1. jezik sadržaja igrača u njegovoj igri: igra_jezik_za(profiles.igra, ui_sprache_von(user));
--  2. ta oznaka → osnovni jezik izvora duela: zielgruppen.sprache skupine kojoj je oznaka osnovni ili dodatni jezik i koja ima aktivna duel-pitanja
--     (chf → chd, caf → cae, at → at, de → de);
--  3. ako ništa – dosadašnje ponašanje.
create or replace function public.spieler_duell_jezik(p_user uuid)
returns text
language sql
stable
security definer
set search_path to ''
as $function$
  with c as (select public.igra_jezik_za(p.igra, public.ui_sprache_von(p_user)) as x
               from public.profiles p where p.id = p_user and p.igra is not null)
  select coalesce(
    (select z.sprache from public.zielgruppen z, c
      where (z.sprache = c.x or c.x = any (z.dodatni_jezici))
        and exists (select 1 from public.duell_fragen f where f.zielgruppe = z.id and f.aktiv)
      order by (z.sprache = c.x) desc, z.sortierung, z.id
      limit 1),
    (select i.jezik from public.profiles p join public.igre i on i.kod = p.igra where p.id = p_user),
    public.spiel_sprache(public.standard_spiel()));
$function$;

-- igra: redak „Duel: {zastava} {jezik}“ na ekranu pokretanja duela
create or replace function public.mein_duell_jezik()
returns jsonb
language sql
stable
security definer
set search_path to ''
as $function$
  select jsonb_build_object('jezik', x.j, 'ui', (select jz.ui_sprache from public.jezici jz where jz.kod = x.j))
    from (select public.spieler_duell_jezik(auth.uid()) as j) x
   where auth.uid() is not null;
$function$;
grant execute on function public.mein_duell_jezik() to anon, authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$duell.jezik$$, $$de-DE$$, $$spiel$$, to_jsonb($$Duell: {znak} {jezik}$$::text), $$quelle$$),
($$duell.jezik$$, $$en-GB$$, $$spiel$$, to_jsonb($$Duel: {znak} {jezik}$$::text), $$import$$),
($$duell.jezik$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Duel: {znak} {jezik}$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
