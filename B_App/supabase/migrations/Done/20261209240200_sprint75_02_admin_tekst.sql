-- Sprint 75-02 (9. 12. 2026): tekst admina – Stanje igre: aktivna skupina bez pitanja za buduće dane. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, v.w::jsonb, case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.app_gen_p_gruppe', 'de-DE', '{"one": "{name}: {n} Tag ohne Fragen ab {ab} – im Fragenplan oben zusammenstellen.", "other": "{name}: {n} Tage ohne Fragen ab {ab} – im Fragenplan oben zusammenstellen."}'),
    ('admin.app_gen_p_gruppe', 'hr-HR', '{"one": "{name}: {n} dan bez pitanja od {ab} – složi ih u Planu pitanja gore.", "few": "{name}: {n} dana bez pitanja od {ab} – složi ih u Planu pitanja gore.", "other": "{name}: {n} dana bez pitanja od {ab} – složi ih u Planu pitanja gore."}'),
    ('admin.app_gen_p_gruppe', 'en-GB', '{"one": "{name}: {n} day without questions from {ab} – build it in the question plan above.", "other": "{name}: {n} days without questions from {ab} – build them in the question plan above."}')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;
