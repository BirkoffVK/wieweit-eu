-- 91-02 / 91-03 (Kresimir 15. 12. 2026, Sprint 91): duel bez traženja – red čekanja završenih duela; klasični duel s temama na početku.
-- Dokument: A_Doku/AC_Sprint/Sprint-91/91_Sprint_Duel_red_cekanja.md (O1–O10).

-- ---------- parametri ----------
insert into public.fahrschein_einstellungen (schluessel, wert, typ, bereich, reihenfolge, standard, hinweis) values
  ('duel_fragen_tema', '5', 'zahl', 'duell', 88, '5', 'Klasični duel: pitanja po temi (3 teme × 5 = 15 pitanja)')
on conflict (schluessel) do nothing;
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.es_h_duel_fragen_tema', 'hr-HR', to_jsonb('Klasični duel: pitanja po temi (3 teme × 5 = 15 pitanja)'::text), 'import'),
  ('admin', 'admin.es_h_duel_fragen_tema', 'en-GB', to_jsonb('Classic duel: questions per topic (3 topics × 5 = 15 questions)'::text), 'import')
on conflict do nothing;

-- ---------- novi stupci: broj rundi duela, teme izabrane na početku ----------
alter table public.duelle add column if not exists runden_n smallint not null default 5;
alter table public.duelle add column if not exists themen_vorab boolean not null default false;
alter table public.duelle alter column themen_vorab set default true;   -- svi novi dueli: teme na početku (stari ostaju po rundama)

-- 91-02: više duela u redu po igraču (prije 1 otvoreni); granica ostaje „gleichzeitig“
create or replace function public.duell_konst()
 returns jsonb
 language sql
 immutable
as $function$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'zeitlimit', true,                                    -- odluka Kresimira 23. 11. 2026 (2.): 20 s po pitanju, bez odgovora = netočno
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 5,                                       -- 91-02: red čekanja – više vlastitih duela u redu
    'gaeste', true,                                       -- odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač)
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'rangliste_min', 10,                                  -- Sprint 37-01: ljestvica svih igrača od 10 završenih duela (ne mijenja rang)
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$function$;

-- O8: duel u redu čeka dan pokretanja i sljedeći dan (pokrenut 15. → briše se 16. u 24:00, ponoć po danu igre)
create or replace function public.duell_red_frist()
 returns timestamptz
 language sql
 stable security definer
 set search_path to 'public'
as $function$
  select (date_trunc('day', now() at time zone public.standard_zone())
          + make_interval(days => coalesce(nullif(public.fs_wert('duel_red_dani'), 0), 2))) at time zone public.standard_zone();
$function$;

-- ---------- istek: otvoreni duel bez protivnika se nakon roka briše (prvo status abgelaufen → Fahrschein se vraća) ----------
create or replace function public.duell_ablauf()
 returns integer
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  n integer;
  m integer;
begin
  -- istekao rok poteza / izazova / otvorenog duela → poništen (bez rezultata, bez ranga)
  update public.duelle set status = 'abgelaufen', am_zug = null, beendet = now()
   where status in ('angefragt', 'offen', 'laeuft') and frist < now();
  get diagnostics n = row_count;
  -- nasumični par nije potvrđen na vrijeme
  update public.duelle set status = 'abgebrochen', beendet = now()
   where status = 'angebot' and angebot_bis < now();
  get diagnostics m = row_count;
  -- 91-02 (O8): duel iz reda čekanja koji nitko nije prihvatio – briše se (Fahrschein je vraćen pri promjeni statusa)
  delete from public.duell_antworten a using public.duelle d
   where a.duell_id = d.id and d.art = 'offen' and d.spieler_b is null and d.status = 'abgelaufen';
  delete from public.duelle where art = 'offen' and spieler_b is null and status = 'abgelaufen';
  -- par otpao (odbijen / istekao) → traži dalje; par je već krenuo i završio → redak traženja je star, briše se
  delete from public.duell_suche s
   where angebot is not null and exists (select 1 from public.duelle d where d.id = s.angebot and d.status not in ('angebot', 'laeuft', 'abgebrochen'));
  update public.duell_suche s set angebot = null
   where angebot is not null and not exists (select 1 from public.duelle d where d.id = s.angebot and d.status in ('angebot', 'laeuft'));
  delete from public.duell_suche where zuletzt_da < now() - interval '2 minutes';
  return n + m;
end;
$function$;

-- ---------- novi duel (bez traženja): autor odmah igra; kad završi, duel čeka u redu ----------
create or replace function public.duell_offen_erstellen()
 returns uuid
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  v_uid uuid := public.duell_uid();
  v_id uuid;
begin
  perform public.duell_ablauf();
  perform public.duell_suche_beenden();
  if (select count(*) from public.duelle where spieler_a = v_uid and status = 'offen' and spieler_b is null)
     >= (public.duell_konst()->>'offen_max')::int then
    raise exception 'duell:offen_schon' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  insert into public.duelle (art, spieler_a, status, am_zug, frist, themen_vorab)
  values ('offen', v_uid, 'offen', v_uid, public.duell_red_frist(), true)   -- 91-02: rok = kraj sljedećeg dana (O8)
  returning id into v_id;
  return v_id;
end;
$function$;

-- ---------- red čekanja: 3 najstarija završena duela (O3) ----------
create or replace function public.duell_red()
 returns jsonb
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  v_uid uuid := public.duell_uid();
  v_jezik text := public.spieler_duell_jezik(public.duell_uid());
begin
  perform public.duell_ablauf();
  return coalesce((
    select jsonb_agg(jsonb_build_object('id', y.id, 'name', public.anzeige_name(y.spieler_a), 'variante', y.variante) order by y.erstellt)
      from (select distinct on (x.spieler_a) x.id, x.spieler_a, x.variante, x.erstellt   -- jedan duel po autoru (najstariji)
              from public.duelle x
             where x.art = 'offen' and x.status = 'offen' and x.spieler_b is null and x.am_zug is null   -- autor je završio (O4)
               and x.frist > now() and x.link_code is null
               and x.spieler_a <> v_uid and not public.duell_blockiert(v_uid, x.spieler_a)
               and coalesce(x.jezik, public.spieler_duell_jezik(x.spieler_a)) = v_jezik
               and not exists (select 1 from public.duelle z
                                where z.status in ('angefragt', 'angebot', 'laeuft')
                                  and least(z.spieler_a, z.spieler_b) = least(v_uid, x.spieler_a)
                                  and greatest(z.spieler_a, z.spieler_b) = greatest(v_uid, x.spieler_a))
             order by x.spieler_a, x.erstellt) y
     order by y.erstellt
     limit 3), '[]'::jsonb);
end;
$function$;

create or replace function public.duell_red_prihvatiti(p_duell uuid)
 returns uuid
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
begin
  perform public.duell_ablauf();
  perform public.duell_grenze_pruefen(v_uid);
  select * into d from public.duelle x
   where x.id = p_duell and x.art = 'offen' and x.status = 'offen' and x.spieler_b is null and x.am_zug is null
     and x.frist > now() and x.spieler_a <> v_uid
   for update skip locked;                                   -- jedan duel = jedan protivnik
  if d.id is null then
    raise exception 'duell:red_weg' using errcode = 'P0001';
  end if;
  update public.duelle set spieler_b = v_uid, status = 'laeuft', am_zug = v_uid,
         frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
   where id = p_duell;
  return p_duell;
end;
$function$;

-- ---------- klasični duel: teme na početku (O6) ----------
-- teme jezika duela s dovoljno pitanja
create or replace function public.duell_themen(p_duell uuid)
 returns jsonb
 language sql
 stable security definer
 set search_path to 'public'
as $function$
  with d as (select coalesce(x.jezik, public.spiel_sprache(public.standard_spiel())) dj from public.duelle x where x.id = p_duell),
       z as (select z.id from public.zielgruppen z, d where public.duell_quelle_jezik(z.id) = d.dj)
  select coalesce(jsonb_agg(t order by t), '[]'::jsonb) from (
    select coalesce(f.thema, f.bereich) t from public.duell_fragen f
     where f.aktiv and f.zielgruppe in (select id from z)
     group by 1
    having count(*) >= 3 * coalesce(nullif(public.fs_wert('duel_fragen_tema'), 0), 5)) x;
$function$;

create or replace function public.duell_themen_waehlen(p_duell uuid, p_themen text[])
 returns jsonb
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_n int := coalesce(nullif(public.fs_wert('duel_teme'), 0), 3);
  v_q int := coalesce(nullif(public.fs_wert('duel_fragen_tema'), 0), 5);
  v_t text[];
  v_fragen text[];
  v_stufe int;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or d.spieler_a is distinct from v_uid then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  if d.variante <> 'klassisch' or not d.themen_vorab or d.status not in ('laeuft', 'offen') or d.am_zug is distinct from v_uid
     or exists (select 1 from public.duell_antworten a where a.duell_id = p_duell) then
    raise exception 'duell:kein_gebiet' using errcode = 'P0001';
  end if;
  select array_agg(x order by o) into v_t from (
    select x, min(o) o from unnest(coalesce(p_themen, '{}')) with ordinality u(x, o)
     where x in (select jsonb_array_elements_text(public.duell_themen(p_duell))) group by x) s;
  if coalesce(cardinality(v_t), 0) <> v_n then
    raise exception 'duell:themen_anzahl' using errcode = 'P0001';
  end if;
  delete from public.duell_runden where duell_id = p_duell;
  update public.duelle set runden_n = v_n, runde = 1 where id = p_duell;
  for i in 1..v_n loop
    for v_stufe in 1..3 loop
      select array_agg(x.fid) into v_fragen from (select fid from public.duell_frei(p_duell, v_t[i], v_stufe) fid order by random() limit v_q) x;
      exit when cardinality(v_fragen) = v_q;
    end loop;
    if coalesce(cardinality(v_fragen), 0) < v_q then
      raise exception 'duell:gebiet_leer' using errcode = 'P0001';
    end if;
    insert into public.duell_runden (duell_id, nr, angebot, bereich, gewaehlt_von, fragen, gewaehlt, mischung)
    values (p_duell, i, array[v_t[i]], v_t[i], v_uid, v_fragen, now(),
            (select jsonb_agg((select jsonb_agg(j order by random()) from generate_series(0, 3) j)) from generate_series(1, v_q)));
  end loop;
  return public.duell_frage(p_duell);
end;
$function$;

-- korak igrača: broj rundi i pitanja po rundi iz duela; teme na početku → „waehlen“ s popisom tema (O6)
create or replace function public.duell_schritt(d duelle, p_uid uuid)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to 'public'
as $function$
declare
  v_nr integer;
  v_r public.duell_runden;
begin
  if d.variante = 'weiche' then return public.weiche_schritt(d, p_uid); end if;   -- 85
  if d.status = 'angefragt' then
    return jsonb_build_object('schritt', case when d.spieler_b = p_uid then 'annehmen' else 'warten' end);
  elsif d.status = 'angebot' then
    return jsonb_build_object('schritt', case when (d.spieler_a = p_uid and d.bestaetigt_a) or (d.spieler_b = p_uid and d.bestaetigt_b)
                                              then 'warten' else 'bestaetigen' end);
  elsif d.status not in ('laeuft', 'offen') then
    return jsonb_build_object('schritt', 'fertig');
  elsif d.am_zug is distinct from p_uid then
    return jsonb_build_object('schritt', 'warten');
  end if;
  select min(n) into v_nr from generate_series(1, coalesce(d.runden_n, 5)) n
   where public.duell_anzahl(d.id, n, p_uid) < coalesce((select cardinality(x.fragen) from public.duell_runden x where x.duell_id = d.id and x.nr = n), 3);
  if v_nr is null then return jsonb_build_object('schritt', 'warten'); end if;
  select * into v_r from public.duell_runden where duell_id = d.id and nr = v_nr;
  -- izazivač (A) bira; protivnik (B) igra iste runde, sve su već izabrane
  if (v_r.duell_id is null or v_r.bereich is null) and p_uid is distinct from d.spieler_a then
    return jsonb_build_object('schritt', 'warten');
  end if;
  if v_r.duell_id is null or v_r.bereich is null then
    if d.themen_vorab then
      -- 91-03: vrsta (Skretnica / klasični) i sve teme na početku, zatim igra bez prekida
      return jsonb_build_object('schritt', 'waehlen', 'runde', 1, 'vorab', true,
        'themen', public.duell_themen(d.id), 'anzahl', coalesce(nullif(public.fs_wert('duel_teme'), 0), 3),
        'weiche', not exists (select 1 from public.duell_antworten x where x.duell_id = d.id));
    end if;
    return jsonb_build_object('schritt', 'waehlen', 'runde', v_nr, 'angebot', to_jsonb(coalesce(v_r.angebot, '{}'::text[])),
      -- 85: prije prvog odgovora izazivač bira vrstu (Klassisch / Weiche)
      'weiche', v_nr = 1 and p_uid = d.spieler_a and not exists (select 1 from public.duell_antworten x where x.duell_id = d.id));
  end if;
  return jsonb_build_object('schritt', 'frage', 'runde', v_nr, 'pos', public.duell_anzahl(d.id, v_nr, p_uid) + 1,
                            'bereich', v_r.bereich);
end;
$function$;

create or replace function public.duell_runde_vorbereiten(p_duell uuid, p_nr integer)
 returns void
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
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
  -- 91-03: duel s temama na početku nema ponude po rundi
  if coalesce((select themen_vorab from public.duelle where id = p_duell), false) then return; end if;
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

-- 91-03: runde i pitanja po rundi iz duela (prije fiksno 5 × 3)
CREATE OR REPLACE FUNCTION public.duell_antwort_intern(p_duell uuid, p_uid uuid, p_nr integer, p_pos integer, p_antwort integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$

declare

  d public.duelle;

  r public.duell_runden;

  a public.duell_antworten;

  f public.duell_fragen;

  fx jsonb;              -- 63-02: pitanje na jeziku igre (duell_inhalt)

  k jsonb := public.duell_konst();

  v_ms integer;

  v_spaet boolean;

  v_ant integer := p_antwort;

  v_orig integer;

  v_richtig boolean;

  v_richtige integer;

  v_gegner uuid;

begin

  select * into d from public.duelle where id = p_duell for update;

  select * into r from public.duell_runden where duell_id = p_duell and nr = p_nr;

  select * into a from public.duell_antworten

   where duell_id = p_duell and runde = p_nr and pos = p_pos and user_id = p_uid for update;

  if a.duell_id is null or a.beantwortet_um is not null then

    raise exception 'duell:schon_beantwortet' using errcode = 'P0001';

  end if;

  select * into f from public.duell_fragen where id = a.frage_id;

  fx := public.duell_inhalt(f.id, coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel))); -- 65-05: jezik igrača

  v_ms := (extract(epoch from (now() - a.gezeigt_um)) * 1000)::int;

  v_spaet := coalesce((k->>'zeitlimit')::boolean, false)

             and v_ms > ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000;

  if v_spaet or v_ant is null or v_ant not between 0 and 3 then v_ant := null; end if;

  -- prikazani indeks → izvorni indeks pitanja

  if v_ant is not null then

    v_orig := (r.mischung -> (p_pos - 1) ->> v_ant)::int;

    v_richtig := coalesce((fx -> 'antworten' -> v_orig ->> 'richtig')::boolean, false);

  else

    v_richtig := false;

  end if;

  select i - 1 into v_richtige from generate_series(1, 4) i

   where coalesce((fx -> 'antworten' -> ((r.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false);

  update public.duell_antworten

     set beantwortet_um = now(), antwort = v_ant, richtig = v_richtig, zeit_ms = least(v_ms, 2000000000)

   where duell_id = p_duell and runde = p_nr and pos = p_pos and user_id = p_uid;

  update public.duell_fragen set gespielt = gespielt + 1, richtig_n = richtig_n + v_richtig::int where id = f.id;

  if v_richtig then

    update public.duelle set punkte_a = punkte_a + coalesce(spieler_a = p_uid, false)::int,

                            punkte_b = punkte_b + coalesce(spieler_b = p_uid, false)::int

     where id = p_duell;

  end if;



  -- runda gotova za mene? (23. 11. 2026: izazivač A igra svih 5 rundi, zatim protivnik B iste runde)

  if public.duell_anzahl(p_duell, p_nr, p_uid) = coalesce(cardinality(r.fragen), 3) then   -- 91-03: pitanja po rundi iz duela

    v_gegner := public.duell_gegner(d, p_uid);

    -- Sprint 30 (I4, odluka Kresimira 23. 11. 2026): oba online (nasumični par) → igra se po rundama:

    -- A odigra rundu, zatim B istu rundu, pa sljedeća runda (A bira temu)

    if d.modus = 'runden' and v_gegner is not null then

      if p_uid = d.spieler_a then

        update public.duelle set am_zug = v_gegner, frist = now() + make_interval(hours => (k->>'frist_h')::int) where id = p_duell;

      elsif p_nr < coalesce(d.runden_n, 5) then

        update public.duelle set am_zug = d.spieler_a, runde = p_nr + 1,

               frist = now() + make_interval(hours => (k->>'frist_h')::int) where id = p_duell;

        perform public.duell_runde_vorbereiten(p_duell, p_nr + 1);

      else

        perform public.duell_abschliessen(p_duell);

      end if;

    elsif p_nr < coalesce(d.runden_n, 5) then

      update public.duelle set runde = greatest(runde, p_nr + 1) where id = p_duell;

      if p_uid = d.spieler_a then perform public.duell_runde_vorbereiten(p_duell, p_nr + 1); end if;

    elsif p_uid = d.spieler_a then

      -- izazivač je gotov: sada je protivnik na potezu (rok 24 h)

      if v_gegner is null then

        update public.duelle set am_zug = null where id = p_duell;              -- otvoreni duel: čeka se tko će ga preuzeti

      elsif d.art = 'liga' then

        update public.duelle set status = 'angefragt', am_zug = v_gegner, runde = 1,

               frist = now() + make_interval(hours => (k->>'frist_h')::int)

         where id = p_duell;                                                 -- izazov stiže protivniku tek sada

      else

        update public.duelle set am_zug = v_gegner, runde = 1,

               frist = now() + make_interval(hours => (k->>'frist_h')::int)

         where id = p_duell;

      end if;

    else

      perform public.duell_abschliessen(p_duell);                           -- protivnik gotov → rezultat za oba

    end if;

  end if;



  return jsonb_build_object(

    'runde', p_nr, 'pos', p_pos, 'richtig', v_richtig, 'zu_spaet', v_spaet,

    'deine', v_ant, 'richtige', v_richtige,

    'erklaerungen', (select jsonb_agg(fx -> 'antworten' -> ((r.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'erklaerung' order by i)

                       from generate_series(1, 4) i));

end;

$function$;

CREATE OR REPLACE FUNCTION public.duell_detail(p_duell uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  d public.duelle;
  v_gegner uuid;
  v_ich_a boolean;
  v_sp text;             -- 63-02: jezik igre duela
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_ich_a := d.spieler_a = v_uid;
  v_sp := coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel)); -- 65-05: jezik igrača
  v_gegner := public.duell_gegner(d, v_uid);
  if v_ich_a then update public.duelle set da_a = now() where id = d.id;
  else update public.duelle set da_b = now() where id = d.id; end if;
  if d.modus = 'runden' and d.status = 'laeuft' and v_gegner is not null and d.am_zug = v_gegner
     and coalesce(case when v_ich_a then d.da_b else d.da_a end, d.erstellt) < now() - interval '60 seconds' then
    if v_ich_a and exists (select 1 from generate_series(1, 5) n where public.duell_anzahl(d.id, n, v_uid) < 3) then
      update public.duelle set modus = 'ganz', am_zug = v_uid, frist = now() + make_interval(hours => (k->>'frist_h')::int) where id = d.id;
      perform public.duell_runde_vorbereiten(d.id, (select min(n) from generate_series(1, 5) n where public.duell_anzahl(d.id, n, v_uid) < 3));
    else
      update public.duelle set modus = 'ganz' where id = d.id;
    end if;
    select * into d from public.duelle where id = p_duell;
  end if;
  return jsonb_build_object(
    'id', d.id, 'art', d.art, 'status', d.status, 'modus', d.modus, 'runde', d.runde,
    'variante', d.variante, 'weiche_bereiche', to_jsonb(d.weiche_bereiche),   -- 85
    'liga', (select name from public.ligen where id = d.liga_id),
    'ich', jsonb_build_object('name', public.anzeige_name(v_uid),
            'rating', case when d.variante = 'weiche'
                           then coalesce((select rating from public.weiche_wertung where user_id = v_uid), (k->>'elo_start')::int)
                           else coalesce((select rating from public.duell_wertung where user_id = v_uid), (k->>'elo_start')::int) end),
    'gegner', case when v_gegner is null then null else jsonb_build_object('user', v_gegner, 'name', public.anzeige_name(v_gegner),
            'rating', case when d.variante = 'weiche'
                           then coalesce((select rating from public.weiche_wertung where user_id = v_gegner), (k->>'elo_start')::int)
                           else coalesce((select rating from public.duell_wertung where user_id = v_gegner), (k->>'elo_start')::int) end) end,
    'ich_eroeffne_runde_1', v_ich_a,
    'schritt', public.duell_schritt(d, v_uid),
    'frist', d.frist, 'angebot_bis', d.angebot_bis,
    'punkte_ich', case when v_ich_a then d.punkte_a else d.punkte_b end,
    'punkte_gegner', case when d.status = 'beendet' then case when v_ich_a then d.punkte_b else d.punkte_a end end,
    'ergebnis', case when d.ergebnis is null then null when d.ergebnis = 'remis' then 'remis'
                     when (d.ergebnis = 'a') = v_ich_a then 'sieg' else 'niederlage' end,
    'elo_vorher', case when v_ich_a then d.elo_a_vorher else d.elo_b_vorher end,
    'elo_nachher', case when v_ich_a then d.elo_a_nachher else d.elo_b_nachher end,
    'erstellt', d.erstellt, 'beendet', d.beendet,
    'runden', coalesce((
      select jsonb_agg(jsonb_build_object(
        'nr', r.nr, 'bereich', r.bereich,
        'eroeffner_ich', public.duell_eroeffner(d, r.nr) = v_uid,
        'ich', (select coalesce(jsonb_agg(x.richtig order by x.pos), '[]') from public.duell_antworten x
                 where x.duell_id = d.id and x.runde = r.nr and x.user_id = v_uid and x.beantwortet_um is not null),
        'gegner', case when d.status = 'beendet'
                       then (select coalesce(jsonb_agg(x.richtig order by x.pos), '[]') from public.duell_antworten x
                              where x.duell_id = d.id and x.runde = r.nr and x.user_id = v_gegner and x.beantwortet_um is not null)
                       else null end,
        'fragen', case when public.duell_anzahl(d.id, r.nr, v_uid) = coalesce(cardinality(r.fragen), 3) then (   -- 91-03
          select jsonb_agg(jsonb_build_object(
                   'frage', z.fx ->> 'frage', 'typ', f.typ,
                   'antworten', (select jsonb_agg(jsonb_build_object(
                                   'text', z.fx -> 'antworten' -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'text',
                                   'richtig', coalesce((z.fx -> 'antworten' -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false),
                                   'erklaerung', z.fx -> 'antworten' -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'erklaerung') order by i)
                                 from generate_series(1, 4) i),
                   'meine', (select x.antwort from public.duell_antworten x
                              where x.duell_id = d.id and x.runde = r.nr and x.pos = p.pos and x.user_id = v_uid),
                   'gegner', (select x.antwort from public.duell_antworten x
                               where x.duell_id = d.id and x.runde = r.nr and x.pos = p.pos and x.user_id = v_gegner
                                 and x.beantwortet_um is not null and d.status = 'beendet')
                 ) order by p.pos)
            from generate_series(1, coalesce(cardinality(r.fragen), 3)) p(pos) join public.duell_fragen f on f.id = r.fragen[p.pos]
                 cross join lateral (select public.duell_inhalt(f.id, v_sp) as fx) z
        ) else null end
      ) order by r.nr)
      from public.duell_runden r where r.duell_id = d.id and r.bereich is not null
    ), '[]'::jsonb));
end;
$function$;

-- O9 (Kresimir 15. 12. 2026): dosadašnji neiskorišteni dueli (otvoreni, bez protivnika) brišu se 16. 12. 2026 u 24:00
update public.duelle set frist = least(frist, timestamp '2026-12-17 00:00' at time zone public.standard_zone())
 where status = 'offen' and spieler_b is null;
