-- Sprint 73-09 (8. 12. 2026): tekstovi admina – prazno stanje Odgovora (broj + „Prikaži sve“), stanje i raspored poslova u Sustavu,
-- potvrda Testnih podataka, jedna liga (bez Bundesliga / Regio; stupac „Liga“ → „Jezik“), oblici po broju (Odgovori dana),
-- duel igrača riječima, hr nazivi (Postignuća, Učenje, lako, Izbriši, zapisnik, Matični kolodvor). de / hr / en; zrcalo usklađeno.
begin;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'de-DE', v.w::jsonb, 'quelle', false, now()
  from (values
    ('admin.app_keine_neuen_seit', '"Nichts Neues seit {datum} · offen insgesamt {n}"'),
    ('admin.app_alle_offenen_zeigen', '"Alle offenen zeigen"'),
    ('admin.app_sys_status_ok', '"erfolgreich"'),
    ('admin.app_sys_status_fehler', '"fehlgeschlagen"'),
    ('admin.app_sys_status_laeuft', '"läuft"'),
    ('admin.app_sys_taeglich', '"täglich um {zeit}"'),
    ('admin.app_sys_stuendlich', '"stündlich um :{m}"'),
    ('admin.app_sys_alle_min', '"alle {n} Min."'),
    ('admin.app_td_erzeugen_frage', '"Wirklich Testdaten in die Live-Datenbank schreiben? Spieler mit Konto: {reg}, Gäste: {gaeste}, {von} – {bis}."'),
    ('admin.app_td_erzeugen_ja', '"Ja, erzeugen"'),
    ('admin.spiele_hinweis', '"Eine Liga je Sprache und Sprachvariante."'),
    ('admin.es_h_tag_fahrten', '"Grundwert: normale Fahrscheine, wenn die offizielle Fahrt des Tages gefahren ist, egal wann"'),
    ('admin.pa_liga', '"Sprache"'),
    ('admin.ta_fahrten', '{"one":"{n} offizielle Fahrt","other":"{n} offizielle Fahrten"}'),
    ('admin.ta_kopf', '{"one":"{n} Fahrt · {liste} auf der Liste · {falsch} nicht anerkannt · {leer} leer","other":"{n} Fahrten · {liste} auf der Liste · {falsch} nicht anerkannt · {leer} leer"}'),
    ('admin.app_sp_duell_u', '"Duelle: {n} · Siege {s} · Unentschieden {r} · Niederlagen {v}"')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'hr-HR', v.w::jsonb, 'ki', false, now()
  from (values
    ('admin.app_keine_neuen_seit', '"Ništa novo od {datum} · ukupno otvoreno {n}"'),
    ('admin.app_alle_offenen_zeigen', '"Prikaži sve otvorene"'),
    ('admin.app_sys_status_ok', '"uspjelo"'),
    ('admin.app_sys_status_fehler', '"neuspjelo"'),
    ('admin.app_sys_status_laeuft', '"u tijeku"'),
    ('admin.app_sys_taeglich', '"svaki dan u {zeit}"'),
    ('admin.app_sys_stuendlich', '"svaki sat u :{m}"'),
    ('admin.app_sys_alle_min', '"svakih {n} min"'),
    ('admin.app_td_erzeugen_frage', '"Stvarno upisati testne podatke u živu bazu? Igrača s računom: {reg}, gostiju: {gaeste}, {von} – {bis}."'),
    ('admin.app_td_erzeugen_ja', '"Da, stvori"'),
    ('admin.spiele_hinweis', '"Jedna liga po jeziku i jezičnoj varijanti."'),
    ('admin.es_h_tag_fahrten', '"Osnovna vrijednost: obične vozne karte kad je odvožena službena vožnja dana, bez obzira kada"'),
    ('admin.pa_liga', '"Jezik"'),
    ('admin.ta_fahrten', '{"one":"{n} službena vožnja","few":"{n} službene vožnje","other":"{n} službenih vožnji"}'),
    ('admin.ta_kopf', '{"one":"{n} vožnja · {liste} na popisu · {falsch} nepriznato · {leer} prazno","few":"{n} vožnje · {liste} na popisu · {falsch} nepriznato · {leer} prazno","other":"{n} vožnji · {liste} na popisu · {falsch} nepriznato · {leer} prazno"}'),
    ('admin.app_sp_duell_u', '"Duela: {n} · pobjede {s} · neriješeno {r} · porazi {v}"'),
    ('admin.sp_erfolge', '"Postignuća"'),
    ('admin.app_fr_lernen', '"Učenje: riječi"'),
    ('admin.ed_stufe_leicht', '"lako"'),
    ('admin.app_sp_heimat', '"Matični kolodvor"'),
    ('admin.app_td_tipp', '"Stvara testne igrače koji su vozili u izabranom razdoblju, uz lige prijatelja i duele – da statistike, lige i dueli izgledaju kao u pravom radu. Računa se istom logikom kao u igri. Ponovno stvaranje samo dopunjuje ono što nedostaje. Prije pravog početka sve izbrisati."'),
    ('admin.app_td_loeschen_oeffnen', '"Izbriši testne podatke …"'),
    ('admin.app_td_loeschen_frage', '"Stvarno nepovratno izbrisati testnih igrača: {spieler} i vožnji: {fahrten}?"'),
    ('admin.app_td_loeschen_knopf', '"Izbriši nepovratno"'),
    ('admin.app_td_geloescht', '"Testni podaci izbrisani."'),
    ('admin.app_gen_hinweis', '"Svaki dan igre = ruta dana + sljedeći paket pitanja (8 pitanja, po jedno iz svakog područja; 5 lakih, 2 srednja, 1 teško). Noću baza sama slaže 30 dana unaprijed; kad se krug paketa potroši, automatski nastaje novi. Dan na kojem se već vozilo nikad se ne mijenja. Sve radnje su u zapisniku (Betrieb › System)."'),
    ('admin.app_gen_p_alt_knopf', '"Izbriši i složi iznova …"'),
    ('admin.app_hilfe_editor', '"Uređivanje pitanja i odgovora po ciljnoj skupini: tekst, odgovori, aliasi, učestalost, odobrenje. Svaka izmjena je u zapisniku."'),
    ('admin.app_gen_loeschen_oeffnen', '"Izbriši dane …"'),
    ('admin.app_gen_loeschen_knopf', '"Izbriši nepovratno"'),
    ('admin.app_gen_geloescht', '"Izbrisano dana: {tage}, vožnji: {fahrten}."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'admin' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'en-GB', v.w::jsonb, 'ki', false, now()
  from (values
    ('admin.app_keine_neuen_seit', '"Nothing new since {datum} · {n} open in total"'),
    ('admin.app_alle_offenen_zeigen', '"Show all open"'),
    ('admin.app_sys_status_ok', '"succeeded"'),
    ('admin.app_sys_status_fehler', '"failed"'),
    ('admin.app_sys_status_laeuft', '"running"'),
    ('admin.app_sys_taeglich', '"daily at {zeit}"'),
    ('admin.app_sys_stuendlich', '"hourly at :{m}"'),
    ('admin.app_sys_alle_min', '"every {n} min"'),
    ('admin.app_td_erzeugen_frage', '"Really write test data to the live database? Players with an account: {reg}, guests: {gaeste}, {von} – {bis}."'),
    ('admin.app_td_erzeugen_ja', '"Yes, create"'),
    ('admin.spiele_hinweis', '"One league per language and language variant."'),
    ('admin.es_h_tag_fahrten', '"Base value: standard tickets once the official trip of the day is completed, whenever that is"'),
    ('admin.pa_liga', '"Language"'),
    ('admin.ta_fahrten', '{"one":"{n} official journey","other":"{n} official journeys"}'),
    ('admin.ta_kopf', '{"one":"{n} journey · {liste} on the list · {falsch} not accepted · {leer} empty","other":"{n} journeys · {liste} on the list · {falsch} not accepted · {leer} empty"}'),
    ('admin.app_sp_duell_u', '"Duels: {n} · wins {s} · draws {r} · losses {v}"')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'admin' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;
