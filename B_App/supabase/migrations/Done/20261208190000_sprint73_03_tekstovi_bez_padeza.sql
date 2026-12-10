-- Sprint 73-03 (8. 12. 2026): tekstovi bez padeža i roda. Ime kolodvora / razine / igrača više ne stoji iza prijedloga
-- (dvotočka, „·“, 📍) – u njemačkom izvoru i svim jezicima; hrvatski bez muškog roda u obraćanju; „Izbriši“ svugdje; sitni tekstovi.
-- Zrcalo web/texte/*.json usklađeno.
begin;

-- 1) jezično neutralni oblik – isti u svim jezicima
update public.ui_texte set wert = to_jsonb('📍 {ort} · {km}'::text), veraltet = false, geaendert = now() where bereich = 'spiel' and schluessel = 'bilanz.km_bis';
update public.ui_texte set wert = to_jsonb('{km} · 📍 {ort} {emojis}'::text), veraltet = false, geaendert = now() where bereich = 'spiel' and schluessel = 'teilen.km_bis';
update public.ui_texte set wert = to_jsonb('{proz} · 📍 {ort}'::text), veraltet = false, geaendert = now() where bereich = 'spiel' and schluessel = 'klient.hin_bis';
update public.ui_texte set wert = to_jsonb('📍 {ort}'::text), veraltet = false, geaendert = now() where bereich = 'spiel' and schluessel = 'frage.in_ort';
update public.ui_texte set wert = to_jsonb('{von} → {nach} · 📍 {bis}'::text), veraltet = false, geaendert = now() where bereich = 'spiel' and schluessel = 'ligen.strecke_bis';

-- 2) spieler.heute: „· bis {bis}“ (u svakom jeziku) → „· 📍 {bis}“
update public.ui_texte set wert = to_jsonb(regexp_replace(wert #>> '{}', '·\s*[^·{]*\{bis\}', '· 📍 {bis}')), veraltet = false, geaendert = now()
 where bereich = 'spiel' and schluessel = 'spieler.heute';

-- 3) njemački izvor
update public.ui_texte t set wert = to_jsonb(v.w), veraltet = false, geaendert = now()
  from (values
    ('start.ab', 'Heute · Start: {ort}'),
    ('start.abfahrt_in', 'Abfahrt: {ort}'),
    ('erfolge.fast_noch', 'noch {n} · Stufe {stufe}'),
    ('lernen.angekommen_in', 'Angekommen: {ort}!'),
    ('frage.frage_zu', 'Frage · {ort}'),
    ('einladung.laedt_dich', '{von} lädt dich ein: {liga}'),
    ('ligen.von', ' · Leitung: {name}'),
    ('gruppe.von', 'Von: {name}'),
    ('pfad.zurueck_zu', 'Zurück: {ziel}'),
    ('frage.meinst_du', 'Meinst du: {name}?'),
    ('konto.kein_passwort', 'Du brauchst kein Passwort – wir schicken dir einen Code.'),
    ('lernen.serie', 'Serie (Tage)')
  ) as v(k, w)
 where t.bereich = 'spiel' and t.sprache = 'de-DE' and t.schluessel = v.k;

-- 4) prijevodi

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Danas · polazak: {ort}'),
    ('start.abfahrt_in', 'Polazak: {ort}'),
    ('erfolge.fast_noch', 'još {n} · razina {stufe}'),
    ('lernen.angekommen_in', 'Dolazak: {ort}!'),
    ('frage.frage_zu', 'Pitanje · {ort}'),
    ('einladung.laedt_dich', '{von} te poziva: {liga}'),
    ('ligen.von', ' · vodi: {name}'),
    ('gruppe.von', 'Od: {name}'),
    ('pfad.zurueck_zu', 'Natrag: {ziel}'),
    ('frage.meinst_du', 'Misliš li: {name}?'),
    ('konto.kein_passwort', 'Lozinka nije potrebna – šaljemo ti kod.'),
    ('lernen.serie', 'Niz (dana)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Today · start: {ort}'),
    ('start.abfahrt_in', 'Departure: {ort}'),
    ('erfolge.fast_noch', '{n} to go · level {stufe}'),
    ('lernen.angekommen_in', 'Arrived: {ort}!'),
    ('frage.frage_zu', 'Question · {ort}'),
    ('einladung.laedt_dich', '{von} invites you: {liga}'),
    ('ligen.von', ' · run by {name}'),
    ('gruppe.von', 'From: {name}'),
    ('pfad.zurueck_zu', 'Back: {ziel}'),
    ('frage.meinst_du', 'Did you mean: {name}?'),
    ('konto.kein_passwort', 'No password needed – we’ll send you a code.'),
    ('lernen.serie', 'Streak (days)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Днес · старт: {ort}'),
    ('start.abfahrt_in', 'Тръгване: {ort}'),
    ('erfolge.fast_noch', 'още {n} · ниво {stufe}'),
    ('lernen.angekommen_in', 'Пристигане: {ort}!'),
    ('frage.frage_zu', 'Въпрос · {ort}'),
    ('einladung.laedt_dich', '{von} те кани: {liga}'),
    ('ligen.von', ' · води: {name}'),
    ('gruppe.von', 'От: {name}'),
    ('pfad.zurueck_zu', 'Назад: {ziel}'),
    ('frage.meinst_du', 'Имаш предвид: {name}?'),
    ('konto.kein_passwort', 'Не ти трябва парола – ще ти изпратим код.'),
    ('lernen.serie', 'Поредица (дни)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Dnes · start: {ort}'),
    ('start.abfahrt_in', 'Odjezd: {ort}'),
    ('erfolge.fast_noch', 'ještě {n} · úroveň {stufe}'),
    ('lernen.angekommen_in', 'Příjezd: {ort}!'),
    ('frage.frage_zu', 'Otázka · {ort}'),
    ('einladung.laedt_dich', '{von} tě zve: {liga}'),
    ('ligen.von', ' · vede: {name}'),
    ('gruppe.von', 'Od: {name}'),
    ('pfad.zurueck_zu', 'Zpět: {ziel}'),
    ('frage.meinst_du', 'Myslíš: {name}?'),
    ('konto.kein_passwort', 'Heslo nepotřebuješ – pošleme ti kód.'),
    ('lernen.serie', 'Série (dny)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'I dag · start: {ort}'),
    ('start.abfahrt_in', 'Afgang: {ort}'),
    ('erfolge.fast_noch', '{n} mere · niveau {stufe}'),
    ('lernen.angekommen_in', 'Ankommet: {ort}!'),
    ('frage.frage_zu', 'Spørgsmål · {ort}'),
    ('einladung.laedt_dich', '{von} inviterer dig: {liga}'),
    ('ligen.von', ' · ledes af {name}'),
    ('gruppe.von', 'Fra: {name}'),
    ('pfad.zurueck_zu', 'Tilbage: {ziel}'),
    ('frage.meinst_du', 'Mener du: {name}?'),
    ('konto.kein_passwort', 'Du behøver ingen adgangskode – vi sender dig en kode.'),
    ('lernen.serie', 'Stime (dage)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Σήμερα · αφετηρία: {ort}'),
    ('start.abfahrt_in', 'Αναχώρηση: {ort}'),
    ('erfolge.fast_noch', 'ακόμα {n} · επίπεδο {stufe}'),
    ('lernen.angekommen_in', 'Άφιξη: {ort}!'),
    ('frage.frage_zu', 'Ερώτηση · {ort}'),
    ('einladung.laedt_dich', '{von} · πρόσκληση: {liga}'),
    ('ligen.von', ' · διαχείριση: {name}'),
    ('gruppe.von', 'Από: {name}'),
    ('pfad.zurueck_zu', 'Πίσω: {ziel}'),
    ('frage.meinst_du', 'Εννοείς: {name};'),
    ('konto.kein_passwort', 'Δεν χρειάζεται συνθηματικό – θα σου στείλουμε έναν κωδικό.'),
    ('lernen.serie', 'Σερί (ημέρες)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Hoy · salida: {ort}'),
    ('start.abfahrt_in', 'Salida: {ort}'),
    ('erfolge.fast_noch', 'faltan {n} · nivel {stufe}'),
    ('lernen.angekommen_in', '¡Llegada: {ort}!'),
    ('frage.frage_zu', 'Pregunta · {ort}'),
    ('einladung.laedt_dich', '{von} te invita: {liga}'),
    ('ligen.von', ' · dirige: {name}'),
    ('gruppe.von', 'De: {name}'),
    ('pfad.zurueck_zu', 'Volver: {ziel}'),
    ('frage.meinst_du', '¿Quieres decir: {name}?'),
    ('konto.kein_passwort', 'No necesitas contraseña: te enviamos un código.'),
    ('lernen.serie', 'Racha (días)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Täna · start: {ort}'),
    ('start.abfahrt_in', 'Väljumine: {ort}'),
    ('erfolge.fast_noch', 'veel {n} · tase {stufe}'),
    ('lernen.angekommen_in', 'Kohal: {ort}!'),
    ('frage.frage_zu', 'Küsimus · {ort}'),
    ('einladung.laedt_dich', '{von} kutsub sind: {liga}'),
    ('ligen.von', ' · juht: {name}'),
    ('gruppe.von', 'Kellelt: {name}'),
    ('pfad.zurueck_zu', 'Tagasi: {ziel}'),
    ('frage.meinst_du', 'Kas mõtled: {name}?'),
    ('konto.kein_passwort', 'Parooli pole vaja – saadame sulle koodi.'),
    ('lernen.serie', 'Seeria (päevad)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Tänään · lähtö: {ort}'),
    ('start.abfahrt_in', 'Lähtö: {ort}'),
    ('erfolge.fast_noch', 'vielä {n} · taso {stufe}'),
    ('lernen.angekommen_in', 'Perillä: {ort}!'),
    ('frage.frage_zu', 'Kysymys · {ort}'),
    ('einladung.laedt_dich', '{von} kutsuu sinut: {liga}'),
    ('ligen.von', ' · vetäjä: {name}'),
    ('gruppe.von', 'Lähettäjä: {name}'),
    ('pfad.zurueck_zu', 'Takaisin: {ziel}'),
    ('frage.meinst_du', 'Tarkoitatko: {name}?'),
    ('konto.kein_passwort', 'Et tarvitse salasanaa – lähetämme sinulle koodin.'),
    ('lernen.serie', 'Putki (päiviä)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Aujourd''hui · départ : {ort}'),
    ('start.abfahrt_in', 'Départ : {ort}'),
    ('erfolge.fast_noch', 'encore {n} · niveau {stufe}'),
    ('lernen.angekommen_in', 'Arrivée : {ort} !'),
    ('frage.frage_zu', 'Question · {ort}'),
    ('einladung.laedt_dich', '{von} t''invite : {liga}'),
    ('ligen.von', ' · géré par {name}'),
    ('gruppe.von', 'De : {name}'),
    ('pfad.zurueck_zu', 'Retour : {ziel}'),
    ('frage.meinst_du', 'Tu veux dire : {name} ?'),
    ('konto.kein_passwort', 'Pas besoin de mot de passe : on t''envoie un code.'),
    ('lernen.serie', 'Série (jours)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Inniu · tús: {ort}'),
    ('start.abfahrt_in', 'Imeacht: {ort}'),
    ('erfolge.fast_noch', '{n} eile · leibhéal {stufe}'),
    ('lernen.angekommen_in', 'Sroichte: {ort}!'),
    ('frage.frage_zu', 'Ceist · {ort}'),
    ('einladung.laedt_dich', 'Tugann {von} cuireadh duit: {liga}'),
    ('ligen.von', ' · á reáchtáil ag {name}'),
    ('gruppe.von', 'Ó: {name}'),
    ('pfad.zurueck_zu', 'Ar ais: {ziel}'),
    ('frage.meinst_du', 'An é atá i gceist agat: {name}?'),
    ('konto.kein_passwort', 'Níl pasfhocal de dhíth – seolfaimid cód chugat.'),
    ('lernen.serie', 'Sraith (laethanta)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Ma · indulás: {ort}'),
    ('start.abfahrt_in', 'Indulás: {ort}'),
    ('erfolge.fast_noch', 'még {n} · szint: {stufe}'),
    ('lernen.angekommen_in', 'Megérkezés: {ort}!'),
    ('frage.frage_zu', 'Kérdés · {ort}'),
    ('einladung.laedt_dich', '{von} meghív: {liga}'),
    ('ligen.von', ' · vezeti: {name}'),
    ('gruppe.von', 'Feladó: {name}'),
    ('pfad.zurueck_zu', 'Vissza: {ziel}'),
    ('frage.meinst_du', 'Erre gondolsz: {name}?'),
    ('konto.kein_passwort', 'Nem kell jelszó – küldünk egy kódot.'),
    ('lernen.serie', 'Sorozat (nap)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Í dag · upphaf: {ort}'),
    ('start.abfahrt_in', 'Brottför: {ort}'),
    ('erfolge.fast_noch', '{n} í viðbót · stig {stufe}'),
    ('lernen.angekommen_in', 'Komið: {ort}!'),
    ('frage.frage_zu', 'Spurning · {ort}'),
    ('einladung.laedt_dich', '{von} býður þér: {liga}'),
    ('ligen.von', ' · stjórnandi: {name}'),
    ('gruppe.von', 'Frá: {name}'),
    ('pfad.zurueck_zu', 'Til baka: {ziel}'),
    ('frage.meinst_du', 'Áttu við: {name}?'),
    ('konto.kein_passwort', 'Þú þarft ekkert lykilorð – við sendum þér kóða.'),
    ('lernen.serie', 'Röð (dagar)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Oggi · partenza: {ort}'),
    ('start.abfahrt_in', 'Partenza: {ort}'),
    ('erfolge.fast_noch', 'ancora {n} · livello {stufe}'),
    ('lernen.angekommen_in', 'Arrivo: {ort}!'),
    ('frage.frage_zu', 'Domanda · {ort}'),
    ('einladung.laedt_dich', '{von} ti invita: {liga}'),
    ('ligen.von', ' · gestita da {name}'),
    ('gruppe.von', 'Da: {name}'),
    ('pfad.zurueck_zu', 'Indietro: {ziel}'),
    ('frage.meinst_du', 'Intendi: {name}?'),
    ('konto.kein_passwort', 'Non serve una password: ti inviamo un codice.'),
    ('lernen.serie', 'Serie (giorni)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Hodie · initium: {ort}'),
    ('start.abfahrt_in', 'Profectio: {ort}'),
    ('erfolge.fast_noch', 'adhuc {n} · gradus {stufe}'),
    ('lernen.angekommen_in', 'Adventus: {ort}!'),
    ('frage.frage_zu', 'Quaestio · {ort}'),
    ('einladung.laedt_dich', '{von} te invitat: {liga}'),
    ('ligen.von', ' · rector: {name}'),
    ('gruppe.von', 'Ab: {name}'),
    ('pfad.zurueck_zu', 'Redi: {ziel}'),
    ('frage.meinst_du', 'Dicisne: {name}?'),
    ('konto.kein_passwort', 'Tessera arcana non opus est – codicem tibi mittimus.'),
    ('lernen.serie', 'Series (dies)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Šiandien · startas: {ort}'),
    ('start.abfahrt_in', 'Išvykimas: {ort}'),
    ('erfolge.fast_noch', 'dar {n} · lygis {stufe}'),
    ('lernen.angekommen_in', 'Atvykta: {ort}!'),
    ('frage.frage_zu', 'Klausimas · {ort}'),
    ('einladung.laedt_dich', '{von} kviečia tave: {liga}'),
    ('ligen.von', ' · vadovauja: {name}'),
    ('gruppe.von', 'Nuo: {name}'),
    ('pfad.zurueck_zu', 'Atgal: {ziel}'),
    ('frage.meinst_du', 'Ar turi omenyje: {name}?'),
    ('konto.kein_passwort', 'Slaptažodžio nereikia – atsiųsime tau kodą.'),
    ('lernen.serie', 'Serija (dienos)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Šodien · starts: {ort}'),
    ('start.abfahrt_in', 'Atiešana: {ort}'),
    ('erfolge.fast_noch', 'vēl {n} · līmenis {stufe}'),
    ('lernen.angekommen_in', 'Ierašanās: {ort}!'),
    ('frage.frage_zu', 'Jautājums · {ort}'),
    ('einladung.laedt_dich', '{von} tevi aicina: {liga}'),
    ('ligen.von', ' · vada: {name}'),
    ('gruppe.von', 'No: {name}'),
    ('pfad.zurueck_zu', 'Atpakaļ: {ziel}'),
    ('frage.meinst_du', 'Vai domā: {name}?'),
    ('konto.kein_passwort', 'Parole nav vajadzīga – mēs tev nosūtīsim kodu.'),
    ('lernen.serie', 'Sērija (dienas)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Денес · старт: {ort}'),
    ('start.abfahrt_in', 'Поаѓање: {ort}'),
    ('erfolge.fast_noch', 'уште {n} · ниво {stufe}'),
    ('lernen.angekommen_in', 'Пристигнување: {ort}!'),
    ('frage.frage_zu', 'Прашање · {ort}'),
    ('einladung.laedt_dich', '{von} те поканува: {liga}'),
    ('ligen.von', ' · води: {name}'),
    ('gruppe.von', 'Од: {name}'),
    ('pfad.zurueck_zu', 'Назад: {ziel}'),
    ('frage.meinst_du', 'Дали мислиш: {name}?'),
    ('konto.kein_passwort', 'Не ти треба лозинка – ќе ти испратиме код.'),
    ('lernen.serie', 'Низа (денови)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Illum · tluq: {ort}'),
    ('start.abfahrt_in', 'Tluq: {ort}'),
    ('erfolge.fast_noch', 'għad fadal {n} · livell {stufe}'),
    ('lernen.angekommen_in', 'Wasalna: {ort}!'),
    ('frage.frage_zu', 'Mistoqsija · {ort}'),
    ('einladung.laedt_dich', '{von} qed jistiednek: {liga}'),
    ('ligen.von', ' · immexxija minn {name}'),
    ('gruppe.von', 'Minn: {name}'),
    ('pfad.zurueck_zu', 'Lura: {ziel}'),
    ('frage.meinst_du', 'Trid tgħid: {name}?'),
    ('konto.kein_passwort', 'M''għandekx bżonn password – nibagħtulek kodiċi.'),
    ('lernen.serie', 'Sensiela (jiem)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'I dag · start: {ort}'),
    ('start.abfahrt_in', 'Avgang: {ort}'),
    ('erfolge.fast_noch', '{n} til · nivå {stufe}'),
    ('lernen.angekommen_in', 'Framme: {ort}!'),
    ('frage.frage_zu', 'Spørsmål · {ort}'),
    ('einladung.laedt_dich', '{von} inviterer deg: {liga}'),
    ('ligen.von', ' · ledes av {name}'),
    ('gruppe.von', 'Fra: {name}'),
    ('pfad.zurueck_zu', 'Tilbake: {ziel}'),
    ('frage.meinst_du', 'Mener du: {name}?'),
    ('konto.kein_passwort', 'Du trenger ikke passord – vi sender deg en kode.'),
    ('lernen.serie', 'Rekke (dager)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Vandaag · start: {ort}'),
    ('start.abfahrt_in', 'Vertrek: {ort}'),
    ('erfolge.fast_noch', 'nog {n} · niveau {stufe}'),
    ('lernen.angekommen_in', 'Aangekomen: {ort}!'),
    ('frage.frage_zu', 'Vraag · {ort}'),
    ('einladung.laedt_dich', '{von} nodigt je uit: {liga}'),
    ('ligen.von', ' · beheerd door {name}'),
    ('gruppe.von', 'Van: {name}'),
    ('pfad.zurueck_zu', 'Terug: {ziel}'),
    ('frage.meinst_du', 'Bedoel je: {name}?'),
    ('konto.kein_passwort', 'Je hebt geen wachtwoord nodig – we sturen je een code.'),
    ('lernen.serie', 'Reeks (dagen)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Dziś · start: {ort}'),
    ('start.abfahrt_in', 'Odjazd: {ort}'),
    ('erfolge.fast_noch', 'jeszcze {n} · poziom {stufe}'),
    ('lernen.angekommen_in', 'Przyjazd: {ort}!'),
    ('frage.frage_zu', 'Pytanie · {ort}'),
    ('einladung.laedt_dich', '{von} zaprasza cię: {liga}'),
    ('ligen.von', ' · prowadzi: {name}'),
    ('gruppe.von', 'Od: {name}'),
    ('pfad.zurueck_zu', 'Wróć: {ziel}'),
    ('frage.meinst_du', 'Chodzi o: {name}?'),
    ('konto.kein_passwort', 'Hasło nie jest potrzebne – wyślemy ci kod.'),
    ('lernen.serie', 'Seria (dni)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Hoje · partida: {ort}'),
    ('start.abfahrt_in', 'Partida: {ort}'),
    ('erfolge.fast_noch', 'faltam {n} · nível {stufe}'),
    ('lernen.angekommen_in', 'Chegada: {ort}!'),
    ('frage.frage_zu', 'Pergunta · {ort}'),
    ('einladung.laedt_dich', '{von} convida você: {liga}'),
    ('ligen.von', ' · organizada por {name}'),
    ('gruppe.von', 'De: {name}'),
    ('pfad.zurueck_zu', 'Voltar: {ziel}'),
    ('frage.meinst_du', 'Você quis dizer: {name}?'),
    ('konto.kein_passwort', 'Você não precisa de senha – enviamos um código.'),
    ('lernen.serie', 'Sequência (dias)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Hoje · partida: {ort}'),
    ('start.abfahrt_in', 'Partida: {ort}'),
    ('erfolge.fast_noch', 'faltam {n} · nível {stufe}'),
    ('lernen.angekommen_in', 'Chegada: {ort}!'),
    ('frage.frage_zu', 'Pergunta · {ort}'),
    ('einladung.laedt_dich', '{von} convida-te: {liga}'),
    ('ligen.von', ' · gerida por {name}'),
    ('gruppe.von', 'De: {name}'),
    ('pfad.zurueck_zu', 'Voltar: {ziel}'),
    ('frage.meinst_du', 'Queres dizer: {name}?'),
    ('konto.kein_passwort', 'Não precisas de palavra-passe – enviamos-te um código.'),
    ('lernen.serie', 'Série (dias)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Azi · start: {ort}'),
    ('start.abfahrt_in', 'Plecare: {ort}'),
    ('erfolge.fast_noch', 'încă {n} · nivelul {stufe}'),
    ('lernen.angekommen_in', 'Sosire: {ort}!'),
    ('frage.frage_zu', 'Întrebare · {ort}'),
    ('einladung.laedt_dich', '{von} te invită: {liga}'),
    ('ligen.von', ' · condusă de {name}'),
    ('gruppe.von', 'De la: {name}'),
    ('pfad.zurueck_zu', 'Înapoi: {ziel}'),
    ('frage.meinst_du', 'Te referi la: {name}?'),
    ('konto.kein_passwort', 'Nu ai nevoie de parolă – îți trimitem un cod.'),
    ('lernen.serie', 'Serie (zile)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Dnes · štart: {ort}'),
    ('start.abfahrt_in', 'Odchod: {ort}'),
    ('erfolge.fast_noch', 'ešte {n} · úroveň {stufe}'),
    ('lernen.angekommen_in', 'Príchod: {ort}!'),
    ('frage.frage_zu', 'Otázka · {ort}'),
    ('einladung.laedt_dich', '{von} ťa pozýva: {liga}'),
    ('ligen.von', ' · vedie: {name}'),
    ('gruppe.von', 'Od: {name}'),
    ('pfad.zurueck_zu', 'Späť: {ziel}'),
    ('frage.meinst_du', 'Myslíš: {name}?'),
    ('konto.kein_passwort', 'Heslo nepotrebuješ – pošleme ti kód.'),
    ('lernen.serie', 'Séria (dni)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Danes · start: {ort}'),
    ('start.abfahrt_in', 'Odhod: {ort}'),
    ('erfolge.fast_noch', 'še {n} · raven {stufe}'),
    ('lernen.angekommen_in', 'Prihod: {ort}!'),
    ('frage.frage_zu', 'Vprašanje · {ort}'),
    ('einladung.laedt_dich', '{von} te vabi: {liga}'),
    ('ligen.von', ' · vodi: {name}'),
    ('gruppe.von', 'Od: {name}'),
    ('pfad.zurueck_zu', 'Nazaj: {ziel}'),
    ('frage.meinst_du', 'Misliš: {name}?'),
    ('konto.kein_passwort', 'Gesla ne potrebuješ – poslali ti bomo kodo.'),
    ('lernen.serie', 'Niz (dni)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Sot · nisja: {ort}'),
    ('start.abfahrt_in', 'Nisja: {ort}'),
    ('erfolge.fast_noch', 'edhe {n} · niveli {stufe}'),
    ('lernen.angekommen_in', 'Mbërritja: {ort}!'),
    ('frage.frage_zu', 'Pyetje · {ort}'),
    ('einladung.laedt_dich', '{von} të fton: {liga}'),
    ('ligen.von', ' · drejton: {name}'),
    ('gruppe.von', 'Nga: {name}'),
    ('pfad.zurueck_zu', 'Kthehu: {ziel}'),
    ('frage.meinst_du', 'E ke fjalën për: {name}?'),
    ('konto.kein_passwort', 'Nuk të duhet fjalëkalim – të dërgojmë një kod.'),
    ('lernen.serie', 'Seri (ditë)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Danas · polazak: {ort}'),
    ('start.abfahrt_in', 'Polazak: {ort}'),
    ('erfolge.fast_noch', 'još {n} · nivo {stufe}'),
    ('lernen.angekommen_in', 'Dolazak: {ort}!'),
    ('frage.frage_zu', 'Pitanje · {ort}'),
    ('einladung.laedt_dich', '{von} te poziva: {liga}'),
    ('ligen.von', ' · vodi: {name}'),
    ('gruppe.von', 'Od: {name}'),
    ('pfad.zurueck_zu', 'Nazad: {ziel}'),
    ('frage.meinst_du', 'Da li misliš: {name}?'),
    ('konto.kein_passwort', 'Lozinka nije potrebna – šaljemo ti kod.'),
    ('lernen.serie', 'Niz (dana)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'I dag · start: {ort}'),
    ('start.abfahrt_in', 'Avgång: {ort}'),
    ('erfolge.fast_noch', '{n} kvar · nivå {stufe}'),
    ('lernen.angekommen_in', 'Framme: {ort}!'),
    ('frage.frage_zu', 'Fråga · {ort}'),
    ('einladung.laedt_dich', '{von} bjuder in dig: {liga}'),
    ('ligen.von', ' · leds av {name}'),
    ('gruppe.von', 'Från: {name}'),
    ('pfad.zurueck_zu', 'Tillbaka: {ziel}'),
    ('frage.meinst_du', 'Menar du: {name}?'),
    ('konto.kein_passwort', 'Du behöver inget lösenord – vi skickar en kod.'),
    ('lernen.serie', 'Svit (dagar)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Bugün · başlangıç: {ort}'),
    ('start.abfahrt_in', 'Kalkış: {ort}'),
    ('erfolge.fast_noch', '{n} kaldı · seviye {stufe}'),
    ('lernen.angekommen_in', 'Varış: {ort}!'),
    ('frage.frage_zu', 'Soru · {ort}'),
    ('einladung.laedt_dich', '{von} seni davet ediyor: {liga}'),
    ('ligen.von', ' · yönetici: {name}'),
    ('gruppe.von', 'Gönderen: {name}'),
    ('pfad.zurueck_zu', 'Geri: {ziel}'),
    ('frage.meinst_du', 'Bunu mu demek istedin: {name}?'),
    ('konto.kein_passwort', 'Şifreye gerek yok – sana bir kod göndereceğiz.'),
    ('lernen.serie', 'Seri (gün)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('start.ab', 'Сьогодні · старт: {ort}'),
    ('start.abfahrt_in', 'Відправлення: {ort}'),
    ('erfolge.fast_noch', 'ще {n} · рівень {stufe}'),
    ('lernen.angekommen_in', 'Прибуття: {ort}!'),
    ('frage.frage_zu', 'Питання · {ort}'),
    ('einladung.laedt_dich', '{von} запрошує тебе: {liga}'),
    ('ligen.von', ' · веде: {name}'),
    ('gruppe.von', 'Від: {name}'),
    ('pfad.zurueck_zu', 'Назад: {ziel}'),
    ('frage.meinst_du', 'Маєш на увазі: {name}?'),
    ('konto.kein_passwort', 'Пароль не потрібен – ми надішлемо тобі код.'),
    ('lernen.serie', 'Серія (дні)')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

-- 5) pojedinačno: varijante s vlastitim retkom; hrvatski bez roda, „Izbriši“, sitni tekstovi

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bs-BA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('pfad.zurueck_zu', 'Nazad: {ziel}')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-AR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('frage.meinst_du', '¿Querés decir: {name}?')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-CA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('frage.meinst_du', 'Tu veux dire : {name} ?')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('konto.angemeldet_uebernommen', 'Prijava je uspjela ✓ Tvoje vožnje s ovog uređaja su preuzete.'),
    ('konto.angemeldet_gespeichert', 'Prijava je uspjela ✓ Tvoje službene vožnje sada su spremljene na svim uređajima.'),
    ('konto.angemeldet_als_titel', 'Prijava: {email}'),
    ('konto.angemeldet_als', 'Prijava: {email}'),
    ('konto.abgemeldet', 'Odjava je uspjela ✓ Tvoje vožnje ostaju na tvom računu.'),
    ('fahrtenbuch.weit_gekommen', 'Prijeđeno: {km}'),
    ('speicher.anderes', 'ℹ️ Današnja je vožnja već odvožena na drugom uređaju.'),
    ('bilanz.durchfahren', 'Prijeđeno:'),
    ('start.schon_gefahren', '🎈 Današnja je vožnja već odvožena – sad samo iz zabave.'),
    ('ligen.max_erstellt', 'Broj tvojih liga prijatelja već je najveći mogući ({n}).'),
    ('duell.du_abgelehnt', 'Odbijeno.'),
    ('duell.teilen_sieg', '⚔️ „WieWeit?“ duel protiv igrača {name}: pobjeda {stand}! Usuđuješ li se i ti?'),
    ('duell.teilen_niederlage', '⚔️ „WieWeit?“ duel protiv igrača {name}: poraz {stand}. Tko će me izazvati?'),
    ('duell.eingeladen', 'Poziv poslan ✓'),
    ('server.nicht_angemeldet', 'Nema prijave'),
    ('db.probe_genutzt', 'Proba je već iskorištena.'),
    ('klient.gefahren', 'Vožnja tog dana: {strecke}.'),
    ('tipp.duell_perfekt', 'Runde u kojima su sva tri odgovora točna.'),
    ('tipp.heimat', 'Možeš birati samo kolodvore do kojih te već dovela neka vožnja.'),
    ('tipp.stat_halt', 'Koliko često (u % tvojih vožnji) je prijeđen koji dio trase. „Cilj“ = cijela trasa.'),
    ('db.liga_antworten_erst_fahren', 'Najprije odvozi svoju vožnju – onda vidiš odgovore ostalih.'),
    ('mitspieler.blockiert_marke', ' · blokirano'),
    ('mitspieler.heimat', 'Matični kolodvor: {ort}'),
    ('fahrgast.online_zeigen', 'Prikaži me drugim igračima'),
    ('fahrgast.heimat_loeschen', 'Izbriši matični kolodvor'),
    ('fahrgast.ort_oder_plz', 'Mjesto ili pošt. broj'),
    ('daten.meine_daten_loeschen', 'Izbriši moje podatke'),
    ('daten.konto_loeschen', 'Izbriši račun'),
    ('daten.endgueltig_loeschen', 'Trajno izbriši'),
    ('test.alle_loeschen', 'Izbriši sve spremljene vožnje'),
    ('test.ja_alles', 'Da, izbriši sve'),
    ('test.ja_heute', 'Da, izbriši današnje'),
    ('test.heute_loeschen', 'Izbriši današnje vožnje'),
    ('worker.zum_tag', 'Otvori dan')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;
