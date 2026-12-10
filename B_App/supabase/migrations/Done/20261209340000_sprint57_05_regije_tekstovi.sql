-- Sprint 57-05 (9. 12. 2026): tekstovi igre – regije karata hr / gb (region.HR_* / region.GB_*) i zemlje (land.HR, land.GB). de / hr / en;
-- ostali jezici kroz Übersetzung › Batch. Postojeći ključevi se ne prepisuju.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('region.HR_SR', 'de-DE', 'Zentralkroatien und Zagreb'),
    ('region.HR_SR', 'hr-HR', 'Središnja Hrvatska i Zagreb'),
    ('region.HR_SR', 'en-GB', 'Central Croatia and Zagreb'),
    ('region.HR_SJ', 'de-DE', 'Nordkroatien'),
    ('region.HR_SJ', 'hr-HR', 'Sjeverna Hrvatska'),
    ('region.HR_SJ', 'en-GB', 'Northern Croatia'),
    ('region.HR_SL', 'de-DE', 'Slawonien'),
    ('region.HR_SL', 'hr-HR', 'Slavonija'),
    ('region.HR_SL', 'en-GB', 'Slavonia'),
    ('region.HR_IK', 'de-DE', 'Istrien und Kvarner'),
    ('region.HR_IK', 'hr-HR', 'Istra i Kvarner'),
    ('region.HR_IK', 'en-GB', 'Istria and Kvarner'),
    ('region.HR_DA', 'de-DE', 'Dalmatien'),
    ('region.HR_DA', 'hr-HR', 'Dalmacija'),
    ('region.HR_DA', 'en-GB', 'Dalmatia'),
    ('region.GB_SC', 'de-DE', 'Schottland'),
    ('region.GB_SC', 'hr-HR', 'Škotska'),
    ('region.GB_SC', 'en-GB', 'Scotland'),
    ('region.GB_NE', 'de-DE', 'Nordengland'),
    ('region.GB_NE', 'hr-HR', 'Sjeverna Engleska'),
    ('region.GB_NE', 'en-GB', 'North of England'),
    ('region.GB_MW', 'de-DE', 'Midlands und Wales'),
    ('region.GB_MW', 'hr-HR', 'Midlands i Wales'),
    ('region.GB_MW', 'en-GB', 'Midlands and Wales'),
    ('region.GB_SW', 'de-DE', 'Südwestengland'),
    ('region.GB_SW', 'hr-HR', 'Jugozapadna Engleska'),
    ('region.GB_SW', 'en-GB', 'South West England'),
    ('region.GB_LS', 'de-DE', 'London und Südostengland'),
    ('region.GB_LS', 'hr-HR', 'London i jugoistočna Engleska'),
    ('region.GB_LS', 'en-GB', 'London and South East England'),
    ('region.GB_NI', 'de-DE', 'Nordirland'),
    ('region.GB_NI', 'hr-HR', 'Sjeverna Irska'),
    ('region.GB_NI', 'en-GB', 'Northern Ireland'),
    ('land.HR', 'de-DE', 'Kroatien'),
    ('land.HR', 'hr-HR', 'Hrvatska'),
    ('land.HR', 'en-GB', 'Croatia'),
    ('land.GB', 'de-DE', 'Vereinigtes Königreich'),
    ('land.GB', 'hr-HR', 'Ujedinjeno Kraljevstvo'),
    ('land.GB', 'en-GB', 'United Kingdom')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do nothing;
commit;
