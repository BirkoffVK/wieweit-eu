-- Sprint 81-01 (Kresimir 11. 12. 2026): igra s više jezika – Švicarska chd (osnovni) + chf + chi.
-- Jezici sadržaja chf / chi, sučelje fr-CH / it-CH (nasljeđuje fr-FR / it-IT, u izborniku tek uz sadržaj), dodatni jezici izvora pitanja,
-- jezici igre, jezik sadržaja igrača u igri, igra po jeziku uređaja i po dodatnim jezicima.
begin;

insert into public.ui_sprachen (code, basis, spiel, admin, im_menue) values
  ('fr-CH', 'fr-FR', true, false, false),
  ('it-CH', 'it-IT', true, false, false)
on conflict (code) do nothing;

insert into public.jezici (kod, naziv, ui_sprache, geraet, reihenfolge, lernen) values
  ('chf', 'Français (Suisse)', 'fr-CH', array['fr-CH'], 31, false),
  ('chi', 'Italiano (Svizzera)', 'it-CH', array['it-CH'], 32, false)
on conflict (kod) do nothing;

-- dodatni jezici izvora pitanja (osnovni = zielgruppen.sprache); samo oznake iz jezici
alter table public.zielgruppen add column if not exists dodatni_jezici text[] not null default '{}';

create or replace function public.zielgruppen_jezici_pruefen()
returns trigger
language plpgsql set search_path = ''
as $$
begin
  if exists (select 1 from unnest(new.dodatni_jezici) x where x = new.sprache or not exists (select 1 from public.jezici j where j.kod = x)) then
    raise exception 'izvor:dodatni_jezik' using errcode = 'P0001';
  end if;
  return new;
end;
$$;
drop trigger if exists zielgruppen_jezici on public.zielgruppen;
create trigger zielgruppen_jezici before insert or update of dodatni_jezici, sprache on public.zielgruppen
  for each row execute function public.zielgruppen_jezici_pruefen();

update public.zielgruppen set dodatni_jezici = array['chf', 'chi'] where id = 'de-CH';

-- jezici igre: osnovni (igre.jezik) + dodatni jezici njezinih izvora pitanja, bez ponavljanja, osnovni prvi
create or replace function public.igra_jezici(p_igra text)
returns text[]
language sql stable security definer set search_path = ''
as $$
  select coalesce((
    select array_agg(x order by min_r)
      from (select x, min(r) as min_r
              from (select i.jezik as x, 0 as r from public.igre i where i.kod = p_igra
                    union all
                    select d.x, q.n * 10 + d.n
                      from public.igre i
                      cross join lateral jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) with ordinality q(e, n)
                      join public.zielgruppen z on z.id = q.e ->> 'quelle'
                      cross join lateral unnest(z.dodatni_jezici) with ordinality d(x, n)
                     where i.kod = p_igra) a
             group by x) b), '{}');
$$;
grant execute on function public.igra_jezici(text) to anon, authenticated;

-- jezik sadržaja igrača u igri: jezik igre čije sučelje odgovara sučelju igrača (fr-CH → chf), zatim isti osnovni jezik (fr-FR → chf),
-- inače osnovni jezik igre. Igra s jednim jezikom → uvijek igre.jezik (kao do sada).
create or replace function public.igra_jezik_za(p_igra text, p_ui text)
returns text
language sql stable security definer set search_path = ''
as $$
  with k as (select x, n from unnest(public.igra_jezici(p_igra)) with ordinality u(x, n))
  select coalesce(
    (select k.x from k join public.jezici j on j.kod = k.x
      where lower(j.ui_sprache) = lower(p_ui) or exists (select 1 from unnest(j.geraet) g where lower(g) = lower(p_ui))
      order by k.n limit 1),
    (select k.x from k join public.jezici j on j.kod = k.x
      where k.n > 1 and split_part(lower(j.ui_sprache), '-', 1) = split_part(lower(coalesce(p_ui, '')), '-', 1)
      order by k.n limit 1),
    (select i.jezik from public.igre i where i.kod = p_igra));
$$;
grant execute on function public.igra_jezik_za(text, text) to anon, authenticated;

-- igra po jeziku uređaja: i po dodatnim jezicima igre (fr-CH / it-CH → švicarska igra)
create or replace function public.igra_fuer_geraet(p_geraet text[])
returns text
language plpgsql stable security definer set search_path = ''
as $$
declare
  v text;
  v_norm text;
  v_land text;
  v_jezik text;
  v_igra text;
  v_kand text[];
begin
  foreach v in array coalesce(p_geraet, '{}') loop
    v_norm := lower(replace(coalesce(v, ''), '_', '-'));
    v_land := upper(split_part(v_norm, '-', 2));
    -- kandidati: jezik čija oznaka uređaja točno odgovara, zatim jezik osnovne oznake (prvi dio)
    v_kand := array(
      select j.kod from public.jezici j, unnest(j.geraet) g where lower(g) = v_norm
      union all
      select j.kod from public.jezici j, unnest(j.geraet) g where lower(g) = split_part(v_norm, '-', 1));
    foreach v_jezik in array v_kand loop
      -- 81-01: osnovni jezik igre ili dodatni jezik njezina izvora
      select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
       where i.aktiv and k.aktiv and v_jezik = any (public.igra_jezici(i.kod))
       order by (i.karta = v_land) desc, (i.jezik = v_jezik) desc, i.reihenfolge, i.nr limit 1;
      if v_igra is not null then return v_igra; end if;
    end loop;
  end loop;
  select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
   where i.aktiv and k.aktiv and i.jezik = 'en' order by i.reihenfolge, i.nr limit 1;
  return coalesce(v_igra, (select kod from public.igre where aktiv order by reihenfolge, nr limit 1));
end;
$$;

commit;
