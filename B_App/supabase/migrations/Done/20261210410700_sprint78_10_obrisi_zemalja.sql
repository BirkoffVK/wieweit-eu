-- Sprint 78-10 (Č2 Nova karta; odluka O-1 + ciljano tržište, Kresimir 10. 12. 2026): obrisi država iz Natural Eartha u bazi, spremni za novu kartu.
-- Puni ih tools/obrisi_ne.py (SQL po državi u korijenskom _arhiva/obrisi_ne/ – nije u gitu). Nova karta uzima obris jednim klikom
-- (admin_karta_obris_iz_zemlje); karta s ručnim regijama (DE, HR, GB) ostaje kakva jest.
begin;

create table if not exists public.obrisi_zemalja (
  land     text primary key check (land ~ '^[A-Z]{2}$'),
  iso3     text not null,
  naziv    text not null,
  obris    jsonb not null,
  geaendert timestamptz not null default now()
);
comment on table public.obrisi_zemalja is '78-10: obrisi država ciljanog tržišta (Natural Earth, javna domena) – oblik kao karte.obris; regije = admin_1';
alter table public.obrisi_zemalja enable row level security;
grant select, insert, update, delete on public.obrisi_zemalja to service_role;

-- popis za čarobnjak (bez samih putova)
create or replace function public.admin_obrisi_zemalja()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('land', o.land, 'iso3', o.iso3, 'naziv', o.naziv, 'w', o.obris -> 'w', 'h', o.obris -> 'h',
                         'regije', jsonb_array_length(coalesce(o.obris -> 'laender', '[]'::jsonb)), 'kb', length(o.obris::text) / 1024) order by o.naziv)
                    from public.obrisi_zemalja o), '[]'::jsonb);
end;
$$;

-- obris države → karta (zamjenjuje obris karte; geometrija se iznova objavljuje u Mreži „Objavi mrežu“)
create or replace function public.admin_karta_obris_iz_zemlje(p_karta text, p_land text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select obris into v from public.obrisi_zemalja where land = upper(p_land);
  if v is null then raise exception 'karta:obris_fehlt' using errcode = 'P0001'; end if;
  update public.karte set obris = v where kod = upper(p_karta);
  if not found then raise exception 'admin:karta_fehlt' using errcode = 'P0001'; end if;
  perform public.admin_protokoll_schreiben('karta_obris', null, upper(p_karta), jsonb_build_object('land', upper(p_land), 'quelle', 'Natural Earth'));
  return public.admin_karta_stand(upper(p_karta));
end;
$$;

revoke all on function public.admin_obrisi_zemalja(), public.admin_karta_obris_iz_zemlje(text, text) from public, anon;
grant execute on function public.admin_obrisi_zemalja(), public.admin_karta_obris_iz_zemlje(text, text) to authenticated;

commit;
