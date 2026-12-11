-- Sprint 81-11 (Kresimir 11. 12. 2026: „ne uspoređuj to tako – njemački ed_01 smo izbacili; trebalo bi biti ili ima ili nema“):
-- Jezici u igri – sadržaj (pitanja, odgovori, duel, kolodvori) se ne uspoređuje s njemačkim: admin pokazuje ima / nema (broj na prelazak mišem).
-- Brojevi po NAŠOJ oznaci jezika sadržaja (jezici.ui_sprache = jezik sučelja: de-AT → at, de-CH → chd, fr-CH → chf), inače prva dva slova
-- (en-US → en, sr-ME → sr). Sučelje i Erfolgi kao do sada (postotak – isti popis tekstova za sve jezike). Zamjenjuje usporedbu iz 81-08.
create or replace function public.admin_sprachen_stand()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  with
  ui as (select s.code, count(distinct t.schluessel) n
           from public.ui_sprachen s
           join public.ui_texte t on t.bereich = 'spiel' and t.aktiv and t.wert is not null
                                 and t.sprache in (s.code, coalesce(s.basis, s.code))
          group by s.code),
  kf as (select sprache l, count(*) n from public.katalog_fragen_text where coalesce(btrim(frage), '') <> '' group by 1),
  ka as (select sprache l, count(*) n from public.katalog_antworten_text where coalesce(btrim(name), '') <> '' group by 1),
  du as (select sprache l, count(*) n from public.duell_texte where coalesce(btrim(text), '') <> '' group by 1),
  nz as (select sprache l, count(*) n from public.netz_texte where text <> '' group by 1),
  er as (select left(sprache, 2) l, count(distinct familie) n from public.erfolg_texte where coalesce(name, text) is not null group by 1),
  -- jezik sadržaja retka: naša oznaka (jezici) ili prva dva slova jezika sučelja
  sp as (select s.*, coalesce((select j.kod from public.jezici j where j.ui_sprache = s.code order by j.reihenfolge limit 1), left(s.code, 2)) as inhalt
           from public.ui_sprachen s where s.spiel)
  select jsonb_build_object(
    'gesamt', jsonb_build_object(
      'ui', (select count(*) from public.ui_texte where bereich = 'spiel' and aktiv and sprache = 'de-DE'),
      'erfolge', (select count(*) from public.erfolg_familien)),
    'sprachen', coalesce(jsonb_agg(jsonb_build_object(
      'code', s.code, 'basis', s.basis, 'im_menue', s.im_menue, 'inhalt', s.inhalt,
      'ui', coalesce(ui.n, 0),
      'fragen', coalesce(kf.n, 0), 'antworten', coalesce(ka.n, 0), 'duell', coalesce(du.n, 0), 'netz', coalesce(nz.n, 0),
      'erfolge', case when left(s.code, 2) = 'de' then (select count(*) from public.erfolg_familien) else coalesce(er.n, 0) end)
      order by s.im_menue desc, s.code), '[]'::jsonb))
    into r
    from sp s
    left join ui on ui.code = s.code
    left join kf on kf.l = s.inhalt
    left join ka on ka.l = s.inhalt
    left join du on du.l = s.inhalt
    left join nz on nz.l = s.inhalt
    left join er on er.l = left(s.code, 2);
  return r;
end;
$$;
revoke all on function public.admin_sprachen_stand() from public, anon;
grant execute on function public.admin_sprachen_stand() to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.sp_inhalt', 'de-DE', 'admin', to_jsonb('Inhalt: {kod}'::text), 'quelle'),
('admin.sp_inhalt', 'en-GB', 'admin', to_jsonb('Content: {kod}'::text), 'import'),
('admin.sp_inhalt', 'hr-HR', 'admin', to_jsonb('Sadržaj: {kod}'::text), 'import'),
('admin.sp_hinweis', 'de-DE', 'admin', to_jsonb('Inhalt (Fragen, Antworten, Duell, Bahnhöfe): ✓ = vorhanden, – = keiner (Anzahl beim Darüberfahren); gezählt nach dem Inhaltscode der Sprache (de-AT → at, de-CH → chd). Oberfläche und Erfolge: Anteil übersetzt. Das Häkchen wirkt sofort; wer die Sprache schon gewählt hat, behält sie; Tester sehen immer alle Sprachen.'::text), 'quelle'),
('admin.sp_hinweis', 'en-GB', 'admin', to_jsonb('Content (questions, answers, duel, stations): ✓ = present, – = none (count on hover); counted by the language''s content code (de-AT → at, de-CH → chd). Interface and achievements: share translated. The tick applies immediately; anyone who already chose the language keeps it; testers always see all languages.'::text), 'import'),
('admin.sp_hinweis', 'hr-HR', 'admin', to_jsonb('Sadržaj (pitanja, odgovori, duel, kolodvori): ✓ = ima, – = nema (broj kad se prijeđe mišem); broji se po oznaci sadržaja jezika (de-AT → at, de-CH → chd). Sučelje i Postignuća: udio prevedenog. Kvačica djeluje odmah; tko je jezik već odabrao, zadržava ga; testeri uvijek vide sve jezike.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
