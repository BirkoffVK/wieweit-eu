-- Sprint 75-06e (9. 12. 2026, Kresimir: „za Erfolge se mora prevesti ako nema prijevoda – svi moraju imati prijevode“):
-- Erfolgi u Übersetzung › Batch – područje 'erfolge' u postojećim funkcijama tekstova sučelja (admin_ui_offen / admin_ui_uebersetzung_speichern).
-- Šifra U:erfolge:<familija>.<polje> (name, text, text_eins, hinweis); izvor = erfolg_familien (njemački), pomoć = en-GB / hr-HR (erfolg_texte).
-- Sprema samo prijevode koji nedostaju (postojeći ostaju), ista provjera zamjenskih oznaka ({n}).
begin;

create or replace function public.admin_ui_offen(p_bereich text, p_sprache text, p_limit integer default 120, p_nach text default null::text)
returns jsonb
language plpgsql stable security definer set search_path to 'public' as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_bereich not in ('spiel', 'admin', 'erfolge') then raise exception 'admin:ui_bereich'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}-[A-Z]{2}$' or p_sprache = 'de-DE' then raise exception 'admin:sprache'; end if;
  if p_bereich = 'erfolge' then
    return coalesce((select jsonb_agg(z order by z ->> 'code') from (
      select jsonb_build_object(
               'code', 'U:erfolge:' || x.familie || '.' || x.feld,
               'quelle', to_jsonb(x.quelle),
               'hilfe', (select jsonb_object_agg(h.sprache, to_jsonb(case x.feld when 'name' then h.name when 'text' then h.text when 'text_eins' then h.text_eins else h.hinweis end))
                          from public.erfolg_texte h
                         where h.familie = x.familie and h.sprache in ('en-GB', 'hr-HR') and h.sprache <> p_sprache
                           and (case x.feld when 'name' then h.name when 'text' then h.text when 'text_eins' then h.text_eins else h.hinweis end) is not null)) z
        from (select f.id as familie, v.feld, v.quelle
                from public.erfolg_familien f
                cross join lateral (values ('name', f.name), ('text', f.text), ('text_eins', f.text_eins), ('hinweis', f.hinweis)) v(feld, quelle)
               where coalesce(btrim(v.quelle), '') <> '') x
        left join public.erfolg_texte t on t.familie = x.familie and t.sprache = p_sprache
       where (case x.feld when 'name' then t.name when 'text' then t.text when 'text_eins' then t.text_eins else t.hinweis end) is null
         and (p_nach is null or 'U:erfolge:' || x.familie || '.' || x.feld > p_nach)
       order by x.familie, x.feld
       limit greatest(1, least(coalesce(p_limit, 120), 400))) y), '[]'::jsonb);
  end if;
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
$function$;

create or replace function public.admin_ui_uebersetzung_speichern(p_bereich text, p_sprache text, p_zeilen jsonb)
returns jsonb
language plpgsql security definer set search_path to 'public' as $function$
declare
  z jsonb;
  d public.ui_texte;
  ph_q text[];
  ph_n text[];
  n int := 0;
  falsch int := 0;
  v_fam text;
  v_feld text;
  v_quelle text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_bereich not in ('spiel', 'admin', 'erfolge') then raise exception 'admin:ui_bereich'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}-[A-Z]{2}$' or p_sprache = 'de-DE' then raise exception 'admin:sprache'; end if;
  if p_bereich = 'erfolge' then
    for z in select * from jsonb_array_elements(coalesce(p_zeilen, '[]'::jsonb)) loop
      v_fam := split_part(z ->> 'schluessel', '.', 1);
      v_feld := split_part(z ->> 'schluessel', '.', 2);
      select case v_feld when 'name' then f.name when 'text' then f.text when 'text_eins' then f.text_eins when 'hinweis' then f.hinweis end
        into v_quelle from public.erfolg_familien f where f.id = v_fam;
      if v_quelle is null or jsonb_typeof(z -> 'wert') <> 'string' or coalesce(btrim(z ->> 'wert'), '') = '' then
        falsch := falsch + 1;
        continue;
      end if;
      select coalesce(array_agg(distinct m[1] order by m[1]), '{}') into ph_q from regexp_matches(v_quelle, '\{(\w+)\}', 'g') m;
      select coalesce(array_agg(distinct m[1] order by m[1]), '{}') into ph_n from regexp_matches(z ->> 'wert', '\{(\w+)\}', 'g') m;
      if ph_q is distinct from ph_n then
        falsch := falsch + 1;
        continue;
      end if;
      insert into public.erfolg_texte as t (familie, sprache, name, text, text_eins, hinweis, geaendert)
      values (v_fam, p_sprache,
              case when v_feld = 'name' then z ->> 'wert' end, case when v_feld = 'text' then z ->> 'wert' end,
              case when v_feld = 'text_eins' then z ->> 'wert' end, case when v_feld = 'hinweis' then z ->> 'wert' end, now())
      on conflict (familie, sprache) do update set
        name = coalesce(t.name, excluded.name), text = coalesce(t.text, excluded.text),
        text_eins = coalesce(t.text_eins, excluded.text_eins), hinweis = coalesce(t.hinweis, excluded.hinweis), geaendert = now();
      n := n + 1;
    end loop;
    perform public.admin_protokoll_schreiben('uebersetzt', null, 'erfolge', jsonb_build_object('sprache', p_sprache, 'n', n, 'falsch', falsch));
    return jsonb_build_object('gespeichert', n, 'falsch', falsch);
  end if;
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
$function$;

commit;
