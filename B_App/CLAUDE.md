# Wie weit? – pravila projekta

Dnevna web-igra za DACH (Njemačka, Austrija, Švicarska) po uzoru na Dokle? (dokle.eu).
Svaki dan 8 kategorija; rjeđi točan odgovor daje brže vozilo i više kilometara na ruti.
Glavna domena: **wieweit.com** (.eu, .at i .ch preusmjeravaju na nju).

Cijeli koncept, odluke i otvorena pitanja: `../A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`.
Pročitaj ga prije većih odluka.

## Trenutna faza

**Prototip njemačke rute (DE).** Cilj: provjeriti s obitelji i prijateljima je li igra zabavna.
- Statična web-stranica, **bez backenda i bez baze**. Bodovi se računaju iz `seltenheit_start`.
- Supabase, prijava, lige i plaćanje dolaze tek kad prototip prođe test.
- Logiku bodovanja i provjere odgovora drži u jednom modulu bez ovisnosti o DOM-u,
  jer kasnije prelazi na server (Edge Functions).

## Struktura

```
B_App/
  CLAUDE.md
  content/
    kategorien/   jedna YAML datoteka po kategoriji, u mapi svog područja (geografie/, natur/ …)
    plan/de/      raspored: tag-XX.yaml = 3 von, 3 nach, 8 Hinfahrt + 8 Rückfahrt kategorija, pitanje s rute po polaznoj (generira `npm run plan`)
    routenfragen/ pitanja s rute po točki: <ZEMLJA>/<REGIJA_Ime>/<KRATICA_Ime>/<ŠIFRA>.yaml; šifre u codes.yaml (vidi README.md)
    routen/       orte*.yaml = točke (DE/AT/CH); netz_de.yaml = željezničke veze (generira tools/netz.py);
                  de_*.yaml = stare fiksne rute iz Koncepta 1 (samo referenca);
                  texte_de.yaml = tekst i lokalni pozdrav po gradu (vrijedi za sve rute)
  tools/          skripte za prikupljanje i provjeru sadržaja (Python, samo stdlib)
  web/            igra: Next.js, statični export; YAML → data/spiel.json pri dev/build (vidi web/README.md)
```

## Jezik

- Igra, sadržaj i ključevi u YAML-u: **njemački** (`frage`, `antworten`, `seltenheit_start`).
- Dokumentacija, komentari u kodu i komunikacija s Kresimirom: **hrvatski**.
- Nazivi u kodu (varijable, funkcije): engleski ili njemački, dosljedno unutar datoteke.

## Format kategorije

```yaml
id: kantone_ch
frage: "Nenne einen Schweizer Kanton"
grenzen: "Što vrijedi, što ne. Igrač ovo vidi."
bereich: geografie        # jedno od 8 područja (vidi niže)
basis: kantone            # izvor podataka; više kategorija (varijanti) može dijeliti isti
typ: geschlossen          # geschlossen = konačan popis | offen = otvorena kategorija
modus: hinfahrt           # hinfahrt (rijetko boduje) | rueckfahrt (često boduje); bez polja = hinfahrt
routen: [ch]              # na kojim rutama se može pojaviti
quelle: "wikidata:Q23058" # ili "llm", "manuell"
stand: "2026-11-16"
antworten:
  - id: zuerich           # slug: mala slova, ä→ae, razmaci → -
    name: "Zürich"        # prikazni oblik
    aliase: ["Kanton Zürich", "ZH", "Zurich"]
    wikidata: Q11943
    artikel: "Kanton Zürich"
    pageviews_365: 900000   # medijan mjeseca (36 mj.) × 12
    pv_score: 0.45          # rijetkost samo iz pregleda
    schaetzung: 0.05        # procjena: koliko se ljudi toga sjeti (null = nema)
    seltenheit_start: 0.17  # 0 = svi to kažu, 1 = nitko; računa skripta
    jackpot: true           # samo kod 2 ručno odabrana odgovora po kategoriji (🚀 Rakete)
```

**Jackpot (🚀 Rakete):** svaka kategorija ima točno 2 odgovora s `jackpot: true`. Točni, poznati,
ali neočekivani ili duhoviti (Quietscheente u kupaonici), ne opskurni. Vrijede više od Flugzeuga
(km i radar u `regeln.yaml`). Dugi rep popisa ne treba procjenu: bez `schaetzung` dobiva visoku rijetkost.

## Pravila igre

Sve brojke (vrijeme, pokušaji, vozila, km, cilj) su u `content/regeln.yaml`. Kod ih čita odande,
nikad ih ne upisuje ručno. Promjena pravila = promjena te datoteke.

## Dva načina: Hinfahrt i Rückfahrt

Svaki dan dva seta od 8 pitanja na istoj ruti: Hinfahrt (rijedak odgovor = više km) i Rückfahrt
(čest odgovor = više km, ruta unatrag). Setovi se ne preklapaju. Pitanja za Rückfahrt kreiraju se
posebno: najčešći odgovor ne smije biti očit (loše: "deutsche Großstadt" → svi Berlin; dobro:
"etwas im Kühlschrank"). Statistika odgovora odvojeno po načinu.

## Područja i raspored

8 stalnih područja (`bereich`), svaki dan po jedna kategorija iz svakog:
`geografie`, `natur`, `essen`, `sport`, `kultur`, `wissenschaft`, `alltag`, `offen`.
Ideje i varijante: `content/ideen.md`. Ista kategorija se ne ponavlja barem 90 dana;
dvije varijante istog `basis` ne idu u isti tjedan. Najviše jedna `offen` kategorija dnevno.

## Kategorije bez Wikidate (`quelle: "llm"`)

Kurirani i otvoreni popisi (vrste B i C iz `content/ideen.md`) nemaju preglede.
Format je isti, ali bez `wikidata`, `artikel`, `pageviews_365` i `pv_score`;
`seltenheit_start = schaetzung`. Procjena je složena po redoslijedu učestalosti
(najčešći odgovor prvi) i može se ručno ispraviti po odgovoru.
Otvorene kategorije imaju `typ: offen`: popis je samo početak, igrači ga dopunjuju.

## Provjera odgovora (normalizacija)

Prije usporedbe s `name` i `aliase`, i unos i popis prolaze kroz isto:
1. mala slova, rezanje razmaka
2. ä→ae, ö→oe, ü→ue, ß→ss; ostali naglasci bez dijakritika (é→e)
3. bez članova na početku (der, die, das, den)
4. crtice, interpunkcija i višestruki razmaci → jedan razmak (`+` i `#` ostaju: C, C++, C#)

Regionalni sinonimi (Tomate = Paradeiser, Fahrrad = Velo) idu u `aliase` istog odgovora.
Tipfeleri: tolerancija samo za duže riječi (npr. Levenshtein 1 od 6 znakova naviše), nikad za kratice.

## Prepoznavanje odgovora (lekcije iz Dokle?)

Ovo je najosjetljiviji dio igre; Dokle? je na tome radio najviše nakon lansiranja.
- Približno napisan duži odgovor (Levenshtein, samo od ~6 znakova) → pitaj „Meinst du X?".
  **Nein** / Esc šalje točno ono što je upisano.
- Unos od jedne riječi koji odgovara dijelu više naziva → ponudi najčešći (po `seltenheit_start`).
- Dvosmislen unos (isti alias kod više odgovora) → traži dopunu, ne „nicht gefunden".
- Odbijeni pokušaji prikazuju se odvojeno od priznatih, s razlogom (`grenzen`).
- `grenzen` uvijek vidljivo i istaknuto ispod pitanja.

## Bodovanje i ruta (lekcije iz Dokle?)

- Rijetkost iz odgovora igrača koristi se tek od minimalnog broja odgovora dana;
  do tada vrijedi `seltenheit_start`. Prvi igrači ne smiju pomicati vozila.
- Duljinu rute kalibrirati tako da 8 najrjeđih odgovora (najbrže vozilo) stigne do cilja.
- Nemoguće visok rezultat (iznad teorijskog maksimuma) = kazna, ne cilj.
- Naknadno priznat odgovor preračunava se svugdje (partija, lige), bez zastoja igre.
- Mobitel: pitanje, opis i polje vidljivi s otvorenom tipkovnicom; Pošalji radi na prvi dodir
  i ne zapinje kad mreža zakaže.
- Prijava mora raditi i u preglednicima unutar aplikacija (Instagram, TikTok, Messenger):
  igra se mora moći igrati bez prijave, a prijava bez skočnog prozora.

## Početna rijetkost

Dva ulaza, isti raspon (0,05–0,95, unutar kategorije):
- **`pv_score`**: pregledi članka na de.wikipedia, medijan mjeseca u zadnjih 36 mjeseci
  (otporno na skokove zbog vijesti), log-normalizirano. Bez članka = 0,95.
- **`schaetzung`**: procjena koliko se igrača sjeti tog odgovora (LLM ili čovjek).

`seltenheit_start = 0,7 × schaetzung + 0,3 × pv_score`; bez procjene vrijedi samo `pv_score`.

Zašto procjena dominira: pregledi mjere zanimanje, a ne prisjećanje. Iskrivljuju ih vijesti
(izbori, nesreće) i članci kod kojih grad i država dijele ime (Bremen, Salzburg, Genf).
Kod ponovnog pokretanja skripta preuzima postojeće `schaetzung` vrijednosti.
Kasnije: ovo je samo početak; s igračima rijetkost sve više određuju stvarni odgovori.

## Pravila

- **Ne kopirati Dokle:** ni izgled, ni fontove, ni tekstove, ni nazive vozila. Preuzimamo samo mehaniku.
- Sadržaj se mijenja u YAML datotekama, ne u kodu.
- Skripte nikad ne pregaze ručno uređenu kategoriju: ako datoteka postoji, pišu `<id>.neu.yaml`.
  Usporedi u VS Codeu, prenesi što želiš, pa `.neu.yaml` obriši.
- Wikidata je CC0; pregledi s Wikimedia API-ja šalju User-Agent `wieweit-dev/0.1 (https://wieweit.com)`.
- Nikakvi osobni podaci igrača u repozitoriju.
- Bez tuđih marki i logotipa u igri (vozila neutralna, npr. Schnellzug, ne ICE); marka samo kao označeni sponzor.
- SEO od prvog deploya: server-renderiran HTML, title/description/canonical, OpenGraph, schema.org JSON-LD,
  sitemap, robots, hreflang de-DE/de-AT/de-CH (detalji u sažetku, poglavlje 5).

## Naredbe

```bash
python tools/wikidata_kategorie.py --liste            # baze i njihove varijante
python tools/wikidata_kategorie.py elemente_gas       # jedna kategorija
python tools/wikidata_kategorie.py --basis laender    # sve varijante jedne baze
python tools/wikidata_kategorie.py --alle             # sve
```

Skripta radi po modelu **baza → varijante**: `BASEN` = jedan Wikidata upit
(npr. članice UN-a s kontinentom), `KATEGORIEN` = varijante kao Python filtri nad tom bazom.
Nova varijanta postojeće baze = samo novi zapis u `KATEGORIEN` s `filter` i `erwartet`.
`erwartet` je raspon za provjeru; izvan njega skripta upozori.
Pregledi se pamte u `tools/.cache/` (nije u gitu).
Na Windowsu umjesto `python` po potrebi `py`.
