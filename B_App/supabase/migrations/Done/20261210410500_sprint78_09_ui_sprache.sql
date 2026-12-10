-- Sprint 78-09 (Č4 Novi jezik sučelja, B7; 10. 12. 2026): novi jezik sučelja igre i njegovo stanje – sučelje igre, Erfolgi, nazivi i
-- tekstovi kolodvora PO KARTI, provjera zamjena {…} prema njemačkom, u izborniku. Tekstovi su u bazi – izbornik vrijedi bez builda.
begin;

create or replace function public.admin_ui_sprache_neu(p_code text, p_basis text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_code !~ '^[a-z]{2,3}-[A-Z]{2}$' then raise exception 'sprache:kod' using errcode = 'P0001'; end if;
  if exists (select 1 from public.ui_sprachen where code = p_code) then raise exception 'sprache:postoji' using errcode = 'P0001'; end if;
  if p_basis is not null and not exists (select 1 from public.ui_sprachen where code = p_basis) then raise exception 'sprache:basis' using errcode = 'P0001'; end if;
  insert into public.ui_sprachen (code, basis, spiel, admin, im_menue, geaendert) values (p_code, p_basis, true, false, false, now());
  perform public.admin_protokoll_schreiben('ui_sprache_neu', null, p_code, jsonb_build_object('basis', p_basis));
  return (select to_jsonb(s) from public.ui_sprachen s where s.code = p_code);
end;
$$;

create or replace function public.admin_ui_sprache_stand(p_code text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare s public.ui_sprachen; v_l text := left(p_code, 2);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into s from public.ui_sprachen where code = p_code;
  if s.code is null then raise exception 'sprache:nepoznat' using errcode = 'P0001'; end if;
  return jsonb_build_object(
    'code', s.code, 'basis', s.basis, 'im_menue', s.im_menue,
    'ui', jsonb_build_object(
      'gesamt', (select count(*) from public.ui_texte where bereich = 'spiel' and aktiv and sprache = 'de-DE'),
      'n', (select count(distinct d.schluessel) from public.ui_texte d where d.bereich = 'spiel' and d.aktiv and d.sprache = 'de-DE'
              and exists (select 1 from public.ui_texte x where x.bereich = 'spiel' and x.schluessel = d.schluessel and x.wert is not null
                            and x.sprache in (s.code, coalesce(s.basis, s.code)))),
      -- zamjene {…} koje se razlikuju od njemačkog (samo vlastiti retci jezika)
      'zamjene', coalesce((select jsonb_agg(x.schluessel order by x.schluessel) from (
          select t.schluessel from public.ui_texte t join public.ui_texte d on d.bereich = t.bereich and d.schluessel = t.schluessel and d.sprache = 'de-DE'
           where t.bereich = 'spiel' and t.aktiv and t.sprache = s.code and t.wert is not null
             and (select coalesce(array_agg(distinct m[1] order by m[1]), '{}') from regexp_matches(t.wert::text, '\{([a-z_]+)\}', 'g') m)
                 is distinct from (select coalesce(array_agg(distinct m[1] order by m[1]), '{}') from regexp_matches(d.wert::text, '\{([a-z_]+)\}', 'g') m)
           limit 50) x), '[]'::jsonb)),
    'erfolge', jsonb_build_object('gesamt', (select count(*) from public.erfolg_familien),
                                  'n', (select count(distinct familie) from public.erfolg_texte where left(sprache, 2) = v_l and coalesce(name, text) is not null)),
    'karte', coalesce((select jsonb_agg(jsonb_build_object('karta', k.kod, 'naziv', k.naziv, 'jezik', k.jezik,
                  'kolodvori', (select count(*) from public.netz_orte o where o.karta = k.kod and o.aktiv),
                  'nazivi', (select count(*) from public.netz_texte t join public.netz_orte o on o.karta = t.karta and o.id = t.ort and o.aktiv
                              where t.karta = k.kod and t.sprache = v_l and coalesce(t.name, '') <> ''),
                  'tekstovi', (select count(*) from public.netz_texte t join public.netz_orte o on o.karta = t.karta and o.id = t.ort and o.aktiv
                                where t.karta = k.kod and t.sprache = v_l and coalesce(t.text, '') <> '')) order by k.reihenfolge, k.kod)
               from public.karte k where k.aktiv), '[]'::jsonb)
  );
end;
$$;

revoke all on function public.admin_ui_sprache_neu(text, text), public.admin_ui_sprache_stand(text) from public, anon;
grant execute on function public.admin_ui_sprache_neu(text, text), public.admin_ui_sprache_stand(text) to authenticated;

commit;
