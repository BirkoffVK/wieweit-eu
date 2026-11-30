-- Sprint 45-02c2a (pravila: A_Doku/AC_Sprint/45-02c2_Blokada_Brisanje_Pravila.md, odluke Kresimira 29. 11. 2026: tiha i tvrda blokada, DSGVO):
-- temelj blokade igrača + izvoz podataka igrača iz admina.
--   spieler_sperre            – trenutna blokada igrača: stupanj ('still' = tiha, 'hart' = tvrda), razlog iz popisa, do kada (null = trajno).
--   sperre_stufe(igrač)       – stupanj koji upravo vrijedi (istekla blokada ne vrijedi – gasi se sama, bez posla). Ovo će čitati igra i baza (c2b).
--   admin_sperre(igrač)       – stanje za karticu igrača.
--   admin_sperre_setzen       – postavlja / mijenja blokadu (razlog obavezan; 'sonstiges' i trajna traže bilješku); dnevnik.
--   admin_sperre_aufheben     – ukida blokadu; dnevnik.
--   admin_spieler_export      – kopija podataka igrača (DSGVO čl. 15 / 20) kao JSON; dnevnik bilježi da je izvoz napravljen.
-- OVAJ KORAK JOŠ NE MIJENJA IGRU: blokada se upisuje i vidi u adminu, a učinak (tablice liga, duel, početak vožnje, poruka igraču) dolazi u c2b / c2c.
-- Brisanje računa s povratom pretplate: c2d.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.spieler_sperre (
  user_id uuid primary key references public.profiles (id) on delete cascade,
  stufe text not null check (stufe in ('still', 'hart')),
  grund text not null check (grund in ('name', 'liga', 'antworten', 'betrug', 'missbrauch', 'sonstiges')),
  notiz text,
  seit timestamptz not null default now(),
  bis timestamptz,                         -- null = trajno
  admin_id uuid
);
alter table public.spieler_sperre enable row level security;
revoke all on table public.spieler_sperre from public, anon, authenticated;
comment on table public.spieler_sperre is '45-02c2: blokada igrača koju je postavio admin (tiha / tvrda), s razlogom i rokom';

-- stupanj koji upravo vrijedi: null | 'still' | 'hart'
create or replace function public.sperre_stufe(p_user uuid)
returns text
language sql stable security definer set search_path = ''
as $$
  select s.stufe from public.spieler_sperre s where s.user_id = p_user and (s.bis is null or s.bis > now());
$$;
revoke all on function public.sperre_stufe(uuid) from public, anon, authenticated;

create or replace function public.admin_sperre(p_user uuid)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select jsonb_build_object('stufe', s.stufe, 'grund', s.grund, 'notiz', s.notiz, 'seit', s.seit, 'bis', s.bis,
                                    'aktiv', s.bis is null or s.bis > now())
            from public.spieler_sperre s where s.user_id = p_user);
end;
$$;

-- p_tage: 7, 30 … ili null = trajno
create or replace function public.admin_sperre_setzen(p_user uuid, p_stufe text, p_grund text, p_tage integer, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_notiz text := nullif(btrim(coalesce(p_notiz, '')), '');
  v_bis timestamptz := case when p_tage is null then null else now() + make_interval(days => p_tage) end;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;
  if p_user = (select auth.uid()) then raise exception 'admin:selbst'; end if;
  if p_stufe is null or p_stufe not in ('still', 'hart') then raise exception 'admin:stufe'; end if;
  if p_grund is null or p_grund not in ('name', 'liga', 'antworten', 'betrug', 'missbrauch', 'sonstiges') then raise exception 'admin:grund'; end if;
  if p_tage is not null and (p_tage < 1 or p_tage > 365) then raise exception 'admin:dauer'; end if;
  if v_notiz is null and (p_grund = 'sonstiges' or p_tage is null) then raise exception 'admin:notiz'; end if;

  insert into public.spieler_sperre as s (user_id, stufe, grund, notiz, seit, bis, admin_id)
  values (p_user, p_stufe, p_grund, v_notiz, now(), v_bis, (select auth.uid()))
  on conflict (user_id) do update set
    stufe = excluded.stufe, grund = excluded.grund, notiz = excluded.notiz, seit = excluded.seit, bis = excluded.bis, admin_id = excluded.admin_id;

  perform public.admin_protokoll_schreiben('sperre', p_user, public.anzeige_name(p_user),
    jsonb_build_object('stufe', p_stufe, 'grund', p_grund, 'tage', p_tage, 'bis', v_bis, 'notiz', v_notiz));
  return jsonb_build_object('stufe', p_stufe, 'grund', p_grund, 'bis', v_bis);
end;
$$;

create or replace function public.admin_sperre_aufheben(p_user uuid, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_alt public.spieler_sperre;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  delete from public.spieler_sperre s where s.user_id = p_user returning s.* into v_alt;
  if v_alt.user_id is null then raise exception 'admin:keine_sperre'; end if;
  perform public.admin_protokoll_schreiben('sperre_aufgehoben', p_user, public.anzeige_name(p_user),
    jsonb_build_object('stufe', v_alt.stufe, 'grund', v_alt.grund, 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('aufgehoben', true);
end;
$$;

-- kopija podataka igrača (na zahtjev igrača). Čita povijest tog JEDNOG igrača – rijetka radnja admina, ne poziva je igra.
create or replace function public.admin_spieler_export(p_user uuid)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;

  v := jsonb_build_object(
    'erstellt', now(),
    'profil', (select to_jsonb(p) from public.profiles p where p.id = p_user),
    'konto', (select jsonb_build_object('email', u.email, 'angelegt', u.created_at, 'letzte_anmeldung', u.last_sign_in_at, 'anonym', u.is_anonymous)
                from auth.users u where u.id = p_user),
    'fahrten', coalesce((select jsonb_agg(jsonb_build_object('datum', o.game_date, 'spiel', o.country, 'von', j.origin, 'nach', j.destination,
                                                            'begonnen', j.hin_started_at, 'beendet', j.hin_completed_at, 'ergebnis', j.hin_result)
                                          order by o.game_date, o.country)
                           from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                          where j.owner_id = p_user), '[]'::jsonb),
    'antworten', coalesce((select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position)
                             from public.journey_answers a join public.journeys j on j.id = a.journey_id
                            where j.owner_id = p_user), '[]'::jsonb),
    'bahnpunkte', coalesce((select jsonb_agg(jsonb_build_object('spiel', b.spiel, 'quelle', b.quelle, 'punkte', b.punkte, 'am', b.am) order by b.am)
                              from public.punkte_buchungen b where b.user_id = p_user), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(to_jsonb(e) - 'user_id' order by e.am)
                           from public.erfolg_stufen_erreicht e where e.user_id = p_user), '[]'::jsonb),
    'statistik', coalesce((select jsonb_agg(jsonb_build_object('spiel', w.spiel, 'werte', w.werte, 'listen', w.listen))
                             from public.spieler_wissen w where w.user_id = p_user), '[]'::jsonb),
    'rechte', coalesce((select jsonb_agg(to_jsonb(r) - 'user_id' order by r.created_at)
                          from public.entitlements r where r.user_id = p_user), '[]'::jsonb),
    'fahrscheine', coalesce((select jsonb_agg(to_jsonb(f) - 'user_id' order by f.erstellt)
                               from public.fahrscheine f where f.user_id = p_user), '[]'::jsonb),
    'freundesligen', coalesce((select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at)
                                 from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
                                where m.user_id = p_user), '[]'::jsonb),
    'duelle', coalesce((select jsonb_agg(jsonb_build_object('art', d.art, 'status', d.status, 'erstellt', d.erstellt, 'beendet', d.beendet,
                                                           'punkte_ich', case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
                                                           'punkte_gegner', case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end)
                                         order by d.erstellt)
                          from public.duelle d where d.spieler_a = p_user or d.spieler_b = p_user), '[]'::jsonb),
    'duell_wertung', (select to_jsonb(dw) - 'user_id' from public.duell_wertung dw where dw.user_id = p_user),
    'sperre', (select to_jsonb(s) - 'user_id' - 'admin_id' from public.spieler_sperre s where s.user_id = p_user));

  perform public.admin_protokoll_schreiben('export', p_user, public.anzeige_name(p_user), '{}'::jsonb);
  return v;
end;
$$;

revoke all on function public.admin_sperre(uuid), public.admin_sperre_setzen(uuid, text, text, integer, text), public.admin_sperre_aufheben(uuid, text),
  public.admin_spieler_export(uuid) from public, anon;
grant execute on function public.admin_sperre(uuid), public.admin_sperre_setzen(uuid, text, text, integer, text), public.admin_sperre_aufheben(uuid, text),
  public.admin_spieler_export(uuid) to authenticated, service_role;

-- provjera:  select * from public.spieler_sperre;   select am, admin_email, aktion, ziel, daten from public.admin_protokoll order by id desc limit 5;
