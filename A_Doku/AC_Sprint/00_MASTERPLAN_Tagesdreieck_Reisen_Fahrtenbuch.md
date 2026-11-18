# Glavni plan: Tagesdreieck, Reisen i Meine Fahrtenbuch

## 1. Vizija proizvoda

Wie Weit? ostaje dnevna igra pogađanja udaljenosti, ali više nije samo jedna izolirana igra. Postaje mali putnički portal u kojem današnja igra stvara sutrašnji sadržaj.

Središnji ciklus proizvoda je:

1. Danas su istaknute tri stanice.
2. Igrač bira polazište i jedno od preostala dva odredišta.
3. Njegova prva završena vožnja postaje jedina službena vožnja toga dana.
4. Novi odgovori tijekom dana prolaze periodični pregled; prihvaćeni odgovori mogu promijeniti službeni rezultat.
5. Sutradan se objavljuje javna stranica jučerašnjeg putovanja.
6. Igrači glasaju za najsmješnije nove odgovore prethodnog dana.
7. Stanice, odgovori i putovanja trajno pune arhivu portala.
8. Danas i jučer su osobno vidljivi besplatno; starija osobna putovanja pripadaju pretplati Meine Fahrtenbuch.

Igra je ulaz, putnički sadržaj je razlog povratka, a osobna arhiva je glavni plaćeni proizvod.

## 2. Trenutačno stanje koda — 17. 11. 2026.

Projekt je još uvijek statički Next.js prototip bez baze podataka i produkcijskog identiteta korisnika.

- `B_App/web/scripts/plan.mjs` generira šest stanica i tri cilja po polazištu.
- `B_App/web/lib/typen.ts` u tipu dana još opisuje šest stanica i tri cilja.
- `B_App/web/components/Spiel.tsx` vodi igru u pregledniku, koristi lokalno spremanje i još ima uključen testni način rada.
- `B_App/web/lib/speicher.ts` sprema samo sažetak rezultata u `localStorage`; ne sprema službene odgovore po pitanju.
- `B_App/web/components/Navi.tsx` još sadrži `Stammtisch`; cilj je zamijeniti ga područjem `Reisen`.
- `B_App/web/components/Ansichten.tsx` prikazuje lokalne statistike i privremeni sadržaj Stammtischa.
- `B_App/web/next.config.mjs` koristi statički izvoz.
- Sadržaj je znatno proširen: približno 178 kategorija, 406 lokalnih pitanja i deset generiranih dana. Brojeve ponovno provjeriti prije implementacije jer se sadržaj aktivno mijenja.
- Dokumentacija i kod nisu potpuno usklađeni: pojedini tekstovi još spominju 6 stanica, 3 cilja ili samo 7 testnih dana.

Zaključak: novi koncept nije mala vizualna promjena. On uvodi novu domensku jezgru, identitet, bazu, moderaciju, agregate, javno objavljivanje i pretplatu. Migracija mora biti postupna.

## 3. Nepromjenjive poslovne odluke

### 3.1. Tri stanice dnevno

Svaki dan ima točno tri istaknute stanice A, B i C. Igrač bira jednu kao polazište, a zatim jedno od preostala dva odredišta. To daje:

- 3 moguća polazišta;
- 2 odredišta po polazištu;
- 6 usmjerenih izbora;
- 3 jedinstvena para stanica.

Sve tri veze A–B, A–C i B–C moraju biti igrive i sadržajno kvalitetne. Opisuju se samo tri istaknute stanice. Stanice kroz koje vlak prolazi nisu dnevni izbori, ali ulaze u statistike prolaska.

### 3.2. Jedna službena vožnja

Samo prva završena Hinfahrt za jedan identitet i dan postaje službena. Rückfahrt se naknadno veže na istu službenu vožnju. Svi kasniji pokušaji su zabava u trenutačno otvorenoj stranici i ne ulaze u bazu, javne agregate, rijetkost odgovora, smiješne odgovore, statistike stanica ni osvajanje polja.

### 3.3. Danas, jučer i arhiva

- **Danas:** igra, aktualni službeni rezultat i dostupni live podaci.
- **Jučer:** javna stranica dana, osobna stranica i glasanje za najsmješnije nove odgovore.
- **Dan -2 i starije:** javna povijest ostaje besplatna; detaljna osobna povijest zaključana je bez pretplate.

Danas i jučer uvijek su besplatno dostupni svim igračima na njihovom uređaju odnosno računu.

### 3.4. Identitet i više uređaja

Anonimni igrač na svakom uređaju može biti zaseban identitet. Ne provodi se deduplikacija po IP adresi. To je prihvatljivo.

Prijavljeni korisnik na više uređaja mora vidjeti isti službeni rezultat, istu povijest i isti status pretplate. Ako na dva uređaja istodobno završi igru, baza atomski priznaje samo prvu dovršenu Hinfahrt. Druga postaje nespremljeni pokušaj za zabavu.

### 3.5. Javno i privatno

- Javna dnevna stranica, npr. `/de/reisen/2026-11-17`, prikazuje zbirne podatke cijele aplikacije i može biti indeksirana.
- Privatna osobna stranica, npr. `/de/reisen/2026-11-17/meine-reise`, određuje korisnika iz sesije. Korisnički ID nikada nije dio URL-a. Stranica ima `noindex`.
- Javne stanice imaju trajne, indeksabilne URL-ove.

## 4. Ciljana navigacija i informacijska arhitektura

Glavna navigacija:

1. **Heute** — današnja igra.
2. **Reisen** — današnji trokut, jučerašnje putovanje, arhiva, stanice i zanimljivi odgovori.
3. **Karte** — osobno osvojena mreža i polja.
4. **Statistik** — osobne i javne statistike prema ovlastima.
5. **Mehr** — prijava, pretplata, pravila, privatnost, postavke i pomoć.

`Stammtisch` se ne zadržava kao glavni odjeljak. Njegovu društvenu funkciju preuzimaju Reisen, glasanje i zanimljivi odgovori.

## 5. Slojevi podataka

### Sloj A — stabilan sadržaj

- stanice i željeznička mreža;
- kategorije pitanja;
- priznati odgovori i sinonimi;
- lokalna pitanja stanica i ruta;
- sadržaj za opis stanice.

### Sloj B — dnevna ponuda

- datum i vremenska zona;
- tri istaknute stanice;
- tri jedinstvena para i šest smjerova;
- plan pitanja i verzija pravila;
- status: nacrt, objavljeno, zatvoreno.

### Sloj C — službena vožnja

- identitet, dan, polazište i odredište;
- Hinfahrt i opcionalna Rückfahrt;
- svi službeni odgovori i njihov redoslijed;
- rezultat, osvojena polja, vozilo, završna stanica;
- verzija izračuna i vremena početka/završetka;
- status službeno/preračunato.

### Sloj D — moderacija i preračun

- nepoznati sirovi odgovor;
- normalizirani i kanonski oblik;
- status `pending`, `accepted`, `rejected`, `accepted_later`;
- moderator, vrijeme odluke i verzija pravila;
- dopuštenost za izbor najsmješnijeg odgovora;
- zapis svakog preračuna.

### Sloj E — agregati i objavljivanje

- dnevni sažetak;
- statistike stanice po danu;
- statistike rute po danu;
- statistike odgovora po danu;
- kandidati, glasovi i pobjednici smiješnih odgovora;
- javno objavljene stranice i vrijeme zadnje izmjene.

## 6. Tehnička arhitektura

Preporučena osnova je Supabase u Frankfurt regiji: Postgres, anonimna autentikacija, prijava e-poštom ili OAuth-om, Row Level Security i funkcije/transakcije za službenu vožnju. Anonimni korisnik kasnije povezuje identitet s prijavljenim računom kako bi sačuvao povijest.

Statički izvoz više nije dovoljan za cijelu aplikaciju. Preporučeni hibrid:

- javne stranice dana i stanica: generiranje/obnova na serveru, dnevni posao i kontrolirani live sloj;
- privatne osobne stranice: dinamički podaci vezani uz sesiju;
- gameplay: brz klijentski tok, ali službeno dovršenje potvrđuje server;
- agregati: server-side poslovi ili transakcijski događaji, ne zbrajanje u pregledniku;
- live obavijesti: emitiranim kanalima šalje se signal da je verzija rezultata promijenjena; klijent zatim dohvaća autoritativan zapis.

## 7. Model preračuna

Prihvaćanje ranije nepoznatog odgovora može promijeniti više od jednog boda. Može promijeniti udaljenost, osvojena polja, završnu stanicu, dostupnu povratnu rutu i završni radar. Zato se ne radi ručno dodavanje bodova nego determinističko ponovno izvođenje cijele službene Hinfahrt/Rückfahrt s izvornim odgovorima i verzioniranim pravilima.

Svaki preračun mora biti:

- ponovljiv;
- idempotentan;
- zabilježen;
- izveden samo nad službenom vožnjom;
- sposoban poslati novu verziju privatnom rezultatu i agregatima.

## 8. Poslovni model

Glavni plaćeni proizvod je **Meine Fahrtenbuch**, ciljano 2,99 € mjesečno.

Besplatno:

- igranje;
- današnje i jučerašnje osobno detaljno putovanje;
- javne dnevne stranice i stranice stanica;
- broj odigranih dana i osnovni pokazatelji;
- prijava i sinkronizacija računa, bez otključavanja stare detaljne arhive.

Pretplata:

- sva starija službena osobna putovanja;
- detaljni odgovori, karte, polja, vozila i završne stanice;
- osobni Reisebericht i napredne usporedbe;
- povijest smiješnih odgovora, primljenih glasova i dnevnih pobjeda;
- sinkronizacija dostupnih podataka na svim uređajima.

Podaci se čuvaju i dok korisnik nije pretplaćen, tako da se arhiva retroaktivno otključava nakon kupnje. Ne smije se prikazati sadržaj zaključanog putovanja kroz API, HTML, cache ili analitiku.

## 9. Redoslijed isporuke

| Faza | Rezultat |
|---|---|
| 01 | Generator, tipovi i sučelje rade s tri stanice i dva cilja. |
| 02 | Postoji identitet i baza atomski priznaje samo prvu službenu vožnju. |
| 03 | Nepoznati odgovori prolaze moderaciju, preračun i live osvježavanje. |
| 04 | Reisen, javni jučerašnji dan, privatna jučerašnja stranica i glasanje rade. |
| 05 | Objavljene su kvalitetne trajne stranice stanica. |
| 06 | Meine Fahrtenbuch i prava pristupa rade, zatim se uvodi naplata. |
| 07 | SEO, privatnost, sigurnost, moderacijska operativa i mjerenje su spremni. |
| 08 | Migracija, regresija, opterećenje i postupno lansiranje završeni su. |

## 10. Globalna definicija završetka

Koncept je dovršen tek kada vrijedi sve sljedeće:

- svaki objavljeni dan ima točno tri valjane stanice i tri valjana para;
- samo prva službena vožnja utječe na trajne podatke;
- prijavljeni korisnik dobiva isti službeni zapis na svim uređajima;
- prihvaćeni odgovor reproducibilno preračuna putovanje i agregate;
- javna stranica jučerašnjeg dana nastaje bez ručnog uređivanja;
- glasanje koristi samo sigurne, moderirane kandidate iz službenih prvih vožnji (najčešće krivi odgovori; jedan glas po danu, smije se glasati i za sebe – odluke 17. 11. 2026);
- danas i jučer dostupni su besplatno, stariji osobni detalji samo uz pravo pristupa;
- javni podaci ne otkrivaju identitet ni sirovi privatni odgovor;
- ponovljene igre ne ostavljaju trajni zapis;
- stari URL-ovi i testni dani imaju plan migracije ili preusmjeravanja;
- postoje nadzor, sigurnosne kopije, postupak povratka i dokumentiran rad moderatora.
