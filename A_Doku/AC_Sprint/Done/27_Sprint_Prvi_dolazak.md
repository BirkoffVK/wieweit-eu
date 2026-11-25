# 27 — Sprint: Prvi dolazak

> **Stanje:** ugrađen 24. 11. 2026 – čeka Kresimirov test (testna lista u odj. 10). Nova verzija od 23. 11. 2026; **stari broj: 27**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Novi igrač za nekoliko sekundi shvaća što radi: pravilo iznad izbora, kratki uvod, pojmovi objašnjeni tamo gdje se prvi put pojave.

**Opseg:** 4 nalaza (težina 4: 0 · 3: 1 · 2: 3 · 1: 0) · veličina: srednji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **B5:** nakon odgovora pokazati koliko je odgovor rijedak (Kresimir 23. 11.).

### Odluke Kresimira 24. 11. 2026 (prije početka)
- **Uvod (A1):** uvod u **3 koraka odmah** pri prvom dolasku (uz rečenicu iznad izbora iz Sprinta 25); kasnije preko ❓.
- **B5:** rijetkost odgovora **riječju** („sehr selten / selten / mittel / häufig“), ne postotkom.
- **A3:** ⓘ s jednom rečenicom za „Tagesdreieck“ i „Felder“. **Na karti tijekom vožnje: koliko je km do cilja.**
- **Površina (km²) – nova odluka:** „taj broj je prevelik i nepotreban … zauzima nepotreban prostor i odvlači pažnju“. km² ostaje u
  bazi za računanje postotka i **samo u detaljima** (otvoren dan u Fahrtenbuchu, javna stranica dana); iz zaglavlja, nakon odgovora,
  prije polaska, Tagesbilanza, retka Fahrtenbucha, tablice Freundeslige i Bilanza van.
- **Zaglavlje tijekom vožnje: bez rezultata** – rezultat (%) tek na kraju, u Tagesbilanzu.
- **A5:** „Dein Logo hier?“ van s početnog zaslona; ostaje u Tagesbilanzu; u Mehr redak „Werben bei Wie weit?“.

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| A1 | **3** | Novi igrač vidi odmah „Woher fährst du?“ i tri kolodvora. Rečenica koja objašnjava igru („8 Fragen – je seltener deine Antwort, desto weiter …“) je ispod karte, na mobitelu ≈ 1000 px niže (01, 02). (1.6 onboarding, heuristika 10) | Pri prvom dolasku kratki uvod u 3 koraka s primjerom (pitanje → rijedak odgovor → brže vozilo → osvojena polja), „Los geht's“. Glavno pravilo u jednoj rečenici **iznad** izbora kolodvora. |
| A3 | 2 | Pojmovi bez objašnjenja: „Tagesdreieck“, „Felder“, u zaglavlju tijekom vožnje „2.099 km² · 4 %“ (04). (heuristika 2) | Kratki opis pri prvom pojavljivanju; u zaglavlju „erobert“ uz broj. |
| A5 | 2 | „Dein Logo hier? Sponsor werden“ stoji na početnom zaslonu svakom novom igraču (02). (heuristika 8) | Maknuti s početnog zaslona; ostaviti u Tagesbilanzu i dodati u Mehr („Werben bei Wie weit?“). |
| B5 | 2 | Nakon odgovora vidi se vozilo, ali ne i **koliko je odgovor bio rijedak** – a to je srž igre. (heuristika 1, 1.6 povratna informacija) | Uz vozilo kratko „selten / häufig“ ili postotak (ako se smije pokazati prije ponoći – odluka). |

## 4. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

- **Uvod – dva prijedloga, treba odluka Kresimira.**
  - Procjena (A1, prihvaćeno 23. 11.): uvod u 3 koraka s primjerom **i** pravilo u jednoj rečenici iznad izbora.
  - ChatGPT: prvo **samo** rečenica „Seltene Antworten bringen dich weiter.“ iznad izbora (ista je u strožem prolazu teksta, `03_…`);
    uvod u 3 koraka dodati tek ako test s ljudima (Sprint 33) pokaže da igru ne razumiju.
- **TEXT-02 (novo, T 2):** pri kraćenju ne zamjenjivati riječ ikonom koju igrač ne poznaje; nepoznata ikona dobiva natpis.

## 5. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- Glavno pravilo vidljivo je na 360 px bez skrolanja, iznad izbora kolodvora.
- Novi igrač prije prve vožnje svojim riječima kaže „rijedak odgovor = dalje“ (provjera u Sprintu 33).
- Nakon odgovora vidi se koliko je odgovor bio rijedak.

## 6. Otvoreno za Kresimira
1. Uvod: 3 koraka odmah, ili prvo samo rečenica (vidi 4).
2. B5: riječ („selten / häufig“) ili postotak – i smije li se pokazati prije ponoći, dok rijetkost još nije konačna.

## 7. Uz to
Uvod mora poštovati pravilo 1.7 – tri kratka koraka, bez odlomaka.

## 8. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.

## 9. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije prije izmjena: `B_App/web/_tmp/sprint27-vorher-2026-11-24/` (`.txt`). `tsc` prolazi; igra nije pokretana.
- **A1** (`spiel/Partie.tsx`): pri prvom dolasku iznad Tagesdreiecka kartica „So geht's“ s 3 koraka (❓ 8 Fragen, z. B. „Nenne ein
  Bundesland“ · 🚀 Seltene Antwort (Saarland statt Bayern) = schnelleres Fahrzeug · 🗺️ Jedes Feld … gehört dir) i „Los geht's“;
  pamti se u pregledniku (`wieweit:intro:gesehen`). Rečenica pravila iznad izbora ostaje (Sprint 25).
- **A3**: ⓘ uz „Tagesdreieck“ i uz „N Felder“ (jedna rečenica na dodir). **Karta tijekom vožnje:** „noch 312 km bis Köln“ /
  „Ziel erreicht“ umjesto „… km ab Start“; redak „Noch … km bis …“ ispod karte maknut (isto stoji na karti).
- **Bez rezultata u zaglavlju** tijekom vožnje.
- **km² samo u detaljima:** van iz zaglavlja, retka nakon odgovora, podataka prije polaska, Tagesbilanza (rezultat „N Felder
  erobert“, natpis karte „4 % erobert“, Replay, retci Fahrtenbucha), teksta za dijeljenje, tablice Freundeslige, Bilanza
  („km² gesamt“), Karte i lokalne statistike. **Ostaje** u otvorenom danu Fahrtenbucha (Fahrgast) i na javnim stranicama dana.
- **B5**: nakon odgovora „🚄 **Liechtenstein** · selten · +82 km“ (sehr selten ≥ 0,8 · selten ≥ 0,55 · mittel ≥ 0,3 · häufig;
  Raketa = „Rakete“); naziv vozila kao tooltip. Tijekom dana to je međustanje rijetkosti.
- **A5**: početni zaslon bez „Dein Logo hier?“ (logotipi zakupljenih sponzora u legendi ostaju); Tagesbilanz ostaje; Mehr dobiva
  „Werben bei Wie weit?“ (poveznica `kontakt_url` iz `content/sponsoren.yaml`).

## 10. Testna lista za Kresimira
1. **Uvod:** u privatnom prozoru (ili nakon brisanja podataka preglednika) otvori igru → kartica „So geht's“ s 3 koraka; „Los
   geht's“ je zatvara; nakon osvježavanja se više ne pojavljuje.
2. ⓘ uz „Tagesdreieck“ i „Felder“: dodir otvara jednu rečenicu, drugi dodir zatvara.
3. Vožnja: zaglavlje bez km²/%; na karti „noch … km bis <Ziel>“, na cilju „Ziel erreicht“.
4. Nakon odgovora: riječ rijetkosti („häufig“ … „sehr selten“, kod Rakete „Rakete“), bez km².
5. Tagesbilanz: velik postotak, ispod „N Felder erobert“ i km do Endstation – bez km²; tekst za dijeljenje „🗺️ 4 % erobert“.
6. Freundesliga tablica i Fahrgast → Bilanz bez km²; otvoren dan u Fahrtenbuchu i dalje s km².
7. Početni zaslon bez „Dein Logo hier?“; Mehr → „Werben bei Wie weit?“ otvara kontakt; Tagesbilanz i dalje nudi „Dein Logo hier?“.
