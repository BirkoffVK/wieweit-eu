-- Sprint 73-08 (8. 12. 2026): duel – naslov retka bez protivnika (traži se / bez protivnika), cijena uz „Duell starten“.
-- Novi ključevi u svim jezicima sučelja igre; zrcalo web/texte/*.json usklađeno.
begin;

-- 1) u svakom jeziku ukloniti dio s ligama (opis igre, uvod popisa kolodvora)

-- 2) njemački izvor (uklj. nove ključeve)

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'de-DE', to_jsonb(v.w), 'quelle', false, now()
  from (values
    ('duell.gegner_gesucht', 'Gegner wird gesucht'),
    ('duell.ohne_gegner', 'Ohne Gegner'),
    ('duell.kosten_hinweis', 'Kostet 1 Fahrschein – kommt kein Duell zustande, bekommst du ihn zurück.')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

-- 3) prijevodi

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Traži se protivnik'),
    ('duell.ohne_gegner', 'Bez protivnika'),
    ('duell.kosten_hinweis', 'Košta 1 voznu kartu – ako duel ne počne, dobivaš je natrag.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Looking for an opponent'),
    ('duell.ohne_gegner', 'No opponent'),
    ('duell.kosten_hinweis', 'Costs 1 ticket – you get it back if no duel takes place.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Търси се противник'),
    ('duell.ohne_gegner', 'Без противник'),
    ('duell.kosten_hinweis', 'Струва 1 билет – ако дуел не се състои, получаваш го обратно.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Hledá se soupeř'),
    ('duell.ohne_gegner', 'Bez soupeře'),
    ('duell.kosten_hinweis', 'Stojí 1 jízdenku – pokud duel nezačne, dostaneš ji zpět.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Leder efter en modstander'),
    ('duell.ohne_gegner', 'Ingen modstander'),
    ('duell.kosten_hinweis', 'Koster 1 billet – bliver der ingen duel, får du den tilbage.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Αναζήτηση αντιπάλου'),
    ('duell.ohne_gegner', 'Χωρίς αντίπαλο'),
    ('duell.kosten_hinweis', 'Κοστίζει 1 εισιτήριο – αν δεν γίνει μονομαχία, το παίρνεις πίσω.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Buscando rival'),
    ('duell.ohne_gegner', 'Sin rival'),
    ('duell.kosten_hinweis', 'Cuesta 1 billete: si no hay duelo, te lo devolvemos.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Vastast otsitakse'),
    ('duell.ohne_gegner', 'Vastaseta'),
    ('duell.kosten_hinweis', 'Maksab 1 pileti – kui duelli ei toimu, saad selle tagasi.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Vastustajaa etsitään'),
    ('duell.ohne_gegner', 'Ei vastustajaa'),
    ('duell.kosten_hinweis', 'Maksaa 1 lipun – jos kaksintaistelua ei synny, saat sen takaisin.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Recherche d''un adversaire'),
    ('duell.ohne_gegner', 'Sans adversaire'),
    ('duell.kosten_hinweis', 'Coûte 1 billet – s''il n''y a pas de duel, il t''est rendu.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Ag lorg céile comhraic'),
    ('duell.ohne_gegner', 'Gan chéile comhraic'),
    ('duell.kosten_hinweis', 'Cosnaíonn sé 1 ticéad – mura mbíonn comhrac ann, faigheann tú ar ais é.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Ellenfél keresése'),
    ('duell.ohne_gegner', 'Nincs ellenfél'),
    ('duell.kosten_hinweis', '1 jegybe kerül – ha nem jön létre párbaj, visszakapod.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Leitað að andstæðingi'),
    ('duell.ohne_gegner', 'Enginn andstæðingur'),
    ('duell.kosten_hinweis', 'Kostar 1 miða – ef ekkert einvígi verður færðu hann aftur.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Cerco un avversario'),
    ('duell.ohne_gegner', 'Senza avversario'),
    ('duell.kosten_hinweis', 'Costa 1 biglietto – se il duello non parte, ti viene restituito.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Adversarius quaeritur'),
    ('duell.ohne_gegner', 'Sine adversario'),
    ('duell.kosten_hinweis', 'Constat 1 tesseram – si certamen non fit, eam recipis.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Ieškoma varžovo'),
    ('duell.ohne_gegner', 'Be varžovo'),
    ('duell.kosten_hinweis', 'Kainuoja 1 bilietą – jei dvikova neįvyksta, jį atgauni.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Meklē pretinieku'),
    ('duell.ohne_gegner', 'Bez pretinieka'),
    ('duell.kosten_hinweis', 'Maksā 1 biļeti – ja duelis nenotiek, to saņem atpakaļ.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Се бара противник'),
    ('duell.ohne_gegner', 'Без противник'),
    ('duell.kosten_hinweis', 'Чини 1 билет – ако нема дуел, го добиваш назад.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Qed infittxu avversarju'),
    ('duell.ohne_gegner', 'Mingħajr avversarju'),
    ('duell.kosten_hinweis', 'Jiswa biljett wieħed – jekk ma jkunx hemm duell, terġa'' tieħdu.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Leter etter motstander'),
    ('duell.ohne_gegner', 'Ingen motstander'),
    ('duell.kosten_hinweis', 'Koster 1 billett – blir det ingen duell, får du den tilbake.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Tegenstander wordt gezocht'),
    ('duell.ohne_gegner', 'Geen tegenstander'),
    ('duell.kosten_hinweis', 'Kost 1 kaartje – komt er geen duel, dan krijg je het terug.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Szukamy przeciwnika'),
    ('duell.ohne_gegner', 'Bez przeciwnika'),
    ('duell.kosten_hinweis', 'Kosztuje 1 bilet – jeśli pojedynek się nie odbędzie, bilet wraca.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Procurando adversário'),
    ('duell.ohne_gegner', 'Sem adversário'),
    ('duell.kosten_hinweis', 'Custa 1 passagem – se o duelo não acontecer, você a recebe de volta.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'À procura de adversário'),
    ('duell.ohne_gegner', 'Sem adversário'),
    ('duell.kosten_hinweis', 'Custa 1 bilhete – se o duelo não acontecer, recebes o bilhete de volta.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Se caută un adversar'),
    ('duell.ohne_gegner', 'Fără adversar'),
    ('duell.kosten_hinweis', 'Costă 1 bilet – dacă duelul nu are loc, îl primești înapoi.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Hľadá sa súper'),
    ('duell.ohne_gegner', 'Bez súpera'),
    ('duell.kosten_hinweis', 'Stojí 1 lístok – ak duel nezačne, dostaneš ho späť.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Iščemo nasprotnika'),
    ('duell.ohne_gegner', 'Brez nasprotnika'),
    ('duell.kosten_hinweis', 'Stane 1 vozovnico – če dvoboja ni, jo dobiš nazaj.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Po kërkohet kundërshtar'),
    ('duell.ohne_gegner', 'Pa kundërshtar'),
    ('duell.kosten_hinweis', 'Kushton 1 biletë – nëse dueli nuk ndodh, e merr mbrapsht.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Traži se protivnik'),
    ('duell.ohne_gegner', 'Bez protivnika'),
    ('duell.kosten_hinweis', 'Košta 1 kartu – ako duel ne počne, dobijaš je nazad.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Letar efter motståndare'),
    ('duell.ohne_gegner', 'Ingen motståndare'),
    ('duell.kosten_hinweis', 'Kostar 1 biljett – blir det ingen duell får du tillbaka den.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Rakip aranıyor'),
    ('duell.ohne_gegner', 'Rakip yok'),
    ('duell.kosten_hinweis', '1 bilet tutar – düello olmazsa bileti geri alırsın.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.gegner_gesucht', 'Шукаємо суперника'),
    ('duell.ohne_gegner', 'Без суперника'),
    ('duell.kosten_hinweis', 'Коштує 1 квиток – якщо дуель не відбудеться, квиток повернеться.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

-- 4) varijante s vlastitim retkom

commit;
