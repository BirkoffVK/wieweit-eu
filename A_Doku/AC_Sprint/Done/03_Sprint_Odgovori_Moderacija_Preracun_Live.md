# Sprint 03 — Odgovori, moderacija, preračun i live podaci

## Cilj

Pretvoriti današnje nepoznate odgovore u kontrolirani operativni proces: odgovor ulazi u red za pregled, moderator ga nekoliko puta dnevno prihvaća ili odbija, a prihvaćanje deterministički preračunava samo službene vožnje i osvježava privatne i javne rezultate.

## Razdvajanje vremena

### Na dan igre

- Nepoznati odgovor odmah dobiva status `pending`.
- Igrač nastavlja igru prema rezultatu poznatom u tom trenutku.
- Moderator periodično pregledava nove odgovore.
- Prihvaćeni odgovor ulazi u kanonsku listu ili mapu sinonima.
- Pogođene službene vožnje ponovno se računaju.
- Dostupni live prikazi dobivaju novu verziju podataka.

### Dan poslije

- Javni sažetak jučerašnjeg dana prikazuje aktualno priznate podatke.
- **Naziv u igri: „Perle des Tages“** (odluka Kresimira 18. 11. 2026; „Die hellste Kerze des Tages“ odbačeno zbog ironične izreke).
- Kandidat za najsmješniji odgovor je **svaki odgovor iz prve službene igre koji nije bio na našem popisu** (najčešće **krivi** – „tu je vic“), a moderator ga je procijenio kao smiješan i siguran za javnu objavu (odluka Kresimira 18. 11. 2026). Neki od njih mogu biti i naknadno priznati – to se doradi kad igra zaživi. Ne mora biti prihvaćen kao točan. *(Odluka Kresimira 17. 11. 2026; zamjenjuje raniji prijedlog „samo odobreni novi odgovori“.)*
- Naknadno prihvaćen odgovor smije ažurirati rezultat i agregate, ali nakon zatvaranja glasanja ne ulazi retroaktivno u završeni izbor.

## Model odgovora

Za svako pojavljivanje odgovora čuvati:

- izvorni unos igrača, uz strogo ograničen pristup;
- normalizirani oblik;
- pronađeni kanonski odgovor ili `null`;
- status `known`, `pending`, `accepted`, `rejected`, `accepted_later`;
- kategoriju/pitanje, jezik i kontekst;
- identifikator službene vožnje i redni broj;
- vrijeme unosa i vrijeme odluke;
- moderatora i kratki razlog odluke;
- verziju normalizatora i pravila;
- oznaku smije li odgovor biti kandidat za javno glasanje.

Kanonsku listu odgovora ne mijenjati neprovjerenim klijentskim unosom. Jedna moderatorska odluka mora moći riješiti više jednakih normaliziranih unosa, ali svaki pogođeni zapis zadržava vlastitu povijest.

## Moderacijski ekran

Red mora omogućiti grupiranje po kategoriji i normaliziranom odgovoru te prikazati:

- broj pojavljivanja;
- nekoliko nužnih konteksta bez otkrivanja profila;
- postojeće slične kanonske odgovore;
- akcije `Prihvati kao novi`, `Poveži sa postojećim`, `Odbij`, `Treba dodatnu provjeru`;
- odvojenu akciju `Dopusti kandidaturu za smiješan odgovor`;
- pregled posljedice: koliko će se službenih vožnji preračunati.

Prije javne kandidature provjeriti osobne podatke, uvrede, govor mržnje, reklame, URL-ove, telefonske brojeve i sadržaj koji može identificirati osobu. Samo prihvaćanje kao točnog odgovora ne znači automatski javnu objavu, a odbijen (krivi) odgovor i dalje smije biti kandidat ako je odobren kao siguran.

## Deterministički preračun

Preračun mora koristiti izvorne službene odgovore, isti dnevni plan i eksplicitnu verziju pravila. Potrebno je ponovno izvesti cijeli slijed jer promjena ranog odgovora može promijeniti polja, završnu stanicu, vozilo, povratnu rutu i radar.

Proces:

1. moderatorska odluka stvara događaj;
2. pronalaze se pogođene službene vožnje;
3. posao se stavlja u idempotentan red;
4. izračun se izvodi na serveru;
5. nova verzija putovanja sprema se transakcijski;
6. razlika se prenosi u dnevne agregate;
7. objavljuje se signal o novoj verziji;
8. klijent dohvaća autoritativan rezultat i prikazuje što se promijenilo.

Ne prepravljati povijest bez traga. Zadržati audit događaj sa starom i novom verzijom sažetka.

## Live ponašanje

- Live znači: prikazati sve trenutno službeno dostupne podatke, ne simulirati trenutačnost ondje gdje obrada još traje.
- Nakon pitanja mogu se prikazati sigurni zbirni podaci za to pitanje; prije odgovora ne otkrivati tragove.
- Nakon završetka prikazati aktualni rezultat i obavijest ako je naknadno preračunat.
- Koristiti emitiranu obavijest kao signal, a rezultat ponovno dohvatiti iz baze.
- Prikazati `Stand: 14:35` ili verziju kako bi korisnik razumio promjene.
- Ako live kanal ne radi, periodičko osvježavanje i ručni refresh moraju dati ispravan rezultat.

## Agregati

Minimalne projekcije:

- `daily_summary` — broj službenih vožnji, smjerovi, prosjeci, distribucije;
- `station_daily_stats` — polazište, cilj, prolaz, završna stanica, prvo osvajanje;
- `route_daily_stats` — korišteni par/smjer, promet, Hin/Rück;
- `answer_daily_stats` — poznati, rijetki, novi, pending i prihvaćeni odgovori;
- `funny_answer_stats` — samo moderirani kandidati i glasovi.

Agregati moraju podržati korekciju delte pri preračunu, ili sigurnu potpunu obnovu dana. Mora postojati noćni reconciliation koji uspoređuje agregate s izvorom.

## Testovi

- Prihvaćanje jednog normaliziranog odgovora preračuna sve i samo pogođene službene vožnje.
- Ponovno pokretanje istog posla ne udvostručuje agregate.
- Replay odgovor nikada ne ulazi u moderaciju.
- Odbijeni odgovor ne mijenja rezultat.
- Promjena ranog odgovora reproducibilno mijenja niz kasnijih posljedica.
- Korisnik bez ovlasti ne može čitati tuđe sirove odgovore.
- Live prekid ne kvari spremljeni rezultat.
- Zatvoreno glasanje ne dobiva retroaktivnog kandidata.
- Reconciliation otkriva i popravlja namjerno uvedenu razliku agregata.

## Kriteriji prihvaćanja

- Moderator može obraditi red bez izravnog uređivanja YAML-a ili baze.
- Svaka odluka ima trag i može se objasniti.
- Prihvaćeni odgovor ažurira službenu vožnju, osobni prikaz i javne agregate.
- Privatni unos nije automatski javni sadržaj.
- Sustav podnosi ponavljanje posla i prekid veze.
- Postoje mjerila: veličina reda, starost najstarijeg odgovora, broj grešaka preračuna i razlika agregata.

## Izvan opsega

Konačni sustav glasanja i SEO predlošci dolaze u sljedećim sprintovima. Ovdje se pripremaju sigurni kandidati i autoritativni podaci.

## Odluke Kresimira (18. 11. 2026)

Vrijede uz odluke od 17. 11. 2026 (README). Gdje se razlikuju od teksta iznad, vrijede ove.

1. **Admin = zasebna stranica** s potpuno odvojenim ulazom i prijavom, nad istim podacima (ista Supabase baza). Nije skriveni prikaz u igri. Adresa `admin.wieweit.com` (mapa `B_App/admin`, vlastiti deploy na Cloudflare); prvi ulaz Cloudflare Access (kod na e-poštu Kresimira), zatim prijava e-pošta + lozinka + TOTP; baza provjerava ulogu admin.
2. **Neprepoznat odgovor:** igrač vidi „nicht gefunden“, 0 km i kratko „Wird geprüft – wenn die Antwort stimmt, wird deine Fahrt nachberechnet.“ Igra ide dalje bez čekanja.
3. **Akcije u redu:** `Heute gültig` (samo taj dan) · `Dauerhaft` (u YAML popis; Claude pripremi datoteku, Kresimir sprema i radi git) · `Alias von …` (tipfeler/sinonim, trajno) · `Falsch`; uz to zaseban prekidač `Lustig – darf öffentlich`. Zasad tako, doradit će se nakon prvih proba.
4. **Novo priznat odgovor** se tijekom dana računa kao vrlo rijedak (Flugzeug); u ponoć se računa iz stvarnog udjela kao svi ostali. Ako dođu dva ista, priznaje se stariji (prvi). **Vrijeme dolaska odgovora mora se spremati**, i za svakog igrača broj novo priznatih valjanih odgovora (on je prvi upisao odgovor koji je zatim priznat).
5. **Preračun:** u ponoć se sve preračuna. Naknadno priznanje mijenja rezultat do kraja sljedećeg dana; nakon toga se ništa više ne mijenja.
6. **Live:** bez Realtimea. Rezultat se dohvaća pri otvaranju igre i povratku u prvi plan te periodički dok je igra vidljiva, uz „Stand: HH:MM“. Paziti da se sustav ne opterećuje.
7. **Rijetkost iz odgovora igrača:** stvarni udjeli vrijede tek od 50 službenih vožnji dana po pitanju i smjeru (Hin/Rück); do tada `seltenheit_start`. Udio → rijetkost **logaritamski**: `seltenheit = 1 − ln(1 + 100·udio) / ln(101)` (50 % Fahrrad, 10 % Auto, 5 % Zug, 1 % Schnellzug, 0,5 % Flugzeug; potvrđeno 18. 11. 2026). Ponoćni preračun automatski u 00:05 (Europe/Berlin).
8. **Obavijest:** e-poruka na `kontakt@wieweit.com` u **9, 12, 15 i 18 h** (Europe/Berlin) s brojem novih odgovora za pregled, samo ako ih ima. U admin se može ući uvijek.
9. **Agregati u ovom sprintu:** samo `daily_summary` i `answer_daily_stats`. Statistike stanica i ruta (`station_daily_stats`, `route_daily_stats`) u Sprintu 05.

### Ideje za razmisliti (nije odluka, 18. 11. 2026)

- **Lista „Entdecker“:** tko ima više novo priznatih odgovora (bio je prvi), viši je na listama. Isto tako lista po broju „Perle des Tages“ pobjeda u glasanju.
- **Obavijest igraču kod neprepoznatog odgovora**, ovisno o stanju:
  - odgovor je već provjeren i odbijen → „Schon geprüft – nicht anerkannt.“;
  - odgovor je već u redu za provjeru → „Dieser Vorschlag liegt uns schon vor – wir prüfen ihn.“;
  - odgovor je naknadno priznat → obavijest o priznanju i preračunu.

## Stanje provedbe

| Korak | Sadržaj | Stanje |
|---|---|---|
| 03a | baza: red za pregled, odluke, vrijeme upisa, Entdecker (`B_App/supabase/migrations/Done/20261118170000_sprint03a_moderation.sql`) | ✅ 18. 11. (pokrenuto i testirano: 10 krivih upisa → 10 redaka, `field_hit` točan) |
| 03b | preračun vožnji na serveru (Edge Function), `confirmed` i vrijeme pokušaja u upisu (`migrations/Done/20261118190000_sprint03b_preracun.sql`, `functions/fahrt/index.ts`, `web/lib/server.ts`, `typen.ts`, `Spiel.tsx`) | ✅ 18. 11. (postavljeno i testirano) |
| 03c | admin stranica `admin.wieweit.com` (Cloudflare Access, lozinka + TOTP) – `B_App/admin/` (statična, bez builda; upute u `admin/README.md`) | ✅ 18. 11. lokalno (admin račun, test). **Objava** → posao prije objave, Sprint 08 (odluka Kresimira 18. 11.) |
| 03d | igra: „Wird geprüft …“, osvježavanje i „Stand: HH:MM“, obavijest o preračunu; **u Fahrtenbuchu dana svaki vlastiti neprepoznati upis sa statusom** (wird geprüft · anerkannt · nicht anerkannt) – zahtjev Kresimira 18. 11. 2026. Datoteke: `functions/fahrt/index.ts` (status upisa u `fahrt`), `web/components/Spiel.tsx`, `web/lib/server.ts`, `typen.ts`, `app/globals.css`. Gumb „Abgelehnte Antworten kopieren“ samo još u lokalnom prototipu | ✅ 18. 11. (Kresimir: „03d je ok“) |
| 03e | ponoćna rijetkost 00:05, e-poruke 9/12/15/18 h, `daily_summary`, `answer_daily_stats` (migracije `…210000_sprint03e_seltenheit.sql`, `…210100_sprint03e_zeitplan.sql`, `functions/fahrt` aktion cron, `content/regeln.yaml`: `seltenheit_min_fahrten` 50, `seltenheit_k` 100 – logaritamska formula: odluka Kresimira 18. 11. 2026) | ✅ 18. 11. postavljeno (pg_cron svaki sat u :05, ključ u Vaultu i u funkciji); ručno pokretanje 200, e-poruka u 18 h stigla u Zoho. Ponoćni preračun provjeriti 19. 11. |
| 03f | ~~skripta „Dauerhaft → YAML“~~ → premješteno u **Editor-aplikaciju** (vidi dolje, zaseban posao kasnije) | – |
| 03g | LLM-pomoć u adminu: 8 fiksnih grupa, „Prompt kopieren“ → odgovor → „Anwenden“ (vidi dolje) – `migrations/Done/20261118230000_sprint03g_llm.sql`, `B_App/admin/` | ✅ 18. 11. (migracija pokrenuta; testirano: prompt → odgovor → Anwenden, falsch/alias odmah, neu i unsicher ostaju s prijedlogom, „Erledigt“ + „zurück“) |

Pravilo za pokušaje (odluka Kresimira 18. 11. 2026): ako je polje na kraju ipak pogođeno, naknadno priznat krivi pokušaj
ne mijenja vožnju (samo Entdecker); ako je polje ostalo prazno, polje dobiva prvi priznati pokušaj po vremenu i vožnja se preračuna.

## Odluke Kresimira (18. 11. 2026, večer) – LLM-pomoć i uloge

**03g – LLM-pomoć u adminu (ručni način, kasnije automatski preko API-ja istim formatom):**
1. **8 fiksnih grupa, uvijek iste:** Hin pitanje 1–2, 3–4, 5–6, 7–8 · Rück 1–2, 3–4, 5–6, 7–8. Lokalno pitanje s rute ide u grupu svojeg mjesta (više lokalnih pitanja na istom mjestu = isti prompt).
2. Svaka grupa: gumb **„Prompt kopieren“**, polje za odgovor modela, gumb **„Anwenden“**, broj još otvorenih upisa.
3. Prompt: pitanje, granice, postojeći odgovori i otvoreni upisi grupe (bez prijedloga). Najviše ~150 upisa po promptu, najprije oni s najviše igrača; ostatak ostaje otvoren → isti gumb ponovno dok grupa nije prazna.
4. **Kratak format odgovora**, jedan redak po upisu: `ID|art|Antwort|sicher/unsicher|ja/nein|Grund`.
5. **„Anwenden“:** siguran **Alias** (na postojeći odgovor) i sigurno **falsch** provode se odmah; **lustig** samo kao oznaka za pregled; **novi točni odgovori** i sve **nesigurno** ostaju Kresimiru s prijedlogom i obrazloženjem.
6. Trag odluke: **„Vorschlag LLM“**. Filter **„Erledigt“** pokazuje sve riješeno (admin i LLM), svaka odluka se može poništiti („zurück“).
7. **Popis u adminu ima istu strukturu kao LLM-Hilfe** (zahtjev Kresimira 18. 11.): dan → uvijek svih 8 paketa (Hin 1–2 … Rück 7–8, prazni kao „leer“) → pitanja po poziciji. Natpisi paketa veći i u 4 boje (1–2 plava, 3–4 zelena, 5–6 narančasta, 7–8 ljubičasta – iste za Hin i Rück), gore i dolje. Paketi se mogu zatvoriti/otvoriti (stanje se pamti u pregledniku). U naslovu „in LLM einfügen“ (ne „Claude“).

**Uloge (za kasnije):**
- **Moderator** (dnevno, web-admin, može se delegirati): red za pregled, LLM-pomoć, Heute gültig, Alias, Falsch, Lustig. Kad bude više admina, „Dauerhaft“ postaje prijedlog moderatora uredniku („Für die Liste vorschlagen“).
- **Urednik sadržaja** (tjedno / povremeno, Kresimir): **lokalna Editor-aplikacija na PC-u** nad istom bazom – dolje: prijedlozi za popise, aliasi, statistika odgovora; lokalno: nova pitanja i popisi, trase, priprema dana; gore: gotovi dani (`upsert_day`). YAML + git ostaju izvor istine za sadržaj. Pravila: tajni ključ samo lokalno (aplikacija se nikad ne objavljuje), odigrani dani se ne mijenjaju, dolje samo zbirni podaci i upisi za odlučivanje (bez profila igrača). Zamjenjuje 03f; zaseban sprint kasnije.

