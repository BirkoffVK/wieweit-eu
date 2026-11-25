# 31 — Sprint: Pristupačnost i dosljedan izgled

> **Stanje:** ugrađen 24. 11. 2026 – Kresimir testira zajedno s ostalima (testna lista u odj. 9). Bez migracije. Nova verzija od 23. 11. 2026; **stari broj: 30**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Kontrast, dodirne površine, veličine slova i naslovi po WCAG 2.2 AA i platformskim smjernicama – i jedan dosljedan izgled kroz cijelu igru.

**Opseg:** 8 nalaza (težina 4: 0 · 3: 0 · 2: 5 · 1: 3) · veličina: srednji; **veći** ako se prihvati „temelj izgleda“ (odjeljak 4 C).

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **Odluke Kresimira 24. 11. 2026:** temelj izgleda (4 C) **ulazi u ovaj sprint**; vlastite ikone u navigaciji **ispunjene, dvobojne**
  (teal + žuta); F4 – Regio stranica za gosta pokazuje današnji trokut i kartu regije + „Anmelden und mitspielen“; mjerila projekta
  (44 px, slova ≥ 12 px, kontrast 4,5 : 1) **upisati u zlatna pravila** (dok. 21, 1.2 i 1.3).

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

Dodatno iz ocjene (odjeljak 10.3 izvještaja, bez vlastite oznake): rezultat odgovora u vožnji najaviti čitaču zaslona
(`aria-live` u `components/spiel`); animacija vožnje i Replay neka poštuju „smanji pokrete“.

## 4. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

### A. Ispravci mjerila (posao ostaje isti, mijenja se samo kako ga zovemo)
- **44 × 44 px je mjerilo projekta, ne zahtjev WCAG 2.2 AA.** AA (kriterij 2.5.8) traži 24 × 24 px uz iznimke; 44 × 44 px je razina AAA (2.5.5).
  44 px ostaje, jer ga preporučuju Apple i Google, a starijim igračima treba. G2 se ne mijenja.
- **„Najmanje 12 px“ (G3) je mjerilo projekta.** WCAG ne propisuje najmanju veličinu slova, nego povećanje do 200 %, prelamanje na 320 px i kontrast.
- **Kontrast 4,5 : 1 i 3 : 1** odgovara WCAG-u. Izmjerene omjere iz G1 ChatGPT nije ponovno mjerio.

### B. Četiri provjere iz WCAG 2.2 koje procjena nije imala
- **Fokus nije zaklonjen** (2.4.11) – posebno uz fiksni gumb i donju navigaciju iz Sprinta 26.
- **Povlačenje ima zamjenu** (2.5.7) – što se na karti radi povlačenjem, mora ići i dodirom.
- **Pomoć uvijek na istom mjestu** (3.2.6) – „?“.
- **Ne tražiti isti podatak dvaput** (3.3.7) – nadimak, e-pošta.

### C. SYSTEM-01 (novo, T 2) – temelj izgleda prije uređivanja
Bez zajedničkog temelja uređivanje će opet stvoriti različita slova, ikone i stanja gumba. Prijedlog:
- **jedno mjesto** za boje po ulozi (podloga, tekst, radnja, opasna radnja, rub, fokus), ljestvicu slova, razmake, zaobljenja, dodirnu površinu i trajanje animacija;
- **stanja zajedničkih dijelova** – gumb, polje, kartica, donja navigacija, dijalog, obavijest, napredak, prazno stanje: obično / fokus / pritisnuto / onemogućeno / učitava / greška / uspjeh.

G1 („jedna izmjena na jednom mjestu“) i G4 („ljestvica od 5 veličina“) već su pola toga. **Ovo povećava sprint – treba odluka Kresimira.**

### D. NAV-01 (novo, T 2) – ikone u navigaciji
Vlastiti skup ikona s natpisom umjesto emojija; emoji ostaju u sadržaju igre. Poklapa se s G6 („ili vlastite ikone“).
**Odluka o izgledu – Kresimir; donijeti je prije Sprinta 29.**

## 5. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- Običan tekst ima kontrast najmanje 4,5 : 1 u svijetloj i tamnoj temi.
- Sve kontrole imaju dodirnu površinu najmanje 44 px (mjerilo projekta).
- Jedan `h1` po prikazu, naslovi redom.
- Tipkovnicom se može proći cijela igra; fokus je uvijek vidljiv i nikad zaklonjen.
- Rezultat odgovora čuje se u čitaču zaslona; animacije poštuju „smanji pokrete“.
- Automatska provjera (axe) bez ozbiljnih nalaza – build i preglednik samo uz Kresimirovu dozvolu; inače u Sprintu 35.

## 6. Otvoreno za Kresimira
1. Temelj izgleda (4 C) – ulazi u ovaj sprint ili ne.
2. Ikone u navigaciji (4 D) – emoji ili vlastite.
3. Hoće li se mjerila iz 4 A upisati u zlatna pravila (dokument 21, odjeljci 1.2 i 1.3).

## 7. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.

## 8. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije prije izmjena: `B_App/web/_tmp/sprint31-vorher-2026-11-24/` (`.txt`). `tsc` prolazi; igra nije pokretana.
- **Temelj izgleda (4 C)** (`app/globals.css`, na vrhu): ljestvica slova `--fs-xs` (12 px) · `--fs-s` (14) · `--fs-m` (16) ·
  `--fs-l` · `--fs-xl`; `--tap` 44 px; razmaci `--sp-1…5`; zaobljenja `--r-s/m/l/pill`; `--dauer`; `--fokus`; uloge boja
  `--link`, `--radnja`, `--gefahr`, `--uspjeh` po temi. **124 različite veličine slova** u CSS-u svedene na 5 (ostaju samo veliki
  brojevi/emoji ≥ 1,5 rem).
- **G1**: `--gelb-text` svijetla tema #8A5A00 (5,5 : 1; prije 3,9), poveznice `--link` teal (5,3 : 1; prije 3,5); izvori u podnožju
  bez prozirnosti.
- **G2**: na dodirnom zaslonu ≥ 44 px – izbornik liga, „Kamera folgt / Ganze Strecke“, mali gumbi, strelice kalendara; poveznice
  u tekstu ≥ 32 px. **G3**: natpisi navigacije, „Anzeige“, podnožje ≥ 12 px (ljestvica).
- **G5**: jedan `h1` po prikazu (naslovi prikaza `h1`; igra dana i Karte skriveni `h1` za čitač zaslona).
- **G6 / NAV-01** (`components/Icons.tsx`, `Navi.tsx`, `Konto.tsx`): vlastite **ispunjene dvobojne** ikone (osnovna boja + žuta) za
  Heute, Freunde, Duell, Reisen, Mehr i račun u zaglavlju; aktivna stavka u boji radnje; vidljive i u tamnoj temi.
- **G7** (`Sponsor.tsx`): logo nakon odgovora 28 px; u legendi umjesto sitnog loga ime sponzora + „Anzeige“.
- **F4** (`Abo.tsx` RegioSperre): gost vidi kartu regije s današnjim trokutom, „Heute: A · B · C“, gumb „Anmelden und mitspielen“.
- **Čitač zaslona i pokreti**: rezultat odgovora u vožnji `aria-live`; „smanji pokrete“ – vožnja bez animacije, bez Replaya, CSS
  animacije isključene; fokus uvijek vidljiv (`:focus-visible`).
- **Zlatna pravila** (dok. 21, 1.2 i 1.3): upisana mjerila projekta (44 px, slova ≥ 12 px, kontrast 4,5 : 1 u obje teme, fokus
  nezaklonjen, jedan `h1`).

## 9. Testna lista za Kresimira
1. Svijetla i tamna tema: poveznice, žuti brojevi i sivi tekst dobro čitljivi; ikone u navigaciji vidljive u obje teme.
2. Navigacija: nove ikone (Heute, Freunde, Duell, Reisen, Mehr), aktivna u teal boji; natpisi ≥ 12 px.
3. Veličine slova na mobitelu: ništa premalo, ništa „iskočilo“ (izgled je sveden na 5 veličina – javi ako je negdje preveliko).
4. Dodirom: izbornik liga, „Kamera folgt“, strelice kalendara, mali gumbi lako se pogađaju.
5. Legenda: ime sponzora + „Anzeige“ umjesto sitnog loga; nakon odgovora logo veći.
6. Regio liga kao gost: karta s današnjim trokutom + „Anmelden und mitspielen“.
7. Postavka sustava „smanji pokrete“ uključena: vožnja skače bez animacije, nema Replaya.
8. Tipkovnicom (računalo): fokus uvijek vidljiv žutim okvirom.
