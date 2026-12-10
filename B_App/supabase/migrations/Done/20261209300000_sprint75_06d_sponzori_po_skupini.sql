-- Sprint 75-06d (9. 12. 2026, Kresimir: „prodavati će se po skupini igrača istog govornog i zemljopisnog područja“): sponzori po skupini.
-- sponsor_buchungen.zielgruppe (postojeći zakupi → glavna skupina igre); zakup zauzima vozilo samo u svojoj skupini; igra dobiva zakupe
-- svoje skupine (sponsoren(igra, skupina)); partner_fahrt broji samo igrače skupine zakupa. Doseg (dnevni brojači po igri) po skupini – kasnije.
begin;

alter table public.sponsor_buchungen add column if not exists zielgruppe text references public.zielgruppen (id) on update cascade;
update public.sponsor_buchungen set zielgruppe = public.haupt_zielgruppe() where zielgruppe is null;

create or replace function public.sponsoren(p_spiel text, p_zielgruppe text)
returns jsonb language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'frei_hinweis', coalesce((select k.frei_hinweis from public.sponsor_konfig k where k.id = 1), false),
    'kontakt_url', (select k.kontakt_url from public.sponsor_konfig k where k.id = 1),
    'buchungen', coalesce((
      select jsonb_agg(jsonb_build_object('id', b.id, 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                                          'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis) order by b.von)
        from public.sponsor_buchungen b
       where b.spiel = p_spiel and not b.storniert and b.von <= public.game_today()
         and coalesce(b.zielgruppe, public.haupt_zielgruppe()) = coalesce(p_zielgruppe, public.haupt_zielgruppe())
         and not (b.archiv_ausblenden and b.bis < public.game_today())), '[]'::jsonb))
$$;
grant execute on function public.sponsoren(text, text) to anon, authenticated;
-- stari poziv (igra bez skupine) = glavna skupina
create or replace function public.sponsoren(p_spiel text)
returns jsonb language sql stable security definer set search_path = '' as $$ select public.sponsoren(p_spiel, null) $$;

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
  v_zg text := coalesce(nullif(p->>'zielgruppe', ''), public.haupt_zielgruppe()); -- 75-06d: zakup po ciljnoj skupini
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
      v_spiel := alt.spiel; v_fz := alt.fahrzeug; v_von := alt.von; v_zg := coalesce(alt.zielgruppe, v_zg);
      if (p ? 'logo_url' and coalesce(p->>'logo_url', '') <> coalesce(alt.logo_url, '')) then raise exception 'partner:begonnen'; end if;
      if v_bis < v_heute - 1 then raise exception 'partner:bis_vergangen'; end if;
    end if;
  end if;
  if not exists (select 1 from public.spiele s where s.id = v_spiel) then raise exception 'partner:spiel'; end if;
  if not exists (select 1 from public.zielgruppen z where z.id = v_zg) then raise exception 'partner:zielgruppe'; end if;
  if v_fz not in ('zu_fuss', 'fahrrad', 'bus', 'auto', 'zug', 'schnellzug', 'flugzeug', 'rakete') then raise exception 'partner:fahrzeug'; end if;
  if exists (select 1 from public.sponsor_buchungen b
              where b.spiel = v_spiel and b.fahrzeug = v_fz and not b.storniert and b.id is distinct from v_id
                and coalesce(b.zielgruppe, public.haupt_zielgruppe()) = v_zg
                and b.von <= v_bis and v_von <= b.bis) then
    raise exception 'partner:belegt';
  end if;

  if v_id is null then
    if coalesce(p->>'logo', '') = '' or coalesce(p->>'logo_url', '') = '' then raise exception 'partner:logo'; end if;
    v_basis := left(trim(both '-' from regexp_replace(
                 translate(lower(v_name), 'äöüßéèáàóòíìúùç', 'aousseeaaooiiuuc'), '[^a-z0-9]+', '-', 'g')), 24);
    if char_length(v_basis) < 2 then v_basis := 'partner'; end if;
    v_basis := v_basis || '-' || replace(v_fz, '_', '-') || '-' || v_spiel || '-' || lower(v_zg) || '-' || to_char(v_von, 'IYYY') || 'w' || to_char(v_von, 'IW');
    v_id := v_basis;
    while exists (select 1 from public.sponsor_buchungen where id = v_id) loop
      i := i + 1; v_id := v_basis || '-' || i;
    end loop;
    insert into public.sponsor_buchungen (id, spiel, fahrzeug, name, url, logo, logo_url, von, bis, preis_woche, tkp, garantie, notiz,
                                          archiv_ausblenden, zielgruppe)
    values (v_id, v_spiel, v_fz, v_name, v_url, p->>'logo', p->>'logo_url', v_von, v_bis,
            nullif(p->>'preis_woche', '')::numeric, nullif(p->>'tkp', '')::numeric, nullif(p->>'garantie', '')::integer,
            nullif(btrim(coalesce(p->>'notiz', '')), ''), coalesce((p->>'archiv_ausblenden')::boolean, false), v_zg);
  else
    update public.sponsor_buchungen set
      spiel = v_spiel, fahrzeug = v_fz, name = v_name, url = v_url, von = v_von, bis = v_bis, zielgruppe = v_zg,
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

CREATE OR REPLACE FUNCTION public.partner_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE sql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
  insert into public.partner_spieler (buchung_id, user_id, erst)
  select sb.id, j.owner_id, o.game_date
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.sponsor_buchungen sb on sb.spiel = o.country and o.game_date between sb.von and sb.bis and not sb.storniert
     and coalesce(sb.zielgruppe, public.haupt_zielgruppe()) = coalesce(j.zielgruppe, public.haupt_zielgruppe()) -- 75-06d: samo igrači skupine zakupa
   where j.id = p_journey and j.superseded_at is null
     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
     and exists (select 1 from public.journey_answers a
                  where a.journey_id = j.id and a.vehicle = sb.fahrzeug and a.answer_index is not null)
  on conflict do nothing;
$function$;

commit;
