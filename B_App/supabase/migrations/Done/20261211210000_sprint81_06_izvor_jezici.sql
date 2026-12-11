-- Sprint 81-06 (Kresimir 11. 12. 2026): admin – dodatni jezici izvora pitanja (npr. de-CH: chf, chi) i stanje prijevoda po jeziku
-- (Vožnja: pitanja i odgovori; Duel: pitanja) po izdanju. Prijevode upisuje druga sesija / Übersetzung; ovdje samo stanje i izbor jezika.

create or replace function public.admin_izvor_jezici(p_id text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare z public.zielgruppen;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into z from public.zielgruppen where id = p_id;
  if z.id is null then raise exception 'izvor:nepoznat' using errcode = 'P0001'; end if;
  return jsonb_build_object(
    'sprache', z.sprache,
    'dodatni', to_jsonb(z.dodatni_jezici),
    'moguci', coalesce((select jsonb_agg(jsonb_build_object('kod', j.kod, 'naziv', j.naziv) order by j.reihenfolge, j.kod)
                          from public.jezici j where j.kod <> z.sprache), '[]'::jsonb),
    'stand', coalesce((
      select jsonb_agg(jsonb_build_object(
               'sprache', x.sprache, 'edition', e.edition,
               'fragen', e.fragen,
               'fragen_text', (select count(*) from public.katalog_fragen f
                                 join public.katalog_fragen_text t on t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code
                                                                  and t.sprache = x.sprache and coalesce(btrim(t.frage), '') <> ''
                                where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv),
               'antworten', (select count(*) from public.katalog_antworten a where a.zielgruppe = z.id and a.edition = e.edition and a.aktiv),
               'antworten_text', (select count(*) from public.katalog_antworten a
                                    join public.katalog_antworten_text t on t.zielgruppe = a.zielgruppe and t.edition = a.edition and t.code = a.code
                                                                        and t.sprache = x.sprache and coalesce(btrim(t.name), '') <> ''
                                   where a.zielgruppe = z.id and a.edition = e.edition and a.aktiv),
               'duel', (select count(*) from public.duell_fragen d where d.zielgruppe = z.id and d.edition = 'ed_' || e.edition),
               'duel_text', (select count(*) from public.duell_fragen d
                               where d.zielgruppe = z.id and d.edition = 'ed_' || e.edition
                                 and exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = x.sprache and coalesce(btrim(t.text), '') <> '')))
             order by x.n, e.edition)
        from unnest(z.dodatni_jezici) with ordinality x(sprache, n)
        cross join (select f.edition, count(*) as fragen from public.katalog_fragen f where f.zielgruppe = z.id and f.aktiv group by f.edition) e), '[]'::jsonb));
end;
$$;
revoke all on function public.admin_izvor_jezici(text) from public, anon;
grant execute on function public.admin_izvor_jezici(text) to authenticated;

create or replace function public.admin_izvor_dodatni_setzen(p_id text, p_jezici text[])
returns text[]
language plpgsql security definer set search_path = ''
as $$
declare v text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := array(select distinct x from unnest(coalesce(p_jezici, '{}')) x where coalesce(btrim(x), '') <> '' order by 1);
  update public.zielgruppen set dodatni_jezici = v where id = p_id; -- provjera: okidač zielgruppen_jezici
  if not found then raise exception 'izvor:nepoznat' using errcode = 'P0001'; end if;
  perform public.admin_protokoll_schreiben('izvor_jezici', null, p_id, jsonb_build_object('dodatni', v));
  return v;
end;
$$;
revoke all on function public.admin_izvor_dodatni_setzen(text, text[]) from public, anon;
grant execute on function public.admin_izvor_dodatni_setzen(text, text[]) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.iz_dodatni', 'de-DE', 'admin', to_jsonb('Weitere Sprachen der Quelle'::text), 'quelle'),
('admin.iz_dodatni', 'en-GB', 'admin', to_jsonb('Additional languages of the source'::text), 'import'),
('admin.iz_dodatni', 'hr-HR', 'admin', to_jsonb('Dodatni jezici izvora'::text), 'import'),
('admin.iz_dodatni_h', 'de-DE', 'admin', to_jsonb('Dieselben Fragen, Antworten und Duell-Fragen, 1:1 übersetzt (z. B. Schweiz: chf, chi). Ein Spiel mit dieser Quelle läuft in allen Sprachen: gleiche Tagesfragen, eine Tabelle, Antworten zählen in jeder Sprache. Ohne Übersetzung sieht der Spieler die Grundsprache.'::text), 'quelle'),
('admin.iz_dodatni_h', 'en-GB', 'admin', to_jsonb('The same questions, answers and duel questions, translated 1:1 (e.g. Switzerland: chf, chi). A game with this source runs in all languages: same daily questions, one table, answers count in every language. Without a translation the player sees the base language.'::text), 'import'),
('admin.iz_dodatni_h', 'hr-HR', 'admin', to_jsonb('Ista pitanja, odgovori i duel-pitanja, prevedeni 1:1 (npr. Švicarska: chf, chi). Igra s ovim izvorom radi na svim jezicima: ista pitanja dana, jedna ljestvica, odgovor vrijedi na svakom jeziku. Bez prijevoda igrač vidi osnovni jezik.'::text), 'import'),
('admin.iz_dodatni_spremi', 'de-DE', 'admin', to_jsonb('Sprachen speichern'::text), 'quelle'),
('admin.iz_dodatni_spremi', 'en-GB', 'admin', to_jsonb('Save languages'::text), 'import'),
('admin.iz_dodatni_spremi', 'hr-HR', 'admin', to_jsonb('Spremi jezike'::text), 'import'),
('admin.iz_dodatni_ok', 'de-DE', 'admin', to_jsonb('Weitere Sprachen gespeichert: {jezici}. Neu zusammengestellte Tage enthalten die Übersetzungen.'::text), 'quelle'),
('admin.iz_dodatni_ok', 'en-GB', 'admin', to_jsonb('Additional languages saved: {jezici}. Newly composed days contain the translations.'::text), 'import'),
('admin.iz_dodatni_ok', 'hr-HR', 'admin', to_jsonb('Dodatni jezici spremljeni: {jezici}. Nanovo složeni dani sadrže prijevode.'::text), 'import'),
('admin.iz_jezici_stand', 'de-DE', 'admin', to_jsonb('Übersetzungsstand je Sprache'::text), 'quelle'),
('admin.iz_jezici_stand', 'en-GB', 'admin', to_jsonb('Translation status per language'::text), 'import'),
('admin.iz_jezici_stand', 'hr-HR', 'admin', to_jsonb('Stanje prijevoda po jeziku'::text), 'import'),
('admin.iz_jezici_zeile', 'de-DE', 'admin', to_jsonb('{sprache} · ed_{ed}: Fragen {f} / {fv} · Antworten {a} / {av} · Duell {d} / {dv}'::text), 'quelle'),
('admin.iz_jezici_zeile', 'en-GB', 'admin', to_jsonb('{sprache} · ed_{ed}: questions {f} / {fv} · answers {a} / {av} · duel {d} / {dv}'::text), 'import'),
('admin.iz_jezici_zeile', 'hr-HR', 'admin', to_jsonb('{sprache} · ed_{ed}: pitanja {f} / {fv} · odgovori {a} / {av} · duel {d} / {dv}'::text), 'import'),
('admin.iz_fehler_izvor_dodatni_jezik', 'de-DE', 'admin', to_jsonb('Weitere Sprache unbekannt oder gleich der Grundsprache.'::text), 'quelle'),
('admin.iz_fehler_izvor_dodatni_jezik', 'en-GB', 'admin', to_jsonb('Additional language unknown or same as the base language.'::text), 'import'),
('admin.iz_fehler_izvor_dodatni_jezik', 'hr-HR', 'admin', to_jsonb('Dodatni jezik je nepoznat ili isti kao osnovni.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
