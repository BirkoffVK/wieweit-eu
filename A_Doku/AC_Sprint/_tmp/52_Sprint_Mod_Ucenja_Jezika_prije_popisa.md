# 52 — Sprint: Mod za učenje jezika

> **Stanje:** nije započet. **SKICA** (razgovor Kresimir ↔ Claude, 1. 12. 2026). Prijedlog nije odluka — prije početka proći cijeli dokument s Kresimirom.
> Prethodna rasprava i analiza: memorija `project_lernmodus_koncept`. Nadovezuje se na višejezičnost (Sprint 44, 45-03) i matičnu bazu `content/duell-master`.

## 1. Cilj

Upakirati naš postojeći kviz-sadržaj kao **malu besplatnu podršku učenju novog jezika**. Konkretno i usko: **učimo ljude ČITATI i prepoznati kako se riječ PIŠE.** Nije tečaj jezika — za govor, slušanje i gramatiku postoje pravi tečajevi.

Dvostruka vrijednost:
1. **Podrška učenju** kao Abo-pogodnost (prodajni alat, ne konkurencija Duolingu).
2. **Laka pitanja** (glagoli, pridjevi, brojevi) kojih nemamo, a trebaju nam za ravnotežu težine i zadržavanje igrača u glavnoj igri.

**Pošteno obećanje:** „kroz igru naučiš i uvježbaš riječi i kako se pišu na novom jeziku" — ne „naučiš jezik". Bez preobećavanja.

## 2. Što mod JEST i što NIJE

**JEST (opseg ovog sprinta):**
- Zaseban mod, **poseban ulaz na naslovnici** (jasno odvojen od liga / vožnji / duela).
- **Samo uz Abo** (`recht('abo')`).
- **Napredak vezan uz račun** (razmaknuto ponavljanje — SRS).
- Uči se **bilo koja kombinacija jezika** koje imamo (materinji = sučelje, ciljni = sadržaj).
- **Samo ABCD (prepoznavanje)** — igrač bira, ne upisuje.

**NIJE (izričito izvan opsega — „faza 2" otpada):**
- Slobodan upis / produkcija (tipkanje odgovora) → time **otpada posao oko `erkennen` po jeziku**.
- Zvuk, slušanje, izgovor, govor.
- Gramatički tečaj (sprezanje, deklinacija kao predmet učenja).

## 3. Mehanika — tri tipa pitanja, isti ABCD engine

Sva tri koriste postojeću shemu duel-pitanja (`frage` / `richtig` / `falsch` [3]), dakle **bez novog mehanizma**:

1. **Vokabular** — definicija/opis → riječ; suprotnosti; brojevi. (Pokriva imenice, glagole, pridjeve, brojeve.)
   - *Primjer:* „Kako se zove radnja kad se krećeš kroz vodu?" → *schwimmen*.
2. **Cloze (popunjavanje praznine)** — rečenica s izostavljenom riječju + 4 izbora, 1 točan. „Samo drukčije formulirano ABCD."
   - Kontekst rečenice omogućuje i **zamjenice, prijedloge, članove, glagolske oblike**, bez da postaju gramatički tečaj.
   - *Primjer:* „Ich fahre ____ dem Bus zur Arbeit." → *mit* / an / zu / für.
3. **Pravopis** — 4 ponuđena zapisa iste riječi, samo 1 točan. Uči upravo „kako se piše".
   - *Primjer:* *Rhythmus* / Rythmus / Rhytmus / Ritmus.

**Uputa za pisanje (nije promjena koda):** 3 kriva izbora moraju biti **iste vrste riječi** (vokabular/cloze) odnosno uvjerljive pravopisne varijante (tip 3) — inače pitanje ne uči.

## 4. Sadržaj

### 4.1 Oznake pitanja (prijedlog)
- `geltung: allgemein | national | regional` — je li znanje univerzalno ili vezano uz zemlju.
- `lernbar: true` — ulazi u mod učenja.
- `wortart: nomen | verb | adjektiv | zahl | …` — za sastavljanje lekcija („danas: glagoli") i ravnotežu.
- `format: wort | luecke | schreibweise` — tip pitanja iz odjeljka 3.

### 4.2 Definicija `lernbar` (važno — nije samo „nije vlastita imenica")
Stavka je `lernbar` ako je:
1. **opća** (ne vlastita imenica, ne kratica/kod), **i**
2. **svakodnevna, česta, kratka** (ne stručna složenica tipa *Müllheizkraftwerksmitarbeiter*), **i**
3. **prevodiva 1:1** bez igre riječi.

### 4.3 Dva izvora sadržaja
- **Postojeći kviz** (`content/duell-master` → izdanja): označi `lernbar` na podskupu koji zadovoljava 4.2.
- **Novi laki sadržaj** (Kresimirova ideja): namjenski napisana laka pitanja za **glagole, pridjeve, brojeve** (+ cloze za funkcijske riječi). Konačna, kurirana zbirka reda **1.000–1.500 stavki** (brojevi 1–100, boje, dani/mjeseci, ~150 osnovnih glagola, ~150 parova suprotnosti, osnovne svakodnevne imenice).

### 4.4 Cijena sadržaja po jeziku
| Vrsta | Prevođenje | Trošak |
|---|---|---|
| Vokabular (brojevi, boje, suprotnosti, def→riječ) | **napiši jednom → prevedi na sve** | jeftino, maksimalno višejezično |
| Cloze/pravopis (ovisi o gramatici i zapisu jezika) | **piše se po jeziku** | skuplje, ali isti engine |

## 5. Analiza matične baze (nalaz, 1. 12. 2026)

`content/duell-master`: **81.839 odgovora, 60.053 jedinstvenih (73 %).**
- **~97 % odgovora su imenice** → podjela po vrsti riječi nije koristan filtar za *postojeći* sadržaj (zato novi sadržaj iz 4.3).
- Od jednorječnih imenica (76 % baze): **~65 % opća/naučiva**, **~27 % vlastita**, **~6 % kratice/kodovi**.
- Vlastite se koncentriraju u datotekama **01–04 (geografija)** + 13/14/16/23 (serije/glazba/marke/mitologija); naučive u 05/06/08/09/10/11/12/19/20/21.
- **Visoka jedinstvenost je LOŠA za učenje** — tečaj treba frekvencijsku jezgru čestih riječi, ne rep rijetkih složenica. Prvoklasni vokabular ≈ **30–40 % baze**.

## 6. Napredak (SRS)

- Model: razmaknuto ponavljanje — svaka stavka ima stanje po igraču (zadnje viđeno, interval, snaga); točno → dulji razmak, pogrešno → brzo natrag.
- **Poštuje pravilo „ništa teško često" (45-P2):** stanje je malo i piše se „samo dodaj"; može početi **lokalno u pregledniku** (kao `…:ergebnisse`), sinkronizacija na račun kao kasniji „samo dodaj". Nikad puni izračun ni čitanje povijesti na događaju.
- Ekran napretka (osobni, ne natjecateljski): savladane riječi (X / Y), dnevni niz, razina po ciljnom jeziku.

## 7. Što treba izgraditi (gruba podjela)

- [ ] **Sadržaj:** oznake `geltung`/`lernbar`/`wortart`/`format` u editoru i build-podatcima; podskup `lernbar`; nova laka zbirka (4.3).
- [ ] **Ulaz:** zaseban izbor na naslovnici; izbor ciljnog jezika; zaključavanje bez Aboa.
- [ ] **Petlja vježbe:** krug ABCD pitanja (tri tipa iz odjeljka 3), dvojezični prikaz (ciljni jezik + otkrivanje materinjeg kroz postojeći `Tipp` ⓘ).
- [ ] **Napredak:** SRS stanje + ekran napretka.
- [ ] **Prijevod `lernbar` podskupa** strože kvalitete (čist vokabular, poravnat par pitanje+odgovor).

Ponovno se koristi: prikaz duel-pitanja, i18n (`texte`), `ui_sprache ≠ spiel_sprache`, `Tipp`, zvuk.

## 8. Otvorena pitanja za Kresimira

1. **Pilot prije opsega:** prebrojati naučive riječi protiv javne frekvencijske liste njemačkih riječi (koliko jednorječnih opće-imeničkih odgovora upada u top ~5.000) → tvrd broj „koliko sadržaja imamo spremno". Radimo li ga prvo?
2. **Struktura lekcija:** po `wortart`, po temi (hrana, odjeća…), ili po težini? (Utječe na ekran napretka.)
3. **Laka pitanja u glavnoj igri:** smiju li nova laka pitanja (brojevi, suprotnosti) ulaziti u *dnevnu vožnju*, ili samo u mod učenja i casual duel-pakete? (Oprez: mogu pojeftiniti zastavni proizvod.)
4. **Koliko novog sadržaja za prvu verziju** (koji jezici prvi, koliko stavki) prije nego mod ima smisla pokazati.
5. **Redoslijed** u odnosu na druge sprintove (46 editor, 47 Weiche, 48 test, 51 lansiranje) — ovo je dodatna vrijednost, vjerojatno poslije lansiranja.

## 9. Pravila izvedbe

Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše; git i deploy samo Kresimir (Claude git samo čita); bez testiranja bez izričite dozvole; sadržaj u YAML/datotekama, tekst sučelja nikad u kodu (`web/texte/`); na kraju „Što je ugrađeno" i testna lista za Kresimira.
