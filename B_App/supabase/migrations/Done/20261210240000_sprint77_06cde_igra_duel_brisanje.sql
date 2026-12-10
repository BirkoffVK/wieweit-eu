-- Sprint 77-06c/d/e (10. 12. 2026, A_Doku/AC_Sprint/Sprint-77/77-06_Raspored_i_voznja.md): igrač bira IGRU, duel po JEZIKU, sponzori po igri,
-- brisanje starog modela (skupine igrača, stari plan dana, Regio, tablica spiele).
begin;

-- ---------- profil: izabrana igra (Fahrgast) ----------
alter table public.profiles add column if not exists igra text references public.igre (kod) on update cascade on delete set null;

-- igrač bira igru (Fahrgast); null = automatski (igra_fuer_geraet)
create or replace function public.igra_setzen(p_igra text)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v text := nullif(btrim(coalesce(p_igra, '')), '');
begin
  if (select auth.uid()) is null then raise exception 'profil:nicht_angemeldet'; end if;
  if v is not null and not exists (select 1 from public.igre where kod = v and aktiv) then raise exception 'profil:igra_ungueltig'; end if;
  update public.profiles set igra = v where id = (select auth.uid());
  return v;
end;
$$;
revoke all on function public.igra_setzen(text) from public, anon;
grant execute on function public.igra_setzen(text) to authenticated;

-- ---------- duel po jeziku: duelle / gruppen_duelle.zielgruppe → jezik ----------
alter table public.duelle drop constraint if exists duelle_zielgruppe_fkey;
alter table public.duelle rename column zielgruppe to jezik;
alter table public.duelle add constraint duelle_jezik_fkey foreign key (jezik) references public.jezici (kod) on update cascade;
alter table public.gruppen_duelle drop constraint if exists gruppen_duelle_zielgruppe_fkey;
alter table public.gruppen_duelle rename column zielgruppe to jezik;
alter table public.gruppen_duelle add constraint gruppen_duelle_jezik_fkey foreign key (jezik) references public.jezici (kod) on update cascade;

-- ---------- sponzori po igri ----------
alter table public.sponsor_buchungen drop column if exists zielgruppe;

-- 77-06d: duel po JEZIKU igre (odluka Kresimira 10. 12. 2026) umjesto ciljne skupine.
-- Pretpostavka: prije ove datoteke izvedeno je preimenovanje duelle.zielgruppe → jezik,
-- gruppen_duelle.zielgruppe → jezik i dodan profiles.igra (references igre(kod)).

-- 77-06d: izvor pitanja (ed_02 skupina) → jezik duela
CREATE OR REPLACE FUNCTION public.duell_quelle_jezik(p_zielgruppe text)
 RETURNS text
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case p_zielgruppe
           when 'de-DE' then 'de'
           when 'de-AT' then 'at'
           when 'de-CH' then 'ch'
           when 'hr-HR' then 'hr'
           when 'en-GB' then 'en'
           when 'sr-RS' then 'sr'
           when 'bs-BA' then 'bs'
           else nullif(split_part(p_zielgruppe, '-', 1), '')
         end;
$function$;

-- 77-06d: jezik duela igrača = jezik njegove igre (profiles.igra), inače jezik standardne igre
CREATE OR REPLACE FUNCTION public.spieler_duell_jezik(p_user uuid)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce((select i.jezik from public.profiles p join public.igre i on i.kod = p.igra where p.id = p_user),
                  public.spiel_sprache(public.standard_spiel()));
$function$;

-- 77-06d: pitanje (izvor) odgovara jeziku duela; potpis ostaje, drugi argument je sada jezik
CREATE OR REPLACE FUNCTION public.duell_frage_passt(p_frage_zg text, p_duell_zg text)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(public.duell_quelle_jezik(p_frage_zg), '') = coalesce(p_duell_zg, public.spiel_sprache(public.standard_spiel()));
$function$;

-- 77-06d: slobodna pitanja samo iz izvora koji odgovara jeziku duela
CREATE OR REPLACE FUNCTION public.duell_frei(p_duell uuid, p_bereich text, p_stufe integer)
 RETURNS SETOF text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with d as (select x.*, coalesce(x.jezik, public.spiel_sprache(public.standard_spiel())) as dj from public.duelle x where x.id = p_duell),
       k as (select public.duell_konst() as c),
       schon as (select unnest(r.fragen) as id from public.duell_runden r where r.duell_id = p_duell and r.fragen is not null)
  select f.id
    from public.duell_fragen f, d, k
   where f.aktiv and coalesce(f.thema, f.bereich) = p_bereich   -- Sprint 30: tema = grupa Kataloga (01–24)
     and public.duell_quelle_jezik(f.zielgruppe) = d.dj             -- 77-06d: samo pitanja jezika duela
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

-- 77-06d: teme runde samo iz pitanja jezika duela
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
  v_jezik text := coalesce((select jezik from public.duelle where id = p_duell), public.spiel_sprache(public.standard_spiel())); -- 77-06d: jezik duela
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
                        where f.aktiv and public.duell_quelle_jezik(f.zielgruppe) = v_jezik) x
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

-- 77-06d: slučajni protivnik samo s istim jezikom duela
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
  v_jezik text := public.spieler_duell_jezik(public.duell_uid()); -- 77-06d: samo igrači istog jezika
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
     and coalesce(x.jezik, public.spieler_duell_jezik(x.spieler_a)) = v_jezik   -- 77-06d: jezik duela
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
     and public.spieler_duell_jezik(x.user_id) = v_jezik   -- 77-06d: isti jezik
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
      insert into public.duelle (art, spieler_a, spieler_b, status, am_zug, modus, bestaetigt_a, bestaetigt_b, frist, jezik)
      values ('zufall', v_partner, v_uid, 'laeuft', v_partner, 'runden', true, true,
              now() + make_interval(hours => (k->>'frist_h')::int), v_jezik)
      returning id into v_id;
      perform public.duell_runde_vorbereiten(v_id, 1);
      update public.duell_suche set angebot = v_id where user_id = v_partner;   -- partnerov ekran pročita „start“
      delete from public.duell_suche where user_id = v_uid;
      return jsonb_build_object('status', 'start', 'duell', v_id);
    end if;
    insert into public.duelle (art, spieler_a, spieler_b, status, angebot_bis, bestaetigt_b, jezik)
    values ('zufall', v_partner, v_uid, 'angebot', now() + make_interval(secs => (k->>'bestaetigen_s')::int), true, v_jezik)
    returning id into v_id;
    update public.duell_suche set angebot = v_id where user_id in (v_uid, v_partner);
    return public.duell_suchen();
  end if;

  return jsonb_build_object('status', 'warten',
    'sekunden', floor(extract(epoch from (now() - s.seit)))::int,
    'offen_moeglich', now() - s.seit >= make_interval(secs => (k->>'warten_s')::int));
end;
$function$;

-- 77-06d: okidač na duelle – postavlja jezik duela i odbija igrače drugog jezika (ime ostaje zbog okidača duell_zielgruppe)
CREATE OR REPLACE FUNCTION public.duell_zielgruppe_pruefen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if tg_op = 'INSERT' and new.jezik is null then
    new.jezik := public.spieler_duell_jezik(coalesce(new.spieler_a, new.spieler_b));
  end if;
  if new.jezik is not null and new.spieler_a is not null and new.spieler_b is not null
     and (tg_op = 'INSERT' or old.spieler_a is distinct from new.spieler_a or old.spieler_b is distinct from new.spieler_b)
     and (public.spieler_duell_jezik(new.spieler_a) <> new.jezik or public.spieler_duell_jezik(new.spieler_b) <> new.jezik) then
    raise exception 'duell:andere_gruppe' using errcode = 'P0001';   -- kod greške ostaje radi sučelja
  end if;
  return new;
end;
$function$;

-- 77-06d: grupni izazov – teme i članovi samo jezika izazivača
CREATE OR REPLACE FUNCTION public.gruppe_angebot(p_liga uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_pro integer := greatest(public.fs_wert('gruppe_fragen'), 1);
  v_jezik text := public.spieler_duell_jezik((select auth.uid())); -- 77-06d: jezik izazivača
begin
  if v_uid is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'angemeldet', public.ist_angemeldet(v_uid),
    'themen', coalesce((select jsonb_agg(t) from (
        select t from (select coalesce(f.thema, f.bereich) t, count(*) n from public.duell_fragen f where f.aktiv and public.duell_quelle_jezik(f.zielgruppe) = v_jezik group by 1) x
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
                               and public.spieler_duell_jezik(m.user_id) = v_jezik   -- 77-06d: samo članovi istog jezika
                               and not exists (select 1 from public.blockiert b
                                                where (b.user_id = v_uid and b.blockiert = m.user_id) or (b.user_id = m.user_id and b.blockiert = v_uid))), '[]'::jsonb));
end;
$function$;

-- 77-06d: grupni izazov – protivnici i pitanja jezika izazivača, gruppen_duelle.jezik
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
  v_jezik text := public.spieler_duell_jezik((select auth.uid())); -- 77-06d: jezik izazivača
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then raise exception 'fs:konto' using errcode = 'P0001'; end if;
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  select coalesce(array_agg(distinct m.user_id), '{}') into v_ids
    from public.liga_mitglieder m
   where m.liga_id = p_liga and m.user_id = any (coalesce(p_gegner, '{}')) and m.user_id <> v_uid
     and public.spieler_duell_jezik(m.user_id) = v_jezik   -- 77-06d: samo igrači istog jezika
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
         and public.duell_quelle_jezik(f.zielgruppe) = v_jezik
       order by exists (select 1 from public.duell_gesehen g
                         where g.frage_id = f.id and g.user_id = v_uid
                           and g.am > now() - make_interval(days => (k->>'wiederholung_tage')::int)), random()
       limit v_pro) x;
    if coalesce(cardinality(v_f), 0) < v_pro then raise exception 'gruppe:fragen' using errcode = 'P0001'; end if;
    v_fragen := v_fragen || v_f;
  end loop;
  v_k := ceil(v_n::numeric / greatest(public.fs_wert('gruppe_pro_karte'), 1))::int;

  insert into public.gruppen_duelle (liga_id, herausforderer, themen, fragen, mischung, kosten, frist, jezik)
  values (p_liga, v_uid, p_themen, v_fragen,
          (select jsonb_agg(m order by g.n) from (
             select n, (select jsonb_agg(i order by random()) from generate_series(0, 3) i where s.n is not null) m
               from generate_series(1, cardinality(v_fragen)) s(n)) g),
          v_k, v_frist, v_jezik)
  returning id into v_id;
  perform public.fs_gruppe_abbuchen(v_uid, v_id, v_k);   -- premalo grupnih → greška, sve se poništava
  insert into public.gruppen_teilnehmer (gruppe_id, user_id, rolle, status, frist) values (v_id, v_uid, 'herausforderer', 'spielt', v_frist);
  insert into public.gruppen_teilnehmer (gruppe_id, user_id, rolle, status)
    select v_id, x, 'gast', 'wartet' from unnest(v_ids) x;
  return v_id;
end;
$function$;

-- 77-06d: status izdanja po izvoru (zielgruppe ostaje izvor); bez glavne skupine i tablice zielgruppen, tekst u jeziku pitanja
CREATE OR REPLACE FUNCTION public.admin_duell_izdanje_status_setzen(p_zielgruppe text, p_edition text, p_status text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n int;
  v_ohne int;
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_status not in ('in_arbeit', 'fertig', 'archiv') then raise exception 'izdanje:status'; end if;
  select count(*), count(*) filter (where not exists (select 1 from public.duell_texte t where t.code = f.id and t.sprache = f.sprache and coalesce(btrim(t.text), '') <> ''))
    into v_n, v_ohne
    from public.duell_fragen f
   where f.edition = p_edition and f.zielgruppe = p_zielgruppe;
  if v_n = 0 then raise exception 'izdanje:leer'; end if;
  if p_status = 'fertig' and v_ohne > 0 then raise exception 'izdanje:nicht_uebersetzt'; end if;
  select status into v_alt from public.duell_izdanje_status where edition = p_edition and zielgruppe = p_zielgruppe;
  insert into public.duell_izdanje_status as s (edition, zielgruppe, status, geaendert) values (p_edition, p_zielgruppe, p_status, now())
  on conflict (edition, zielgruppe) do update set status = excluded.status, geaendert = now();
  update public.duell_fragen f set aktiv = (p_status = 'fertig')
   where f.edition = p_edition and f.zielgruppe = p_zielgruppe and f.aktiv is distinct from (p_status = 'fertig');
  get diagnostics v_n = row_count;
  perform public.admin_protokoll_schreiben('duell_izdanje_status', null, p_zielgruppe || ' ' || p_edition,
          jsonb_build_object('alt', coalesce(v_alt, 'in_arbeit'), 'neu', p_status, 'promijenjeno', v_n));
  return jsonb_build_object('promijenjeno', v_n);
end;
$function$;

-- 77-06d: testna pitanja po jeziku igre (p_spiel = kod igre ili kod jezika, npr. stari 'de')
CREATE OR REPLACE FUNCTION public.testdaten_duell_fragen(p_spiel text, p_pro_thema integer DEFAULT 400)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'thema', x.thema, 'bereich', x.bereich,
           'antworten', (select jsonb_agg(jsonb_build_object('richtig', o.richtig) order by o.nr) from public.duell_optionen o where o.frage_id = x.id))), '[]'::jsonb)
    from (select f.id, coalesce(f.thema, f.bereich) as thema, f.bereich,
                 row_number() over (partition by coalesce(f.thema, f.bereich) order by random()) as rn
            from public.duell_fragen f
           where public.duell_quelle_jezik(f.zielgruppe) = coalesce((select i.jezik from public.igre i where i.kod = p_spiel), p_spiel)
             and f.aktiv and not f.test) x
   where x.rn <= p_pro_thema;
$function$;
-- Sprint 77-06c (10. 12. 2026): funkcije prelaze sa spiele / ciljnih skupina na igre (karta + jezik).
-- Bez BEGIN/COMMIT – omata pozivatelj. Potpisi i JSON ključevi ostaju.

-- 77-06c admin_ich: popis igara iz igre/karte/jezici umjesto spiele
CREATE OR REPLACE FUNCTION public.admin_ich()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare a public.admins;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into a from public.admins where user_id = (select auth.uid());
  return jsonb_build_object(
    'ui_sprache', a.ui_sprache,
    'alle', a.spiele is null,
    -- 77-06c: popis iz igre (karta → zona, jezik → jezik sučelja)
    'spiele', coalesce((select jsonb_agg(jsonb_build_object('id', i.kod, 'name', i.naziv, 'sprache', j.ui_sprache, 'zeitzone', k.zeitzone)
                                         order by i.reihenfolge, i.nr)
                          from public.igre i
                          join public.karte k on k.kod = i.karta
                          join public.jezici j on j.kod = i.jezik
                         where a.spiele is null or i.kod = any (a.spiele)), '[]'::jsonb));
end;
$function$;

-- 77-06c admin_ki_pakete: igra izravno (o.igra = p_spiel), bez spiel_haupt/spiele
CREATE OR REPLACE FUNCTION public.admin_ki_pakete(p_spiel text, p_sprache text DEFAULT NULL::text)
 RETURNS TABLE(spiel text, pos smallint, n integer)
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_spiel) then raise exception 'nur für Admin'; end if;
  return query
  select o.igra, m.pos, count(*)::integer
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
   where o.igra = p_spiel -- 77-06c: igra izravno (nema podigara)
     and r.status = 'pending' and r.vorschlag is null
     and (p_sprache is null or r.sprache = p_sprache) -- 65-04b2
   group by o.igra, m.pos;
end;
$function$;

-- 77-06c admin_ligen: lige = igre; art uvijek haupt, haupt null
CREATE OR REPLACE FUNCTION public.admin_ligen()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  -- 77-06c: lige = igre (bez Regio: art uvijek 'haupt', haupt null)
  return (select coalesce(jsonb_agg(jsonb_build_object('id', i.kod, 'name', i.naziv, 'art', 'haupt', 'haupt', null, 'aktiv', i.aktiv)
                                    order by i.reihenfolge, i.nr), '[]'::jsonb)
            from public.igre i where public.admin_spiel_erlaubt(i.kod));
end;
$function$;

-- 77-06c admin_partner: popis igara iz igre; bez ciljne skupine (ključ zielgruppe = null)
CREATE OR REPLACE FUNCTION public.admin_partner(p_von date, p_wochen integer DEFAULT 12)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_start date := date_trunc('week', p_von)::date;                      -- ponedjeljak
  v_ende date;
  v_w integer := least(greatest(coalesce(p_wochen, 12), 1), 53);
  v_p_von date := v_heute - 29;   -- prognoza: 28 dana do dana −2
  v_p_bis date := v_heute - 2;
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  v_ende := v_start + v_w * 7 - 1;
  return jsonb_build_object(
    'heute', v_heute, 'von', v_start, 'bis', v_ende,
    'wochen', (select jsonb_agg(to_char(v_start + i * 7, 'YYYY-MM-DD') order by i) from generate_series(0, v_w - 1) i),
    'konfig', (select jsonb_build_object('tkp_standard', k.tkp_standard, 'kontakt_url', k.kontakt_url, 'fahrzeuge', to_jsonb(k.fahrzeuge))
                 from public.sponsor_konfig k where k.id = 1),
    -- 77-06c: zakup po igri (bez ciljne skupine; ključ zielgruppe ostaje null)
    'spiele', (select coalesce(jsonb_agg(jsonb_build_object('id', i.kod, 'name', i.naziv) order by i.reihenfolge, i.nr), '[]'::jsonb)
                 from public.igre i),
    'buchungen', (select coalesce(jsonb_agg(jsonb_build_object(
                     'id', b.id, 'spiel', b.spiel, 'zielgruppe', null, 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                     'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis, 'storniert', b.storniert, 'test', b.test,
                     'archiv_ausblenden', b.archiv_ausblenden, 'preis_woche', b.preis_woche, 'tkp', b.tkp, 'garantie', b.garantie,
                     'notiz', b.notiz, 'abgeschlossen', b.abgeschlossen, 'begonnen', b.von <= v_heute) order by b.von), '[]'::jsonb)
                    from public.sponsor_buchungen b where b.bis >= v_start - 366 and b.von <= v_ende),
    -- prognoza po tjednu: prikazi u vožnji po ligi i vozilu, naslovnica po ligi
    'prognose_fahrt', (select coalesce(jsonb_agg(jsonb_build_object('spiel', q.spiel, 'fahrzeug', q.fahrzeug, 'anzeigen', q.a, 'spieler', q.sp)), '[]'::jsonb)
                         from (select s.spiel, s.fahrzeug, round(sum(s.anzeigen) * 7.0 / 28) a, round(avg(s.spieler)) sp
                                 from public.statistik_fahrzeug_tag s where s.datum between v_p_von and v_p_bis group by s.spiel, s.fahrzeug) q),
    'prognose_start', (select coalesce(jsonb_agg(jsonb_build_object('spiel', q.spiel, 'anzeigen', q.a)), '[]'::jsonb)
                         from (select s.spiel, round(sum(s.spieler) * 7.0 / 28) a
                                 from public.statistik_start_tag s where s.datum between v_p_von and v_p_bis group by s.spiel) q),
    'geraet', (select jsonb_build_object('mobil', coalesce(sum(s.mobil), 0), 'desktop', coalesce(sum(s.desktop), 0))
                 from public.statistik_start_tag s where s.datum between v_p_von and v_p_bis),
    'stunden', (select coalesce(jsonb_agg(x.n order by x.h), '[]'::jsonb)
                  from (select h, coalesce(sum(s.stunden[h + 1]), 0) n
                          from generate_series(0, 23) h
                          left join public.statistik_start_tag s on s.datum between v_p_von and v_p_bis
                         group by h) x),
    -- tjedni doseg zadnjih 8 punih tjedana: različiti igrači (vožnja ili naslovnica)
    'wochen_spieler', (select coalesce(jsonb_agg(jsonb_build_object('woche', w.mo, 'spieler', w.n) order by w.mo), '[]'::jsonb)
                         from (select mo, (select count(*) from (
                                  select j.owner_id u from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                   where j.superseded_at is null and o.game_date between mo and mo + 6
                                     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
                                  union
                                  select s.user_id from public.partner_start s where s.datum between mo and mo + 6) u) n
                                 from (select (date_trunc('week', v_heute)::date - 7 * i) mo from generate_series(1, 8) i) m) w));
end;
$function$;

-- 77-06c admin_partner_speichern: zakup po igri: provjera u igre, bez zielgruppe (stupac se briše), preklapanje po igri+vozilu+tjednima
CREATE OR REPLACE FUNCTION public.admin_partner_speichern(p jsonb)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  alt public.sponsor_buchungen;
  v_id text := nullif(p->>'id', '');
  v_spiel text := p->>'spiel';
  v_fz text := p->>'fahrzeug';
  v_von date := (p->>'von')::date;
  v_bis date := (p->>'bis')::date;
  v_name text := btrim(coalesce(p->>'name', ''));
  v_url text := nullif(btrim(coalesce(p->>'url', '')), '');
  v_basis text;
  i integer := 1;
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  if char_length(v_name) not between 2 and 60 then raise exception 'partner:name'; end if;
  if v_url is not null and v_url !~ '^https://' then raise exception 'partner:url'; end if;
  if v_von is null or v_bis is null or extract(isodow from v_von) <> 1 or extract(isodow from v_bis) <> 7 or v_bis < v_von then
    raise exception 'partner:woche';
  end if;
  if v_id is not null then
    select * into alt from public.sponsor_buchungen where id = v_id for update;
    if not found then raise exception 'partner:unbekannt'; end if;
    if alt.abschluss is not null then raise exception 'partner:abgeschlossen'; end if;
    if alt.von <= v_heute then
      v_spiel := alt.spiel; v_fz := alt.fahrzeug; v_von := alt.von;
      if (p ? 'logo_url' and coalesce(p->>'logo_url', '') <> coalesce(alt.logo_url, '')) then raise exception 'partner:begonnen'; end if;
      if v_bis < v_heute - 1 then raise exception 'partner:bis_vergangen'; end if;
    end if;
  end if;
  -- 77-06c: zakup po igri; bez ciljne skupine
  if not exists (select 1 from public.igre ig where ig.kod = v_spiel) then raise exception 'partner:spiel'; end if;
  if v_fz not in ('zu_fuss', 'fahrrad', 'bus', 'auto', 'zug', 'schnellzug', 'flugzeug', 'rakete') then raise exception 'partner:fahrzeug'; end if;
  if exists (select 1 from public.sponsor_buchungen b
              where b.spiel = v_spiel and b.fahrzeug = v_fz and not b.storniert and b.id is distinct from v_id
                and b.von <= v_bis and v_von <= b.bis) then
    raise exception 'partner:belegt';
  end if;

  if v_id is null then
    if coalesce(p->>'logo', '') = '' or coalesce(p->>'logo_url', '') = '' then raise exception 'partner:logo'; end if;
    v_basis := left(trim(both '-' from regexp_replace(
                 translate(lower(v_name), 'äöüßéèáàóòíìúùç', 'aousseeaaooiiuuc'), '[^a-z0-9]+', '-', 'g')), 24);
    if char_length(v_basis) < 2 then v_basis := 'partner'; end if;
    v_basis := v_basis || '-' || replace(v_fz, '_', '-') || '-' || lower(v_spiel) || '-' || to_char(v_von, 'IYYY') || 'w' || to_char(v_von, 'IW');
    v_id := v_basis;
    while exists (select 1 from public.sponsor_buchungen where id = v_id) loop
      i := i + 1; v_id := v_basis || '-' || i;
    end loop;
    insert into public.sponsor_buchungen (id, spiel, fahrzeug, name, url, logo, logo_url, von, bis, preis_woche, tkp, garantie, notiz,
                                          archiv_ausblenden)
    values (v_id, v_spiel, v_fz, v_name, v_url, p->>'logo', p->>'logo_url', v_von, v_bis,
            nullif(p->>'preis_woche', '')::numeric, nullif(p->>'tkp', '')::numeric, nullif(p->>'garantie', '')::integer,
            nullif(btrim(coalesce(p->>'notiz', '')), ''), coalesce((p->>'archiv_ausblenden')::boolean, false));
  else
    update public.sponsor_buchungen set
      spiel = v_spiel, fahrzeug = v_fz, name = v_name, url = v_url, von = v_von, bis = v_bis,
      logo = case when alt.von <= v_heute then alt.logo else coalesce(nullif(p->>'logo', ''), alt.logo) end,
      logo_url = case when alt.von <= v_heute then alt.logo_url else coalesce(nullif(p->>'logo_url', ''), alt.logo_url) end,
      preis_woche = nullif(p->>'preis_woche', '')::numeric, tkp = nullif(p->>'tkp', '')::numeric,
      garantie = nullif(p->>'garantie', '')::integer, notiz = nullif(btrim(coalesce(p->>'notiz', '')), ''),
      archiv_ausblenden = coalesce((p->>'archiv_ausblenden')::boolean, alt.archiv_ausblenden),
      aktualisiert = now()
     where id = v_id;
  end if;
  return v_id;
end;
$function$;

-- 77-06c admin_pending_count: igra izravno iz daily_offers.igra, bez spiele
CREATE OR REPLACE FUNCTION public.admin_pending_count(p_spiel text DEFAULT NULL::text)
 RETURNS integer
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_spiele text[];
  v_alle boolean;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select a.spiele, a.spiele is null into v_spiele, v_alle from public.admins a where a.user_id = (select auth.uid());
  if not found then return 0; end if;
  return (select count(*)::integer
            from public.answer_reviews r
            join public.daily_offers o on o.id = r.daily_offer_id
           where r.status = 'pending'
             and (v_alle or o.igra = any (v_spiele))   -- 77-06c: igra izravno
             and (p_spiel is null or o.igra = p_spiel));
end;
$function$;

-- 77-06c admin_regeln: naziv pravila iz igre
CREATE OR REPLACE FUNCTION public.admin_regeln()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    -- 77-06c: naziv iz igre
    'spiele', coalesce((select jsonb_agg(jsonb_build_object('spiel', r.spiel, 'name', i.naziv, 'regeln', r.regeln, 'geaendert', r.geaendert)
                                         order by i.reihenfolge, r.spiel)
                          from public.spiel_regeln r join public.igre i on i.kod = r.spiel), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'spiel', p.ziel, 'geaendert', p.daten -> 'geaendert')
                                          order by p.id desc)
                           from (select * from public.admin_protokoll where aktion = 'regeln' order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$function$;

-- 77-06c admin_statistik: naziv igre iz igre (sp.naziv)
CREATE OR REPLACE FUNCTION public.admin_statistik(p_von date, p_bis date, p_gruppe text DEFAULT 'tag'::text, p_spiel text DEFAULT 'alle'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_bis date := least(p_bis, v_heute);
  v_von date := least(p_von, v_bis);
  v_zeilen jsonb;
  v_kenn jsonb;
  v_spiele jsonb;
  v_rueck jsonb;
  v_gesamt_tag date;
  v_gesamt integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_gruppe not in ('tag', 'woche', 'monat') then raise exception 'gruppe: tag | woche | monat'; end if;
  if v_bis - v_von > 800 then raise exception 'Zeitraum zu lang (max. 800 Tage)'; end if;

  create temp table if not exists _st (datum date, w jsonb) on commit drop;
  truncate _st;
  insert into _st
  select s.datum, s.werte from public.statistik_tag s
   where s.spiel = p_spiel and s.datum between v_von and v_bis;

  -- redovi po razdoblju
  with g as (
    select case p_gruppe when 'tag' then datum
                         when 'woche' then date_trunc('week', datum)::date
                         else date_trunc('month', datum)::date end as periode,
           datum, w from _st),
       agg as (
    select periode, min(datum) von, max(datum) bis, count(*) tage,
           round(avg((w->>'aktive')::numeric), 1) aktive_schnitt,
           sum((w->>'neue')::int) neue,
           sum((w->>'fahrten')::int) fahrten,
           sum((w->>'fahrten_rueck')::int) fahrten_rueck,
           round(avg((w->>'km_schnitt')::numeric), 1) km_schnitt,
           round(avg((w->>'proz_schnitt')::numeric), 1) proz_schnitt,
           sum((w->>'perfekt')::int) perfekt,
           round(avg((w->>'aktive_gaeste')::numeric), 1) gaeste_schnitt,
           round(avg((w->>'aktive_angemeldet')::numeric), 1) angemeldet_schnitt,
           round(avg((w->>'duell_spieler')::numeric), 1) duell_spieler_schnitt,
           sum((w->>'duelle_neu')::int) duelle_neu,
           sum((w->>'duelle_beendet')::int) duelle_beendet,
           sum((w->>'antworten_neu')::int) antworten_neu,
           sum((w->>'moderiert')::int) moderiert,
           sum((w->>'ligen_neu')::int) ligen_neu,
           sum((w->>'liga_beitritte')::int) liga_beitritte,
           -- različiti igrači u razdoblju: zadnja zaključena vrijednost u razdoblju (tjedan: WAU, mjesec: MAU)
           (array_agg((w->>'wau')::int order by datum desc) filter (where w ? 'wau'))[1] wau_letzt,
           (array_agg((w->>'mau')::int order by datum desc) filter (where w ? 'mau'))[1] mau_letzt
      from g group by periode)
  select coalesce(jsonb_agg((to_jsonb(agg) - 'wau_letzt' - 'mau_letzt') || jsonb_build_object(
           'aktive_gesamt', case p_gruppe when 'tag' then agg.aktive_schnitt::int when 'woche' then agg.wau_letzt else agg.mau_letzt end)
         order by periode), '[]'::jsonb)
    into v_zeilen from agg;

  -- igrača ukupno: zadnji zaključeni dan + novi nakon njega (današnji brojač)
  select s.datum, (s.werte->>'spieler_gesamt')::int into v_gesamt_tag, v_gesamt
    from public.statistik_tag s
   where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'spieler_gesamt'
   order by s.datum desc limit 1;
  v_gesamt := coalesce(v_gesamt, 0) + coalesce((select sum((s.werte->>'neue')::int) from public.statistik_tag s
                                                 where s.spiel = p_spiel and s.datum <= v_bis
                                                   and s.datum > coalesce(v_gesamt_tag, date '2000-01-01')), 0);

  -- glavne brojke za kraj razdoblja; stanja (WAU, MAU, nizovi, lige, Abo) = zadnji zaključeni dan do kraja razdoblja
  select jsonb_build_object(
           'stichtag', v_bis,
           'dau_schnitt_30', (select round(avg((s.werte->>'aktive')::numeric), 1) from public.statistik_tag s
                               where s.spiel = p_spiel and s.datum between v_bis - 29 and v_bis),
           'dau_heute', (select (w->>'aktive')::int from _st where datum = v_bis),
           'wau', (select (s.werte->>'wau')::int from public.statistik_tag s
                    where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'wau' order by s.datum desc limit 1),
           'mau', (select (s.werte->>'mau')::int from public.statistik_tag s
                    where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'mau' order by s.datum desc limit 1),
           'aktive_zeitraum', null,
           'neue_zeitraum', (select count(*) from public.aktiv_erst e where e.spiel = p_spiel and e.datum between v_von and v_bis), -- 73-09: postojeći igrači (bez obrisanih testnih računa i spojenih gostiju)
           'fahrten_zeitraum', (select sum((w->>'fahrten')::int) from _st),
           'duelle_zeitraum', (select sum((w->>'duelle_neu')::int) from _st),
           'serie_7', (select (s.werte->>'serie_7')::int from public.statistik_tag s
                        where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'serie_7' order by s.datum desc limit 1),
           'serie_30', (select (s.werte->>'serie_30')::int from public.statistik_tag s
                         where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'serie_30' order by s.datum desc limit 1),
           'ligen_aktiv', (select (s.werte->>'ligen_aktiv')::int from public.statistik_tag s
                            where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'ligen_aktiv' order by s.datum desc limit 1),
           'liga_mitglieder', (select (s.werte->>'liga_mitglieder')::int from public.statistik_tag s
                                where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'liga_mitglieder' order by s.datum desc limit 1),
           'abo_aktiv', (select (s.werte->>'abo_aktiv')::int from public.statistik_tag s
                          where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'abo_aktiv' order by s.datum desc limit 1),
           'spieler_gesamt', v_gesamt)
    into v_kenn;
  v_kenn := v_kenn || jsonb_build_object('klebrigkeit',
    case when coalesce((v_kenn->>'mau')::numeric, 0) > 0
         then round(100 * (v_kenn->>'dau_schnitt_30')::numeric / (v_kenn->>'mau')::numeric, 1) end);

  -- povratak: igrači čiji je prvi dan u razdoblju; udio koji je bio aktivan dan X+1 / X+7 / X+30 (upisuje noćno zaključivanje)
  select jsonb_build_object(
           'kohorte', coalesce(sum((w->>'neue')::int), 0),
           'd1_n', coalesce(sum((w->>'rk_d1_n')::int), 0),
           'd1', round(100.0 * sum((w->>'rk_d1')::int) / nullif(sum((w->>'rk_d1_n')::int), 0), 1),
           'd7_n', coalesce(sum((w->>'rk_d7_n')::int), 0),
           'd7', round(100.0 * sum((w->>'rk_d7')::int) / nullif(sum((w->>'rk_d7_n')::int), 0), 1),
           'd30_n', coalesce(sum((w->>'rk_d30_n')::int), 0),
           'd30', round(100.0 * sum((w->>'rk_d30')::int) / nullif(sum((w->>'rk_d30_n')::int), 0), 1))
    into v_rueck from _st;

  -- lige u razdoblju: vožnje (zbroj) i aktivni igrači po danu (prosjek) – iz redaka liga
  select coalesce(jsonb_agg(jsonb_build_object('spiel', x.spiel, 'name', coalesce(sp.naziv, x.spiel),
                                               'spieler', x.spieler, 'fahrten', x.fahrten)
                            order by coalesce(sp.reihenfolge, 999), x.spiel), '[]'::jsonb)
    into v_spiele
    from (select s.spiel, round(avg((s.werte->>'aktive')::numeric))::int spieler, coalesce(sum((s.werte->>'fahrten')::int), 0) fahrten
            from public.statistik_tag s
           where s.spiel <> 'alle' and s.datum between v_von and v_bis
           group by s.spiel) x
    left join public.igre sp on sp.kod = x.spiel;  -- 77-06c: naziv iz igre

  return jsonb_build_object('von', v_von, 'bis', v_bis, 'gruppe', p_gruppe, 'spiel', p_spiel,
                            'zeilen', v_zeilen, 'kennzahlen', v_kenn, 'rueckkehr', v_rueck, 'spiele', v_spiele,
                            'stand', (select max(s.berechnet) from public.statistik_tag s),
                            'tage_im_snapshot', (select count(*) from public.statistik_tag s where s.spiel = 'alle'));
end;
$function$;

-- 77-06c admin_statistik_spiele: naziv igre iz igre (sp.naziv)
CREATE OR REPLACE FUNCTION public.admin_statistik_spiele()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('spiel', x.igra, 'name', coalesce(sp.naziv, x.igra))
                                    order by coalesce(sp.reihenfolge, 999), x.igra), '[]'::jsonb)
            from (select distinct o.igra from public.daily_offers o) x
            left join public.igre sp on sp.kod = x.igra  -- 77-06c: naziv iz igre
           where public.admin_spiel_erlaubt(x.igra));
end;
$function$;

-- 77-06c fortschritt_berechnen: broj aktivnih igara iz igre; regio_ligen = 0
CREATE OR REPLACE FUNCTION public.fortschritt_berechnen(p_user uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_heimat text;
  r record;
  w jsonb;
  v_min integer;
  v_ligen integer;
  v_gmin integer;
  v_gmax integer;
begin
  if p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  if pk is null then return; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  v_gmin := coalesce((pk->>'gruppe_min_fertig')::int, 3);
  v_gmax := coalesce((pk->>'gruppe_max_tag')::int, 3);
  v_ligen := greatest((select count(*) from public.igre where aktiv)::int, 2);  -- 77-06c: aktivne igre
  select heimat_station into v_heimat from public.profiles where id = p_user;

  -- 1) službene vožnje igrača (sve lige)
  create temp table if not exists _fs_j (
    id uuid, spiel text, offer bigint, datum date, origin text, destination text, stations text[], radar boolean,
    km numeric, proz numeric, roh numeric, station text, ids jsonb, start_ts timestamptz, ende_ts timestamptz,
    raketen integer, perfekt boolean) on commit drop;
  truncate _fs_j;
  insert into _fs_j
  select j.id, o.igra, o.id, o.game_date, j.origin, j.destination, o.stations,
         coalesce((j.hin_result->>'radar')::boolean, false),
         coalesce((j.hin_result->>'km')::numeric, 0), coalesce((j.hin_result->>'proz')::numeric, 0),
         coalesce((j.hin_result->>'roh')::numeric, 0), j.hin_result->>'station',
         case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end,
         coalesce(j.hin_started_at, j.hin_completed_at), j.hin_completed_at,
         -- 45-K7a: trajna obilježja vožnje (fahrt_merkmale); odgovori samo ako retka nema (detalji se nakon 15 dana brišu)
         coalesce((select m.raketen::int from public.fahrt_merkmale m where m.journey_id = j.id),
                  (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int),
         coalesce((select m.perfekt from public.fahrt_merkmale m where m.journey_id = j.id),
                  (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
                    where a.journey_id = j.id and a.direction = 'hin'))
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_user and j.superseded_at is null;

  -- priznati predloženi odgovori
  create temp table if not exists _fs_aa (journey uuid, spiel text, pos integer, am timestamptz) on commit drop;
  truncate _fs_aa;
  insert into _fs_aa
  select j.id, j.spiel, a.position, j.ende_ts
    from _fs_j j join public.journey_answers a on a.journey_id = j.id
   where a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'));

  -- 2) duel, grupni izazov, dnevne pobjede u Freundeslizi
  create temp table if not exists _fs_d (id uuid, beendet timestamptz, sieg boolean, remis boolean, ich integer, gegner integer, elo integer) on commit drop;
  truncate _fs_d;
  insert into _fs_d
  select d.id, d.beendet,
         (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user),
         d.ergebnis = 'remis',
         case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
         case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end
    from public.duelle d
   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user);

  create temp table if not exists _fs_g (id uuid, fertig timestamptz, gespielt boolean, sieg boolean, fertig_n integer, voll boolean, herausf boolean) on commit drop;
  truncate _fs_g;
  insert into _fs_g
  select g.id, t.fertig_um, t.status = 'fertig',
         t.status = 'fertig' and g.status in ('beendet', 'abgelaufen')
           and not exists (select 1 from public.gruppen_teilnehmer o
                            where o.gruppe_id = g.id and o.user_id <> p_user and o.status = 'fertig'
                              and (o.punkte > t.punkte or (o.punkte = t.punkte and o.zeit_ms < t.zeit_ms))),
         (select count(*) from public.gruppen_teilnehmer o where o.gruppe_id = g.id and o.status = 'fertig')::int,
         t.status = 'fertig'
           and (select count(*) from public.gruppen_antworten a where a.gruppe_id = g.id and a.user_id = p_user and a.richtig) >= cardinality(g.fragen),
         t.rolle = 'herausforderer'
    from public.gruppen_duelle g join public.gruppen_teilnehmer t on t.gruppe_id = g.id and t.user_id = p_user;

  create temp table if not exists _fs_ts (liga_id uuid, datum date) on commit drop;
  truncate _fs_ts;
  insert into _fs_ts
  with meine as (select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.user_id = p_user),
       f as (select ml.liga_id, j.daily_offer_id as offer, o.game_date as datum, j.owner_id,
                    coalesce((j.hin_result->>'radar')::boolean, false) as radar, coalesce((j.hin_result->>'proz')::numeric, 0) as proz
               from meine ml
               join public.liga_mitglieder m on m.liga_id = ml.liga_id
               join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
               join public.daily_offers o on o.id = j.daily_offer_id and o.igra = public.liga_spiel(ml.liga_id) and o.game_date < v_heute),
       t as (select liga_id, offer, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1, 2)
  select f.liga_id, f.datum from f join t on t.liga_id = f.liga_id and t.offer = f.offer
   where f.owner_id = p_user and not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

  -- 3) metrike – zajedno za sve lige ('global')
  w := (select jsonb_build_object(
          'fahrten', count(*) filter (where not radar),
          'ziele', count(*) filter (where not radar and station = destination),
          'km', round(coalesce(sum(km) filter (where not radar), 0)),
          'raketen', coalesce(sum(raketen) filter (where not radar), 0),
          'perfekt', count(*) filter (where not radar and perfekt),
          'geblitzt', count(*) filter (where radar),
          'mitternacht', count(*) filter (where (start_ts at time zone public.spiel_zone(spiel))::time >= time '23:55'
                                             or (start_ts at time zone public.spiel_zone(spiel))::time < time '00:05'),
          'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone public.spiel_zone(spiel))::time >= time '04:00'
                                                and (ende_ts at time zone public.spiel_zone(spiel))::time < time '06:00'),
          'punktlandung', count(*) filter (where not radar and station = destination and roh > 0 and roh <= km * 1.005),
          'knapp_daneben', count(*) filter (where not radar and station is distinct from destination and proz >= 95),
          'doppelrakete', count(*) filter (where not radar and raketen >= 2),
          'heimspiel', count(*) filter (where v_heimat is not null and origin = v_heimat),
          'feiertag', count(*) filter (where to_char(datum, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01')),
          'antworten_anerkannt', (select count(*) from _fs_aa),
          'serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select datum - (row_number() over (order by datum))::int as g
                              from (select distinct datum from _fs_j x where not x.radar) d) y
                           group by g) z),
          'grosser_tag', (select count(*) from (select datum from _fs_j x where not x.radar group by datum
                                                  having count(distinct spiel) >= v_ligen) z),
          'regio_ligen', 0)  -- 77-06c: Regio više ne postoji
        from _fs_j);

  -- zatvoreni dani s dovoljno vožnji: Rarität, Einsamer Wolf, Tagesbester
  w := w || (
    with tage as (select x.offer, x.id, x.proz from _fs_j x
                   where x.datum < v_heute and not x.radar
                     and (select count(*) from public.journeys q where q.daily_offer_id = x.offer and q.superseded_at is null) >= v_min),
         cnt as (select q.daily_offer_id as offer, a.question_id, a.answer_index, count(distinct q.owner_id) as n
                   from public.journey_answers a join public.journeys q on q.id = a.journey_id
                  where q.daily_offer_id in (select offer from tage) and q.superseded_at is null
                    and a.direction = 'hin' and a.answer_index is not null
                  group by 1, 2, 3),
         mine as (select t.offer, a.question_id, a.answer_index from tage t
                    join public.journey_answers a on a.journey_id = t.id and a.direction = 'hin' and a.answer_index is not null),
         m as (select mine.offer, c.n, (select min(c2.n) from cnt c2 where c2.offer = mine.offer) as mn
                 from mine join cnt c on c.offer = mine.offer and c.question_id = mine.question_id and c.answer_index = mine.answer_index)
    select jsonb_build_object(
      'einsamer_wolf', count(distinct m.offer) filter (where m.n = 1),
      'seltenste', count(distinct m.offer) filter (where m.n = m.mn),
      'tagesbester', (select count(*) from tage t
                       where t.proz > 0
                         and t.proz >= (select max(coalesce((q.hin_result->>'proz')::numeric, 0)) from public.journeys q
                                         where q.daily_offer_id = t.offer and q.superseded_at is null
                                           and not coalesce((q.hin_result->>'radar')::boolean, false))))
      from m);

  w := w || jsonb_build_object(
    'duelle', (select count(*) from _fs_d),
    'duell_siege', (select count(*) from _fs_d where sieg),
    'duell_remis', (select count(*) from _fs_d where remis),
    'duell_perfekt', (select count(*) from _fs_d where ich >= 15),
    'duell_serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select sieg, sum(case when sieg then 0 else 1 end) over (order by beendet, id) as g from _fs_d) x
                           where sieg group by g) y),
    'duell_elo_max', (select coalesce(max(elo), 0) from _fs_d),
    'aufholjagd', (select count(*) from _fs_d d where d.sieg
                     and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
                       < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig)),
    'gruppen_gestartet', (select count(*) from _fs_g where herausf),
    'gruppensiege', (select count(*) from _fs_g where sieg and fertig_n >= v_gmin),
    'volle_zehn', (select count(*) from _fs_g where voll),
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user),
    'liga_tagessiege', (select count(*) from _fs_ts),
    'werber', 0,
    'fruehzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'fruehzug'),
    'pendlerzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'pendlerzug'),
    'duell_fenster', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fenster'),
    'fenster', (select count(*) from public.fahrscheine where user_id = p_user and fenster is not null
                  and ((grund = 'fahrten' and fenster in ('fruehzug', 'pendlerzug')) or grund = 'fenster')));
  -- 45-K7a: brojke koje se računaju iz detalja odgovora (vlastitih i tuđih) nakon brisanja detalja više se ne mogu ponoviti –
  -- osvojeno ostaje: vrijedi veća od stare i nove vrijednosti
  w := w || coalesce((select jsonb_object_agg(k.k, greatest((w->>k.k)::numeric, (st.werte->>k.k)::numeric))
                        from public.fortschritt_stand st
                       cross join unnest(array['antworten_anerkannt', 'einsamer_wolf', 'seltenste', 'tagesbester']) k(k)
                       where st.user_id = p_user and st.spiel = 'global' and st.werte ? k.k), '{}'::jsonb);
  insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, 'global', w, now())
    on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();

  -- 4) karta po ligi: osvojena polja, kolodvori, cijele savezne zemlje
  for r in select distinct spiel from _fs_j loop
    w := (
      with ids as (select distinct jsonb_array_elements_text(x.ids) as id from _fs_j x where x.spiel = r.spiel and not x.radar),
           f as (select * from public.spiel_felder sf where sf.karta = public.spiel_karta(r.spiel)),
           b as (select f.bl, bool_and(f.id in (select id from ids)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id in (select id from ids)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end,
        'bahnhoefe_n', (select count(*) from f where f.id in (select id from ids))));
    insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, r.spiel, w, now())
      on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
  end loop;

  -- 4b) zajedno iz liga: kolodvori u svim ligama, cijela savezna zemlja, cijela karta (37-07)
  update public.fortschritt_stand g
     set werte = g.werte || (select jsonb_build_object(
                   'bahnhoefe_alle', coalesce(sum((s.werte->>'bahnhoefe_n')::int), 0),
                   'laender_ganz_max', coalesce(max(case when (s.werte->>'laender_ganz')::int > 0 then 1 else 0 end), 0),
                   'karte_komplett', count(*) filter (where (s.werte->>'flaeche_proz')::numeric >= 99.95))
                   from public.fortschritt_stand s
                  where s.user_id = p_user and s.spiel <> 'global' and s.spiel in (select distinct spiel from _fs_j))
   where g.user_id = p_user and g.spiel = 'global';

  -- 5) dosegnute razine i stavke zbirki (nikad se ne brišu); zatim zbirka = zbroj svih događaja stavki (37-07b)
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, st.spiel, k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user
                                    and ((f.scope = 'global' and st.spiel = 'global') or (f.scope = 'liga' and st.spiel <> 'global'))
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;
  update public.fortschritt_stand g
     set werte = g.werte || coalesce((select jsonb_object_agg(z.id, (select coalesce(sum(public.andenken_anzahl(t.stufen[1], (g.werte->>t.metrik)::numeric,
                                                                                exists (select 1 from public.erfolg_stufen_erreicht x
                                                                                         where x.user_id = p_user and x.familie = t.id))), 0)
                                                                     from public.erfolg_familien t
                                                                    where t.aktiv and t.sammlung = z.id))
                                        from public.erfolg_familien z
                                       where z.aktiv and exists (select 1 from public.erfolg_familien t where t.sammlung = z.id)), '{}'::jsonb)
   where g.user_id = p_user and g.spiel = 'global';
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, 'global', k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user and st.spiel = 'global'
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and f.sammlung is null and exists (select 1 from public.erfolg_familien t where t.sammlung = f.id)
     and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;

  -- 6) Bahnpunkte: željeno stanje → punkte_buchungen (ispravci i brisanja, npr. nakon preračuna)
  create temp table if not exists _fs_soll (spiel text, quelle text, ref text, punkte integer, am timestamptz) on commit drop;
  truncate _fs_soll;
  insert into _fs_soll
  select spiel, 'fahrt', id::text, round(km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int, ende_ts
    from _fs_j where not radar and km > 0;
  insert into _fs_soll
  select spiel, 'ziel', id::text, coalesce((pk->>'ziel')::int, 0), ende_ts from _fs_j where not radar and station = destination;
  insert into _fs_soll
  select spiel, 'rakete', id::text, raketen * coalesce((pk->>'rakete')::int, 0), ende_ts from _fs_j where not radar and raketen > 0;
  insert into _fs_soll
  select spiel, 'serie', spiel || ':' || datum, coalesce((pk->>'serie_7')::int, 0), (datum + time '12:00') at time zone public.spiel_zone(spiel)
    from (select spiel, datum, row_number() over (partition by spiel, g order by datum) as n
            from (select spiel, datum, datum - (row_number() over (partition by spiel order by datum))::int as g
                    from (select distinct spiel, datum from _fs_j where not radar) d) x) y
   where n % 7 = 0;
  insert into _fs_soll
  select spiel, 'antwort', journey || ':' || pos, coalesce((pk->>'antwort_anerkannt')::int, 0), am from _fs_aa;
  insert into _fs_soll
  select 'global', 'duell', id::text,
         case when sieg then coalesce((pk->>'duell_sieg')::int, 0) when remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end,
         beendet
    from _fs_d;
  insert into _fs_soll
  select public.liga_spiel(liga_id), 'liga', liga_id || ':' || datum, coalesce((pk->>'liga_tagessieg')::int, 0), (datum + time '23:00') at time zone public.spiel_zone(public.liga_spiel(liga_id))
    from _fs_ts;
  -- grupni izazov: odigran + 1. mjesto (od v_gmin gotovih), najviše v_gmax izazova dnevno
  insert into _fs_soll
  select 'global', 'gruppe', id::text, coalesce((pk->>'gruppe_gespielt')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax;
  insert into _fs_soll
  select 'global', 'gruppe', id || ':sieg', coalesce((pk->>'gruppe_sieg')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax and sieg and fertig_n >= v_gmin;
  -- razine Erfolga
  insert into _fs_soll
  select es.spiel, 'erfolg', es.familie || ':' || es.stufe, coalesce(f.punkte[es.stufe], 0), es.am
    from public.erfolg_stufen_erreicht es join public.erfolg_familien f on f.id = es.familie
   where es.user_id = p_user and coalesce(f.punkte[es.stufe], 0) > 0;
  delete from _fs_soll where punkte <= 0;

  delete from public.punkte_buchungen b
   where b.user_id = p_user
     and b.quelle <> 'antwort' -- 45-K7a: priznati odgovori starijih vožnji se više ne mogu ponovno izračunati – stavka ostaje
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$function$;

-- 77-06c fortschritt_fahrt: broj aktivnih igara iz igre; regio_ligen = 0, bez spoja na spiele
CREATE OR REPLACE FUNCTION public.fortschritt_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  j public.journeys;
  o public.daily_offers;
  u uuid;
  v_zone text;
  v_radar boolean; v_km numeric; v_proz numeric; v_roh numeric; v_station text;
  v_ids text[]; v_felder text[];
  v_start timestamptz; v_ende timestamptz;
  v_raketen integer; v_perfekt boolean;
  v_heimat text;
  v_ligen integer; v_n integer;
  z jsonb; v_tag date; v_akt integer;
  w jsonb;
begin
  if pk is null then return; end if;
  select * into j from public.journeys where id = p_journey;
  if not found or j.superseded_at is not null or j.hin_result is null then return; end if;
  u := j.owner_id;
  select heimat_station into v_heimat from public.profiles where id = u;
  if not found then return; end if;
  select * into o from public.daily_offers where id = j.daily_offer_id;
  v_zone := public.spiel_zone(o.igra);

  v_radar := coalesce((j.hin_result->>'radar')::boolean, false);
  v_km := coalesce((j.hin_result->>'km')::numeric, 0);
  v_proz := coalesce((j.hin_result->>'proz')::numeric, 0);
  v_roh := coalesce((j.hin_result->>'roh')::numeric, 0);
  v_station := j.hin_result->>'station';
  v_ids := case when jsonb_typeof(j.hin_result->'ids') = 'array'
                then array(select jsonb_array_elements_text(j.hin_result->'ids')) else '{}'::text[] end;
  v_ende := coalesce(j.hin_completed_at, now());
  v_start := coalesce(j.hin_started_at, v_ende);
  select count(*) filter (where a.vehicle = 'rakete')::int, count(*) >= 6 and count(*) = count(a.answer_index)
    into v_raketen, v_perfekt
    from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin';

  -- „großer Tag“: ovom vožnjom igrač je taj dan vozio u svim ligama (čita samo vožnje tog jednog dana)
  v_ligen := greatest((select count(*) from public.igre where aktiv)::int, 2);  -- 77-06c: aktivne igre
  select count(distinct o2.igra) into v_n
    from public.daily_offers o2
    join public.journeys q on q.daily_offer_id = o2.id and q.owner_id = u and q.superseded_at is null
   where o2.game_date = o.game_date and not coalesce((q.hin_result->>'radar')::boolean, false);

  -- 1) brojke za sve lige zajedno ('global')
  perform public.fs_plus(u, 'global', jsonb_build_object(
    'fahrten', case when not v_radar then 1 end,
    'ziele', case when not v_radar and v_station = j.destination then 1 end,
    'km', case when not v_radar and v_km > 0 then round(v_km) end,
    'raketen', case when not v_radar and v_raketen > 0 then v_raketen end,
    'perfekt', case when not v_radar and v_perfekt then 1 end,
    'geblitzt', case when v_radar then 1 end,
    'mitternacht', case when (v_start at time zone v_zone)::time >= time '23:55' or (v_start at time zone v_zone)::time < time '00:05' then 1 end,
    'fruehaufsteher', case when not v_radar and (v_ende at time zone v_zone)::time >= time '04:00' and (v_ende at time zone v_zone)::time < time '06:00' then 1 end,
    'punktlandung', case when not v_radar and v_station = j.destination and v_roh > 0 and v_roh <= v_km * 1.005 then 1 end,
    'knapp_daneben', case when not v_radar and v_station is distinct from j.destination and v_proz >= 95 then 1 end,
    'doppelrakete', case when not v_radar and v_raketen >= 2 then 1 end,
    'heimspiel', case when v_heimat is not null and j.origin = v_heimat then 1 end,
    'feiertag', case when to_char(o.game_date, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01') then 1 end,
    'grosser_tag', case when not v_radar and v_n = v_ligen then 1 end));

  if not v_radar then
    -- niz dana (sve lige): novi dan nastavlja niz ili počinje novi; isti dan (druga liga) ne mijenja ništa
    select zustand into z from public.fortschritt_stand where user_id = u and spiel = 'global';
    v_tag := (z->>'serie_tag')::date;
    v_akt := coalesce((z->>'serie_akt')::int, 0);
    if v_tag is null or o.game_date > v_tag then
      v_akt := case when v_tag = o.game_date - 1 then v_akt + 1 else 1 end;
      update public.fortschritt_stand st
         set zustand = st.zustand || jsonb_build_object('serie_tag', o.game_date, 'serie_akt', v_akt),
             werte = st.werte || jsonb_build_object('serie_max', greatest(coalesce((st.werte->>'serie_max')::int, 0), v_akt))
       where st.user_id = u and st.spiel = 'global';
    end if;

    -- 2) karta lige: nova polja se dodaju spremljenima; postoci iz spiel_felder (bez povijesti vožnji)
    insert into public.fortschritt_stand as st (user_id, spiel, werte, felder, aktualisiert)
    values (u, o.igra, '{}'::jsonb, v_ids, now())
    on conflict (user_id, spiel) do update set
      felder = array(select distinct x.id from unnest(st.felder || excluded.felder) as x(id)), aktualisiert = now()
    returning st.felder, st.zustand into v_felder, z;
    w := (
      with f as (select * from public.spiel_felder sf where sf.karta = public.spiel_karta(o.igra)),
           b as (select f.bl, bool_and(f.id = any (v_felder)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id = any (v_felder)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id = any (v_felder)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end,
        'bahnhoefe_n', (select count(*) from f where f.id = any (v_felder))));
    -- niz dana u ovoj ligi → svaki 7. dan niza Bahnpunkte „serie“
    v_tag := (z->>'serie_tag')::date;
    v_akt := coalesce((z->>'serie_akt')::int, 0);
    if v_tag is null or o.game_date > v_tag then
      v_akt := case when v_tag = o.game_date - 1 then v_akt + 1 else 1 end;
      z := jsonb_build_object('serie_tag', o.game_date, 'serie_akt', v_akt);
      if v_akt % 7 = 0 and coalesce((pk->>'serie_7')::int, 0) > 0 then
        insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
        values (u, o.igra, 'serie', o.igra || ':' || o.game_date, (pk->>'serie_7')::int, (o.game_date + time '12:00') at time zone v_zone)
        on conflict (user_id, spiel, quelle, ref) do nothing;
      end if;
    else
      z := '{}'::jsonb;
    end if;
    update public.fortschritt_stand st set werte = st.werte || w, zustand = st.zustand || z
     where st.user_id = u and st.spiel = o.igra;

    -- zajedno iz liga: kolodvori u svim ligama, cijela savezna zemlja, cijela karta, broj Regio liga (najviše nekoliko redaka igrača)
    update public.fortschritt_stand g
       set werte = g.werte || (select jsonb_build_object(
                     'bahnhoefe_alle', coalesce(sum((s.werte->>'bahnhoefe_n')::int), 0),
                     'laender_ganz_max', coalesce(max(case when (s.werte->>'laender_ganz')::int > 0 then 1 else 0 end), 0),
                     'karte_komplett', count(*) filter (where (s.werte->>'flaeche_proz')::numeric >= 99.95),
                     'regio_ligen', 0)  -- 77-06c: Regio više ne postoji
                     from public.fortschritt_stand s
                    where s.user_id = u and s.spiel <> 'global')
     where g.user_id = u and g.spiel = 'global';
  end if;

  -- 3) lige igrača (trenutno stanje) – tu se osvježi i broj suigrača koji su ušli u njegove lige
  perform public.fs_liga_werte(u);

  -- 4) Bahnpunkte ove vožnje (jednom; kasniji preračun vožnje ih ne mijenja)
  if not v_radar then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    select u, o.igra, x.quelle, j.id::text, x.punkte, v_ende
      from (values ('fahrt', case when v_km > 0 then round(v_km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int else 0 end),
                   ('ziel', case when v_station = j.destination then coalesce((pk->>'ziel')::int, 0) else 0 end),
                   ('rakete', v_raketen * coalesce((pk->>'rakete')::int, 0))) as x(quelle, punkte)
     where x.punkte > 0
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;

  perform public.fs_stufen(u);
end;
$function$;

-- 77-06c partner_bericht: spiel_name iz igre
CREATE OR REPLACE FUNCTION public.partner_bericht(p_id text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  b public.sponsor_buchungen;
  v_heute date := public.game_today();
  v_bis date;
  v_tage jsonb;
  v_fahrt integer; v_start integer; v_klicks integer;
  v_sp_fahrt integer; v_sp_start integer; v_sp_alle integer;
  v_wochen integer;
begin
  select * into b from public.sponsor_buchungen where id = p_id;
  if not found then raise exception 'partner:unbekannt'; end if;
  if b.abschluss is not null then return b.abschluss; end if;
  v_bis := least(b.bis, v_heute);
  v_wochen := ceil((b.bis - b.von + 1) / 7.0)::integer;

  with tage as (
    select g::date as d from generate_series(b.von, greatest(v_bis, b.von), interval '1 day') g where g::date <= v_bis
  ), f as (
    select t.d,
           coalesce(case when t.d < v_heute - 1
                         then (select s.anzeigen from public.statistik_fahrzeug_tag s where s.datum = t.d and s.spiel = b.spiel and s.fahrzeug = b.fahrzeug)
                         else (select w.anzeigen from public.statistik_fahrzeuge_werte(t.d) w where w.spiel = b.spiel and w.fahrzeug = b.fahrzeug) end, 0) as fahrt,
           coalesce(case when t.d < v_heute - 1
                         then (select s.spieler from public.statistik_start_tag s where s.datum = t.d and s.spiel = b.spiel)
                         else (select w.spieler from public.statistik_start_werte(t.d) w where w.spiel = b.spiel) end, 0) as start,
           coalesce((select k.anzahl from public.sponsor_klicks k where k.buchung_id = b.id and k.datum = t.d), 0) as klicks
      from tage t
  )
  select coalesce(jsonb_agg(jsonb_build_object('datum', d, 'fahrt', fahrt, 'start', start, 'klicks', klicks) order by d), '[]'::jsonb),
         coalesce(sum(fahrt), 0), coalesce(sum(start), 0), coalesce(sum(klicks), 0)
    into v_tage, v_fahrt, v_start, v_klicks
    from f;

  -- doseg kroz cijelo razdoblje (različiti igrači)
  -- 45-K7e: igrači koji su vozilo zakupa vidjeli u vožnji = retci partner_spieler (upis pri kraju vožnje) – odgovori razdoblja se ne čitaju
  with fahrer as (
    select ps.user_id as u from public.partner_spieler ps where ps.buchung_id = b.id
  ), starter as (
    select distinct s.user_id as u from public.partner_start s where s.spiel = b.spiel and s.datum between b.von and v_bis
  )
  select (select count(*) from fahrer), (select count(*) from starter),
         (select count(*) from (select u from fahrer union select u from starter) x)
    into v_sp_fahrt, v_sp_start, v_sp_alle;

  return jsonb_build_object(
    'id', b.id, 'name', b.name, 'url', b.url, 'spiel', b.spiel,
    'spiel_name', coalesce((select i.naziv from public.igre i where i.kod = b.spiel), b.spiel),  -- 77-06c: naziv iz igre
    'fahrzeug', b.fahrzeug, 'logo', b.logo, 'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis, 'wochen', v_wochen,
    'storniert', b.storniert, 'test', b.test, 'notiz', b.notiz,
    'stand', v_bis, 'laeuft', b.bis >= v_heute,
    'tage', v_tage,
    'fahrt', v_fahrt, 'start', v_start, 'gesamt', v_fahrt + v_start, 'klicks', v_klicks,
    'spieler_fahrt', v_sp_fahrt, 'spieler_start', v_sp_start, 'spieler', v_sp_alle,
    'preis_woche', b.preis_woche, 'tkp', b.tkp, 'garantie', b.garantie,
    'betrag_fest', case when b.preis_woche is not null then round(b.preis_woche * v_wochen, 2) end,
    'betrag_tkp', case when b.tkp is not null then round(b.tkp * (v_fahrt + v_start) / 1000.0, 2) end,
    'fehlend', case when b.garantie is not null then greatest(b.garantie - (v_fahrt + v_start), 0) end);
end;
$function$;

-- 77-06c sprachen_einstellen: izbor igara provjeren prema aktivnim igrama
CREATE OR REPLACE FUNCTION public.sprachen_einstellen(p_ui text, p_spiele text[])
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_ui text := nullif(btrim(coalesce(p_ui, '')), '');
  v_spiele text[];
begin
  if v_uid is null then raise exception 'konto:nicht_angemeldet' using errcode = 'P0001'; end if;
  if v_ui is not null and v_ui !~ '^[a-z]{2}-[A-Z]{2}$' then
    raise exception 'sprache:ui_ungueltig' using errcode = 'P0001';
  end if;
  -- bez ponavljanja, redoslijed kako je igrač poslao
  v_spiele := array(select z.x from (select u.x, min(u.o) as o from unnest(coalesce(p_spiele, '{}')) with ordinality as u(x, o) group by u.x) z order by z.o);
  if cardinality(v_spiele) > 3 then
    raise exception 'sprache:zu_viele' using errcode = 'P0001', detail = json_build_object('n', 3)::text;
  end if;
  if exists (select 1 from unnest(v_spiele) as u(x)
              where not exists (select 1 from public.igre i where i.kod = u.x and i.aktiv)) then  -- 77-06c: aktivne igre
    raise exception 'sprache:spiel_unbekannt' using errcode = 'P0001';
  end if;
  update public.profiles
     set ui_sprache = v_ui, spiele = nullif(v_spiele, '{}')
   where id = v_uid;
  return jsonb_build_object('ui_sprache', v_ui, 'spiele', to_jsonb(public.meine_spiele(v_uid)));
end;
$function$;

-- 77-06c startseite_gesehen: igra provjerena u igre
CREATE OR REPLACE FUNCTION public.startseite_gesehen(p_spiel text, p_geraet text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.partner_zaehlt(v_uid) then return; end if;
  if not exists (select 1 from public.profiles p where p.id = v_uid) then return; end if;
  if not exists (select 1 from public.igre i where i.kod = p_spiel) then return; end if;  -- 77-06c: igra
  insert into public.partner_start (datum, spiel, user_id, geraet, stunde)
  values (public.game_today(p_spiel), p_spiel, v_uid, case when p_geraet = 'mobil' then 'mobil' else 'desktop' end,
          extract(hour from now() at time zone public.spiel_zone(p_spiel))::smallint)
  on conflict do nothing;
end;
$function$;

-- 77-06c ui_sprache_von: pričuvni jezik sučelja = jezici.ui_sprache prve igre
CREATE OR REPLACE FUNCTION public.ui_sprache_von(p_user uuid)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce((select p.ui_sprache from public.profiles p where p.id = p_user),
                  -- 77-06c: jezik sučelja koji odgovara jeziku prve igre
                  (select j.ui_sprache from public.igre i join public.jezici j on j.kod = i.jezik where i.kod = (public.meine_spiele(p_user))[1]),
                  public.erfolg_basis_sprache())
$function$;

-- 77-06c recht: 'spiel' uvijek true (nema premium igara ni Regio); abo/probe ostaju
CREATE OR REPLACE FUNCTION public.recht(p_user uuid, p_was text, p_spiel text DEFAULT NULL::text)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select case p_was
    when 'fahrtenbuch' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe', 'fahrtenbuch_archive'))
    -- 77-06c: nema premium igara ni Regio – svaka igra je otvorena
    when 'spiel' then true
    when 'premium' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe'))
    when 'abo' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key = 'abo')
    else false
  end;
$function$;

-- 77-06c mein_status: bez premium igara i Regio: regio/heimat_regio null, spiele/regio_offen prazni
CREATE OR REPLACE FUNCTION public.mein_status()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with u as (select (select auth.uid()) as id),
  konto as (
    select coalesce(not au.is_anonymous and au.email is not null, false) as angemeldet
    from u left join auth.users au on au.id = u.id
  ),
  abo as (
    select e.* from public.entitlements e, u
    where e.user_id = u.id and e.entitlement_key = 'abo'
    order by (e.status in ('active', 'grace') and (e.ends_at is null or e.ends_at > now())) desc, e.updated_at desc
    limit 1
  ),
  probe as (select e.* from public.entitlements e, u where e.user_id = u.id and e.entitlement_key = 'probe' limit 1)
  select jsonb_build_object(
    'angemeldet', (select angemeldet from konto),
    'abo', (select jsonb_build_object(
              'status', a.status, 'plan', a.plan, 'bis', a.ends_at, 'gekuendigt_zum', a.cancel_at,
              'aktiv', a.status in ('active', 'grace') and (a.ends_at is null or a.ends_at > now()),
              'quelle', a.source)
            from abo a),
    'probe', (select jsonb_build_object(
                'regio', null, 'seit', p.starts_at, 'bis', p.ends_at,
                'aktiv', p.status in ('active', 'grace') and (p.ends_at is null or p.ends_at > now()))
              from probe p),
    'probe_moeglich', (select angemeldet from konto)
                      and not exists (select 1 from probe)
                      and not public.recht((select id from u), 'premium'),
    'heimat', (select coalesce(heimat_region, heimat_station) from public.profiles, u where profiles.id = u.id),
    'heimat_regio', null,   -- 77-06c: Regio više ne postoji (ključevi ostaju)
    'fahrtenbuch', public.recht((select id from u), 'fahrtenbuch'),
    'premium', public.recht((select id from u), 'premium'),
    'spiele', '[]'::jsonb,        -- 77-06c: nema premium igara
    'regio_offen', '[]'::jsonb    -- 77-06c: nema Regio liga
  );
$function$;

-- 77-06c meine_spiele: igre igrača provjerene prema aktivnim igrama
CREATE OR REPLACE FUNCTION public.meine_spiele(p_user uuid)
 RETURNS text[]
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(
    (select array_agg(u.x order by u.o)
       from unnest((select p.spiele from public.profiles p where p.id = p_user)) with ordinality as u(x, o)
      where exists (select 1 from public.igre i where i.kod = u.x and i.aktiv)),  -- 77-06c: aktivne igre
    array[public.standard_spiel()])
$function$;

-- 77-06c admin_antworten_tag: jedan set pitanja dana (full_day), sve vožnje dana; p_zielgruppe se zanemaruje
CREATE OR REPLACE FUNCTION public.admin_antworten_tag(p_datum date, p_spiel text DEFAULT 'de'::text, p_sprache text DEFAULT NULL::text, p_zielgruppe text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_offer bigint;
  v_fragen jsonb;
  v_l text := nullif(left(lower(p_sprache), 2), '');
  r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  -- 77-06c: dan igre ima jedan set pitanja (full_day); p_zielgruppe se zanemaruje, ključevi zielgruppe/gruppen ostaju prazni
  select o.id, c.full_day->'fragen' into v_offer, v_fragen
    from public.daily_offers o
    join public.daily_offer_content c on c.daily_offer_id = o.id
   where o.igra = p_spiel and o.game_date = p_datum;
  if v_offer is null then
    return jsonb_build_object('datum', p_datum, 'fahrten', 0, 'zielgruppe', null, 'gruppen', '[]'::jsonb, 'sprachen', '[]'::jsonb, 'fragen', '[]'::jsonb);
  end if;
  v_fragen := coalesce(v_fragen, '[]'::jsonb);

  with
  j0 as (select id, public.fahrt_sprache(sprache, p_spiel) l from public.journeys
          where daily_offer_id = v_offer and superseded_at is null and hin_completed_at is not null), -- 77-06c: sve vožnje dana
  j as (select id from j0 where v_l is null or l = v_l),
  ja as (select x.journey_id, x.position, x.question_id, x.raw_answer, x.normalized, x.canonical, x.attempts
           from public.journey_answers x join j on j.id = x.journey_id
          where x.direction = 'hin'),
  nt as (select question_id, sum(n_total)::int n_total from public.frage_zaehler_sprache
          where daily_offer_id = v_offer and direction = 'hin' and (v_l is null or sprache = v_l)
          group by question_id),
  st as (select s.question_id, s.canonical, sum(s.n)::int n,
                round(sum(s.n)::numeric / greatest(max(nt.n_total), 1), 5) share
           from public.answer_daily_stats s
           left join nt on nt.question_id = s.question_id
          where s.daily_offer_id = v_offer and s.direction = 'hin' and (v_l is null or s.sprache = v_l)
          group by s.question_id, s.canonical),
  -- nepriznato: konačni upis bez priznanja i krivi pokušaji (bez dvostrukog brojanja u istom polju)
  fu as (select distinct on (ja.journey_id, ja.position, u.norm) ja.question_id, u.norm, u.text
           from ja
           cross join lateral (
             select coalesce(nullif(v->>'norm', ''), lower(btrim(v->>'text'))) norm, v->>'text' text
               from jsonb_array_elements(coalesce(ja.attempts, '[]'::jsonb)) v
              where btrim(coalesce(v->>'text', '')) <> ''
             union all
             select ja.normalized, ja.raw_answer where ja.canonical is null and btrim(ja.raw_answer) <> ''
           ) u),
  fr as (select e.ord::int pos, e.f from jsonb_array_elements(v_fragen) with ordinality e(f, ord))
  select jsonb_build_object(
    'datum', p_datum,
    'sprache', v_l,
    'zielgruppe', null,
    'gruppen', '[]'::jsonb,
    'fahrten', (select count(*) from j),
    'sprachen', (select coalesce(jsonb_agg(jsonb_build_object('sprache', x.l, 'fahrten', x.n) order by x.n desc), '[]'::jsonb)
                   from (select l, count(*) n from j0 group by l) x),
    'fragen', coalesce(jsonb_agg(jsonb_build_object(
      'pos', fr.pos,
      'id', fr.f->>'id',
      'frage', fr.f->>'frage',
      'bereich', fr.f->>'bereich',
      'n_total', coalesce((select nt.n_total from nt where nt.question_id = fr.f->>'id'), 0),
      'antworten', (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'n', a->>'n', 'k', a->>'k', 's', (a->>'s')::numeric, 'j', a ? 'j',
                 'anzahl', coalesce(st.n, 0), 'anteil', st.share)
               order by coalesce(st.n, 0) desc, (a->>'s')::numeric), '[]'::jsonb)
          from jsonb_array_elements(fr.f->'antworten') a
          left join st on st.question_id = fr.f->>'id' and st.canonical = a->>'n'),
      'extra', (
        select coalesce(jsonb_agg(jsonb_build_object('n', st.canonical, 'anzahl', st.n, 'anteil', st.share)
               order by st.n desc), '[]'::jsonb)
          from st
         where st.question_id = fr.f->>'id' and st.n > 0
           and not exists (select 1 from jsonb_array_elements(fr.f->'antworten') a where a->>'n' = st.canonical)),
      'falsch', (
        select coalesce(jsonb_agg(jsonb_build_object('text', w.text, 'anzahl', w.anzahl)
               order by w.anzahl desc, w.text), '[]'::jsonb)
          from (select min(fu.text) text, count(*) anzahl
                  from fu
                 where fu.question_id = fr.f->>'id'
                 group by fu.norm
                 order by count(*) desc, min(fu.text)
                 limit 100) w),
      'leer', (select count(*) from ja where ja.question_id = fr.f->>'id' and btrim(ja.raw_answer) = '')
    ) order by fr.pos), '[]'::jsonb))
  into r
  from fr;
  return r;
end;
$function$;

-- 77-06c admin_bestand: popis igara iz igre, bez spiel_haupt; art = haupt
CREATE OR REPLACE FUNCTION public.admin_bestand(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_katalog jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  -- Katalog (jedan za glavnu igru; po igri kad stigne drugi jezik / druga karta)
  select jsonb_build_object(
           'gesamt', count(*) filter (where f.aktiv),
           'bereit', count(*) filter (where f.aktiv and f.status = 'bereit' and f.freigabe),
           'je_stufe', coalesce((select jsonb_object_agg(x.stufe, x.n) from (
                         select coalesce(s.stufe, 'mittel') as stufe, count(*) as n
                           from public.katalog_fragen k left join public.katalog_stufen s on s.kat_id = k.kat_id
                          where k.aktiv and k.status = 'bereit' and k.freigabe group by 1) x), '{}'::jsonb))
    into v_katalog
    from public.katalog_fragen f;

  return jsonb_build_object(
    'heute', v_heute,
    'spiele', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', s.id, 'name', s.name, 'art', 'haupt', 'aktiv', s.aktiv,
               'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = s.id and o.status <> 'draft'),
               'tage_voraus', (select count(*) from public.daily_offers o where o.igra = s.id and o.status <> 'draft' and o.game_date > v_heute),
               'entwuerfe', (select count(*) from public.daily_offers o where o.igra = s.id and o.status = 'draft' and o.game_date >= v_heute),
               'tage_gesamt', (select count(*) from public.daily_offers o where o.igra = s.id and o.status <> 'draft'),
               'naechste', coalesce((select jsonb_agg(jsonb_build_object('datum', x.game_date, 'tag', x.day_no, 'stationen', to_jsonb(x.stations),
                                                                       'status', x.status::text) order by x.game_date)
                                      from (select o.game_date, o.day_no, o.stations, o.status from public.daily_offers o
                                             where o.igra = s.id and o.game_date >= v_heute
                                             order by o.game_date limit 10) x), '[]'::jsonb),
               'duell', coalesce((select jsonb_agg(jsonb_build_object('bereich', d.bereich, 'aktiv', d.aktiv, 'test', d.test, 'nie', d.nie) order by d.bereich)
                                   from (select f.bereich,
                                                count(*) filter (where f.aktiv and not f.test) as aktiv,
                                                count(*) filter (where f.test) as test,
                                                count(*) filter (where f.aktiv and not f.test and f.gespielt = 0) as nie
                                           from public.duell_fragen f where f.edition = 'ed_02' and public.duell_quelle_jezik(f.zielgruppe) = public.spiel_sprache(s.id) group by f.bereich) d), '[]'::jsonb), -- 77-06c: duel po jeziku igre
               -- 63-08: rezerva iz baze
               'katalog', v_katalog || jsonb_build_object(
                            -- 77-06c: paketi jezika igre (iz njezinih izvora) i koliko ih je u rasporedu
                            'pakete', (select count(*) from public.pakete p join public.igre ig on ig.kod = s.id where p.jezik = ig.jezik
                                         and exists (select 1 from jsonb_array_elements(ig.quellen) q where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)),
                            'pakete_frei', (select count(*) from public.pakete p join public.igre ig on ig.kod = s.id where p.jezik = ig.jezik
                                         and exists (select 1 from jsonb_array_elements(ig.quellen) q where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)
                                         and not exists (select 1 from public.daily_offers o where o.igra = s.id and o.paket = p.kod))))
             order by s.reihenfolge, s.id)
        -- 77-06c: igre (bez podigara); s.id / s.name = kod / naziv igre
        from (select i.kod as id, i.naziv as name, i.aktiv, i.reihenfolge from public.igre i) s
       where public.admin_spiel_erlaubt(s.id)
         and (p_spiel is null or p_spiel = '' or s.id = p_spiel)), '[]'::jsonb),
    'regeln', coalesce((select jsonb_object_agg(x.kind, x.n) from (select r.kind::text as kind, count(*) as n from public.answer_rules r group by 1) x), '{}'::jsonb));
end;
$function$;

-- 77-06c admin_izdanja_pregled: zadani izvor iz prve aktivne igre; igre po izvoru iz igre.quellen
CREATE OR REPLACE FUNCTION public.admin_izdanja_pregled()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  -- 77-06c: zadani izvor = izvor prve aktivne igre (umjesto glavne ciljne skupine)
  v_haupt text := (select i.quellen->0->>'quelle' from public.igre i where i.aktiv order by i.reihenfolge, i.nr limit 1);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen()),
    -- 75-06b: duel po ciljnoj skupini (ed_01 bez skupine = glavna skupina igre); tekst na jeziku skupine
    d_q as (
      select coalesce(f.zielgruppe, v_haupt) as zg, f.edition, f.id, f.aktiv
        from public.duell_fragen f
    ),
    d_n as (
      select q.zg, q.edition, count(*)::int as fragen, (count(*) filter (where q.aktiv))::int as aktiv, count(t.code)::int as mit_text
        from d_q q
        left join public.zielgruppen z on z.id = q.zg
        left join public.duell_texte t on t.code = q.id and t.sprache = z.sprache and coalesce(btrim(t.text), '') <> ''
       group by q.zg, q.edition
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv,
                 -- 77-06c: igre kojima je ovaj izvor u quellen
                 'spiele', coalesce((select jsonb_agg(i.kod order by i.kod) from public.igre i
                                      where exists (select 1 from jsonb_array_elements(i.quellen) q where q->>'quelle' = z.id)), '[]'::jsonb),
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
$function$;

-- 77-06c reisen_fragen: uvijek pitanja dana (full_day), jezik odgovora = jezik igre; p_sprache se zanemaruje
CREATE OR REPLACE FUNCTION public.reisen_fragen(p_offer bigint, p_mit_stat boolean, p_sprache text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  with k as (select public.reisen_konst() as c),
  -- 77-06c: dan igre ima jedan set pitanja (full_day, već na jeziku igre); p_sprache se zanemaruje.
  -- Najčešći odgovori među igračima jezika igre (jezik sučelja igre, 2 slova: at → de-AT → de).
  zg as (
    select (select left(coalesce(j.ui_sprache, i.jezik), 2)
              from public.daily_offers o
              join public.igre i on i.kod = o.igra
              join public.jezici j on j.kod = i.jezik
             where o.id = p_offer) as sprache
  ),
  tag as (
    select coalesce(c.full_day -> 'fragen', c.full_day -> 'hin', '[]'::jsonb) as fr
      from public.daily_offer_content c
     where c.daily_offer_id = p_offer
  ),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(tag.fr) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer and z.n_total > 0
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  quote as (
    select z.direction::text as dir, z.question_id, z.n_total, z.treffer
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', al.q ->> 'frage',
      'grenzen', al.q ->> 'grenzen',
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'antwort', coalesce(public.katalog_antwort_text(s.antwort_kod, zg.sprache, al.q ->> 'id'), s.canonical),
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and st.sprache = zg.sprache
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    cross join zg
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$function$;

-- 77-06c anzeige_sprache: jezik izabrane igre (profiles.igra) umjesto ciljne skupine
CREATE OR REPLACE FUNCTION public.anzeige_sprache()
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  -- 77-06c: jezik izabrane igre (preko jezika sučelja: at → de-AT → de), pa jezik sadržaja / sučelja
  select left(coalesce((select coalesce(j.ui_sprache, i.jezik) from public.profiles p join public.igre i on i.kod = p.igra
                          join public.jezici j on j.kod = i.jezik where p.id = (select auth.uid())),
                       (select p.inhalt_sprache from public.profiles p where p.id = (select auth.uid())),
                       public.ui_sprache_von((select auth.uid()))), 2);
$function$;

-- admin_ed_entfernen: paketi su u tablici pakete (77-05)
CREATE OR REPLACE FUNCTION public.admin_ed_entfernen(p_zielgruppe text, p_edition text, p_codes text[])
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_code text;
  v_kat text;
  v_n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  foreach v_code in array coalesce(p_codes, '{}') loop
    select kat_id into v_kat from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = v_code;
    if v_kat is null then raise exception 'editor:nicht_gefunden'; end if;
    if not exists (select 1 from public.katalog_fragen where code = v_code and zielgruppe <> p_zielgruppe) then
      raise exception 'editor:jedina_skupina';
    end if;
    if exists (select 1 from public.katalog_objave where zielgruppe = p_zielgruppe and edition = p_edition and code = v_code)
       or exists (select 1 from public.journey_answers where question_id = v_kat)
       or exists (select 1 from public.pakete where v_kat = any (fragen)) then
      raise exception 'editor:u_igri';
    end if;
  end loop;
  delete from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = any (p_codes);
  get diagnostics v_n = row_count;
  if v_n > 0 then
    perform public.katalog_stufen_aktualisieren();
    perform public.admin_protokoll_schreiben('ed_entfernt', null, p_zielgruppe || ' ' || p_edition, jsonb_build_object('codes', p_codes, 'n', v_n));
  end if;
  return v_n;
end;
$function$;

-- katalog_kat_id_umschreiben: paketi su u tablici pakete (77-05)
CREATE OR REPLACE FUNCTION public.katalog_kat_id_umschreiben(p_alt text, p_neu text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return; end if;
  update public.journey_answers       set question_id = p_neu where question_id = p_alt;
  update public.answer_daily_stats    set question_id = p_neu where question_id = p_alt;
  update public.answer_reviews        set question_id = p_neu where question_id = p_alt;
  update public.answer_rules          set question_id = p_neu where question_id = p_alt;
  update public.frage_zaehler         set question_id = p_neu where question_id = p_alt;
  update public.frage_zaehler_sprache set question_id = p_neu where question_id = p_alt;
  update public.gruppen_antworten     set frage_id    = p_neu where frage_id    = p_alt;
  delete from public.katalog_stufen where kat_id = p_alt;
  update public.pakete set fragen = array_replace(fragen, p_alt, p_neu) where p_alt = any (fragen);
  update public.daily_offers        set public_day = replace(public_day::text, '"' || p_alt || '"', '"' || p_neu || '"')::jsonb where public_day::text like '%"' || p_alt || '"%';
  update public.daily_offer_content set full_day   = replace(full_day::text,   '"' || p_alt || '"', '"' || p_neu || '"')::jsonb where full_day::text   like '%"' || p_alt || '"%';
  update public.spieler_wissen      set listen     = replace(listen::text,     '"' || p_alt || '"', '"' || p_neu || '"')::jsonb where listen::text     like '%"' || p_alt || '"%';
end;
$function$;


-- ---------- 77-06e: brisanje starog modela ----------
-- funkcije starog modela (stari plan dana, spiele + zielgruppen, skupina igrača, Regio) – sve inačice po imenu
do $$
declare r record;
begin
  for r in select p.oid::regprocedure as f from pg_proc p where p.pronamespace = 'public'::regnamespace and p.proname = any (array[
    'tage_gruppe', 'tage_gruppe_zg', 'tag_gruppe_waehlen', 'tag_gruppe_speichern', 'tag_gruppe_erstellen', 'plan_rechnen', 'admin_plan_anwenden', 'admin_plan_stand', 'admin_plan_pruefen', 'admin_plan_tage', 'admin_plan_vorschau', 'pakete_ersetzen', 'pakete_erzeugen', 'admin_trassen_liste', 'admin_generator_stand', 'admin_spiel_speichern', 'admin_spiel_neu', 'admin_gruppen_luecken', 'admin_zielgruppen_bereit', 'haupt_zielgruppe', 'spieler_zielgruppe', 'zielgruppe_waehlen', 'zielgruppe_merken', 'inhalt_sprache_setzen', 'heimat_regio', 'regio_offen']) loop
    execute 'drop function ' || r.f;
  end loop;
end $$;


drop table if exists public.daily_offer_gruppe_content;
drop table if exists public.daily_offer_gruppe;
drop table if exists public.tag_trassen;
drop table if exists public.tag_pakete;
drop table if exists public.spiel_zielgruppen;
drop table if exists public.bahnhof_land;
alter table public.profiles drop column if exists zielgruppe;
alter table public.spiele drop constraint if exists spiele_haupt_fkey;
drop table if exists public.spiele;

commit;
