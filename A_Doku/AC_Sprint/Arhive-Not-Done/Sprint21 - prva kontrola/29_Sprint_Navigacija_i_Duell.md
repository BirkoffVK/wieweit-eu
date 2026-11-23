# 29 — Sprint: Navigacija i Duell

> **Stanje:** prijedlog iz procjene UI/UX (Sprint 21, prva kontrola), **nije započet** – Kresimir 23. 11. 2026: „ne krećemo još sa sprintom 25“.
> Izvor: `01_Nalazi_cjeloviti_izvjestaj.md` (ista mapa); oznake nalaza i brojevi snimaka (`21a_snimke/`) su iz tog izvještaja.
> Nalazi i prijedlozi su prepisani doslovno. Zlatna pravila: `../21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Duel dobiva svoje mjesto, tipka „natrag“ radi kako igrač očekuje, Fahrgast se dijeli na „Mein Spiel“ i „Konto“, duel se pokreće jednim gumbom.

**Opseg:** 15 nalaza (težina 4: 0 · 3: 3 · 2: 7 · 1: 5) · veličina: veći.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **D1:** „Duell“ ide u donju navigaciju umjesto „Karte“; Karte u „Mein Spiel“ (Kresimir 23. 11.).
- **E1:** jedan gumb „Duell starten“ umjesto „Zufälliger Gegner“ + „Offenes Duell“ (Kresimir 23. 11.).
- **I4:** kad su **oba igrača online, igra se po rundama** (prvi rundu, zatim drugi istu rundu); inače ostaje redom kao sada, s boljim zaslonom čekanja (Kresimir 23. 11., 16:01).
- **I7:** jednom ponuđena tema više se ne pojavljuje u tom duelu; teme duela = **24 grupe Kataloga** umjesto 9 područja (Kresimir 23. 11., 16:01 – vidi `02_Odluke_Kresimira.md`, točka o temama: što to traži u bazi i sadržaju).

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| D1 | **3** | **Duel je skriven:** nalazi se u sredini stranice „Freunde“, ispod Freundesliga; u navigaciji ga nema (11). Za igrača bez prijatelja u igri to je jedini razlog da ostane nakon vožnje. (heuristika 6, Jakob) | Vlastito mjesto u navigaciji „⚔️ Duell“ (npr. umjesto „Karte“, koja ide u Fahrgast / Mehr) – odluka. |
| D2 | **3** | Prikazi (Heute, Freunde, Karte, Mehr, Fahrgast, Hilfe) ne ulaze u povijest preglednika. Tipka „natrag“ na mobitelu izlazi iz igre. (Jakob, heuristika 3) | Svaki prikaz dobije adresu (`?ansicht=…`) i unos u povijest. |
| D4 | 2 | Fahrgast ima 9 odjeljaka i 3159 px (prijava, Abo, Fahrtenbuch, Erfolge, Bilanz, ime, Heimat, podaci, pomoć). Skokovi na vrhu pomažu, ali to su dvije različite stvari. (Miller, Gestalt) | Podijeliti: **„Mein Spiel“** (Bilanz, Erfolge, Fahrtenbuch, Karte) i **„Konto“** (prijava, ime, Heimat, Abo, podaci). |
| J2 | 2 | Fahrgast kod prijavljenog počinje s „Konto“ i velikim gumbom „**Abmelden**“; Erfolge su na 1200 px, Bilanz na 1660 px; stranica 3363 px, 492 riječi. | Potvrđuje D4: „Mein Spiel“ (Bilanz, Erfolge, Fahrtenbuch) gore; „Konto“ (prijava, Abo, ime, Heimat, podaci) zasebno, Abmelden na dnu. |
| E1 | **3** | Početak traži da igrač razumije dva pojma: „Zufälliger Gegner“ (traži online, „lass diese Seite offen“) i „Offenes Duell“, uz dva odlomka objašnjenja (12). (Hick, heuristika 8) | **Jedan gumb „Duell starten“:** igrač odmah igra; protivnika sustav nađe sam (tko je online ili tko dođe kasnije). |
| I3 | 2 | Oba igrača kliknu „Zufälliger Gegner“, pa oba **još jednom** potvrđuju „Mitspielen? (noch 27 s)“. Onome tko je upravo kliknuo to je drugi klik za istu odluku. (heuristika 7, Hick) | Uz E1 (jedan gumb): potvrdu traži samo onaj tko čeka dulje od ~20 s; tko je upravo kliknuo, ulazi odmah. |
| I4 | 2 | „Živi“ duel nije živ: drugi igrač 1–3 min gleda stranicu dok prvi igra svih 15 pitanja; stranica se osvježava svakih 15 s, pa „Los geht’s“ kasni još do 15 s nakon što je prvi gotov (izmjereno: nakon 10 s još staro stanje, nakon 20 s novo). (23) (Doherty: > 400 ms bez povratne informacije) | **Manje:** dok čeka, „X spielt · Runde 2 von 5“ i osvježavanje svakih 3–5 s na toj stranici. **Veće (odluka):** drugi igra rundu čim je prvi završi (po rundama, ne nakon svih 5). |
| I7 | 1 | Prvi igrač bira područje u svakoj rundi i može 5× izabrati isto (odigrao sam 5× Geografie). | Odluka: izabrano područje ne nudi se u sljedećoj rundi (raznolikije, pravednije protivniku). |
| I8 | 1 | Crvena brojka „1“ na Freunde svijetli i igraču dok sam igra svoj duel. | Brojka = samo „netko čeka na tebe“, ne duel koji upravo igram. |
| I9 | 2 | Nakon **svakog** duela, i protiv slučajnog protivnika, najviše mjesta zauzima poziv u vlastitu Freundesligu (odlomak + izbornik lige + gumb) (21). | Jedan red „X in Freundesliga einladen ›“; izbor lige tek nakon dodira. |
| E4 | 1 | Ime gosta „Fahrgast-15716593“ je dugo i lomi se u dva reda. | Kraće zadano ime (npr. „Fahrgast 4711“) i poziv da upiše nadimak. |
| J8 | 1 | Prijavljeni igrač bez nadimka svugdje je „Fahrgast-95819178“ (liga, duel, tablica) – igra ga nigdje ne pozove da upiše ime. Uz E4. | Nakon prijave ili prvog ulaska u ligu jedno pitanje: „Wie sollen dich deine Freunde sehen?“ |
| L1 | 2 | Pozivnica glasi „**Fahrgast-95819178** lädt dich in die Freundesliga „UX-Test“ ein“ (31) – prijatelja poziva broj, ne osoba. Pojačava J8. | Prije prve pozivnice jedno pitanje „Wie sollen dich deine Freunde sehen?“; u pozivnici nadimak. |
| L2 | 2 | Novi član, čim uđe, iznad tablice čita „Ältere Tage und die ganze Liga-Geschichte gibt es mit dem Abo. Zum Abo“ (32). Prva rečenica u ligi je prodaja – i nije usklađena s F1 / F3. | Pokazati tek kad dodirne „Gestern“ ili stariji dan. |
| L7 | 1 | Izbornik lige: „✓ heute gefahren“ stoji uz Bundesligu i Regio West, ali ne uz Regio Nord, koja je danas vožena (Fahrtenbuch pokazuje N) – oznaka se čita iz preglednika, ne iz računa. (heuristika 1) | Oznaku uzeti s poslužitelja za prijavljenog igrača. |

## 4. Uz to
Najveći sprint – dira pravila duela na poslužitelju (runde, teme). Prije izvedbe razdvojiti na 29a (navigacija, Fahrgast) i 29b (Duell).

## 5. Pravila izvedbe
Kao svaki sprint: kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.
