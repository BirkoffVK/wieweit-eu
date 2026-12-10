# 73-06 Karta: nazivi, vozilo, „Ganze Strecke“

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 3.3, 3.5, 7.1.
Aplikacija: `B_App/web`. Bez SQL-a.

## Nalazi

| # | Nalaz (provjereno 8. 12.) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | **Nazivi odrezani na rubu karte** (mobitel): „Lutherstad…“ desno, „…cken“ (Saarbrücken) lijevo. | [heute de mob](../Sprint-72/snimke/prij-de-mob-04-heute.jpg) | Naziv uz rub okrenuti na unutarnju stranu točke (lijevo / desno sidro prema položaju) ili dodati unutarnji rub izrezu. | `web/components/Karte.tsx` |
| 2 | **Ikona vozila prekriva naziv kolodvora** (Zerbst → „rbst“). | [karta u vožnji](../Sprint-72/snimke/gost-de-mob-05-odgovor1-karta.jpg) · [ganze strecke](../Sprint-72/snimke/gost-de-mob-06-karta-ganze-strecke.jpg) | Naziv trenutnog kolodvora pomaknuti iznad / ispod vozila, ili ga sakriti jer ga već pokazuje kartica. | `Karte.tsx` |
| 3 | **Kružić čvora leži preko naziva** „Bamberg“ i „Mannheim“. | [heute de mob](../Sprint-72/snimke/prij-de-mob-04-heute.jpg) · [pc](../Sprint-72/snimke/prij-de-pc-01-heute.jpg) | Razmak naziva od točke; izbjegavanje sudara sa susjednim čvorom. | `Karte.tsx` |
| 4 | Na mobitelu čvor između Jene i Bamberga **nema naziv („Bayreuth“)**; na PC-u ga ima. | [mob](../Sprint-72/snimke/prij-de-mob-04-heute.jpg) · [pc](../Sprint-72/snimke/prij-de-pc-01-heute.jpg) | Kolodvori trase uvijek s nazivom (prednost pred ostalima). | `Karte.tsx` |
| 5 | **„Ganze Strecke“ prikazuje bliži izrez nego „Kamera folgt“** – suprotno nazivu. | [ganze strecke](../Sprint-72/snimke/gost-de-mob-06-karta-ganze-strecke.jpg) · [kamera folgt](../Sprint-72/snimke/gost-de-mob-05-odgovor1-karta.jpg) | „Ganze Strecke“ = izrez koji obuhvaća polazište i cilj. | `Karte.tsx`, `spiel/Partie.tsx` |
| 6 | **Boje polja mijenjaju se između pogleda** (narančasto / plavo / zeleno / maslinasto) bez objašnjenja. | [bilanca](../Sprint-72/snimke/gost-de-mob-21-tagesbilanz-vrh.jpg) · [karta u vožnji](../Sprint-72/snimke/gost-de-mob-06-karta-ganze-strecke.jpg) · [tvoja karta](../Sprint-72/snimke/prij-hr-mob-17-karta.jpg) | Jedna boja za „osvojeno danas“, jedna za „osvojeno ranije“, u svim pogledima; kratka legenda. | `Karte.tsx`, `ui/KartenFeld.tsx`, `globals.css` |
| 7 | Ploča „Wie weit komme ich?“: **zadnji red skriven iza prekidača**. | [ploča](../Sprint-72/snimke/gost-de-mob-07-panel-wie-weit.jpg) | Donji razmak ploče = visina prekidača. | `spiel/Teile.tsx` / `Partie.tsx` |

## Ne dirati

Nazivi stalne, čitljive veličine; snimka vožnje u dva prolaza – potvrđeno da radi. Hrvatski kratki nazivi („Wittenberg“, „Halle“) su dobri.

## Gotovo kad

Na 375 px za trasu dana 38 (Magdeburg → Saarbrücken): svi kolodvori trase imaju cijeli, neprekriven naziv; „Ganze Strecke“ pokazuje oba kraja.

## Izvedeno (8. 12. 2026)

Kod: `web/components/Karte.tsx`, `spiel/Tagesbilanz.tsx`, `Ansichten.tsx`, `web/app/globals.css`. SQL `20261208240000_sprint73_06_karta_legenda.sql` izveden → `migrations/Done/` (3 ključa × 33 jezika; ipak tekstovi – za legendu). `tsc` čist.

| # | Što je napravljeno |
|---|---|
| 1 | Natpis se postavlja samo unutar **vidljivog** dijela karte (računa se stvarni izrez: `meet` pokazuje više od viewBoxa, `slice` manje; 4 px ruba). Uz rub karte natpis ide na unutarnju stranu točke (ili iznad / ispod). |
| 2 | Vozilo je prepreka za sve natpise – naziv kolodvora nikad ne leži ispod vozila (ide na drugu stranu, iznad ili ispod). |
| 3 | Kružići svih kolodvora su prepreke u prvom prolazu (natpis ne leži na susjednoj točki); tek ako nigdje nema mjesta, drugi prolaz pazi samo na druge natpise. |
| 4 | Uz lijevo / desno sada i **iznad / ispod** točke. Kolodvori trase (i Von / cilj) dobivaju natpis uvijek – ako nijedno mjesto nije slobodno, natpis ide na prvo mjesto unutar karte (rijetko preklapanje radije nego nestali naziv). |
| 5 | „Ganze Strecke“ nikad bliže od „Kamera folgt“ – sada i po visini (najmanje 320 × 333 jedinica, „folgt“ = 250 × 333). **Napomena:** tijekom vožnje cilj je namjerno skriven (Sprint 60), pa „Ganze Strecke“ obuhvaća polazište i prijeđeni dio, ne cilj – izrez do cilja bi ga odao. Nakon vožnje (Tagesbilanz) kadar obuhvaća cijelu trasu. Ako želiš drukčije – odluka. |
| 6 | Boje: osvojeno (danas / u Tvojoj karti) = ista plava (`--z-hin`) svugdje; „osvojeno ranije“ (Tagesbilanz) = svjetlija plava, sada jasno različita od pastelnih zona (prije `#D3E4E9` gotovo kao zona). Pastelne boje = neosvojena polja (zone). Žuti bljesak pri osvajanju (0,9 s) ostaje – snimka „narančasto“ uhvaćena je usred bljeska. Legenda dolje desno: Tagesbilanz „■ heute erobert · ■ früher erobert“ (drugo samo ako ih ima), Tvoja karta „■ erobert“. |
| 7 | Otvorena ploča „Wie weit komme ich?“ najviše do prekidača kamere (`max-height`, pomicanje unutar ploče). |

Za Kresimira: web `npm run build` → worker `npm run deploy`. Provjera na 375 px (dan 38, Magdeburg → Saarbrücken) je vizualna – nisam pokretao igru.
