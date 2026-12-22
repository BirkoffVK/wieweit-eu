# Sprint 99 – Skretnica: koja pitanja i koji distraktori idu u Skretnicu

Složeno 17. 12. 2026 (Kresimir: „skretnice su doslovno izlistana pitanja za duel i distraktori su malo pre očiti“).
Status: **99-01 i 99-02 izvedeni 17. 12.; 99-03 (Haiku Batch, ≈ 0,6 $) čeka „da“.** P1–P3 po prijedlogu (Kresimir: „Da, kreni“).

## Problem

Skretnica (Sprint 85) uzima svako aktivno duel pitanje (osim `nicht_dazu` i poziva na ponuđene odgovore) i uz njega pokazuje
**jedan** odgovor: pola puta točan, inače nasumično jedan od 3 netočna (`weiche_niz_bauen`). U klasičnom duelu očit distraktor
ne smeta jer ga drže druga tri odgovora; u Skretnici je očit distraktor sam na ekranu i tvrdnja je odmah „netočno“.

Uzorak de-DE (17. 12., 24 nasumična pitanja ed_02 + ed_03) – tri vrste kvara:

| Vrsta | Primjer | Posljedica |
|---|---|---|
| **Pitanje odaje odgovor** | „Welche Flüssigkeit wird ins Auge getropft …?“ → *Augentropfen*; „drahtloses Audiozubehör … auf dem Kopf“ → *Bluetooth-Kopfhörer* | i točna tvrdnja je trivijalna – pitanje ne ide u Skretnicu |
| **Distraktor apsurdan** | Waschpulver: *Zucker*, *Mehl*; Augentropfen: *Wimperntusche*, *Haaröl*; *Faxgerät*, *Kabelgebundenes Mikrofon* | taj distraktor ne ide u Skretnicu (u klasičnom duelu ostaje) |
| Dobro | Napoleon 1814: *Korsika / Elba / Sardinien*; Picasso: *Málaga / Sevilla*; Gutenberg: *Mainz / Leipzig* | sve tri netočne tvrdnje uvjerljive |

U uzorku od 24 pitanja: ≈ 4 odaju odgovor, ≈ 12 od 72 distraktora preočito (mali uzorak – prava slika tek iz 99-02/99-03).

## Indikatori (prijedlog)

1. **`duell_optionen.weiche boolean`** – distraktor ide u Skretnicu (`true`), ne ide (`false`), nije ocijenjen (`null`).
   Točan odgovor ne nosi oznaku (uvijek smije).
2. **`weiche_fragen.grund`** dobiva nove razloge (polje već postoji, `null` = ide u Skretnicu):
   - `odaje` – pitanje odaje odgovor (riječ / korijen odgovora u pitanju, definicija koja je sam odgovor);
   - `bez_distraktora` – nijedan distraktor nije uvjerljiv.
3. **Generator** (`weiche_niz_bauen`): netočna tvrdnja samo iz distraktora s `weiche = true`; ako pitanje nema takav, uzima se točna tvrdnja.
   Dok ocjena nije upisana (`null`) ponašanje ostaje kao danas – ništa se ne lomi usred rada.
4. Admin › Izdanja › Weiche (i čarobnjak Duel i Skretnica): po jeziku broj pitanja / izostavljeno po razlogu / distraktora u Skretnici.

## Ocjena jednom na izvoru, prijenos na sve jezike

Pitanja su 1:1 po broju (`<PREFIKS>-<kod>-<NNN>`, opcije `…-<nr>`):

| Izdanje | Izvor (ocjenjuje se) | Prenosi se na |
|---|---|---|
| ed_03 | en-GB (`GB3-…`) – ≈ 7.000 pitanja | sve 42 skupine po sufiksu i broju opcije (isti redoslijed) |
| ed_02 | en-GB (`GB-…`) ≈ 13.500 | 27+ jezika prevedenih iz en-GB (isti redoslijed) |
| ed_02 | de-DE (`DE-…`) ≈ 12.700 | de-AT, de-CH, fr/it (CH) – **redoslijed opcija izmiješan** (AT ≠ DE) → spoj po tekstu opcije unutar istog jezika, inače po prijevodu |
| ed_02 | hr-HR (`HR-…`) ≈ 11.800 | sr-RS, bs-BA |

Ukupno ≈ **45.000 izvornih pitanja** (≈ 135.000 distraktora) umjesto 766.000 po jezicima. Točna pripadnost obitelji
provjerava se u 99-01 (kod kataloga `01.01.10` / `.11` / `.13` i prefiks).

## Koraci

| # | Što | Tko / trošak | Uvjet |
|---|---|---|---|
| 99-01 | **Baza:** stupac `duell_optionen.weiche`, novi razlozi u `weiche_fragen`, karta obitelji (izvor → skupine), funkcija prijenosa po izvoru i izdanju (u obrocima, po pravilima Sprinta 98) | Claude, SQL | „da“ |
| 99-02 | **Heuristika bez API-ja** (skripta, svi izvori): odgovor ili njegov korijen u tekstu pitanja → kandidat `odaje`; ide u Haiku ocjenu kao nagovještaj, ne odlučuje sam | Claude, 0 $ | uz 99-01 |
| 99-03 | **Haiku Batch ocjena** izvora: po pitanju `odaje` da/ne i po distraktoru uvjerljiv da/ne (kratak JSON, paket od ~50 pitanja); pilot ed_03 en-GB pa ostalo | Haiku Batch, **procjena prije pokretanja** (red veličine nekoliko $, ocjena je kraći izlaz od prijevoda) | procjena + „da“ |
| 99-04 | **Claudeov pregled** rezultata (uzorak po izvoru, sumnjivi slučajevi), upis u bazu, prijenos na sve jezike, osvježenje `weiche_fragen` jezik po jezik | Claude | nakon 99-03 |
| 99-05 | **Generator + admin:** `weiche_niz_bauen` po oznaci; brojke u adminu (Izdanja › Weiche, čarobnjak Duel i Skretnica) | Claude, SQL + admin kod | deploy admina (Kresimir) |
| 99-06 | **ed_04 duel:** pravilo u `tools/izdanje/upute/pisanje.md` i u 97-10/97-11: pisac duel pitanja odmah daje `weiche` po distraktoru i ne smije pitati riječima odgovora; barem 2 od 3 distraktora iste vrste i uvjerljiva i sama za sebe | Claude, dokumenti | uz 99-01 |

## Izvedeno

### 99-01 baza (17. 12. 2026, `migrations/20261217600000_99_01_weiche_oznake.sql`, izvedeno)
- `duell_fragen.weiche_grund` (null = neocijenjeno | ok | odaje | bez_distraktora) – ocjena stoji na pitanju jer `weiche_fragen_auffrischen`
  pri svakom osvježenju iznova računa `grund`; osvježenje je sada prenosi (`odaje`, `bez_distraktora` → izostavljeno).
- `duell_optionen.weiche` (null | true | false); `weiche_fragen.grund` dopušta nove razloge.
- `weiche_prijenos` (obitelji, provjereno po šiframa i položaju točnog odgovora 17. 12.):
  ed_02 GB → 30 jezika (`nr`), DE → AT, CH (`tekst`), CH → FR, IT (`nr`), HR → MK, SI, XK (`nr`), HR → RS, BA (`tekst`);
  ed_03 GB3 → svih 41 (`nr`), pa DE3 → AT3, CH3 i HR3 → RS3, BA3 (`tekst`) za ono što ostane.
  Lokalizirana pitanja (npr. es3 *Emil of Lönneberga* → *Dr. Jekyll*) se ne pogađaju i ostaju null = kao dosad.
- `weiche_prenesi(izdanje, cilj_zg, pregazi)` – po paru izvor → cilj, samo preko indeksa (`lateral` po primarnom ključu, tekstovi po
  (code, sprache), `enable_seqscan = off`, `pg_advisory_xact_lock`). Proba u poništenoj transakciji: 50 pitanja GB3 → DE3 31, AT3 28 u 0,15 s;
  DE → AT po tekstu ispravno uz izmiješan redoslijed. Prva verzija (hash join + spoj po tekstu bez indeksa) trajala je 25 s – prepisano.
- Generator (`weiche_niz_bauen`) još nije mijenjan → 99-05.

### 99-02 heuristika (17. 12. 2026, `B_App/_tmp/skretnica/`)
- `izvoz.mjs` → `izvor/<IZVOR>.json` (po izvoru, izdanju i temi; samo pitanja koja su danas u Skretnici):
  GB3 6.191, GB 11.360, DE 11.321, HR 9.942 = **38.814 pitanja**.
- `odaje.mjs` → `izvor/<IZVOR>.odaje.json`: korijen riječi pitanja u točnom odgovoru, a ni u jednom distraktoru.
  Pogodaka: GB3 693 (11,2 %), GB 1.324 (11,7 %), DE 1.134 (10,0 %), HR 1.111 (11,2 %). Uzorak 42: velika većina stvarno odaje
  (*Buda / Pest → Budapest*, *zwei Rädern mit Motor → Motorradreise*, *udara nogom → Nogometna lopta*), ima lažnih (*glavni grad Srbije → Beograd*)
  → ide Haikuu kao nagovještaj, ne odlučuje sama.
- Usput: es3 ima tekst opcije koji počinje zvjezdicom (`*AIM`, `*Tresillo`) – greška podataka, provjeriti zasebno.

### Procjena 99-03 (Haiku 5.5 Batch: 0,05 $ / 0,25 $ po M tokena, cjenik 17. 12.)
5,4 M znakova pitanja i opcija ≈ 1,7 M tokena + upute ≈ 0,6 M → ulaz ≈ 2,3 M (≈ 0,12 $); izlaz ≈ 20 tokena po pitanju + razmišljanje ≈ 1,8 M (≈ 0,45 $).
**Ukupno ≈ 0,6 $** (pilot GB3 ≈ 0,10 $).

## Otvorena pitanja za Kresimira

| # | Pitanje | Prijedlog |
|---|---|---|
| P1 | Pitanje s 0 uvjerljivih distraktora | ide u Skretnicu samo kao točna tvrdnja (`bez_distraktora` = izostavi samo netočnu stranu) ili potpuno van – prijedlog: **potpuno van** (inače igrač nauči „ovo pitanje je uvijek točno“) |
| P2 | Pitanja koja odaju odgovor u **klasičnom** duelu | oznaka vrijedi i za klasični duel (izbaciti iz oba) – prijedlog: **samo Skretnica sada**, klasični duel posebna odluka |
| P3 | Ocjenu radi | Haiku Batch (99-03) + Claudeov pregled; Sonnet samo ako pilot pokaže da Haiku ne razlikuje „uvjerljivo“ od „apsurdno“ |

### 99-04 i 99-05 (22. 12. 2026.) – SQL spreman, čeka izvođenje

- 99-04: ocijenjeno 38.753 od 38.814 starih izvornih pitanja (ed_02, ed_03); ocjena se prenosi na prijevode. 133 datoteke `20261222110100_99_04_*`.
- 99-05: `weiche_niz_bauen` ne uzima distraktor označen `weiche = false`. Datoteka `20261222110000_99_05_*`.
- Izvođenje: `izvedi_sql.ps1 -Uzorak "20261222*_99_0*.sql"` (99_05 ide prva).

### 99-06 (22. 12. 2026.) – ispravak prijenosa u ed_03, SQL čeka izvođenje

- 99-04 i 99-05 izvedeni (134 datoteke). Provjera je pokazala: u ed_03 redni broj u šifri prijevoda **nije isti** kao u GB3 (ispala pitanja su pomaknula brojeve), pa je `weiche_prenesi` dio oznaka prenio s krivog pitanja (npr. de-DE 350 od 4.255, mk-MK 580 od 2.654), a oko 110.000 pitanja ostavio bez oznake.
- Ispravak: veza po `pruefung.izvor_gb` = `pruefung.izvor_odgovor` (GB3). `_tmp/skretnica/ispravak_ed03.py` → 82 datoteke `20261222120000_99_06_*`. 34 izvorna odgovora koja se ponavljaju ostaju neocijenjena.
- **`weiche_prenesi` za ed_03 više ne pokretati.** ed_02 je u redu; ondje je oko 57.000 pitanja u igri bez oznake, većinom jer ni izvor nije ocijenjen (`verweis`).
- 99-06 izveden 22. 12.; provjera svih 41 jezika: 0 krivih oznaka od 267.324. Bez oznake ostaje 32.211 (oko 780 po jeziku), jer ni izvor GB3 nije ocijenjen.
