-- Sprint 74-09 (9. 12. 2026): tekstovi admina – Editor › Grupe. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.gr_titel', 'de-DE', 'Gruppen'),
    ('admin.gr_titel', 'hr-HR', 'Grupe'),
    ('admin.gr_titel', 'en-GB', 'Groups'),
    ('admin.gr_hinweis', 'de-DE', 'Namen der 24 Gruppen und 144 Untergruppen je Zielgruppe. Die Codes sind für Fahren und Duell und alle Ausgaben gleich; der Name ist für jede Zielgruppe lokalisiert. Ohne Namen gibt es keinen Ersatz aus einer anderen Sprache.'),
    ('admin.gr_hinweis', 'hr-HR', 'Nazivi 24 grupe i 144 podgrupe po ciljnoj skupini. Šifre su iste za Vožnju i Duel i sva izdanja; naziv je lokaliziran za svaku skupinu. Bez naziva nema zamjene iz drugog jezika.'),
    ('admin.gr_hinweis', 'en-GB', 'Names of the 24 groups and 144 subgroups per target group. Codes are the same for Drive and Duel and all editions; the name is localised for each group. Without a name there is no fallback from another language.'),
    ('admin.gr_kod', 'de-DE', 'Code'),
    ('admin.gr_kod', 'hr-HR', 'Šifra'),
    ('admin.gr_kod', 'en-GB', 'Code'),
    ('admin.gr_name', 'de-DE', 'Name'),
    ('admin.gr_name', 'hr-HR', 'Naziv'),
    ('admin.gr_name', 'en-GB', 'Name'),
    ('admin.gr_fehlt', 'de-DE', 'fehlt'),
    ('admin.gr_fehlt', 'hr-HR', 'nedostaje'),
    ('admin.gr_fehlt', 'en-GB', 'missing'),
    ('admin.gr_fehlen_n', 'de-DE', '{n} Namen fehlen'),
    ('admin.gr_fehlen_n', 'hr-HR', 'nedostaje naziva: {n}'),
    ('admin.gr_fehlen_n', 'en-GB', '{n} names missing'),
    ('admin.gr_alle_da', 'de-DE', 'Alle Namen vorhanden ✓'),
    ('admin.gr_alle_da', 'hr-HR', 'Svi nazivi postoje ✓'),
    ('admin.gr_alle_da', 'en-GB', 'All names present ✓'),
    ('admin.gr_speichern', 'de-DE', 'Änderungen speichern ({n})'),
    ('admin.gr_speichern', 'hr-HR', 'Spremi izmjene ({n})'),
    ('admin.gr_speichern', 'en-GB', 'Save changes ({n})'),
    ('admin.gr_gespeichert', 'de-DE', 'Gespeichert: {n}'),
    ('admin.gr_gespeichert', 'hr-HR', 'Spremljeno: {n}'),
    ('admin.gr_gespeichert', 'en-GB', 'Saved: {n}'),
    ('admin.gr_fehler_leer', 'de-DE', 'Der Name darf nicht leer sein.'),
    ('admin.gr_fehler_leer', 'hr-HR', 'Naziv ne smije biti prazan.'),
    ('admin.gr_fehler_leer', 'en-GB', 'The name must not be empty.'),
    ('admin.app_pk_gruppe_name', 'de-DE', 'Gruppenname'),
    ('admin.app_pk_gruppe_name', 'hr-HR', 'Naziv grupe'),
    ('admin.app_pk_gruppe_name', 'en-GB', 'Group name')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;
