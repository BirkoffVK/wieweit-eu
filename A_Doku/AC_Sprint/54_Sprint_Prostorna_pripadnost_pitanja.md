# 54 — Sprint: Prostorna pripadnost pitanja (Katalog)

> **Stanje:** 54-01 u tijeku (1. 12. 2026). Dogovor Kresimir ↔ Claude, 1. 12. 2026.
> Odnosi se na Katalog vožnji `B_App/content/katalog/e01` (njemački master, 1.642 pitanja nakon Sprinta 53).
> Svrha: imamo 49 jezika na tri kontinenta – za svako pitanje znati **gdje vrijedi**, da se zna što se prevodi za koju zemlju i ligu.

## 1. Razine (dogovoreno)

| Razina | Oznaka | Primjer |
| --- | --- | --- |
| Svijet (opće znanje) | `welt` | Nenne ein Haustier · Nenne einen Planeten |
| Kontinent | `kontinent:EU` · `kontinent:NA` · `kontinent:SA` · `kontinent:OZ` | europäische Hauptstadt |
| Regija (kulturna skupina zemalja) | `region:<ime>` (jedna ili više) | Bundesland oder Kanton (DACH) |
| Zemlja | `land:<ISO>` | Bundeskanzler · SOKO-Stadt (DE) |

- **Kontinenti:** EU = Europa (s Turskom) · **NA** = US, CA, MX · **SA** = AR, BR, CL, CO, PE, VE · OZ = AU.
  Amerika su **dva kontinenta** (odluka Kresimira: vrlo različite kulture s našeg gledišta).
- **Jezik nije kultura** – zato treća razina nije „jezični prostor“ (španjolski: Španjolska + Latinska Amerika; engleski: US, GB, IE, CA, AU),
  nego **regija = izričit popis zemalja**:

| Regija | Zemlje |
| --- | --- |
| `DACH` | DE, AT, CH |
| `BENELUX` | NL, BE, LU |
| `NORDEN` | DK, NO, SE, FI, IS |
| `BRIT` (Britansko otočje) | GB, IE |
| `IBERIA` | ES, PT |
| `BALTIKUM` | EE, LV, LT |
| `BALKAN` (bivša Jugoslavija / Zapadni Balkan) | HR, BA, RS, ME, SI, MK, AL, XK |
| `NORDAMERIKA` | US, CA |
| `LATAM` (Latinska Amerika) | MX, AR, CL, CO, PE, VE, BR |

- Kad nijedna regija ne odgovara: izričit popis zemalja (`laender: [DE, AT]`).
- Svaka razina se svodi na popis zemalja – pitanje ide u ligu zemlje ako je zemlja na popisu.

## 2. Druga oznaka – odgovori

- `antworten_art: universal` – odgovori su isti svugdje i **prevode se** (planeti, kemijski elementi, Hauptstädte Europas).
- `antworten_art: lokal` – pitanje se može prevesti, ali **svaka zemlja slaže svoj popis** (Weihnachtsessen, Fernsehsender, Supermarkt).
- `vorlage` (njemački, samo za regiju/zemlju): predložak za lokalni ekvivalent drugdje („Verwaltungseinheit des eigenen Landes“:
  Bundesland → région, županija …); prazno ako ekvivalent nema smisla.
- Ako regionalno/zemaljsko pitanje ima smislenu opću sestru, **dodaje se novo pitanje** (kao u Sprintu 53: sljedeća slobodna šifra,
  stari odgovori + dopuna), npr. „Nenne einen deutschen Bundeskanzler“ → „Nenne einen Regierungschef“.

## 2a. Pripadnost odgovora i rijetkost po zemlji (pravilo, odluka Kresimira 1. 12. 2026)

I „univerzalno“ pitanje nema svugdje isti popis odgovora: „Nenne einen Vogel“ – jezgra (Adler, Taube, Spatz) svugdje,
u Australiji i Kookaburra/Emu; „Nenne einen Fluss“ – Dunav i Nil svi, Hrvat i Savu/Dravu, Brazilac Paranu. Zato:

- **`universal` znači „jezgra odgovora je zajednička i prevodi se“**, ne „popis je svugdje isti“.
- **Pripadnost ima i odgovor, ne samo pitanje:**
  - **jezgra** – odgovor bez posebne oznake vrijedi svugdje gdje vrijedi pitanje; prevodi se po **šifri odgovora**;
  - **dodatak** – odgovor s oznakom regije/zemlje (`region:LATAM`, `land:HR` …) vrijedi samo tamo.
- **Popis za zemlju = jezgra + dodaci koji vrijede za tu zemlju** (minus jezgreni odgovori koje tamo nitko ne zna).
- **Rijetkost se računa po zemlji/jeziku** – iz Wikipedije tog jezika, kasnije iz odgovora igrača te zemlje.
- Njemački master danas = jezgra + DACH dodaci (npr. u „Fluss“ Isar, Lech, Altmühl su DACH dodaci, ne jezgra).
- **Kada:** ne sada za svih ~122.000 odgovora, nego **pri prijevodu po zemlji**: agent prevede jezgru, označi odgovore koji tamo ne vrijede
  (Altmühl u HR), dopiše lokalne dodatke (Sava, Drava, Krka). Isti postupak kao nadopuna u Sprintu 53, samo po zemlji.
- **Zapis:** datoteka po šifri (šifra odgovora → zemlja → prijevod / ne vrijedi / dodatak) – nacrt tablice za bazu
  (vidi „Nakon sprinta – katalog u bazu“ u Sprintu 53).

## 3. Podsprintovi

### 54-01 — Klasifikacija (u tijeku)
- Ulaz po grupi: `B_App/_tmp/sprint54/GG.txt` (izvoz `ergaenzen.mjs export`).
- Agenti (Opus, srednji napor) pišu `GG.tsv`: `KL <TAB> šifra <TAB> geltung <TAB> universal|lokal <TAB> vorlage` (+ po potrebi `NEU`/`SIRE` kao u 53).
- Upis: `node scripts/klassifizieren.mjs --datei ../_tmp/sprint54/GG.tsv` (u `B_App/editor/`) → polja `geltung`, `antworten_art`, `vorlage`
  u YAML pitanja; `NEU`/`SIRE` preko `ergaenzen.mjs pruefung`.
- **Izmjena (Kresimir, 1. 12.): klasifikacija se NE upisuje u YAML pitanja**, nego u zasebnu datoteku po šifri
  **`B_App/content/katalog/e01/klassifizierung.tsv`** (`code, geltung, antworten_art, vorlage`) – nema sudara s `npm run pageviews`, a isti obrazac
  vrijedi za buduće nalaze (prijevodi, druge klasifikacije): jedna datoteka po šifri, spajanje kasnije / u bazu. `klassifizieren.mjs` (upis u YAML) ostaje za poslije.
- **IZRAĐENO 1. 12.:** svih **1.642** pitanja, 0 grešaka: **welt 1.137** · kontinent 115 (EU 115, NA 12, SA 8, OZ 1) · region 141 (DACH 141,
  BENELUX 2, BALKAN 1) · **land 233** (DE 232, AT 1) · laender 16 (npr. Mosel DE,FR,LU; Nordsee; Alpental). Odgovori: **universal 1.192 · lokal 450**.
  Katalog je njemački master pa je većina regionalnog/zemaljskog DE/DACH.
- **23 prijedloga NEU** (opće sestre, 461 SIRE odgovora), npr. „Stadt mit einer Straßenbahn“, „Insel in Europa“, „Baumarktkette“,
  „militärischer Dienstgrad“, „Nationalgericht eines europäischen Landes“ – **upis tek kad `npm run pageviews` završi** (nova YAML pitanja).
- **Napomena:** po pravilu projekta sve što se radi s pitanjima mora biti i u editoru – prikaz/uređivanje novih polja u editoru je otvoreno
  (Sprint 46).
