-- Sprint 65-00b: ui_texte_sync vraća i popis NOVIH ključeva (neu_keys) – build za njih iz datoteka prenosi i prijevode koje je napisao razvoj
-- (npr. novi admin ključ s en/hr tekstom); postojeći tekstovi i brisanja u adminu ostaju netaknuti (prijevod se uzima samo za novi ključ).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.ui_texte_sync(p_bereich text, p_master jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  neu text[];
  weg int;
  zurueck int;
begin
  if p_bereich not in ('spiel', 'admin') or jsonb_typeof(p_master) is distinct from 'object' then raise exception 'ui_texte_sync: krivi ulaz'; end if;
  with ins as (
    insert into public.ui_texte (bereich, schluessel, sprache, wert, qa)
    select p_bereich, m.key, 'de-DE', m.value, 'quelle'
      from jsonb_each(p_master) m
     where left(m.key, 1) <> '_'
    on conflict (bereich, schluessel, sprache) do nothing
    returning schluessel)
  select coalesce(array_agg(schluessel), '{}') into neu from ins;
  update public.ui_texte t set aktiv = false, geaendert = now()
   where t.bereich = p_bereich and t.aktiv and not (p_master ? t.schluessel);
  get diagnostics weg = row_count;
  update public.ui_texte t set aktiv = true, geaendert = now()
   where t.bereich = p_bereich and not t.aktiv and p_master ? t.schluessel;
  get diagnostics zurueck = row_count;
  return jsonb_build_object('neu', cardinality(neu), 'neu_keys', to_jsonb(neu), 'inaktiv', weg, 'wieder', zurueck);
end;
$$;
revoke all on function public.ui_texte_sync(text, jsonb) from public, anon, authenticated;
grant execute on function public.ui_texte_sync(text, jsonb) to service_role;
