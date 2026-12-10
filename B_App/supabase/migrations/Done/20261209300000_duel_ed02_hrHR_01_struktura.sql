-- Duel ed_02 po ciljnoj skupini – 01 struktura (9. 12. 2026, Kresimir: „upis u bazu pripremi, kad VSC završi javim ti i pustimo to“).
-- Duel ed_02 hr-HR = NOVA pitanja na hrvatskom (ne prijevod), jedno po odgovoru Kataloga ed_02 hr-HR
-- (izvor: B_App/_tmp/duell_ed02_hrHR/final/, 11.841 pitanje, Sonnet generiranje + provjera).
--   duell_fragen.zielgruppe  null = pitanje za sve (ed_01, prijevodi po jeziku); 'hr-HR' = samo za tu ciljnu skupinu
--   duell_skupina_laden()     upis pitanja jedne skupine – UVIJEK aktiv = false
-- ⚠️ Pitanja ulaze NEAKTIVNA: izbor pitanja (duell_frei / duell_runde_vorbereiten) danas ne gleda jezik ni skupinu, a duell_inhalt
--    bez prijevoda prikazuje izvorni tekst – aktivna hr-HR pitanja dobili bi i njemački igrači. Uključivanje = poseban korak
--    (izbor po skupini oba igrača; mješoviti duel de ↔ hr ostaje na ed_01) – odluka Kresimira.
-- Šifre: HR-GG.PP.QQ-NNN (pitanje), HR-GG.PP.QQ-NNN-1…4 (odgovori; redni broj miješan po šifri kao u duell_master_laden).
-- Pokretanje (Claude): npx supabase db query --remote --file … ; zatim upis 02_upis_NN.sql redom. Ponovno pokretanje je bezopasno.

begin;

alter table public.duell_fragen add column if not exists zielgruppe text references public.zielgruppen (id);
create index if not exists duell_fragen_zielgruppe_idx on public.duell_fragen (zielgruppe) where zielgruppe is not null;
comment on column public.duell_fragen.zielgruppe is
  'Duel ed_02 (9. 12. 2026): null = za sve skupine (ed_01, prijevodi); inače pitanje napisano samo za tu ciljnu skupinu (npr. hr-HR)';

-- p_fragen: [{ id, katalog_code, thema, bereich, typ, schwierigkeit, frage, pruefung, optionen: [{ text, erklaerung, richtig } × 4] }]
create or replace function public.duell_skupina_laden(p_zielgruppe text, p_edition text, p_fragen jsonb)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_sprache text;
  v_schlecht text;
  n_neu int := 0;
  n_alt int := 0;
begin
  select z.sprache into v_sprache from public.zielgruppen z where z.id = p_zielgruppe;
  if v_sprache is null then raise exception 'nepoznata ciljna skupina %', p_zielgruppe; end if;

  select q ->> 'id' into v_schlecht
    from jsonb_array_elements(p_fragen) q
   where jsonb_array_length(q -> 'optionen') <> 4
      or (select count(*) from jsonb_array_elements(q -> 'optionen') a where (a ->> 'richtig')::boolean) <> 1
      or (q ->> 'id') !~ '^[A-Z]{2}-\d{2}\.\d{2}\.\d{2}-\d{3}$'
      or coalesce(btrim(q ->> 'frage'), '') = ''
      or exists (select 1 from jsonb_array_elements(q -> 'optionen') a where coalesce(btrim(a ->> 'text'), '') = '')
   limit 1;
  if v_schlecht is not null then raise exception 'Pitanje % nije ispravno (4 odgovora, točno jedan točan, šifra XX-GG.PP.QQ-NNN, bez praznog teksta).', v_schlecht; end if;

  with ins as (
    insert into public.duell_fragen as d (id, liga, paket, typ, bereich, thema, schwierigkeit, quelle, test, aktiv, geladen,
                                          sprache, katalog_code, edition, pruefung, zielgruppe)
    select q ->> 'id', public.standard_spiel(), p_edition || '_' || p_zielgruppe || '_' || (q ->> 'thema'), q ->> 'typ', q ->> 'bereich',
           q ->> 'thema', nullif(q ->> 'schwierigkeit', ''), 'duell-' || p_edition, false, false, now(),
           v_sprache, q ->> 'katalog_code', p_edition, coalesce(q -> 'pruefung', '{}'::jsonb), p_zielgruppe
      from jsonb_array_elements(p_fragen) q
    on conflict (id) do update set
      typ = excluded.typ, bereich = excluded.bereich, thema = excluded.thema, schwierigkeit = excluded.schwierigkeit, geladen = now(),
      sprache = excluded.sprache, katalog_code = excluded.katalog_code, edition = excluded.edition, pruefung = excluded.pruefung,
      zielgruppe = excluded.zielgruppe            -- aktiv se pri ponovnom upisu NE dira
    returning (xmax = 0) as neu
  )
  select count(*) filter (where neu), count(*) filter (where not neu) into n_neu, n_alt from ins;

  insert into public.duell_optionen (code, frage_id, nr, richtig)
  select q ->> 'id' || '-' || x.nr, q ->> 'id', x.nr, x.richtig
    from jsonb_array_elements(p_fragen) q
    cross join lateral (
      select row_number() over (order by md5((q ->> 'id') || ':' || a.i))::smallint as nr, (a.e ->> 'richtig')::boolean as richtig
        from jsonb_array_elements(q -> 'optionen') with ordinality a(e, i)) x
  on conflict (code) do update set richtig = excluded.richtig;

  insert into public.duell_texte as t (code, sprache, text)
  select q ->> 'id', v_sprache, q ->> 'frage' from jsonb_array_elements(p_fragen) q
  on conflict (code, sprache) do update set text = excluded.text, version = t.version + 1, geaendert = now()
    where t.text is distinct from excluded.text;

  insert into public.duell_texte as t (code, sprache, text, erklaerung)
  select q ->> 'id' || '-' || x.nr, v_sprache, x.e ->> 'text', x.e ->> 'erklaerung'
    from jsonb_array_elements(p_fragen) q
    cross join lateral (
      select row_number() over (order by md5((q ->> 'id') || ':' || a.i)) as nr, a.e
        from jsonb_array_elements(q -> 'optionen') with ordinality a(e, i)) x
  on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now()
    where t.text is distinct from excluded.text or t.erklaerung is distinct from excluded.erklaerung;

  return jsonb_build_object('neu', n_neu, 'aktualisiert', n_alt);
end;
$$;
revoke all on function public.duell_skupina_laden(text, text, jsonb) from public, anon, authenticated;
grant execute on function public.duell_skupina_laden(text, text, jsonb) to service_role;

commit;
