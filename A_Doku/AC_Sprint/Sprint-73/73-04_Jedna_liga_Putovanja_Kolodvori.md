# 73-04 Jedna liga: Putovanja i Kolodvori

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 3.9, 3.10, 4.4.
Aplikacija: `B_App/web` (statičke stranice `/de/reisen/`, `/de/reisen/<datum>/`, `/de/bahnhof/`, `/de/bahnhof/<id>/`). Tekstovi: da.
Admin dio iste odluke je u [73-09](73-09_Admin_tekstovi_i_stanja.md).

## Odluka Kresimira (8. 12.)

> „Bundesliga“ i „Regio-Liga“ više ne postoje. Postoji **samo jedna liga**, različita po jeziku i jezičnoj varijanti.

## Nalazi

| # | Nalaz (provjereno 8. 12.) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | Stari pojmovi na stranicama Putovanja i dana: **„Bundesliga“, „Regio-Liga“, „Tagesdreieck“ / „dnevni trokut“, „im Dreieck“.** | [reisen de](../Sprint-72/snimke/gost-de-mob-35-reisen-vrh.jpg) · [dan](../Sprint-72/snimke/gost-de-mob-37-reisen-dan.jpg) · [putovanja hr](../Sprint-72/snimke/gost-hr-mob-19-putovanja.jpg) · [pc](../Sprint-72/snimke/gost-de-pc-04-reisen.jpg) | Ukloniti nazive liga i trokuta; opisati dan samo trasom („Magdeburg → Saarbrücken · 700 km“). Pretražiti sve ključeve i kod za `bundesliga`, `regio`, `dreieck` / `trokut`. | `web/app/de/reisen/…`, `web/app/de/bahnhof/…`, `web/scripts/build-alle.mjs`, `web/texte/*.json` |
| 2 | Popis kolodvora: filtar **„Alle 81 / Bundesliga 81“** – dva gumba s istim brojem. | [bahnhöfe](../Sprint-72/snimke/gost-de-mob-39-bahnhoefe.jpg) | Ukloniti filtar po ligi (ostaje jedna liga). | stranica `/bahnhof/` |
| 3 | **„Jetzt spielen“ / „Igraj sada“** nudi se i kad je današnja vožnja već odvožena. | [reisen](../Sprint-72/snimke/gost-de-mob-35-reisen-vrh.jpg) · [kolodvor hr](../Sprint-72/snimke/gost-hr-mob-20-kolodvor.jpg) | Stranice su statičke: ili neutralan tekst („Zur heutigen Fahrt“ / „Na današnju vožnju“) ili provjera stanja na klijentu. | iste stranice |
| 4 | Na stranici **jučerašnjeg** dana piše „Vorläufig bis Mitternacht“. | [dan](../Sprint-72/snimke/gost-de-mob-37-reisen-dan.jpg) | Oznaka samo za tekući dan. | stranica dana |
| 5 | „Steckbrief“ kolodvora: **redovi bez oznaka** (broj stanovnika, visina – samo brojevi). | [steckbrief](../Sprint-72/snimke/gost-de-mob-41-bahnhof-steckbrief.jpg) | Natpis uz svaki redak („Einwohner“, „Höhe“ …), kroz tekstove. | stranica kolodvora |
| 6 | Fotografije kolodvora učitavaju se dulje od 5 s (zamjenska slika radi). | [kolodvor](../Sprint-72/snimke/gost-de-mob-40-bahnhof-magdeburg.jpg) · [slika hr](../Sprint-72/snimke/gost-hr-mob-21-kolodvor-slika.jpg) | Manja inačica slike (širina zaslona), `loading="lazy"` izvan prvog zaslona, zadane dimenzije. | stranica kolodvora |
| 7 | PC: fotografija ostavlja prazan desni dio; stranica dana ima prazan treći stupac. | [bahnhof pc](../Sprint-72/snimke/gost-de-pc-05-bahnhof.jpg) · [dan pc](../Sprint-72/snimke/gost-de-pc-06-reisen-dan.jpg) | Raspored u dva stupca ili puna širina. | `globals.css` |

## Otvoreno

- Nije provjereno postoje li stari nazivi liga i drugdje u igri izvan ovih stranica (npr. `Ligen.tsx`, `LigaWahl.tsx`, `LigaExtras.tsx`) – pretraga po kodu i tekstovima to pokazuje u minuti.
- Kako nazvati jedinu ligu igraču (ili je uopće ne imenovati) – ako se pokaže da je naziv negdje potreban, pitati Kresimira.

## Gotovo kad

Pretraga `Bundesliga|Regio|Dreieck|trokut` po `web/` (kod i tekstovi) ne vraća ništa što igrač vidi.

## Izvedeno (8. 12. 2026)

**Odluka Kresimira (8. 12.):** jedina liga **nema ime** – samo „Ljestvica“; gdje se lige moraju razlikovati, razlikuju se po jeziku.

**Kod**
- Naziv lige: `web/lib/liga.ts` `ligaName`, `worker/src/seiten.ts` `ligaTitel`, `worker/src/bahnhof.ts` `ligaName` → naziv jezika (`sprachName`, npr. „Deutsch (Deutschland)“) umjesto „Bundesliga“. Prikazuje se samo gdje ima više igara (izbornici, oznake u Fahrtenbuchu i Statistici).
- #1 Reisen / dan: trasa dana „Göttingen → Berchtesgaden“ (prije „ · “ iz trokuta) – naslov, opis, popis dana, kartica „Gestern“.
- #2 `/de/bahnhof/`: filtar po ligi i oznake lige uz kolodvor uklonjeni (filtar se vraća sam ako ikad bude više igara); „Heute auf der Strecke des Tages“ bez naziva lige.
- #4 „Vorläufig bis Mitternacht“ samo za tekući dan (`seiten.ts`, `heuteZone()`).
- #5 Steckbrief: redak „Im Spiel: Bundesliga“ uklonjen; „Einwohner“ / „Höhe“ s natpisom u lijevom stupcu (novi ključevi `bahnhof.einwohner_label`, `bahnhof.hoehe_label`). Dani na stranici kolodvora: trasa „A → B“ umjesto „mit {andere}“.
- #6 Fotografije: originali su 140–250 KB iz Storagea s `Cache-Control: no-cache`. Sada smanjena inačica preko Supabase `render/image` (`width` 480 / 800 / 1200, `srcset` + `sizes`; npr. Magdeburg 222 KB → 87 KB na 640 px). Slika kolodvora je na prvom zaslonu → bez `lazy`, `fetchpriority="high"`; kartice na stranici dana `lazy`. Pomoćne funkcije `bildUrl` / `bildSrcset` u `seiten.ts`.
- #7 PC (`worker/src/stil.ts`): fotografija kolodvora preko cijelog stupca (16 : 7), kartice kolodvora dana `auto-fit` (2 kartice bez praznog trećeg stupca).
- `npx tsc --noEmit` (web, worker) bez grešaka.

**Tekstovi** – SQL `supabase/migrations/Done/20261208200000_sprint73_04_jedna_liga.sql`, **izveo Claude**; zrcala `web/texte/*.json` usklađena.
- Svi jezici, programski: iz `meta.beschreibung` uklonjeno „– Bundesliga und Regio-Ligen“, iz `bahnhof.liste_intro` legenda „B = Bundesliga, N/O/W/S/By = Regio-Liga“.
- 18 ključeva preveden u 34 jezika (+ varijante bs-BA, es-AR, es-MX, sr-ME): `bahnhof.*_dreieck` → „Strecke des Tages“ (hr „ruta dana“, isti izraz kao postojeći `worker.tag_strecke` u svakom jeziku), `bahnhof.liste_beschreibung`, `worker.bahnhoefe_alle`, `worker.reisen_beschreibung`, `server.von_nach_falsch`, `tipp.liga_zusammen` (bez „oder Region“), `liga.wahl_aria`, `ligen.spiel_auswahl*`, `spiel.zur_bundesliga` → „Zum Spiel“.
- #3 `worker.jetzt_spielen` / `worker.heute_spielen` → „Zur heutigen Fahrt“ / „Na današnju vožnju“ – neutralno, točno i kad je vožnja već odvožena (stranice su statične).
- Provjera u bazi: 0 tekstova s „Bundesliga / Regio-Liga / Tagesdreieck / dnevni trokut“ (osim duel teme „Fußball & Bundesliga“ – nogomet – i nekorištenog ključa `liga.bundesliga`).

**Za Kresimira:** build igre (`npm run build`) + worker (`npm run deploy`).

**Otvoreno (nije provjereno):** označava li baza (`heute`) kao „danas na trasi“ i **cilj** dana – onda bi popis kolodvora i stranica cilja otkrivali cilj koji je u igri skriven do kraja vožnje. Nije dio ovog nalaza; vrijedi provjeriti funkciju u bazi.

### 73-04b – cilj skriven i na stranicama kolodvora (8. 12. 2026)

Otvoreno pitanje iz „Izvedeno“ provjereno: **da, otkrivalo je cilj.** `daily_offers.stations` je od Sprinta 60 `[Von, Ziel]` (danas `magdeburg, saarbruecken`), a `bahnhof_liste.heute` i `bahnhof_seite.heute` uzimali su oba – Saarbrücken je na popisu kolodvora imao 🎫 i na svojoj stranici „danas na ruti dana“. SQL `20261208290000_sprint73_04b_cilj_skriven_na_kolodvorima.sql` izveden → `migrations/Done/`: za danas samo polazište (`stations[1]`); zatvoreni dani nepromijenjeni. Provjereno: `bahnhof_liste('de').heute = ["magdeburg"]`, `bahnhof_seite('saarbruecken').heute = false`. Bez builda – Worker čita bazu (vidi se kad istekne predmemorija stranice).
