-- Sprint 105-06 (25. 12. 2026): prikazani uvjeti (verzija, jezik, vrijeme), pristanak na novu verziju, potvrda 16+ (račun i Family).
-- Smije se pokrenuti više puta. Postojeći podaci se ne mijenjaju. Vrijedi i za goste; pri brisanju profila zapis nestaje.
begin;

alter table public.recht_verzije add column if not exists pristanak boolean not null default false;
comment on column public.recht_verzije.pristanak is '105-06: nepovoljna promjena uvjeta – za igrača vrijedi samo ako pristane';

create table if not exists public.recht_bestaetigung (
  user_id uuid not null references public.profiles(id) on delete cascade,
  art     text not null check (art in ('gezeigt', 'zustimmung', 'ablehnung', 'ab16_konto', 'ab16_familie')),
  verzija int  not null default 0,          -- verzija uvjeta (stranica terms); 0 uz potvrdu dobi
  jezik   text,                             -- jezik na kojem je tekst prikazan
  am      timestamptz not null default now(),
  primary key (user_id, art, verzija)
);
create index if not exists recht_bestaetigung_verzija on public.recht_bestaetigung (verzija) where verzija > 0;
alter table public.recht_bestaetigung enable row level security;   -- bez pravila: samo preko funkcija
revoke all on table public.recht_bestaetigung from public, anon, authenticated;

-- određena objavljena verzija (i buduća i stara): jezik igrača → osnovni jezik → engleski
create or replace function public.recht_seite_verzija(p_stranica text, p_verzija int, p_sprache text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  with recursive lanac (code, red) as (
    select p_sprache, 0
    union all
    select s.basis, l.red + 1 from lanac l join public.ui_sprachen s on s.code = l.code where s.basis is not null and l.red < 4
  ), kandidati as (
    select code, red from lanac union all select 'en-GB', 99
  )
  select jsonb_build_object(
           'verzija', t.verzija, 'vrijedi_od', rv.vrijedi_od, 'sprache', t.jezik, 'tekst', t.tekst, 'ersatz', k.red = 99,
           'sprachen', (select jsonb_agg(a.jezik order by a.jezik) from public.recht_texte a where a.stranica = t.stranica and a.verzija = t.verzija))
    from public.recht_verzije rv
    join public.recht_texte t on t.stranica = rv.stranica and t.verzija = rv.verzija
    join kandidati k on k.code = t.jezik
   where rv.stranica = p_stranica and rv.verzija = p_verzija and rv.objavljeno_am is not null
   order by k.red
   limit 1;
$$;
revoke all on function public.recht_seite_verzija(text, int, text) from public;
grant execute on function public.recht_seite_verzija(text, int, text) to anon, authenticated, service_role;

-- što igraču treba pokazati (najviše jedno): važeći uvjeti koje još nije vidio, ili nova verzija (i buduća) nakon one koju poznaje
create or replace function public.recht_hinweis()
returns jsonb
language sql stable security definer set search_path = '' as $$
  with ja as (select (select auth.uid()) as id),
       aktuell as (select coalesce((public.recht_aktuell() -> 'terms' ->> 'verzija')::int, 0) as nr),
       moje as (select b.verzija, b.art from public.recht_bestaetigung b, ja where b.user_id = ja.id and b.verzija > 0)
  select jsonb_build_object('verzija', v.verzija, 'vrijedi_od', v.vrijedi_od, 'pristanak', v.pristanak and x.ranije, 'aenderung', x.ranije)
    from public.recht_verzije v, aktuell a, ja,
         lateral (select exists (select 1 from moje m where m.verzija < v.verzija) as ranije) x
   where ja.id is not null and v.stranica = 'terms' and v.objavljeno_am is not null and a.nr > 0
     and (v.verzija = a.nr or (v.verzija > a.nr and x.ranije))
     and not exists (select 1 from moje m where m.verzija = v.verzija and (not (v.pristanak and x.ranije) or m.art in ('zustimmung', 'ablehnung')))
   order by v.verzija
   limit 1;
$$;

-- zapis igrača; bez verzije = uvjeti koji sada vrijede (prvi ekran). Dok ništa nije objavljeno, nema se što zapisati
create or replace function public.recht_merken(p_art text, p_verzija int default null, p_sprache text default null)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid := (select auth.uid());
  v_nr int;
  v_jezik text;
begin
  if v_uid is null or not exists (select 1 from public.profiles p where p.id = v_uid) then return; end if;
  if p_art = 'ab16_konto' then
    insert into public.recht_bestaetigung (user_id, art) values (v_uid, 'ab16_konto') on conflict (user_id, art, verzija) do update set am = now();
    return;
  end if;
  if p_art is null or p_art not in ('gezeigt', 'zustimmung', 'ablehnung') then return; end if;
  v_nr := coalesce(p_verzija, (public.recht_aktuell() -> 'terms' ->> 'verzija')::int);
  v_jezik := public.recht_seite_verzija('terms', v_nr, p_sprache) ->> 'sprache';
  if v_jezik is null then return; end if;   -- nije objavljeno
  if p_art <> 'gezeigt' then
    if not exists (select 1 from public.recht_verzije v where v.stranica = 'terms' and v.verzija = v_nr and v.pristanak) then return; end if;
    delete from public.recht_bestaetigung b where b.user_id = v_uid and b.verzija = v_nr and b.art in ('zustimmung', 'ablehnung') and b.art <> p_art;
  end if;
  insert into public.recht_bestaetigung (user_id, art, verzija, jezik) values (v_uid, p_art, v_nr, v_jezik) on conflict (user_id, art, verzija) do nothing;
end;
$$;

-- gost se prijavi na postojeći račun: račun zadržava svoje, dobiva ono što nema
create or replace function public.recht_merge(p_alt uuid, p_neu uuid)
returns void
language sql security definer set search_path = '' as $$
  insert into public.recht_bestaetigung (user_id, art, verzija, jezik, am)
    select p_neu, b.art, b.verzija, b.jezik, b.am from public.recht_bestaetigung b
     where b.user_id = p_alt and not (b.art in ('zustimmung', 'ablehnung') and exists (
             select 1 from public.recht_bestaetigung x where x.user_id = p_neu and x.verzija = b.verzija and x.art in ('zustimmung', 'ablehnung')))
    on conflict do nothing;
  delete from public.recht_bestaetigung where user_id = p_alt;
$$;

revoke all on function public.recht_hinweis(), public.recht_merken(text, int, text), public.recht_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.recht_hinweis(), public.recht_merken(text, int, text) to authenticated;

-- ---------- spajanje računa i izvoz podataka ----------
CREATE OR REPLACE FUNCTION public.ligen_merge(p_alt uuid, p_neu uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
begin
  update public.ligen set besitzer = p_neu where besitzer = p_alt;
  update public.liga_mitglieder m set user_id = p_neu
  where m.user_id = p_alt
    and not exists (select 1 from public.liga_mitglieder x where x.liga_id = m.liga_id and x.user_id = p_neu);
  get diagnostics n = row_count;
  update public.liga_mitglieder set rolle = 'mitglied' where user_id = p_alt;
  delete from public.liga_mitglieder where user_id = p_alt;
  update public.liga_mitglieder x set rolle = 'besitzer'
  where x.user_id = p_neu and exists (select 1 from public.ligen l where l.id = x.liga_id and l.besitzer = p_neu);
  insert into public.blockiert (user_id, blockiert, erstellt)
    select p_neu, b.blockiert, b.erstellt from public.blockiert b where b.user_id = p_alt and b.blockiert <> p_neu
    on conflict do nothing;
  insert into public.blockiert (user_id, blockiert, erstellt)
    select b.user_id, p_neu, b.erstellt from public.blockiert b where b.blockiert = p_alt and b.user_id <> p_neu
    on conflict do nothing;
  delete from public.blockiert where user_id = p_alt or blockiert = p_alt;
  perform public.lern_merge(p_alt, p_neu);   -- 105-04: napredak u Učenju
  perform public.recht_merge(p_alt, p_neu);   -- 105-06: prikazani uvjeti, pristanak, 16+
  -- 105-03: favoriti (srce uz vožnju) idu na račun
  insert into public.fahrt_favoriten (user_id, spiel, d, created_at)
    select p_neu, f.spiel, f.d, f.created_at from public.fahrt_favoriten f where f.user_id = p_alt
    on conflict do nothing;
  delete from public.fahrt_favoriten where user_id = p_alt;
  perform public.duell_merge(p_alt, p_neu);
  perform public.gruppe_merge(p_alt, p_neu);   -- Sprint 37-05
  return n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.spieler_daten(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_abos text[] := array(select distinct e.external_subscription_id from public.entitlements e where e.user_id = p_user and e.external_subscription_id is not null);
  -- izjave bez prijave nose samo e-poštu: vrijedi jedino potvrđena adresa računa
  v_email text := (select lower(u.email) from auth.users u where u.id = p_user and u.email_confirmed_at is not null);
begin
  return jsonb_build_object(
    'erstellt', now(),
    'konto', (select jsonb_build_object('id', u.id, 'email', u.email, 'anonym', u.is_anonymous, 'erstellt', u.created_at, 'letzte_anmeldung', u.last_sign_in_at) from auth.users u where u.id = p_user),
    'anmeldung_ueber', coalesce((select jsonb_agg(jsonb_build_object('anbieter', i.provider, 'daten', i.identity_data, 'seit', i.created_at, 'zuletzt', i.last_sign_in_at) order by i.created_at) from auth.identities i where i.user_id = p_user), '[]'::jsonb),
    'sitzungen', coalesce((select jsonb_agg(jsonb_build_object('seit', s.created_at, 'zuletzt', coalesce(s.refreshed_at::timestamptz, s.updated_at), 'browser', s.user_agent, 'ip', s.ip::text) order by s.created_at) from auth.sessions s where s.user_id = p_user), '[]'::jsonb),
    'profil', (select to_jsonb(p) from public.profiles p where p.id = p_user),
    'fahrten', coalesce((select jsonb_agg(to_jsonb(j) - 'owner_id' - 'hin_request_id' - 'rueck_request_id' || jsonb_build_object('datum', o.game_date) order by j.hin_completed_at) from public.journeys j left join public.daily_offers o on o.id = j.daily_offer_id where j.owner_id = p_user), '[]'::jsonb),
    'antworten', coalesce((select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position) from public.journey_answers a join public.journeys j on j.id = a.journey_id where j.owner_id = p_user), '[]'::jsonb),
    'vorgeschlagene_antworten', coalesce((select jsonb_agg(jsonb_build_object('text', e.raw_text, 'am', coalesce(e.entered_at, e.created_at), 'fahrt', e.journey_id, 'frage', r.question_id, 'status', r.status, 'antwort', r.canonical) order by e.id) from public.answer_entries e join public.journeys j on j.id = e.journey_id left join public.answer_reviews r on r.id = e.review_id where j.owner_id = p_user), '[]'::jsonb),
    'ereignisse', coalesce((select jsonb_agg(to_jsonb(e) - 'owner_id' order by e.created_at) from public.journey_events e where e.owner_id = p_user), '[]'::jsonb),
    'favoriten', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.created_at) from public.fahrt_favoriten x where x.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'freundesligen', coalesce((select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id where m.user_id = p_user), '[]'::jsonb),
    'einladungen', coalesce((select jsonb_agg(jsonb_build_object('art', i.art, 'code', i.code, 'liga', (select l.name from public.ligen l where l.id = i.liga_id), 'erstellt', i.created_at, 'genutzt', i.genutzt, 'aktiv', i.aktiv) order by i.created_at) from public.einladungen i where i.erstellt_von = p_user), '[]'::jsonb),
    'liga_einladungen', coalesce((select jsonb_agg(jsonb_build_object('richtung', case when i.von = p_user then 'gesendet' else 'erhalten' end, 'spieler', public.anzeige_name(case when i.von = p_user then i.an else i.von end), 'liga', (select l.name from public.ligen l where l.id = i.liga_id), 'status', i.status, 'erstellt', i.erstellt) order by i.erstellt) from public.liga_direkt_einladungen i where i.von = p_user or i.an = p_user), '[]'::jsonb),
    'blockiert', coalesce((select jsonb_agg(jsonb_build_object('name', public.anzeige_name(b.blockiert), 'seit', b.erstellt) order by b.erstellt) from public.blockiert b where b.user_id = p_user), '[]'::jsonb),
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gegner', public.anzeige_name(case when d.spieler_a = p_user then d.spieler_b else d.spieler_a end),
               'variante', d.variante, 'art', d.art, 'status', d.status, 'erstellt', d.erstellt, 'beendet', d.beendet,
               'punkte_ich', case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
               'punkte_gegner', case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
               'wertung_vorher', case when d.spieler_a = p_user then d.elo_a_vorher else d.elo_b_vorher end,
               'wertung_nachher', case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end,
               'antworten', (select coalesce(jsonb_agg(to_jsonb(x) - 'user_id' - 'duell_id' order by x.runde, x.pos), '[]'::jsonb)
                               from public.duell_antworten x where x.duell_id = d.id and x.user_id = p_user),
               'weiche', (select to_jsonb(w) - 'user_id' - 'duell_id' from public.weiche_spiel w where w.duell_id = d.id and w.user_id = p_user),
               'weiche_antworten', (select coalesce(jsonb_agg(to_jsonb(x) - 'user_id' - 'duell_id' order by x.pos), '[]'::jsonb)
                                      from public.weiche_antworten x where x.duell_id = d.id and x.user_id = p_user)
             ) order by d.erstellt)
      from public.duelle d where d.spieler_a = p_user or d.spieler_b = p_user), '[]'::jsonb),
    'duell_wertung', (select to_jsonb(w) - 'user_id' from public.duell_wertung w where w.user_id = p_user),
    'weiche_wertung', (select to_jsonb(w) - 'user_id' from public.weiche_wertung w where w.user_id = p_user),
    'duell_fragen_gesehen', coalesce((select jsonb_agg(jsonb_build_object('frage', x.frage_id, 'am', x.am) order by x.am) from public.duell_gesehen x where x.user_id = p_user), '[]'::jsonb),
    'gruppen_duelle', coalesce((select jsonb_agg(jsonb_build_object('liga', (select l.name from public.ligen l where l.id = g.liga_id), 'herausforderer', public.anzeige_name(g.herausforderer), 'erstellt', g.erstellt, 'beendet', g.beendet, 'ich', to_jsonb(t) - 'user_id' - 'gruppe_id',
             'antworten', (select coalesce(jsonb_agg(to_jsonb(a) - 'user_id' - 'gruppe_id' order by a.pos), '[]'::jsonb) from public.gruppen_antworten a where a.gruppe_id = t.gruppe_id and a.user_id = p_user)) order by g.erstellt) from public.gruppen_teilnehmer t join public.gruppen_duelle g on g.id = t.gruppe_id where t.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'bahnpunkte', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.punkte_buchungen x where x.user_id = p_user), '[]'::jsonb),
    'bahnpunkte_monat', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.monat) from public.punkte_monat x where x.user_id = p_user), '[]'::jsonb),
    'tausch', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.bahnpunkte_tausch x where x.user_id = p_user), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.erfolg_stufen_erreicht x where x.user_id = p_user), '[]'::jsonb),
    'erfolge_alt', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.erfolge_erreicht x where x.user_id = p_user), '[]'::jsonb),
    'statistik', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.spiel) from public.spieler_wissen x where x.user_id = p_user), '[]'::jsonb),
    'fortschritt', coalesce((select jsonb_agg(jsonb_build_object('spiel', x.spiel, 'werte', x.werte, 'aktualisiert', x.aktualisiert) order by x.spiel) from public.fortschritt_stand x where x.user_id = p_user), '[]'::jsonb),
    'fahrscheine', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.erstellt) from public.fahrscheine x where x.user_id = p_user), '[]'::jsonb),
    'fahrschein_buchungen', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.fahrschein_buchungen x where x.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'lernen', coalesce((select jsonb_agg(jsonb_build_object('sprache', x.sprache, 'stand', x.stand, 'geraete', x.geraete, 'aktualisiert', x.aktualisiert) order by x.sprache) from public.lern_fortschritt x where x.user_id = p_user), '[]'::jsonb),
    'bedingungen_und_alter', coalesce((select jsonb_agg(jsonb_build_object('art', x.art, 'version', nullif(x.verzija, 0), 'sprache', x.jezik, 'am', x.am) order by x.am) from public.recht_bestaetigung x where x.user_id = p_user), '[]'::jsonb),
    'spieltage', coalesce((select jsonb_agg(jsonb_build_object('datum', x.datum, 'spiel', x.spiel) order by x.datum) from public.aktiv_tag x where x.user_id = p_user), '[]'::jsonb),
    'spiel_begonnen', coalesce((select jsonb_agg(jsonb_build_object('datum', x.datum, 'spiel', x.spiel) order by x.datum) from public.aktiv_erst x where x.user_id = p_user), '[]'::jsonb),
    'erster_start_am_tag', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.datum) from public.partner_start x where x.user_id = p_user), '[]'::jsonb),
    'sponsoren_gezaehlt', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.erst) from public.partner_spieler x where x.user_id = p_user), '[]'::jsonb),
    'familie', public.familie_info(p_user),
    'rechte', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.created_at) from public.entitlements x where x.user_id = p_user), '[]'::jsonb),
    'zahlungen', coalesce((select jsonb_agg(to_jsonb(z) order by z.am) from public.paddle_zahlungen z where z.subscription_id = any (v_abos)), '[]'::jsonb),
    'zahlungen_erstattet', coalesce((select jsonb_agg(to_jsonb(z) order by z.am) from public.paddle_anpassungen z where z.subscription_id = any (v_abos)), '[]'::jsonb),
    'erstattungen', coalesce((select jsonb_agg(to_jsonb(r) - 'erledigt_von' - 'notiz' order by r.am) from public.erstattungen r where r.paddle_abo = any (v_abos)), '[]'::jsonb),
    'kuendigung_widerruf', coalesce((select jsonb_agg(to_jsonb(v) - 'erledigt_von' - 'notiz' - 'abos' order by v.am) from public.vertrag_erklaerungen v where v.paddle_abo = any (v_abos) or lower(v.email) = v_email), '[]'::jsonb),
    'sperre', (select jsonb_build_object('stufe', s.stufe, 'grund', s.grund, 'seit', s.seit, 'bis', s.bis) from public.spieler_sperre s where s.user_id = p_user),
    'massnahmen', coalesce((select jsonb_agg(jsonb_build_object('am', a.am, 'aktion', a.aktion) order by a.am) from public.admin_protokoll a where a.ziel_user = p_user), '[]'::jsonb));
end;
$function$;

-- ---------- Family ----------
drop function if exists public.familie_beitreten(text);
CREATE OR REPLACE FUNCTION public.familie_beitreten(p_kod text, p_ab16 boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_f public.familien;
begin
  if v_uid is null or not exists (select 1 from auth.users u where u.id = v_uid and not u.is_anonymous and u.email is not null) then
    raise exception 'familie:konto';
  end if;
  select * into v_f from public.familien where kod = upper(btrim(p_kod)) for update;
  if v_f.id is null then raise exception 'familie:kod'; end if;
  if exists (select 1 from public.familie_clanovi where familie = v_f.id and user_id = v_uid) then return public.familie_info(v_uid); end if;
  if exists (select 1 from public.familie_clanovi where user_id = v_uid) then raise exception 'familie:schon'; end if;
  if not public.familie_aktivna(v_f.id) then raise exception 'familie:nicht_aktiv'; end if;
  if (select count(*) from public.familie_clanovi where familie = v_f.id) >= 4 then raise exception 'familie:voll'; end if;
  if p_ab16 is not true then raise exception 'familie:alter'; end if;   -- 105-06: potvrda 16+ i pri pozivu u Family
  insert into public.recht_bestaetigung (user_id, art) values (v_uid, 'ab16_familie') on conflict (user_id, art, verzija) do update set am = now();
  insert into public.familie_clanovi (familie, user_id) values (v_f.id, v_uid);
  return public.familie_info(v_uid);
end;
$function$;
revoke all on function public.familie_beitreten(text, boolean) from public, anon, authenticated;
grant execute on function public.familie_beitreten(text, boolean) to authenticated;

-- ---------- admin ----------
create or replace function public.admin_recht_liste()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'aktuell', public.recht_aktuell(),
    'verzije', coalesce((
      select jsonb_agg(jsonb_build_object(
               'stranica', v.stranica, 'verzija', v.verzija, 'vrijedi_od', v.vrijedi_od, 'objavljeno_am', v.objavljeno_am, 'pristanak', v.pristanak,
               'odziv', case when v.stranica = 'terms' and v.objavljeno_am is not null then (
                 select jsonb_build_object('gezeigt', count(distinct b.user_id),
                          'zustimmung', count(*) filter (where b.art = 'zustimmung'), 'ablehnung', count(*) filter (where b.art = 'ablehnung'))
                   from public.recht_bestaetigung b where b.verzija = v.verzija and b.art in ('gezeigt', 'zustimmung', 'ablehnung')) end,
               'jezici', (select coalesce(jsonb_agg(t.jezik order by t.jezik), '[]'::jsonb) from public.recht_texte t
                           where t.stranica = v.stranica and t.verzija = v.verzija))
             order by v.stranica, v.verzija desc)
        from public.recht_verzije v), '[]'::jsonb));
end;
$$;

drop function if exists public.admin_recht_objavi(text, int, date);
create or replace function public.admin_recht_objavi(p_stranica text, p_verzija int, p_vrijedi_od date, p_pristanak boolean default false)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  t record;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  perform pg_advisory_xact_lock(hashtext('recht:' || p_stranica));
  if not exists (select 1 from public.recht_verzije where stranica = p_stranica and verzija = p_verzija and objavljeno_am is null) then
    raise exception 'admin:unbekannt';
  end if;
  if p_vrijedi_od is null or p_vrijedi_od < (now() at time zone 'Europe/Berlin')::date
     or p_vrijedi_od < (select max(vrijedi_od) from public.recht_verzije where stranica = p_stranica and objavljeno_am is not null) then
    raise exception 'admin:recht_datum';
  end if;
  -- 105-06: uvjeti (12) – nova verzija najmanje 30 dana unaprijed; prva verzija smije vrijediti odmah
  if p_stranica = 'terms' and public.recht_aktuell() ? 'terms' and p_vrijedi_od < (now() at time zone 'Europe/Berlin')::date + 30 then
    raise exception 'admin:recht_30';
  end if;
  if not exists (select 1 from public.recht_texte where stranica = p_stranica and verzija = p_verzija and jezik = 'en-GB') then
    raise exception 'admin:recht_engleski';
  end if;
  for t in select tekst from public.recht_texte where stranica = p_stranica and verzija = p_verzija loop
    perform public.recht_provjera(p_stranica, t.tekst);
  end loop;
  update public.recht_verzije set vrijedi_od = p_vrijedi_od, objavljeno_am = now(),
         pristanak = p_stranica = 'terms' and public.recht_aktuell() ? 'terms' and coalesce(p_pristanak, false)
   where stranica = p_stranica and verzija = p_verzija;
  perform public.admin_protokoll_schreiben('recht_objava', null, p_stranica || ' ' || p_verzija, jsonb_build_object('notiz', p_vrijedi_od));
end;
$$;
revoke all on function public.admin_recht_objavi(text, int, date, boolean) from public, anon, authenticated;
grant execute on function public.admin_recht_objavi(text, int, date, boolean) to authenticated;

create or replace function public.admin_recht_povuci(p_stranica text, p_verzija int)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v public.recht_verzije;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  perform pg_advisory_xact_lock(hashtext('recht:' || p_stranica));
  select * into v from public.recht_verzije where stranica = p_stranica and verzija = p_verzija;
  if not found then raise exception 'admin:unbekannt'; end if;
  if v.objavljeno_am is null then
    delete from public.recht_verzije where stranica = p_stranica and verzija = p_verzija and objavljeno_am is null;
  elsif v.vrijedi_od > (now() at time zone 'Europe/Berlin')::date then
    if exists (select 1 from public.recht_verzije where stranica = p_stranica and objavljeno_am is null) then raise exception 'admin:recht_nacrt'; end if;
    update public.recht_verzije set objavljeno_am = null, vrijedi_od = null, pristanak = false where stranica = p_stranica and verzija = p_verzija;
    -- tekst se smije mijenjati, pa se nova objava svima ponovno pokaže
    if p_stranica = 'terms' then delete from public.recht_bestaetigung where verzija = p_verzija and art in ('gezeigt', 'zustimmung', 'ablehnung'); end if;
  else
    raise exception 'admin:recht_objavljeno';
  end if;
  perform public.admin_protokoll_schreiben('recht_povuceno', null, p_stranica || ' ' || p_verzija, '{}'::jsonb);
end;
$$;
commit;
