# Sprint 90 – Sučelje prije onboardinga: Putnik, Statistika, tri vožnje dana, izgled po zemlji

Složeno 12. 12. 2026 (Claude Code + Kresimir). Status: **plan s odlukama – ništa izvedeno. Izvodi Opus 5.5 (Claude Code), podsprint po podsprint.**
Zahtjev Kresimira: „Putnika treba reorganizirati, jako je nepregledno; statistiku izvući kao posebnu opciju koja se otvara iz igre (kao što smo
vožnje maknuli s izbornika); prođi cijelo sučelje; vodi računa o Interrailu.“
Veze: `Sprint-87/` (Vožnja na tri razine: zajednička - Interrail - nacionalna, 6 pitanja svaka, 27 IR regija), `Sprint-88/` (onboarding – zadnji, na
ovom sučelju), `Done/Sprint-83/` (4 gumba), `Done/Sprint-84/` (jezik slijedi zemlju), `Done/Sprint-86/` (pozadina D), `Done/Sprint-89/` (zastave, Moje igre).

---

## 0. Za izvođača (Opus 5.5) – pročitaj prije prvog podsprinta

1. **Pravila projekta:** `B_App/CLAUDE.md` (cijeli) i `CLAUDE.md` u korijenu. Komunikacija s Kresimirom na hrvatskom, kratko i jasno.
2. **Jedan podsprint = jedna cjelina koja radi.** Redom 90-01 → 90-16. Nakon svakog: upiši na dno ovog dokumenta odjeljak „Izvedeno 90-NN“
   (što je promijenjeno, koje datoteke, što Kresimir treba pokrenuti i provjeriti) i ažuriraj redak 90 u `A_Doku/AC_Sprint/README.md`. Zatim stani i javi.
3. **Git samo čitanje** (commit / push radi Kresimir). **Build i deploy pokreće Kresimir** (`web` `npm run build` → `worker` `npm run deploy` →
   `admin-app` `npm run build` + `npx wrangler@4 deploy`). Ti provjeravaš: `npx tsc --noEmit -p .` u `web`, `worker`, `admin-app` i `npm run texte:pruefen` u `web`.
4. **Tekstovi nikad u kodu.** Novi ključ: `web/texte/de-DE.json` (admin: `web/texte-admin/de-DE.json`) + SQL u `B_App/supabase/migrations/`
   s upisom u `ui_texte` za **de-DE (qa 'quelle'), en-GB i hr-HR (qa 'import')**, `on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert`
   (uzor: `migrations/Done/20261212540000_sprint89_texte.sql`). Novi tekstovi **najkraći mogući**. **Postojeće tekstove ne mijenjaj** (skraćuje ih druga sesija).
5. **SQL:** datoteka u `migrations/` → izvedi sam `npx supabase db query --remote --yes -f <datoteka>` (iz `B_App`) → provjeri upitom → premjesti u `migrations/Done/`.
   Tuđe SQL datoteke u `migrations/` ne diraj. Veće funkcije prije izmjene pročitaj iz baze (`pg_get_functiondef`), ne iz starih migracija.
6. **Bez rezerve koja skriva nedostatak:** nema ikone / slike / podatka → ne pokazuj ništa (nikad emoji ili zamjenski tekst).
7. **Admin je alat:** vizualno ostaje kakav jest; dodaju se samo funkcije u postojećem stilu.
8. Datoteke imaju različite krajeve redaka (CRLF / LF) – uređuj alatom Edit, ne `sed`-om preko više redaka.
9. Sve što igrač vidi mora raditi na 320 / 375 / 430 px i na računalu, svijetlo i tamno. Ništa ne smije ovisiti o broju igara (danas 7, s Interrailom 40 +).
10. Ako nešto u ovom dokumentu ne odgovara kodu – vrijedi kod; zapiši razliku u „Izvedeno“ i nastavi. Odluke koje ovdje nisu zapisane ne donosi sam – pitaj Kresimira.

---

## 1. Nalazi pregleda (12. 12.)

- **Zaglavlje:** logo - 4 gumba - 3 zastave + ▾ - ❓ - 👤 - 🔊. 🔊 je i u Putniku.
- **Heute prije vožnje:** red „moje igre“ ponavlja zastave iz zaglavlja; igrač ne vidi što je danas odvozio, a što nije.
- **Heute nakon vožnje (Tagesbilanz):** na dnu gumbi **svih** ostalih igara; „sljedeća vožnja“ nije istaknuta.
- **Putnik:** 12 blokova bez reda – pomiješano *tko sam* (ime, zavičaj, račun), *postavke*, *moj napredak* (bodovi, postignuća, statistika, dnevnik, karta)
  i *valuta* (vozne karte). Do Statistike vodi 8 pločica s istim ciljem; kalendar i pločice ponavljaju Statistiku; gumbi svih igara.
  „Postavke jezika“ sadrže samo materinji jezik za Lernen.
- **Statistika:** dobra, ali skrivena iza pločica u Putniku.
- **Interrail (87):** tri vožnje dnevno; svaka IR regija vlastita igra i karta → popisi svih igara ne mogu ostati; IR regija i zajednička vožnja nemaju zastavu;
  Erfolg „sve lige u jednom danu“ postaje neostvariv; duel ostaje jezično podijeljen.

## 2. Odluke Kresimira (12. 12. 2026)

| # | Odluka |
|---|---|
| O1 | Stranica napretka zove se **Statistika**. |
| O2 | **Vozne karte:** jedan redak u Putniku + stanje u Duelu (tamo se troše). |
| O3 | **Jezik duela = jezik sučelja igrača**, ne zemlja ni karta. (Posljedica: tko otvori vožnju druge zemlje, ima njezino sučelje – i duel na tom jeziku, dok je tamo.) |
| O4 | **Pozadina zemlje svugdje** – na svim prikazima, prema zemlji (igri) koju je igrač izabrao. |
| O5 | **Putnik bez kalendara** – putni dnevnik je u Statistici i nakon vožnje u „Više o danu“. |
| O6 | Claude smije preurediti i ostalo što poboljšava preglednost (točka 3 i podsprintovi niže). |

## 3. Ciljni raspored

**Zaglavlje:** logo - 4 gumba - znakovi mojih igara + ▾ - ❓ - 👤 (🔊 samo u Putniku).

**Heute:** „Danas“ – **tri kartice vožnji** (znak, naziv, stanje: nije vožena / rezultat ✓) → kartica dana i Abfahrt izabrane vožnje.
Nakon vožnje: rezultat → **„Sljedeća vožnja: …“** (dok ima neodvoženih) → Duel → „Više o danu“ (s ulazom u Statistiku i Putni dnevnik).

**Putnik (👤) – tko sam i postavke, 6 blokova:**
1. **Moje igre** (tri; kasnije tri razine)
2. **Moj napredak** – 5 redaka s jednom brojkom i strelicom: Postignuća i bodovi - Statistika - Putni dnevnik - Moja karta - Putovanja (Reisen)
3. **Vozne karte** – jedan redak (stanje + Detalji)
4. **Profil** – nadimak, vidljivost, matični kolodvor / mjesto
5. **Postavke** – tamno, zvuk, animacija
6. **Račun i pretplata** – stanje pretplate + gumb (dijalog kao danas)

**Statistika – vlastita stranica** s karticama: Pregled - Putni dnevnik - Karta - Znanje - Duel; izbor igre znakovima mojih igara.
Otvara se **iz igre** (nakon vožnje, iz Duela) i iz Putnika; nije u navigaciji.

---

## 4. Podsprintovi

### A – Putnik

#### 90-01 Putnik: novi raspored (6 blokova)
- **Datoteke:** `web/components/Fahrgast.tsx` (`FahrgastAnsicht`, `EinstellungenZeile`, `SpracheTeil`, `NameTeil`, `OnlineSchalter`, `PrivatSchalter`, `HeimatTeil`,
  `FahrtenTeil`, `BilanzTeil`, `KontoDialog`), `FahrgastKarten.tsx` (`AboKarte`, `MeldungenKarte`), `Erfolge.tsx` (`ErfolgeTeil karte`), `Fahrscheine.tsx` (`FahrgastFahrscheine`).
- **Što:** složi stranicu redom iz točke 3. Svaki blok = `kasten` s kratkim naslovom (`h2.abschnitt-titel`), isti razmak. Zadrži `id="fg-…"` skokove
  (`Konto.tsx` `bereichZeigen`: `sprache`, `erfolge`, `name`, `heimat`, `fahrscheine`).
- **Izlazi iz Putnika (seli u 90-04 … 90-06, do tada privremeno ostaje ispod bloka 6 pod naslovom Statistika):** gumbi svih igara, kalendar (`Fahrtenbuch`), 10 pločica (`BilanzTeil`),
  poveznice „Puna statistika“ / „Cijeli putni dnevnik“ u `AboKarte`.
- **Profil (blok 4):** `NameTeil` + oba prekidača + `HeimatTeil` u jednom okviru; sklopljeno prikazuje trenutne vrijednosti (nadimak, mjesto), dodir otvara uređivanje (gumb sa stanjem, ne `<details>` – iPhone).
- **Račun i pretplata (blok 6):** jedan okvir – stanje (`AboKarte` bez poveznica) + gumb „Račun i pretplata“ (postojeći `KontoDialog`); gumb iz retka naslova stranice se uklanja (ime igrača ostaje).
- **Provjera:** Putnik na 375 px stane u ~2 ekrana; svi `bereichZeigen(...)` skokovi i dalje rade (pretraži pozive u `web/components`).

#### 90-02 Blok „Moj napredak“
- **Što:** popis od 5 redaka (gumb preko cijele širine: naziv lijevo, jedna brojka desno, „›“):
  1. Postignuća i bodovi – „{bodovi} · razina {n}“ → `erfolgeOeffnen("erfolge")`
  2. Statistika – broj službenih vožnji → `statistikOeffnen()`
  3. Putni dnevnik – datum zadnje vožnje → Statistika, kartica Putni dnevnik (nakon 90-05; do tada postojeći skok)
  4. Moja karta – „{n} %“ osvojeno u izabranoj igri → prikaz karte (nakon 90-05 kartica Karta)
  5. Putovanja → `reisenUrl()` (poveznica na Worker; bez brojke)
- Brojke iz podataka koje Putnik već učitava (`meineFahrten`, `meinFortschritt` u `ErfolgeTeil`, `bilanz()`); bez novih poziva ako je moguće. Bez brojke (još nema vožnji) → redak bez brojke.
- Kartice „bodovi i razina“ i „Postignuća“ na vrhu Putnika zamjenjuje redak 1.
- **Tekstovi:** `fahrgast.napredak` (naslov bloka), nazivi redaka – koristi postojeće ključeve gdje postoje (`pfad.statistik`, `navi.reisen`, `pfad.deine_karte` …).

#### 90-03 Postavke i Lernen
- **Materinji jezik seli u Lernen:** izbor (`mutterspracheGesetzt` / `mutterspracheSetzen`, `lib/lernen.ts`) na vrh `web/components/lernen/Uebersicht.tsx`
  (ili zaglavlje `Lernen.tsx`) kao mali izbornik „učim s: …“; iz Putnika izlazi cijeli `<details className="fg-sprache-mehr">`.
- **Postavke (blok 5):** tamno, zvuk, animacija u jednom redu (postojeći `ThemeSchalter text`, `KlangSchalter text`, `AnimacijaSchalter` – ujednači izgled prekidača).
  U Švicarskoj (igra s više jezika) ovdje ostaje i izbor jezika `<SprachKnopf feld />`.
- **🔊 izlazi iz zaglavlja:** `Teile.tsx` `Kopf`, `spiel/Teile.tsx` `SpielKopf`, Worker `seiten.ts` (gumb `#klang` i njegov dio skripte).
- **Dno Putnika:** `MehrTeil` – alati testera samo za testere (već jest); „Sponsor werden“ (`WerbenZeile`) u podnožje (`Fuss`).

### B – Statistika

#### 90-04 Stranica Statistika s karticama i izborom igre
- **Datoteke:** `web/components/Statistik.tsx` (`StatistikAnsicht`, `StatistikTeil`, `statistikOeffnen`, `Abschnitt`), `Navi.tsx` (`Ansicht`).
- **Što:** na vrhu stranice **izbor igre** – znakovi `meineSpiele()` + (ako igrač ima vožnje u drugim igrama: `s.spiele`) izbornik „ostale“; „sve“ ostaje kao prva opcija.
  Ispod **kartice** (tabovi, jedan vidljiv): **Pregled** (današnje pločice + nizovi + radar) - **Putni dnevnik** - **Karta** - **Znanje** (znanje + odgovori) - **Duel**.
  Postojeći odjeljci se raspoređuju po karticama, sadržaj se ne mijenja. `statistikOeffnen(abschnitt, spiel)` i dalje radi (odjeljak → kartica + skok).
- Adresa: `?ansicht=statistik&tab=…` (povijest preglednika kao ostali prikazi u `Spiel.tsx`).
- **Provjera:** svi dosadašnji ulazi (`statistikOeffnen("fahrten" | "beste" | "karte" | "serien" | "blitz" | "verlauf" | "wissen" | "antworten" | "duell")`) otvaraju pravu karticu.

#### 90-05 Putni dnevnik i karta sele u Statistiku
- **Putni dnevnik:** `Fahrtenbuch` (`web/components/Fahrtenbuch.tsx`, props `liste`, `archiv`, `spiel`) + priprema podataka iz `Fahrgast.tsx` (`fahrtZeilen`, `FahrtenTeil`)
  → kartica Putni dnevnik. `fahrtenbuchOeffnen(d, spiel)` (Fahrgast.tsx) i `fahrtenbuchZeigen` (FahrgastKarten.tsx) sada otvaraju Statistiku na toj kartici i danu
  (Sprint 58: kraj vožnje otvara dnevnik – mora i dalje raditi). Pravo na arhivu (`meinArchiv`) kao danas.
- **Karta:** `KarteAnsicht` (`Ansichten.tsx`, prikaz `karte`) → kartica Karta; `?ansicht=karte` i događaj `ANSICHT_EVENT "karte"` preusmjeri na Statistiku › Karta.
- **Moje prijave odgovora** (`MeldungenKarte`) → kartica Znanje, ispod odjeljka Odgovori.
- Iz Putnika se uklanja privremeni dio iz 90-01 (gumbi igara, kalendar, pločice).

#### 90-06 Ulazi u Statistiku iz igre
- **Tagesbilanz** (`web/components/spiel/Tagesbilanz.tsx`, „Više o danu“): dva jasna retka – „Statistika ›“ i „Putni dnevnik ›“ (današnji dan izabran); postojeće sitne poveznice na statistiku zamijeni njima.
- **Kartica rezultata** dana: postotak vodi na Statistiku › Pregled.
- **Duel:** postojeća poveznica (`Duell.tsx`, `statistikOeffnen("duell")`) ostaje.
- Putnik › Moj napredak (90-02) pokazuje na nove kartice.

### C – Heute: tri vožnje dana

#### 90-07 Kartice vožnji umjesto reda gumba
- **Datoteke:** `web/components/LigaWahl.tsx` (`LigaLeiste`), `spiel/Partie.tsx` (faza `start`), CSS.
- **Što:** tri kartice u jednom redu (na 320 px i dalje tri, uže): znak igre (zastava), kratki naziv, stanje dana – „–“ (nije vožena) ili „83 % ✓“.
  Izabrana kartica istaknuta; dodir = `LIGA_EVENT`. Ispod: „Izaberi svoje igre“ (`fahrgastOeffnen("sprache")`).
  Izvor: `meineSpiele()`; trenutna igra izvan mojih triju → četvrta kartica (kao danas).
- Stanje dana: lokalno (`heuteGespielt`) + server (`meineFahrten()`, današnji datum, `hin_result`) – postotak iz rezultata vožnje (`Ende`), isti izračun kao kartica rezultata.
- Naslov iznad: „{n} / 3“ danas odvoženo.
- **Priprema za 87-09:** kartica čita neobvezno polje `info.razina` (`zajednicko` | `ir` | `nac`) iz `igre.json`; ako postoji, kartice se slažu tim redom i nose naziv razine
  (tekstovi `razina.zajednicko`, `razina.ir`, `razina.nac` – dodaj ih sada). Polje puni Sprint 87 – ovdje se samo čita.

#### 90-08 Nakon vožnje: „Sljedeća vožnja“
- **Datoteke:** `spiel/Tagesbilanz.tsx`, `LigaWahl.tsx` (`useOffeneLigenHeute`).
- **Što:** `useOffeneLigenHeute` vraća samo **moje igre** (ne sve). Odmah ispod kartice rezultata glavni gumb **„Sljedeća vožnja: {znak} {naziv}“** – prva neodvožena od mojih igara;
  kad su sve odvožene, gumb nestaje i glavni je „Pokreni duel“. Red gumba svih igara na dnu se uklanja; tri kartice iz 90-07 prikazuju se i na vrhu Tagesbilanza (stanje dana).
- **Provjera:** s tri igre – nakon prve vožnje gumb vodi u drugu, nakon treće ga nema; ponovna vožnja „iz zabave“ ne mijenja stanje.

### D – Priprema za mnogo igara (mora biti gotovo prije 87-09)

#### 90-09 Jezik duela = jezik sučelja igrača (O3)
- **Zatečeno:** `spieler_duell_jezik(user)` = `igre.jezik` igre iz `profiles.igra` (klijent je upisuje pri svakoj promjeni igre – `igraMerken` → `igra_setzen`).
  Za igru s jednim jezikom to je isto što i jezik sučelja; za igru s više jezika (CH danas, IR igre sutra) nije: Austrijanac u IR-DACH (osnovni jezik `de`) mora dobiti duel `at`.
- **Što (SQL):** `spieler_duell_jezik(user)` =
  1. jezik sadržaja igrača u njegovoj igri: `igra_jezik_za(profiles.igra, ui_sprache_von(user))` (jezik sučelja → naša oznaka);
  2. ta oznaka → **osnovni jezik izvora duela**: `zielgruppen.sprache` one skupine kojoj je oznaka osnovni ili dodatni jezik (`dodatni_jezici`) i koja ima aktivna duel-pitanja
     (chf → chd; at → at; de → de);
  3. ako ništa – dosadašnje ponašanje.
  Prije izmjene pročitaj iz baze: `spieler_duell_jezik`, `igra_jezik_za`, `igra_jezici`, `ui_sprache_von`, `duell_zielgruppe_pruefen`, `duell_suchen`, `duell_quelle_jezik`.
  Provjeri upitom da za sve današnje profile funkcija vraća isto kao prije (ponašanje se danas ne smije promijeniti).
- **Igra:** u Duelu (ekran pokretanja) mali redak „Duel: {zastava} {jezik}“ – igrač vidi na kojem jeziku igra (tekst `duell.jezik`).
- **Provjera:** proba u transakciji s `rollback` (uzor: Sprint 85 – postavljanje `request.jwt.claims`): profil s igrom CH i sučeljem fr-CH → `chd`; DE → `de`; AT → `at`.

#### 90-10 Znak igre (za IR regije i zajedničku vožnju)
- **Zašto:** zastava postoji samo za državu. IR regija i zajednička vožnja trebaju vlastiti znak; bez znaka se ne pokazuje ništa.
- **Baza:** `igre.znak text` (null = zastava iz jezika sučelja igre kao danas; inače ime datoteke); bucket `znakovi` (`<znak>.webp`, uzor `kategorien` –
  `migrations/Done/20261212400000_sprint82_01_kategorien.sql`); `igre_liste()` dodaje `znak`. Worker: `BILD` + `znakovi` (`worker/src/index.ts`).
- **Igra:** komponenta `SpielZnak` (zastava-emoji iz `flagge()` ili `<img src="/znakovi/<znak>.webp">`; greška učitavanja → ništa) – zamijeni sva mjesta `flagge(s.sprache)` za igre
  (`Teile.tsx` `SpielFlaggen`, `LigaWahl.tsx`, `Fahrgast.tsx` `SpracheTeil`, Statistika, Tagesbilanz).
- **Admin:** Igre i karte › igra – polje znak + `BildHochladen bucket="znakovi"` (proširi tip).
- **Ikone (kasnije, Kresimir 12. 12.):** `zajednicko` + 27 IR regija u stilu ikona kategorija (512 px, WebP, bez teksta i zastava). Zasad se ne izrađuju u Blenderu –
  Kresimir šalje prompt ChatGPT-u i Geminiju: **`90-10_Prompt_ikone_Interrail_chatgpt_gemini.md`** (ova mapa; popis zemalja po regiji i prijedlog motiva).
  Imena datoteka = vrijednost `igre.znak` (`zajednicko`, `ir-dach` …). Ovaj podsprint radi samo mehanizam (baza, Worker, igra, admin); dok ikone nema, IR igra nema znak (ne pokazuje se ništa).

#### 90-11 Popisi igara po skupinama
- **Što:** nigdje više „sve igre u jednom redu“. Izbornik ▾ u zaglavlju (`Teile.tsx` `SpielFlaggen`), „dodaj igru“ u Putniku (`SpracheTeil`) i „ostale“ u Statistici:
  `<optgroup>` **Moje** - **Interrail** - **Zemlje** (po `info.razina`; bez polja sve su Zemlje), unutar skupine abecedno po nazivu na jeziku sučelja.
- Pretraži `LIGEN.map`, `LIGEN.filter`, `alleSpiele()`, `SPIELE` u `web/components` – svako mjesto koje crta sve igre mora biti izbornik po skupinama ili samo moje igre.
- **Moje igre na serveru:** zadane tri igre danas postoje samo u pregledniku (`lib/liga.ts` `standardSpiele`). Kad igrač s računom nema `profiles.spiele`, upiši mu zadane
  (`sprachenEinstellen`) pri prvom učitavanju – da server (`meine_spiele`, Erfolgi, 90-12) vidi iste tri.

#### 90-12 Erfolgi i mnogo igara
- **Großer Tag** (`grosser_tag`: „An einem Tag alle Ligen gefahren“) – uvjet postaje „sve moje vožnje dana“ (igre iz `meine_spiele(user)`, najmanje 2).
  Funkcije: `fortschritt_fahrt`, `fortschritt_berechnen` (pročitaj iz baze). Tekst Erfolga je sadržaj (`erfolg_familien` / `erfolg_texte`) – novi tekst de / en / hr u SQL-u, ostali jezici kroz Übersetzung.
- **Regio-Reisender** (`regio_ligen`; Regio lige ukinute u Sprintu 60): ako ga nitko nije osvojio (`erfolg_stufen_erreicht`) → `aktiv = false`; inače ostaje (pravilo: osvojeno ostaje).
- Pregledaj ostale Erfolge s „alle Ligen“ / brojem igara u uvjetu i zapiši nalaz; ne mijenjaj pragove bez Kresimira.

### E – Izgled po zemlji

#### 90-13 Pozadina zemlje na svim prikazima (O4)
- **Zatečeno:** `web/components/Pozadina.tsx` se prikazuje samo na Heute i Putniku (`Spiel.tsx`).
- **Što:** pozadina na **svim** prikazima (Freunde, Duel, Statistika, Postignuća, Lernen, ❓) – uvijek zemlja izabrane igre. Mala karta s vožnjom dana (sloj 2) samo na Heute;
  drugdje mreža + krajolik. Kartice i okviri s tekstom neprozirni (provjeri `.kasten`, `.duell`, `.duell-frage`, popise) – tekst nikad izravno na krajoliku; kontrast ≥ 4,5 : 1 svijetlo i tamno.
- **Animacija zemlje ostaje uvijek** (Kresimir 12. 12.: „vrati animaciju zemlje“) – i za vrijeme pitanja (vožnja, duel, Skretnica) pozadina je cijela:
  mreža, karta s točkicom i krajolik. Ništa se ne skriva; gasi je samo prekidač „Animation“ u Putniku ili postavka sustava.
- **Provjera:** svaki prikaz na 375 px i računalu, obje teme; ništa ne prekriva navigaciju dolje.

#### 90-14 Naglasak u boji zemlje
- **Što:** boje karte (`karte.farben` – `pozadinaLaden`) kao CSS varijable na razini stranice (`--land-a`, `--land-b`, `--land-c`); upotreba na **malo** mjesta:
  rub izabrane kartice vožnje (90-07), tanka crta na vrhu kartice dana, aktivni znak igre u zaglavlju. Gumbi radnji (žuti Abfahrt, zeleni) ostaju isti u svim zemljama.
- Bez boje u bazi → bez naglaska (bez zamjenske boje).

#### 90-15 Stranice Workera jednake igri
- **Zaglavlje Workera** (`worker/src/seiten.ts` `rahmen`): znakovi mojih igara kao poveznice (iz kolačića / `localStorage` kao pozadina – `wieweit:eigene_igra`, profil se ne čita);
  bez 🔊 (90-03); isti naglasak (90-14) – varijable se spremaju uz spremljenu pozadinu (`wieweit:pozadina:<KARTA>`).
- **Provjera:** prijelaz igra → Reisen → kolodvor → igra unutar jedne zemlje bez vidljive promjene (zaglavlje, pozadina, boje).

### F – Završetak

#### 90-16 Čišćenje i pregled
- Popis ključeva teksta koji se više ne koriste (npr. `fahrgast.meine_spiele`, `tipp.meine_spiele`, pločice Putnika) – samo popis u „Izvedeno“; iz baze se ne briše bez Kresimira.
- `B_App/CLAUDE.md`: kratak odlomak „Sučelje (Sprint 90)“ – raspored Putnika, Statistika kao stranica, tri vožnje, znak igre, jezik duela.
- Pregled svih prikaza na 320 / 375 / 430 px i računalu, svijetlo i tamno, hr / de / en + Švicarska (tri jezika); popis nalaza Kresimiru.
- `Sprint-88/88_Sprint_Onboarding.md`: uskladi tijek s novim sučeljem (zemlja i tri vožnje → prva vožnja → rezultat → „Sljedeća vožnja“ → Duel i Skretnica → Putnik › Moj napredak);
  ❓ postaje „Kako se igra“ (ponovi vodič + kratka pravila). Samo dokument – izvedba je Sprint 88.

---

## 5. Redoslijed i ovisnosti

`90-01 → 90-02 → 90-03` (Putnik) → `90-04 → 90-05 → 90-06` (Statistika) → `90-07 → 90-08` (Heute) → `90-09 … 90-12` (mnogo igara) → `90-13 → 90-14 → 90-15` (izgled) → `90-16`.
- 90-09 … 90-12 moraju biti gotovi prije **87-09** (tri vožnje u igri). Ikone za 90-10 dolaze kasnije (ChatGPT / Gemini, prompt u ovoj mapi) – ne blokiraju izvedbu.
- 90-07 i 90-11 čitaju `info.razina`, koje uvodi Sprint 87 (87-07) – do tada rade s današnjim igrama.
- Sprint 88 (onboarding) nakon 90-16.

## 6. Što se ne dira

- Admin vizualno; tok vožnje (pitanja, karta, vozila); Freunde, Duel i Skretnica (osim retka o jeziku i pozadine); Lernen (osim izbora materinjeg jezika).
- Postojeći tekstovi sučelja (skraćuje ih druga sesija); sadržaj (pitanja, odgovori, prijevodi).

---

## Izvedeno

### 90-01 Putnik: novi raspored (12. 12. 2026) ✅ kod + tekstovi u bazi; čeka build igre

- `web/components/Fahrgast.tsx`: Putnik u 6 blokova, svaki `FgBlock` (h2.abschnitt-titel + sadržaj, isti razmak):
  1 **Moje igre** (`SpracheTeil`, ⓘ u naslovu bloka) · 2 **Moj napredak** (`ErfolgeTeil karte` – retke donosi 90-02) · 3 **Vozne karte** (`FahrgastFahrscheine`) ·
  4 **Profil** (`ProfilBlock`: sklopljeno nadimak + zavičaj, gumb „Ändern“ otvara ime, oba prekidača i zavičaj) · 5 **Postavke** (`EinstellungenZeile`) ·
  6 **Konto & Abo** (`AboKarte ohneLinks` + gumb koji otvara postojeći `KontoDialog`).
- Gumb „Konto & Abo“ iz retka naslova uklonjen (ime igrača ostaje). Lokalni prototip (bez servera) nepromijenjen.
- **Privremeno** ispod bloka 6 pod naslovom „Statistik“: gumbi igara + putni dnevnik + pločice (`FahrtenTeil`) i prijave odgovora (`MeldungenKarte`) – sele u 90-04 / 90-05.
- Skokovi `bereichZeigen`: `fg-sprache`, `fg-erfolge`, `fg-fahrscheine`, `fg-fahrtenbuch`, `fg-bilanz` i dalje postoje; `fg-name` / `fg-heimat` su na sklopljenom
  Profilu (otvoreno: na poljima). Nema poziva `fahrgastOeffnen("name" | "heimat")` u kodu – samo adresa `?bereich=`.
- `FahrgastKarten.tsx` `AboKarte`: prop `ohneLinks`. CSS: `.fg-block`, `.fg-profil-kopf`, `.fg-profil-werte` (`globals.css`, uz ostala pravila Putnika).
- Tekstovi (de / en / hr, `Done/20261212640000_sprint90_01_texte.sql`): `fahrgast.napredak`, `fahrgast.profil`, `fahrgast.profil_aendern`, `fahrgast.postavke`
  (postojeći: `fahrgast.moje_igre`, `fahrscheine.titel`, `fahrgast.konto_abo`, `pfad.statistik`).
- Provjera: `tsc` (web) bez grešaka; `texte:pruefen` bez novih nalaza. Izgled na 320 / 375 / 430 px nije provjeren u pregledniku – Kresimir nakon builda.

**Za Kresimira:** `web` `npm run build` → `worker` `npm run deploy`; pogledati Putnik na mobitelu (6 blokova, Profil „Ändern“).

### 90-02 Blok „Moj napredak“ (12. 12. 2026) ✅ kod + tekstovi u bazi; čeka build igre

- `Fahrgast.tsx` `NapredakBlock` zamjenjuje kartice bodova i Erfolga (`ErfolgeTeil karte`) u bloku 2: pet redaka (`.fg-np-zeile`, naziv - brojka - ›):
  **Erfolge & Punkte** („{n} Punkte · Stufe {nr}“ iz `mein_fortschritt` → `erfolgeOeffnen("erfolge")`) · **Statistik** (broj službenih vožnji → `statistikOeffnen()`) ·
  **Fahrtenbuch** (datum zadnje vožnje → do 90-05 skok na privremeni dnevnik ispod) · **Deine Karte** („{n} %“ izabrane igre, `bilanz` → prikaz karte) · **Reisen** (`reisenUrl`, bez brojke).
- Bez podatka redak nema brojke. Odabir značaka (Abzeichen) ostaje na stranici Erfolge.
- Tekstovi: `fahrgast.np_erfolge`, `fahrgast.np_dnevnik` (de / en / hr, `Done/20261212690000_sprint90_02_texte.sql`); ostali postojeći (`pfad.statistik`, `pfad.deine_karte`, `navi.reisen`).

### 90-03 Postavke i Lernen (12. 12. 2026) ✅ kod; čeka build igre i deploy Workera

- **Materinji jezik u Lernenu:** `Lernen.tsx` drži izbor u stanju (`mutterWahl`, `mutterspracheSetzen`), `lernen/Uebersicht.tsx` ima izbornik iznad „Ich lerne“
  (jezici Lernena + „Wie die Oberfläche (…)“, ⓘ; postojeći tekstovi `fahrgast.muttersprache`, `fahrgast.mutter_wie_ui`, `tipp.muttersprache`). Iz Putnika izlazi cijeli `<details>`.
- **Postavke (blok 5):** jezik (samo zemlja s više jezika) + tri jednaka gumba-prekidača: Dunkel - Ton - Animation (`AnimacijaSchalter` sada `knopf schalter` kao ostala dva).
- **🔊 izlazi iz zaglavlja:** `Teile.tsx` `Kopf`, `spiel/Teile.tsx` `SpielKopf`, Worker `seiten.ts` (gumb `#klang` i dio skripte).
- **„Sponsor werden“** iz dna Putnika (`MehrTeil` › `WerbenZeile`, uklonjena) u podnožje `Fuss` (poveznica uz Impressum - Datenschutz, samo kad igra ima kontakt za partnere).
  Alati testera u `MehrTeil` ostaju samo za testere (kao i dosad).
- Neiskorišteni ključevi (za 90-16): `fahrgast.sprache_mehr`, `mehr.werben`.

### 90-04 Stranica Statistika s karticama (12. 12. 2026) ✅ kod + tekst u bazi; čeka build igre

- `Statistik.tsx`: kartice **Überblick - Fahrtenbuch - Karte - Wissen - Duell** (`st-tabs`, jedna vidljiva; nazivi iz postojećih ključeva `stat2.s_*`, `fahrgast.np_dnevnik`).
  Odjeljci → kartice (`TAB_VON`): Überblick = pločice + Verlauf + Serien + Geblitzt; Fahrtenbuch = Fahrten + Beste Fahrten; Karte = Karte; Wissen = Wissen + Antworten; Duell = Duell.
  Sadržaj odjeljaka nepromijenjen; odjeljak se crta samo na svojoj kartici (`TabKontext` u `Abschnitt`). Otvaranje kartice otvara i njezine odjeljke.
- `statistikOeffnen(odjeljak, igra)` radi kao i dosad: odjeljak → njegova kartica + skok; pločice Pregleda vode na karticu odjeljka.
- Adresa `?ansicht=statistik&tab=…` (replaceState – kartica ostaje nakon osvježavanja).
- **Izbor igre:** „Alle“ + moje igre (zastava + naziv, `meineSpiele()`) + izbornik **„Weitere Spiele“** za igre s vožnjama izvan mojih (`stat2.ostale`, de / en / hr).

### 90-05 Putni dnevnik i karta sele u Statistiku (12. 12. 2026) ✅ kod; čeka build igre

- **Putni dnevnik** = kartica Fahrtenbuch na vrhu (`st-kalender`, novi odjeljak `kalender` u `statistikOeffnen`): `Fahrtenbuch` s vožnjama izabrane igre (ili svih), pravo na arhivu
  (`meinArchiv`, osvježava se nakon Aboa / probe). **Gost** (bez statistike) i dalje vidi kalendar ispod poziva na prijavu.
- `fahrtenbuchOeffnen(d, igra)` (Statistik › Beste Fahrten) postavlja `?fahrt=` i otvara Statistiku na kartici Fahrtenbuch; stare poveznice `?ansicht=fahrgast&fahrt=…` također (`Spiel.tsx`).
  `FahrgastKarten.tsx` `fahrtenbuchZeigen` → Statistika. Napomena: poziv „kraj vožnje otvara dnevnik“ (Sprint 58) u kodu nije nađen – ne postoji više.
- **Karta:** `Ansichten.tsx` `KarteInhalt` (karta osvojenih polja + popis po pokrajinama, kao dosad – za aktivnu igru) na kartici Karte; `KarteAnsicht` (`?ansicht=karte`, `ANSICHT_EVENT "karte"`)
  preusmjerava na Statistiku › Karte (lokalni prototip bez servera zadržava staru stranicu). Gumb „Deine Karte“ u odjeljku Karte uklonjen (bio bi krug).
- **Moje prijave odgovora** (`MeldungenKarte`) na kartici Wissen, ispod odjeljka Antworten.
- **Putnik:** privremeni dio (gumbi igara, kalendar, 10 pločica, prijave) uklonjen; `FahrtenTeil`, `BilanzTeil` i učitavanje arhive iz `Fahrgast.tsx` obrisani (`bilanz` ostaje za „Deine Karte“ u Mom napretku).
  Moj napredak: Fahrtenbuch → `statistikOeffnen("kalender")`, Deine Karte → `statistikOeffnen("karte")`.
- Za pregled nakon builda: karta unutar stupca Statistike (prije zasebna stranica s kartom lijevo na računalu).
- Neiskorišteni ključevi (za 90-16): `fahrgast.liga_aria`, `stat.*` pločica Putnika ako se više nigdje ne koriste.

### 90-06 Ulazi u Statistiku iz igre (12. 12. 2026) ✅ kod; čeka build igre

- `spiel/Tagesbilanz.tsx` („Više o danu“): umjesto sitne poveznice dva retka kao u Mom napretku – **Statistik ›** (`statistikOeffnen("uebersicht", igra)`) i
  **Fahrtenbuch ›** (`fahrtenbuchOeffnen(datum vožnje, igra)` – otvara taj dan). CSS `.bilanz-statistik.fg-napredak`.
- **Kartica rezultata:** postotak je gumb (točkasto podcrtan) → Statistik › Überblick; ⓘ ostaje izvan gumba. Bez servera (lokalni prototip) samo broj.
- Duel (`Duell.tsx` → `statistikOeffnen("duell")`) nepromijenjen – otvara karticu Duell. Putnik › Moj napredak vodi na kartice (90-02 / 90-05).
- Neiskorišten ključ (za 90-16): `bilanz.statistik_link`.

### 90-17 Lernen: par „materinji jezik → jezik koji učim“ (12. 12. 2026, Kresimir: „Lernen smo zaboravili kod redizajna“) ✅ baza + kod; čeka build igre

- `lernen/Uebersicht.tsx`: na vrhu jedan redak (kartica) **[🇭🇷 Hrvatski ▾] → [🇩🇪 Deutsch ▾]** – lijevo materinji jezik (ⓘ), desno jezik koji se uči (bez materinjeg);
  zamjenjuje izbornik iz 90-03 i čipove „Ich lerne“. Na 320 px oba izbornika u istom retku (`.lernen-par`).
- Zastava = zemlja jezika sučelja tog jezika iz baze: nova funkcija `lern_sprachen_ui()` (`jezici.ui_sprache`, npr. hr → hr-HR, en → en-GB;
  `Done/20261212710000_sprint90_17_lern_sprachen_ui.sql`), `lib/lernenDaten.ts` `lernSprachenUi`. Jezik bez `ui_sprache` – bez zastave (ne zamjenska).
- Materinji jezik je sada izričit izbor (izbornik pokazuje stvarni jezik; zadano i dalje iz jezika sučelja dok igrač ne izabere).
- Ostatak Lernena u redizajnu: pozadina zemlje i na Lernenu dolazi s 90-13 (već u planu: „svi prikazi“).

### Odluka Kresimira 13. 12. 2026 – mala karta u pozadini samo tijekom vožnje ✅ kod; čeka build igre i Workera
„Mala karta s animacijom osvojenog koja se stalno vrti dolje lijevo nakon vožnje – to je bilo pogrešno. Ostaje samo dok se odgovara na pitanja vožnje,
kao mali distraktor i dekoracija. Kad je vožnja gotova, animacija je na glavnoj karti.“
- `lib/pozadina.ts`: `PozadinaFahrt.unterwegs` (faza nije `start` ni `ende`); `Partie.tsx` ga javlja; `Pozadina.tsx` crta sloj 2 samo uz `unterwegs`
  (uklonjena isprekidana cijela trasa nakon kraja i `.pz-trasa-sve`). Glavna karta nakon vožnje: postojeće ponavljanje vožnje u Tagesbilanzu (dva prolaza).
  Krajolik i boje i dalje prate zadnji kolodvor vlaka. Vrijedi i za 90-13 („mala karta samo na Heute“ → samo tijekom vožnje).

### Izvedeno 90-07 Kartice vožnji (13. 12. 2026) ✅ kod + tekstovi u bazi; čeka build igre
- `LigaWahl.tsx` `LigaLeiste`: tri kartice (grid, i na 320 px u redu) – zastava, kratki naziv (`landName(karta)`), stanje dana „–“ / „83 % ✓“ / „✓“;
  izabrana s rubom (`.fahrt-karte.an`); dodir = `LIGA_EVENT`; iznad „{n} / {m} heute gefahren“ (`liga.heute_stand`); ispod „Deine Spiele wählen“.
  Stanje: server `meineFahrten()` (današnja vožnja, `hin_result.proz`) ili lokalno `wieweit:<igra>:ergebnisse` (današnji dan igre).
- `SpielInfo.razina?` (`lib/typen.ts`) – ako postoji, kartice redom zajedničko → IR → zemlja s nazivom razine (`razina.zajednicko|ir|nac`). Worker `igre.json` polje još ne šalje (87-07 / 87-09).
- Stari `ChipLeiste` red na Heute uklonjen. Tekstovi: `Done/20261213140000_sprint90_07_texte.sql`.

### Izvedeno 90-08 Sljedeća vožnja (13. 12. 2026) ✅ kod + tekst u bazi; čeka build igre
- `useOffeneLigenHeute` vraća samo moje igre (bez trenutne). Tagesbilanz (`NochLust`): glavni gumb „Nächste Fahrt: {znak} {naziv}“ (prva neodvožena),
  „Pokreni duel“ tada sporedni (`DuellStartenKnopf haupt={false}`); kad su sve odvožene – samo duel kao glavni. Na starom danu („Natrag na danas“) gumba nema.
- Tri kartice (`LigaLeiste`) i na vrhu Tagesbilanza. Red gumba svih igara na dnu nije postojao (uklonjen ranije). Tekst `bilanz.naechste_fahrt`: `Done/20261213150000_sprint90_08_texte.sql`.

### Izvedeno 90-09 Jezik duela = jezik sučelja (13. 12. 2026) ✅ baza + kod; čeka build igre
- `Done/20261213160000_sprint90_09_duel_jezik.sql`: `spieler_duell_jezik(user)` = `igra_jezik_za(profiles.igra, ui_sprache_von(user))` → `zielgruppen.sprache`
  skupine kojoj je oznaka osnovni ili dodatni jezik i koja ima aktivna duel-pitanja (chf / chi → chd, caf → cae); inače kao prije. `mein_duell_jezik()` (jezik + ui za zastavu).
- Provjera u transakciji: svih 8 današnjih profila isti jezik kao prije; matrica igra × sučelje: CH (de/fr/it-CH, hr, en) → chd, AT → at, DE → de.
- Igra `Duell.tsx` `DuellJezikZeile`: redak „Duell: 🇨🇭 Deutsch (Schweiz)“ ispod gumba pokretanja (`duell.jezik`, `lib/server.ts` `meinDuellJezik`).
- Dopuna 90-07 (13. 12.): `igre_liste` već šalje `razina` (87-08; sve današnje igre „nac“) – naziv razine na karticama samo kad se razine kartica razlikuju.

### Izvedeno 90-10 Znak igre (13. 12. 2026) ✅ baza + kod; čeka build igre, Workera i admina
- `Done/20261213170000_sprint90_10_znak_igre.sql`: `igre.znak` (`^[a-z0-9_-]{1,60}$`, null = zastava), spremnik `znakovi` (WebP ≤ 512 KB, upis admin),
  `igre_liste()` + `znak` (izlaz za današnje igre isti – md5), `admin_igra_speichern` + `znak`; tekstovi `admin.ig_f_znak`, `admin.ig_znak_h`.
- Worker: `BILD` + `znakovi` (`/znakovi/<znak>.webp`).
- Igra: `components/SpielZnak.tsx` (`SpielZnak` – zastava ili slika, greška učitavanja → ništa; `spielZnakText` za `<option>` – igra sa znakom bez znaka);
  zamijenjeno u `Teile.tsx` (zaglavlje + izbornik), `LigaWahl.tsx` (kartice), `Fahrgast.tsx` (Moje igre + dodaj), `Statistik.tsx`, `Tagesbilanz.tsx` (Sljedeća vožnja – `tx`).
  `SpielInfo.znak?`. Zastave jezika (SprachKnopf, Lernen, redak jezika duela) ostaju – to nisu igre.
- Admin: Igre i karte › uređivanje igre – polje „Znak“ + učitavanje slike (`BildHochladen bucket="znakovi"`, kad je ime spremljeno).
- Ikone (`zajednicko`, `ir-dach` …) – Kresimir (prompt `90-10_Prompt_ikone_Interrail_chatgpt_gemini.md`); dok ih nema, igra sa znakom ne pokazuje ništa.

### Izvedeno 90-11 Popisi igara po skupinama (13. 12. 2026) ✅ kod + tekstovi u bazi; čeka build igre
- `components/SpielOptionen.tsx`: `<optgroup>` Moje - Zajedničke - Interrail - Zemlje (po `razina`; bez polja Zemlje), abecedno po nazivu na jeziku sučelja, prazne skupine otpadaju.
  Upotreba: izbornik ▾ u zaglavlju (`Teile.tsx`), „dodaj igru“ u Putniku (`Fahrgast.tsx`), „ostale“ u Statistici (`Statistik.tsx`). Tekstovi `liga.gruppe_meine`, `liga.gruppe_laender`
  (`Done/20261213180000_sprint90_11_texte.sql`); Zajedničke / Interrail = `razina.*`.
- Ostala mjesta s popisom svih igara: `Ansichten.tsx` (brisanje današnjih podataka po svim igrama – ne crta), `LigaWahl` (samo moje + trenutna) – bez izmjene.
- Moje igre na serveru: `Spiel.tsx` `useProfilSprachen` – profil bez `spiele` dobiva zadane tri (`sprachenEinstellen`), da ih vide `meine_spiele` i Erfolgi.

### Izvedeno 90-12 Erfolgi i mnogo igara (13. 12. 2026) ✅ baza
- `Done/20261213190000_sprint90_12_erfolgi.sql` (zamjena u tekstu funkcija s provjerom da je zamjena uspjela):
  - **Großer Tag**: `fortschritt_fahrt` – `v_meine = meine_spiele(u)`, broje se samo vožnje dana u mojim igrama, uvjet `v_ligen ≥ 2` i trenutna vožnja u jednoj od mojih igara
    (vožnja u tuđoj igri nakon svih mojih ne dodaje ponovno); `fortschritt_berechnen` – dani s vožnjama u svim mojim igrama. Tekst de / en / hr „… alle deine Spiele …“
    (ostali jezici kroz Übersetzung). Osvojeno ostaje.
  - **Regio-Reisender**: nitko ga nije osvojio → `aktiv = false`.
  - Proba u transakciji (vraćeno): preračun i `fortschritt_fahrt` za najaktivnijeg igrača bez greške.
- **Pregled ostalih (bez izmjene, nalaz):** „Bahnhöfe“ („… in allen Ligen“ = zbroj kolodvora svih igara) – s mnogo igara raste brže, pragovi ostaju (odluka Kresimira);
  „Kartograf“ (cijela karta jedne igre) – za IR karte veće karte = teže; „Liga-Tagessieger“, „Gründer“, „Vereinsmeier“ = Freundesligen, ne igre – bez veze s brojem igara.
  Riječ „Liga“ u tekstovima „Bahnhöfe“ i „Kartograf“ znači igru – prijedlog: „in allen Spielen“ / „einer Karte“ (čeka Kresimira).

### Izvedeno 90-13 Pozadina zemlje na svim prikazima (13. 12. 2026) ✅ kod; čeka build igre
- `Spiel.tsx`: `<Pozadina>` na svim prikazima osim „Karte“ (velika karta zemlje je ondje sadržaj – razlika od plana, zapisano po pravilu 10);
  `Pozadina mitFahrt` – mala karta s vožnjom samo na Heute i samo dok vožnja traje (odluka 13. 12.); mreža i krajolik svugdje, i tijekom pitanja (duel, Skretnica).
- Neprozirnost kartica: sadržaj prikaza je u `.kasten` / karticama (`--flaeche`, neprozirno); tekst izravno na stranici (naslovi, sitni reci) stoji iznad blijede mreže
  i iznad krajolika samo na dnu ekrana – vizualna provjera kontrasta 375 px / računalo, svijetlo i tamno ide u pregled 90-16 (bez lokalnog okruženja).

### Izvedeno 90-14 Naglasak u boji zemlje (13. 12. 2026) ✅ kod; čeka build igre i Workera (kopf.css)
- `Pozadina.tsx` `useLandFarben()` (u `Spiel.tsx`): boje karte izabrane igre (`pozadinaLaden`; IR: boje karte ili prve države) kao `--land-a/b/c` na `<html>`; bez boja se uklanjaju.
- Upotreba (samo tri mjesta, bez zamjenske boje – bez varijable izgled kao prije): rub izabrane kartice vožnje (`.fahrt-karte.an`), tanka crta na vrhu kartice dana
  (`.fahrkarte.tag-fahrt::before`), aktivni znak igre u zaglavlju (`.flagge.an`, kopf.css – vrijedi i za Worker kad dobije varijable, 90-15). Gumbi radnji nepromijenjeni.

### Izvedeno 90-15 Stranice Workera jednake igri (13. 12. 2026) ✅ kod; čeka build igre i deploy Workera
- Igra upisuje u preglednik: `wieweit:meine_spiele` (moje igre: putanja, karta, jezik sučelja, znak, naziv – `Teile.tsx` `SpielFlaggen`) i `wieweit:land:<KARTA>`
  (boje karte – `useLandFarben`, uz postojeću `wieweit:pozadina:<KARTA>`).
- Worker `seiten.ts` `rahmen`: u zaglavlju `#meine-spiele` – znakovi mojih igara kao poveznice (`meineJs`: zastava iz jezika ili `/znakovi/<znak>.webp`, igra ove karte istaknuta;
  bez pohrane – ništa); `pozadinaJs` postavlja `--land-a/b/c` (90-14 naglasak). 🔊 već nije u zaglavlju (90-03). `kopf.css`: `a.flagge`, `.flaggen[hidden]`.
- Provjera (prijelaz igra → Reisen → kolodvor → igra bez vidljive promjene) – nakon deploya, u pregledu 90-16.

### Izvedeno 90-16 Čišćenje i pregled (13. 12. 2026) – djelomično ✅ dokumenti; vizualni pregled čeka deploy
- **Ključevi teksta koji se ne koriste u igri** (`npm run texte:pruefen`; samo popis, iz baze se ne briše bez Kresimira; `region.*` / `land.*` se čitaju dinamički – nisu nalaz):
  `antwort.legende`, `bilanz.statistik_link`, `liga.bundesliga`, `stat.nicht_offiziell`, `mehr.werben`, `fahrt.gefahren`, `fahrgast.ui_wie_spiel`, `fahrgast.sprache_mehr`,
  `fahrgast.meine_spiele`, `tipp.ui_sprache`, `tipp.meine_spiele`, `fahrgast.mutter_wie_ui`, `fahrgast.fragen_wie_ui`, `tipp.fragen_sprache_wahl`, `fahrgast.fragen_sprache`,
  `tipp.fragen_sprache`, `tipp.fragen_sprache_ui`, `spiel.keine_fragen_gruppe`; `bahnhof.einwohner`, `bahnhof.im_spiel`, `bahnhof.mit` – provjeriti koristi li ih Worker prije brisanja.
- `B_App/CLAUDE.md`: odlomak „Sučelje (Sprint 90)“.
- `Sprint-88/88_Sprint_Onboarding.md`: tijek usklađen (zemlja i tri vožnje → prva vožnja → rezultat → Sljedeća vožnja → Duel i Skretnica → Putnik › Moj napredak; ❓ = „Kako se igra“).
- **Otvoreno – pregled svih prikaza** na 320 / 375 / 430 px i računalu, svijetlo i tamno, hr / de / en + Švicarska: nakon builda i deploya (Kresimir ili zajednički pregled sa snimkama);
  posebno: kontrast teksta iznad krajolika na novim prikazima (90-13), tri kartice na 320 px (90-07), prijelaz igra → Reisen → igra (90-15).
