# Sprint 06 — Meine Fahrtenbuch i pretplata

> **Status 20. 11. 2026:** 06a ✅ ugrađeno (Fahrtenbuch i prava pristupa, bez naplate) – čeka migraciju, deploy i test (dolje).
> 06b ✅ (Paddle sandbox, proba 14 dana, Regio prema pretplati, otkaz jednim klikom) – testirano 20. 11. 2026.

> **Procjena troškova i zarade (19. 11. 2026):** projektni dokument `claude/wieweit-kosten-erloese.md` – ~50–100 €/mj pri 10.000 igrača dnevno; od 2,99 € ostaje ~2,20 € (PDV, Paddle); realna konverzija 2–5 % (Kresimir). Odluke o cijeni odmorne glave.

> **Odluka Kresimira 19. 11. 2026 (iz Sprinta 04):** pretplata uz starije osobne vožnje uključuje i **sve priznate odgovore na bilo koje pitanje iz povijesti**; javno se objavljuje samo 5 najčešćih po pitanju.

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

## Ideje za razmatranje (Kresimir, 19. 11. 2026, nije odlučeno)

### Bundesland-lige
- **Prijedlog:** uz glavnu ligu (8 + 8 pitanja) svaki od 16 Bundesländera ima svoju dnevnu ligu s 5 + 5 pitanja vezanih uz taj Land. Lige su samo uz pretplatu; dvije najmanje su besplatne za sve.
- **Napomene Claudea:**
  - **Broj pitanja:** Berlin je jedan od 16, pa je to 160 pitanja dnevno, oko 58 000 godišnje. To je otprilike 10 puta više od glavne igre. Cilj „pitanja se ne ponavljaju“ za lige nije realan bez novog izvora.
    - Mogući izvori: `routenfragen` po mjestu, Katalog filtriran po Landu, ili rjeđi ritam (npr. tjedno, ili 3 + 3).
  - **„Najmanje“ treba definirati:**
    - po stanovnicima: Bremen i Saarland;
    - po površini: Bremen i Hamburg.
    - Alternativa: besplatan matični Land (Fahrgast → Ort) ili jedan besplatni Land koji se mijenja svaki tjedan.
  - **Malo igrača:** pragovi za statistiku (min. 20 igrača dnevno) u malim ligama samo s pretplatnicima mogu ostati neispunjeni.
  - **AT/CH:** kasnije bi bilo prirodno dodati 9 austrijskih Bundesländera i švicarske kantone.

### Regionalne lige – razrada (Kresimir, 19. 11. 2026) – **zamijenjeno: 5 regija, vidi `10_Regio.md`**
- **Umjesto 16 Bundesland-liga:** oko 10 regionalnih liga s po oko 8 milijuna stanovnika.
- **Pristup:** svatko može igrati svaku ligu. Pitanja su djelomično regionalna, s općim pitanjima pomiješanima.
- **Cilj:** vrijednost zbog koje se uzima pretplata, s velikom razlikom između besplatnog i plaćenog.
- **Nacrt podjele Claudea** (stanovnici okvirno, u milijunima; za razgovor):

  | Liga | Područje | ≈ mil. |
  |---|---|---|
  | Nord | Schleswig-Holstein, Hamburg, Mecklenburg-Vorpommern | 6,5 |
  | Niedersachsen-Bremen | Niedersachsen, Bremen | 8,8 |
  | Berlin-Brandenburg | Berlin, Brandenburg | 6,5 |
  | Mitteldeutschland | Sachsen, Sachsen-Anhalt, Thüringen | 8,4 |
  | Westfalen-Ruhr | NRW (istok i Ruhr) | ≈ 9 |
  | Rheinland | NRW (zapad) | ≈ 9 |
  | Hessen | Hessen | 6,4 |
  | Südwest | Rheinland-Pfalz, Saarland | 5,2 |
  | Baden-Württemberg | Baden-Württemberg | 11,3 |
  | Bayern | Bayern (možda Altbayern / Franken-Schwaben = 11 liga) | 13,4 |

- **Posljedice za igru:**
  - **Rute:** manji Tagesdreieck unutar regije (stanice bliže od današnjih 450 km). Bodovanje ne treba mijenjati, jer je u postotku trase.
  - **Sadržaj:** 10 liga × 10 pitanja = 100 pitanja dnevno. Opća pitanja iz Kataloga (ne ista kao glavna liga tog dana) smanjuju potrebu za regionalnima, npr. 3 regionalna + 2 opća po smjeru. Regionalna pitanja mogu doći iz `routenfragen` i Kataloga filtriranog po regiji.
  - **Konverzija:** da ljudi vide vrijednost, korisno je dati probu, npr. jednu besplatnu ligu tjedno ili prvih 7 dana sve lige.

- **Dopuna Kresimira (19. 11. 2026):** svaka liga ima svoje (manje) kolodvore i svoju kartu. Lige su potpuno nezavisne igre, ali u istom paketu.
  - **Posljedica (Claude):** „liga“ postaje dimenzija svega:
    - kolodvori i mreža, karta i polja;
    - plan dana, vožnje, odgovori i rijetkost;
    - histogram i Reisen-stranice; Fahrtenbuch po ligi;
    - URL-ovi, npr. `/de/<liga>/reisen/…`.
  - **Prijedlog:** stupac/polje `liga` (zasad samo `de`) uvesti **prije lansiranja**, dok je baza mala; kasnije je migracija puno skuplja. Kandidat za Sprint 08 (Posao prije objave).

- **Naziv: „Regio“** (odluka Kresimira, 19. 11. 2026). Paket „Wie weit? Regio“, igre „Regio Nord“, „Regio Bayern“ …; glavna igra ostaje „Wie weit?“. Prije objave kratko provjeriti „Regio“ uz „DB Regio“ (žig).

### Odobravanje novih odgovora s Claude Haiku (API)
- **Cijena:** Haiku 5.5 košta 0,10 $ / 0,50 $ na milijun ulaznih / izlaznih tokena (prompt do 100 000 tokena); s Batch API-jem upola manje.
- **Procjena za 10 000 igrača dnevno:**
  - oko 30 pitanja dnevno × oko 300 različitih nepriznatih unosa;
  - jedan zahtjev po pitanju (pravila, granice i priznati odgovori oko 1500 tokena, plus unosi);
  - ukupno oko 0,25 M ulaznih i 0,2 M izlaznih tokena dnevno, to jest oko 0,10 $ dnevno, odnosno 3–4 $ mjesečno (Batch: oko 2 $).
  - I deset puta više je zanemarivo prema ostalim troškovima.
- **Prijedlog postupka:**
  - Haiku predlaže u postojećem formatu `ID|art|Antwort|sicher|Grund`.
  - Očite pravopisne varijante sa „sicher“ mogle bi se priznati automatski; sve ostalo ide Kresimiru u admin.
  - Ključ ostaje samo u Supabase secretu (Edge Function/cron), nikad u pregledniku.
  - Šalju se samo unosi, bez osobnih podataka; to se navodi u Datenschutz.


---

## 06a – Fahrtenbuch i prava pristupa (ugrađeno 20. 11. 2026)

### Odluke Kresimira (20. 11. 2026)
- **Glavna igra samo Hinfahrt, 8 pitanja** (kao Regio lige sa 6) – `content/regeln.yaml` `rueckfahrt: false`; plan više ne
  planira Rückfahrt, build daje `rueck: []`, igra i server je ne nude (isti prekidač kao Regio u 10b).
- Fahrtenbuch najprije **bez naplate** (06a); naplata kao 06b. Pravo za test se upisuje ručno.

### Što je ugrađeno
- **Baza** (`supabase/migrations/Done/20261120200000_sprint06a_fahrtenbuch.sql`, idempotentno, lokalno provjereno):
  - tablica `entitlements` (pravo `fahrtenbuch_archive`, status active/grace/past_due/expired/refunded, razdoblje, izvor
    abo/promo/support/test, polja za 06b); igrač čita samo svoja prava
  - `hat_recht(user, key)`, `archiv_offen(user, datum)` (danas i jučer po `game_today()` = otvoreno), `mein_archiv()`
  - **RLS:** `journey_answers` i `journey_events` starijih vožnji vidljivi samo s pravom; `journeys` (pregled, bilanca) ostaje
  - `daten_export()` – DSGVO izvoz uvijek sa svim vlastitim odgovorima, događajima i pravima
  - `entitlements_merge()` – pri spajanju anonimnog uređaja s računom pravo ide s vožnjama
- **Server** (`supabase/functions/fahrt`): akcija `fahrt` za datum stariji od jučer bez prava → 403
  „Ältere Fahrten im Detail gibt es mit dem Fahrtenbuch-Abo.“; `zusammenfuehren` premješta prava. `deno check` prolazi.
- **Igra:** 👤 Fahrgast → **Fahrtenbuch** (`web/components/Fahrtenbuch.tsx`): vožnje ove igre po mjesecima; dodir otvara
  pitanja, odgovore, vozila, km i Endstation (danas/jučer ili s pravom); starije bez prava: 🔒 kartica bez detalja.
  Bilanca ostaje besplatna. Samo vožnje trenutne igre (DE ili Regio). DSGVO izvoz preko `daten_export`.

### Besplatno / zaključano (prijedlog – potvrditi)
- besplatno: datum, relacija, rezultat (%, km²), bilanca (broj vožnji, serija, Deutschland erobert …), sve za danas i jučer
- zaključano za starije dane: pitanja, vlastiti odgovori, vozila, km po pitanju, preračuni

### Testna lista 06a (Kresimir)
1. SQL Editor: pokrenuti `20261120200000_sprint06a_fahrtenbuch.sql` (smije dvaput).
2. `npm run data`, `npm run supabase:sync`, deploy funkcije `fahrt`; zatim `npm run supabase:tage -- --alle`
   (pravila glavne igre su se promijenila – bez Rückfahrta – pa dani trebaju novu verziju pravila).
3. Igra (`npm run mobil` ili deploy): Tagesdreieck pokazuje „Eine Fahrt pro Tag“; nakon Hinfahrta nema Rückfahrta ni
   odbrojavanja; Regeln/Mehr bez Rückfahrta.
4. 👤 Fahrgast → Fahrtenbuch: vožnje po mjesecima; današnja/jučerašnja se otvara s pitanjima i odgovorima.
5. Vožnja starija od jučer: 🔒, bez detalja. (Probno: u konzoli preglednika `serverFahrt("2026-11-17")` → greška 403.)
6. SQL: pravo za svog Fahrgasta (naredba na kraju migracije, `fahrgast_nr` iz igre) → osvježi Fahrgast: stare vožnje se otvaraju.
7. SQL: pravo ukinuti (`status = 'expired'`) → ponovno 🔒.
8. Fahrgast → Daten exportieren: datoteka sadrži sve odgovore (i stare) i `rechte`.
9. Testmodus (prebacivanje dana): stari testni dani sada traže pravo – za test si ga dodijeli (korak 6).

## 06b – Pretplata (Paddle) i proba – odluke Kresimira 20. 11. 2026

> Iz razgovora 20. 11. 2026; imaju prednost pred starijim prijedlozima u ovom dokumentu (npr. 2,99 € i „najmanje 30 dana“).

### Cijena i naplata
- **Wie weit? Abo: 3,99 € mjesečno ili 29,99 € godišnje**; Švicarska u CHF: 3,99 CHF / 29,99 CHF (Austrija EUR, PDV
  obračunava Paddle).
- Pružatelj **Paddle** (Merchant of Record: PDV, računi, Apple Pay / Google Pay / PayPal u checkoutu).
- **Paddle račun glasi na dabrory.games** (Gewerbe Kresimira); domena za odobrenje checkouta: wieweit.com.
  Prikazno ime i opis na izvodu: „Wie weit?“.
- **Prijava e-poštom prije kupnje** (anonimni igrač najprije poveže račun).
- **Otkazivanje jednim klikom obavezno** (Kündigungsbutton): gumb „Abo kündigen“ vodi izravno na Paddleov obrazac otkaza.
  Otkaz vrijedi do kraja plaćenog razdoblja; podaci se nikad ne brišu.

### Proba
- **14 dana besplatno, bez kartice**, jednom po računu (vodimo je sami, ne Paddle trial). Ništa se automatski ne naplaćuje.
- U probi: **samo 1 Regio liga po izboru, ali ne domaća** (domaća = Regio liga savezne zemlje iz Fahrgast → Heimat);
  uključeno i **kreiranje vlastite lige** i dvoboji (kad budu postojali).
- Prijedlog (Claude, prihvaćeno uz „ostalo je u redu“): proba počinje kad igrač izabere Regio ligu za probu (ne pri
  registraciji); bez upisane Heimat najprije je upiše; **jedan e-mail 3 dana prije kraja** i obavijest u igri – ništa više;
  kupnja usred probe: proba završava, naplata kreće odmah (igri to iskreno piše).

### Što je besplatno, a što uz pretplatu
- **Glavna igra (Bundesliga): besplatna**, detalji danas i jučer; **za starije dane samo koliko je daleko stigao** (km).
- **Regio lige: samo pretplatnici** (i proba s jednom ne-domaćom ligom).
- **Fahrtenbuch kao kalendar** (ne lista): mjesečni kalendar, svaki dan s poveznicom na detalje; besplatno vidljivo koliko
  je daleko stigao, detalji starijih dana uz pretplatu.
- DSGVO: izvoz podataka uvijek potpun i besplatan; plaća se prikaz (arhiva, statistike, povijest lige).

### Vlastite lige (zaseban sprint)
> **Promjena – odluka Kresimira 20. 11. 2026 (večer, nakon razgovora s kćeri):** lige NISU samo za pretplatnike.
> **Svaki prijavljeni član** (račun s e-poštom) smije kreirati i organizirati ligu, pozivati i igrati; ograničenje bez
> pretplate: u ligi vidi samo **danas i jučer**. **Pozvani može biti gost** (bez registracije). **Liga do 100 članova.**
> Dopuna iste večeri: **i dvoboj smije svaki registrirani član**; pretplatnici samo vide više i imaju više liga (13_…). Točke ispod o „samo pretplatnik kreira / poziva“ i
> „liga bez organizatora“ time su zamijenjene; pretplata u ligi daje cijelu povijest i statistiku.
- Liga **ne troši pitanja**: svi igraju istu dnevnu igru (zasad samo nad Bundesligom), liga je zajednička tablica.
- **Kreira samo pretplatnik** (i u probi); ulazak i igranje besplatni; besplatni članovi vide tablicu danas/jučer,
  pretplatnici cijelu povijest i statistiku.
- Gumb **„Pozovi prijatelja“ samo za pretplatnike**; bez pretplatnika u ligi nema novih članova.
- Osnivač odustane → vlasnik postaje drugi član s pretplatom, svi podaci ostaju. Nitko nema pretplatu → pri ulasku u ligu
  obavijest „Liga hat keinen Organisator – mit Abo übernehmen“ s **jednako velikim X**; liga normalno radi dalje.

### Zeitreise (ponovno igranje starih dana u ligama)
- Pretplatnik u ligi bira stari datum; boduje se prema zamrznutoj ljestvici toga dana (usporedivo s originalom);
  tko je taj dan već igrao, vidi svoj stari rezultat. Ne troši nova pitanja.
- **Javne dnevne stranice**: stranice o kolodvorima iz trokuta i **samo 3 najčešća odgovora po pitanju** – rijetki
  odgovori ostaju skriveni, pa Zeitreise ostaje fer.

### Dvoboj (u duhu QuizDuella, zaseban veći sprint)
- **Vlastita pitanja s 4 ponuđena odgovora**, generirana iz naših lista odgovora – **samo tipovi „Što pripada?“ i
  „Što ne pripada?“**, samo provjerive i nedvosmislene informacije.
- **Uz svaki od 4 odgovora jedna rečenica objašnjenja** (vodi na naše stranice); dvoboji se spremaju u Fahrtenbuch.
- Asinkrono, pitanja se troše po paru/grupi (tablica viđenih pitanja); **2–4 sudionika** (npr. prijateljice u različitim
  gradovima); **dovoljno je da je jedan pretplatnik**.
- Sadržaj polako: najprije ~100 testnih pitanja (Regio lige + naša područja), čisti se u chatu; koncept i
  infrastruktura su sada bitni.
- Otvoreno: bodovanje (samo točno/netočno ili i brzina).

### Redoslijed (odluka Kresimira 20. 11. 2026)
1. Paddle + proba 14 dana + otkaz jednim klikom (06b)
2. Regio prema pretplati
3. Pozivnice (zajednički dio za lige i dvoboje; gost bez registracije)
4. Dvoboj (100 testnih pitanja)
5. Vlastite lige
6. Zeitreise

### Što je ugrađeno (06b, 20. 11. 2026)
- **Baza** `supabase/migrations/Done/20261120220000_sprint06b_abo.sql` (idempotentno, lokalno provjereno: proba anonimno/bez
  Heimat/domaća liga/dvaput odbijena; webhook dvaput = `doppelt`, stariji = `veraltet`, otkaz → `cancel_at`, canceled →
  zaključano, kupnja završava probu; igrač ne vidi `paddle_events` ni `recht`).
- **Edge funkcija `paddle`** (webhook, provjera potpisa) i **`fahrt`**: Regio `hin` bez prava → 403; `abo_verwalten`
  (otkaz jednim klikom, plaćanje, pregled); brisanje računa s aktivnim neotkazanim Aboom → najprije otkazati; e-mail
  3 dana prije kraja probe. `deno check` prolazi, potpis provjeren testom.
- **Igra:** 👤 Fahrgast → **Abo** (`web/components/Abo.tsx`, `web/lib/abo.ts`): stanje (aktiv / Gekündigt zum /
  Zahlung wird geprüft / abgelaufen / Probe bis), „14 Tage gratis testen“ s izborom Regio lige (domaća označena 🏠 mit
  Abo), kupnja 3,99 €/29,99 € (Paddle overlay, nakon plaćanja čeka webhook), „Abo kündigen“ i „Zahlung & Rechnungen“.
  Regio igra bez prava → stranica „Regio-Ligen gibt es mit dem Abo“. **Fahrtenbuch kao kalendar** (poveznica po danu,
  stariji dani bez prava samo km). `tsc` prolazi.
- Otvoreno: pregled vožnji (`journeys`: relacija, %) za starije dane i dalje stiže u preglednik – prikazuje se samo km
  (za potpuno skrivanje trebao bi prikaz/RPC umjesto izravnog čitanja tablice).
- Prije pravog računa (live): uvjeti korištenja, Widerruf, Datenschutz (Paddle kao prodavač), Impressum (dabrory.games),
  provjera Kündigungsbuttona (§ 312k BGB) – Claude nije pravnik.

### Paddle sandbox – postavljanje (Kresimir)
1. **Sandbox je zaseban račun:** sandbox-login.paddle.com/signup (login.paddle.com/signup = pravi račun, treba verifikaciju).
   E-pošta: kontakt@wieweit.com (sandbox šalje e-poštu samo na adrese domene računa, ostalo ide na glavnu adresu).
2. **Catalog → Products → New:** „Wie weit? Abo“ – dvije cijene: 3,99 EUR mjesečno i 29,99 EUR godišnje; svakoj
   **price override za CHF** (3,99 / 29,99). **Bez trial perioda** (probu vodimo sami).
3. **Checkout → Checkout settings:** default payment link = stranica na vlastitoj domeni, ne localhost (`https://wieweit.com/`).
   Overlay checkout iz igre radi i lokalno (sandbox ne traži odobrenje domene).
4. **Developer tools → Authentication:** client-side token (`test_…`) i API ključ (dozvole: customer portal session
   write, subscriptions read, customers read).
5. **Developer tools → Notifications → New destination:** URL `https://fjbgvvpywfjjprdkdnxv.supabase.co/functions/v1/paddle`,
   događaji `subscription.created`, `.activated`, `.updated`, `.past_due`, `.paused`, `.resumed`, `.canceled`;
   kopirati secret key odredišta.
6. U terminalu (ne u chat): `npx supabase secrets set PADDLE_API_KEY=… PADDLE_WEBHOOK_SECRET=…`
   (za pravi račun kasnije i `PADDLE_UMGEBUNG=live`).
7. `web/.env.local`: `NEXT_PUBLIC_PADDLE_CLIENT_TOKEN`, `NEXT_PUBLIC_PADDLE_PREIS_MONAT`, `NEXT_PUBLIC_PADDLE_PREIS_JAHR`
   (retci su već dodani, prazni).

### Testna lista 06b (Kresimir)
1. SQL Editor: `20261120220000_sprint06b_abo.sql` (nakon 06a; smije dvaput).
   Dopuna: `20261120230000_sprint06b_heimat_bahnhof.sql` – domaća liga i iz Heimatbahnhofa (mjesto ima prednost).
   Popravak: `20261120233000_sprint06b_service_rechte.sql` – Edge funkcije smiju čitati tablicu prava (abo_verwalten, cron).
2. Deploy: `npx supabase functions deploy paddle` i `npx supabase functions deploy fahrt`.
3. Igra (`npm run mobil`), anonimno: Fahrgast → Abo: „Für Probe und Abo brauchst du ein Konto …“, bez gumba.
4. Prijava e-poštom → „14 Tage gratis testen“: bez Heimat poruka; Heimat npr. Göppingen (BW) → popis: Südwest
   „🏠 mit Abo“, ostale lige gumbi; odaberi Nord → „Probe bis …“; Fahrtenbuch: stariji dani otvoreni.
5. Regio Nord (`npm run regio -- nord mobil`) igra se; Regio Ost → stranica „Regio-Ligen gibt es mit dem Abo“.
6. Gumb za probu više se ne pojavljuje („schon genutzt“ u bazi).
7. Monatsabo → Paddle prozor → testna kartica 4242 4242 4242 4242 → za nekoliko sekundi „✅ Abo aktiv · Monatsabo“;
   SQL `select event_type, ergebnis from paddle_events order by received_at desc;` → `ok`; sve Regio lige otvorene.
8. „Abo kündigen“ → izravno Paddleov obrazac otkaza → potvrdi → u igri „Gekündigt zum …“, sve i dalje otvoreno.
9. „Zahlung & Rechnungen“ → Paddle portal.
10. Drugi račun: Jahresabo; u Paddle checkoutu zemlja Švicarska → cijena u CHF.
11. Konto löschen s aktivnim neotkazanim Aboom → poruka „Bitte kündige es zuerst …“.
12. Webhook bez potpisa: `curl -X POST https://fjbgvvpywfjjprdkdnxv.supabase.co/functions/v1/paddle -d '{}'` → 401.
13. Podsjetnik: SQL (kraj migracije) kraj probe za 2,5 dana → sljedeći cron između 9 i 19 h → jedan e-mail; idući sat ništa.
14. Fahrtenbuch kalendar: ‹ › mjeseci, km u danu, današnji dan obrubljen, dodir otvara dan; stariji dan bez prava:
    samo km + 🔒; poveznica `?ansicht=fahrgast&fahrt=2026-11-18` otvara taj dan izravno.

### Test 20. 11. 2026 (Kresimir)
- ✅ proba (Heimat Ulm → Südwest domaća, proba Regio Bayern), kupnja Monatsabo u sandboxu, webhook created/activated `ok`,
  `abo active monat`, proba `expired`, transakcija i e-mail potvrda.
- ❌→🔧 „Zahlung & Rechnungen“: permission denied for table entitlements → popravak `20261120233000_sprint06b_service_rechte.sql`.
- ✅ nakon popravka: „Zahlung & Rechnungen“ otvara Paddle portal; „Abo kündigen“ → obrazac otkaza → webhook `ok`, u igri
  „Gekündigt zum 20. Dezember 2026“, `cancel_at` popunjen, status `active` do kraja razdoblja. Paddle portal nudi i
  „Vertrag widerrufen“ (Widerruf preko Paddlea). **06b zatvoren u sandboxu.**
- Za live: prikazno ime / opis na izvodu („PADDLE.NET* KRESIMIRG“ → Wie weit?), domena wieweit.com na odobrenje,
  pravne stranice; brisanje računa s aktivnim Aboom testirati testnim računom.
