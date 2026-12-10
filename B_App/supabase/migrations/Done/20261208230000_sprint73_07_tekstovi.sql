-- Sprint 73-07 (8. 12. 2026): „Deine Sprachen“ → „Sprachen der Fragen“ (jezik igre, ne sučelja); vozne karte danas punom rečenicom;
-- sr-RS: ključevi iz 73-05 na latinici (igra je na latinici). Svi jezici sučelja igre; zrcalo web/texte/*.json usklađeno.
begin;

-- 1) u svakom jeziku ukloniti dio s ligama (opis igre, uvod popisa kolodvora)

-- 2) njemački izvor (uklj. nove ključeve)

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'de-DE', to_jsonb(v.w), 'quelle', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Sprachen der Fragen'),
    ('fahrscheine.heute_fahrten_ja', '✓ Heute gefahren: +1 Fahrschein'),
    ('fahrscheine.heute_fahrten_nein', 'Nach der Fahrt von heute: +1 Fahrschein'),
    ('fahrscheine.heute_duell_ja', '✓ Duell heute: +1 Fahrschein'),
    ('fahrscheine.heute_duell_nein', 'Nach einem Duell heute: +1 Fahrschein'),
    ('kopf.spiele_aria', 'Sprachen der Fragen')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

-- 3) prijevodi

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Jezici pitanja'),
    ('fahrscheine.heute_fahrten_ja', '✓ Danas odvoženo: +1 vozna karta'),
    ('fahrscheine.heute_fahrten_nein', 'Nakon današnje vožnje: +1 vozna karta'),
    ('fahrscheine.heute_duell_ja', '✓ Duel danas: +1 vozna karta'),
    ('fahrscheine.heute_duell_nein', 'Nakon duela danas: +1 vozna karta'),
    ('kopf.spiele_aria', 'Jezici pitanja')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Question languages'),
    ('fahrscheine.heute_fahrten_ja', '✓ Journey done today: +1 ticket'),
    ('fahrscheine.heute_fahrten_nein', 'After today''s journey: +1 ticket'),
    ('fahrscheine.heute_duell_ja', '✓ Duel today: +1 ticket'),
    ('fahrscheine.heute_duell_nein', 'After a duel today: +1 ticket'),
    ('kopf.spiele_aria', 'Question languages')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Езици на въпросите'),
    ('fahrscheine.heute_fahrten_ja', '✓ Пътуването за днес е минато: +1 билет'),
    ('fahrscheine.heute_fahrten_nein', 'След днешното пътуване: +1 билет'),
    ('fahrscheine.heute_duell_ja', '✓ Дуел днес: +1 билет'),
    ('fahrscheine.heute_duell_nein', 'След дуел днес: +1 билет'),
    ('kopf.spiele_aria', 'Езици на въпросите')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Jazyky otázek'),
    ('fahrscheine.heute_fahrten_ja', '✓ Dnes odjeto: +1 jízdenka'),
    ('fahrscheine.heute_fahrten_nein', 'Po dnešní jízdě: +1 jízdenka'),
    ('fahrscheine.heute_duell_ja', '✓ Duel dnes: +1 jízdenka'),
    ('fahrscheine.heute_duell_nein', 'Po duelu dnes: +1 jízdenka'),
    ('kopf.spiele_aria', 'Jazyky otázek')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Spørgsmålenes sprog'),
    ('fahrscheine.heute_fahrten_ja', '✓ Kørt i dag: +1 billet'),
    ('fahrscheine.heute_fahrten_nein', 'Efter dagens tur: +1 billet'),
    ('fahrscheine.heute_duell_ja', '✓ Duel i dag: +1 billet'),
    ('fahrscheine.heute_duell_nein', 'Efter en duel i dag: +1 billet'),
    ('kopf.spiele_aria', 'Spørgsmålenes sprog')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Γλώσσες των ερωτήσεων'),
    ('fahrscheine.heute_fahrten_ja', '✓ Η σημερινή διαδρομή έγινε: +1 εισιτήριο'),
    ('fahrscheine.heute_fahrten_nein', 'Μετά τη σημερινή διαδρομή: +1 εισιτήριο'),
    ('fahrscheine.heute_duell_ja', '✓ Μονομαχία σήμερα: +1 εισιτήριο'),
    ('fahrscheine.heute_duell_nein', 'Μετά από μονομαχία σήμερα: +1 εισιτήριο'),
    ('kopf.spiele_aria', 'Γλώσσες των ερωτήσεων')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Idiomas de las preguntas'),
    ('fahrscheine.heute_fahrten_ja', '✓ Viaje de hoy hecho: +1 billete'),
    ('fahrscheine.heute_fahrten_nein', 'Tras el viaje de hoy: +1 billete'),
    ('fahrscheine.heute_duell_ja', '✓ Duelo hoy: +1 billete'),
    ('fahrscheine.heute_duell_nein', 'Tras un duelo hoy: +1 billete'),
    ('kopf.spiele_aria', 'Idiomas de las preguntas')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Küsimuste keeled'),
    ('fahrscheine.heute_fahrten_ja', '✓ Täna sõidetud: +1 pilet'),
    ('fahrscheine.heute_fahrten_nein', 'Pärast tänast sõitu: +1 pilet'),
    ('fahrscheine.heute_duell_ja', '✓ Duell täna: +1 pilet'),
    ('fahrscheine.heute_duell_nein', 'Pärast tänast duelli: +1 pilet'),
    ('kopf.spiele_aria', 'Küsimuste keeled')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Kysymysten kielet'),
    ('fahrscheine.heute_fahrten_ja', '✓ Päivän matka tehty: +1 lippu'),
    ('fahrscheine.heute_fahrten_nein', 'Päivän matkan jälkeen: +1 lippu'),
    ('fahrscheine.heute_duell_ja', '✓ Kaksintaistelu tänään: +1 lippu'),
    ('fahrscheine.heute_duell_nein', 'Kaksintaistelun jälkeen tänään: +1 lippu'),
    ('kopf.spiele_aria', 'Kysymysten kielet')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Langues des questions'),
    ('fahrscheine.heute_fahrten_ja', '✓ Trajet du jour fait : +1 billet'),
    ('fahrscheine.heute_fahrten_nein', 'Après le trajet du jour : +1 billet'),
    ('fahrscheine.heute_duell_ja', '✓ Duel aujourd''hui : +1 billet'),
    ('fahrscheine.heute_duell_nein', 'Après un duel aujourd''hui : +1 billet'),
    ('kopf.spiele_aria', 'Langues des questions')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Teangacha na gceisteanna'),
    ('fahrscheine.heute_fahrten_ja', '✓ Turas an lae déanta: +1 ticéad'),
    ('fahrscheine.heute_fahrten_nein', 'Tar éis thuras an lae: +1 ticéad'),
    ('fahrscheine.heute_duell_ja', '✓ Comhrac inniu: +1 ticéad'),
    ('fahrscheine.heute_duell_nein', 'Tar éis comhraic inniu: +1 ticéad'),
    ('kopf.spiele_aria', 'Teangacha na gceisteanna')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'A kérdések nyelvei'),
    ('fahrscheine.heute_fahrten_ja', '✓ Mai út megvan: +1 jegy'),
    ('fahrscheine.heute_fahrten_nein', 'A mai út után: +1 jegy'),
    ('fahrscheine.heute_duell_ja', '✓ Mai párbaj: +1 jegy'),
    ('fahrscheine.heute_duell_nein', 'Egy mai párbaj után: +1 jegy'),
    ('kopf.spiele_aria', 'A kérdések nyelvei')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Tungumál spurninganna'),
    ('fahrscheine.heute_fahrten_ja', '✓ Ferð dagsins farin: +1 miði'),
    ('fahrscheine.heute_fahrten_nein', 'Eftir ferð dagsins: +1 miði'),
    ('fahrscheine.heute_duell_ja', '✓ Einvígi í dag: +1 miði'),
    ('fahrscheine.heute_duell_nein', 'Eftir einvígi í dag: +1 miði'),
    ('kopf.spiele_aria', 'Tungumál spurninganna')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Lingue delle domande'),
    ('fahrscheine.heute_fahrten_ja', '✓ Viaggio di oggi fatto: +1 biglietto'),
    ('fahrscheine.heute_fahrten_nein', 'Dopo il viaggio di oggi: +1 biglietto'),
    ('fahrscheine.heute_duell_ja', '✓ Duello oggi: +1 biglietto'),
    ('fahrscheine.heute_duell_nein', 'Dopo un duello oggi: +1 biglietto'),
    ('kopf.spiele_aria', 'Lingue delle domande')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Linguae quaestionum'),
    ('fahrscheine.heute_fahrten_ja', '✓ Iter hodiernum factum: +1 tessera'),
    ('fahrscheine.heute_fahrten_nein', 'Post iter hodiernum: +1 tessera'),
    ('fahrscheine.heute_duell_ja', '✓ Certamen hodie: +1 tessera'),
    ('fahrscheine.heute_duell_nein', 'Post certamen hodie: +1 tessera'),
    ('kopf.spiele_aria', 'Linguae quaestionum')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Klausimų kalbos'),
    ('fahrscheine.heute_fahrten_ja', '✓ Šiandienos kelionė įveikta: +1 bilietas'),
    ('fahrscheine.heute_fahrten_nein', 'Po šiandienos kelionės: +1 bilietas'),
    ('fahrscheine.heute_duell_ja', '✓ Dvikova šiandien: +1 bilietas'),
    ('fahrscheine.heute_duell_nein', 'Po dvikovos šiandien: +1 bilietas'),
    ('kopf.spiele_aria', 'Klausimų kalbos')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Jautājumu valodas'),
    ('fahrscheine.heute_fahrten_ja', '✓ Šodienas brauciens paveikts: +1 biļete'),
    ('fahrscheine.heute_fahrten_nein', 'Pēc šodienas brauciena: +1 biļete'),
    ('fahrscheine.heute_duell_ja', '✓ Duelis šodien: +1 biļete'),
    ('fahrscheine.heute_duell_nein', 'Pēc dueļa šodien: +1 biļete'),
    ('kopf.spiele_aria', 'Jautājumu valodas')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Јазици на прашањата'),
    ('fahrscheine.heute_fahrten_ja', '✓ Денешното возење е завршено: +1 билет'),
    ('fahrscheine.heute_fahrten_nein', 'По денешното возење: +1 билет'),
    ('fahrscheine.heute_duell_ja', '✓ Дуел денес: +1 билет'),
    ('fahrscheine.heute_duell_nein', 'По дуел денес: +1 билет'),
    ('kopf.spiele_aria', 'Јазици на прашањата')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Il-lingwi tal-mistoqsijiet'),
    ('fahrscheine.heute_fahrten_ja', '✓ Il-vjaġġ tal-lum magħmul: +1 biljett'),
    ('fahrscheine.heute_fahrten_nein', 'Wara l-vjaġġ tal-lum: +1 biljett'),
    ('fahrscheine.heute_duell_ja', '✓ Duell illum: +1 biljett'),
    ('fahrscheine.heute_duell_nein', 'Wara duell illum: +1 biljett'),
    ('kopf.spiele_aria', 'Il-lingwi tal-mistoqsijiet')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Spørsmålenes språk'),
    ('fahrscheine.heute_fahrten_ja', '✓ Kjørt i dag: +1 billett'),
    ('fahrscheine.heute_fahrten_nein', 'Etter dagens tur: +1 billett'),
    ('fahrscheine.heute_duell_ja', '✓ Duell i dag: +1 billett'),
    ('fahrscheine.heute_duell_nein', 'Etter en duell i dag: +1 billett'),
    ('kopf.spiele_aria', 'Spørsmålenes språk')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Talen van de vragen'),
    ('fahrscheine.heute_fahrten_ja', '✓ Rit van vandaag gereden: +1 kaartje'),
    ('fahrscheine.heute_fahrten_nein', 'Na de rit van vandaag: +1 kaartje'),
    ('fahrscheine.heute_duell_ja', '✓ Duel vandaag: +1 kaartje'),
    ('fahrscheine.heute_duell_nein', 'Na een duel vandaag: +1 kaartje'),
    ('kopf.spiele_aria', 'Talen van de vragen')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Języki pytań'),
    ('fahrscheine.heute_fahrten_ja', '✓ Dzisiejszy przejazd zaliczony: +1 bilet'),
    ('fahrscheine.heute_fahrten_nein', 'Po dzisiejszym przejeździe: +1 bilet'),
    ('fahrscheine.heute_duell_ja', '✓ Pojedynek dziś: +1 bilet'),
    ('fahrscheine.heute_duell_nein', 'Po pojedynku dziś: +1 bilet'),
    ('kopf.spiele_aria', 'Języki pytań')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Idiomas das perguntas'),
    ('fahrscheine.heute_fahrten_ja', '✓ Viagem de hoje feita: +1 passagem'),
    ('fahrscheine.heute_fahrten_nein', 'Após a viagem de hoje: +1 passagem'),
    ('fahrscheine.heute_duell_ja', '✓ Duelo hoje: +1 passagem'),
    ('fahrscheine.heute_duell_nein', 'Após um duelo hoje: +1 passagem'),
    ('kopf.spiele_aria', 'Idiomas das perguntas')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Idiomas das perguntas'),
    ('fahrscheine.heute_fahrten_ja', '✓ Viagem de hoje feita: +1 bilhete'),
    ('fahrscheine.heute_fahrten_nein', 'Depois da viagem de hoje: +1 bilhete'),
    ('fahrscheine.heute_duell_ja', '✓ Duelo hoje: +1 bilhete'),
    ('fahrscheine.heute_duell_nein', 'Depois de um duelo hoje: +1 bilhete'),
    ('kopf.spiele_aria', 'Idiomas das perguntas')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Limbile întrebărilor'),
    ('fahrscheine.heute_fahrten_ja', '✓ Călătoria de azi făcută: +1 bilet'),
    ('fahrscheine.heute_fahrten_nein', 'După călătoria de azi: +1 bilet'),
    ('fahrscheine.heute_duell_ja', '✓ Duel azi: +1 bilet'),
    ('fahrscheine.heute_duell_nein', 'După un duel azi: +1 bilet'),
    ('kopf.spiele_aria', 'Limbile întrebărilor')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Jazyky otázok'),
    ('fahrscheine.heute_fahrten_ja', '✓ Dnes odjazdené: +1 lístok'),
    ('fahrscheine.heute_fahrten_nein', 'Po dnešnej jazde: +1 lístok'),
    ('fahrscheine.heute_duell_ja', '✓ Duel dnes: +1 lístok'),
    ('fahrscheine.heute_duell_nein', 'Po dueli dnes: +1 lístok'),
    ('kopf.spiele_aria', 'Jazyky otázok')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Jeziki vprašanj'),
    ('fahrscheine.heute_fahrten_ja', '✓ Današnja vožnja opravljena: +1 vozovnica'),
    ('fahrscheine.heute_fahrten_nein', 'Po današnji vožnji: +1 vozovnica'),
    ('fahrscheine.heute_duell_ja', '✓ Dvoboj danes: +1 vozovnica'),
    ('fahrscheine.heute_duell_nein', 'Po dvoboju danes: +1 vozovnica'),
    ('kopf.spiele_aria', 'Jeziki vprašanj')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Gjuhët e pyetjeve'),
    ('fahrscheine.heute_fahrten_ja', '✓ Udhëtimi i sotëm u bë: +1 biletë'),
    ('fahrscheine.heute_fahrten_nein', 'Pas udhëtimit të sotëm: +1 biletë'),
    ('fahrscheine.heute_duell_ja', '✓ Duel sot: +1 biletë'),
    ('fahrscheine.heute_duell_nein', 'Pas një dueli sot: +1 biletë'),
    ('kopf.spiele_aria', 'Gjuhët e pyetjeve')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Jezici pitanja'),
    ('fahrscheine.heute_fahrten_ja', '✓ Današnja vožnja odvežena: +1 karta'),
    ('fahrscheine.heute_fahrten_nein', 'Posle današnje vožnje: +1 karta'),
    ('fahrscheine.heute_duell_ja', '✓ Duel danas: +1 karta'),
    ('fahrscheine.heute_duell_nein', 'Posle duela danas: +1 karta'),
    ('kopf.spiele_aria', 'Jezici pitanja')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Frågornas språk'),
    ('fahrscheine.heute_fahrten_ja', '✓ Dagens resa klar: +1 biljett'),
    ('fahrscheine.heute_fahrten_nein', 'Efter dagens resa: +1 biljett'),
    ('fahrscheine.heute_duell_ja', '✓ Duell i dag: +1 biljett'),
    ('fahrscheine.heute_duell_nein', 'Efter en duell i dag: +1 biljett'),
    ('kopf.spiele_aria', 'Frågornas språk')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Soruların dilleri'),
    ('fahrscheine.heute_fahrten_ja', '✓ Bugünkü yolculuk tamam: +1 bilet'),
    ('fahrscheine.heute_fahrten_nein', 'Bugünkü yolculuktan sonra: +1 bilet'),
    ('fahrscheine.heute_duell_ja', '✓ Bugün düello: +1 bilet'),
    ('fahrscheine.heute_duell_nein', 'Bugün bir düellodan sonra: +1 bilet'),
    ('kopf.spiele_aria', 'Soruların dilleri')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrgast.meine_spiele', 'Мови питань'),
    ('fahrscheine.heute_fahrten_ja', '✓ Сьогоднішню поїздку завершено: +1 квиток'),
    ('fahrscheine.heute_fahrten_nein', 'Після сьогоднішньої поїздки: +1 квиток'),
    ('fahrscheine.heute_duell_ja', '✓ Дуель сьогодні: +1 квиток'),
    ('fahrscheine.heute_duell_nein', 'Після дуелі сьогодні: +1 квиток'),
    ('kopf.spiele_aria', 'Мови питань')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

-- 4) varijante s vlastitim retkom

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Vreme je isteklo – voz stoji.'),
    ('fahrt.uebersprungen', 'Preskočeno – voz stoji.'),
    ('fahrt.beenden', '✕ Završi vožnju'),
    ('fahrt.beenden_frage', 'Završiti vožnju ovde? Preostala pitanja računaju se kao preskočena.'),
    ('fahrt.beenden_offiziell', 'Rezultat se računa kao tvoja vožnja dana.'),
    ('fahrt.beenden_ja', 'Da, završi'),
    ('fahrt.weiterfahren', 'Vozi dalje')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;
