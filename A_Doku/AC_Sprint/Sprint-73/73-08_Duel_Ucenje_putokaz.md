# 73-08 Duel, Učenje, putokaz

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 3.8, 3.12, 6.2, 7.
Aplikacija: `B_App/web`. Tekstovi: da.

## Nalazi – Duel

| # | Nalaz (provjereno 8. 12.) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | U popisu piše samo **„Otvoreni duel“ / „Offenes Duell“ – bez imena protivnika**; dva retka se ne razlikuju. | [hr mob](../Sprint-72/snimke/prij-hr-mob-02-duel.jpg) · [de mob](../Sprint-72/snimke/prij-de-mob-02-duell.jpg) · [hr pc](../Sprint-72/snimke/prij-hr-pc-06-duel.jpg) | Naslov retka = nadimak protivnika (ili „traži se protivnik“); stanje ostaje u drugom retku. | `web/components/Duell.tsx` |
| 2 | **„Pokreni duel“ odmah počinje tražiti protivnika**, bez potvrde ili objašnjenja; troši voznu kartu. | [duel](../Sprint-72/snimke/prij-hr-mob-02-duel.jpg) · [runda](../Sprint-72/snimke/prij-hr-mob-03-duel-runda.jpg) | Uz gumb napisati cijenu („1 vozna karta“); mogućnost odustajanja dok se traži. | `Duell.tsx`, `spiel/HeuteDuell.tsx` |
| 3 | PC: popis duela je vrlo širok i prazan. | [hr pc](../Sprint-72/snimke/prij-hr-pc-06-duel.jpg) | Najveća širina retka ili dva stupca. | `globals.css` |

## Nalazi – Učenje

| # | Nalaz | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 4 | **Otvaranje traje 5–9 s** na „Lädt …“ bez napretka. | [učitava](../Sprint-72/snimke/gost-de-mob-29-lernen-ucitava.jpg) | Izmjeriti što se učitava (veličina podataka, broj upita); kostur popisa odmah, podaci po liniji tek pri otvaranju linije. | `web/components/Lernen.tsx`, `lernen/Uebersicht.tsx` |
| 5 | Oznaka **„123 · Zahlen“ / „123 · Brojevi“ ispisana dvaput**. | [popis de](../Sprint-72/snimke/gost-de-mob-30-lernen-popis.jpg) · [hr](../Sprint-72/snimke/gost-hr-mob-16-ucenje.jpg) | Jedna oznaka. | `lernen/Uebersicht.tsx`, `lernen/ZahlenStrecke.tsx` |
| 6 | **„✕ Abbrechen“ zauzima cijeli vlastiti red** na mobitelu. | [kviz](../Sprint-72/snimke/gost-de-mob-32-lernen-kviz.jpg) · [hr](../Sprint-72/snimke/gost-hr-mob-18-ucenje-kviz.jpg) | U red s brojačem pitanja (desno). | `lernen/LernFahrt.tsx` |

„1 Tage in Folge“ je u [73-03](73-03_Tekstovi_bez_padeza.md).

## Nalazi – putokaz

| # | Nalaz | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 7 | **Putokaz se ponaša kao povijest**: „Heute › So funktioniert's › Fahrgast › Erfolge“ i lomi se u dva reda. | [erfolge](../Sprint-72/snimke/gost-de-mob-48-erfolge.jpg) · [fahrgast](../Sprint-72/snimke/gost-de-mob-45-fahrgast-vrh.jpg) | Putokaz = mjesto u strukturi („Heute › Fahrgast › Erfolge“), ne put kojim je igrač došao; najviše tri razine. | `web/components/Pfad.tsx`, `Ansichten.tsx` |

## Ne dirati

„Ocjena 1000“, kartice Dueli · Ljestvica, „Statistika ›“, „Runda 2 od 5 · Odaberi područje“, jasno označen odabrani odgovor, obojene oznake linija u Učenju – potvrđeno da radi.

## Otvoreno

- Cijeli duel do kraja nije odigran (jedna runda, tri pitanja); završni ekran duela nije pregledan.
- Sadržaj pitanja duela (pitanje otkriva odgovor, „izmjenjivač gravitacije“, Stihl u Znanosti) → [73-11](73-11_Sadrzaj_pitanja.md).

## Gotovo kad

Dva otvorena duela razlikuju se po imenu; Učenje pokaže popis linija unutar ~2 s; putokaz na mobitelu stane u jedan red.

## Izvedeno (8. 12. 2026)

Kod: `web/components/Duell.tsx`, `Lernen.tsx`, `lib/lernenDaten.ts`, `lernen/Uebersicht.tsx`, `lernen/LernFahrt.tsx`, `Spiel.tsx`, `web/app/globals.css`. SQL `20261208250000_sprint73_08_duell_tekstovi.sql` izveden → `migrations/Done/` (3 ključa × 33 jezika). `tsc` čist.

| # | Što je napravljeno |
|---|---|
| 1 | „Otvoreni duel“ je duel u koji se još nitko nije uključio – imena protivnika nema. Naslov retka sada: aktivan bez protivnika → „Gegner wird gesucht“ / „Traži se protivnik“, istekao / povučen bez protivnika → „Ohne Gegner“ / „Bez protivnika“; s protivnikom ime kao prije. Stanje (runda, isteklo …) ostaje u drugom retku. |
| 2 | Ispod „Duell starten“ (prijavljeni): „Kostet 1 Fahrschein – kommt kein Duell zustande, bekommst du ihn zurück.“ (baza: rezervacija pri traženju, povrat ako duel ne počne – `fahrschein_rueck`). Odustajanje dok se traži već postoji („Suche beenden“ / „Prekini traženje“). Traka „Duell“ na Heute i dalje odmah otvara traženje (s istim gumbom za prekid). |
| 3 | PC (≥ 900 px): popis duela u dva stupca. |
| 4 | **Izmjereno:** struktura Lernena 527 KB, paket jezika ~2,2 MB (de 2.335 KB, hr 2.189 KB) – prvo otvaranje preuzima ~5 MB, sve prije prikaza izbornika, i to redom (struktura pa paketi). Sada se struktura i paketi učitavaju istodobno, a izbornik linija se prikaže čim stigne struktura; otvorena linija, vožnja i dolazak čekaju pakete („Lädt …“). Ponovna otvaranja su iz predmemorije na uređaju (IndexedDB) kao i prije. Daljnje smanjenje (rečenice po liniji tek pri otvaranju linije) traži promjenu `lern_paket` u bazi – nije rađeno. |
| 5 | U izborniku linije (padajući) samo naziv – oznaka „123“ / broj je već u znaku lijevo. |
| 6 | Kviz Lernena: tekst brojača u vlastitom bloku (lomi se unutra), „✕ Abbrechen“ ostaje u istom redu desno. |
| 7 | Putokaz = mjesto u strukturi: glavna stranica s koje se došlo › Fahrgast › podstranica (Erfolge, Statistik, Deine Karte), najviše tri razine; „So funktioniert's“ i Fahrgast izravno pod glavnom stranicom. Koraci puta otvaraju tu stranicu (više ne „n koraka natrag“ kroz povijest). Mobitel: jedan red, koraci se po potrebi skraćuju s „…“, naslov ostaje cijeli. |

Za Kresimira: web `npm run build` → worker `npm run deploy`.

### 73-08b – rečenice po liniji (8. 12. 2026, zahtjev Kresimira)

SQL `20261208280000_sprint73_08b_lernen_saetze_po_liniji.sql` izveden → `migrations/Done/`. Nove funkcije (čitaju svi, `stable`):
`lern_paket_basis(p_sprache)` – paket jezika bez rečenica (de **924 KB** umjesto 2,3 MB) i `lern_saetze(p_sprache, p_linie)` – rečenice samo za šifre sa stanica te linije (**140–210 KB** po liniji, 10 linija). Verzija ista kao u `lern_version`. `lern_paket` ostaje (stara objavljena igra radi do novog builda).

Kod: `web/lib/lernenDaten.ts` (paket = `lern_paket_basis`, predmemorija `basis:<jezik>`; `lernSaetzeLaden(daten, linija, jezici)` upisuje rečenice u pojmove, predmemorija `saetze:<jezik>:<linija>`; stari `paket:*` se briše s uređaja), `web/lib/server.ts` (nove funkcije u `lernRpc`), `web/components/Lernen.tsx` (rečenice se učitavaju pri otvaranju linije; polazak vožnje i Kontrolni kolodvor ih pričekaju; bez veze vožnja radi s ostalim vrstama pitanja). Prvo otvaranje Lernena: ~0,5 MB struktura + 2 × ~0,9 MB paketa (prije ~5 MB), linija +~0,3 MB za oba jezika.
