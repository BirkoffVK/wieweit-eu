-- Sprint 81-05 (Kresimir 11. 12. 2026): duel (i ostali tekstovi sadržaja preko anzeige_sprache) u igri s više jezika – jezik sadržaja igrača
-- (chd / chf / chi po jeziku sučelja, igra_jezik_za). Duel ostaje isti (pitanja po izvoru de-CH); duell_inhalt bez prijevoda uzima osnovni.
-- Igra igrača: izabrana (profiles.igra), za „automatski“ igra po jeziku sučelja (igra_fuer_geraet). Igre s jednim jezikom: kao do sada.
create or replace function public.anzeige_sprache()
returns text
language sql stable security definer set search_path = ''
as $$
  with u as (select (select auth.uid()) as uid, public.ui_sprache_von((select auth.uid())) as ui),
  g as (select coalesce((select p.igra from public.profiles p where p.id = u.uid), public.igra_fuer_geraet(array[u.ui])) as kod, u.ui from u)
  select coalesce(
    -- 81-05: igra s više jezika → naša oznaka jezika sadržaja (chf …)
    (select public.igra_jezik_za(g.kod, g.ui) from g where coalesce(array_length(public.igra_jezici(g.kod), 1), 1) > 1),
    -- 77-06c: jezik izabrane igre (preko jezika sučelja: at → de-AT → de), pa jezik sadržaja / sučelja
    left(coalesce((select coalesce(j.ui_sprache, i.jezik) from public.profiles p join public.igre i on i.kod = p.igra
                     join public.jezici j on j.kod = i.jezik where p.id = (select auth.uid())),
                  (select p.inhalt_sprache from public.profiles p where p.id = (select auth.uid())),
                  public.ui_sprache_von((select auth.uid()))), 2));
$$;
