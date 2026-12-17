# Sprint 93 – Tri čarobnjaka: objava pitanja i pokretanje liga (KO, IR, nacionalne)

Stanje: **PLAN – odluke O1–O5 donesene 16. 12. (Kresimir), O6 prijedlog**. Nastao 16. 12. 2026.

Kresimir (16. 12. 2026): „ovo što sada imamo ja ne mogu nikako koristiti; to treba ići kroz wizard, i to posebno tri wizarda: jedan za KO ligu,
jedan za IR lige i jedan za nacionalne lige.“

## Polazište (16. 12.)

- Katalog Vožnje: samo **ed_03**, 16.503 pitanja, sva `bereit` + `aktiv`, **gotovo ništa odobreno** (`freigabe`) – igra uzima samo odobrena.
  - **KO**: 152 pitanja × 49 izvora (po jedan izvor za svaki jezik), 1.824 odobrena (ostaci).
  - **IR**: 12 regija, po jedan izvor s tekstovima na jezicima regije (npr. `de-DACH`: de, at, chd, chf, chi; `sv-NORD`: 8 jezika).
  - **Nac**: 45 zemalja, po jedan izvor (npr. `de-CH`: chd, chf, chi …; `nl-BE`: nl, fr, de).
- Igara nema (obrisane 16. 12.). Sve karte složene (Kresimir).
- Dopuna odgovora IR lista prije objave (`wie-weit-ir-dopuna-uputa.md`) gotova samo za **IR-DACH, IR-EXYU, IR-APEN**.
- Današnji alati raštrkani: odobrenje u Editoru (po pitanju), „Izdanje gotovo“ u Izdanjima, generator razlikovnih riječi u Izdanjima,
  igra u Igre, izvori u Igre / Č1, rute + paketi + raspored u Č1 / Č6, zajednički plan u Č6.
- **Č1 Pokretanje računa s jednim jezikom igre** (`ig.jezik` svugdje): za KO ne radi (izvori drugih jezika = 0 pitanja, `admin_pakete_igra`
  na stranom izvoru pada), za IR / nac s više jezika isto.

## Načelo

Jedan čarobnjak = jedna razina, od pitanja do aktivne lige, bez skakanja po adminu. Isti okvir kao Nova karta (`Carobnjak`, `useKorak`,
stanje svakog koraka računa baza – ✅ / ⚠️ / ⏳, svaki korak se može otvoriti, korak u adresi). Na vrhu izbor lige (KO: Europa; IR: regija;
nac: zemlja). Radnje su gumbi; teške radnje u obrocima s trakom napretka (kao „Objava mreže“, generator).

## Tri čarobnjaka

### Č-KO – Kontinentalna liga (Europa)

| # | Korak | Što radi | Stanje ✅ kad |
|---|---|---|---|
| 1 | Karta | stanje KO-EU (mreža objavljena, opisi, nazivi) – poveznica na Novu kartu | karta spremna |
| 2 | Izvori po jeziku | tablica 49 jezika: izvor, pitanja (152), prevedeno, odobreno, razlikovne riječi | svaki jezik ima izvor sa 152 |
| 3 | Odobrenje | „Odobri sve“ / po jeziku – `freigabe` za `razina = 'ko'` izvora | sve odobreno |
| 4 | Razlikovne riječi | generator za sve izvore u obrocima | svi izvori generirani |
| 5 | Igra | jedna igra Europa (KO-EU, en) + „izvori svih jezika“ (`admin_kontinent_izvori`) – automatski spremljeno | igra s izvorima |
| 6 | Zajednički plan | od datuma, broj dana (`zajednicki_plan_erzeugen`) | plan ≥ 14 dana |
| 7 | Rute | nove rute KO-EU (Edge `rute`) | ≥ 14 ruta |
| 8 | Raspored | dani igre (`admin_raspored_anwenden`) | dani ≥ danas + 13 |
| 9 | Postavke | naziv, kratica, prvi dan, znak 🇪🇺 | ispunjeno |
| 10 | Pregled i aktiviranje | popis što fali, „Aktiviraj“ | igra aktivna |

### Č-IR – Interrail lige

Izbor regije (12). Koraci kao KO, uz razlike:
- **Odgovori (prije odobrenja):** stanje dopune IR liste (dugi rep, poznatost, prijevod) – oznaka „dopuna gotova“ po regiji; bez nje se ne odobrava.
- **Jezici regije:** pitanja jednog izvora na svim jezicima regije – tablica prijevoda (fali li neki jezik).
- **Paketi** (`pakete_erzeugen_jezik`) umjesto zajedničkog plana.
- Igra(e): vidi **O1**.

### Č-NAC – Nacionalne lige

Izbor zemlje (45). Koraci: karta → pitanja i jezici zemlje → odobrenje → razlikovne riječi → igra(e) (O1) → rute → paketi → raspored →
postavke → pregled i aktiviranje. Zamjenjuje Č1 Pokretanje (O3).

## Podsprintovi (nakon odluka)

- **93-01** Baza: stanje razine po ligi (jedna funkcija `admin_liga_spremnost(razina, liga)`), skupno odobrenje po razini i izvoru
  (`admin_ed_freigabe_skupno` proširen razinom), generator kao radnja čarobnjaka.
- **93-02** Č-KO (admin) + igra s više jezika (paketi / raspored bez `ig.jezik`).
- **93-03** Č-IR (admin) + oznaka „dopuna gotova“.
- **93-04** Č-NAC (admin), Č1 u arhivu.
- **93-05** Shell: čarobnjaci KO / IR / NAC umjesto Č1; tekstovi de/en/hr.

## Izvedeno

- **93-01 (16. 12.)** baza: `admin_liga_izvori`, `admin_liga_odobri`, `admin_igra_spremnost` (izvori ✅ po odobrenju razine) – izvedeno, u Done.
- **93-02 (16. 12.)** `admin-app/components/LigaKO.tsx` + `/carobnjaci/ko/` + izbornik; tekstovi `admin.lg_*` (de/en/hr) u bazi. Čeka deploy admina.
  Prvi izvori KO: `lb` nema izvor (igrači lb dobivaju pitanja na jeziku karte – vidljivo u koraku 2).
- **93-03 (16. 12.)** IR: `ir_regije.dopuna_gotova` + `admin_ir_dopuna_setzen`, odobrenje IR bez dopune odbijeno; jedan čarobnjak `Liga.tsx` za sve tri vrste
  (IR koraci: karta · dopuna · izvor i jezici · odobrenje · razlikovne riječi · igra · rute · paketi · raspored · postavke · aktiviranje). Čeka deploy admina.
  O1 bez nove logike: jezici lige = `zielgruppen.sprache` + `dodatni_jezici` (81-03).
- **93-04 (16. 12.)** nacionalne lige `/carobnjaci/nac/`; Č1 Pokretanje u `B_App/_arhiva/admin_2026-12-16/`; poveznice (Igre › Pregled, Nova karta) na čarobnjak lige.
  93-05 (izbornik, tekstovi) izveden usput. Čeka deploy admina i Kresimirovo isprobavanje.

## Odluke (Kresimir, 16. 12. 2026)

**Odlučeno:** O1 jedna liga po regiji / zemlji, jezik po igraču · O2 cijeli izvor jednim klikom · O3 Č1 u arhivu · O4 Č6 ostaje
(produljenje svih liga), čarobnjak slaže prve dane · O5 IR se ne odobrava prije dopune.


- **O1 – IR i nac s više jezika:** jedna liga s više jezika (kao KO: jedna ljestvica, igrač dobiva pitanja na svom jeziku iz istog izvora)
  ili igra po jeziku (IR-DACH de, IR-DACH chf … – odvojene ljestvice)? Prijedlog: **jedna liga po regiji / zemlji, jezik po igraču**.
- **O2 – Odobrenje:** cijeli izvor jednim klikom (sadržaj je već pregledan) ili pregled po pitanju u čarobnjaku? Prijedlog: **jednim klikom**,
  Editor ostaje za pojedinačne ispravke.
- **O3 – Č1 Pokretanje:** ide u arhivu kad Č-NAC proradi? Prijedlog: **da**.
- **O4 – Raspored:** dio svakog čarobnjaka (prvih N dana); Č6 ostaje za kasnije produljenje svih liga. Prijedlog: **da**.
- **O5 – IR bez dopune (9 regija):** čarobnjak ne pušta odobrenje dok dopuna nije gotova? Prijedlog: **da**.
- **O6 – Redoslijed izrade:** KO prvi (Europa), zatim IR (DACH, EXYU, APEN), zatim nac.
