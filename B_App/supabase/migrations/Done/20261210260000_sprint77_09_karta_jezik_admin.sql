-- Sprint 77-09 (10. 12. 2026): admin › Igre i karte – nova karta prima izvorni jezik (karte.jezik je NOT NULL);
-- jezik: popis oznaka uređaja (geraet) smije se isprazniti (prazan niz = prazan popis, ne „ostaje staro“).
begin;

create or replace function public.admin_karta_speichern(p_karta text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v text := upper(btrim(p_karta));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.karte where kod = v) then
    if nullif(btrim(p ->> 'jezik'), '') is null then raise exception 'karta:jezik_fehlt'; end if;
    insert into public.karte (kod, naziv, jezik) values (v, coalesce(nullif(btrim(p ->> 'naziv'), ''), v), lower(btrim(p ->> 'jezik')));
  end if;
  update public.karte set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    zeitzone    = coalesce(nullif(btrim(p ->> 'zeitzone'), ''), zeitzone),
    trasse      = coalesce(p -> 'trasse', trasse),
    jezik       = coalesce(nullif(lower(btrim(p ->> 'jezik')), ''), jezik),
    aktiv       = coalesce((p ->> 'aktiv')::boolean, aktiv),
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = v;
  return (select to_jsonb(k) from public.karte k where k.kod = v);
end;
$$;

create or replace function public.admin_jezik_speichern(p_jezik text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v text := lower(btrim(p_jezik));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  insert into public.jezici (kod, naziv) values (v, coalesce(nullif(btrim(p ->> 'naziv'), ''), v)) on conflict (kod) do nothing;
  update public.jezici set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    ui_sprache  = case when p ? 'ui_sprache' then nullif(btrim(p ->> 'ui_sprache'), '') else ui_sprache end,
    geraet      = case when p ? 'geraet' then coalesce(array(select x from jsonb_array_elements_text(p -> 'geraet') x), '{}') else geraet end,
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = v;
  return (select to_jsonb(j) from public.jezici j where j.kod = v);
end;
$$;

commit;
