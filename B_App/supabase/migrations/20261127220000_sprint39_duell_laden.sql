-- Sprint 39 (27. 11. 2026): uvoz duel-pitanja u obrocima – 9.656 pitanja odjednom je palo na „statement timeout“
-- (duell_fragen_laden je išao red po red u petlji). Sada: upis skupno (jedan insert … on conflict), skripta šalje obroke
-- (npm run supabase:duell), a deaktiviranje pitanja kojih više nema u datotekama radi zasebna funkcija na kraju.

create or replace function public.duell_fragen_laden(p_fragen jsonb, p_alle boolean default true)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  n_neu integer := 0;
  n_alt integer := 0;
  n_aus integer := 0;
  v_ids text[];
  v_schlecht text;
begin
  select q->>'id' into v_schlecht
    from jsonb_array_elements(p_fragen) q
   where (select count(*) from jsonb_array_elements(q->'antworten') a where (a->>'richtig')::boolean) <> 1
   limit 1;
  if v_schlecht is not null then
    raise exception 'Pitanje % nema točno jedan točan odgovor.', v_schlecht;
  end if;
  with ins as (
    insert into public.duell_fragen (id, liga, paket, typ, frage, bereich, thema, schwierigkeit, antworten, quelle, test, aktiv, geladen)
    select q->>'id', q->>'liga', q->>'paket', q->>'typ', q->>'frage', q->>'bereich', nullif(q->>'thema', ''), nullif(q->>'schwierigkeit', ''),
           q->'antworten', q->>'quelle', coalesce((q->>'test')::boolean, false), true, now()
      from jsonb_array_elements(p_fragen) q
    on conflict (id) do update set
      liga = excluded.liga, paket = excluded.paket, typ = excluded.typ, frage = excluded.frage, bereich = excluded.bereich, thema = excluded.thema,
      schwierigkeit = excluded.schwierigkeit, antworten = excluded.antworten, quelle = excluded.quelle, test = excluded.test,
      aktiv = true, geladen = now()
    returning (xmax = 0) as neu
  )
  select count(*) filter (where neu), count(*) filter (where not neu) into n_neu, n_alt from ins;
  if p_alle then
    select coalesce(array_agg(x->>'id'), '{}') into v_ids from jsonb_array_elements(p_fragen) x;
    update public.duell_fragen set aktiv = false where aktiv and not (id = any (v_ids));
    get diagnostics n_aus = row_count;
  end if;
  return jsonb_build_object('neu', n_neu, 'aktualisiert', n_alt, 'deaktiviert', n_aus,
    'aktiv_pro_bereich', (select jsonb_object_agg(t, n) from (
       select coalesce(thema, bereich) t, count(*) n from public.duell_fragen where aktiv group by 1) x));
end;
$$;
revoke all on function public.duell_fragen_laden(jsonb, boolean) from public, anon, authenticated;
grant execute on function public.duell_fragen_laden(jsonb, boolean) to service_role;

-- nakon svih obroka: sve što nije u popisu (sva pitanja iz datoteka) postaje neaktivno
create or replace function public.duell_fragen_deaktivieren(p_ids text[])
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  n_aus integer := 0;
begin
  update public.duell_fragen set aktiv = false where aktiv and not (id = any (p_ids));
  get diagnostics n_aus = row_count;
  return jsonb_build_object('deaktiviert', n_aus,
    'aktiv_pro_bereich', (select jsonb_object_agg(t, n) from (
       select coalesce(thema, bereich) t, count(*) n from public.duell_fragen where aktiv group by 1) x));
end;
$$;
revoke all on function public.duell_fragen_deaktivieren(text[]) from public, anon, authenticated;
grant execute on function public.duell_fragen_deaktivieren(text[]) to service_role;
