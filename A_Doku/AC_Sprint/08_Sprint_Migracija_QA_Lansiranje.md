# Sprint 08 — Migracija, QA i postupno lansiranje

## Cilj

Sigurno prevesti postojeći statički prototip i lokalne rezultate u produkcijski sustav bez gubitka sadržaja, bez lažnog pretvaranja starih sažetaka u potpune vožnje i uz mogućnost brzog povratka.

## Inventar prije migracije

Prije prve promjene izraditi strojno čitljiv izvještaj:

- broj stanica, kategorija, lokalnih pitanja i generiranih dana;
- schema/verzija svakog YAML formata;
- svi nepoznati ili nevažeći ID-evi stanica;
- svih 6-staničnih dnevnih planova;
- aktivne lokalne ključeve i strukturu rezultata;
- build status, testove i poznata upozorenja;
- aktualni `git status` i sve Claudeove nedovršene izmjene.

Ne oslanjati se na brojke iz ovoga dokumenta jer se sadržaj aktivno dopunjava.

## Strategija migracije

### Faza A — kompatibilnost

- Dodati verziju formata dnevnog plana.
- Čitač u razvoju može prepoznati stari format radi pregleda, ali produkcijski novi dan objavljuje samo novi Tagesdreieck format.
- Generator i validator rade prije promjene UI-a.
- Postojeći testni dani zadržavaju se u posebnom fixture/legacy prostoru ili se kontrolirano regeneriraju uz pregled diffa.

### Faza B — backend iza feature flaga

- Uvesti autentikaciju, službeni zapis i dual-read usporedbu bez javnog uključivanja.
- U testnom okruženju usporediti stari klijentski rezultat i novi server izračun za iste odgovore.
- Ne raditi nekontrolirani dual-write službenih rezultata u dva neovisna izvora.

### Faza C — službena vožnja

- Za mali udio internih/testnih korisnika uključiti server claim prve vožnje.
- Promatrati konflikte, prekide mreže, idempotenciju i razlike izračuna.
- Tek nakon stabilnosti uključiti anonimne produkcijske korisnike.

### Faza D — Reisen i stanice

- Objaviti ograničeni broj provjerenih dana i stanica.
- Držati ostatak `noindex` dok ne prođe kvalitetu.
- Uključiti jučerašnju objavu, zatim glasanje.

### Faza E — Fahrtenbuch

- Najprije testno pravo bez novca.
- Zatim zatvorena beta pretplate.
- Tek nakon provjere prava, webhookova, otkazivanja i pravnih tekstova ponuditi 2,99 € javno.

## Migracija lokalne povijesti

Današnji `localStorage` sadrži sažetke, ne potpuni dokaz službenih odgovora. Zato:

- ne označavati ih kao potpuno službene nove vožnje;
- omogućiti jednokratni uvoz broja odigranih dana i osnovnog legacy sažetka ako je tehnički pouzdano;
- prikazati oznaku `Aus früherer Version`;
- ne uključiti legacy zapis u javne agregate, rijetkost, smiješne odgovore ili osvajanje novih polja;
- konflikt datuma s novom službenom vožnjom rješava se u korist novog autoritativnog zapisa;
- korisniku prije uvoza objasniti što će biti preneseno.

Ako je kvaliteta starog podatka preniska, poštenije je prenijeti samo broj dana nego prikazivati netočnu detaljnu rutu.

## Matrica ključnih scenarija

### Identitet

- novi anonimni uređaj;
- povratak na isti anonimni uređaj;
- brisanje cookiesa/local storagea;
- povezivanje s novim računom;
- povezivanje s računom koji već ima današnju vožnju;
- dva istodobna uređaja jednog računa;
- odjava i ponovna prijava.

### Igra

- svih 6 smjerova trokuta;
- prekid prije i poslije završetka;
- povratak nakon propisana 4 sata;
- isti zahtjev poslan više puta;
- replay nakon službenog završetka;
- promjena pravila ili pitanja usred dana mora biti zabranjena ili verzionirana.

### Moderacija

- prihvaćanje novog kanonskog odgovora;
- povezivanje sa sinonimom;
- odbijanje;
- masovno pojavljivanje jednog odgovora;
- preračun Hinfahrt i Rückfahrt;
- greška posla i sigurno ponavljanje;
- naknadno prihvaćanje nakon zatvorenog glasanja.

### Pristup i naplata

- danas, jučer i dan -2 oko ponoći;
- aktivna, istekla, otkazana, grace i refunded pretplata;
- drugi uređaj nakon kupnje;
- kašnjenje webhooka;
- zaključani API i cache;
- izvoz/brisanje računa.

### Javno objavljivanje

- dan bez dovoljno kandidata za glasanje;
- neriješen rezultat glasanja;
- mala populacija i prag anonimnosti;
- promjena agregata nakon objave;
- stanica promijenjenog imena/sluga;
- noćni posao ponovljen dvaput.

## Testiranje izračuna

Izraditi `golden` skup službenih vožnji s poznatim odgovorima i očekivanim:

- priznatim/nepriznatim statusima;
- kilometrima i postotcima;
- poljima i prijeđenim stanicama;
- završnom stanicom;
- Hinfahrt/Rückfahrt rezultatima;
- rezultatom prije i poslije prihvaćanja novog odgovora.

Svaka promjena algoritma mora eksplicitno ažurirati verziju pravila i golden očekivanja. Ne prihvaćati masovnu promjenu snapshotova bez objašnjenja.

## Opterećenje i otpornost

Testirati vršni promet odmah nakon objave dana i nakon moderatorskog prihvaćanja popularnog odgovora:

- istodobni claim službene vožnje;
- red preračuna tisuća pogođenih putovanja;
- live broadcast bez slanja privatnih payloadova;
- javni cache i stampede nakon ponoći;
- glasanje u posljednjim minutama;
- degradirani način kad live kanal, moderacija ili naplata privremeno nisu dostupni.

Igra mora moći završiti uz jasnu odgodu spremanja ako pomoćni javni prikazi nisu dostupni. Greška naplate ne smije uništiti putovanje.

## Feature flagovi i povratak

Odvojeni flagovi:

- `tagesdreieck_ui`;
- `official_journey_backend`;
- `answer_recalculation`;
- `reisen_public_pages`;
- `funny_voting`;
- `station_pages`;
- `fahrtenbuch_entitlements`;
- `payments_live`.

Povratak isključuje novu površinu, ali ne briše već spremljene službene podatke. Migracije baze moraju biti unaprijed kompatibilne barem kroz razdoblje postupnog uključivanja. Za destruktivnu migraciju potreban je zaseban odobren plan i potvrđen backup.

## Posao prije objave (prikupljeno u Sprintovima 02–04)

Odluka Kresimira 18. 11. 2026: sve do sada je testiranje i priprema; ove stavke idu u jedan zajednički posao prije objave.

- [ ] **Objava admina** na `admin.wieweit.com`: Cloudflare Worker `wieweit-admin` (statične datoteke iz `B_App/admin`), custom domena, **Cloudflare Access** (samo Kresimirova e-pošta, jednokratni kod) – upute u `B_App/admin/README.md`. Do tada admin radi lokalno (`python -m http.server 8090`).
- [ ] **Cloudflare Turnstile** (captcha) za anonimnu prijavu.
- [ ] **Supabase Pro** (umjesto Free).
- [ ] **Isključiti Testmodus**: `TESTMODUS` u `Spiel.tsx` i secret `WIEWEIT_TESTMODUS` na serveru.
- [ ] **Podići email rate limit** u Supabase Auth (sada 30/h).
- [ ] **Čišćenje starih anonimnih profila** (i zauzetih Spitznamea na njima).
- [ ] **Web zapisi** (A/CNAME) za `wieweit.com` i `www`.
- [ ] **Testni podaci:** dev projekt (s testnim igračima `@testdaten.wieweit.invalid`) se kod pravog puštanja briše; produkcija kreće bez njih (ako se dev projekt ipak zadrži: `npm run testdaten -- --loeschen`).
- [ ] **Objava Workera „wieweit“** (igra + Reisen, Sprint 04f): `npm run build` u `web/`, `npm run deploy` u `worker/`, domene `wieweit.com` i `www` na Worker – upute u `B_App/worker/README.md`.
- [ ] **Indeksiranje uključiti tek kod javne objave:** `INDEXIEREN` = `"1"` u `worker/wrangler.jsonc` i `robots` u `web/app/layout.tsx`.
- [ ] **Regio-spremno (Sprint 10a):** migracija `20261120090000_sprint10a_regio.sql` pokrenuta (tablica `spiele`, `p_spiel`) – prije lansiranja, dok je baza mala.
- [ ] **Regio igre (Sprint 10b):** migracija `20261120150000_sprint10b_regio_spiele.sql`; prava Regio pitanja umjesto testnih dana (`plan:regio -- --ueberschreiben`); stvarni `start` u `content/spiele.yaml`; `aktiv = true` za objavljene regije; objava s `npm run build:alle`.
- [ ] **Meine Fahrtenbuch (Sprint 06):** funkcija `fahrt` mora odbiti vožnje starije od jučer bez pretplate (do tada okvir „Deine Fahrt“ to skriva samo u pregledniku).
- [ ] Po želji: Cloudflare račun premjestiti na dabrory.games; DMARC `p=quarantine`; Zoho ime pošiljatelja „Wie weit?“ i 2FA.
- Rok izvan objave: **Scaleway API ključ istječe 18. 11. 2027** (nova lozinka u Supabase SMTP i novi `SCW_SECRET_KEY`).

## Go/no-go kontrolna lista

Lansiranje je dopušteno samo ako:

- svi golden testovi prolaze;
- šest smjerova radi na mobilnom i desktopu;
- RLS testovi ne otkrivaju tuđe podatke;
- dva uređaja ne mogu stvoriti dvije službene vožnje istog računa/dana;
- preračun je idempotentan i auditiran;
- noćna objava i zatvaranje glasanja probno su izvedeni;
- danas/jučer/dan-2 prava prolaze oko ponoći;
- restore sigurnosne kopije je provjeren;
- moderacijski red ima vlasnika i raspored;
- pravni, licencni i pretplatnički tekstovi su potvrđeni;
- postoje dashboard, alarmi i postupak incidenta;
- stari testni URL-ovi nisu indeksabilni u produkciji.

## Završni kriteriji

- Migracija sadržaja ima izvještaj prije/poslije bez izgubljenih ID-eva.
- Legacy lokalni sažeci nisu lažno predstavljeni kao potpuna službena putovanja.
- Svaka velika funkcija može se neovisno uključiti i isključiti.
- Postoji dokumentiran povratak bez brisanja korisničkih putovanja.
- Produkcijska odluka temelji se na testovima i mjerenjima, ne samo na uspješnom buildu.

## Predaja nakon lansiranja

Zabilježiti stvarni datum lansiranja, verziju pravila, aktivne flagove, poznate probleme, vlasnike operativnih zadataka i pragove alarma. Prvih sedam dana svakodnevno pregledavati claim konflikte, moderacijski red, preračune, javnu objavu, privatnost i konverziju Fahrtenbucha.
