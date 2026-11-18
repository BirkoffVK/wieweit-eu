# Wie weit? – pravila projekta

Dnevna web-igra za DACH (Njemačka, Austrija, Švicarska) po uzoru na Dokle? (dokle.eu).
Svaki dan 8 kategorija; rjeđi točan odgovor daje brže vozilo i više kilometara na ruti.
Glavna domena: **wieweit.com** (.eu, .at i .ch preusmjeravaju na nju).

Cijeli koncept, odluke i otvorena pitanja: `../A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`.
Pročitaj ga prije većih odluka.

## Trenutna faza

**Prototip njemačke rute (DE).** Cilj: provjeriti s obitelji i prijateljima je li igra zabavna.
- Statična web-stranica. **Dva načina** (prekidač u `web/.env.local`, vidi `supabase/README.md`): Supabase način (anonimna sesija,
  prepoznavanje i službena vožnja na serveru, `spiel.json` bez popisa odgovora) i lokalni prototip (`NEXT_PUBLIC_WIEWEIT_LOKAL=1`
  ili bez Supabase podataka: popisi u pregledniku, ništa se ne šalje). Veza sa serverom: `web/lib/server.ts`.
- **Sprint 02 (u tijeku, 17. 11.):** Supabase (Frankfurt) – anonimna prijava, jedna službena vožnja po danu,
  provjera odgovora na serveru. Baza, pravila i postavljanje: `supabase/README.md`. Klijent nikad ne piše rezultate,
  a tajni ključ (`sb_secret_…`) je samo u `web/.env.local` (nikad `NEXT_PUBLIC_`, nikad u git).
- **Fahrgast (02e, 18. 11.):** javno ime Spitzname ili `Fahrgast-` + 8 znamenki (skriveni UUID nikad se ne prikazuje,
  pravo ime ne pitamo nikad); Heimat „Zuhause“ / Heimatbahnhof / Ort (bez PLZ-a u bazi). Vidi `supabase/README.md`.
- Lige i plaćanje (Paddle) kasnije.
- **Logika igre bez DOM-a je zajednička s serverom:** `web/lib/erkennen.ts`, `felder.ts`, `netz.ts`, `fahrt.ts`, `typen.ts`
  kopiraju se u `supabase/functions/_shared/lib/` (`npm run supabase:sync`). Nakon promjene u tim datotekama ili u
  pravilima/mreži: `npm run data` → `npm run supabase:sync` → deploy funkcije (vidi `supabase/README.md`).
  U `lib/` samo relativni importi (bez `@/`). Tijek vožnje (pitanja, Endstation, Rückfahrt, čekanje) je u `lib/fahrt.ts`.
- Logiku bodovanja i provjere odgovora drži u jednom modulu bez ovisnosti o DOM-u,
  jer kasnije prelazi na server (Edge Functions).

## Struktura

```
B_App/
  CLAUDE.md
  content/
    kategorien/   jedna YAML datoteka po kategoriji, u mapi svog područja (geografie/, natur/ …)
    plan/de/      raspored: tag-XX.yaml (format 2) = **Tagesdreieck**: 3 stanice A, B, C (međusobno barem 450 km zračno); igrač bira polazište i jedno od preostala dva odredišta (6 smjerova, 3 para); za svaki par krivudava trasa 700–1000 km (usputni gradovi, bez ponavljanja stanica, okret najviše 120°, zaobilazak po mogućnosti ≤ 1,45×), obrnuti smjer = ista trasa unatrag; 8 Hinfahrt + 8 Rückfahrt kategorija (generira `npm run plan`, provjera `web/scripts/dreieck.mjs`); lokalna pitanja (2 po igri) bira igra po trasi – bilo koje mjesto na trasi
    routenfragen/ pitanja s rute po točki: <ZEMLJA>/<REGIJA_Ime>/<KRATICA_Ime>/<ŠIFRA>.yaml; šifre u codes.yaml (vidi README.md)
    routen/       orte*.yaml = točke (DE/AT/CH); netz_de.yaml = željezničke veze (generira tools/netz.py);
                  de_*.yaml = stare fiksne rute iz Koncepta 1 (samo referenca);
                  texte_de.yaml = tekst i lokalni pozdrav po gradu (vrijedi za sve rute)
  supabase/       baza: migrations/ (SQL), functions/ (Edge Functions) – vidi supabase/README.md
  admin/          zasebna admin stranica (moderacija odgovora, Sprint 03c): statična, bez builda, admin.wieweit.com – vidi admin/README.md
  tools/          skripte za prikupljanje i provjeru sadržaja (Python, samo stdlib)
                  orte_plz.py: popis mjesta s PLZ-om (GeoNames DE/AT/CH, `tools/.cache/geonames/`) za Fahrgast → Ort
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
schwierigkeit: mittel     # leicht | mittel | schwer – po vožnji 4 lakih, 2 srednja, 1 teško + 1 lokalno (plan.mjs)
basis: kantone            # izvor podataka; više kategorija (varijanti) može dijeliti isti
typ: geschlossen          # geschlossen = konačan popis | offen = otvorena kategorija
komplett: true            # popis je potpun (zatvoren skup, npr. 16 Landeshauptstädte) – npm run pruefen ne traži minimum
kurzliste: true           # samo kratki zatvoreni popisi (planeti, horoskop …): barem jedan dnevno – tu igrači upisuju smiješne krive odgovore
modus: hinfahrt           # hinfahrt | rueckfahrt (u kojem setu se pojavljuje; bodovanje je isto); bez polja = hinfahrt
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

**Tagesdreieck (Sprint 01, 17. 11. 2026; koncept: `A_Doku/AC_Sprint/`):** svaki dan točno 3 istaknute stanice;
igrač bira jednu kao polazište (Von) i jednu od preostale dvije kao odredište (Nach). Opisuju se samo te tri stanice;
stanice kroz koje vlak prolazi su statistički događaji (prolaz), ne dnevni izbori. Stari plan sa 6 stanica ne prolazi build.

Svaki dan dva seta od 8 pitanja: Hinfahrt (Von → Nach) i Rückfahrt (od Endstation natrag do Von).
**Od 17. 11. 2026 oba načina imaju istu logiku:** rjeđi odgovor vozi dalje (Rakete, radar isto).
Rückfahrt vozi **drugim putem** kroz mrežu koliko god je moguće (veze i polja iz Hinfahrta jako
penalizirani u traženju puta), da osvaja nova polja. Setovi se ne preklapaju. Statistika odgovora odvojeno po načinu.

## Polja i bodovanje površinom

Karta je podijeljena na **polja** (Voronoi oko svih 81 točaka mreže, odrezano granicom Njemačke; izgled tarifnih zona).
Polja i površine (km²) računa `web/scripts/felder.mjs` pri buildu; bodovanje je u `web/lib/felder.ts` (bez DOM-a).
- Vozila i dalje određuju koliko km vlak ide po pruzi; **boduje se površina polja** u koja vlak uđe.
- Polje se računa **čim vlak uđe u njega**; polazno polje se računa odmah pri polasku.
- **Endstation = polje u kojem je vlak stao.** Rückfahrt u Von-polje = Streckenmeister; **Von-polje se tada računa još jednom** (bonus, rijetko).
- Ocjena = **% od mogućeg** na izabranoj trasi (Hin: sva polja puta uključivo polazno; Rück: nova polja povratnog puta). Prikazuju se km² i %.
- Nakon Hinfahrta igrač vidi pitanja i sve odgovore; **Rückfahrt se otključava `rueckfahrt_sperre_h` (4) sata nakon kraja Hinfahrta, tko završi Hin poslije 19:30 čeka samo `rueckfahrt_sperre_spaet_h` (1 h); pokrenuti se može samo do `rueckfahrt_spaetestens` (23:30) istog dana**. Dani su apsolutni (Tag 1 = 16. 11. 2026) i ne ponavljaju se.
- Testmodus (`TESTMODUS` u `Spiel.tsx`, prije puštanja online isključiti): kao odgovor broj = km vozila (15 … 175), 0 = ništa.
- Rezultat dana sprema se u pregledniku (`wieweit:de:ergebnisse`: dnevni %, km², osvojena polja); stanje partije `wieweit:de:v3:tag:N` (v3 = Tagesdreieck). Kasnije službena vožnja na serveru (Sprint 02).

## Područja i raspored

8 stalnih područja (`bereich`), svaki dan po jedna kategorija iz svakog:
`geografie`, `natur`, `essen`, `sport`, `kultur`, `wissenschaft`, `alltag`, `offen`.
Ideje i varijante: `content/ideen.md`.
**Ponavljanje (odluka 17. 11. 2026):** kategorija se vraća nasumično nakon 30–60 dana (prosjek ~45), nikad dvaput u istom danu;
isti `basis` ne isti dan. Svaki dan barem jedna `kurzliste` (plan ih štedi: jedna dnevno ako ima drugih). `npm run plan -- --ueberschreiben`
slaže dane redom dok sadržaj dopušta (najviše 40) i ispiše što nedostaje. Za početak treba rezerva za ~40 dana
(≈ 450–500 kategorija: ~270 lakih, ~135 srednjih, ~65 teških).
**Popis odgovora u YAML-u je stalan;** odgovori igrača spremaju se posebno, po pojavljivanju kategorije –
kad se kategorija vrati, njihov popis kreće od nule (rijetkost dok nema igrača = `seltenheit_start`).
**Stil pitanja:** svatko zna barem 3–5 odgovora; popis što duži (30+, bolje 50+); odgovori kratki;
jasne granice; svakodnevna formulacija bez stručnih izraza. Teško = traži znanje, ne stručne pojmove.
Otvorene kategorije (`typ: offen`) najmanje 100 odgovora, zatvorene 30+, pitanja s rute 20+ (osim `kurzliste`/`komplett`).
Nakon svake promjene sadržaja: `npm run pruefen` (0 grešaka).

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

**Prepoznavanje pogrešaka (odluka 17. 11. 2026, kod: `web/lib/erkennen.ts`).** Njemački je težak za pisati,
pa igra oprašta pogreške. Male pogreške se **prihvaćaju odmah, bez pitanja** (igrač vidi „✓ Gezählt als X –
du hast „Y“ geschrieben“), ako vode na točno jedan odgovor:
- umlaut i ß u svakom zapisu: ä = ae = a, ö = oe = o, ü = ue = u, ß = ss = s; razmaci/crtice u složenicama
- isti „kostur“: udvojena slova, ck/k, tz/z, dt/t, th/t, ph/f, ie/i, y/i, c/k, v/f, rastezni h,
  jednina/množina i padežni nastavci (-e, -en, -n, -er, -s, -es)
- tipfeler: 1 slovo od 5 slova, 2 od 9 slova (zamjena susjednih slova = 1)
„Meinst du X?“ samo kad igra nije sigurna: unos blizu više odgovora, jedno slovo previše (od 7 slova),
isti zvuk (Kölner Phonetik), dio višedijelnog naziva. **Kratke riječi (do 4 slova) samo točno**, uz varijante umlauta.
Točan zapis uvijek pobjeđuje; ispravak nikad ne smije jedan točan odgovor pretvoriti u drugi.
Aliasi su i dalje potrebni za ono što algoritam ne može (sinonimi, strani oblici, bitno drukčiji zapisi: Portmonee).

## Prepoznavanje odgovora (lekcije iz Dokle?)

Ovo je najosjetljiviji dio igre; Dokle? je na tome radio najviše nakon lansiranja.
- Male pogreške se priznaju odmah (vidi „Prepoznavanje pogrešaka“); veće ili dvosmislene → „Meinst du X?".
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
