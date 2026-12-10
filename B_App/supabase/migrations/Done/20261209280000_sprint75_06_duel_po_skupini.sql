-- Sprint 75-06a/b/c (9. 12. 2026, Kresimir: „duel između igrača različitih skupina nije moguć; pitanja bira skupina onoga tko pokreće duel;
-- pridružiti se mogu samo igrači iste skupine; odobrenje duel-pitanja po istom principu kao Vožnja“).
-- profiles.zielgruppe = prepoznata skupina igrača (igra je upisuje pri učitavanju: zielgruppe_merken); duelle / gruppen_duelle.zielgruppe =
-- skupina pokretača (okidač za sve putove nastanka); drugi igrač druge skupine → greška duell:andere_gruppe. Izbor pitanja samo iz skupine
-- duela (ed_01 bez skupine = glavna skupina igre). anzeige_sprache = jezik skupine igrača. Izdanja duela po skupini: duell_izdanje_status
-- (gotovo = pitanja aktivna; u pripremi / arhiva = neaktivna).
begin;

alter table public.profiles add column if not exists zielgruppe text references public.zielgruppen (id) on update cascade;
alter table public.duelle add column if not exists zielgruppe text references public.zielgruppen (id) on update cascade;
alter table public.gruppen_duelle add column if not exists zielgruppe text references public.zielgruppen (id) on update cascade;

-- glavna skupina igre (de-DE) – za igrače bez upisane skupine i za duel ed_01 (pitanja bez skupine)
create or replace function public.haupt_zielgruppe()
returns text language sql stable security definer set search_path = '' as $$
  select s.zielgruppe from public.spiele s where s.id = public.standard_spiel();
$$;

create or replace function public.spieler_zielgruppe(p_user uuid)
returns text language sql stable security definer set search_path = '' as $$
  select coalesce((select p.zielgruppe from public.profiles p where p.id = p_user), public.haupt_zielgruppe());
$$;

-- igra upisuje prepoznatu skupinu (izbor „jezik pitanja“ ili uređaj) – samo vlastiti profil
create or replace function public.zielgruppe_merken(p_zielgruppe text)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if (select auth.uid()) is null or not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then return; end if;
  update public.profiles set zielgruppe = p_zielgruppe where id = (select auth.uid()) and zielgruppe is distinct from p_zielgruppe;
end;
$$;
revoke all on function public.zielgruppe_merken(text) from public, anon;
grant execute on function public.zielgruppe_merken(text) to authenticated;

-- pitanje pripada skupini duela (pitanje bez skupine = ed_01 = glavna skupina igre)
create or replace function public.duell_frage_passt(p_frage_zg text, p_duell_zg text)
returns boolean language sql stable security definer set search_path = '' as $$
  select coalesce(p_frage_zg, public.haupt_zielgruppe()) = coalesce(p_duell_zg, public.haupt_zielgruppe());
$$;

-- jezik sadržaja igrača: jezik njegove skupine (prije: jezik pitanja ili sučelja)
create or replace function public.anzeige_sprache()
returns text language sql stable security definer set search_path = '' as $$
  select left(coalesce((select z.sprache from public.profiles p join public.zielgruppen z on z.id = p.zielgruppe where p.id = (select auth.uid())),
                       (select p.inhalt_sprache from public.profiles p where p.id = (select auth.uid())),
                       public.ui_sprache_von((select auth.uid()))), 2);
$$;

-- duel: skupina pokretača; drugi igrač mora biti iste skupine (svi putovi: izazov, otvoreni, traženje, poveznica, liga, revanš)
create or replace function public.duell_zielgruppe_pruefen()
returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if tg_op = 'INSERT' and new.zielgruppe is null then
    new.zielgruppe := public.spieler_zielgruppe(coalesce(new.spieler_a, new.spieler_b));
  end if;
  if new.zielgruppe is not null and new.spieler_a is not null and new.spieler_b is not null
     and (tg_op = 'INSERT' or old.spieler_a is distinct from new.spieler_a or old.spieler_b is distinct from new.spieler_b)
     and (public.spieler_zielgruppe(new.spieler_a) <> new.zielgruppe or public.spieler_zielgruppe(new.spieler_b) <> new.zielgruppe) then
    raise exception 'duell:andere_gruppe' using errcode = 'P0001';
  end if;
  return new;
end;
$$;
drop trigger if exists duell_zielgruppe on public.duelle;
create trigger duell_zielgruppe before insert or update of spieler_a, spieler_b on public.duelle
  for each row execute function public.duell_zielgruppe_pruefen();

-- 75-06b: izdanja duela po skupini
create table if not exists public.duell_izdanje_status (
  edition    text not null,
  zielgruppe text not null references public.zielgruppen (id) on update cascade,
  status     text not null default 'in_arbeit' check (status in ('in_arbeit', 'fertig', 'archiv')),
  geaendert  timestamptz not null default now(),
  primary key (edition, zielgruppe)
);
alter table public.duell_izdanje_status enable row level security;
revoke all on public.duell_izdanje_status from public, anon, authenticated;
insert into public.duell_izdanje_status (edition, zielgruppe, status)
select 'ed_01', public.haupt_zielgruppe(), 'fertig' where public.haupt_zielgruppe() is not null
on conflict do nothing;
insert into public.duell_izdanje_status (edition, zielgruppe, status) values ('ed_02', 'hr-HR', 'in_arbeit') on conflict do nothing;

-- status izdanja duela: gotovo = sva pitanja s tekstom na jeziku skupine → aktivna; u pripremi / arhiva → neaktivna
create or replace function public.admin_duell_izdanje_status_setzen(p_zielgruppe text, p_edition text, p_status text)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  v_sp text := (select sprache from public.zielgruppen where id = p_zielgruppe);
  v_haupt text := public.haupt_zielgruppe();
  v_n int;
  v_ohne int;
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_status not in ('in_arbeit', 'fertig', 'archiv') then raise exception 'izdanje:status'; end if;
  select count(*), count(*) filter (where not exists (select 1 from public.duell_texte t where t.code = f.id and t.sprache = v_sp and coalesce(btrim(t.text), '') <> ''))
    into v_n, v_ohne
    from public.duell_fragen f
   where f.edition = p_edition and coalesce(f.zielgruppe, v_haupt) = p_zielgruppe;
  if v_n = 0 then raise exception 'izdanje:leer'; end if;
  if p_status = 'fertig' and v_ohne > 0 then raise exception 'izdanje:nicht_uebersetzt'; end if;
  select status into v_alt from public.duell_izdanje_status where edition = p_edition and zielgruppe = p_zielgruppe;
  insert into public.duell_izdanje_status as s (edition, zielgruppe, status, geaendert) values (p_edition, p_zielgruppe, p_status, now())
  on conflict (edition, zielgruppe) do update set status = excluded.status, geaendert = now();
  update public.duell_fragen f set aktiv = (p_status = 'fertig')
   where f.edition = p_edition and coalesce(f.zielgruppe, v_haupt) = p_zielgruppe and f.aktiv is distinct from (p_status = 'fertig');
  get diagnostics v_n = row_count;
  perform public.admin_protokoll_schreiben('duell_izdanje_status', null, p_zielgruppe || ' ' || p_edition,
          jsonb_build_object('alt', coalesce(v_alt, 'in_arbeit'), 'neu', p_status, 'promijenjeno', v_n));
  return jsonb_build_object('promijenjeno', v_n);
end;
$$;
revoke all on function public.admin_duell_izdanje_status_setzen(text, text, text) from public, anon;
grant execute on function public.admin_duell_izdanje_status_setzen(text, text, text) to authenticated;

CREATE OR REPLACE FUNCTION public.duell_frei(p_duell uuid, p_bereich text, p_stufe integer)
 RETURNS SETOF text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with d as (select * from public.duelle where id = p_duell),
       k as (select public.duell_konst() as c),
       schon as (select unnest(r.fragen) as id from public.duell_runden r where r.duell_id = p_duell and r.fragen is not null)
  select f.id
    from public.duell_fragen f, d, k
   where f.aktiv and coalesce(f.thema, f.bereich) = p_bereich   -- Sprint 30: tema = grupa Kataloga (01–24)
     and public.duell_frage_passt(f.zielgruppe, d.zielgruppe)      -- 75-06a: samo pitanja skupine duela
     and f.id not in (select id from schon)
     and (p_stufe >= 3 or f.gespielt < (k.c->>'stat_min')::int
          or (f.richtig_n::numeric / f.gespielt between (k.c->>'stat_zu_schwer')::numeric and (k.c->>'stat_zu_leicht')::numeric))
     and (p_stufe >= 2 or not exists (
           select 1 from public.duell_gesehen g
            where g.frage_id = f.id and g.user_id in (d.spieler_a, d.spieler_b)
              and g.am > now() - make_interval(days => (k.c->>'wiederholung_tage')::int)))
     and (p_stufe >= 3 or d.spieler_b is null or f.id not in (
           select unnest(r.fragen) from public.duell_runden r join public.duelle x on x.id = r.duell_id
            where r.fragen is not null and x.id <> d.id
              and least(x.spieler_a, x.spieler_b) = least(d.spieler_a, d.spieler_b)
              and greatest(x.spieler_a, x.spieler_b) = greatest(d.spieler_a, d.spieler_b)));
$function$;

CREATE OR REPLACE FUNCTION public.duell_runde_vorbereiten(p_duell uuid, p_nr integer)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_angebot text[] := '{}';
  v_schon_angeboten text[];
  v_schon_gewaehlt text[];
  v_ausschluss text[];
  v_b text;
  v_stufe integer;
  v_runde integer;
  v_zg text := (select zielgruppe from public.duelle where id = p_duell); -- 75-06a: skupina duela
begin
  if p_nr > 5 or exists (select 1 from public.duell_runden where duell_id = p_duell and nr = p_nr) then return; end if;
  -- Sprint 30 (I7, odluke Kresimira 23./24. 11. 2026): teme = grupe Kataloga; jednom ponuđena tema se u duelu više ne nudi.
  -- Ako za to nema dovoljno tema s pitanjima, vrijedi blaže pravilo: odigrana (izabrana) tema se ne nudi ponovno.
  select coalesce(array_agg(distinct x), '{}') into v_schon_angeboten from public.duell_runden r, unnest(r.angebot) x where r.duell_id = p_duell;
  select coalesce(array_agg(distinct r.bereich), '{}') into v_schon_gewaehlt from public.duell_runden r where r.duell_id = p_duell and r.bereich is not null;
  for v_runde in 1..2 loop
    v_ausschluss := case when v_runde = 1 then v_schon_angeboten else v_schon_gewaehlt end;
    v_angebot := '{}';
    for v_stufe in 1..3 loop
      for v_b in
        select t from (select distinct coalesce(f.thema, f.bereich) t from public.duell_fragen f
                        where f.aktiv and public.duell_frage_passt(f.zielgruppe, v_zg)) x
         where not t = any (v_angebot) and not t = any (v_ausschluss)
         order by random()
      loop
        exit when cardinality(v_angebot) >= 3;
        if (select count(*) from public.duell_frei(p_duell, v_b, v_stufe)) >= 3 then
          v_angebot := v_angebot || v_b;
        end if;
      end loop;
      exit when cardinality(v_angebot) >= 3;
    end loop;
    exit when cardinality(v_angebot) >= 3;
  end loop;
  if cardinality(v_angebot) = 0 then
    raise exception 'duell:zu_wenige_fragen' using errcode = 'P0001';
  end if;
  insert into public.duell_runden (duell_id, nr, angebot) values (p_duell, p_nr, v_angebot) on conflict do nothing;
end;
$function$;

CREATE OR REPLACE FUNCTION public.gruppe_angebot(p_liga uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_pro integer := greatest(public.fs_wert('gruppe_fragen'), 1);
  v_zg text := public.spieler_zielgruppe((select auth.uid())); -- 75-06a: skupina izazivača
begin
  if v_uid is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'angemeldet', public.ist_angemeldet(v_uid),
    'themen', coalesce((select jsonb_agg(t) from (
        select t from (select coalesce(f.thema, f.bereich) t, count(*) n from public.duell_fragen f where f.aktiv and public.duell_frage_passt(f.zielgruppe, v_zg) group by 1) x
         where n >= v_pro order by random() limit greatest(public.fs_wert('gruppe_angebot'), public.fs_wert('gruppe_themen'))) y), '[]'::jsonb),
    'anzahl_themen', greatest(public.fs_wert('gruppe_themen'), 1),
    'fragen_pro_thema', v_pro,
    'pro_karte', greatest(public.fs_wert('gruppe_pro_karte'), 1),
    'frist_h', public.fs_wert('gruppe_frist_h'),
    'gruppenfahrscheine', (select coalesce(sum(rest), 0) from public.fahrscheine
                            where user_id = v_uid and gruppe and rest > 0 and (gueltig_bis is null or gueltig_bis > now())),
    -- članovi koje smijem izazvati (bez mene i bez blokada u bilo kojem smjeru)
    'mitglieder', coalesce((select jsonb_agg(jsonb_build_object('user', m.user_id, 'name', public.anzeige_name(m.user_id)) order by public.anzeige_name(m.user_id))
                              from public.liga_mitglieder m
                             where m.liga_id = p_liga and m.user_id <> v_uid
                               and public.spieler_zielgruppe(m.user_id) = v_zg   -- 75-06a: samo članovi iste skupine
                               and not exists (select 1 from public.blockiert b
                                                where (b.user_id = v_uid and b.blockiert = m.user_id) or (b.user_id = m.user_id and b.blockiert = v_uid))), '[]'::jsonb));
end;
$function$;

CREATE OR REPLACE FUNCTION public.gruppe_erstellen(p_liga uuid, p_gegner uuid[], p_themen text[])
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_ids uuid[];
  v_n integer;
  v_k integer;
  v_id uuid;
  v_t text;
  v_f text[];
  v_fragen text[] := '{}';
  v_pro integer := greatest(public.fs_wert('gruppe_fragen'), 1);
  v_frist timestamptz := now() + make_interval(hours => greatest(public.fs_wert('gruppe_frist_h'), 1));
  k jsonb := public.duell_konst();
  v_zg text := public.spieler_zielgruppe((select auth.uid())); -- 75-06a: skupina izazivača
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then raise exception 'fs:konto' using errcode = 'P0001'; end if;
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  select coalesce(array_agg(distinct m.user_id), '{}') into v_ids
    from public.liga_mitglieder m
   where m.liga_id = p_liga and m.user_id = any (coalesce(p_gegner, '{}')) and m.user_id <> v_uid
     and public.spieler_zielgruppe(m.user_id) = v_zg   -- 75-06a: samo igrači iste skupine
     and not exists (select 1 from public.blockiert b
                      where (b.user_id = v_uid and b.blockiert = m.user_id) or (b.user_id = m.user_id and b.blockiert = v_uid));
  v_n := cardinality(v_ids);
  if v_n = 0 then raise exception 'gruppe:niemand' using errcode = 'P0001'; end if;
  if p_themen is null or cardinality(p_themen) <> greatest(public.fs_wert('gruppe_themen'), 1)
     or (select count(distinct x) from unnest(p_themen) x) <> cardinality(p_themen) then
    raise exception 'gruppe:themen' using errcode = 'P0001';
  end if;
  foreach v_t in array p_themen loop
    -- prvo pitanja koja izazivač nije vidio u zadnjih 60 dana, zatim nasumično
    select array_agg(id) into v_f from (
      select f.id from public.duell_fragen f
       where f.aktiv and coalesce(f.thema, f.bereich) = v_t and not (f.id = any (v_fragen))
         and public.duell_frage_passt(f.zielgruppe, v_zg)
       order by exists (select 1 from public.duell_gesehen g
                         where g.frage_id = f.id and g.user_id = v_uid
                           and g.am > now() - make_interval(days => (k->>'wiederholung_tage')::int)), random()
       limit v_pro) x;
    if coalesce(cardinality(v_f), 0) < v_pro then raise exception 'gruppe:fragen' using errcode = 'P0001'; end if;
    v_fragen := v_fragen || v_f;
  end loop;
  v_k := ceil(v_n::numeric / greatest(public.fs_wert('gruppe_pro_karte'), 1))::int;

  insert into public.gruppen_duelle (liga_id, herausforderer, themen, fragen, mischung, kosten, frist, zielgruppe)
  values (p_liga, v_uid, p_themen, v_fragen,
          (select jsonb_agg(m order by g.n) from (
             select n, (select jsonb_agg(i order by random()) from generate_series(0, 3) i where s.n is not null) m
               from generate_series(1, cardinality(v_fragen)) s(n)) g),
          v_k, v_frist, v_zg)
  returning id into v_id;
  perform public.fs_gruppe_abbuchen(v_uid, v_id, v_k);   -- premalo grupnih → greška, sve se poništava
  insert into public.gruppen_teilnehmer (gruppe_id, user_id, rolle, status, frist) values (v_id, v_uid, 'herausforderer', 'spielt', v_frist);
  insert into public.gruppen_teilnehmer (gruppe_id, user_id, rolle, status)
    select v_id, x, 'gast', 'wartet' from unnest(v_ids) x;
  return v_id;
end;
$function$;

CREATE OR REPLACE FUNCTION public.duell_suchen()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  s public.duell_suche;
  d public.duelle;
  v_rating integer;
  v_partner uuid;
  v_id uuid;
  v_zg text := public.spieler_zielgruppe(public.duell_uid()); -- 75-06a: samo igrači iste skupine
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
     and public.spieler_zielgruppe(x.spieler_a) = v_zg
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
     and public.spieler_zielgruppe(x.user_id) = v_zg
     and public.duell_aktive(x.user_id) < (public.duell_grenzen(x.user_id)->>'gleichzeitig')::int
     and not exists (select 1 from public.duelle y
                      where y.status in ('angefragt', 'angebot', 'laeuft')
                        and least(y.spieler_a, y.spieler_b) = least(v_uid, x.user_id)
                        and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, x.user_id))
   order by abs(coalesce((select w.rating from public.duell_wertung w where w.user_id = x.user_id), (k->>'elo_start')::int) - v_rating),
            x.seit
   limit 1 for update skip locked;
  if v_partner is not null then
    -- Sprint 30 (I3, odluka Kresimira 24. 11. 2026): tko je upravo dodirnuo „Duell starten“, ne potvrđuje ponovno;
    -- partner potvrđuje samo ako čeka dulje od 20 s (možda više nije tu) – inače duel kreće odmah, po rundama
    if (select now() - x.seit <= interval '20 seconds' from public.duell_suche x where x.user_id = v_partner) then
      insert into public.duelle (art, spieler_a, spieler_b, status, am_zug, modus, bestaetigt_a, bestaetigt_b, frist)
      values ('zufall', v_partner, v_uid, 'laeuft', v_partner, 'runden', true, true,
              now() + make_interval(hours => (k->>'frist_h')::int))
      returning id into v_id;
      perform public.duell_runde_vorbereiten(v_id, 1);
      update public.duell_suche set angebot = v_id where user_id = v_partner;   -- partnerov ekran pročita „start“
      delete from public.duell_suche where user_id = v_uid;
      return jsonb_build_object('status', 'start', 'duell', v_id);
    end if;
    insert into public.duelle (art, spieler_a, spieler_b, status, angebot_bis, bestaetigt_b)
    values ('zufall', v_partner, v_uid, 'angebot', now() + make_interval(secs => (k->>'bestaetigen_s')::int), true)
    returning id into v_id;
    update public.duell_suche set angebot = v_id where user_id in (v_uid, v_partner);
    return public.duell_suchen();
  end if;

  return jsonb_build_object('status', 'warten',
    'sekunden', floor(extract(epoch from (now() - s.seit)))::int,
    'offen_moeglich', now() - s.seit >= make_interval(secs => (k->>'warten_s')::int));
end;
$function$;

create or replace function public.admin_izdanja_pregled()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen()),
    -- 75-06b: duel po ciljnoj skupini (ed_01 bez skupine = glavna skupina igre); tekst na jeziku skupine
    d_q as (
      select coalesce(f.zielgruppe, public.haupt_zielgruppe()) as zg, f.edition, f.id, f.aktiv
        from public.duell_fragen f
    ),
    d_n as (
      select q.zg, q.edition, count(*)::int as fragen, (count(*) filter (where q.aktiv))::int as aktiv,
             (count(*) filter (where exists (select 1 from public.duell_texte t join public.zielgruppen z on z.id = q.zg
                                              where t.code = q.id and t.sprache = z.sprache and coalesce(btrim(t.text), '') <> '')))::int as mit_text
        from d_q q group by q.zg, q.edition
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv,
                 -- 75-06c: igra skupine – glavna skupina igre ili aktivna skupina (pitanja dana u aktivnim glavnim igrama)
                 'spiele', coalesce((select jsonb_agg(s.id order by s.id) from public.spiele s
                                      where s.zielgruppe = z.id or (z.aktiv and s.aktiv and s.art = 'haupt')), '[]'::jsonb),
                 'izdanja', coalesce((
                   select jsonb_agg(jsonb_build_object(
                            'edition', x.edition, 'status', coalesce(st.status, 'in_arbeit'), 'geaendert', st.geaendert,
                            'fragen', x.fragen, 'inaktiv', x.inaktiv, 'freigegeben', x.freigegeben,
                            'unvollstaendig', x.unvollstaendig, 'antworten_ohne_name', x.antworten_ohne_name,
                            'von', x.von, 'bis', x.bis) order by x.edition)
                     from zahlen x
                     left join public.katalog_izdanje_status st on st.zielgruppe = x.zielgruppe and st.edition = x.edition
                    where x.zielgruppe = z.id), '[]'::jsonb))
               order by z.sortierung, z.id)
          from public.zielgruppen z), '[]'::jsonb),
      'duell', coalesce((
        select jsonb_agg(jsonb_build_object('zielgruppe', n.zg, 'edition', n.edition, 'status', coalesce(st.status, 'in_arbeit'),
                                            'fragen', n.fragen, 'aktiv', n.aktiv, 'mit_text', n.mit_text)
               order by (select z.sortierung from public.zielgruppen z where z.id = n.zg), n.edition)
          from d_n n left join public.duell_izdanje_status st on st.zielgruppe = n.zg and st.edition = n.edition), '[]'::jsonb))
  );
end;
$$;

commit;
