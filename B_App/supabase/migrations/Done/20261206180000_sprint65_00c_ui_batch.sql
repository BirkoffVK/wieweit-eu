-- Sprint 65-00c: tekstovi sučelja igre i admina kroz Übersetzung › Batch (vrste „Sučelje igre“ / „Sučelje admina“).
--   admin_ui_offen(p_bereich, p_sprache, p_limit, p_nach) – ključevi bez prijevoda ili zastarjeli, uz njemački izvor (+ en-GB / hr-HR kao pomoć)
--   admin_ui_uebersetzung_speichern(p_bereich, p_sprache, p_zeilen) – upis (qa = ki); ljudski prijevod se prepisuje samo kad je zastario;
--                                                    zamjene {…} moraju biti iste kao u izvoru (inače se redak preskače); novi jezik se upisuje
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_ui_offen(p_bereich text, p_sprache text, p_limit int default 120, p_nach text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_bereich not in ('spiel', 'admin') then raise exception 'admin:ui_bereich'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}-[A-Z]{2}$' or p_sprache = 'de-DE' then raise exception 'admin:sprache'; end if;
  return coalesce((select jsonb_agg(z order by z ->> 'code') from (
    select jsonb_build_object(
             'code', 'U:' || p_bereich || ':' || d.schluessel,
             'quelle', d.wert,
             'hilfe', (select jsonb_object_agg(h.sprache, h.wert) from public.ui_texte h
                        where h.bereich = d.bereich and h.schluessel = d.schluessel and h.sprache in ('en-GB', 'hr-HR') and h.sprache <> p_sprache
                          and not h.veraltet)) z
      from public.ui_texte d
      left join public.ui_texte t on t.bereich = d.bereich and t.schluessel = d.schluessel and t.sprache = p_sprache
     where d.bereich = p_bereich and d.sprache = 'de-DE' and d.aktiv
       and (t.schluessel is null or t.veraltet)
       and (p_nach is null or 'U:' || p_bereich || ':' || d.schluessel > p_nach)
     order by d.schluessel
     limit greatest(1, least(coalesce(p_limit, 120), 400))) x), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_ui_offen(text, text, int, text) from public, anon;
grant execute on function public.admin_ui_offen(text, text, int, text) to authenticated;

-- p_zeilen = [{ "schluessel": "...", "wert": "…" | { "one": "…", "other": "…" } }]
create or replace function public.admin_ui_uebersetzung_speichern(p_bereich text, p_sprache text, p_zeilen jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  z jsonb;
  d public.ui_texte;
  ph_q text[];
  ph_n text[];
  n int := 0;
  falsch int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_bereich not in ('spiel', 'admin') then raise exception 'admin:ui_bereich'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}-[A-Z]{2}$' or p_sprache = 'de-DE' then raise exception 'admin:sprache'; end if;
  insert into public.ui_sprachen (code, spiel, admin) values (p_sprache, p_bereich = 'spiel', p_bereich = 'admin')
  on conflict (code) do update set spiel = ui_sprachen.spiel or excluded.spiel, admin = ui_sprachen.admin or excluded.admin;
  for z in select * from jsonb_array_elements(coalesce(p_zeilen, '[]'::jsonb)) loop
    select * into d from public.ui_texte where bereich = p_bereich and schluessel = z ->> 'schluessel' and sprache = 'de-DE' and aktiv;
    if d.schluessel is null or jsonb_typeof(z -> 'wert') not in ('string', 'object')
       or (jsonb_typeof(z -> 'wert') = 'object' and not (z -> 'wert') ? 'other') then
      falsch := falsch + 1;
      continue;
    end if;
    select coalesce(array_agg(distinct m[1] order by m[1]), '{}') into ph_q from regexp_matches(d.wert::text, '\{(\w+)\}', 'g') m;
    select coalesce(array_agg(distinct m[1] order by m[1]), '{}') into ph_n from regexp_matches((z -> 'wert')::text, '\{(\w+)\}', 'g') m;
    if ph_q is distinct from ph_n then
      falsch := falsch + 1;
      continue;
    end if;
    insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
    values (p_bereich, d.schluessel, p_sprache, z -> 'wert', 'ki', false, now())
    on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now()
    where t.qa in ('ki', 'import') or t.veraltet;        -- ljudski prijevod ostaje dok ne zastari
    n := n + 1;
  end loop;
  perform public.admin_protokoll_schreiben('uebersetzt', null, 'ui_' || p_bereich, jsonb_build_object('sprache', p_sprache, 'n', n, 'falsch', falsch));
  return jsonb_build_object('gespeichert', n, 'falsch', falsch);
end;
$$;
revoke all on function public.admin_ui_uebersetzung_speichern(text, text, jsonb) from public, anon;
grant execute on function public.admin_ui_uebersetzung_speichern(text, text, jsonb) to authenticated;
