# Sprint 88 – Novi onboarding (vodič kroz igru i sučelje)

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **nacrt – počinje zadnji**, kad su gotovi:
skraćivanje tekstova sučelja (druga sesija, ~45 % kraće), 83 (navigacija), 84 (izbor zemlje), 85 (Skretnica), 86 (izgled).

## Cilj

Onboarding koji **zaista vodi igrača kroz igru i sučelje** – na pravim ekranima, korak po korak, ne kao tekst za čitanje.
Pisan **najkraćim jasnim jezikom**: najmanje riječi koje prenose potrebnu informaciju (isto pravilo kao skraćeno sučelje).

## Načela

- Onboarding je dio sučelja: tekstovi u `ui_texte`, na svim jezicima igre (prijevod po metodi), bez teksta u kodu.
- Pokazuje se jednom; može se preskočiti; ponovno iz ❓.
- Svaki korak: jedan pokazani element + jedna kratka rečenica (ili samo riječ).
- Zamjenjuje današnji prvi dolazak (Sprint 27) i „So funktioniert's“ – što ostaje, odlučuje se pri izvedbi.

## Predloženi tijek

1. **Zemlja** (84) – potvrda predložene zemlje / jezika.
2. **Prva vožnja vođeno** – pitanje, upis odgovora, vozilo, km, karta (na pravoj vožnji dana).
3. **Rezultat dana** – bilanca, usporedba.
4. **Duel i Skretnica** – jedan ekran, kako izazvati.
5. **Lernen** (gdje postoji), **Freunde**, **Putnik** (Reisen, karta, statistika) – po jedan pokazivač.

### Tijek usklađen sa sučeljem Sprinta 90 (90-16, 13. 12. 2026) – zamjenjuje popis iznad
1. **Zemlja i tri vožnje** – potvrda zemlje / jezika; tri kartice vožnji na Heute (90-07): zajednička - Interrail - zemlja (87-09), „{n} / 3 danas“.
2. **Prva vožnja** – pitanje, upis odgovora, vozilo, km; mala karta u pozadini dolje lijevo samo tijekom vožnje (odluka 13. 12.).
3. **Rezultat** – kartica rezultata, ponavljanje vožnje na glavnoj karti, postotak → Statistika (90-06).
4. **„Sljedeća vožnja“** (90-08) – glavni gumb vodi u sljedeću od tri vožnje; kad su sve odvožene, glavni je „Pokreni duel“.
5. **Duel i Skretnica** – jedan ekran; redak „Duel: {zastava} {jezik}“ (90-09).
6. **Putnik › Moj napredak** (90-02) – Erfolgi, putni dnevnik, statistika; znakovi mojih igara u zaglavlju (90-10 / 90-11).
- **❓ postaje „Kako se igra“**: ponovno pokreće vodič + kratka pravila (umjesto današnjeg „So funktioniert's“). Izvedba je Sprint 88.

## Koraci (pri izvedbi)

- 88-01 popis koraka i tekstova (najkraće), Kresimir potvrđuje
- 88-02 komponenta vodiča (pokazivač na element, sloj, preskoči / dalje), pristupačnost
- 88-03 tekstovi u bazu + prijevod svih jezika
- 88-04 provjera na 375 px i računalu, deploy

## Otvoreno

- Što od starih uputa (Sprint 27, ❓) ostaje.
- Vođena prva vožnja: na pravoj vožnji dana ili probnoj (probna ne troši dan).

## Ulaz Kresimira (12. 12. 2026, poslije 82–86) – grubi koncept, još nije odluka

- **Prije onboardinga:** sučelje prilagoditi novom izgledu ovisnom o zemlji i **pojednostaviti promjenu zemlje** na kojoj se igra.
- **Fahrgast (Putnik) pojednostaviti** i cijeli onboarding učiniti puno jasnijim – „ovo što sada imamo, nitko ne zna kako se do kraja koristi“.
- Analiza pitanja i odgovora: **152 pitanja su 1:1 identična na svim jezicima** – to je dobro i tako ostaje.
- **Tri razine igre** (grubo, razrada kasnije):
  1. **zajednička za sve**, na svim jezicima, može se igrati na svim kartama (pitanja postoje; paketi i trase s kolodvorima to podržavaju);
  2. **Interrail rute / regije**: DACH, Baltik, GB i Irska, V4, nordijske zemlje …; velike zemlje (Rusija, Brazil …) podijeljene na nekoliko cjelina;
  3. **jedna zemlja** (Europa), velike zemlje opet podijeljene na manje cjeline.
- Interrail analizira druga sesija (Sprint 87).

## 88-01 Prijedlog koraka i tekstova (Claude, 13. 12. 2026) – ✅ potvrđeno 13. 12. (vodič na pravoj vožnji dana)
Vodič na pravim ekranima: tamni sloj, istaknut jedan element, oblačić s jednom rečenicom, „Dalje“ / „Preskoči“. Pokazuje se jednom (pamti se u profilu i pregledniku),
ponovno iz ❓ „Kako se igra“. Zamjenjuje današnji uvod u 3 točke (`Einfuehrung` u Partie.tsx – usput: `intro.p1` kaže „8 Fragen“, od 87-09 je 6).

| # | Ekran | Istaknuto | de | hr | en |
|---|---|---|---|---|---|
| 1 | Heute | tri kartice vožnji | Jeden Tag drei Fahrten: gemeinsam, Interrail und dein Land. | Svaki dan tri vožnje: zajednička, Interrail i tvoja zemlja. | Three rides every day: shared, Interrail and your country. |
| 2 | Heute | gumb Abfahrt | 6 Fragen. Seltene Antworten fahren weiter. | 6 pitanja. Rjeđi odgovor vozi dalje. | 6 questions. Rare answers go further. |
| 3 | vožnja | polje za odgovor | Tippe eine Antwort – Tippfehler verzeihen wir. | Upiši odgovor – greške u tipkanju opraštamo. | Type an answer – we forgive typos. |
| 4 | vožnja | vozilo / km | Seltener = schneller: vom Fahrrad bis zur Rakete. | Rjeđe = brže: od bicikla do rakete. | Rarer = faster: from bike to rocket. |
| 5 | rezultat | postotak + karta | So weit bist du heute gekommen. | Toliko si danas stigao. | That's how far you got today. |
| 6 | rezultat | „Sljedeća vožnja“ | Weiter mit der nächsten Fahrt. | Dalje na sljedeću vožnju. | On to the next ride. |
| 7 | Duel | gumb Pokreni duel | Duell: 5 Runden gegen einen Mitspieler. | Duel: 5 rundi protiv suigrača. | Duel: 5 rounds against another player. |
| 8 | Putnik | Moj napredak | Hier: Erfolge, Fahrtenbuch, Statistik. | Ovdje: postignuća, dnevnik, statistika. | Here: achievements, travel log, statistics. |

Otvoreno za potvrdu: (a) koraci 3–5 na pravoj vožnji dana (vodič prati igrača) ili kratka probna vožnja bez bodova; (b) korak 7 – Skretnica u isti korak ili zaseban;
(c) gost vidi korak 8 ili tek nakon prijave.

## Izvedeno 88-02 … 88-03 (13. 12. 2026) ✅ kod + tekstovi u bazi (de / en / hr); čeka build igre
Kresimir 13. 12.: vodič na **pravoj vožnji dana**, popis koraka i tekstova potvrđen („da, izradi“).
- `components/Vodic.tsx` `VodicHost` (u `Spiel.tsx`): koraci prema elementima `data-vodic` – karten (LigaWahl), abfahrt, antwort, fahrzeug (Partie),
  ergebnis, naechste (neobavezno – preskače se kad su sve vožnje odvožene), duell (Tagesbilanz), putnik (Konto). Sloj `pointer-events: none` (igrač tipka i igra),
  oblačić s „Weiter“ / „Überspringen“ / „Los geht's“, „{i} / {n}“; korak 2 s brojem pitanja iz pravila (`fragen_pro_tag`).
- Pokazuje se novom igraču (bez `wieweit:intro:gesehen`); stanje `wieweit:vodic` (broj koraka / „gotov“) samo u pregledniku. ❓ „So funktioniert's“: gumb
  „Anleitung noch einmal“ (`vodicNeu`).
- Stari uvod u 3 točke (`Einfuehrung`, stilovi `.einfuehrung`) uklonjen; ključevi `intro.titel`, `intro.p1` … `intro.verstanden` više se ne koriste (ne brišu se bez Kresimira).
- Tekstovi `vodic.*` (`Done/20261213280000_sprint88_vodic_texte.sql`); ostali jezici kroz Übersetzung (prijevodi kasnije – Kresimir).
- **88-04 otvoreno:** provjera na 375 px i računalu nakon deploya (položaj oblačića iznad tipkovnice na mobitelu).

## Izvedeno 88-05 Prvo pokretanje: zemlja i jezik (13. 12. 2026) ✅ kod + tekstovi u bazi (de / en / hr); čeka build igre
Kresimir: „mali upitnik kad se igra prvi put pokreće – zemlja i jezik, spremiti i tako postaviti igru; jezik ekrana iz postavki uređaja; mogu dva koraka;
mora raditi na mobitelu i računalu“.
- `components/Willkommen.tsx` (u `Spiel.tsx`): dialog preko cijele stranice (`aria-modal`, fokus na prvi izbor, blokira tiho osvježavanje verzije).
  Korak 1: zemlje = nacionalne igre (zastava + naziv na jeziku sučelja), predložena zemlja (adresa / uređaj) prva, ostale abecedno; zemlja s jednim jezikom → odmah dalje.
  Korak 2 (samo ako zemlja ima više jezika sučelja – CH de / fr / it): jezik + „Natrag“.
- Kraj: `wieweit:willkommen`, vlastita zemlja `wieweit:eigene_igra` (→ tri vožnje u `standardSpiele`), jezik sučelja (`uiSpracheSetzen(ui, adresa igre)` – kolačić,
  preglednik, `uiNeu` → profil pri učitavanju), otvaranje adrese igre; isti jezik i igra → samo zatvara. Zatim vodič (Vodic.tsx čeka ovaj ekran).
- Vidi ga samo novi igrač (bez starog uvoda, vodiča i ovog ekrana). Stilovi: popis u mreži (150 px stupci, na ≤ 380 px dva stupca), pomiče se unutar okvira (100dvh).
- Tekstovi `willkommen.*` (`Done/20261213290000_willkommen_texte.sql`).

## Izvedeno 88-06 Uvod u Lernen i ponovno pokretanje (13. 12. 2026) ✅ kod + tekstovi u bazi (de / en / hr); čeka build igre
Kresimir: „onboarding wizard za Lernen i omogućiti restart tutoriala“.
- `components/lernen/LernenUvod.tsx` (u `Lernen.tsx` umjesto sadržaja dok nije prošao): 1 materinji jezik (zastave, trenutni izbor istaknut) → 2 jezik koji učim
  (bez materinjeg) → 3 kako se uči (linija = tema, stanica = nove riječi + vožnja s pitanjima, kontrolni kolodvor) → „Los geht's“; „Zurück“ / „Weiter“, „{i} / 3“.
  Izbor ide u postojeće postavke Lernena (`mutterWaehlen`, `zielSetzen`). Oznaka `wieweit:lernen_uvod`; vidi ga jednom i dosadašnji igrač Lernena (s njegovim izborom istaknutim).
- Ponovno: u pregledu Lernena uz uvodnu rečenicu „Einführung noch einmal“; glavni vodič: Putnik › Postavke „Anleitung noch einmal“ (uz ❓).
- Tekstovi `lernen_uvod.*` (`Done/20261213300000_lernen_uvod_texte.sql`); stilovi dijele izbore s ekranom dobrodošlice (`.willkommen-izbor`, `.an`).

## Odluka Kresimira 14. 12. 2026 – više čarobnjaka, ne samo onboarding
Onboarding je samo prvi od čarobnjaka; svaka važna funkcija dobiva svoj. Odluke: pokreće se **pri prvom ulasku** u funkciju (jednom);
dobrodošlica samo jednom; **kraj svakog čarobnjaka pokazuje ❓** – tamo se svaki čarobnjak može ponovno pokrenuti; tekstovi su dio **sučelja**
(`ui_texte`, prevode se sa sučeljem); **malo riječi**, samo ono što je igraču važno; admin **samo uključi / isključi** cijeli čarobnjak;
viđeni se pamte **u profilu** (prijavljeni) i u pregledniku.

## Izvedeno 88-07 Sustav čarobnjaka (14. 12. 2026) ✅ baza + kod + tekstovi (de / en / hr); čeka build igre i admina
- Baza (`Done/20261214300000_sprint88_carobnjaci.sql`): tablica `carobnjaci` (11 čarobnjaka, `aktiv`), `profiles.carobnjaci` (viđeni),
  `carobnjaci_vidjeni()`, `carobnjak_setzen(id, vidjen)`, admin `admin_carobnjaci()` (+ koliko ih je vidjelo) i `admin_carobnjak_aktiv(id, aktiv)` (protokol).
- Igra: `lib/carobnjaci.ts` (stanje: preglednik + profil, unija; stari ključevi `wieweit:vodic`, `wieweit:lernen_uvod`, `wieweit:willkommen` preuzeti),
  `components/Vodic.tsx` (popis čarobnjaka, sam se pokreće kad je prvi element vidljiv; ostali tek nakon „Prve vožnje“; „Preskoči“ i kraj → korak ❓).
  ❓ „Kako se igra“: popis „Upute“ – svaki uključeni čarobnjak ispočetka na svom ekranu (`carobnjakStarten`). Uvod u Lernen na kraju pokazuje ❓.
- Čarobnjaci i koraci (oznake `data-vodic`):

| Čarobnjak | Okidač / koraci | Tekst (hr) |
|---|---|---|
| Dobrodošlica | prvo pokretanje (Willkommen.tsx) | – |
| Prva vožnja | 8 koraka (88-02) | – |
| Duel | `duel-start` (Duell) → `duel-profil` → `duel-liste` | Nasumični protivnik ili prijatelj preko poveznice. - Tvoj rang i bilanca. - Ovdje čekaju tvoji dueli. |
| Skretnica | `weiche-wahl` (izbor Klasično / Skretnica) → `weiche-bereiche` | Skretnica: točno ili netočno – što više možeš. - Odaberi područja. |
| Učenje | LernenUvod (88-06) | – |
| Prijatelji | `freunde-gruenden` → `freunde-tabs` | Osnuj ligu ili uđi kodom. - Tvoje lige i suigrači. |
| Putnik | `napredak` → `moje-igre` | Postignuća, statistika, dnevnik i karta. - Tvoje igre: dodaj ili promijeni. |
| Statistika | `st-tabs` | Sve o tvojim vožnjama – po karticama. |
| Više igara | `igre-znakovi` (zaglavlje, tek s više igara) → `igre-dodaj` | Tvoje igre – dodirni za promjenu. - Ovdje biraš svoje igre. |
| Novi odgovor | `odgovor-hinweis` (rezultat, neprepoznat odgovor) → `odgovor-buch` | Nije prepoznato? Predloži odgovor – nakon provjere vrijedi za sve. - Ovdje otvori i pošalji. |
| Račun | `racun` (gost, od drugog dana) | S računom ostaju vožnje, postignuća i lige – na svakom uređaju. |
| kraj svakog | `hilfe` (❓ u zaglavlju) | Sve upute su ovdje. |

- Admin: Betrieb › Regeln › „Čarobnjaci u igri“ (`RegelnCarobnjaci.tsx`) – kvačica po čarobnjaku + „vidjelo: n“.
- Tekstovi: `Done/20261214310000_sprint88_carobnjaci_texte.sql` (igra), `…320000_…_admin_texte.sql` (admin); ostali jezici kroz Übersetzung sa sučeljem.
- **Otvoreno:** provjera nakon deploya (položaj oblačića, dijalog Konto prekriva sloj); prijevod novih ključeva na ostale jezike.

## Zatvoreno 15. 12. 2026 (Kresimir)
Sve deployano; 88-04 i 88-07 provjereni („ok“). 88-01: (a) prava vožnja dana (odluka 13. 12.), (b) Skretnica u koraku duela (tekst `vodic.k7`, Sprint 91),
(c) korak „Moj napredak“ i za gosta. Što ne bude valjalo – popravlja se kad se pojavi. Prijevod tekstova vodiča i čarobnjaka na ostale jezike ide kroz Übersetzung.
