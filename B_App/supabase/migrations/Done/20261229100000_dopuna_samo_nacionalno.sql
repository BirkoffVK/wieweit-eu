-- 29. 12. 2026 (Krešimir): dopuna popisa odgovora (slanje nepriznatog upisa u moderaciju) samo u nacionalnim igrama.
-- KO i IR: veliki jezici nadjačali bi male, a popise na svim jezicima nitko ne može održavati. Dopunjuje 20261214170000
-- (ondje je zabranjen samo trajan novi odgovor; igra je i dalje nudila slanje, a jedini nepriznati upis slala sama).
-- Prazan popis upisa ([]), ne null: igra tada ne nudi ništa i pokazuje samo odbijene upise, preračun ne dira polje.
-- Vrijedi za vožnje spremljene od sada; postojeće vožnje i odluke ostaju kakve jesu.
begin;
create or replace function public.journey_answers_kandidat()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  new.candidate_no := null;
  new.candidate_auto := false;
  new.candidate_at := null;
  if new.canonical is not null then
    new.kandidat_upisi := '[]'::jsonb;  -- polje pogođeno → nema kandidata
    return new;
  end if;
  -- 29. 12. 2026: KO i IR igre bez dopune popisa
  if exists (select 1 from public.journeys j join public.igre i on i.kod = j.igra where j.id = new.journey_id and i.razina <> 'nac') then
    new.kandidat_upisi := '[]'::jsonb;
    return new;
  end if;

  select coalesce(jsonb_agg(jsonb_build_object('nr', d.no, 'text', d.txt, 'norm', d.norm, 'zeit', d.zeit) order by (d.no = 0), d.no), '[]'::jsonb)
    into new.kandidat_upisi
    from (
      select distinct on (x.norm) x.no, left(x.txt, 200) as txt, x.norm, x.zeit
        from (
          select t.ord::smallint as no,
                 btrim(t.a ->> 'text') as txt,
                 coalesce(nullif(t.a ->> 'norm', ''), lower(btrim(t.a ->> 'text'))) as norm,
                 case when t.a ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then t.a ->> 'zeit' end as zeit
            from jsonb_array_elements(coalesce(new.attempts, '[]'::jsonb)) with ordinality as t(a, ord)
          union all
          select 0::smallint, btrim(new.raw_answer), new.normalized,
                 case when new.answered_at is not null then to_char(new.answered_at at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"') end
           where btrim(new.raw_answer) <> ''
             and new.recognition not like 'Test %'
             and not exists (
               select 1 from jsonb_array_elements(coalesce(new.attempts, '[]'::jsonb)) a
                where lower(btrim(a ->> 'text')) = lower(btrim(new.raw_answer)))
        ) x
       where coalesce(x.txt, '') <> ''
         and coalesce(x.norm, '') <> ''
       order by x.norm, (x.no = 0), x.no
    ) d;

  if jsonb_array_length(new.kandidat_upisi) = 1 then
    new.candidate_no := (new.kandidat_upisi -> 0 ->> 'nr')::smallint;
    new.candidate_auto := true;
    new.candidate_at := now();
  end if;
  return new;
end;
$$;
commit;
