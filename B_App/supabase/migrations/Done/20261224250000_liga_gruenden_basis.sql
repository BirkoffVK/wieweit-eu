-- Popravak (24. 12. 2026): osnivanje lige je od 77-06a (10. 12.) javljalo grešku – ligen.basis_spiel je obavezan i bez zadane vrijednosti,
-- a liga_erstellen ga nije upisivao. Osnova = nacionalna igra osnivača (prva u njegovu izboru), inače njegova prva, inače glavna;
-- Zajedničko, Interrail i Ukupno tablica ionako dodaje sama (87-09b). Ostatak funkcije nepromijenjen. Ponovljivo.
create or replace function public.liga_erstellen(p_name text)
 returns jsonb
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  v_uid uuid := (select auth.uid());
  v_g jsonb;
  v_id uuid;
  v_code text;
  v_basis text;
  v_name text := btrim(regexp_replace(coalesce(p_name, ''), '\s+', ' ', 'g'));
begin
  if not public.ist_angemeldet(v_uid) then
    raise exception 'liga:gruenden_konto' using errcode = 'P0001';
  end if;
  if char_length(v_name) < 3 or char_length(v_name) > 40 then
    raise exception 'liga:name_laenge' using errcode = 'P0001';
  end if;
  v_g := public.liga_grenzen(v_uid);
  if (select count(*) from public.ligen where besitzer = v_uid and archiviert_at is null) >= (v_g->>'erstellen')::int then
    raise exception '%', case when (v_g->>'premium')::boolean
      then 'liga:erstellen_max'
      else 'liga:erstellen_ohne_abo' end
      using errcode = 'P0001', detail = json_build_object('n', v_g->>'erstellen')::text;
  end if;
  if (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = v_uid and l.archiviert_at is null) >= (v_g->>'mitglied')::int then
    raise exception 'liga:mitglied_max' using errcode = 'P0001', detail = json_build_object('n', v_g->>'mitglied')::text;
  end if;
  select u.x into v_basis
    from unnest(public.meine_spiele(v_uid)) with ordinality as u(x, o) join public.igre i on i.kod = u.x
   order by (coalesce(i.razina, 'nac') = 'nac') desc, u.o limit 1;
  insert into public.ligen (name, besitzer, basis_spiel) values (v_name, v_uid, coalesce(v_basis, public.standard_spiel())) returning id into v_id;
  insert into public.liga_mitglieder (liga_id, user_id, rolle) values (v_id, v_uid, 'besitzer');
  v_code := public.einladung_code();
  insert into public.einladungen (code, art, liga_id, erstellt_von) values (v_code, 'liga', v_id, v_uid);
  return jsonb_build_object('id', v_id, 'code', v_code);
end;
$function$;
