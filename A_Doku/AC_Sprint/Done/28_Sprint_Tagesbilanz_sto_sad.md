# 28 — Sprint: Tagesbilanz i „što sad?“

> **Stanje:** ugrađen 24. 11. 2026 – Kresimir testira zajedno s ostalim sprintovima (testna lista u odj. 9). **Dvije nove migracije.** Nova verzija od 23. 11. 2026; **stari broj: 28**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Kraj vožnje postaje početak sljedeće radnje: rezultat, dijeljenje i sljedeći korak na prvom zaslonu; Fahrtenbuch čitljiv na mobitelu.

**Opseg:** 8 nalaza (težina 4: 0 · 3: 4 · 2: 3 · 1: 1) · veličina: srednji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **C5 je još otvoren** (što pokazati dok nema 20 vožnji; prijedlog Claudea: prag 10, ispod toga broj današnjih vozača + vlastiti prosjek).

### Odluke Kresimira 24. 11. 2026 (prije početka)
- **C5:** histogram od **10** službenih vožnji; ispod toga „Fahrgast Nr. N heute“ + usporedba s **vlastitim prosjekom**.
- **C3/C4:** nakon rezultata „Teilen“ i **tri gumba bez naslova**: ⚔️ Duell · 👥 Freunde einladen · Regio-Liga; zatim Bahnpunkte,
  usporedba, Fahrtenbuch.
- **E3:** gumb „Freund herausfordern“ (poveznica) **ugraditi sada** – prijatelj otvori poveznicu i igra duel protiv izazivača, i kao gost.
- **H1:** Claude izrađuje ikonu (192/512) i sliku za dijeljenje (1200×630) od starog Dabrory logotipa (točke i linije) i boja igre;
  kasnije zamjenjivo.
- Kresimir 24. 11.: **testiranje tek kad su svi pripremljeni sprintovi gotovi.**

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| C3 | **3** | Stranica je duga 2740 px (3,4 zaslona); **„Ergebnis teilen“ je na samom dnu** (2443 px) (08–10). Dijeljenje je glavni izvor novih posjeta. (Fitts, heuristika 8) | Redoslijed: rezultat → **Teilen** → Bahnpunkte / Erfolg → usporedba → „Was jetzt?“ → Fahrtenbuch (zatvoren) → ostalo. |
| M6 | 1 | Tagesbilanz 2728 px, „Ergebnis teilen“ na 2430 px, 401 riječ – potvrda C3 i odjeljka 7. | Kao C3. |
| C4 | **3** | Nakon vožnje nema sljedećeg koraka: „Heute ist deine Fahrt vorbei“. Duel, Freundesliga i Regio lige se ne nude. (1.6 dnevna navika) | Blok „Noch Lust?“: ⚔️ Duell starten · 👥 Freunde einladen · Regio-Liga (uz prijavu). |
| L3 | 2 | Nakon ulaska nema sljedećeg koraka: redak „Testgast · noch nicht“, bez gumba. (heuristika 6) | U vlastitom retku gumb „Heutige Fahrt starten“. |
| C5 | 2 | Usporedba je prazna dok nema 20 vožnji („Ab 20 Fahrten …“). Na početku će to biti većina dana – glavni mamac igre ostaje prazan. | Niži prag ili zamjena: usporedba s vlastitim prosjekom / jučerašnjim danom svih igrača. |
| E3 | 2 | Kraj duela: dva odlomka teksta (14); nema „pošalji izazov prijatelju poveznicom“. | Kraće; gumb „Freund herausfordern“ (poveznica za WhatsApp) – i za rast posjeta. |
| H1 | **3** | Nema slike za pregled poveznice (`og:image`) – podijeljena poveznica u WhatsAppu izgleda golo. Nema `manifest` ni ikone za „Zum Home-Bildschirm“ – a dnevna igra živi od ikone na mobitelu. | Slika za dijeljenje, manifest, ikone. |
| J1 | **3** | **Fahrtenbuch – dan na mobitelu je raspadnut** (27): pitanje je podebljano i najveće, „+82 km“ i „1 · Flugzeug · Alternative“ slijepljeni su u „+82 km1 · Flugzeug“, a igračev odgovor – ono što ga zanima – najsitniji je na kraju. Dva dana vožnji = 1580 px. | Redak: vozilo · **odgovor** · km desno; pitanje sitno ispod, u jednom redu. (Zajedno s kraćenjem retka iz 7.3 → Sprint 28.) |

## 4. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

- **Prvi zaslon nakon vožnje – strože od C3:** rezultat + „Teilen“ + **jedna** sljedeća radnja. Račun, prijava, arhiva i objašnjenja idu ispod.
- **Naslov „Noch Lust?“ nije potreban** – dovoljni su gumbi (isto kaže stroži prolaz teksta, `03_…`).

## 5. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- Na 360 px rezultat, „Teilen“ i sljedeći korak stanu u prvi zaslon nakon vožnje.
- Podijeljena poveznica ima sliku; igra ima ikonu za početni zaslon mobitela.
- Fahrtenbuch – dan: odgovor igrača je najuočljiviji, km desno, ništa nije slijepljeno.

## 6. Otvoreno za Kresimira
1. C5 – usporedba ispod 20 vožnji.

## 7. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.

## 8. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije prije izmjena: `B_App/web/_tmp/sprint28-vorher-2026-11-24/` (`.txt`). `tsc` prolazi (web, worker); igra nije pokretana.
Sve migracije (02 … 28) izvedene redom na lokalnom Postgresu 16 u Claudeovu kontejneru – bez greške; funkcije poveznice provjerene.

**Nove migracije (izvršiti u SQL Editoru, redom):**
1. `20261124120000_sprint28_vergleich.sql` – C5: novi ključ `min_vergleich: 10` u `reisen_konst`, `tagesstand` ga koristi.
   Javne stranice dana i kolodvora i dalje od 20 (`min_tag`).
2. `20261124130000_sprint28_duell_link.sql` – E3: stupac `duelle.link_code`, funkcije `duell_link_erstellen`, `duell_link_code`,
   `duell_link_annehmen`; `duell_suchen` preskače duele s poveznicom (inače isto kao 19b).

**Igra**
- **C3 / M6 / C4** (`spiel/Tagesbilanz.tsx`): redoslijed rezultat → **„📤 Ergebnis teilen“** → tri gumba ⚔️ Duell · 👥 Freunde
  einladen · 🗺️ Regio-Ligen (u Regio ligi „Andere Ligen“) → Bahnpunkte, usporedba → (gost: „Fahrten sichern“) → Fahrtenbuch →
  „Deine Karte“, „Entdecke deine heutige Strecke“, sponzor. Pregled teksta za dijeljenje (`<pre>`) maknut – gumb dijeli/kopira.
- **C5** (`Vergleich.tsx`): ispod praga „Fahrgast Nr. N heute“ + „Besser als dein Schnitt / Unter deinem Schnitt (Ø …)“ iz
  ranijih dana u pregledniku; histogram od 10 vožnji (migracija 1).
- **J1**: retci Fahrtenbucha (Tagesbilanz i otvoren dan u Fahrgastu): vozilo · **odgovor** · km desno; ispod sitno mjesto/broj i
  pitanje u jednom redu (`…`).
- **L3** (`Ligen.tsx`): u vlastitom retku današnje tablice, dok nisi vozio, gumb „Heute fahren“.
- **E3** (`Duell.tsx`, `Spiel.tsx`, `Ligen.tsx`, `lib/server.ts`): „🔗 Freund herausfordern“ (pored „Zufälliger Gegner“ i nakon
  duela) – ti odmah igraš 15 pitanja, zatim „🔗 Link an Freund schicken“ (dijeljenje / kopiranje). Prijatelj otvori
  `…/?duell=KOD` → preuzme duel (i kao gost) i igra ista pitanja; najviše 3 otvorena izazova poveznicom.
- **H1**: `public/og.png` (1200×630), `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` (stari Dabrory logo + „Wie weit?“),
  `public/manifest.webmanifest`; `app/layout.tsx` (OpenGraph, Twitter, ikone, manifest, `metadataBase` wieweit.com);
  Worker-stranice: zadana `og:image` /og.png, manifest i apple-ikona.

## 9. Testna lista za Kresimira
1. **SQL:** izvrši obje migracije (gore) u SQL Editoru.
2. Tagesbilanz na mobitelu: odmah ispod rezultata „📤 Ergebnis teilen“ i tri gumba; svaki vodi na pravo mjesto (Duelle /
   Freunde / popis liga u Mehr).
3. Usporedba s manje od 10 vožnji: „Fahrgast Nr. N heute“ + usporedba sa svojim prosjekom (ako imaš ranije dane).
4. Fahrtenbuch u Tagesbilanzu i u Fahrgastu: odgovor podebljan, km desno, pitanje sitno u jednom redu; ništa slijepljeno.
5. Freundesliga – danas, prije vožnje: u svom retku „Heute fahren“.
6. **Duel poveznicom:** „🔗 Freund herausfordern“ → odigraj 15 pitanja → „🔗 Link an Freund schicken“ → otvori poveznicu na drugom
   uređaju/pregledniku (gost) → duel se otvori i igra; nakon oba rezultat. Ponovno otvaranje iste poveznice ne smeta.
7. **H1:** nakon objave (Sprint 36) poveznica u WhatsAppu pokazuje sliku; lokalno: `/manifest.webmanifest` i `/og.png` se otvaraju;
   na mobitelu „Zum Home-Bildschirm“ pokazuje ikonu.
