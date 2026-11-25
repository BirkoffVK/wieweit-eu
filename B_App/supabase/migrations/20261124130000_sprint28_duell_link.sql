-- Sprint 28 (E3, odluka Kresimira 24. 11. 2026): „Freund herausfordern“ – izazov poveznicom (…/?duell=KOD).
-- Izazivač odmah igra svih 5 rundi (kao otvoreni duel); poveznicu šalje prijatelju (WhatsApp …). Tko otvori poveznicu,
-- preuzima duel kao spieler_b – i gost. Takav duel ne ide slučajnim tražiteljima (duell_suchen preskače link_code).

alter table public.duelle add column if not exists link_code text;
create unique index if not exists duelle_link_code on public.duelle (link_code) where link_code is not null;

-- izazivač: novi duel s poveznicom (najviše 3 otvorena istodobno)
create or replace function public.duell_link_erstellen()
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_id uuid;
  v_code text;
begin
  perform public.duell_ablauf();
  perform public.duell_suche_beenden();
  if (select count(*) from public.duelle where spieler_a = v_uid and status = 'offen' and spieler_b is null and link_code is not null) >= 3 then
    raise exception 'Du hast schon 3 offene Herausforderungen per Link – warte, bis jemand einsteigt.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  loop
    select string_agg(substr('ABCDEFGHJKMNPQRSTUVWXYZ23456789', 1 + floor(random() * 31)::int, 1), '') into v_code
      from generate_series(1, 8);
    exit when not exists (select 1 from public.duelle where link_code = v_code);
  end loop;
  insert into public.duelle (art, spieler_a, status, am_zug, frist, link_code)
  values ('offen', v_uid, 'offen', v_uid, now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int), v_code)
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return jsonb_build_object('duell', v_id, 'code', v_code);
end;
$$;
revoke all on function public.duell_link_erstellen() from public, anon;
grant execute on function public.duell_link_erstellen() to authenticated;

-- izazivač: kod poveznice svog duela (za gumb „Link teilen“)
create or replace function public.duell_link_code(p_duell uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select link_code from public.duelle where id = p_duell and spieler_a = public.duell_uid() and spieler_b is null and status = 'offen'
$$;
revoke all on function public.duell_link_code(uuid) from public, anon;
grant execute on function public.duell_link_code(uuid) to authenticated;

-- prijatelj: otvara poveznicu → preuzima duel
create or replace function public.duell_link_annehmen(p_code text)
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where link_code = upper(trim(p_code)) for update;
  if d.id is null then
    raise exception 'Diese Herausforderung gibt es nicht (mehr).' using errcode = 'P0001';
  end if;
  if d.spieler_a = v_uid then
    return d.id;                                   -- vlastita poveznica: samo otvori duel
  end if;
  if d.spieler_b = v_uid then
    return d.id;                                   -- već preuzeto (ponovno otvaranje poveznice)
  end if;
  if d.spieler_b is not null or d.status <> 'offen' then
    raise exception 'Diese Herausforderung hat schon jemand angenommen oder sie ist abgelaufen.' using errcode = 'P0001';
  end if;
  if d.am_zug is not null then
    raise exception 'Dein Gegner spielt noch seine Fragen – versuch es gleich noch einmal.' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, d.spieler_a) then
    raise exception 'Mit diesem Fahrgast ist kein Duell möglich.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle y
              where y.status in ('angefragt', 'angebot', 'laeuft')
                and least(y.spieler_a, y.spieler_b) = least(v_uid, d.spieler_a)
                and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, d.spieler_a)) then
    raise exception 'Mit diesem Fahrgast läuft schon ein Duell.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  update public.duelle set spieler_b = v_uid, status = 'laeuft', am_zug = v_uid,
         frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
   where id = d.id;
  return d.id;
end;
$$;
revoke all on function public.duell_link_annehmen(text) from public, anon;
grant execute on function public.duell_link_annehmen(text) to authenticated;

-- slučajno traženje: kao 20261123100000_sprint19b_duell.sql, jedina razlika – preskače dueli s poveznicom
create or replace function public.duell_suchen()
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  s public.duell_suche;
  d public.duelle;
  v_rating integer;
  v_partner uuid;
  v_id uuid;
begin
  perform public.duell_ablauf();
  insert into public.duell_suche (user_id) values (v_uid)
    on conflict (user_id) do update set zuletzt_da = now();
  select * into s from public.duell_suche where user_id = v_uid for update;

  -- već postoji par?
  if s.angebot is not null then
    select * into d from public.duelle where id = s.angebot;
    if d.status = 'laeuft' then
      -- protivnik je potvrdio zadnji: duel je krenuo
      delete from public.duell_suche where user_id = v_uid;
      return jsonb_build_object('status', 'start', 'duell', d.id);
    elsif d.status = 'angebot' then
      return jsonb_build_object('status', 'gefunden', 'duell', d.id,
        'gegner', jsonb_build_object('name', public.anzeige_name(public.duell_gegner(d, v_uid)),
                                     'rating', coalesce((select rating from public.duell_wertung where user_id = public.duell_gegner(d, v_uid)), (k->>'elo_start')::int)),
        'bis', d.angebot_bis,
        'ich_bestaetigt', case when d.spieler_a = v_uid then d.bestaetigt_a else d.bestaetigt_b end);
    end if;
    update public.duell_suche set angebot = null where user_id = v_uid;   -- par otpao (odbijen / istekao)
  end if;

  perform public.duell_grenze_pruefen(v_uid);

  -- otvoreni duel nekog drugog (1. runda već odigrana)
  select * into d from public.duelle x
   where x.status = 'offen' and x.spieler_b is null and x.am_zug is null and x.frist > now()
     and x.link_code is null   -- Sprint 28: izazov poveznicom ne ide slučajnom tražitelju
     and x.spieler_a is not null and x.spieler_a <> v_uid and not public.duell_blockiert(v_uid, x.spieler_a)
     and not exists (select 1 from public.duelle y
                      where y.status in ('angefragt', 'angebot', 'laeuft')
                        and least(y.spieler_a, y.spieler_b) = least(v_uid, x.spieler_a)
                        and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, x.spieler_a))
   order by x.erstellt
   limit 1 for update skip locked;
  if d.id is not null then
    update public.duelle set spieler_b = v_uid, status = 'laeuft', am_zug = v_uid,
           frist = now() + make_interval(hours => (k->>'frist_h')::int)
     where id = d.id;
    delete from public.duell_suche where user_id = v_uid;
    return jsonb_build_object('status', 'start', 'duell', d.id);
  end if;

  -- drugi online tražitelj, najbliži po rangu
  v_rating := coalesce((select rating from public.duell_wertung where user_id = v_uid), (k->>'elo_start')::int);
  select x.user_id into v_partner from public.duell_suche x
   where x.user_id <> v_uid and x.angebot is null
     and x.zuletzt_da > now() - make_interval(secs => (k->>'online_s')::int)
     and not public.duell_blockiert(v_uid, x.user_id)
     and public.duell_aktive(x.user_id) < (public.duell_grenzen(x.user_id)->>'gleichzeitig')::int
     and not exists (select 1 from public.duelle y
                      where y.status in ('angefragt', 'angebot', 'laeuft')
                        and least(y.spieler_a, y.spieler_b) = least(v_uid, x.user_id)
                        and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, x.user_id))
   order by abs(coalesce((select w.rating from public.duell_wertung w where w.user_id = x.user_id), (k->>'elo_start')::int) - v_rating),
            x.seit
   limit 1 for update skip locked;
  if v_partner is not null then
    insert into public.duelle (art, spieler_a, spieler_b, status, angebot_bis)
    values ('zufall', v_partner, v_uid, 'angebot', now() + make_interval(secs => (k->>'bestaetigen_s')::int))
    returning id into v_id;
    update public.duell_suche set angebot = v_id where user_id in (v_uid, v_partner);
    return public.duell_suchen();
  end if;

  return jsonb_build_object('status', 'warten',
    'sekunden', floor(extract(epoch from (now() - s.seit)))::int,
    'offen_moeglich', now() - s.seit >= make_interval(secs => (k->>'warten_s')::int));
end;
$$;
revoke all on function public.duell_suchen() from public, anon;
grant execute on function public.duell_suchen() to authenticated;
