-- Sprint 70-03 (Kresimir 7. 12. 2026): Generator u adminu radi po CILJNOJ SKUPINI već sada (prijevodi dolaze uskoro).
--   admin_zielgruppen_uebersicht(spiel)        – sve skupine: pitanja, izdanja (s brojem pitanja), paketi, iskorišteno
--   admin_pakete_erzeugen(spiel, zielgruppe)   – novi krug za izabranu skupinu (dnevnik)
--   admin_pakete_ersetzen(spiel, zielgruppe)   – zamjena budućih paketa izabrane skupine (dnevnik)
--   pakete_ersetzen: „iskorišteni“ paketi (dani koji postoje) vrijede samo za skupinu koju igra koristi za dane;
--                    za ostale skupine svi su paketi budući (njihovi dani dolaze s „danima po skupini“).
begin;

create or replace function public.pakete_ersetzen(p_spiel text, p_zielgruppe text)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_genutzt int := 0;
begin
  if exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe) then
    select coalesce(max(t.tag), 0) into v_genutzt
      from public.tag_trassen t
      join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
     where t.spiel = p_spiel;
  end if;
  delete from public.tag_pakete p
   using (select runde, nr, row_number() over (order by runde, nr) as pos
            from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
   where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos > v_genutzt;
  perform public.katalog_stufen_aktualisieren();
  return public.pakete_erzeugen(p_spiel, p_zielgruppe);
end;
$$;

create or replace function public.admin_zielgruppen_uebersicht(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_spiel_zg text;
  v_genutzt int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_spiel_zg from public.spiele where id = p_spiel;
  select coalesce(max(t.tag), 0) into v_genutzt
    from public.tag_trassen t join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
   where t.spiel = p_spiel;
  return jsonb_build_object(
    'spiel_zielgruppe', v_spiel_zg,
    'gruppen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv, 'izdanja', to_jsonb(z.izdanja),
               'fragen', (select count(*) from public.katalog_fragen_spiel f where f.zielgruppe = z.id),
               'pakete', (select count(*) from public.tag_pakete p where p.spiel = p_spiel and p.zielgruppe = z.id),
               'runden', (select count(distinct p.runde) from public.tag_pakete p where p.spiel = p_spiel and p.zielgruppe = z.id),
               'genutzt', case when z.id = v_spiel_zg then v_genutzt else 0 end,
               'verfuegbar', coalesce((
                 select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name,
                                                     'fragen', (select count(*) from public.katalog_fragen_spiel f where f.edition = e.edition and f.zielgruppe = z.id))
                                  order by e.edition)
                   from public.katalog_editionen e), '[]'::jsonb))
             order by z.sortierung, z.id)
        from public.zielgruppen z), '[]'::jsonb));
end;
$$;

create or replace function public.admin_pakete_erzeugen(p_spiel text, p_zielgruppe text)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  perform public.katalog_stufen_aktualisieren();
  v_n := public.pakete_erzeugen(p_spiel, p_zielgruppe);
  perform public.admin_protokoll_schreiben('pakete_erzeugt', null, p_spiel, jsonb_build_object('zielgruppe', p_zielgruppe, 'n', v_n));
  return v_n;
end;
$$;

create or replace function public.admin_pakete_ersetzen(p_spiel text, p_zielgruppe text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_n int;
  v_behalten int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_n := public.pakete_ersetzen(p_spiel, p_zielgruppe);
  select count(*) - v_n into v_behalten from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe;
  perform public.admin_protokoll_schreiben('pakete_ersetzt', null, p_spiel, jsonb_build_object('zielgruppe', p_zielgruppe, 'neu', v_n, 'behalten', v_behalten));
  return jsonb_build_object('neu', v_n, 'behalten', v_behalten);
end;
$$;

revoke all on function public.admin_zielgruppen_uebersicht(text) from public, anon;
revoke all on function public.admin_pakete_erzeugen(text, text) from public, anon;
revoke all on function public.admin_pakete_ersetzen(text, text) from public, anon;
grant execute on function public.admin_zielgruppen_uebersicht(text) to authenticated;
grant execute on function public.admin_pakete_erzeugen(text, text) to authenticated;
grant execute on function public.admin_pakete_ersetzen(text, text) to authenticated;

commit;
notify pgrst, 'reload schema';
