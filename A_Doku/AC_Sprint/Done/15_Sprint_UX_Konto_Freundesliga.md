# 15 — Sprint UX: račun, početni zaslon, Fahrgast, „Freundesliga“

> **Tko izvodi:** Claude (Opus) u novoj sesiji. Dokument je pisan da se može izvesti bez prethodnog razgovora.
> **Izvor:** UX pregled 20. 11. 2026 (`14_UX_pregled.md`) i odluke Kresimira iste večeri.
> **Stanje:** ✅ ugrađeno 20. 11. 2026 (Claude Opus) – vidi odjeljak 8. **Kresimir testirao 22. 11. 2026: sve radi.**

## 0. Prije početka (obavezno pročitati)

1. `B_App/CLAUDE.md` – pravila projekta.
2. `A_Doku/AC_Sprint/12_Jedna_aplikacija_lige.md` – jedna igra za sve lige, struktura `web/components/spiel/`.
3. `A_Doku/AC_Sprint/13_Pozivnice_i_lige.md` – privatne lige i pozivnice.
4. `A_Doku/AC_Sprint/06_Sprint_Meine_Fahrtenbuch_Pretplata.md`, odjeljak 06b – Abo, proba, cijene.

**Pravila rada (vrijede uvijek):**
- Komunikacija s Kresimirom na hrvatskom; tekstovi u igri na njemačkom („du“).
- Git radi samo Kresimir – nikakve git naredbe, ni `git status`.
- Deploy (Supabase, Cloudflare), SQL Editor i `npm install` radi Kresimir.
- Bez testiranja (build, preglednik) osim ako Kresimir izričito dopusti; `tsc`, `deno check` i generatori su dopušteni.
  **Za ovaj sprint na početku pitati dozvolu** za build i snimke zaslona u vlastitom okruženju – UX se ne može
  provjeriti samo s `tsc`. Pomoćni skript: `B_App/tools/ux_pregled.py` (lažni server, upute u zaglavlju).
- Ništa se ne briše; staro ide u `_tmp`. Prije prepisivanja datoteke provjeriti da je na disku nepromijenjena.
- Tajne nikad u chat ni u git. `web/.env.local` ne dirati.
- Odluke se donose s Kresimirom i upisuju kao „odluka Kresimira, datum“. Gdje ovdje piše **prijedlog Claude**,
  to nije odluka: izvesti kako piše, ali u završnom izvještaju navesti da je to prijedlog.
- Sprint 12: podatke lige (`D`, `ST`, `FM`, `KARTE`, `SPIEL_ID`, `REGIO`, `SPEICHER_PREFIX`) čitati samo pri
  iscrtavanju ili u funkciji – nikad u konstanti na razini modula.
- Na kraju: `tsc` mora proći; u ovaj dokument dopisati „Što je ugrađeno“ i testnu listu za Kresimira; ažurirati
  `A_Doku/AC_Sprint/README.md` i po potrebi `B_App/CLAUDE.md`.

## 1. Odluke Kresimira (20. 11. 2026)

- Privatne lige zovu se **„Freundesliga“** (množina „Freundesligen“). Regio ostaje „Regio-Liga“, glavna igra „Bundesliga“.
- Stranice **Reisen, Bahnhof i dnevne stranice (Worker) nisu gotove** – nisu dio ovog sprinta i ne pregledavaju se.
- Sve nalaze iz UX pregleda treba izvesti (ovaj dokument).

## 2. Opseg

**U sprintu:** A račun · B Fahrgast · C početni zaslon · D naziv Freundesliga · E Mehr · F zaključana Regio stranica ·
G gumbi i dodirne površine.

**Nije u sprintu:** Worker stranice (Reisen, Bahnhof, dani); pravni tekstovi (Impressum, Datenschutz – Sprint 07);
isključivanje Testmodusa (prije objave, Sprint 08); dvoboj; promjene baze osim tekstova poruka u migraciji 13 (D4).

## 3. Polazno stanje (izmjereno 20. 11. 2026)

- Fahrgast (`web/components/Fahrgast.tsx`, `FahrgastAnsicht`), redoslijed odjeljaka (`h3`):
  Dein Name im Spiel · Heimat · Abo · Deine Bilanz · Fahrtenbuch · Hilfe · **Konto** · Deine Daten.
- Visina stranice Fahrgast na mobitelu (380 px): **2609 px**; naslov „Konto“ na **y = 1969 px** (anonimno), 2098 px
  (prijavljen). Računalo (1280 px): 2116 / 2226 px. Zaslon mobitela ≈ 800 px → prijava je 2,5 zaslona niže.
- Prijava/odjava: `web/components/Konto.tsx` → `KontoBox` (obrazac e-pošta → kod; prijavljen: „Angemeldet als …“ +
  „Abmelden“), `KontoKnopf` (ikona 👤 u zaglavlju: siva = anonimno, zelena kvačica = prijavljen), `KontoHinweis`
  (poruka nakon osvježavanja, `hinweisMerken`). Server: `web/lib/server.ts` (`codeSenden`, `codeBestaetigen`, `abmelden`).
- Prikazi se otvaraju događajem `ANSICHT_EVENT` (`"wieweit:ansicht"`, `detail` = `Ansicht`), sluša ga
  `web/components/Spiel.tsx` (`SpielAnsicht`). URL: `?ansicht=karte|mehr|fahrgast|regeln|ligen`.
- Zaglavlje na 360 px: marka 112 px + desni dio 127 px od 328 px (ostaje ≈ 89 px). Na ≤ 480 px skriven je gumb teme,
  na ≤ 420 px „Tag N“ (globals.css, kraj datoteke).
- Početni zaslon (`web/components/spiel/Partie.tsx`, `phase === "start"`): redoslijed u DOM-u
  `section.fahrkarte.dreieck-wahl` → `div.karte-rahmen` → `section.karte-text` (u njoj `Legende`, poruke i gumb
  `button.knopf.haupt.gross` „Abfahrt in …“). Na ≥ 900 px karta je lijevo (globals.css, blokovi `@media (min-width: 900px)`).

## 4. Zadaci

### A. Račun – prijava i odjava moraju biti vidljive

**A1. Kartica „Konto“ na vrh Fahrgasta**
- Problem: prijava je na dnu duge stranice; igrač je ne nalazi (Kresimir: „nemamo log-in ni Abmelden?“).
- Datoteke: `Fahrgast.tsx` (redoslijed), `Konto.tsx` (`KontoBox`).
- Izvesti: `Konto` je **prvi odjeljak** Fahrgasta (vidi B1 za cijeli redoslijed).
  - Anonimno – naslov `h3` **„Anmelden“**, tekst:
    „Mit deiner E-Mail meldest du dich an oder legst ein Konto an – wir schicken dir einen Code. Kein Passwort,
    kein Newsletter. Ohne Anmeldung spielst du als Gast auf diesem Gerät.“
    Polje e-pošte + gumb **„Code senden“** (ostaje); iznad polja vidljiva oznaka `<label>` „E-Mail“.
  - Prijavljen – naslov **„Konto“**, „Angemeldet als **e-pošta**“, gumb „Abmelden“ (A4).
- Kriterij: na 380×800 px, anonimno, polje za e-poštu i gumb „Code senden“ vidljivi su bez pomicanja nakon otvaranja 👤.

**A2. Skok na odjeljak (sidra)**
- Problem: tekstovi kažu „unten bei Konto“ / „Zum Abo“, a ne vode tamo.
- Izvesti: svaki odjeljak Fahrgasta dobiva `id`: `fg-konto`, `fg-abo`, `fg-fahrtenbuch`, `fg-bilanz`, `fg-name`,
  `fg-heimat`, `fg-daten`. U `Konto.tsx` nova funkcija `fahrgastOeffnen(bereich?)` koja otvori prikaz Fahrgast
  (`ANSICHT_EVENT`) i pomakne stranicu na odjeljak – i kad je Fahrgast već otvoren, i kad se sadržaj tek učitava
  (odjeljci se iscrtavaju nakon `profilLaden`/`kontoLaden`; pomak tek kad element postoji). URL
  `?ansicht=fahrgast&bereich=abo` radi isto. Poštovati `prefers-reduced-motion` (bez glatkog pomicanja).
- Mjesta poziva:
  - `Abo.tsx` (`AboTeil`, anonimno): „Für Probe und Abo brauchst du ein Konto mit E-Mail – unten bei ‚Konto‘.“ →
    „Für Probe und Abo brauchst du ein Konto mit E-Mail.“ + gumb-poveznica **„Jetzt anmelden“** → `konto`.
  - `Abo.tsx` (`ProbeWahl`, bez Heimat): „Trage zuerst oben deine Heimat ein …“ → poveznica **„Heimat eintragen“** → `heimat`.
  - `Abo.tsx` (`RegioSperre`): vidi F.
  - `Ligen.tsx` (`LigenListe`, gost): „zu Fahrgast → Konto“ → **„Jetzt anmelden“** → `konto`.
  - `Fahrtenbuch.tsx`: „… gibt es mit dem Abo“ (uvodni tekst i 🔒 kartica dana) → poveznica **„Zum Abo“** → `abo`.
  - `supabase/functions/fahrt/index.ts` (`probeErinnern`, e-poruka): poveznica `…/?ansicht=fahrgast` →
    `…/?ansicht=fahrgast&bereich=abo` (treba deploy – navesti u testnoj listi; `deno check` mora proći).
- Kriterij: svaki od tih klikova završava s traženim odjeljkom na vrhu vidljivog dijela zaslona (mobitel i računalo).

**A3. Ikona računa u zaglavlju**
- Problem: 👤 bez natpisa; stanje (siva / zelena kvačica) nije razumljivo.
- Datoteke: `Konto.tsx` (`KontoKnopf`), `app/globals.css` (`.konto-knopf`).
- Izvesti: anonimno i širina ≥ 481 px → gumb s tekstom **„Anmelden“** uz ikonu (pilula kao `.liga-knopf`);
  na ≤ 480 px samo ikona (nema mjesta – vidi mjere u 3.), ali `aria-label="Anmelden"`. Klik: anonimno →
  `fahrgastOeffnen("konto")`; prijavljen → Fahrgast (vrh), `aria-label="Konto: e-pošta"`.
- Kriterij: zaglavlje se ne lomi u dva reda na 360, 380, 414, 768, 900, 1280 px, ni u igri (`SpielKopf`) ni u
  ostalim prikazima (`Kopf`); u Regio ligi s najduljim nazivom („Südwest“) isto.

**A4. Odjava s porukom i čistim stanjem**
- Problem: „Abmelden“ tiho osvježi stranicu; igrač postaje novi gost bez objašnjenja.
- Izvesti: ispod gumba tekst „Nach dem Abmelden spielst du auf diesem Gerät als Gast weiter. Deine Fahrten
  bleiben in deinem Konto gespeichert.“ Prije osvježavanja `hinweisMerken("Abgemeldet ✓ Du spielst auf diesem Gerät
  jetzt als Gast. Deine Fahrten bleiben in deinem Konto gespeichert – melde dich wieder an, um sie zu sehen.")`.
- **Provjeriti (nije provjereno u pregledu):** nakon odjave u pregledniku ostaju spremljeni dani računa
  (`wieweit:<liga>:v3:tag:N`, `wieweit:<liga>:ergebnisse`, `wieweit:<liga>:nachberechnet:*`), pa gost može vidjeti
  današnji dan kao „offiziell“ iako ga na serveru nema. **Prijedlog Claude:** pri odjavi obrisati te ključeve za sve
  lige (ne `wieweit:theme`), kao što `DatenTeil.loeschen` radi za sve ključeve `wieweit*`. Ako provjera pokaže da
  problem ne postoji, ne dirati i to zapisati.
- Kriterij: nakon odjave vidljiva poruka (OK je zatvara); Heute pokazuje početni zaslon dana, ne tuđu Tagesbilanz.

**A5. Kratka kartica na Tagesbilanzu**
- `KontoBox kompakt` (poziva `spiel/Tagesbilanz.tsx`): gumb „Fahrten sichern“ → **„Anmelden“**; tekst
  „📱 Deine Fahrten auf allen Geräten – mit E-Mail anmelden, ohne Passwort.“

### B. Fahrgast – redoslijed i sitnice

**B1. Redoslijed odjeljaka** (prijedlog Claude): Konto/Anmelden · Abo · Fahrtenbuch · Deine Bilanz ·
Dein Name im Spiel · Heimat · Deine Daten · Hilfe. Lokalni način (`!SERVER_AKTIV`) ostaje kakav je.

**B2. Brzi skokovi** (prijedlog Claude): ispod naslova „Fahrgast“ red poveznica-pilula
„Konto · Abo · Fahrtenbuch · Bilanz · Profil · Daten“ (koriste sidra iz A2; na mobitelu vodoravno pomicanje, bez
lomljenja u tri reda).

**B3. Tekst uz ime** (`NameTeil`): „So sehen dich später andere Fahrgäste (Reisen, Stammtisch).“ →
„So sehen dich andere in deinen Freundesligen.“ („Stammtisch“ ne postoji.)

**B4. Kalendar Fahrtenbucha** (`Fahrtenbuch.tsx`, `.fb-kal*` u globals.css)
- Broj u danu nema jedinicu → u uvodnom tekstu dodati „Die Zahl im Tag sind deine Kilometer.“
- Strelice ‹ › (`.fb-kal-kopf .knopf.klein`) premale → najmanje 44×44 px.
- Računalo: ćelije ≈ 100 px (kalendar ≈ 500 px visine) → `.fb-kal`, `.fb-kal-kopf` i `.fb-tag` najviše ≈ 420 px širine.
- Kriterij: kalendar na 1280 px nije viši od ≈ 330 px; na 360 px svih 7 stupaca stane bez vodoravnog pomicanja.

### C. Početni zaslon (Heute)

**C1. Gumb „Abfahrt“ vidljiv na mobitelu**
- Problem: gumb je ispod karte, ispod ruba zaslona; nakon izbora cilja glavna radnja nije vidljiva.
- Izvesti (prijedlog Claude): na < 900 px gumb (i poruke `speicher-hinweis` koje idu uz njega) odmah ispod kartice
  Tagesdreieck, **prije karte**; karta, upute za nove igrače, `Legende` i `TestTag` ispod. Na ≥ 900 px raspored ostaje
  (karta lijevo, desno kartica → gumb → ostalo). Paziti na postojeća pravila `.seite > .karte-rahmen` (≥ 900 px).
- Kriterij: na 360×640 i 380×800 px, nakon izbora polazišta i cilja, cijeli gumb je vidljiv bez pomicanja; prije
  izbora vidi se onemogućen s natpisom „Wähle deinen Startbahnhof“ / „Wähle dein Ziel“.

**C2. Lomljenje imena kolodvora** (`.dw-bhf`, globals.css ≈ redak 404)
- Problem: „Neubrand-enburg“, „Berchtesg-aden“, „Rüdeshei-m am Rhein“, „Heidenhei-m an der Brenz“ – lom usred
  sloga, bez crtice.
- Izvesti: `hyphens: auto` (dokument ima `lang="de"`), `overflow-wrap: break-word` umjesto loma po znaku,
  `text-wrap: balance`; na ≤ 420 px po potrebi manji font. Bez skraćivanja imena.
- Provjeriti na imenima: Neubrandenburg, Berchtesgaden, Rüdesheim am Rhein, Heidenheim an der Brenz,
  Garmisch-Partenkirchen, Clausthal-Zellerfeld, Villingen-Schwenningen (ako postoji u mreži).
- Kriterij: na 360 px nijedno ime nije prelomljeno bez crtice niti izlazi iz gumba; tri gumba ostaju iste visine.

### D. Naziv „Freundesliga“ (odluka Kresimira 20. 11. 2026)

Pravilo: **Bundesliga** = glavna igra · **Regio-Liga** = regionalna igra (izbornik gore) · **Freundesliga** =
privatna liga s pozivnicom. U kodu, bazi i URL-u imena ostaju (`ligen`, `liga_*`, `?ansicht=ligen`, `?einladung=`).

**D1. Navigacija** (`Navi.tsx`): `ligen: { emoji: "👥", name: "Ligen" }` → naziv **„Freunde“** (prijedlog Claude:
„Freundesligen“ je predugo za 5 stavki na 360 px). Naslov stranice (`Ligen.tsx`, `Rahmen`): **„Freundesligen“**.

**D2. Tekstovi u `Ligen.tsx`** – prvi spomen i naslovi „Freundesliga“, unutar otvorene lige smije kratko „Liga“:

| Sada | Novo |
|---|---|
| Ligen gibt es nur mit Server – im lokalen Prototyp nicht. | Freundesligen gibt es nur mit Server – im lokalen Prototyp nicht. |
| Ligen kommen bald. | Freundesligen kommen bald. |
| … lädt dich in die Liga „X“ ein | … lädt dich in die Freundesliga „X“ ein |
| Du bist schon in der Liga X. | Du bist schon in der Freundesliga X. |
| Jeden Tag dieselbe Fahrt wie alle in der Bundesliga – in der Liga seht ihr … | … – in eurer Freundesliga seht ihr, wer am weitesten gekommen ist. Kostenlos, ohne Anmeldung. |
| Spiel jeden Tag mit Freunden, Familie oder Kollegen: … die Liga zeigt … | … eure Freundesliga zeigt, wer am weitesten gekommen ist. |
| Neue Liga / ➕ Liga gründen | Neue Freundesliga / ➕ Freundesliga gründen |
| Eigene Ligen gründen und Freunde einladen kannst du mit einem Konto (E-Mail) | Freundesligen gründen und Freunde einladen kannst du mit einem Konto (E-Mail) |
| N von M eigenen Ligen … Bis 100 Mitglieder pro Liga. | N von M eigenen Freundesligen … Bis 100 Mitglieder pro Liga. |
| Du bist in N von M möglichen Ligen | Du bist in N von M möglichen Freundesligen |
| ‹ Alle Ligen | ‹ Alle Freundesligen |
| Spiel mit mir „Wie weit?“ in der Liga „X“ … (poruka pozivnice) | Spiel mit mir „Wie weit?“ in der Freundesliga „X“ … |
| Ältere Tage und die ganze Liga-Geschichte gibt es mit dem Abo. | isto + poveznica „Zum Abo“ (A2) |

Ostaje: „Liga verlassen“, „Aus der Liga entfernen“, naslov „Liga“ (uprava), „Diese Liga ist leider voll.“
Usput: u kartici pozivnice ternarni izraz daje dvaput „Mitspieler“ – ispraviti („1 Mitspieler“ / „N Mitspieler“ je
isto u njemačkom, pa izraz pojednostaviti).

**D3. Ostali tekstovi**
- `Abo.tsx` (`AboTeil`, bez Aboa): „… und bald eigene Ligen mit Freunden. Die Bundesliga bleibt kostenlos.“ →
  „Mit dem Abo: alle Regio-Ligen, dein ganzes Fahrtenbuch mit allen Details, mehr Freundesligen und ihre ganze
  Geschichte. Die Bundesliga bleibt kostenlos.“
- `Ansichten.tsx` (`MehrAnsicht`): naslov „Ligen“ → **„Bundesliga und Regio-Ligen“**; ispod popisa rečenica
  „Mit Freunden spielst du in einer Freundesliga – “ + poveznica **„zu den Freundesligen“** (otvara prikaz `ligen`).
- `Ansichten.tsx` (`RegelnAnsicht`): novi kratki odjeljak **„Freundesligen“**: „Gründe eine Freundesliga und lade
  Freunde, Familie oder Kollegen mit einem Link ein. Alle fahren dieselbe Fahrt der Bundesliga – die Tabelle zeigt,
  wer am weitesten gekommen ist. Mitspielen geht ohne Anmeldung; gründen und einladen mit einem Konto.“
- `LigaWahl.tsx`: `aria-label="Liga wählen"` → „Bundesliga oder Regio-Liga wählen“.
- `AENDERUNGEN` (`Ansichten.tsx`): novi unos s datumom izvedbe: „Freundesligen: gründe eine Liga, lade Freunde mit
  einem Link ein und vergleicht jeden Tag eure Fahrt.“ Postojeći unos „Ligen: Bundesliga und die Regio-Ligen …“ ostaje.

**D4. Poruke iz baze** (`supabase/migrations/Done/20261120240000_sprint13_ligen.sql`, njemački tekstovi koje igrač vidi):
„Eigene Ligen gründen kannst du …“, „Ohne Abo kannst du N eigene Ligen gründen …“, „Du hast schon N eigene Ligen …“,
„Du bist schon in N Ligen …“, „Ohne Abo kannst du in N Ligen mitspielen …“, „Das ist keine Liga-Einladung.“,
„Ältere Tage der Liga gibt es mit dem Abo.“ → s „Freundesliga/Freundesligen“. Migracija je idempotentna: izmijeniti
tekstove u istoj datoteci (bilješka u zaglavlju: „tekstovi Freundesliga – Sprint 15“) i u testnu listu staviti
„pokrenuti migraciju 13 ponovno“. Logiku ne mijenjati.

**D5. Dokumenti:** u `13_Pozivnice_i_lige.md` i `B_App/CLAUDE.md` dopisati naziv; `06_…` ne mijenjati unatrag.

### E. Mehr (`Ansichten.tsx`, `MehrAnsicht`)

- **E1.** „Fahrplanänderungen“: vidljiva 3 najnovija unosa, ostali u `<details>` „Ältere Änderungen (N)“.
- **E2.** „Test (Prototyp)“ (`TestTag` + „Alle gespeicherten Fahrten löschen“) prikazati samo kad je `TESTMODUS`
  (`components/spiel/allgemein.ts`) uključen; isto za `TestTag` u `spiel/Partie.tsx`, `spiel/Tagesbilanz.tsx` i
  `Spiel.tsx` (dan bez plana). Sada je `TESTMODUS = true`, pa se zasad ništa ne mijenja – cilj je da jedan prekidač
  prije objave ukloni sve razvojne alate. `TESTMODUS` ne mijenjati.
- **E3.** Redoslijed: Fahrgast · Regeln · Bundesliga und Regio-Ligen · Darstellung · Fahrplanänderungen · (Test) ·
  Impressum. Tekst Impressuma ostaje (pravni tekstovi su Sprint 07).

### F. Zaključana Regio stranica (`Abo.tsx`, `RegioSperre`)

- Problem: gotovo prazna stranica; nema cijene, anonimnom igraču ne spominje probu; „Zum Abo“ vodi na vrh Fahrgasta.
- Izvesti: tekst „Die Regio-Ligen gibt es mit dem Abo: {ABO_PREISE.monat} im Monat oder {ABO_PREISE.jahr} im Jahr,
  jederzeit mit einem Klick kündbar. Jeden Tag 6 Fragen aus der Region, eigene Bahnhöfe und Karte.“
  (cijene iz `lib/abo.ts`, ne upisivati brojke ručno).
  - Anonimno (`!status?.angemeldet`): „Du kannst eine Regio-Liga 14 Tage gratis testen – dafür brauchst du ein Konto
    mit E-Mail.“ + glavni gumb **„Anmelden“** → `fahrgastOeffnen("konto")`.
  - Prijavljen, proba moguća: glavni gumb **„14 Tage gratis testen“** → `fahrgastOeffnen("abo")`; postojeće
    napomene (Heimat-Liga, „Deine Probe gilt für …“) ostaju.
  - Inače: **„Zum Abo“** → `fahrgastOeffnen("abo")`. Drugi gumb uvijek „Zur Bundesliga“.

### G. Gumbi i dodirne površine (`app/globals.css`)

- **G1.** Onemogućen glavni gumb (`.knopf.haupt:disabled`: blijedožuta + sivi tekst, `opacity: 0.45`) slabo se čita.
  → neutralna pozadina (`var(--flaeche-2)`), tekst `var(--leise)`, obrub `var(--linie)`, `opacity: 1`. Kriterij:
  natpis onemogućenog gumba čitljiv u svijetloj i tamnoj temi (kontrast teksta ≥ 3:1).
- **G2.** Dodirne površine ≥ 44×44 px na dodirnim zaslonima (postoji blok `@media (pointer: coarse)`, ≈ redak 320 –
  provjeriti što već pokriva): strelice kalendara (B4), `.liga-tage button`, `.lt-weg` (✕ u tablici lige),
  `.thema` (34 px: ? i 👤), `.link-knopf` u tekstu (veća visina retka ili unutarnji razmak).
- **G3.** Uz svaki onemogućen glavni gumb mora biti vidljiv razlog (Abfahrt: natpis na gumbu; kupnja: „Der Kauf wird
  gerade eingerichtet.“; „Freundesliga gründen“ kad je dosegnut broj: tekst ispod već postoji – provjeriti).

## 5. Što se ne smije pokvariti

- Tijek prijave: anonimni → e-pošta → kod (`verbinden`), postojeći račun → kod → spajanje (`anmelden`,
  `zusammenfuehren`, `KontoHinweis`).
- Abo: stanja u `AboTeil`, kupnja preko Paddlea, „Abo kündigen“, proba (testirano 20. 11. – ne mijenjati logiku).
- Promjena lige (`LIGA_EVENT`, `key = liga`), Regio zaključavanje, pozivnica `?einladung=KOD`.
- `web/lib/fahrt.ts` i ostale datoteke koje `supabase:sync` kopira na server – ne dirati.

## 6. Provjera prije predaje

1. `tsc` (web) i `deno check` (`supabase/functions/fahrt`, ako je mijenjana e-poruka u A2).
2. Uz dozvolu Kresimira: build + snimke (`B_App/tools/ux_pregled.py`) na 360, 380, 414 i 1280 px, anonimno i
   prijavljen: Heute (prije/poslije izbora), Fahrgast, Freunde, Mehr, Regeln, zaključana Regio stranica. Usporediti s
   kriterijima A1, A3, B4, C1, C2.
3. U izvještaju jasno odvojiti: provjereno / nije provjereno / prijedlozi Claudea koji čekaju potvrdu.

## 7. Testna lista za Kresimira (dopuniti nakon izvedbe)

1. 👤 anonimno → odmah „Anmelden“ s poljem za e-poštu; prijava kodom radi kao prije.
2. Prijavljen: „Konto“ na vrhu, „Abmelden“ → poruka „Abgemeldet ✓ …“, Heute je početni zaslon.
3. Na računalu u zaglavlju piše „Anmelden“ dok nisi prijavljen; na mobitelu ikona.
4. Poveznice „Jetzt anmelden“, „Zum Abo“, „Heimat eintragen“ skaču na pravi odjeljak.
5. Mobitel, Heute: nakon izbora cilja gumb „Abfahrt in …“ vidljiv bez pomicanja; imena kolodvora uredno prelomljena.
6. 👥 „Freunde“ → „Freundesligen“; pozivnica i tablica rade kao prije; tekstovi kažu „Freundesliga“.
7. SQL Editor: migracija 13 ponovno (novi tekstovi poruka); deploy `fahrt` ako je mijenjana e-poruka.
8. Mehr: 3 zadnje promjene + „Ältere Änderungen“; naslov „Bundesliga und Regio-Ligen“.
9. Zaključana Regio liga: cijena, proba, pravi gumb prema stanju (gost / prijavljen).
10. Fahrtenbuch: kalendar uži na računalu, strelice veće, objašnjenje broja.

## 8. Što je ugrađeno (Claude, 20. 11. 2026)

Prije početka Kresimir je dopustio build i snimke u Claudeovu okruženju i **potvrdio sve prijedloge Claudea**
(B1+B2, C1, D1 „Freunde“, A4 brisanje pri odjavi) – odluka Kresimira 20. 11. 2026.

**A – račun**
- A1: `KontoBox titel` je prvi odjeljak Fahrgasta; sam piše naslov „Anmelden“ (gost) ili „Konto“ (prijavljen), id `fg-konto`;
  novi tekst, vidljiva oznaka „E-Mail“ iznad polja.
- A2: `Konto.tsx` → `fahrgastOeffnen(bereich?)`, `bereichZeigen(bereich)`, tip `FahrgastBereich`. Čeka dok odjeljak postoji
  i raspored se smiri (3 × 60 ms), zatim pomak (bez glatkoće uz `prefers-reduced-motion`) i jedan ispravak nakon 0,9 s;
  kotačić/dodir/tipka prekida skok. `?ansicht=fahrgast&bereich=abo` u `Spiel.tsx`. Poveznice: Abo („Jetzt anmelden“,
  „Heimat eintragen“), Ligen („Jetzt anmelden“ ×2, „Zum Abo“), Fahrtenbuch („Zum Abo“ ×2), Regio-Sperre, e-poruka
  `probeErinnern` (`&bereich=abo`). Sidra `scroll-margin-top` 12 px (≥ 900 px: 84 px zbog ljepljivog zaglavlja).
- A3: `KontoKnopf` – gost: pilula „👤 Anmelden“ → `fahrgastOeffnen("konto")`; prijavljen: ikona s kvačicom → Fahrgast,
  `aria-label="Konto: e-pošta"`. **Odstupanje od dokumenta:** natpis „Anmelden“ vidi se na **600–899 px i od 1100 px**
  (ne od 481 px) – mjerenjem se zaglavlje s natpisom lomilo/izlazilo van na 481–599 px i na 900–1099 px; ondje samo
  ikona s `aria-label="Anmelden"`. Na 900–1099 px skriven je i gumb teme (postoji u Mehr → Darstellung).
  Usput popravljeno (postojalo i prije): stranice bez karte (Mehr, Fahrgast, Freunde, Regeln, Regio-Sperre) imale su na
  ≥ 900 px zaglavlje široko 728 px pa su navigacija i ikone izlazile van (npr. prijavljen, 900 px, Regio Südwest) –
  sada je zaglavlje pune širine, sadržaj i dalje u stupcu od 728 px.
- A4: provjereno u kodu – problem **postoji** (Partie učitava `wieweit:<liga>:v3:tag:N` s `offiziell: true` i nakon odjave
  pokazuje Tagesbilanz računa). Pri odjavi `kontoSpeicherLeeren()` briše `wieweit:<liga>:v3:tag:*`, `…:ergebnisse`,
  `…:nachberechnet:*` za sve lige (tema i `wieweit-auth` ostaju; sesiju briše `signOut`). Poruka „Abgemeldet ✓ …“, adresa
  bez `?ansicht` → Heute; tekst ispod gumba „Abmelden“.
- A5: kompaktna kartica na Tagesbilanzu: novi tekst, gumb „Anmelden“.

**B – Fahrgast:** B1 redoslijed Konto · Abo · Fahrtenbuch · Bilanz · Name · Heimat · Daten · Hilfe (lokalni način
nepromijenjen); B2 red pilula „Konto · Abo · Fahrtenbuch · Bilanz · Profil · Daten“ (vodoravno pomicanje); B3 tekst uz ime;
B4 „Die Zahl im Tag sind deine Kilometer.“, strelice 44×44 px, kalendar najviše **360 px** širok (s 420 px bio bi ≈ 380 px
visok; kriterij ≤ 330 px), stupci `minmax(0, 1fr)`.

**C – Heute:** C1 novi `section.abfahrt-block` (poruke + gumb) odmah ispod kartice Tagesdreieck, prije karte; na ≥ 900 px
desno: kartica → gumb → upute/legenda. C2 `.dw-bhf`: `hyphens: auto`, `overflow-wrap: break-word`, `text-wrap: balance`,
na ≤ 420 px 0,88rem.

**D – Freundesliga:** navigacija „Freunde“, naslov „Freundesligen“, svi tekstovi iz tablice D2 (+ „1/N Mitspieler“
pojednostavljeno), D3 (Abo, Mehr „Bundesliga und Regio-Ligen“ + poveznica, Regeln odjeljak, LigaWahl aria-label,
AENDERUNGEN), D4 tekstovi u migraciji 13 (logika ista, bilješka u zaglavlju), D5 `13_…` i `B_App/CLAUDE.md`.
Dodatno: u otvorenoj ligi gostu „Jetzt anmelden“ uz „Einladen kannst du mit einem Konto“.

**E – Mehr:** E1 3 najnovija unosa + `<details>` „Ältere Änderungen (N)“; E2 `TESTMODUS` skriva Test-odjeljak i `TestTag`
u Partie, Tagesbilanz i Spiel (sada `true` → izgled isti); E3 redoslijed je već odgovarao. Opis Fahrgasta u Mehr prilagođen.

**F – Regio-Sperre:** cijena iz `ABO_PREISE` (bez loma između broja i €), broj pitanja iz `D.regeln.fragen_pro_tag`;
gost → „Anmelden“; prijavljen s mogućom probom → „🎟️ 14 Tage gratis testen“ (→ Abo); inače „Zum Abo“; uvijek „Zur Bundesliga“.

**G – gumbi:** G1 `.knopf.haupt:disabled` neutralno (kontrast ≈ 5:1 svijetla, ≈ 7:1 tamna tema); G2 na dodirnim zaslonima:
okrugle ikone zaglavlja dodirna površina 44 px (vizualno 34 px), `.liga-tage button`, `.lt-weg`, pilule Fahrgasta,
`.link-knopf` (veća visina bez pomaka retka); G3 provjereno – Abfahrt (natpis), kupnja („Der Kauf wird gerade eingerichtet.“),
„Freundesliga gründen“ (tekst „N von M eigenen Freundesligen“).

**Datoteke:** `web/components/` Konto, Fahrgast, Abo, Ligen, Fahrtenbuch, Navi, Ansichten, LigaWahl, Spiel,
`spiel/Partie`, `spiel/Tagesbilanz`; `web/app/globals.css`; `supabase/migrations/Done/20261120240000_sprint13_ligen.sql`;
`supabase/functions/fahrt/index.ts`. Kopije prije izmjene: `web/_tmp/sprint15-vorher-2026-11-20/`.
Pomoćne arhive za Claudeov build (mogu se obrisati): `web/_tmp/sprint15-ux-kopija.tgz`, `web/_tmp/sprint15-functions-kopija.tgz`.

### Provjera
- **Provjereno:** `tsc` (web) ✅; `deno check fahrt/index.ts` ✅; build + snimke u Google Chromeu (lažni server iz
  `tools/ux_pregled.py`): zaglavlje u jednom redu bez izlaska van na 360, 380, 414, 481, 560, 599, 600, 700, 768, 899, 900,
  1000, 1099, 1100, 1150, 1280 px – gost i prijavljen, Heute, Mehr, Fahrgast, Regio Südwest (zaključana i otključana igra);
  A1 (380×800 i 360×640: polje i „Code senden“ vidljivi nakon 👤); A2 svi skokovi (pilule, „Jetzt anmelden“, „Zum Abo“,
  „Heimat eintragen“, Regio-Sperre, `?bereich=abo` uz reduced motion) – odjeljak na vrhu; A4 (ključevi obrisani, tema ostaje,
  poruka, Heute = izbor stanica, 👤 = „Anmelden“); B4 (1280 px: 360×329 px; 360 px bez vodoravnog pomicanja; strelice 44×44);
  C1 (360×640, 380×800, 1280×900: gumb vidljiv, prije izbora onemogućen s natpisom); C2 (Neubran-denburg, Berch-tesgaden,
  Heidenheim an der Brenz, Garmisch-Partenkirchen, Clausthal-Zellerfeld, Villingen-Schwenningen: rastavljeno s crticom,
  bez izlaska, ista visina); Freunde/Mehr/Regeln/Regio-Sperre vizualno.
- **Nije provjereno:** pravi Supabase (prijava kodom, odjava na serveru, tekstovi poruka iz baze), migracija 13 na lokalnom
  Postgresu (promijenjeni su samo tekstovi), Safari/iOS i Firefox (rastavljanje riječi ovisi o pregledniku – Chrome ✅),
  stvarni dodirni uređaj.
- **Prijedlozi Claudea:** svi potvrđeni prije početka; nova odstupanja čekaju tvoju potvrdu: granice natpisa „Anmelden“
  (600–899 / ≥ 1100 px) i skriven gumb teme na 900–1099 px; kalendar 360 px; zaglavlje pune širine na stranicama bez karte.

## 9. Testna lista za Kresimira (nakon izvedbe)

1. **SQL Editor:** pokreni ponovno `supabase/migrations/Done/20261120240000_sprint13_ligen.sql` (novi tekstovi poruka).
2. **Deploy** funkcije `fahrt` (poveznica u e-poruci o kraju probe → `?ansicht=fahrgast&bereich=abo`).
3. Mobitel, gost: 👤 → odmah „Anmelden“ s poljem E-Mail; prijava kodom radi kao prije (i spajanje s postojećim računom).
4. Prijavljen: Fahrgast počinje s „Konto“; „Abmelden“ → poruka „Abgemeldet ✓ …“, OK, Heute je izbor stanica (ne tvoja Tagesbilanz).
5. Računalo (širi prozor) i tablet uspravno: u zaglavlju piše „👤 Anmelden“ dok nisi prijavljen; mobitel samo ikona.
   Zaglavlje nigdje u dva reda, ni u Regio Südwest.
6. Poveznice skaču na pravi odjeljak: pilule ispod „Fahrgast“, „Jetzt anmelden“ (Abo, Freunde), „Zum Abo“ (Fahrtenbuch,
   Freundesliga), „Heimat eintragen“ (Abo → 14 Tage gratis testen bez Heimata).
7. Mobitel, Heute: gumb „Abfahrt in …“ odmah ispod Tagesdreiecka, vidljiv bez pomicanja; prije izbora siv s natpisom.
   Imena kolodvora rastavljena s crticom (pogledaj i na iPhoneu, ako ga imaš pri ruci).
8. 👥 „Freunde“ → „Freundesligen“: gründen, pozivnica, tablica rade kao prije; tekstovi kažu „Freundesliga“; greške iz baze
   (npr. previše liga) nakon koraka 1 isto.
9. Mehr: 3 zadnje promjene + „Ältere Änderungen“; „Bundesliga und Regio-Ligen“ + poveznica „zu den Freundesligen“; Test-dio je i dalje tu.
10. Zaključana Regio liga: cijena 3,99 € / 29,99 €; gost → „Anmelden“; prijavljen s mogućom probom → „14 Tage gratis testen“; inače „Zum Abo“.
11. Fahrtenbuch: kalendar uži na računalu, strelice veće, rečenica o kilometrima.
12. Tamna tema: siv (onemogućen) glavni gumb čitljiv.
