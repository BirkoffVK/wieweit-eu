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
    kategorien/   jedna YAML datoteka po kategoriji (izvor istine za sadržaj)
    plan/de/      raspored: koji dan, kojih 8 kategorija
    routen/       trasa po ruti: gradovi, km, koordinate, šaljivi tekstovi
  tools/          skripte za prikupljanje i provjeru sadržaja (Python, samo stdlib)
  web/            igra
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
typ: geschlossen          # geschlossen = konačan popis | offen = otvorena kategorija
routen: [ch]              # na kojim rutama se može pojaviti
quelle: "wikidata:Q23058" # ili "llm", "manuell"
stand: "2026-11-16"
antworten:
  - id: zuerich           # slug: mala slova, ä→ae, razmaci → -
    name: "Zürich"        # prikazni oblik
    aliase: ["Kanton Zürich", "ZH", "Zurich"]
    wikidata: Q11943
    artikel: "Kanton Zürich"
    pageviews_365: 900000
    seltenheit_start: 0.05  # 0 = svi to kažu, 1 = nitko
```

## Provjera odgovora (normalizacija)

Prije usporedbe s `name` i `aliase`, i unos i popis prolaze kroz isto:
1. mala slova, rezanje razmaka
2. ä→ae, ö→oe, ü→ue, ß→ss; ostali naglasci bez dijakritika (é→e)
3. bez članova na početku (der, die, das, den)
4. crtice i višestruki razmaci → jedan razmak

Regionalni sinonimi (Tomate = Paradeiser, Fahrrad = Velo) idu u `aliase` istog odgovora.
Tipfeleri: tolerancija samo za duže riječi (npr. Levenshtein 1 od 6 znakova naviše), nikad za kratice.

## Početna rijetkost

`tools/wikidata_kategorie.py`: pregledi članka na de.wikipedia u zadnjih 12 mjeseci,
log-normalizirano unutar kategorije na raspon 0,05–0,95. Bez članka = 0,95.
Kasnije: kombinacija s LLM procjenom (25–75 %), ostatak iz odgovora igrača.

## Pravila

- **Ne kopirati Dokle:** ni izgled, ni fontove, ni tekstove, ni nazive vozila. Preuzimamo samo mehaniku.
- Sadržaj se mijenja u YAML datotekama, ne u kodu.
- Skripte nikad ne pregaze ručno uređenu kategoriju: ako datoteka postoji, pišu `<id>.neu.yaml`.
- Wikidata je CC0; pregledi s Wikimedia API-ja šalju User-Agent `wieweit-dev/0.1 (https://wieweit.com)`.
- Nikakvi osobni podaci igrača u repozitoriju.

## Naredbe

```bash
python tools/wikidata_kategorie.py --liste            # definirane kategorije
python tools/wikidata_kategorie.py bundeslaender_de   # jedna kategorija
python tools/wikidata_kategorie.py --alle             # sve
```
Na Windowsu umjesto `python` po potrebi `py`.
