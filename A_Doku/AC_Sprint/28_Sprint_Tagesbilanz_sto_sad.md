# 28 — Sprint: Tagesbilanz i „što sad?“

> **Stanje:** nije započet – čeka Kresimirov znak. Nova verzija od 23. 11. 2026; **stari broj: 28**.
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
