# 73-07 Tvoja karta (provjera), Statistika, Putnik

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 3.11, 3.12, 6.3–6.5, 7.
Aplikacija: `B_App/web`. SQL: možda (ovisi o nalazu 1).

## Odluka Kresimira (8. 12.)

> „Tvoja karta“: **treba provjera** odakle se čita.

## Nalazi

| # | Prio | Nalaz (provjereno 8. 12., račun Kresimir-Test) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|---|
| 1 | A | **„Tvoja karta“ pokazuje 9,5 % / 6 od 81 / 1 dan, a Statistika za isti račun 91,8 % „Njemačka osvojena“ i 33 službene vožnje.** Pretpostavka pri pregledu: karta čita podatke uređaja (lokalno), statistika bazu. Na tom uređaju je odvožena jedna vožnja (kao gost, pa preuzeta prijavom). | [tvoja karta](../Sprint-72/snimke/prij-hr-mob-17-karta.jpg) · [statistika](../Sprint-72/snimke/prij-hr-mob-09-statistika.jpg) | **Prvo provjeriti u kodu** odakle karta uzima osvojena polja. Prijavljenom igraču vrijedi baza (jedini izvor istine); lokalno samo gostu. Ako je uzrok drugi – opisati ga u „Izvedeno“. | `web/components/Karte.tsx`, `FahrgastKarten.tsx`, `Statistik.tsx`, `web/lib/spieldaten.ts` |
| 2 | B | **Statistika: nazivi područja odrezani** – mobitel: „Znanje i teh…“, „Wissen & Te…“, „Sport & Frei…“, „Kultur & Me…“, „Bunt gemis…“; **i na PC-u** „Sport i slobodno …“, gdje mjesta ima. | [hr mob](../Sprint-72/snimke/prij-hr-mob-09-statistika.jpg) · [de mob](../Sprint-72/snimke/prij-de-mob-03-statistik.jpg) · [hr pc](../Sprint-72/snimke/prij-hr-pc-02-statistika.jpg) | PC: širi stupac naziva. Mobitel: naziv u vlastitom retku iznad trake (ili prijelom u dva reda). | `Statistik.tsx`, `globals.css` |
| 3 | B | Statistika – dno: **osam sklopljenih odjeljaka** (Odgovori, Tijek, Vožnje, Najbolje vožnje, Karta, Nizovi, Radar, Duel) bez sažetka u naslovu. | [hr pc dno](../Sprint-72/snimke/prij-hr-pc-03-statistika-dno.jpg) · [mob dno](../Sprint-72/snimke/prij-hr-mob-10-statistika-dno.jpg) | Jedan broj uz svaki naslov (npr. „Vožnje · 33“, „Duel · 1000“). | `Statistik.tsx`, `ui/Abschnitt.tsx` |
| 4 | B | **„Tvoji jezici: Deutsch (Deutschland) · njemački“** dok je sučelje hrvatsko – nije jasno je li to jezik sučelja ili sadržaja. | [putnik pc](../Sprint-72/snimke/prij-hr-pc-05-putnik-postavke.jpg) | Provjeriti što polje prikazuje; natpis koji to kaže („Jezik pitanja“ / „Jezici u kojima si igrao“). Ako se sadržaj nije prebacio s jezikom sučelja – javiti Kresimiru. | `Fahrgast.tsx` |
| 5 | B | **Dijalog računa: stranica iza dijaloga se pomiče.** Vrijedi i za prijavljenog („Račun i pretplata“). | [dijalog gost](../Sprint-72/snimke/gost-de-mob-44-konto-dijalog.jpg) · [pc](../Sprint-72/snimke/gost-de-pc-07-konto-dijalog.jpg) | Zaključati pomicanje pozadine dok je dijalog otvoren. | `Konto.tsx`, `globals.css` |
| 6 | B | Gost u dijalogu računa odmah vidi **velik zeleni gumb „Abo“**. | [dijalog gost](../Sprint-72/snimke/gost-de-mob-44-konto-dijalog.jpg) | Gostu prvo prijava; „Abo“ kao sporedna poveznica. | `Konto.tsx`, `Abo.tsx` |
| 7 | C | „Sponsor werden“ / „Postani sponzor“ u **zadanoj plavoj boji** preglednika. | [fahrgast dno](../Sprint-72/snimke/gost-de-mob-47-fahrgast-dno.jpg) · [hr](../Sprint-72/snimke/gost-hr-mob-27-putnik-dno.jpg) | Stil poveznice sustava. | `Sponsor.tsx`, `globals.css` |
| 8 | C | Prekidači **„Dunkel: aus“ (bez obruba) i „Ton: an“ (s obrubom)** izgledaju kao dvije vrste gumba. | [fahrgast de](../Sprint-72/snimke/prij-de-mob-01-fahrgast.jpg) | Isti izgled; uključeno / isključeno istim znakom. | `ThemeSchalter.tsx`, `KlangSchalter.tsx` |
| 9 | C | Kalendar: **„Dezember 2026 · 8“** – broj nije objašnjen (broj odvoženih dana). | [putnik pc](../Sprint-72/snimke/prij-hr-pc-04-putnik.jpg) | „8 dana“ / „8 Tage“ ili ⓘ. | `Fahrgast.tsx` / `Fahrtenbuch.tsx` |
| 10 | C | **„Fahrten +1 ✓“ / „Vožnje +1 ✓“** uz vozne karte – nejasno. | [duel pc](../Sprint-72/snimke/prij-hr-pc-06-duel.jpg) | Puna rečenica ili ⓘ. | `Fahrscheine.tsx` |
| 11 | C | PC, Putnik: pločice statistike u neujednačenim redovima (zadnji red napola prazan). | [gost pc](../Sprint-72/snimke/gost-hr-pc-10-putnik.jpg) · [prijavljen](../Sprint-72/snimke/prij-hr-pc-05-putnik-postavke.jpg) | Broj stupaca koji dijeli broj pločica. | `globals.css` |
| 12 | C | Freunde: ⓘ uz naslov pada u zaseban red na mobitelu. | [freunde](../Sprint-72/snimke/gost-de-mob-26-freunde.jpg) | ⓘ nerazdvojno uz zadnju riječ naslova. | `Ligen.tsx` / `Teile.tsx` |

## Ne dirati

Jedan izbornik jezika + „Više postavki jezika“; oblikovano polje nadimka; crveni opasni gumbi na dnu; kartice Postignuća; „9,5 %“ s jednom decimalom; „Njemačka osvojena 91,8 %“ u Statistici – potvrđeno da radi.

## Napomena

Snimke dijaloga „Račun i pretplata“ za prijavljenog nisu spremljene (prikazuju e-adresu).

## Gotovo kad

Za prijavljenog igrača „Tvoja karta“ i Statistika pokazuju isti postotak i isti broj dana; nazivi područja su cijeli na 375 i 1280 px.

## Izvedeno (8. 12. 2026)

Kod: `web/components/Ansichten.tsx`, `Statistik.tsx`, `Abo.tsx`, `Fahrtenbuch.tsx`, `web/app/globals.css`. SQL `20261208230000_sprint73_07_tekstovi.sql` izveden → `migrations/Done/`; zrcalo `web/texte/*.json` usklađeno. `tsc` čist.

| # | Što je napravljeno |
|---|---|
| 1 | **Uzrok potvrđen:** „Deine Karte“ (`KarteAnsicht`) čitala je samo rezultate spremljene u pregledniku (`ergebnisseLaden()` iz localStorage) – na uređaju s jednom vožnjom 9,5 % / 1 dan, dok Statistika (`meine_statistik`) čita bazu. Sada u Supabase načinu karta čita službene vožnje iz baze (`meineFahrten()`: ova liga, bez zamijenjenih; polja iz `hin_result.ids`, vožnje s radarom ne osvajaju polja – isto pravilo kao `meine_statistik`), broj dana = različiti datumi tih vožnji. Vrijedi i za goste (gost ima anonimni račun u bazi). Lokalni rezultati samo bez servera ili kad baza nije dostupna. Dok se učitava: „…“ / „Lädt …“ (bez krivog broja). Mala razlika u decimali moguća je jer karta računa površine iz podataka igre, a Statistika iz `spiel_felder`. |
| 2 | Nazivi područja (BereichBaum): PC stupac naziva 16em (prije 11em); ≤ 600 px naziv u vlastitom retku iznad trake, bez skraćivanja. |
| 3 | Sažetak uz naslov svakog poglavlja (vidi se i sklopljeno): Wissen · broj odgovora, Antworten · broj odgovora, Verlauf · Ø %, Fahrten · broj, Beste · najbolji %, Karte · % osvojeno, Serien · najdulji niz u danima, Blitz · broj radara, Duell · rating. |
| 4 | Polje prikazuje **jezike igre** (pitanja, karta, ljestvica – do tri), ne jezik sučelja; to je namjerno odvojeno. Natpis: „Sprachen der Fragen“ / „Jezici pitanja“ / „Question languages“ (i aria zastavica u zaglavlju), svi jezici. Sadržaj se ne prebacuje s jezikom sučelja – igra na hrvatskom dolazi kao zasebna liga (hr-HR ed_02 čeka odobrenje). |
| 5 | Dok je modalni dijalog otvoren, stranica iza se ne pomiče (`html:has(dialog[open]:modal) { overflow: hidden }`, `overscroll-behavior: contain`). |
| 6 | Gost (ili neprijavljen): „Abo“ kao sporedna poveznica umjesto velikog zelenog gumba; prijava ostaje prva. Prijavljenom bez Aboa ostaje zeleni gumb. |
| 7 | `a.knopf` (npr. „Sponsor werden“): boja teksta i bez podcrtavanja kao ostali gumbi. |
| 8 | „Dunkel“ i „Ton“: isti izgled, bez obruba za uključeno; stanje pokazuje isti mali prekidač desno (sivo lijevo = isključeno, tirkizno desno = uključeno). Tekst „: an / : aus“ ostaje. |
| 9 | Kalendar: „Dezember 2026 · 8 Tage“ / „prosinac 2026. · 8 dana“ (postojeći `stat2.tage_n`). |
| 10 | Vozne karte danas punom rečenicom: „✓ Heute gefahren: +1 Fahrschein“ / „Nach der Fahrt von heute: +1 Fahrschein“, „✓ Duell heute: +1 Fahrschein“ / „Nach einem Duell heute: +1 Fahrschein“ (hr „✓ Danas odvoženo: +1 vozna karta“ …), svi jezici. |
| 11 | Pločice (≥ 560 px): 9 pločica u 3 stupca (3 × 3), 4 pločice u 4 stupca – bez napola praznog reda. |
| 12 | Kad je desno u retku naslova samo ⓘ (Freundesligen), ostaje uz naslov i na mobitelu. |

**Usput:** sr-RS je u igri na latinici – 7 ključeva iz 73-05 bilo je upisano ćirilicom; ispravljeno u istom SQL-u (baza + zrcalo).

Za Kresimira: web `npm run build` → worker `npm run deploy`.
