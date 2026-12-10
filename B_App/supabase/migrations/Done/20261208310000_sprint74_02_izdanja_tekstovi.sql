-- Sprint 74-02 (8. 12. 2026): tekstovi admina – kartica Inhalte › Izdanja (admin.izd_*), naziv radnje u dnevniku. de / hr / en; zrcalo usklađeno.
begin;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'de-DE', v.w::jsonb, 'quelle', false, now()
  from (values
    ('admin.izd_titel', '"Ausgaben"'),
    ('admin.izd_hinweis', '"Pro Zielgruppe ihre Ausgaben: Übersetzung, Freigabe, für wie viele Tage sie reichen und wann sie im Spiel sind. In den Spielplan kommen nur fertige Ausgaben."'),
    ('admin.izd_ablauf', '"Ablauf: Übersetzung (Chat) → Auswahl und Freigabe im Editor → „Ausgabe fertig“ → Spielplan."'),
    ('admin.izd_ausgabe', '"Ausgabe"'),
    ('admin.izd_status', '"Status"'),
    ('admin.izd_fragen', '"Fragen"'),
    ('admin.izd_uebersetzt', '"Übersetzung"'),
    ('admin.izd_freigegeben', '"Freigegeben"'),
    ('admin.izd_tage', '"Reicht für"'),
    ('admin.izd_im_spiel', '"Im Spiel"'),
    ('admin.izd_st_in_arbeit', '"in Arbeit"'),
    ('admin.izd_st_fertig', '"fertig"'),
    ('admin.izd_st_archiv', '"Archiv"'),
    ('admin.izd_vollstaendig', '"✓ vollständig"'),
    ('admin.izd_offen', '"{n} Fragen offen"'),
    ('admin.izd_offen_antw', '"{n} Antworten ohne Namen"'),
    ('admin.izd_von_bis', '"{von} – {bis}"'),
    ('admin.izd_inaktiv', '"+ {n} ausgeschlossen"'),
    ('admin.izd_editor', '"Im Editor"'),
    ('admin.izd_knopf_fertig', '"Ausgabe fertig"'),
    ('admin.izd_knopf_zurueck', '"Zurück in Arbeit"'),
    ('admin.izd_knopf_archiv', '"Archivieren"'),
    ('admin.izd_frage_fertig', '"Ausgabe {ed} für {zg} als fertig markieren? Danach kann sie in den Spielplan."'),
    ('admin.izd_ok', '"Gespeichert: {zg} · {ed} → {status}"'),
    ('admin.izd_warn_fertig', '"Als fertig markiert, aber nicht mehr vollständig – im Editor prüfen."'),
    ('admin.izd_spiel', '"Spiel: {spiele}"'),
    ('admin.izd_kein_spiel', '"noch in keinem Spiel"'),
    ('admin.izd_ohne', '"Ohne Fragen: {liste}"'),
    ('admin.izd_leer', '"Noch keine Zielgruppe mit Fragen."'),
    ('admin.izd_fehler_leer', '"Diese Ausgabe hat keine aktiven Fragen."'),
    ('admin.izd_fehler_nicht_uebersetzt', '"Noch nicht alles übersetzt (Fragen oder Antworten ohne Text)."'),
    ('admin.izd_fehler_nicht_freigegeben', '"Noch nicht alle Fragen freigegeben (Editor › Katalog)."'),
    ('admin.izd_fehler_status', '"Unbekannter Status."'),
    ('admin.app_pk_izdanje_status', '"Ausgabe-Status"'),
    ('admin.izd_tage_n', '{"one": "{n} Tag", "other": "{n} Tage"}')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'hr-HR', v.w::jsonb, 'ki', false, now()
  from (values
    ('admin.izd_titel', '"Izdanja"'),
    ('admin.izd_hinweis', '"Po ciljnoj skupini njezina izdanja: prijevod, odobrenje, za koliko dana su dovoljna i kada su u igri. U plan igre ulaze samo gotova izdanja."'),
    ('admin.izd_ablauf', '"Postupak: prijevod (chat) → izbor i odobrenje u Editoru → „Izdanje gotovo“ → plan igre."'),
    ('admin.izd_ausgabe', '"Izdanje"'),
    ('admin.izd_status', '"Status"'),
    ('admin.izd_fragen', '"Pitanja"'),
    ('admin.izd_uebersetzt', '"Prijevod"'),
    ('admin.izd_freigegeben', '"Odobreno"'),
    ('admin.izd_tage', '"Dovoljno za"'),
    ('admin.izd_im_spiel', '"U igri"'),
    ('admin.izd_st_in_arbeit', '"u pripremi"'),
    ('admin.izd_st_fertig', '"gotovo"'),
    ('admin.izd_st_archiv', '"arhiva"'),
    ('admin.izd_vollstaendig', '"✓ potpun"'),
    ('admin.izd_offen', '"otvoreno pitanja: {n}"'),
    ('admin.izd_offen_antw', '"odgovora bez naziva: {n}"'),
    ('admin.izd_von_bis', '"{von} – {bis}"'),
    ('admin.izd_inaktiv', '"+ {n} isključeno"'),
    ('admin.izd_editor', '"U Editoru"'),
    ('admin.izd_knopf_fertig', '"Izdanje gotovo"'),
    ('admin.izd_knopf_zurueck', '"Vrati u pripremu"'),
    ('admin.izd_knopf_archiv', '"U arhivu"'),
    ('admin.izd_frage_fertig', '"Označiti izdanje {ed} za {zg} kao gotovo? Nakon toga može ući u plan igre."'),
    ('admin.izd_ok', '"Spremljeno: {zg} · {ed} → {status}"'),
    ('admin.izd_warn_fertig', '"Označeno kao gotovo, ali više nije potpuno – provjeri u Editoru."'),
    ('admin.izd_spiel', '"Igra: {spiele}"'),
    ('admin.izd_kein_spiel', '"još ni u jednoj igri"'),
    ('admin.izd_ohne', '"Bez pitanja: {liste}"'),
    ('admin.izd_leer', '"Još nijedna ciljna skupina nema pitanja."'),
    ('admin.izd_fehler_leer', '"Ovo izdanje nema aktivnih pitanja."'),
    ('admin.izd_fehler_nicht_uebersetzt', '"Još nije sve prevedeno (pitanja ili odgovori bez teksta)."'),
    ('admin.izd_fehler_nicht_freigegeben', '"Još nisu sva pitanja odobrena (Editor › Katalog)."'),
    ('admin.izd_fehler_status', '"Nepoznat status."'),
    ('admin.app_pk_izdanje_status', '"Status izdanja"'),
    ('admin.izd_tage_n', '{"one": "{n} dan", "few": "{n} dana", "other": "{n} dana"}')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'admin' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'en-GB', v.w::jsonb, 'ki', false, now()
  from (values
    ('admin.izd_titel', '"Editions"'),
    ('admin.izd_hinweis', '"Each target group with its editions: translation, approval, how many days they last and when they are in the game. Only finished editions go into the schedule."'),
    ('admin.izd_ablauf', '"Steps: translation (chat) → selection and approval in the editor → “Edition finished” → schedule."'),
    ('admin.izd_ausgabe', '"Edition"'),
    ('admin.izd_status', '"Status"'),
    ('admin.izd_fragen', '"Questions"'),
    ('admin.izd_uebersetzt', '"Translation"'),
    ('admin.izd_freigegeben', '"Approved"'),
    ('admin.izd_tage', '"Lasts"'),
    ('admin.izd_im_spiel', '"In the game"'),
    ('admin.izd_st_in_arbeit', '"in progress"'),
    ('admin.izd_st_fertig', '"finished"'),
    ('admin.izd_st_archiv', '"archive"'),
    ('admin.izd_vollstaendig', '"✓ complete"'),
    ('admin.izd_offen', '"{n} questions open"'),
    ('admin.izd_offen_antw', '"{n} answers without a name"'),
    ('admin.izd_von_bis', '"{von} – {bis}"'),
    ('admin.izd_inaktiv', '"+ {n} excluded"'),
    ('admin.izd_editor', '"In the editor"'),
    ('admin.izd_knopf_fertig', '"Edition finished"'),
    ('admin.izd_knopf_zurueck', '"Back to in progress"'),
    ('admin.izd_knopf_archiv', '"Archive"'),
    ('admin.izd_frage_fertig', '"Mark edition {ed} for {zg} as finished? It can then go into the schedule."'),
    ('admin.izd_ok', '"Saved: {zg} · {ed} → {status}"'),
    ('admin.izd_warn_fertig', '"Marked as finished but no longer complete – check in the editor."'),
    ('admin.izd_spiel', '"Game: {spiele}"'),
    ('admin.izd_kein_spiel', '"not in any game yet"'),
    ('admin.izd_ohne', '"Without questions: {liste}"'),
    ('admin.izd_leer', '"No target group has questions yet."'),
    ('admin.izd_fehler_leer', '"This edition has no active questions."'),
    ('admin.izd_fehler_nicht_uebersetzt', '"Not everything is translated yet (questions or answers without text)."'),
    ('admin.izd_fehler_nicht_freigegeben', '"Not all questions are approved yet (Editor › Catalogue)."'),
    ('admin.izd_fehler_status', '"Unknown status."'),
    ('admin.app_pk_izdanje_status', '"Edition status"'),
    ('admin.izd_tage_n', '{"one": "{n} day", "other": "{n} days"}')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'admin' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;
