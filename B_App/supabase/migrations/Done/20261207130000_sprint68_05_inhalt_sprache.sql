-- Sprint 68-05 (Kresimir 6. 12. 2026): izbornik „Jezik pitanja“ za cijelu igru (kao jezik sučelja i materinji jezik).
-- profiles.inhalt_sprache: jezik na kojem igrač dobiva pitanja i odgovore (null = kao sučelje). Vožnju i dane igra šalje sama
-- (Edge `fahrt` dobiva jezik u zahtjevu); duel, grupe, odgovori lige, prijave i statistika čitaju ga ovdje preko anzeige_sprache().
-- Smije se mijenjati bilo kada; službena vožnja ostaje na jeziku na kojem je odvožena (journeys.sprache).

alter table public.profiles add column if not exists inhalt_sprache text;
comment on column public.profiles.inhalt_sprache is '68-05: jezik pitanja i odgovora (null = jezik sučelja)';

create or replace function public.anzeige_sprache()
returns text
language sql stable security definer set search_path = ''
as $$
  select left(coalesce((select p.inhalt_sprache from public.profiles p where p.id = (select auth.uid())),
                       public.ui_sprache_von((select auth.uid()))), 2);
$$;

create or replace function public.inhalt_sprache_setzen(p_sprache text)
returns text
language plpgsql security definer set search_path = ''
as $$
declare
  v text := nullif(btrim(coalesce(p_sprache, '')), '');
begin
  if (select auth.uid()) is null then raise exception 'profil:nicht_angemeldet'; end if;
  if v is not null and v !~ '^[a-z]{2}(-[A-Z]{2})?$' then raise exception 'profil:sprache_ungueltig'; end if;
  update public.profiles set inhalt_sprache = v where id = (select auth.uid());
  return v;
end;
$$;
revoke all on function public.inhalt_sprache_setzen(text) from public, anon;
grant execute on function public.inhalt_sprache_setzen(text) to authenticated;
