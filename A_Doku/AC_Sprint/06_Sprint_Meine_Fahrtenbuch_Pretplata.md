# Sprint 06 — Meine Fahrtenbuch i pretplata

## Cilj

Uvesti jasnu osobnu arhivu službenih putovanja i prava pristupa, a zatim mjesečnu pretplatu ciljane cijene 2,99 €. Pretplata prodaje trajnu vrijednost osobne povijesti, ne dodatne pokušaje igranja.

## Besplatna vrijednost

Svaki igrač može:

- igrati današnji dan;
- detaljno vidjeti današnju i jučerašnju službenu vožnju;
- vidjeti javne stranice svih dana i stanica;
- vidjeti koliko je dana igrao;
- dobiti osnovni niz/streak i nekoliko sigurnih sažetaka;
- prijaviti se radi sinkronizacije identiteta, bez obveze kupnje.

Igrač bez pretplate mora razumjeti da se stariji podaci čuvaju. Ne pokazivati lažnu prazninu, nego zaključane kartice s datumom, relacijom ili vrlo ograničenim teaserom koji ne otkriva plaćeni detalj.

## Premium vrijednost

Aktivna pretplata otključava sve starije službene osobne vožnje:

- potpunu kronološku arhivu;
- karte i putanje;
- sve vlastite odgovore i njihove statuse;
- Hinfahrt/Rückfahrt detalje;
- osvojena polja, stanice, vozila i završne rezultate;
- osobni Reisebericht;
- napredne usporedbe s javnim agregatima;
- povijest uvrštenih smiješnih odgovora;
- ukupan broj dobivenih glasova i dnevnih pobjeda;
- sinkronizirani pregled na svim prijavljenim uređajima.

Ako pretplata istekne, podaci se ne brišu. Ponovno se zaključavaju stariji detalji i ponovno otključavaju obnovom pretplate.

## Vremensko pravilo pristupa

Pravo se računa prema službenom datumu igre i vremenskoj zoni proizvoda:

- datum danas: besplatno;
- datum jučer: besplatno;
- datum prije jučer: zahtijeva aktivno pravo `fahrtenbuch_archive`.

Ovo pravilo mora biti na serveru i u bazi/API-ju, ne samo skrivanjem komponente. Posebno testirati prijelaz preko ponoći, promjenu ljetnog vremena i korisnika u drugoj vremenskoj zoni.

## Prijava i više uređaja

Prijava sama po sebi daje sinkronizaciju službene povijesti, ali ne otključava starije detalje bez pretplate. To treba jasno komunicirati:

- račun = isti identitet i sigurniji pristup na više uređaja;
- pretplata = pristup detaljnoj starijoj arhivi.

Pri povezivanju anonimnog uređaja s računom konflikt istog dana rješava pravilo prve završene službene vožnje. Ne stvarati dvije službene vožnje pod jednim datumom.

## Entitlements umjesto provjere samo naplate

Uvesti tablicu/prikaz prava pristupa:

- `user_id`;
- `entitlement_key` (`fahrtenbuch_archive`);
- status `active/grace/past_due/expired/refunded`;
- početak i kraj prava;
- izvor (pretplata, promotivno, podrška);
- vanjski ID kupca/pretplate pohranjen samo gdje je nužno;
- vrijeme zadnje potvrde webhooka.

Aplikacija pita postoji li pravo, a ne poznaje detalje pružatelja naplate na svakom ekranu. Webhook mora biti potpisan, idempotentan i sposoban obraditi događaje izvan redoslijeda.

## UX Fahrtenbucha

### Pregled

- grupiranje po mjesecu;
- broj odigranih dana;
- mini karta osvojenih stanica/polja;
- filtri po polazištu, cilju, rezultatu i Hinfahrt/Rückfahrt;
- jasno označeni zaključani dani;
- posljednja dva dana uvijek otvorena.

### Prodajna poruka

Nakon rezultata: `Deine heutige Fahrt wird gespeichert. Morgen bleibt sie kostenlos sichtbar; danach gehört sie zu deinem Fahrtenbuch.`

Poziv na pretplatu pokazuje stvarnu osobnu vrijednost: broj spremljenih dana, stanica i ruta koje čekaju otključavanje. Ne koristiti lažnu hitnost.

### Kupnja i upravljanje

- potvrda cijene, obračunskog razdoblja i automatske obnove;
- jednostavan pristup upravljanju/otkazivanju;
- obnova prava nakon uspješne uplate;
- jasno stanje `Zahlung wird geprüft`, `Aktiv`, `Gekündigt zum ...`, `Abgelaufen`;
- račun/PDV i pravila povrata uskladiti s odabranim pružateljem i pravnim savjetom prije produkcije.

## API i zaštita od curenja

- Zaključana putovanja ne vraćati u potpunosti pa skrivati CSS-om.
- Privatne odgovore ne stavljati u javni HTML, prefetch, analytics payload ili cache.
- Cache ključ privatnog odgovora mora uključivati korisnika i pravo, ili privatne odgovore uopće ne dijeliti kroz zajednički cache.
- Izvoz osobnih podataka mora poštovati ista vlasnička pravila, ali korisnik prema zakonskom zahtjevu dobiva vlastite podatke neovisno o pretplati.

## Analitika bez tamnih obrazaca

Mjeriti:

- koliko korisnika se vraća vidjeti jučer;
- koliko korisnika otvara zaključanu arhivu;
- prijava nakon anonimnog igranja;
- početak i dovršetak kupnje;
- aktivacija, otkazivanje, obnova i neuspjela uplata;
- korištenje Fahrtenbucha nakon kupnje.

Ne slati sirove odgovore ni preciznu osobnu povijest vanjskim analitičkim alatima.

## Testovi

- Danas i jučer otvoreni su bez pretplate; dan -2 zaključan.
- Nakon ponoći jučerašnji dan ostaje otvoren, prethodni se zaključava.
- Aktivno pravo otključava cijelu stariju arhivu na drugom uređaju.
- Istek ponovno zaključava prikaz bez brisanja.
- Webhook ponovljen dvaput ne produljuje ili duplicira pravo.
- Događaji webhooka izvan redoslijeda daju ispravan konačni status.
- Korisnik A ne može dohvatiti putovanje korisnika B promjenom ID-a.
- Zaključani detalji nisu prisutni u HTML-u ili mrežnom odgovoru.
- Povrat/refund i grace period imaju definirano ponašanje.
- Legacy sažetak jasno je označen i ne obećava detalje koji nikada nisu spremljeni.

## Kriteriji prihvaćanja

- Cijena i uvjeti prikazani su prije kupnje.
- Server provodi prava pristupa.
- Arhiva se sinkronizira na svim uređajima istog računa.
- Besplatni prozor danas+jučer radi bez obzira na pretplatu.
- Javni globalni dani nikad nisu zaključani Fahrtenbuch pretplatom.
- Otkazivanje ne briše podatke i ne otežava pristup upravljanju pretplatom.

## Napomena o redoslijedu

Najprije izgraditi Fahrtenbuch s lažnim/testnim pravom, potvrditi UX i zaštitu podataka, pa tek onda spojiti stvarnu naplatu. Izbor pružatelja plaćanja i pravni tekstovi zahtijevaju posebnu poslovnu odluku prije produkcije.
