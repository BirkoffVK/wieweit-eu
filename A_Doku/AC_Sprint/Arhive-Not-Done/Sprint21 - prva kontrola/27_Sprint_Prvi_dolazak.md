# 27 — Sprint: Prvi dolazak

> **Stanje:** prijedlog iz procjene UI/UX (Sprint 21, prva kontrola), **nije započet** – Kresimir 23. 11. 2026: „ne krećemo još sa sprintom 25“.
> Izvor: `01_Nalazi_cjeloviti_izvjestaj.md` (ista mapa); oznake nalaza i brojevi snimaka (`21a_snimke/`) su iz tog izvještaja.
> Nalazi i prijedlozi su prepisani doslovno. Zlatna pravila: `../21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Novi igrač za nekoliko sekundi shvaća što radi: pravilo iznad izbora, kratki uvod, pojmovi objašnjeni tamo gdje se prvi put pojave.

**Opseg:** 4 nalaza (težina 4: 0 · 3: 1 · 2: 3 · 1: 0) · veličina: srednji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **B5:** nakon odgovora pokazati koliko je odgovor rijedak (Kresimir 23. 11.).

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| A1 | **3** | Novi igrač vidi odmah „Woher fährst du?“ i tri kolodvora. Rečenica koja objašnjava igru („8 Fragen – je seltener deine Antwort, desto weiter …“) je ispod karte, na mobitelu ≈ 1000 px niže (01, 02). (1.6 onboarding, heuristika 10) | Pri prvom dolasku kratki uvod u 3 koraka s primjerom (pitanje → rijedak odgovor → brže vozilo → osvojena polja), „Los geht's“. Glavno pravilo u jednoj rečenici **iznad** izbora kolodvora. |
| A3 | 2 | Pojmovi bez objašnjenja: „Tagesdreieck“, „Felder“, u zaglavlju tijekom vožnje „2.099 km² · 4 %“ (04). (heuristika 2) | Kratki opis pri prvom pojavljivanju; u zaglavlju „erobert“ uz broj. |
| A5 | 2 | „Dein Logo hier? Sponsor werden“ stoji na početnom zaslonu svakom novom igraču (02). (heuristika 8) | Maknuti s početnog zaslona; ostaviti u Tagesbilanzu i dodati u Mehr („Werben bei Wie weit?“). |
| B5 | 2 | Nakon odgovora vidi se vozilo, ali ne i **koliko je odgovor bio rijedak** – a to je srž igre. (heuristika 1, 1.6 povratna informacija) | Uz vozilo kratko „selten / häufig“ ili postotak (ako se smije pokazati prije ponoći – odluka). |

## 4. Uz to
Uvod mora poštovati pravilo 1.7 – tri kratka koraka, bez odlomaka.

## 5. Pravila izvedbe
Kao svaki sprint: kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.
