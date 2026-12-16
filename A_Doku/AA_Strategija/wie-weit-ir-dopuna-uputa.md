# Uputa: dopuna IR lista prije objave (dugi rep, poznatost, prijevod) – za svaku IR ligu

Izrađeno 15. 12. 2026 na temelju it-APEN (Italija, San Marino, Vatikan, Malta, Ticino; jezici it, chi, en, mt).
Vrijedi uz `wie-weit-ir-pitanja-uputa.md` (pitanja i šifre) – ova uputa je za **odgovore** postojećih IR pitanja.

## Zašto i kada
- IR liste se **zaključavaju kod objave** (`lista_zakljucana`) – poslije nema ispravljanja. Zato sve što slijedi mora biti gotovo **prije objave**.
- Na kraju je liga **složena jednako za sve odgovore**: svaki aktivni odgovor ima redak na svakom jeziku lige, s istim `pv_monat`.

## Redoslijed (jedna liga)
1. **Dugi rep na jeziku izvora** (Claude u chatu, po potrebi Gemini).
2. **Spajanje** s postojećim odgovorima → nove šifre → SQL izvor + kopije.
3. **Poznatost** svih aktivnih odgovora lige (Haiku Batch, linearno) → SQL izvor + kopije.
4. **Prijevod** novih odgovora na dodatne jezike lige (Haiku Batch) + pregled.
5. **Popravak starih prijevoda** koji su na krivom jeziku (ako ih ima) + **pv s izvora na sve jezike**.
6. **Provjera u bazi**: isti broj redaka na svim jezicima, isti pv.
7. **Razlikovne riječi** (Sprint 92): generator za ligu, **svaki jezik lige** (izvor i dodatni) – inače nova duga lista nema
   „Meinst du …?“ za „Garda“ → „Lago di Garda“ iz baze. Tek onda objava (admin, Kresimir).

Svaki Batch: procjena troška + „da“ od Kresimira prije slanja (vidi memoriju „Procjena prije svakog koraka“). Popravci istog batcha
(ponovno slanje praznih ili krivih paketa) ulaze u dogovor ako ostaju unutar dogovorene gornje granice – reći u izvještaju.
it-APEN ukupno: **0,52 $** (poznatost 0,31 $ za 18.332 odgovora, prijevod 0,21 $ za 8.712 × 2 jezika).

## Jezici liga (`_tmp/ir_regije/regija.py` › `REG`)

| Liga | Izvor | Prevodi se na | Kopija izvora |
|---|---|---|---|
| BRIT | en-BRIT (en) | – | – |
| FR | fr-FRMC (fr) | – | chf = fr |
| APEN ✅ | it-APEN (it) | en, mt | chi = it |
| IBER | es-IBER (es) | pt, en (**ne ca** – ca je samo sučelje, sadržaj es) | – |
| V4 | pl-V4 (pl) | cs, sk, hu | – |
| NORD | sv-NORD (sv) | nb, da, fi, is, et, lv, lt | – |
| JIE | ro-JIE (ro) | bg, el, sq | – |
| BENELUX | nl-BENELUX (nl) | fr, de, lb | – |
| SIMPLON | tr-SIMPLON (tr) | de, fr, nl | at = de |
| ISTOK | uk-ISTOK (uk) | ka, hy, az | – |
| DACH | de-DACH (de) | chf, chi | at = de, chd = de (ß → ss) |
| EXYU | hr-EXYU (hr) | sr, bs, sl, mk, sq | – |

Prije rada provjeriti u bazi koji jezici stvarno postoje za ligu (`select sprache, count(*) from katalog_antworten_text where zielgruppe = '<zg>'
and edition = '02' group by 1`) i jesu li kopije doista jednake izvoru (APEN: chi = it za svaki redak).

## Alati (`B_App/_tmp/dopuna_ir/`)
Svi rade po regiji (`apen`, `nord` …); **novu ligu dodati u `REG` u svakom alatu** (zielgruppe, jezik izvora, jezici za tekst = izvor + kopije,
dodatni jezici s opisom iz `regija.REG`).

| Alat | Što radi |
|---|---|
| `claude_novo.py` | broji što je Claude napisao u `<reg>/odgovori/claude/<pitanje>.txt` |
| `spoji_ir.py <reg>` | Gemini + Claude + postojeći (`izvoz.json`) → `spojeno.json` (novi odgovori s oznakom izvora) |
| `sql_ir.py <reg> --izvor claude` | SQL novih odgovora (šifre iza `max.json`), tekst na izvoru + kopijama |
| `poznatost.py izvoz/posalji/stanje/preuzmi/spoji/sql <reg>` | linearna poznatost svih aktivnih odgovora |
| `prijevod_ir.py posalji/stanje/preuzmi/tsv/sql <reg>` | prijevod novih na dodatne jezike, popravak starih en, pv na sve jezike |

Pokretanje iz `B_App/_tmp/dopuna_ir`: `py -X utf8 <alat> …`. SQL ide u `supabase/migrations/`, izvodi se iz `B_App/web`:
`npx supabase db query --remote --yes -f "C:/…/datoteka.sql"` (**apsolutna putanja**), zatim premjestiti u `migrations/Done/`.

## 1. Dugi rep (Claude u chatu)
- Pitanja koja Gemini nije pokrio: Claude piše `<reg>/odgovori/claude/<šifra>.txt`, redak `naziv|alias|alias`, na jeziku izvora lige.
- **Bez granice duljine** (200–300+ ako pitanje to nosi), odgovori poznati u cijeloj regiji, Europa i obje Amerike vrijede.
- **Prvo sve napisati, pa čistiti u jednom drugom prolazu** – ne brojati i ne testirati po datoteci (Kresimir 15. 12.).
  Čišćenje: duplikati, „?“ retci, krivo za pitanje (npr. švicarski savezni uredi u talijanskom pitanju o ministarstvima).
- APEN: 104 pitanja, 56 minuta, 11.458 napisano → 8.712 novih nakon spajanja.
- **Sonnet agenti iz pretplate (EXYU, 15. 12.) – zadani put umjesto Geminija:** uputa i ulazi kao `_tmp/dopuna_ir/exyu/sonnet/`
  (pitanje + granice + sve u igri), pilot 10 pitanja → agenti po ~20 pitanja → drugi prolaz **zemlju po zemlju** za pitanja gdje se zemlje lige
  razlikuju (trgovine, marke, TV, jela, običaji). Agenti pišu samo alatom Write, svaki u svoje datoteke, bez privremenih datoteka i skripti nad mapom.
  Claude zatim pregleda (izbaci izmišljeno i generičke varijante) i uklanja duplikate prema **svježem izvozu baze**.
- **Gemini**: daje puno, ali napuhano (složenice „Tagliere per würstel in legno“, „Pietra di <svako selo>“, ibuprofen kao stvar za kišu).
  Ulazi samo nakon strogog pregleda; za APEN preskočen. ChatGPT daje prekratke liste.

## 2. Spajanje i upis izvora
- Prije upisa iz baze uzeti najveću šifru po pitanju (i neaktivne): `max.json`. Nove šifre `<pitanje>_<NNN>` iza nje.
- **Aliase postojećim odgovorima ne dodavati automatski** – podudaranje daje krive (Lemongrass → verbena, „Cornetto alla crema“ → Cornetto Algida).
  Novi oblik koji se poklapa s postojećim odgovorom samo se ne upisuje kao novi odgovor.
- Upis: `katalog_antworten` (status Aktivno, aktiv, qa '00', quelle_sprache = izvor) + tekst na izvoru i kopijama, privremeni pv 400.

## 3. Poznatost – linearno (Haiku Batch)
- **Svi aktivni odgovori lige**, ne samo novi – inače ljestvica unutar lige nije jednaka.
- Haiku za svaki odgovor procjenjuje **koliko od 100 odraslih u regiji bi dalo taj odgovor** (0–100; ispod 1 u koracima 0,1).
  Upit na jeziku izvora, s tekstom pitanja i napomenom (`grenzen`); popis po 250 odgovora; **3 prolaza, medijan**.
- **pv_monat = 400 + 1000 × postotak** (0 % = 400, 100 % = 100.400). Stari stupnjevi padaju otprilike na 1 → 1 %, 2 → 4 %, 3 → 10 %, 4 → 40 %, 5 → 88 %.
- **`thinking: disabled`** – s razmišljanjem Haiku 5.5 potroši sav izlaz i vrati prazno (prvi APEN batch: 440 od 519 praznih).
- Čitač izlaza mora podnijeti i retke u kojima je Haiku ponovio naziv (`broj  naziv  postotak`).
- Rupe (kraj dugih lista, prekinuto zbog `max_tokens`): Claude popuni u `ispravci.json` (rijetke domene 0,1; inače medijan pitanja).
- Provjera prije SQL-a: medijan nove procjene po starom stupnju mora rasti (redoslijed se drži); vrh liste mora biti smislen.

## 4. Prijevod dodatnih jezika (Haiku Batch)
- Prompt **isti kao za stare prijevode** (`_tmp/ir_produljenje/spoji.py` › `UP`) – da stari i novi budu složeni jednako; paketi do ~200 odgovora.
- **Razmišljanje uključeno** (`output_config: {effort: 'low'}`, bez `thinking: disabled`) – bez razmišljanja Haiku većinu ostavi na jeziku izvora
  i zamijeni naziv i alias (APEN: 6.709 od 8.712 ostalo talijanski) → takav izlaz odbaciti.
- **Pregled (Claude), redom:**
  1. Fali li prijevod (`tsv` › „fali“) → ponoviti samo te (`posalji --fali`).
  2. **Krivi jezik u retku**: po paketima tražiti znakove/članke susjednog jezika (APEN: malteški ġ ħ ż ċ, „Il-“, „ta'“ u engleskom retku).
     Paket s ≥ 3 takva retka obrisati iz `izlaz/` i ponoviti s pojašnjenjem u opisu jezika („write English, never Maltese“).
     U drugim ligama paziti na susjedne parove: nb/da, cs/sk, sr/bs/hr, lv/lt, fr/lb, de/lb.
  3. **Udio istih naziva kao izvor po pitanju**: > 50 % je u redu kod imena (ljudi, marke, stadioni, domene, latinski nazivi, lokalna jela),
     a nije kod općih pojmova (biljke, životinje, likovi iz bajki, igre, predmeti) → ta pitanja ponoviti s „translate common nouns“.
  4. Uzorak svakih ~60–90 redaka za smisao.
- **Bez miješanja jezika**: oblici izvora (talijanski naziv i aliasi) ne ulaze kao aliasi dodatnih jezika – `sql` ih sam izbaci.

## 5. Stari prijevodi i pv
- Stari retci dodatnih jezika mogu biti na krivom jeziku: APEN en je imao **667 redaka na malteškom** (stari Haiku prijevod 14. 12.).
  Upit: naziv s tuđim znakovima ili naziv jednak susjednom jeziku a različit od izvora → ponovno prevesti s izvora (`en_popravak.json`, isti batch).
- pv se **prepisuje s izvora na sve jezike** za sve odgovore (pravilo: pv je isti za sve jezike).

## 6. Provjera u bazi
```sql
select t.sprache, count(*) n, count(distinct t.pv_monat) razl, sum((t.pv_monat = i.pv_monat)::int) isti_pv
from katalog_antworten_text t
join katalog_antworten a using (edition, zielgruppe, code)
join katalog_antworten_text i on i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = '<izvor>'
where a.zielgruppe = '<zg>' and a.edition = '02' and a.aktiv group by 1 order by 1;
```
Svi jezici: `n` jednak, `isti_pv = n`. Zatim README (`_tmp/dopuna_ir/README.md`) i memorija.

## 7. Razlikovne riječi (Sprint 92)
Nakon svake dopune ili promjene odgovora: `B_App/_tmp/razlikovna/generiraj.ts <skupina>:<jezik> … --upis` (Claude, isti kod kao igra) ili admin › Inhalte › Izdanja › „Generiraj“ ispod skupine (čarobnjaci Novi izvor / Novo izdanje: korak „Izdanje gotovo“).
Upisuju se samo promijenjeni retci; ručno uređene riječi (`kurz_rucno`, Editor › Katalog ✋) generator ne dira. Bez ovog koraka igra
riječi računa sama iz popisa dana (isti rezultat), ali lista u bazi (`katalog_antworten_text.kurz`) zastari – admin pokazuje stanje.

## Zamke Batch API-ja
- `custom_id` samo `[a-zA-Z0-9_-]{1,64}` – šifre pitanja s točkom zamijeniti (`01.02.130` → `01_02_130`).
- Haiku 5.5: **poznatost bez razmišljanja, prijevod s razmišljanjem (effort low)**.
- Stvarni izlaz prijevoda ≈ 3 × ulaz; procjenu tako i računati.
