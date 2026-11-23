# 30 — Sprint: Pristupačnost i dosljedan izgled

> **Stanje:** prijedlog iz procjene UI/UX (Sprint 21, prva kontrola), **nije započet** – Kresimir 23. 11. 2026: „ne krećemo još sa sprintom 25“.
> Izvor: `01_Nalazi_cjeloviti_izvjestaj.md` (ista mapa); oznake nalaza i brojevi snimaka (`21a_snimke/`) su iz tog izvještaja.
> Nalazi i prijedlozi su prepisani doslovno. Zlatna pravila: `../21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Kontrast, dodirne površine, veličine slova i naslovi po WCAG 2.2 AA i platformskim smjernicama.

**Opseg:** 8 nalaza (težina 4: 0 · 3: 0 · 2: 5 · 1: 3) · veličina: srednji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- Nema posebnih odluka; vrijede zlatna pravila.

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| G1 | 2 | **Kontrast, svijetla tema:** poveznice 3,5 : 1 (treba 4,5); žuti brojevi „+82 km“, odbrojavanje 3,9 : 1; „Stand: 14:53“ 2,8 : 1; podnožje 2,9 : 1; onemogućen gumb 2,9 : 1. Tamna tema: sitni „km²“ 3,45 : 1. (1.3) | Tamnije nijanse triju boja (poveznica, žuti tekst, sivi tekst) – jedna izmjena na jednom mjestu. |
| G2 | 2 | **Dodirne površine < 44 px:** gumbi u zaglavlju 34 × 34, izbornik liga 107 × 27, „Replay“ / „Kamera folgt“ 31–35 px, strelice kalendara, poveznice u tekstu 22 px. (Fitts) | Najmanje 44 px za sve gumbe; poveznice s većim razmakom. |
| G3 | 2 | **Sitan tekst:** natpisi donje navigacije 10,9 px, „Anzeige“ 9,9 px, podnožje 11 px. Starijim igračima premalo. | Najmanje 12 px, navigacija 12–13 px. |
| G4 | 2 | U CSS-u je petnaestak veličina slova između 0,7 i 1,35 rem (0,75 / 0,78 / 0,8 / 0,82 / 0,85 / 0,88 / 0,9 / 0,92 / 0,95 …). (heuristika 4, Gestalt) | Ljestvica od 5 veličina. |
| G5 | 2 | Nema naslova `h1`; „Heute“ ima samo dva `h3`. Čitači zaslona nemaju strukturu. | `h1` po prikazu, redom `h2` / `h3`. |
| G6 | 1 | Tamna tema: ikone 👥 i 👤 su tamne na tamnom (19). | Svjetlija podloga ikone ili vlastite ikone. |
| G7 | 1 | Logo sponzora u legendi je visok 14 px – nečitljiv (02); nakon odgovora 20 px (07). | U legendi samo „Anzeige“ + ime ili ništa; nakon odgovora 28–32 px. |
| F4 | 1 | Stranica Regio lige za gosta je prazna (samo tekst i dva gumba) (17). | Pokazati današnji trokut i kartu regije kao mamac. |

## 4. Uz to
Dodatno iz ocjene (odjeljak 10.3 izvještaja, bez vlastite oznake): rezultat odgovora u vožnji najaviti čitaču zaslona (`aria-live` u `components/spiel`); animacija vožnje i Replay neka poštuju „smanji pokrete“.

## 5. Pravila izvedbe
Kao svaki sprint: kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.
