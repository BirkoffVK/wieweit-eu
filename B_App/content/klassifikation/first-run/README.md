# Klasifikacija Kataloga – zatvorene liste (dogovor Kresimir 6. 12. 2026)

Radna mapa za prvu klasifikaciju pitanja (master = njemački izvor). Ništa odavde još nije u bazi – najprije pregled, zatim upis
(K1 = `katalog_fragen.geltung`, K2 = `katalog_fragen.antworten_art`; K3 i K4 dobivaju stupce kad liste budu potvrđene).

## Izbornici igre (dogovoreno)
Materinji jezik · Jezik sučelja · **Pitanja** (jezik + zemlja paketa: `hr-DE` = hrvatski za Njemačku, `hr-HR` = hrvatski za Hrvatsku) · **Karta**
(samo trasa, kolodvori, animacija i partneri). Rezultat = % duljine trase → neovisan o karti; ljestvica samo po paketu pitanja.

## Liste
**K1 – važenje** (pitanje I svaki odgovor; odgovor se primjenjuje u paru s pitanjem)
`welt` · `kontinent:EU|AS|AF|NA|SA|OZ` · `region:<regija>` · `land:XX` · `laender:XX,YY,…`
Regije (zatvoren popis, dopuna samo dogovorom): DACH, BENELUX, BALKAN, SKANDINAVIEN, BALTIKUM, IBERIEN, BRITISCHE_INSELN, ALPEN,
MITTELMEER, NORDAMERIKA (US, CA), MITTELAMERIKA (MX, Srednja Amerika, Karibi), SUEDAMERIKA, ANZ (AU, NZ).
**`welt` = zaista jednako za sve zemlje – i pitanje i popis odgovora.** Pitanje koje ima smisla svugdje, ali odgovori ovise o zemlji,
nije `welt`: K1 je zemlja/regija njegova popisa, K2 `lokalno` (predložak za druge zemlje s vlastitim odgovorima).

**K2 – odgovori:** `univerzalno` (isti popis svugdje gdje pitanje vrijedi) · `lokalno` (popis po zemlji; odgovori nose vlastiti K1)

**K3 – ovisnost o jeziku i kulturi:** `neutralno` · `kulturno` (običaji, jela, mediji, marke – za drugu zemlju provjera/zamjena) ·
`jezično` (ovisi o samom jeziku – ne prevodi se, vrijedi samo za taj jezik)

**K4 – vrsta liste:** `zatvorena-potpuna` · `zatvorena-kratka` (do 12) · `otvorena`

**K5 – po jeziku nakon prijevoda:** `jasno` · `provjeriti` (posebna datoteka: pitanje + svi odgovori → provjera, nadopuna, validacija po zemlji)

## Paket `jezik-ZEMLJA`
Pitanje ulazi ako K1 pokriva ZEMLJU, K3 nije `jezično` za drugi jezik i K5 za taj jezik je `jasno`. Odgovori: `univerzalno` svi;
`lokalno` samo oni čiji K1 pokriva ZEMLJU (+ lokalni dodaci).

## Stanje
- `k_v1.tsv` – prvi prolaz (6. 12. 2026) po pravilima za svih 1.665 pitanja: K1/K2 iz Sprinta 54, K4 iz komplett/kurzliste/broja odgovora,
  K3 po ključnim riječima. Stupac `pregled` = razlog za ručni pregled.
- `k_v1_pregled.txt` – 371 pitanje za ručni pregled (Claude): 96 `welt` s lokalnim odgovorima, 210 `welt` + kulturno, 10 `welt` + jezično,
  K3 po heuristici (332), 61 lista s ≤ 12 odgovora bez oznake.
- `k_v1_rucno.tsv` – ručni pregled svih 371 (Claude, 6. 12. 2026) s napomenama (duplikati, DOPUNITI, predlošci).
- **`k_v2.tsv` – prva klasifikacija = pravila + ručni pregled** (stupac `izvor`). Raspodjela: K1 welt 1.021 · land 254 · region 207 ·
  kontinent 168 · laender 15 | K2 univerzalno 1.223 · lokalno 442 | K3 neutralno 1.469 · kulturno 172 · jezično 24 |
  K4 otvorena 1.575 · kratka 59 · potpuna 31. `welt` + `lokalno`: 0.
- Pravila iz pregleda: pitanje o VLASTITOJ zemlji („… u Njemačkoj“) = `lokalno` (predložak); pitanje o imenovanoj stranoj zemlji ili svjetskim
  stvarima = `univerzalno`; marke uvijek `lokalno` s tržištem popisa (osim globalnih); kršćanski kalendar = `kontinent:EU`; „jezično“ s
  „deutsch“ u pitanju = `univerzalno` (samo njemački paketi), općenito formulirano („frazem s dijelom tijela“) = `lokalno` (predložak po jeziku).
- **`k_v3.tsv` – SVE ručno pregledano (6. 12. 2026):** k_v2 + pregled svih 895 `welt` po pravilu zajedno s ogledom od 10 odgovora
  (`k_v2_welt_pregled.txt` → odluke `k_v2_welt_odluke.tsv`, 153 retka). Raspodjela: K1 welt 961 · land 266 · region 221 · kontinent 202 ·
  laender 15 | K2 univerzalno 1.192 · lokalno (predložak) 473 | K3 neutralno 1.450 · kulturno 190 · jezično 25 | K4 otvorena 1.578 ·
  potpuna 45 · kratka 42. Napomene: 102 duplikata, 28 DOPUNITI.
- Pravila iz pregleda „welt“: vrste biljaka i životinja na razini vrste (europske) = `kontinent:EU`; općenito pitanje („Nenne ein Raubtier“,
  „Nenne einen Vogel“) s europskim popisom ostaje `welt` + DOPUNITI svjetskim odgovorima; „berühmt/weltberühmt“ s njemačkim popisom =
  DOPUNITI ili predložak; zatvoreni skupovi (planeti, mjeseci, Grand Slam, prvaci SP) = `zatvorena-potpuna`.
- `welt_pregled.md` – svih 961 „svijet“ po grupama/podgrupama Kataloga s oznakama (D) duplikat, (+) DOPUNITI.

## K6 – stručnost (dogovor 6. 12. 2026, U TIJEKU)
Ljestvica za pitanje i za svaki odgovor: **1 opće poznato · 2 jednostavno · 3 stručno · 4 specijalizirano** (hobi može imati sve razine).
Različiti popisi – različit pristup: **popisi pojmova** (alati, zanimanja, kućanstvo, hrana, auto, zdravlje, odjeća, životinje, biljke,
znanost + pojmovni dijelovi 03/15/16/19) → ručno po ljestvici; **popisi imena** (mjesta, osobe, klubovi, marke) → poznatost iz posjećenosti
(izračun, još nije napravljen).
- `k6_top30.txt` – za svako pitanje najčešćih 30 % odgovora po Wikipediji (1.642 pitanja, 37.843 odgovora).
- `k6_pojmovi.txt` – 940 pojmovnih pitanja redom 06, 07, 08, 09, 10, 11, 12, 20, 21, 22, 03, 15, 16, 19 (do 25 odgovora po pitanju).
- `k6_pojmovi_rezultat.tsv` – **pregledano 70 od 940** (cijela 06 + 07.01): broj odgovora razine 3–4 među „čestima“, K6 pitanja, primjeri.
  Nalaz: u prosjeku svaki treći „česti“ odgovor je stručan; u 28 od 66 pitanja ≥ 40 % (Dübel 20/25, Schraubenkopf 18/23, Profile 18/25).
  Zaključak za razgovor: rijetkost iz Wikipedije za stručne popise ne radi – stručan pojam s puno pregleda daje malo km.
- `k6_odluke.tsv` – nalazi iz grupa 01/02 (imena: opskurna mjesta u top 30 %, čudni odgovori za provjeru).
- 7. 12.: pregledano **140 od 940** (+ 07.01.09 … 08.02.02). Ovaj korak: 293 od 1.330 „čestih“ stručno (22 %), ≥ 40 % u 6 od 70;
  K6 pitanja 1: 28 · 2: 36 · 3: 6. Zanimanja: puni nazivi Ausbildungsberufa i činovi su stručni; novi nalazi (duplikati, čudni odgovori) u `k6_odluke.tsv`.
- 7. 12. (2. korak): **210 od 940** (08.02.03 … 09.02.09, kućanstvo, vrt, namirnice). 180 od 1.580 „čestih“ stručno (11 %), nijedno ≥ 40 %;
  K6 pitanja 1: 41 · 2: 28 · 3: 1. Kod hrane je glavna os regionalno/kulturno (Obazda, Knauzen, Pinkel), a ne stručnost → K3, ne K6.
- 7. 12. (3. korak): **280 od 940** (09.02.10 … 10.02.11, jela, voće/povrće, pića, slatkiši, auto). 210 od 1.536 „čestih“ stručno (14 %); K6 pitanja 1: 40 · 2: 27 · 3: 3
  (Apfelsorte, Steinobst, Rebsorte). Marke i modeli → popis imena. (Ispravak: „abecedno odrezani“ popisi NISU odrezani – puni popis ima 64–76 odgovora; većina bez članka na Wikipediji (pv 1), pa su izjednačeni i poredani abecedno, a top 30 % pokazuje samo A–E.)
- 7. 12. (4. korak): **350 od 940** (10.02.12 … 11.03.03, auto-tehnika, elektro, uređaji, zdravlje, tijelo). 237 od 1.508 „čestih“ stručno (16 %);
  K6 pitanja 1: 38 · 2: 27 · 3: 5 (Fahrwerk, Abgasanlage, Getriebe, Elektrotechnik, Sicherungskasten). Dvije prave greške: 10.04.03 (propisana oprema), 11.01.09 (STIKO).
- Pravilo (Kresimir 7. 12.): odgovor vrijedi kako ga doživljava igrač u toj zemlji (Mini/Smart njemački, Gulasch njemačko jelo); označavati samo očite greške.
- 7. 12. (5. korak): **420 od 940** (11.03.04 … 12.03.01, medicina, kućni lijekovi, njega, odjeća). 178 od 1.559 „čestih“ stručno (11 %); K6 pitanja 1: 45 · 2: 23 · 3: 2
  (Stabilisierung nach Verletzung, Mücken/Zecken-Krankheiten).
- **Posjećenost 1 (nema podatka):** odgovori bez članka na Wikipediji imaju pv 1, izjednačeni su i poredani abecedno → „česti“ nisu mjereni.
  Od 5. koraka u stupcu primjera oznaka `[rep bez pv: N]` = koliko zadnjih „čestih“ stoji abecedno (≥ 6 označeno). Ranije: 8 popisa (09.03.09,
  09.06.07, 09.06.10, 10.01.02, 10.01.03, 10.04.04, 10.04.07, 11.01.07) – većina „čestih“ bez pv.
- 7. 12. (6. korak): **490 od 940** (12.03.02 … 20.02.12, obuća, tekstil, modni dodaci, divlje životinje, kućni ljubimci). 124 od 1.363 „čestih“
  stručno (9 %); K6 pitanja 1: 52 · 2: 17 · 3: 1 (Kragenform). Rep bez pv ≥ 6: 6 popisa (najduži 12.03.02 = 9).
- 7. 12. (7. korak): **560 od 940** (20.03.01 … 21.02.12, ptice, zoo, kukci, farma, drveće, cvijeće). 118 od 1.219 „čestih“ stručno (10 %);
  K6 pitanja 1: 51 · 2: 19 · 3: 0. Rep bez pv ≥ 6: samo 21.02.04 (7).
- 7. 12. (8. korak): **630 od 940** (21.02.13 … 22.03.01, gljive, sobne biljke, žitarice, bobice, kemija, svemir). 134 od 1.098 „čestih“ stručno (12 %); K6 pitanja 1: 45 · 2: 20 · 3: 5 – gljive otrovnice,
  Element nach Land, Asteroiden, Monde. Rep bez pv: 21.03.09 (sve rečenice, 13) i 21.06.06 (6).
- 7. 12. (9. korak): **700 od 940** (22.03.02 … 03.03.09, jedinice, fizika, izumi, vrijeme, matematika, autoceste, željeznica, registracije).
  215 od 1.330 „čestih“ stručno (16 %); K6 pitanja 1: 26 · 2: 32 · 3: 10 · 4: 2 (Rangierbahnhöfe, Altkennzeichen). Kratice registracija nemaju pv
  (03.03.02, 03.03.07, 03.03.08 – „česti“ abecedno) → K6 iz ručne procjene.
- 7. 12. (10. korak): **770 od 940** (03.03.10 … 15.03.10, zračne luke, javni prijevoz, more i luke, škola, pisaći pribor, igre). 142 od 1.486
  „čestih“ stručno (10 %); K6 pitanja 1: 45 · 2: 21 · 3: 3 · 4: 1 (Sportflugplätze). Rep bez pv: 03.06.06 cijeli popis (trajektne linije), 03.03.11, 03.05.04.
- 7. 12. (11. korak): **840 od 940** (15.04.01 … 16.04.05, igračke, škola, djetinjstvo, aplikacije, društvene mreže, igre, računala).
  83 od 1.564 „čestih“ stručno (5 %); K6 pitanja 1: 58 · 2: 12 · 3: 0. Djetinjstvo/kultura = K3 kulturno (Split, Raider, Glanzbilder), ne stručnost.
- 7. 12. (12. korak): 16.04.06 … 19.06.11 (računala, streaming, sigurnost, sport) + 4 preskočena popisa marki iz 06.
- **K6 pojmovi GOTOVO (7. 12. 2026): svih 940 pregledano** (`k6_pojmovi_rezultat.tsv`). Ukupno 2.650 od 18.998 „čestih“ odgovora razine 3–4 (14 %).
  K6 pitanja: **1 opće 551 · 2 jednostavno 319 · 3 stručno 64 · 4 specijalizirano 6**. 29 popisa s repom bez pv (od toga 7 gotovo cijelih:
  09.03.09, 21.03.09, 03.03.07, 03.06.06, 16.06.06, 16.06.10, 03.03.02). `k6_odluke.tsv`: 11 GREŠKA, 56 duplikata za spajanje, 44 za provjeru.
  Zaključci: najstručniji su tehnika (auto, elektro), zanimanja (puni nazivi), medicina, registracije i promet; hrana, djetinjstvo i regionalni
  pojmovi su K3 kulturno, ne K6. Popisi imena (marke, gradovi, osobe) → izračun poznatosti iz posjećenosti (još nije napravljen).
- **Sljedeće (razgovor):** popisi imena (poznatost iz pv), upis K1–K4 + K6 u bazu, ispravci iz `k6_odluke.tsv` (GREŠKA, duplikati).

- (stanje prije k_v3) Otvoreno: 38 duplikata (par „… u Njemačkoj“ + opća verzija s istim popisom) – brisati/spojiti; 3 „DOPUNITI“ (europsko pitanje, samo DACH
  popis); 895 `welt` prema pravilu nije pojedinačno pregledano (ključne riječi ih nisu označile).
- Raspodjela prvog prolaza: K1 welt 1.154 · land 233 · region 141 · kontinent 121 · laender 16 | K2 univerzalno 1.215 · lokalno 450 |
  K3 neutralno 1.333 · kulturno 299 · jezično 33 | K4 otvorena 1.581 · kratka 61 · potpuna 23.
