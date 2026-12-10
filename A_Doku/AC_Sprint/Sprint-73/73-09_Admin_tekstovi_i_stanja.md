# 73-09 Admin: brojač odgovora, opasni gumbi, nazivi

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled admina](../Sprint-72/72_Ponovljeni_pregled_admin_2026-12-08.md), poglavlja 3, 6, 8-A.
Aplikacija: `B_App/admin-app`. Tekstovi: da – `web/texte-admin/{de-DE,en-GB,hr-HR}.json` + SQL.

## Odluke Kresimira (8. 12.)

> Jedna liga – „Bundesliga“ i „Regio lige“ više ne postoje.
> **„Zamijeni buduće pakete“ ostaje glavni gumb** (utječe samo na ono što će tek biti odigrano) – **ne mijenjati**.

## Nalazi

| # | Nalaz (provjereno 8. 12.) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | **Značka „994“ i „Nema ništa za provjeru. 🎉“ na istom ekranu.** „Danas“ kaže „994 Provjeri odgovore“, klik vodi na praznu karticu. Razlog: filtar „Otvoreno · od 07.12.2026“ (mali gumb desno). Redak brojača iz 72-10 ne vidi se kad filtar ne vrati ništa. | [danas](../Sprint-72/snimke/admin-hr-pc-01-danas.jpg) · [odgovori](../Sprint-72/snimke/admin-hr-pc-02-odgovori.jpg) · [de](../Sprint-72/snimke/admin-de-pc-02-antworten.jpg) | Prazno stanje s brojem i izlazom: „Nema novih od 07. 12. · ukupno otvoreno 994 – **Prikaži sve**“. „Danas“: uz 994 napisati koliko ih je u zadanom filtru. | `admin-app/components/Antworten.tsx`, `Heute.tsx` |
| 2 | **Opasni gumbi nisu crveni:** „Obriši dane …“ (nepovratno), „Izbriši račun …“, „Blokiraj“ izgledaju kao obični sporedni gumbi. | [plan igre dno](../Sprint-72/snimke/admin-hr-pc-07-plan-igre-dno.jpg) · [igrač radnje](../Sprint-72/snimke/admin-hr-pc-19-igrac-radnje.jpg) | Crveni stil opasnog gumba (kao u igri od 72-05). **Ne dirati „Zamijeni buduće pakete“.** | `Spielplan.tsx`, `Spieler.tsx`, `app/admin.css` |
| 3 | **„Bundesliga“** kao skupina paketa u AI provjeri; skupina i stupac „Liga: Bundesliga“ u Partnerima; **„Bundesliga + danas otvorene Regio lige“** u tekstu pravila o voznim kartama. | [odgovori](../Sprint-72/snimke/admin-hr-pc-02-odgovori.jpg) · [partneri](../Sprint-72/snimke/admin-hr-pc-26-partneri-zakupi.jpg) · [pravila](../Sprint-72/snimke/admin-hr-pc-30-pravila-vozila.jpg) | Ukloniti nazive liga; gdje je skupina potrebna, prikazati ciljnu skupinu (jezik + varijanta, npr. „de-DE“). Provjeriti dolazi li naziv iz baze (tablica igara / liga) ili iz tekstova. Tekst pravila: „… kad je odvožena službena vožnja dana“. | `KiPruefung.tsx`, `Partner.tsx`, `RegelnSpiel.tsx`, tekstovi |
| 4 | **Prijevod › Pojedinačno: „Croatian (hr-HR, Croatia)“** – engleski naziv; Batch ispravno „hrvatski (Hrvatska) (hr-HR)“. | [pojedinačno](../Sprint-72/snimke/admin-hr-pc-22-prijevod-pojedinacno.jpg) · [batch](../Sprint-72/snimke/admin-hr-pc-21-prijevod-batch.jpg) | Ista funkcija naziva jezika kao u Batchu (`sprachNameIn` iz 72-11). | `Uebersetzen.tsx` |
| 5 | **Pojedinačno: „100 %“ uz „prevedeno 136.208 od 136.294“.** | [pojedinačno](../Sprint-72/snimke/admin-hr-pc-22-prijevod-pojedinacno.jpg) | Zaokružiti nadolje na jednu decimalu („99,9 %“); 100 % samo kad je potpuno. Isto provjeriti u „Jezici u igri“. | `Uebersetzen.tsx`, `SprachenImSpiel.tsx` |
| 6 | **Gramatika brojeva: „1 službenih vožnji“, „2 vožnji“.** | [odgovori dana](../Sprint-72/snimke/admin-hr-pc-03-odgovori-dana.jpg) · [mob](../Sprint-72/snimke/admin-hr-mob-03-odgovori-dana.jpg) | Oblici po broju (1 / 2–4 / 5+): „1 službena vožnja“, „2 vožnje“, „5 vožnji“. | `TagesAntworten.tsx`, tekstovi |
| 7 | **Brojevi: „Ukupno igrača 307“ i „Novi u razdoblju 352“** – novih više nego ukupno; bez objašnjenja. | [brojevi](../Sprint-72/snimke/admin-hr-pc-27-brojevi.jpg) · [de](../Sprint-72/snimke/admin-de-pc-05-zahlen.jpg) | Provjeriti definicije (gosti? testni igrači? obrisani?) i uskladiti ili objasniti u podnaslovu pločice. | `Zahlen.tsx` (+ funkcija u bazi) |
| 8 | Sustav: stanje poslova **„succeeded“** (engleski); raspored u cron zapisu. | [sustav dno](../Sprint-72/snimke/admin-hr-pc-32-sustav-dno.jpg) | Prevedeno stanje / kvačica; raspored riječima („svaki dan u 00:20“) uz cron sitno. | `System.tsx` |

## Nazivi (samo tekstovi)

| Sada | Gdje se vidi | Prijedlog |
|---|---|---|
| „Uspjesi“ | [Jezici u igri](../Sprint-72/snimke/admin-hr-pc-24-jezici-u-igri.jpg) | „Postignuća“ (kao u igri) |
| „Lernen: riječi“ | [Pitanja](../Sprint-72/snimke/admin-hr-pc-05-pitanja.jpg) | „Učenje: riječi“ |
| „lagano“ (Editor) ↔ „lako“ (Zaliha, Pitanja) | [Editor](../Sprint-72/snimke/admin-hr-pc-12-editor-popis.jpg) · [Zaliha](../Sprint-72/snimke/admin-hr-pc-08-zaliha.jpg) | svugdje „lako“ |
| „Obriši dane“ ↔ „Izbriši račun“ | [Plan igre](../Sprint-72/snimke/admin-hr-pc-07-plan-igre-dno.jpg) | svugdje „Izbriši“ |
| „dnevnik“ ↔ „zapisnik“ | [Pomoć](../Sprint-72/snimke/admin-hr-pc-33-pomoc.jpg) | jedan naziv |
| „Zavičaj“ | [Igrač](../Sprint-72/snimke/admin-hr-pc-17-igrac-kartica.jpg) | „Matični kolodvor“ |
| „pješice“ | [Partneri](../Sprint-72/snimke/admin-hr-pc-25-partneri.jpg) | „Pješice“ (naziv vozila dolazi iz tekstova igre – provjeriti) |
| „Liga: de“ u zadnjim vožnjama | [Igrač vožnje](../Sprint-72/snimke/admin-hr-pc-18-igrac-voznje.jpg) | zaglavlje „Jezik“ |
| „2 P · 1 N · 3 I“ | [Igrač](../Sprint-72/snimke/admin-hr-pc-17-igrac-kartica.jpg) | „2 pobjede · 1 neriješeno · 3 poraza“ |

## Već provjereno – ne provjeravati ponovno

Prijevod de ↔ hr poklapa se na svim uspoređenim stranicama (tablica u poglavlju 6 pregleda admina). Izmjene 72-09 … 72-12 rade (poglavlje 2 pregleda admina).

## Otvoreno

- Engleski jezik admina nije pregledan – pri izmjeni ključeva uskladiti i en-GB.
- Testni podaci: glavni gumb „Stvori testne podatke“ djeluje na živu bazu bez potvrde (nije kliknuto), a privatna e-adresa je stalno vidljiva u obrascu. Treba li kartica postojati na produkciji – **pitati Kresimira**.

## Gotovo kad

Iz „Danas“ klik na 994 vodi na ekran koji kaže koliko je otvoreno i nudi „Prikaži sve“; pretraga `Bundesliga|Regio` po `admin-app/` i `texte-admin/` ne vraća ništa vidljivo.

## Izvedeno (8. 12. 2026)

**Odluke Kresimira (8. 12.):** jedna liga bez imena; kartica Testni podaci ostaje na produkciji, „Stvori testne podatke“ dobiva potvrdu, e-adresa ostaje vidljiva; „Zamijeni buduće pakete“ nije dirano.

| # | Što | Datoteke |
|---|---|---|
| 1 | „Danas“ vodi na Odgovore s `?alle=1` (bez datumskog filtra) – značka i popis pokazuju isto. Prazno stanje zbog filtra: „Ništa novo od 07.12.2026 · ukupno otvoreno 994“ + gumb **„Prikaži sve otvorene“**. | `Heute.tsx`, `Antworten.tsx` |
| 2 | Gumbi koji otvaraju opasnu radnju („Izbriši dane …“, „Izbriši račun …“, „Blokiraj“) – crveni obrub (`.a-gefahr-rand`); puni crveni ostaje za potvrdu. | `Generator.tsx`, `Spieler.tsx`, `app/admin.css` |
| 3 | Naziv lige = jezik igre (`ligaAnzeige` → „Deutsch (Deutschland)“) u AI provjeri, Partnerima, izvještaju i zadnjim vožnjama igrača; stupac „Liga“ → „Jezik“ (`admin.pa_liga`). Tekst pravila voznih karata i `admin.spiele_hinweis` bez Bundesliga / Regio. | `lib/antworten.ts`, `lib/partner.ts`, `Spieler.tsx`; tekstovi |
| 4 | Prijevod › Pojedinačno: izbornik jezika na jeziku admina („hrvatski (Hrvatska) (hr-HR)“, kao Batch); engleski `zielName` ostaje samo za prompt. | `Uebersetzen.tsx` |
| 5 | Postotak zaokružen nadolje na jednu decimalu („99,9 %“); 100 % samo kad je sve. „Jezici u igri“ već zaokružuje nadolje (bez izmjene). | `Uebersetzen.tsx` |
| 6 | Odgovori dana: oblici po broju (`admin.ta_fahrten`, `admin.ta_kopf` – one / few / other) preko `tn`. | `TagesAntworten.tsx`; tekstovi |
| 7 | **Brojevi:** „Novi u razdoblju“ bio je zbroj dnevnog brojača `neue` (u bazi 596), a „Ukupno igrača“ broj iz `aktiv_erst` (305) – brojač broji i račune kojih više nema (testni podaci, spojeni gosti). Sada oba iz `aktiv_erst` (prvi aktivni dan u razdoblju). SQL `Done/20261208210000_sprint73_09_neue_zeitraum.sql` (funkcija `admin_statistik` preuzeta iz baze, izmijenjen jedan redak) – **izveo Claude**. | baza |
| 8 | Sustav: stanje „✓ uspjelo“ / „✗ neuspjelo“ / „u tijeku“; raspored riječima („svaki dan u 00:20“, „svaki sat u :05“, „svakih 5 min“) s cronom sitno u zagradi. | `System.tsx`; tekstovi |
| TD | Testni podaci: drugi korak s potvrdom („Stvarno upisati testne podatke u živu bazu? …“ · Odustani / Da, stvori). | `Testdaten.tsx`; tekstovi |

**Nazivi (hr):** „Uspjesi“ → „Postignuća“, „Lernen: riječi“ → „Učenje: riječi“, „lagano“ → „lako“ (i „5 lakih“), „Obriši …“ → „Izbriši …“ u svim tekstovima admina, „dnevnik“ → „zapisnik“ (osim „putni dnevnik“ = Fahrtenbuch), „Zavičaj“ → „Matični kolodvor“, „2 P · 1 N · 3 I“ → „Duela: 6 · pobjede 2 · neriješeno 1 · porazi 3“ (de / en isto riječima).

**Tekstovi:** SQL `Done/20261208211000_sprint73_09_admin_tekstovi.sql` (bereich `admin`, de / hr / en; 10 novih ključeva) – **izveo Claude**; zrcala `web/texte-admin/*.json` usklađena. `npx tsc --noEmit` (admin-app) bez grešaka.

**Za Kresimira:** build admina + `npx wrangler@4 deploy` (u `admin-app`).

**Nije mijenjano:** „pješice“ u Partnerima je naziv vozila iz tekstova **igre** (`fahrzeug.zu_fuss`) – izmjena bi promijenila i igru; odluka o velikom slovu ide zajedno s pravilom prikaza odgovora iz 73-11 (#4).
