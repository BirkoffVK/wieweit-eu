# 53 — Sprint: Nadopuna pitanja za vožnje (Katalog)

> **Stanje:** 53-01 u tijeku (1. 12. 2026). Dogovor Kresimir ↔ Claude, 1. 12. 2026.
> Odnosi se samo na Katalog vožnji `B_App/content/katalog/e01` (1.440 pitanja, 24 grupe). **Duell-master se ne dira i ne koristi** –
> od sada su to dva odvojena sustava pitanja.

## 1. Problem

- Popisi odgovora imaju puno stručnih i dugih izraza, a nedostaju im obične riječi koje igraču prvo padnu na pamet
  (primjer: u „klasična igračka za unutra“ – 15.04.01 – nema **Ball**).
- Dio pitanja je preuzak (točna godina, kratko razdoblje), npr. „Prvak Formule 1 2017.“.
- Posjećenost je u 1.084 od 1.440 pitanja samo procjena iz ranga (`pv_quelle: rang`), pa rijetkost ne odgovara stvarnosti.

## 2. Pravila (dogovoreno)

- **Ništa se ne briše.** Ni pitanje ni odgovor. Samo dodajemo.
- **Isti pojam smije biti na više popisa** (lopta i „unutra“ i „vani“). Pitanje je samo bi li ga igrač rekao.
- **Nema gornje granice** duljine popisa – neki popisi mogu imati i 1.000 valjanih odgovora.
- Novi odgovori **dopisuju se** na kraj popisa i nastavljaju šifre (`15.04.01_068`, `_069` …).
- Nova pitanja (prolaz 2) idu u svoju podgrupu pod **sljedećom slobodnom šifrom**.
- Ništa još nije objavljeno; sve je u obradi.

## 3. Podsprintovi

### 53-01 — Prolaz 1: nadopuna popisa (u tijeku)
- Agenti (Sonnet, nizak napor), jedan po grupi, predlažu **samo riječi** – ne pišu u YAML.
- Ulaz po grupi: `B_App/_tmp/sprint53_p1/GG.txt` (pitanje, granice, postojeći odgovori s aliasima).
- Izlaz po grupi: `B_App/_tmp/sprint53_p1/GG.tsv` – `šifra pitanja <TAB> naziv [<TAB> alias1|alias2]`.
- Upis: `node scripts/ergaenzen.mjs upis --datei ../_tmp/sprint53_p1/GG.tsv` (u `B_App/editor/`). Skripta:
  - nova šifra = najveći broj + 1;
  - preskače naziv koji već postoji kao naziv ili alias (i neaktivni), istom normalizacijom kao igra;
  - novi odgovor: `pv_monat: null`, `status: Aktivno`, **`neu: p1`** (oznaka prolaza – lako pregledati ili vratiti).
- Sigurnosna kopija prije upisa: `B_App/_tmp/katalog_vorher_53/e01/`.
- Nakon upisa: `npm run pruefen` u `web/` (0 grešaka).
- **Stanje 1. 12.:** prvi krug (Sonnet, nizak napor) dao je 21.247 prijedloga za 1.290 pitanja. Početak popisa je dobar, a dugi rep ima
  opskurnih pojmova, parova jednina/množina i pogrešaka koje zapravo pokazuju da je pitanje preusko („TV-Koch in Deutschland“ → Bobby Flay).
- **Drugi krug – provjera (Sonnet, srednji napor):** agent po grupi razvrstava svaki prijedlog u `OK` (vrijedi za postojeće pitanje),
  `SIRE` (vrijedi samo za šire pitanje) ili ga odbacuje; svako usko pitanje (godina, razdoblje, zemlja, „direkt“) dobiva **`NEU`** – širu
  formulaciju – kad to ima smisla, i bez prijedloga. Svakodnevni njemački, ne školski. Izlaz `GG_pruef.tsv`; upis
  `node scripts/ergaenzen.mjs pruefung --datei ../_tmp/sprint53_p1/GG_pruef.tsv`:
  - `OK` → dopisuje se u postojeće pitanje;
  - `NEU` + `SIRE` → **novo pitanje** pod sljedećom slobodnom šifrom podgrupe: ostala polja od starog pitanja, odgovori = svi stari
    (nove šifre) + OK + SIRE, oznaka `entstanden: { aus: <stara šifra>, prolaz: p1 }`. Staro pitanje ostaje.
- Skripta preskače i varijante jednine i množine (Auto/Autos, Ei/Eier, Bein/Beine).
- Time je dio 53-03 (šira pitanja) obavljen već u 53-01.
- **Treći krug – dopuna (Opus, visok napor):** 304 pitanja (202 nova + 102 stara s manje od 30 odgovora); zatvoreni skupovi ostaju,
  ostalo dopunjeno (11.983 retka, `dopuna_*.tsv`, spojeno u `GG_final.tsv`).
- **UPISANO 1. 12. 2026:** 10.463 novih odgovora u postojećim pitanjima + **202 nova pitanja** (27.250 odgovora). Katalog: **1.642 pitanja,
  ~122.000 odgovora** (prije 1.440 / 86.033), medijan 69 po pitanju, 34 pitanja s 200+. `npm run pruefen`: 0 grešaka, 164 upozorenja
  (jackpot 1/2, „duplikat?“ jednina/množina, 20 „zu kurz“ – zatvoreni skupovi). Nova pitanja naslijedila su `freigabe` od starog
  (38 s `freigabe: false` jer je staro bilo objavljeno u testu).
- Usput ispravljen pad `web/scripts/pruefen.mjs` (`KATALOG is not defined` u završnom ispisu, od 44-07).

### 53-02 — Posjećenost (Wikipedia)
- `npm run pageviews` u `editor/` (pokreće Kresimir, treba internet; grupe jednu za drugom, vidi `editor/README.md`).
- Mjeri sve što nema `pv_quelle: wiki`: **nove odgovore i usput sve `rang` procjene** – time nestaje i problem procijenjene rijetkosti.
- Grokipedia ne objavljuje broj pregleda, pa ne ulazi u izračun.

### Nakon sprinta – katalog u bazu (odluka Kresimira 1. 12. 2026)
- Kad je katalog ovdje očišćen, **cijeli ide u bazu** (ne samo objavljeni dani kao danas preko `supabase:tage`).
- **Isto vrijedi za sve sustave pitanja:** Katalog vožnji, Duell, Weiche (skretnice) i Lernen – sve u bazu, bez dosadašnjeg
  petljanja s datotekama. YAML/TSV su bili dobri za nastanak prvih pitanja, za masovan rad su prenezgrapni.
  Razlog: dolazi puno prijevoda i klasifikacija pitanja – šifra pitanja/odgovora je ključ, prijevodi i oznake su tablice uz nju.
- Kresimir radi s **24 datoteke po grupama** (izvoz `ergaenzen.mjs export`), a spremljeno je pojedinačno po pitanju.
- Veličina (procjena): ~1.650 pitanja i ~125.000 odgovora ≈ **20 MB po jeziku** u Postgresu – prostor nije prepreka.
- Uskladiti s planom Sprinta 46 (editor na webu, gdje žive pitanja).

### 53-03 — Prolaz 2: šira pitanja (poslije, zasebno)
- Od uskih pitanja (točna godina, kratko razdoblje) pišu se šira i lakša sestrinska pitanja:
  „Prvak F1 2017.“ → „Wer war jemals Formel-1-Weltmeister?“. Staro pitanje ostaje.
- Novo pitanje: sljedeća slobodna šifra u istoj podgrupi; detalji (status, model) dogovaraju se prije početka.
