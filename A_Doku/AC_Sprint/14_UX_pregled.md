# 14 — UX pregled igre (Claude, 20. 11. 2026)

Zahtjev Kresimira 20. 11. 2026: „nemamo log-in ni Abmelden?“ – pregledati stranicu računa i cijelu igru po pravilima
dobrog UX-a. Pregledano u pregledniku (mobitel 380 px i računalo 1280 px, lažni server): Heute (start), Fahrgast
(anonimno i prijavljen), Mehr, Regeln, Karte, Ligen, Regio zaključavanje. **Nije pregledano:** stranice Workera
(Reisen, Bahnhof, dani) i pitanje/vožnja na mobitelu sa serverom. Ništa nije mijenjano – odluke donosi Kresimir.

## A. Račun (najvažnije)
1. Prijava i odjava postoje, ali su na dnu Fahrgasta (odjeljak „Konto“): na mobitelu ≈ 2000 px niže (2,5 zaslona),
   ispod Name, Heimat, Abo, Bilanz, Fahrtenbuch, Hilfe.
2. Nigdje ne piše „Anmelden“: obrazac ima samo „Code senden“, kratka verzija „Fahrten sichern“.
3. Ikona 👤 nema natpis (siva / zelena kvačica); dodir vodi na vrh duge stranice, ne na prijavu.
4. Abo, Ligen i Regio-Sperre upućuju „unten bei Konto“ / „Zum Abo“ bez skoka na to mjesto.
5. Abmelden: bez poruke – stranica se osvježi i igrač je tiho novi anonimni gost.

## B. Fahrgast
6. Osam odjeljaka različite namjene na jednoj stranici (profil, prodaja, statistika, arhiva, pomoć, račun, podaci).
7. Tekst uz ime spominje „Stammtisch“ koji ne postoji.
8. Kalendar: broj u danu bez jedinice (km); ‹ › premali za prst; na računalu ćelije ≈ 100 px (kalendar 500 px visine).

## C. Heute (start)
9. Mobitel: gumb „Abfahrt“ je ispod karte (ispod ruba zaslona) – glavna radnja nije vidljiva nakon izbora cilja.
10. Imena kolodvora lome se usred riječi („Neubrand-enburg“, „Berchtesg-aden“, „Rüdeshei-m am Rhein“).

## D. Navigacija i nazivi
11. „Liga“ znači dvije stvari: Regio-Liga (izbornik gore, Mehr → Ligen) i privatna liga (👥 Ligen).
12. Mehr: popis promjena (16 unosa, dio razvojnih) zauzima većinu stranice; „Test (Prototyp)“ i „Alle gespeicherten
    Fahrten löschen“ su razvojni alati; Impressum i Datenschutz nedostaju (obavezno prije objave i za Paddle).

## E. Ostalo
13. Regio-Sperre: bez cijene i bez spomena probe za anonimnog igrača; prazna stranica.
14. Onemogućeni žuti gumbi (blijedožuto + sivi tekst) imaju slab kontrast.
15. Testmodus natpisi vidljivi u igri (poznato – isključiti prije objave).

## Dobro riješeno
Igra bez registracije, prijava kodom bez lozinke, iskren tekst pretplate, izvoz i brisanje podataka s potvrdom,
isto zaglavlje na svim prikazima.

## Prijedlog redoslijeda (čeka odluku)
- Paket 1 (račun): 1–5. Paket 2: 9, 10, 6–8, 12. Paket 3: odluka o nazivu (11), zatim 13–14.

## Odluke Kresimira (20. 11. 2026, nakon pregleda)
- Privatne lige zovu se **„Freundesliga“** (točka 11).
- Stranice Reisen, Bahnhof i dnevne stranice (Worker) **nisu gotove** – ne pregledavaju se sada.
- Sve nalaze izvodi Opus prema `15_Sprint_UX_Konto_Freundesliga.md` (ondje su mjere, datoteke, tekstovi i kriteriji).
