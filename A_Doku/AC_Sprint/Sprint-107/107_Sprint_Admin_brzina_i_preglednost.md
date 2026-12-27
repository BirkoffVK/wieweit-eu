# Sprint 107 – admin: brzina, preglednost i čarobnjaci (pregled 27. 12. 2026)

Stanje (27. 12. 2026): **GOTOV – svi podsprintovi izvedeni u kodu i bazi, admin je objavljen i isproban (Krešimir, 27. 12. 2026).** Pitanja P1–P6 odgovorena su 27. 12. (odluke Krešimira upisane su u podsprintove i u tablicu na kraju).
Polazište: pregled `admin.wieweit.com` 27. 12. 2026 u širini računala (1440 × 900), sve 34 stranice u 10 područja. Pregled je samo čitao; ništa nije spremano ni pokretano.
**Admin se gleda samo na računalu** (Krešimir 27. 12.: „isključivo i samo na PC“). Mobilni prikaz nije dio ovog sprinta.

## Problem

Admin je u osnovi dobro složen i većina stranica odgovara za 0,1–0,6 s. Tri su skupine grešaka:

1. **Ne radi:** dvije stranice se ne otvaraju (baza prekida upit nakon 8 s), a „Danas“ pokazuje stanje staro tri dana uz lažnu uzbunu o poslovima.
2. **Sporo:** svako otvaranje admina čeka 3,5–4,1 s prije prvog upita podataka; tri stranice su preteške uz „Sve igre“.
3. **Nepregledno:** teško je zapamtiti gdje se što mijenja – ista stvar na više mjesta, četiri različita izbornika karte, igre bez naziva, zastarjela Pomoć, njemački nazivi u hrvatskom sučelju.

## Pravila koja vrijede u cijelom sprintu

- Prije rada pročitati `B_App/CLAUDE.md` i `B_App/pravila/baza.md`.
- Admin vizualno ostaje kakav jest; mijenjaju se samo funkcije i raspored sadržaja.
- Stranice admina ne broje milijune redaka pri otvaranju; teška provjera ide na gumb ili iz snimke.
- Baza ima malo memorije i igrači igraju: upiti po izvoru i izdanju, nikad cijela velika tablica.
- Tekst koji se vidi mijenja se u adminu (baza), ne u kodu. Novi ključ ide u `web/texte-admin/de-DE.json`.
- Bez `window.confirm` / `alert`; samo `admin-app/components/Dialog.tsx`.
- Novi SQL u `supabase/migrations/`; izvodi se tek uz Krešimirovo odobrenje. Bez prettiera na postojećim datotekama.
- Nakon svakog podsprinta stati i javiti. Bez objave i pusha.

## Mjerenja (27. 12. 2026, puno učitavanje stranice)

Vrijeme „do podataka“ = od početka učitavanja do kraja zadnjeg upita stranice. Prvih ≈ 3,6 s na svakoj stranici je pokretanje (107-04); prijelaz između kartica unutar admina taj dio preskače.

| Stranica | Do podataka | Upita | Visina (px) | Elemenata | Napomena |
|---|---|---|---|---|---|
| Danas | 3,9 s | 3 | 2.951 | 632 | snimka od 24. 12. |
| Čarobnjaci › KO liga | 4,9 s | 6 | 900 | 222 | `admin_zajednicki_plan` 633 ms |
| Čarobnjaci › IR lige | 4,3 s | 7 | 900 | 252 | `admin_karta_spremnost` 622 ms |
| Čarobnjaci › Nacionalne lige | 5,2 s | 9 | 900 | 274 | četiri upita u nizu; `admin_igra_spremnost` 727 ms |
| Čarobnjaci › Duel i Skretnica | 5,9 s | 4 | 900 | 304 | `admin_duel_stanje` 1.979 ms |
| Čarobnjaci › Nova karta | 4,1 s | 6 | 966 | 1.438 | `admin_obrisi_zemalja` 511 ms |
| **Čarobnjaci › Raspored** | 4,7 s | **≈ 150** | **74.803** | **13.743** | 1.013 gumba |
| Igre › Pregled | 5,9 s | 5 | 11.084 | 1.200 | `admin_igra_spremnost` 1.107 ms |
| Igre › Igre i karte | 4,0 s | 7 | 7.079 | 2.247 | 173 gumba |
| Igre › Interrail | 4,2 s | 3 | 2.663 | 1.534 | `admin_ir_regije` 579 ms |
| **Igre › Partneri** | 3,7 s | 3 | **22.023** | **12.710** | 5.285 gumba, sve prazno |
| Igre › Novi zakup | 3,7 s | 3 | 900 | 269 | |
| Sadržaj › Vožnja | 5,1 s | 4 | 48.141 | 9.175 | 678 pitanja odjednom; `admin_ed_fragen` 1.162 ms |
| **Sadržaj › Pitanja** | **ne otvara se** | – | – | – | dva upita prekinuta nakon 8,2 s |
| Sadržaj › Izdanja | 4,2 s | 3 | 1.813 | 482 | snimka od 16. 12. |
| Sadržaj › Grupe | 3,7 s | 6 | 8.903 | 1.446 | 202 polja |
| **Sadržaj › Paketi** | 4,2 s | **158** | **83.005** | 8.912 | 1.325 gumba |
| Karte › Mreža | 5,4 s | 6 | 3.711 | 760 | `admin_netz` 437 ms |
| Karte › Rute | 4,0 s | 7 | 3.120 | 796 | |
| Karte › Regije statistike | 3,9 s | 4 | 5.474 | 3.524 | |
| **Jezici › Jezici u igri** | **ne otvara se** | – | – | – | upit prekinut nakon 8,1 s |
| Jezici › Sučelje | 4,5 s | 4 | 15.555 | 808 | |
| Jezici › Novi jezik sučelja | 3,9 s | 3 | 900 | 333 | |
| Učenje › Karta jezika | 4,9 s | 5 | 1.198 | 1.570 | `admin_lern_karta_quelle` 1.265 ms |
| Moderacija › Odgovori | 4,5 s | 5 | 1.036 | 281 | `admin_queue` 598 ms |
| Moderacija › Odgovori dana | 3,8 s | 3 | 900 | 203 | |
| Moderacija › Imena i lige | 3,7 s | 3 | 928 | 284 | |
| Igrači › Traži | 3,7 s | 2 | 900 | 193 | |
| Rad › Brojevi | 5,6 s | 5 | 5.277 | 1.585 | `admin_fahrscheine` 675 ms |
| Rad › Pravila | 4,2 s | 7 | **16.928** | 1.541 | 180 polja, 25 odjeljaka |
| Rad › Pravne stranice | 3,8 s | 5 | 1.164 | 274 | |
| Rad › Sustav | 4,1 s | 8 | 4.674 | 743 | |
| Rad › Testni podaci | 3,6 s | 5 | 900 | 284 | |
| Pomoć | 3,6 s | 2 | 1.219 | 224 | |

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 107-01 | **Sadržaj › Pitanja se ne otvara** (blokada) | SQL `admin_fragen_uebersicht`, `admin_inhalt_sprachen`; `admin-app/components/Fragen.tsx` |
| 107-02 | **Jezici › Jezici u igri se ne otvara** (blokada) | SQL `admin_sprachen_stand`; `components/SprachenImSpiel.tsx` |
| 107-03 | **„Danas“ pokazuje stari dan i lažnu uzbunu poslova** | `components/Heute.tsx`, SQL `admin_stanje_danas`, `admin_stanje_snimi_danas` |
| 107-04 | Pokretanje admina: tekstovi se učitavaju dvaput | `components/AdminApp.tsx`, `web/lib/texte.ts` |
| 107-05 | Raspored i Paketi uz „Sve igre“: sažetak umjesto 52 igre odjednom | `components/Spielplan.tsx`, `Raspored.tsx`, `RasporedSve.tsx`, `Paketi.tsx` |
| 107-06 | Partneri: mreža od 5.285 praznih gumba | `components/Partner.tsx` |
| 107-07 | Poruke: sirova greška baze, stranica bez „Učitava se…“, „nema dana igre“ | `lib/admin.ts` (`rpc`), `SprachenImSpiel.tsx`, `TagesAntworten.tsx` |
| 107-08 | Nacionalne igre nemaju naziv (svugdje šifra) | samo prikaz u adminu (baza se ne mijenja): `components/Shell.tsx`, `Zakup.tsx`, `Igre.tsx`, `Heute.tsx` |
| 107-09 | Jedan izbornik karte, isti oblik i redoslijed na svim stranicama | novi zajednički dio; `Liga.tsx`, `Netz.tsx`, `Rute.tsx`, `StatistikRegije.tsx`, `Karta.tsx` |
| 107-10 | Čarobnjaci liga (KO, IR, nacionalne): kvačice, isti koraci tri puta, korak Strecken | `components/Liga.tsx` |
| 107-11 | Ostali čarobnjaci: Novi zakup, Nova karta, Duel | `components/Zakup.tsx`, `Karta.tsx`, `ZonaIzbor.tsx`, `DuelCarobnjak.tsx` |
| 107-12 | Njemački u hrvatskom sučelju; nazivi jezika na svom jeziku | tekstovi admina (baza), `Recht.tsx`, `JezikSucelja.tsx`, `web/lib/texte.ts` |
| 107-13 | Rad › Pravila: kazalo ili podkartice | `components/Regeln.tsx`, `RegelnSpiel.tsx`, `RegelnErfolge.tsx`, `RegelnCarobnjaci.tsx` |
| 107-14 | Rad › Sustav: izdvojiti pretplate, povrate i rokove brisanja | `components/System.tsx`, `Shell.tsx` (kartice) |
| 107-15 | Ista stvar na više mjesta: jedno glavno mjesto, ostalo poveznica | `Shell.tsx`, `Liga.tsx`, `Partner.tsx` |
| 107-16 | Pomoć: „Gdje se što mijenja“ i tražilica | `components/Hilfe.tsx`, `Shell.tsx` |
| 107-17 | Sitnice | vidi opis |

Redoslijed izvedbe je redoslijed brojeva: 107-01 … 107-03 (ne radi) → 107-04 … 107-06 (brzina) → 107-07 … 107-09 (poruke, nazivi, izbornik) → 107-10 … 107-12 (čarobnjaci i jezik) → 107-13 … 107-17 (organizacija i sitnice).

---

### 107-01 – Sadržaj › Pitanja se ne otvara (BLOKADA)

**Greška:** stranica `/inhalte/fragen/` 8 s piše „Učitava se …“, zatim ostaje samo crvena poruka na engleskom „canceling statement due to statement timeout“. Ponovljeno dvaput.
**Izmjereno:** `admin_fragen_uebersicht` 8.255 ms i `admin_inhalt_sprachen` 8.226 ms – oba prekinuta na granici naredbe od 8 s.
**Uzrok:** nije pročitan. Stranica zove oba upita pri otvaranju (`components/Fragen.tsx:53` i `:60`). Vjerojatno brojanje preko velikih tablica (`katalog_antworten_text` 4,98 mil. redaka, `katalog_antworten` 3,87 mil., `duell_texte` 5,94 mil.). Najprije pročitati obje funkcije iz baze (`pg_get_functiondef`) i plan upita (EXPLAIN, samo čitanje).
**Prijedlog:**
1. Brojke uzeti iz postojeće snimke stanja (`admin_stanje`, koju već koristi Sadržaj › Izdanja) ili iz registra, ne brojati pri otvaranju.
2. Ako brojanje mora ostati, podijeliti ga po izvoru i izdanju i staviti na gumb „Prebroji“.
**Gotovo znači:** stranica prikazuje tablicu za manje od 1 s; nijedan upit pri otvaranju ne čita cijelu veliku tablicu (EXPLAIN bez Seq Scana na tablicama iznad 100 MB).

**Izvedba (27. 12.):** migracija `supabase/migrations/Done/20261228100000_107_01_pitanja_snimka.sql` (izvedena), `Fragen.tsx`, tri nova teksta admina.
- **Uzrok:** `admin_inhalt_sprachen` je za svaki jezik brojala cijeli duel, a te brojke stranica uopće ne prikazuje; sada vraća samo popis jezika (35 ms). `admin_fragen_uebersicht` je spajala sve odgovore jezika; na jednom je izvoru planer pravio 26 mil. međuredaka (10,3 s).
- **Sada:** brojke dolaze iz snimke `admin_stanje` (nova vrsta `pitanja`), stranica pokazuje kad je snimljeno. Gumb „Prebroji“ broji izabrani jezik dio po dio (izvor × vožnja / duel, Lernen). Upit jednog dijela izmjeren je na de-DE, en-GB i hr-HR: 0,1–4,7 s, samo preko indeksa.
- **Prvo brojanje** svih jezika izvršeno je iz baze 27. 12. (`pitanja_snimi`). Dok neki jezik nije prebrojan, tablice su na nuli uz poruku koliko dijelova fali.
- Stari dio stranice „usporedba s masterom“ (nikad se nije prikazivao) maknut je iz koda.

### 107-02 – Jezici › Jezici u igri se ne otvara (BLOKADA)

**Greška:** stranica `/uebersetzung/sprachen/` pokazuje samo objašnjenje; nakon 8 s pojavi se ista engleska poruka o prekidu. Dok čeka, nema ni „Učitava se …“.
**Izmjereno:** `admin_sprachen_stand` 8.141 ms, prekinut.
**Uzrok:** nije pročitan; poziv je u `components/SprachenImSpiel.tsx:52`. Stranica po opisu broji sadržaj po oznaci jezika (pitanja, odgovori, duel, kolodvori) – isto brojanje velikih tablica kao 107-01.
**Prijedlog:** kao 107-01 – snimka ili registar; točan broj tek na gumb. Kvačica „jezik u izborniku“ mora raditi i kad brojke nisu učitane.
**Gotovo znači:** tablica jezika s kvačicama vidljiva za manje od 1 s; uključivanje i isključivanje jezika radi bez čekanja na brojke.

### 107-03 – „Danas“ pokazuje stari dan i lažnu uzbunu poslova

**Greška (27. 12. u 12:14):**
1. Naslov: „četvrtak, 24. prosinca · dan 2603“, ispod „Stanje od 24. 12. 14:01“.
2. Okvir „Pogledaj“: šest poslova „zadnji put izvršen 24. 12.“ (`wieweit-details-loeschen`, `-duell-ablauf`, `-rute-koridor`, `-stuendlich`, `-tag-abschluss`, `-worker-daten`). Rad › Sustav u isto vrijeme pokazuje da su svi izvršeni 27. 12. i uspjeli.
3. Brojke su stare: „Provjeri odgovore 3“ (oznaka uz Moderaciju: 7); raspored „21 dan“ (čarobnjak: 19 dana od danas).
**Uzrok:** odluka od 16. 12. – stranica pri otvaranju ne broji, nego pokazuje snimku (`admin_stanje_danas`); snimku osvježava samo gumb „Osvježi stanje“ (`components/Heute.tsx:75–109`). Semafor (`Heute.tsx:38–65`) uspoređuje vrijeme poslova iz stare snimke sa sadašnjim trenutkom, pa svaki posao izgleda zakašnjelo. Datum u naslovu dolazi iz snimke.
**Odluka Krešimira 27. 12. (P1):**
1. Naslov uvijek pokazuje današnji datum; uz njega jasno piše koliko je snimka stara.
2. Stanje poslova čita se uživo (lagan upit – `admin_system` traje 251 ms), ne iz snimke.
3. Brojke se pri otvaranju osvježe same kad je snimka starija od 6 sati; gumb „Osvježi stanje“ ostaje. Bez novog satnog posla u bazi.
**Gotovo znači:** nakon tri dana bez klika „Danas“ pokazuje današnji datum, stanje poslova odgovara stranici Sustav, a brojke uz „Čeka te“ nisu starije od 6 sati.

### 107-04 – pokretanje admina: tekstovi se učitavaju dvaput

**Izmjereno (svako puno učitavanje, 8 stranica):** prvi upit podataka kreće tek nakon 3,5–4,1 s. Redoslijed:
1. `ui_texte_sprache` × 2 i `admin_ui_texte` × 2 – jedan `ui_texte_sprache` traje 1,67–2,05 s;
2. `is_admin` (78–116 ms), zatim `admin_ich` (50–60 ms);
3. ponovno ista četiri upita tekstova – 1,63–1,64 s;
4. tek tada upiti stranice.
**Uzrok:** `components/AdminApp.tsx:84` najprije učita tekstove (`spracheBereit()`), zatim provjeri prijavu, pa u retku 75 zove `texteNeuLaden()` jer tekstovi admina smiju iz baze tek nakon prijave. `texteNeuLaden` (`web/lib/texte.ts:182`) briše sve i učitava iznova i tekstove igre.
**Prijedlog:**
1. Ako sesija već postoji (`getSession` je lokalan), `is_admin` i `admin_ich` pokrenuti usporedno s tekstovima i tekstove učitati jednom.
2. `texteNeuLaden` neka dočita samo dodatak admina, ne i tekstove igre.
3. Tekstove igre pamtiti u pregledniku po verziji; pri otvaranju prikazati zapamćeno, u pozadini provjeriti verziju.
4. Pročitati zašto `ui_texte_sprache` za jedan jezik traje 1,6–2,0 s, a za drugi 0,1–0,3 s.
**Pazi:** `web/lib/` dijeli se sa serverom i igrom – izmjena ne smije promijeniti ponašanje igre; nakon promjene `npm run supabase:sync`.
**Gotovo znači:** prvi upit podataka kreće za manje od 1,5 s od početka učitavanja; `ui_texte_sprache` se pri otvaranju zove najviše jednom po jeziku.

### 107-05 – Raspored i Paketi uz „Sve igre“

**Greška:** uz zadani izbor „Sve igre“ obje stranice crtaju svih 52 igara odjednom.
- Čarobnjaci › Raspored: oko 150 upita u jednom naletu (55 × `igre`, oko 40 × `karte`, po igri `admin_raspored`, `admin_rute`, `admin_pakete`), 13.743 elementa, 1.013 gumba, visina 74.803 px.
- Sadržaj › Paketi: 158 upita (55 × `igre`, 47 × `admin_pakete`, 54 × `igra_razine`), 8.912 elemenata, 1.325 gumba, visina 83.005 px.
**Uzrok:** dio stranice po igri sam učitava svoje podatke (`components/Raspored.tsx:80–82`, `components/Paketi.tsx:59`), a stranica ga uz „Sve igre“ ponavlja za svaku igru. Isti upiti `igre` i `karte` ponavljaju se po igri.
**Odluka Krešimira 27. 12. (P2): sažeta tablica.**
1. Uz „Sve igre“ jedna sažeta tablica iz jednog upita: igra, raspored do, slobodni paketi, rute. Te brojke već postoje u zalihi na „Danas“.
2. Klik na redak otvara pojedinosti te igre; tek tada se učitavaju njezini podaci.
3. `igre` i `karte` učitati jednom i podijeliti svim dijelovima stranice.
**Gotovo znači:** uz „Sve igre“ najviše 5 upita i stranica kraća od 3.000 px; pojedinosti igre otvaraju se za manje od 1 s.

### 107-06 – Partneri: mreža od 5.285 praznih gumba

**Greška:** Igre › Partneri crta 52 igre × 8 vozila × 12 tjedana. Trenutno nema nijednog zakupa, pa je to 5.285 gumba „+“, 12.710 elemenata i 22.023 px. Podaci stižu brzo (`admin_partner` 217 ms); teška je sama stranica.
**Prijedlog:** igre sklopljene; otvorene samo igre sa zakupom u razdoblju i igra izabrana gore. Uz „Sve igre“ bez zakupa: kratka poruka i gumb „+ Novi zakup“.
**Gotovo znači:** bez zakupa stranica stane na jedan zaslon; otvaranje jedne igre pokazuje njezinih 8 vozila.

### 107-07 – poruke: sirova greška baze, stranica bez „Učitava se…“, „nema dana igre“

1. **Sirova greška:** „canceling statement due to statement timeout“ na engleskom. Pravilo: greške baze su kod, tekst je na jeziku sučelja. Na jednom mjestu (`rpc` u `admin-app/lib/admin.ts`) prepoznati prekid zbog vremena i pokazati hrvatsku poruku s gumbom „Pokušaj ponovno“.
2. **Bez oznake učitavanja:** Jezici › Jezici u igri dok čeka ne pokazuje ništa (`components/SprachenImSpiel.tsx`).
3. **„Za ovaj datum nema dana igre.“** na Moderacija › Odgovori dana uz „Sve igre“ (`components/TagesAntworten.tsx`). Igra se igra, samo nije izabrana. Poruka treba reći „Izaberi igru“ ili stranica treba zbrojiti sve igre.
**Gotovo znači:** nijedna stranica ne pokazuje engleski tekst baze; svaka stranica dok čeka piše „Učitava se …“; „Odgovori dana“ uz „Sve igre“ kaže što treba učiniti.

### 107-08 – nacionalne igre nemaju naziv

**Greška:** 39 nacionalnih igara svugdje se zove šifrom (`IG004-K-AT-L-at`), dok KO i IR igre imaju naziv (Europe, DACH, Balkan).
- izbornik „Igra“ u zaglavlju i u Rad › Brojevi: nazivi i šifre pomiješani, razvrstani zajedno;
- Danas › Zaliha i Igre › Pregled: stupac „Igra“ su šifre;
- Igre › Igre i karte: „IG004-K-AT-L-at IG004-K-AT-L-at“ (naziv i drugi naziv isti kao šifra);
- Igre › Novi zakup i Rad › Testni podaci: „IG004-K-AT-L-at · IG004-K-AT-L-at“.
**Uzrok:** polje naziva nacionalne igre je prazno (korak „Postavke“ čarobnjaka ima polja Naziv i Kratki naziv), pa se kao naziv pokazuje šifra.
**Odluka Krešimira 27. 12. (P3):** nacionalna igra u adminu pokazuje naziv svoje zemlje **na jeziku sučelja admina** (hr-HR: Austrija, Hrvatska, Grčka) – ne na jeziku zemlje. **Samo prikaz u adminu: u bazi se ništa ne mijenja**, polje naziva igre ostaje kakvo jest i igrači i dalje vide svoje nazive. Šifra ostaje sitno uz naziv. KO i IR igre zadržavaju svoje nazive (Europe, DACH, Balkan …). Izbornik: najprije KO, zatim IR, zatim nacionalne po nazivu.
**Napomena:** ovo je iznimka od pravila „zemlja na svom jeziku“ i vrijedi samo za nazive igara u adminu. Izbornici jezika i dalje pokazuju izvorni naziv (107-12).
**Gotovo znači:** nigdje u adminu igra nije prikazana samo šifrom; nijedan redak ne ponavlja isti tekst dvaput.

### 107-09 – jedan izbornik karte

**Greška:** izbor karte izgleda drukčije na svakoj stranici.

| Stranica | Oblik | Redoslijed | Zadano |
|---|---|---|---|
| Čarobnjak KO, IR | samo šifra („KO-EU“, „IR-DACH“) | po regiji | prva |
| Čarobnjak nacionalne | dva izbornika: IR liga (16 stavki, i IR-MXCA, IR-KARIB, IR-ANDI, IR-KONUS), zatim šifra zemlje („AT“) | – | IR-DACH, AT |
| Karte › Mreža, Nova karta | „AL · Shqipëria“ | po šifri | AL |
| Karte › Rute | „Shqipëria (AL)“ | po nazivu | AL |
| Karte › Regije statistike | samo šifra („IR-APEN“) | po šifri | IR-APEN |

Izbor se ne prenosi s jedne stranice na drugu, a čarobnjaci su se otvorili na svojoj karti dok je u zaglavlju stajalo „Sve igre“. Nije isprobano mijenja li izbornik „Igra“ u zaglavlju išta u čarobnjacima – to najprije provjeriti.
**Prijedlog:** jedan zajednički dio za izbor karte: naziv na svom jeziku + šifra, uvijek isti redoslijed (KO, IR, zemlje po nazivu), s poljem za upis. Izabrana karta pamti se i vrijedi na svim stranicama koje rade po karti; izbor igre u zaglavlju postavlja i kartu te igre.
**Gotovo znači:** svih pet mjesta koristi isti dio; karta izabrana u Mreži ostaje izabrana u Rutama i u čarobnjaku.

### 107-10 – čarobnjaci liga (KO, IR, nacionalne)

Koraci se mijenjaju trenutno i bez novih upita (osim koraka Strecken) – to je dobro i ostaje.

1. **Kvačica uz upozorenje.** Nacionalna liga AT: korak „1. Karta ✅“, a u njemu „⚠️ Fale tekstovi kolodvora: chf, chi“. Korak s upozorenjem dobiva ⚠️, ne ✅.
2. **Ista tablica u tri koraka.** IR koraci 3 Izvori po jeziku, 4 Odobrenje i 5 Razlikovne riječi pokazuju istu tablicu; razlika su samo gumbi („Odobri sve“, „Generiraj što fali“). Spojiti u jedan korak „Izvori“ s oba gumba (isto za KO i nacionalne).
3. **Korak Strecken** ugrađuje cijelu stranicu Rute: 4.431 px, na vrhu gumb „Obriši rute“; pri otvaranju četiri upita (`admin_netz` 633 ms). Dovoljni su sažetak (broj ruta, plan do, dana od danas), gumb „Složi rute“ i poveznica na Karte › Rute.
4. **Gramatika:** „Igra … – 1 izvora“, „Paketi: 36 (slobodnih 6, 2 krugova)“. Koristiti `tn()` s oblicima množine.
5. **„Deaktiviraj igru“** u koraku Pregled stoji kao običan gumb odmah ispod popisa. Provjeriti da pita kroz `Dialog` i da je označen kao opasna radnja.
6. **Nazivi koraka na njemačkom** („Spiel“, „Strecken“, „Pakete“) – rješava 107-12.
**Gotovo znači:** nijedan korak s upozorenjem nema ✅; IR čarobnjak ima 9 koraka umjesto 11; korak s rutama stane na jedan zaslon.

### 107-11 – ostali čarobnjaci

1. **Novi zakup (`components/Zakup.tsx`):** koraci „1. Igre ✅“ i „5. Dogovor ✅“ imaju kvačicu prije nego što je išta izabrano; zadnji korak se zove „6. Übersicht“; polje „Spiel“; igre kao „šifra · šifra“ (107-08).
2. **Nova karta, korak 1 (`components/Karta.tsx`):** na jednom zaslonu izbor postojeće karte i tri obrasca (nova karta, nova Interrail karta, nova kontinentalna karta). Podijeliti: najprije pitanje „postojeća ili nova“, zatim samo jedan obrazac.
3. **Vremenska zona (`components/ZonaIzbor.tsx`):** popis počinje stotinama zona „America/…“. Europske zone naprijed ili polje za upis.
4. **Duel i Skretnica (`components/DuelCarobnjak.tsx:85`):** `admin_duel_stanje` traje 1.979 ms – najsporiji upit među čarobnjacima koji rade. Pročitati funkciju; brojke po jeziku uzeti iz snimke (Sadržaj › Izdanja već ima tablicu Skretnice po jeziku).
5. **Nacionalne lige:** četiri upita u nizu prije prikaza (`karte`, opet `karte`, `admin_karta_spremnost` + `admin_liga_izvori` + `igre`, `admin_igra_spremnost` 727 ms). Pokrenuti usporedno što ne ovisi jedno o drugom.
**Gotovo znači:** nijedan korak nema ✅ prije unosa; Nova karta pokazuje jedan obrazac; čarobnjak Duela prikazan za manje od 1 s nakon pokretanja.

### 107-12 – njemački u hrvatskom sučelju; nazivi jezika

**Njemački tekstovi viđeni uz jezik sučelja hr-HR:**
- nazivi koraka: „Spiel“, „Strecken“, „Pakete“ (čarobnjaci liga), „Übersicht“ (Novi zakup);
- oznaka polja „Spiel“ (Novi zakup, Testni podaci);
- Karte › Mreža: „Veröffentlicht am 15. 12. 16:06 (25 Felder) – aktuell.“ i gumb „Netz veröffentlichen“.
**Uzrok:** vjerojatno ključevi admina bez hrvatskog prijevoda (padaju na njemački). Provjeriti u Jezici › Sučelje, područje Admin, jezik hr-HR, prikaz „nedostaje“. Prijevod se upisuje u adminu ili SQL-om u bazu, ne u kod.
**Nazivi jezika:** u Jezici › Novi jezik sučelja i Rad › Pravne stranice dio je naziva njemački („Albanisch (Albanien)“, „Armenisch (Armenien)“, „Georgisch (Georgien)“, „Irisch“, „Isländisch“, „Luxemburgisch“, „Maltesisch“, „Mazedonisch“), dio izvorni („čeština (Česko)“, „dansk (Danmark)“). Pravilo: jezik uvijek na svom jeziku. Isti uzrok i isto rješenje kao 106-03 (`web/lib/texte.ts`, `sprachName`) – provjeriti je li popravak iz 106-03 već objavljen u adminu.
**Gotovo znači:** uz hr-HR u adminu nema njemačke riječi u nazivima koraka, polja i gumba; svi nazivi jezika su izvorni.

### 107-13 – Rad › Pravila: kazalo ili podkartice

**Greška:** jedna stranica od 16.928 px, 180 polja, 100 gumba i 25 odjeljaka: Pravila za sve igre, Vozila, Besplatne vozne karte, Vlakovi (vremenski prozori), Pretplata, Paket, Grupni izazov, Duel, Proba, Testni način, Zatvorene zemlje, Rad – e-pošta adminu, Nadimci – zabranjene riječi, Čarobnjaci u igri, Željeznički bodovi, sedam skupina Postignuća. Da bi se promijenila jedna brojka, treba listati cijelu stranicu.
**Odluka Krešimira 27. 12. (P4): kazalo sa strane** – stranica ostaje jedna, uz nju popis odjeljaka koji ostaje vidljiv pri listanju, klik skače na odjeljak. Skupine u kazalu: Igra · Vozila i karte · Pretplata i proba · Duel · Postignuća · Ostalo (zatvorene zemlje, e-pošta, nadimci, čarobnjaci u igri). Izgled polja ostaje isti.
**Gotovo znači:** do svakog odjeljka dolazi se jednim klikom iz kazala; kazalo pokazuje odjeljak koji je trenutno na zaslonu; traženje u pregledniku (Ctrl+F) i dalje nalazi sva polja.

### 107-14 – Rad › Sustav: izdvojiti pretplate, povrate i rokove brisanja

**Greška:** stranica Sustav miješa stanje tehnike (baza, poslovi, greške brojanja, ključevi, zapisnik) s poslovima oko igrača i novca: Otkazi i odustanci, Povrati novca, Obitelji (Family Abo), Rokovi brisanja.
**Odluka Krešimira 27. 12. (P5):** nova kartica „Pretplate i povrati“ **u području Rad** (Otkazi i odustanci, Povrati novca, Obitelji, Rokovi brisanja). Sustav ostaje samo tehnika.
**Gotovo znači:** Sustav stane na dva zaslona; otvoreni otkaz ili povrat ima svoje mjesto i broj uz karticu.

### 107-15 – ista stvar na više mjesta

| Što | Gdje se sada nalazi |
|---|---|
| Rute | Karte › Rute; korak Strecken u tri čarobnjaka liga |
| Paketi | Sadržaj › Paketi; korak Pakete u čarobnjacima |
| Raspored | Čarobnjaci › Raspored; korak Raspored u čarobnjacima; poveznice s „Danas“ |
| Novi zakup | gumb „+ Novi zakup“ u Partnerima; kartica Novi zakup |
| Pravila rute | Nova karta › Pravila rute; Igre i karte; Mreža › „Uredi kartu“ |
| Igre | Igre › Pregled; Igre › Igre i karte |
| Imena igrača | Moderacija › Imena i lige; Igrači › Traži |

**Odluka Krešimira 27. 12. (P6):** za svaku stvar jedno glavno mjesto gdje se uređuje; na ostalim mjestima sažetak s poveznicom. Glavna mjesta: **Rute → Karte › Rute; Paketi → Sadržaj › Paketi; Raspored → Čarobnjaci › Raspored; Zakup → kartica Novi zakup; Pravila rute → Karte › Mreža.** Čarobnjak ostaje put „korak po korak“ i u koraku pokazuje stanje i jedan glavni gumb, a ne cijelu stranicu. Adrese stranica ostaju iste.
**Gotovo znači:** popis „glavno mjesto“ upisan u Pomoć (107-16); nijedan obrazac za istu stvar ne postoji u dvije različite inačice.

### 107-16 – Pomoć: „Gdje se što mijenja“ i tražilica

**Greška:** Pomoć (`components/Hilfe.tsx`) ima deset kratkih opisa i zastarjela je:
- piše „Devet područja – na mobitelu dolje, na računalu lijevo“ (ima ih 10);
- Čarobnjaci: navodi „novi izvor pitanja, novo izdanje“ (uklonjeni 16. 12.) te „novi jezik sučelja, testni podaci, novi zakup partnera“ (preseljeni u Jezici, Rad, Igre);
- Rad: „Erfolgi“ (svugdje drugdje „Postignuća“);
- Karte: ne spominje Regije statistike; Sadržaj: „pregled po jeziku“ je stranica koja se ne otvara (107-01).
Ne odgovara na pitanje zbog kojeg je Krešimir tražio pregled: gdje se što otvara i mijenja.
**Prijedlog:**
1. Pomoć postaje kazalo „pojam → stranica“: npr. cijena pretplate → Rad › Pravila › Pretplata; zabranjeni nadimak → Rad › Pravila › Nadimci; tekst kolodvora → Karte › Mreža; novi jezik u izborniku → Jezici › Jezici u igri; raspored igre → Čarobnjaci › Raspored. Popis iz naslova odjeljaka svih stranica; tekstovi u bazi kao i ostali tekstovi admina.
2. Polje za traženje u zaglavlju (na računalu i tipkama Ctrl+K): traži po nazivima područja, kartica, odjeljaka i pojmova iz kazala i vodi izravno onamo.
**Gotovo znači:** upis „pretplata“, „nadimak“, „kolodvor“, „raspored“ ili „zakup“ vodi na pravu stranicu i odjeljak; opisi u Pomoći odgovaraju današnjim karticama.

### 107-17 – sitnice

1. **Igre › Igre i karte:** uputa „Mreža karte u Sadržaj › Mreža“ – Mreža je sada u Karte › Mreža.
2. **Karte › Mreža:** uputa „Karta, polja i stranice kolodvora pokazuju ih nakon sljedećeg builda igre i deploya Workera“ – provjeriti vrijedi li još nakon „sadržaj bez builda“ (Sprint 78) i ispraviti.
3. **Sadržaj › Izdanja:** „Stanje od 16. 12. 2026. 15:29“ – snimka stara 11 dana bez upozorenja; dio „Vožnja“ nakon 6 s još piše „Učitava se …“. Isto pravilo starosti snimke kao 107-03.
4. **Igre › Pregled:** 11.084 px; redak „zajedničko“ ispisuje 49 izvora u jednoj ćeliji. Skratiti na broj s popisom na klik.
5. **Sadržaj › Vožnja:** 678 pitanja u jednoj tablici (48.141 px, 9.175 elemenata). Radi (1,2 s), ali razmotriti prikaz po grupi ili po 100.
6. **Rad › Sustav:** „Pojedinosti starije od 15 dana izbrisane: još nikad“, a posao `wieweit-details-loeschen` svaki dan javlja uspjeh. Provjeriti je li to točno (prve vožnje su od 11. 12.) ili se podatak ne upisuje.
7. **Učenje:** `la · Latina` nema ✅ – karta linija za latinski nije složena (poznato, radi Krešimir u adminu).

---

## Izvedba 107-02 … 107-17 (27. 12. 2026)

SQL (sve izvedeno, `supabase/migrations/Done/`): `20261228101000_107_02`, `…102000_107_03`, `…103000_107_04`, `…104000_107_11`, `…105000_107_tekstovi_i_abos_offen` (134 teksta na de, en i hr).

| Podsprint | Što je napravljeno |
|---|---|
| 107-02 | `admin_sprachen_stand` provjerava samo postoji li sadržaj (indeks); broj dolazi iz snimke 107-01. Stranica dok čeka piše „Učitava se …“. |
| 107-03 | „Danas“: današnji datum, poslovi uživo (`admin_poslovi`), uz snimku piše starost, starija od 6 h osvježi se sama. |
| 107-04 | Tekstovi, prijava i pravo admina učitavaju se usporedno; tekstovi se pamte po verziji (`lib/texteSpeicher.ts`). `ui_eigennamen`: 1,6–2,0 s → 0,09 s u bazi, isti rezultat. |
| 107-05 | Raspored i Paketi uz „Sve igre“: jedna tablica iz `admin_vorrat`, pojedinosti igre na klik (`IgreSazetak.tsx`). |
| 107-06 | Partneri: otvorene samo igre sa zakupom i igra iz zaglavlja; ostale na gumb „Pokaži sve igre“. „+“ vodi u Novi zakup s igrom, vozilom i tjednom. |
| 107-07 | Prekid nakon 8 s: poruka na jeziku admina i traka „Pokušaj ponovno“ na svakoj stranici. „Odgovori dana“ bez igre traži da se igra izabere (izbornik na stranici). |
| 107-08 | Nazivi igara na jednom mjestu (`lib/igre.tsx`): zemlja na jeziku admina + šifra, redoslijed KO, IR, nacionalne. |
| 107-09 | Jedan izbornik karte s poljem za upis (`KartaIzbor.tsx`) na svih pet mjesta; izbor se pamti, igra u zaglavlju postavlja i kartu. |
| 107-10 | Čarobnjaci liga: KO 8, IR 9, nacionalne 8 koraka. Izvori, odobrenje i razlikovne riječi su jedan korak; rute su sažetak. Fale li tekstovi kolodvora, korak Karta ima ⚠️; uvjet za aktiviranje ostao je isti. |
| 107-11 | Novi zakup bez unaprijed izabrane igre i bez preuranjenih ✅; Nova karta pokazuje jedan obrazac; zone počinju Europom; `admin_duel_stanje` čita pitanja jednom umjesto tri puta; čarobnjak lige učitava usporedno. |
| 107-12 | 19 tekstova dobilo je hr i en prijevod. Nazivi jezika na svom jeziku. |
| 107-13 | Pravila: kazalo sa strane u šest skupina, označen odjeljak na zaslonu. |
| 107-14 | Nova kartica Rad › Pretplate i povrati (`/betrieb/abos/`) s brojem otvorenih; Sustav je samo tehnika. |
| 107-15 | Glavna mjesta prema P6; drugdje sažetak i gumb „Otvori: …“. Pravila rute uređuju se samo u Karte › Mreža. |
| 107-16 | Pomoć počinje kazalom „Gdje se što mijenja“ (54 pojma, `lib/kazalo.ts`); isto traži polje u zaglavlju (Ctrl+K). |
| 107-17 | 1, 2 tekstovi ispravljeni; 3 Izdanja pokazuju starost snimke (upozorenje nakon 7 dana); 4 popis izvora na klik; 5 Vožnja po 100 pitanja; 6 bez izmjene – „još nikad“ je točno, prvi dan igre je 16. 12., pa do oko 1. 1. nema što brisati; 7 radi Krešimir. |

**Promjene ponašanja koje treba znati**
- Nacionalne lige više nemaju poseban izbornik „IR liga“; zemlja se bira u zajedničkom izborniku karte.
- „Obriši rute“, ručna ruta i popis ruta su samo u Karte › Rute, ne više u čarobnjacima.
- Za Maltu, Island i Luksemburg nema gumba „Nova ruta“ (ručna): ruta bi se spremila karti IR lige, a ne zemlji. „Složi rute“ radi.
- Stare poveznice na broj koraka čarobnjaka lige (`?korak=N`) sada otvaraju drugi korak.

**Provjereno:** tipovi (`tsc`) u adminu i igri bez greške; sve funkcije i tekstovi su u bazi; traženje isprobano na hrvatskim tekstovima za „pretplata“, „nadimak“, „kolodvor“, „raspored“, „zakup“ – prvi pogodak je prava stranica.
**Objava i proba:** build, objavu i probu u pregledniku napravio je Krešimir 27. 12. 2026. – u redu. Brzina nakon objave nije posebno izmjerena.

**Objava (Krešimir):** build i objava admina. `web/lib/texte.ts` ima dvije nove funkcije koje koristi samo admin; igru zbog ovog sprinta ne treba objavljivati.

**Proba nakon objave**
1. Sadržaj › Pitanja i Jezici › Jezici u igri se otvaraju; „Danas“ pokazuje današnji datum i nema lažne uzbune.
2. Izbornik igre u zaglavlju: Europe na vrhu, zatim IR, zatim zemlje po nazivu.
3. Ctrl+K, „nadimak“, Enter → Rad › Pravila, odjeljak Nadimci.
4. Karte › Mreža: izaberi AT, zatim Karte › Rute i Nacionalne lige – ostaje AT.
5. Partneri › „+“ → Novi zakup s popunjenom igrom, vozilom i tjednom (ne spremati).

## Odluke Krešimira (27. 12. 2026)

| # | Pitanje | Odluka |
|---|---|---|
| P1 | „Danas“ (107-03): kako se snimka osvježava? | poslovi uživo; brojke se same osvježe pri otvaranju kad je snimka starija od 6 sati; gumb ostaje |
| P2 | Raspored i Paketi uz „Sve igre“ (107-05) | sažeta tablica, pojedinosti igre na klik |
| P3 | Naziv nacionalne igre (107-08) | naziv zemlje na jeziku sučelja admina (hrvatski); samo prikaz u adminu, baza se ne mijenja |
| P4 | Rad › Pravila (107-13) | kazalo sa strane, stranica ostaje jedna |
| P5 | Pretplate i povrati (107-14) | nova kartica u području Rad |
| P6 | Dvostruka mjesta (107-15) | Rute → Karte › Rute; Paketi → Sadržaj › Paketi; Raspored → Čarobnjaci › Raspored; Zakup → kartica Novi zakup; Pravila rute → Karte › Mreža; drugdje sažetak i poveznica |

## Što nije pregledano

- Spremanje, brisanje i svi gumbi koji nešto mijenjaju (pregled je samo čitao).
- Čarobnjaci KO i nacionalne lige korak po korak (pregledan je popis koraka i prvi korak; svih 11 koraka otvoreno je samo za IR-DACH).
- Stranice s izabranom jednom igrom u zaglavlju (sve je gledano uz „Sve igre“).
- Kartica igrača (Igrači › Traži → rezultat), AI provjera u Moderaciji, izvozi CSV i PDF.
- Mobilni prikaz (namjerno).

## Stanje provedbe

| Podsprint | Stanje | Datum |
|---|---|---|
| 107-01 … 107-17 | **gotovo** – kod, SQL, objava i proba | 27. 12. 2026 |
