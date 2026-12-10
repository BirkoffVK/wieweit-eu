# 73-05 Vožnja: istek vremena, stoperica, prijelazni izgled

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 3.1, 3.2, 3.4.
Aplikacija: `B_App/web`. Tekstovi: da (jedan novi ključ).

## Nalazi

| # | Prio | Nalaz (provjereno 8. 12., mobitel 375 px) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|---|
| 1 | A | **Istek vremena i preskakanje prikazuju istu poruku „Signalstörung“.** Igrač ne zna je li preskočio ili mu je isteklo vrijeme. | [preskočeno](../Sprint-72/snimke/gost-de-mob-12-preskoceno.jpg) · [istek](../Sprint-72/snimke/gost-de-mob-19-istek-vremena.jpg) | Dvije poruke: „Zeit abgelaufen“ / „Übersprungen“ (hr: „Vrijeme je isteklo“ / „Preskočeno“). | `web/components/spiel/Partie.tsx`, `spiel/Antworten.tsx` |
| 2 | A | **Stoperica na 1 s: bijeli tekst na svijetloj podlozi** – ne vidi se. | [stoperica kraj](../Sprint-72/snimke/gost-de-mob-18-stoperica-kraj.jpg) | Tekst u tamnoj boji kad je traka gotovo prazna (ili tekst izvan trake). | `spiel/Teile.tsx`, `globals.css` |
| 3 | B | **Prijelazni izgled na početku svakog pitanja:** nakratko obična stranica (zaglavlje + kartica, „Frage 2/8“ u dva reda, točkice izlaze iz okvira), pa skok na puni zaslon. | [pitanje 2](../Sprint-72/snimke/gost-de-mob-10-pitanje2.jpg) · [pitanje 1](../Sprint-72/snimke/gost-de-mob-03-pitanje1.jpg) | Puni zaslon od prvog iscrtavanja pitanja (bez međustanja). | `spiel/Partie.tsx`, `Spiel.tsx` |
| 4 | B | Pri učitavanju „Heute“ nakratko gumb / kartica **„Verbinde …“**, pa sadržaj skoči. | [heute](../Sprint-72/snimke/gost-de-mob-01-heute-uvod.jpg) | Rezervirati visinu (kostur iste veličine) da nema pomaka. | `Spiel.tsx`, `spiel/HeuteDuell.tsx` |
| 5 | C | Točkica preskočenog pitanja je sitna i izgleda kao slovo „c“. | [preskočeno](../Sprint-72/snimke/gost-de-mob-12-preskoceno.jpg) | Iste veličine kao ostale točkice; drugačiji oblik (npr. prazan krug s crtom). | `spiel/Teile.tsx` |
| 6 | C | Kartica kolodvora nakon odgovora lomi se u dva reda. | [odgovor](../Sprint-72/snimke/gost-de-mob-05-odgovor1-karta.jpg) | Jedan red; skratiti sporedni tekst. | `spiel/Teile.tsx` |

## Otvoreno – odluka Kresimira

- **Nema gumba za izlaz iz službene vožnje** (postoji samo u vožnji „iz zabave“). Je li to namjerno (jedna vožnja dnevno, bez prekida)? Ako nije: izlaz s potvrdom i jasnom posljedicom. **Odluka 8. 12.: da, treba** – izvedeno (#7 dolje).

## Ne dirati

„Verstanden“ kao sporedni gumb, potvrda „Wirklich überspringen?“, „30 s · Start in 4 s“, Escape zatvara „Wie weit komme ich?“ – potvrđeno da radi.

## Gotovo kad

Istek i preskok imaju različit tekst na de / hr / en; stoperica čitljiva u zadnjoj sekundi; pitanje se otvara bez skoka izgleda.

## Izvedeno (8. 12. 2026)

Kod: `web/components/spiel/Partie.tsx`, `web/app/globals.css`. SQL `20261208220000_sprint73_05_voznja_tekstovi.sql` izveden → `migrations/Done/` (7 ključeva × 33 jezika; varijante nasljeđuju osnovu); zrcalo `web/texte/*.json` usklađeno. `tsc` čist.

| # | Što je napravljeno |
|---|---|
| 1 | Pitanje bez odgovora pamti razlog (samo lokalno, ne sprema se): istek → „⏱️ Zeit abgelaufen – der Zug steht.“, preskok → „⚠️ Übersprungen – der Zug steht.“ (hr „Vrijeme je isteklo – vlak stoji.“ / „Preskočeno – vlak stoji.“). Nakon ponovnog učitavanja ostaje stari tekst „Signalstörung“. Zvuk i Tagesbilanz („Signalstörung“ kao vozilo) nepromijenjeni. |
| 2 | Stoperica: tamni tekst preko cijele trake + svijetli sloj odrezan na širinu trake (`.uhr-hell`, `clip-path`) – čitljivo i u zadnjoj sekundi. Za vrijeme čitanja kao prije. |
| 3 | Na dodirnom zaslonu pitanje se otvara odmah u izgledu „tipka“ (`tippt` u `frageStarten`) – nema međustanja sa zaglavljem i karticom; fokus polja dolazi kao prije. Kad igrač zatvori tipkovnicu (blur), izgled se vraća kao dosad. |
| 4 | Početna „Heute“: dok server provjerava vožnju dana (`speicher = pruefe`), sadržaj ispod zaglavlja je skriven, a mjesto rezervirano (`.start-laedt`, `visibility: hidden`); najviše 3 s, zatim se prikazuje u svakom slučaju. Tako uvod „So geht's“ (čita se tek nakon učitavanja) i prijelaz na Tagesbilanz (već odvožena vožnja) ne skaču preko početne. |
| 5 | Točkica preskočenog pitanja: iste veličine, puni crveni obrub i kosa crta (umjesto isprekidanog kruga koji je izgledao kao „c“). |
| 6 | Oznaka mjesta na karti za vrijeme vožnje u jednom retku: „Zerbst · 51 km“ (bez „gefahren“), dugo ime se skraćuje s „…“. Samo na zaslonu vožnje; Tagesbilanz nepromijenjen. |
| 7 | **Izlaz iz vožnje** (i službene): između pitanja gumb „✕ Fahrt beenden“ (ne na zadnjem pitanju – tamo je „Zur Tagesbilanz“; ne u ponovnoj vožnji, gdje već postoji „✕ Abbrechen – zurück zum Ergebnis“). Drugi korak: „Fahrt hier beenden? Die übrigen Fragen zählen als übersprungen.“ + za službenu vožnju „Das Ergebnis zählt als deine Fahrt des Tages.“ · „Ja, beenden“ (crveno) / „Weiterfahren“. Potvrda: ostala pitanja upisuju se bez odgovora, vožnja se odmah završava i predaje serveru (server prima prazne odgovore, isti tijek kao nakon 8. pitanja). Za vrijeme samog pitanja izlaza nema (polje i tipkovnica; preskok je ondje). |

(sr-RS ispravljen na latinicu u 73-07.) Novi ključevi: `fahrt.zeit_abgelaufen`, `fahrt.uebersprungen`, `fahrt.beenden`, `fahrt.beenden_frage`, `fahrt.beenden_offiziell`, `fahrt.beenden_ja`, `fahrt.weiterfahren`.

Za Kresimira: web `npm run build` → worker `npm run deploy`.
