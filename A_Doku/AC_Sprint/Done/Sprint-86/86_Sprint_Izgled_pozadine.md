# Sprint 86 – Izgled: pozadine u bojama zemlje igre

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **smjer D; dio B (krajolici) izveden 12. 12.; dio A izveden 12. 12. (86-02 … 86-04) – baza i krajolici U BAZI, kod čeka build/deploy.**
Ideje: ChatGPT / Gemini (`Chat-Gemini/`, promptovi `A_Doku/AB_Art/prompt_pozadine_chatgpt_gemini.md`).
Probna stranica: `probna_pozadine_po_zemlji.html` (ova mapa; ista na claude.ai, privatno).

## Izabrani smjer – varijanta D (Kresimir 12. 12. 2026)

Tri sloja; mreža i trasa iz podataka u bazi, krajolici izrađeni unaprijed po zemlji i regiji:
1. **Gore desno – mreža zemlje:** stvarni obris, kolodvori i veze karte (`karte.obris`, `netz_orte`, `netz_kanten`), tri linije u bojama
   zastave između najvećih gradova; blijedi prema sredini. Blaga animacija (linija se iscrtava, vlak putuje).
2. **Dolje lijevo – karta s trasom dana:** manja karta iste zemlje, na njoj **prava vožnja dana** (Von → cilj): prijeđeni dio pun (boja zemlje),
   ostatak blijed i isprekidan. **Žuta točkica stalno kruži od polazišta do kolodvora do kojeg je igrač stigao** (nakon svakog odgovora petlja
   je dulja), kratka stanka na kolodvoru igrača, pa ispočetka. Animacija stalno radi; bez animacije (sustav igrača) točkica stoji na kolodvoru igrača.
3. **Donji rub – krajolik:** **svaka zemlja svoj krajolik, i više krajolika po zemlji – po regiji** (Kresimir 12. 12.: „ljudi to pamte;
   ako ih bude puno, to je bomba“). Regije već postoje u obrisu karte (savezne zemlje, kantoni, županije …); krajolik se bira po regiji
   kolodvora na kojem je igrač (npr. Bavarska → Alpe, Dalmacija → otoci). Svi krajolici se izrađuju unaprijed (vidi 86-02b). Blagi pomak.

Odbačeno: zasebna trasa preko sredine ekrana (previše), traka i rub u bojama zastave (C), znamenitosti, tamne pune trake u zaglavlju.
Sredina (kartice s tekstom) ostaje mirna; kartice neprozirne.

## Cilj

Pozadina više nije samo jedna boja: **boje zastave zemlje koja se vozi**, moguće blago animirano – ali **tekst i gumbi uvijek čitljivi**.
Ukras samo u **manje bitnim dijelovima**: zaglavlje, rubovi, prazan prostor, npr. **stilizirani detalj karte** zemlje.

## Načela

- Bez slika ako može: CSS / SVG (malo, brzo, oštro na svakom ekranu). Stilizirani detalj karte crta se iz **obrisa i mreže karte u bazi**
  (`karte.obris`, `netz_orte`, `netz_kanten`) – prava karta igre, bez nacrtanih slika.
- Nikad iza teksta kartica; kontrast teksta ostaje ≥ 4,5 : 1 (provjera alatom).
- **Smanjeno kretanje** (sustav igrača) → bez animacije. Animacija spora, samo na rubu; ne troši bateriju (bez videa, bez stalnog crtanja u JS-u).
- Tamni način: posebna varijanta (prigušene boje).
- Interrail linija (Sprint 87): boje prelaze iz zemlje u zemlju duž linije.

## Pravila izvedbe (iz dokumenata ChatGPT / Gemini, potvrdio Kresimir 12. 12.)

- Tema slijedi **zemlju (i regiju) u kojoj je vlak**, nikad jezik.
- Bijela / vrlo svijetla boja samo kao ispuna, nikad kao tanka linija na svijetloj podlozi.
- SVG ugrađen u stranicu (inline), boje preko CSS varijabli – samo tako vrijede boje zemlje i tamni način.
- Ukras je zaseban sloj: ne prima klik ni fokus (`pointer-events: none`), ne pomiče sadržaj, nema značenja za čitač ekrana.
- Provjera na 320, 375, 390, 430 px i računalu; kontrast teksta ≥ 4,5 : 1; bez preklapanja s navigacijom i rubovima ekrana.
- **Prekidač animacije za igrača** (Putnik › postavke) uz postavku sustava – točkica stalno kruži, pa igrač mora moći isključiti.
- Bez grbova, zastava i službenih znakova iz skica.

## Katalog paleta (potvrdio Kresimir 12. 12.)

`Chat-Gemini/Wie_weit_Pozadine_Dizajn_i_Implementacija.docx`, str. 9–13: tri prigušene boje (A, B, C) i prijedlog motiva za ~100 zemalja
(Europa, Turska, Rusija, Kazahstan, Kavkaz, Amerike, Karibi, Australija, NZ). Postaje početni sadržaj u bazi: nova karta dobiva prijedlog
boja iz kataloga, Kresimir potvrđuje / mijenja u adminu. Tamne varijante boja računa Claude (svjetlije za tamnu podlogu), također u adminu.

## Koraci

### 86-01 Izbor smjera ✅ (12. 12.)
- Probna stranica s varijantama A / B / C / D za DE, HR, CH (svijetlo, tamno, animacija, napredak) – izabrana **D**.

### 86-02 Baza i admin: boje i krajolici
- Tablica katalog paleta (kod zemlje → boje A/B/C, prijedlog motiva) iz dokumenta; po karti (`karte`) izabrane boje (svijetle i tamne) – u adminu
  (Nova karta › Osnovno, prijedlog iz kataloga). Igra ih dobiva s podacima karte (Worker).
- Krajolici: po karti **osnovni krajolik** + po potrebi **krajolik po regiji** (šifra regije iz obrisa, npr. DE-BY, HR-SJ); datoteke u Storageu
  (bucket npr. `krajolici`, `<karta>.svg`, `<regija>.svg`), upis i pregled u adminu (Nova karta, novi korak „Pozadina“: boje, krajolici, „n od N regija“).
- Bez krajolika → donji rub bez krajolika (bez zamjene – pravilo „bez rezerve koja skriva“).

### 86-02b Izrada krajolika → **DIO B** (niže, druga sesija)

### 86-03 Igra
- Komponenta pozadine (tri sloja iz D): mreža i obris iz podataka karte (već ih igra ima za kartu), trasa dana i napredak igrača iz vožnje
  (isti podaci kao traka napretka), krajolik po regiji kolodvora igrača (pri prelasku u novu regiju krajolik se blago pretopi).
  Promjena zemlje = promjena boja, karte i krajolika.
- Prekidač animacije u Putniku (pamti se uz profil).
- Pozadina samo na ekranima gdje ne smeta (Heute, vožnja, Putnik); na karti i u duelu bez nje – odluka pri izvedbi.

### 86-04 Worker stranice
- Isti ukras na Reisen / kolodvori / Erfolgi (igra iz putanje).

### 86-05 Provjera i deploy
- Kontrast, smanjeno kretanje, tamni način, 375 px i računalo, sve aktivne karte.

---

## DIO B – izrada krajolika (druga sesija)

Dio A (ova sesija: baza, admin, igra) i dio B (krajolici) ne ovise jedan o drugome. Dok krajolika nema, donji rub je prazan.

### 86-B1 Što se izrađuje ✅ 12. 12. 2026 (područja potvrdio Kresimir 12. 12.)
- Za svaku kartu **osnovni krajolik** zemlje i **krajolici po području** – području = skupina regija iz obrisa karte
  (npr. Njemačka: Sjever / Alpe / Rajna / Istok …; Hrvatska: Jadran / Slavonija / Središnja …). Igra pokazuje krajolik područja kolodvora
  na kojem je igrač; regija koja nije ni u jednom području dobiva osnovni krajolik zemlje.
- Prvo aktivne karte: **DE, AT, CH, HR, GB, RS, BA, US**; zatim FR, IT, CA (kad budu karte).
- Područja predlaže druga sesija po karti (2–6 po zemlji; manja zemlja može imati samo osnovni), Kresimir potvrđuje prije crtanja.
- Motivi: prepoznatljiv **prirodni** karakter područja (Alpe, Jadran s otocima, Sjeverno more i dine, Dunav i ravnica, šuma i jezera,
  vinogradi, kanjoni …) i općeniti predmeti (svjetionik, vjetrenjača, vijadukt, sela). **Bez** poznatih građevina i spomenika, grbova,
  zastava, teksta i brojeva. Prijedlog motiva po zemlji: katalog u `Chat-Gemini/Wie_weit_Pozadine_Dizajn_i_Implementacija.docx` (str. 9–13).

### 86-B2 Oblik datoteke (obavezno – inače ne vrijede boje zemlje i tamni način) ✅ 12. 12. 2026
- **Izravno SVG** (preporuka; Blender ne izvozi čist SVG – smije poslužiti samo kao skica / referenca).
- `viewBox="0 0 1080 200"`, igra ga prikazuje s `preserveAspectRatio="xMidYMax slice"` – na mobitelu se vidi srednjih ~400 jedinica,
  na računalu cijela širina: **najvažniji motiv u sredini** (x 340–740), rubovi se smiju odrezati.
- **Bez vlastitih boja:** samo ravne plohe (`<path>`), svaka s jednom klasom sloja – boju i prozirnost daje igra iz palete zemlje:
  `k1` daleki sloj (najsvjetliji), `k2` srednji, `k3` bliži, `k4` naglasak (npr. kuće, vijadukt), `kv` voda, `ks` snijeg / svjetle plohe.
  Nikakvi `fill`, `stroke`, `style`, `opacity`, gradijenti, filteri, slike, tekst ni `<defs>`.
- Gornji dio datoteke prazan (prozirno); oblici rastu od dna; najviši vrh do ~y 40.
- Tanke linije nisu dopuštene (bijela linija na svijetloj podlozi se ne vidi) – detalji kao plohe, najmanje ~3 jedinice.
- Pruge i kolodvori **ne** idu u krajolik (trasu crta igra).
- Najviše ~15 KB po datoteci; koordinate na 1 decimalu.
- Ime datoteke: `<KARTA>.svg` (osnovni) i `<KARTA>-<podrucje>.svg` (npr. `DE-alpe.svg`, `HR-jadran.svg`); područje malim slovima, bez razmaka.

### 86-B3 Popis područja ✅ 12. 12. 2026 (prijedlog)
- Uz krajolike datoteka `podrucja.json`: `{ "DE": { "alpe": ["DE-BY", "DE-BW"], "sjever": ["DE-SH", "DE-HH", "DE-NI", "DE-HB", "DE-MV"], … }, … }` –
  šifre regija točno kao u obrisu karte (admin › Nova karta › Obris; za DE 16 saveznih zemalja, CH 26 kantona, HR 5 regija …).
- Claude iz `podrucja.json` puni bazu (86-02).

### 86-B4 Pregled i predaja ✅ 12. 12. 2026 (upis u Storage čeka pregled i 86-02)
- Mapa `A_Doku/AB_Art/krajolici/<KARTA>/` + `podrucja.json` + `pregled.html`: svi krajolici obojeni paletom zemlje iz kataloga, svijetlo i tamno,
  širina mobitela i računala.
- Kresimir pregleda; upis u Storage (bucket `krajolici`) u adminu nakon 86-02 – ili druga sesija upisuje izravno kad je 86-02 izveden.

### Izvedeno – dio B (12. 12. 2026, Claude Code)

- **Opseg proširen (Kresimir 12. 12.):** osnovni krajolik za **sve zemlje Europe, obiju Amerika i Australije** – svih 88 zemalja iz kataloga paleta
  (Europa s Turskom, Rusijom, Kazahstanom i Kavkazom; Sjeverna i Srednja Amerika s Karibima; Južna Amerika; Australija; Novi Zeland).
  Uz to **40 krajolika po području** za 8 aktivnih karata (DE 5, AT 3, CH 5, HR 5, GB 6, RS 5, BA 4, US 7) – ukupno **128 SVG-ova**.
- **Kako:** izravno SVG iz generatora `A_Doku/AB_Art/krajolici/krajolici.py` (Python, samo stdlib; Blender ne izvozi čist SVG – 86-B2).
  Isti motivi za sve (planine sa snijegom, brda, ravnica s poljima, more i otoci, obala koja se spušta u more, fjord, jezera i šume, vulkan,
  stolne planine i kanjon, pustinja s kaktusima, tropska obala s palmama, prašuma, Ande, pampa, zaleđe, dine, klanac s kamenim mostom,
  sela, svjetionik, vjetrenjača, vjetroelektrana, vijadukt, silos, jedrilica); svaka zemlja ima svoju temu i svoj raspored (sjeme = šifra).
  Ponovno: `py -3 krajolici.py` (zemlje u `Z`, područja u `P`; isti ulaz = ista slika).
- **Pravila 86-B2 provjerena skriptom za svaku datoteku:** `viewBox 0 0 1080 200`, samo `<path class="k1|k2|k3|k4|kv|ks">`, bez fill / stroke / style /
  opacity / defs / teksta / slika; vrh ≥ y 40; glavni motiv u x 340–740; koordinate na 1 decimalu (relativne); **najveća 14,3 KB** (granica 15).
- **Datoteke:** `A_Doku/AB_Art/krajolici/<KARTA>/<KARTA>.svg` i `<KARTA>-<podrucje>.svg`; `podrucja.json` (8 karata);
  `pregled.html` – svaki krajolik u paleti iz kataloga, svijetlo i tamno, računalo i mobitel (390 px, `xMidYMax slice`).
- **Prijedlog boja slojeva za igru (dio A, u `pregled.html`):** k1 / k2 / k3 = boja A 16 / 30 / 46 % uz podlogu (tamno 26 / 38 / 50 %),
  k4 = boja B 72 %, a kad je B preblijeda (svjetlina > 0,45, npr. DK, GR, FI, AT, CH) A potamnjena – inače se kuće i vijadukti ne vide;
  kv = plavkasto uz A; ks = gotovo bijela (tamno: prigušena).
- **Područja (potvrdio Kresimir 12. 12.):**
  DE sjever (SH, HH, NI, HB, MV – dine i svjetionik), alpe (BY), svarcvald (BW), rajna (RP, SL, HE, NW – rijeka i vinogradi), istok (BB, BE, ST, SN, TH – jezera i šume);
  AT alpe (8, 7, 5, 2), dunav (3, 4, 9), istok (1, 6);
  CH alpe (VS, GR, UR, GL, OW, NW – vijadukt), tesin (TI), jura (JU, NE, SO, BL, BS, SH), zenevsko (GE, VD, FR), srediste (ZH, AG, LU, ZG, SZ, SG, TG, AR, AI, BE);
  HR istra (IK), dalmacija (DA), slavonija (SL), zagorje (SJ), sredisnja (SR);
  GB skotska (SC), sjever (NE), wales (MW), jugozapad (SW), jugoistok (LS – bijele stijene), sjeverna_irska (NI);
  RS vojvodina (01–07), dunav (00, 10, 11, 14), sumadija (08, 09, 12, 13, 17, 19), zapad (16, 18), jug (15, 20–24);
  BA hercegovina, krajina, posavina, planine; US sjeveroistok, apalaci, jug, ravnice, stjenjak, jugozapad, pacifik (popis država u `podrucja.json`).
- ⚠️ **BA obris:** više regija ima istu šifru (`BA-BIH` ×10, uz `BA-SRP`) – šifra ne određuje regiju. U `podrucja.json` za BA stoji `šifra#naziv`
  (naziv točno kao u obrisu); dio A mora za BA birati po nazivu ili obris dobiva jedinstvene šifre.
- **Otvoreno:** područja potvrđena 12. 12.; upis u bucket `krajolici` (admin nakon 86-02). FR, IT i CA dobivaju područja kad budu karte.

## Izvedeno – dio A (12. 12. 2026, Claude Code)

- **86-02 baza** (`migrations/Done/20261212470000_sprint86_02_pozadine.sql`, izvedeno): `farben_katalog` (88 zemalja – A, B, C i tema iz
  `A_Doku/AB_Art/krajolici/krajolici.py`, Gemini str. 9–13), `karte.farben` (prijedlog iz kataloga za sve karte), `karte_podrucja` (iz `podrucja.json`,
  40 područja za 8 karata; okidač verzije `karte`), bucket `krajolici` (SVG ≤ 50 KB, upis samo admin), `karta_pozadina(karta)` (boje, ima li osnovni
  krajolik, područja s regijama i krajolikom), `admin_karta_farben_setzen`, `admin_krajolik_gespeichert`.
  **Svih 128 krajolika upisano u bucket**; sve aktivne karte (AT, BA, CH, DE, GB, HR, RS, US): boje + osnovni krajolik + sva područja ✓.
- **Worker:** `/krajolici/<ime>.svg` (Storage, image/svg+xml), `/daten/pozadina/<KARTA>.json` (`karta_pozadina`, verzija `karte`).
- **86-03 igra:** `lib/pozadina.ts` (vožnja dana za pozadinu, prekidač animacije), `lib/liga.ts` `pozadinaLaden`, `components/Pozadina.tsx` (tri sloja D,
  portal na body, `z-index: -1`, ne prima klik, `aria-hidden`): mreža gore desno (obris, veze, kolodvori), mala karta dolje lijevo – prijeđeni dio trase,
  **cijela trasa i cilj tek kad je vožnja gotova** (pravilo Sprinta 60: cilj se ne otkriva ranije), žuta točkica kruži od polazišta do kolodvora igrača
  (`animateMotion`, bez animacije stoji); krajolik po području kolodvora igrača (`felder.bl` → `karte_podrucja`), inače osnovni, pretapanje 1 s; SVG se čisti
  (samo `<path class="k…">`). Boje i tamni način u CSS-u (`globals.css` `.pozadina`, `.pz-*` – formule slojeva iz `pregled.py`).
  Prikaz: Heute i Putnik (karta, duel, Lernen bez pozadine). `Partie.tsx` javlja trasu, km i kraj. Prekidač **Animation** u Putniku (`fahrgast.animation`).
- **86-02 admin:** čarobnjak Nova karta, novi korak **9 Pozadina** (`components/KartaPozadina.tsx`): boje A / B / C (spremanje), „Landschaften: n von N“,
  pregled svakog krajolika u bojama karte, upis SVG-a (provjera: viewBox 1080 × 200, samo slojevi k1…ks, ≤ 50 KB). Aktiviranje je sada korak 10.
- **Provjera:** `tsc` igra, admin, Worker bez grešaka; `texte:pruefen` bez nalaza u novim datotekama.
- **Čeka:** `web` `npm run build` → `worker` `npm run deploy` → admin build + deploy; pregled na 320 / 375 / 390 / 430 px i računalu, svijetlo i tamno.
- **86-04 Worker (Kresimir 12. 12.: „unutar jedne zemlje korisnik ne smije primijetiti promjenu“):** igra sprema nacrtanu pozadinu po karti u preglednik
  (`wieweit:pozadina:<KARTA>`, i nakon učitavanja krajolika); stranice Workera te karte (Reisen, kolodvori, Erfolgi) je ubacuju na početku stranice
  (`seiten.ts` `pozadinaJs`) – isti krajolik područja, ista točkica, iste boje. Tko igru nije otvarao (tražilica) – stranica bez pozadine.
  CSS pozadine premješten u `web/app/kopf.css` (dijele ga igra i Worker). Ispravak: tijelo stranice s pozadinom je prozirno (boju daje `html`),
  inače bi u igri pokrilo sloj.
- **BiH:** jedan krajolik za cijelu zemlju (Kresimir 12. 12.: ionako je cijela brdovita) – područja BiH se ne razlikuju, tako ostaje.
- **Otvoreno:** kontrast provjeriti na uređaju.

## Otvoreno

- Područja po zemlji – potvrđena 12. 12., u `A_Doku/AB_Art/krajolici/podrucja.json` i u `pregled.html` (vidi „Izvedeno – dio B“).
