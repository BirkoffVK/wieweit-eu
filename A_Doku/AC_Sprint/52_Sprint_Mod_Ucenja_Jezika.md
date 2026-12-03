# 52 — Sprint: Mod za učenje jezika

> **Stanje:** nije započet; **razrada modula dogovorena 1. 12. (odjeljak 10)**. **SKICA** (razgovor Kresimir ↔ Claude, 1. 12. 2026). Prijedlog nije odluka — prije početka proći cijeli dokument s Kresimirom.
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

### 4.5 Osnovni popis riječi – hrvatski i njemački (dodatak, odluka Kresimira 1. 12. 2026)
- **Osnova vokabulara = popis najčešćih riječi, ne naša baza.** Dva **neovisna** popisa od po ~5.000 riječi: **hrvatski** (Kresimir provjerava kao
  izvorni govornik) i **njemački** (provjeravaju Kresimirova djeca); svaki se slaže iz svog jezika, ne prevodi se jedan iz drugoga. Zatim se dodaje
  **engleski prijevod** (engleski je važan kasnije, kao jezik korištenja).
- Izvor: znanje LLM-a (Claude, agenti Opus) – bez preuzimanja zaštićenih popisa (Oxford 3000/5000, Goethe-Wortliste, Čestotni rječnik hrvatskoga jezika).
- **Vidski par = dvije stavke** (pisati / napisati, kupovati / kupiti – dvije različite radnje); stupac `vidski_par` ih povezuje.
- **Svako značenje = zaseban redak** s kratkim pojašnjenjem (luk: povrće / oružje; Bank: klupa / banka).
- Stupci: `lema`, `vrsta`, `oblik` (rod / vid), `razina` (A1–B2), `cestoca` (1 = top ~1.000, 2 = ~2.500, 3 = ~5.000), `znacenje`, `vidski_par`.
- **Brojevi i boje nisu u popisu** – dolaze posebno (Kresimir: „poslije će doći još nešto o bojama i brojevima“).
- Datoteke: `B_App/content/lernen/wortliste_hr.tsv`, `wortliste_de.tsv` – **izrađeno 1. 12.** (20 agenata po 10 područja i jeziku, zatim 17 agenata za engleski).
  - **hr: 4.670 stavki** (4.462 leme; čestoća 1/2/3 = 1.297 / 2.035 / 1.338; imenica 2.475, glagola 1.099, pridjeva 609, priloga 291, ostalo 196).
  - **de: 4.323 stavke** (3.912 lema; 1.115 / 1.798 / 1.410; imenica 2.442, glagola 779, pridjeva 610, priloga 262, ostalo 230).
  - Stupci: `lema`, `vrsta`, `oblik`, `razina`, `cestoca`, `znacenje`, `en` (prijevod tog značenja, en-GB; glagoli s „to“), `vidski_par`, `podrucje` (01 funkcijske riječi,
    02–03 glagoli, 04 pridjevi, 05 čovjek, 06 kuća/hrana, 07 grad/priroda, 08 posao/novac, 09 vrijeme/društvo, 10 apstraktno).
  - Provjereno skriptom: format, dopuštene vrijednosti, svi vidski parovi obostrani, bez brojeva i boja, svaki redak ima `en`. Duplikati između područja spojeni.
  - **Čeka ljudsku provjeru:** hrvatski Kresimir, njemački Kresimirova djeca. Poznato: poneko gotovo isto značenje u dva retka („nalaziti se“), a neka rjeđa značenja
    nedostaju („luk“ samo povrće). Engleski za vidski par razlikuje samo gdje je prirodno („to write“ / „to write (finish)“).

### 4.6 Šifre pojmova i križna tablica (odluka Kresimira 1. 12. 2026)
- **Svaki pojam (značenje) dobiva šifru**; šifra je ono što se prevodi na ostale jezike, riječ je samo zapis šifre u jeziku. Šifra = značenje, ne riječ
  (Bank/klupa i Bank/banka – dvije šifre; klupa i Bank/klupa – jedna).
- Oblik **`W-PP-NNNN`** (W = riječ, PP = područje podrijetla 01–10 – ne mijenja se ni kad se riječ premjesti u drugu lekciju, NNNN = redni broj).
  Šifra se nikad ne prenumerira ni ponovno koristi; igrač je ne vidi (kao duel-šifre, `PLAN_Duell_Spil_i_Sifre.md`).
- **Križna tablica hr ↔ de:** isti pojam u oba popisa = jedna šifra; pojam samo u jednom popisu također dobiva šifru, a riječ drugog jezika se dopisuje
  (bogatstvo oba jezika ulazi u zajednički popis). Vidski par = dvije šifre; njemački/engleski tada imaju istu riječ za obje – takve šifre se **nikad ne nude zajedno** u istom pitanju.
- Datoteke: `begriffe.tsv` (šifra, vrsta, područje, en, napomena) + `wortliste_<jezik>.tsv` (šifra → riječ, oblik, čestoća po jeziku). Novi jezik = nova datoteka koja popunjava šifre.
- **Brojevi:** da – jednostavni računi, ABCD odgovori broj riječima po pravopisu jezika (hr odvojeno, de spojeno, en s crticom); zapis se generira kodom iz otvorenih
  pravila CLDR (spellout), krivi odgovori tipične zamjene (25 ↔ 52, petnaest ↔ pedeset). **Boje:** da – velika pločica u boji + rečenice tipa „Banana je ____“ (~12 osnovnih + česte; daltonizam).
- **Izrađeno 1. 12. (10 agenata po skupini + skripta):** **5.814 šifri** u `B_App/content/lernen/begriffe.tsv` (kod, vrsta, podrucje, en, znacenje, napomena);
  `wortliste_hr.tsv` (5.806 riječi: 4.564 s hr popisa + 1.242 dopisano) i `wortliste_de.tsv` (5.812: 4.467 + 1.345) – stupci kod, lema, oblik, razina, cestoca,
  sinonimi, dopisano (1 = riječ dopisana uz pojam s drugog popisa, nije s popisa najčešćih), hr još vidski_par (= šifra para). U oba popisa 3.217 pojmova.
  Spojeno: 232 para razdvojena između skupina + 48 duplikata istog značenja (sreća/Glück, glas/Stimme …). Riječi bez para: hr 8, de 2 (npr. „li“; der/ein/man).
  Po području: 01 627 · 02 873 · 03 467 · 04 802 · 05 580 · 06 592 · 07 566 · 08 541 · 09 473 · 10 293. Stari popisi (prije šifri): `B_App/_tmp/lernen_vorher_sifre/`.
  **Za Kresimirovu provjeru:** sinonimi su agenti dijelom spajali u jednu šifru (računalo/kompjuter, hladnjak/frižider – druga riječ u stupcu `sinonimi`), dijelom ostavili
  kao zasebne šifre (zadnji/posljednji, warum/wieso) – treba jedno pravilo; „ruka“ = hand i (dopisano) arm; 23 njemačka „prefiksa“ (Kinder-, Meeres-) za hrvatske odnosne
  pridjeve; poneka opisna dopisana riječ („ići po“ za holen). Isti zapis pod više šifri (hr 441, de 846 – dvoznačnost, vidski parovi, stric/ujak/tetak = Onkel) se u pitanju ne nudi zajedno.
- **Prijedlog Kresimira – latinski** (liječnici, pravnici, Crkva): kao prvi dodatni jezik nakon šifri; popunjava samo šifre koje u latinskom postoje (suvremeni pojmovi ostaju prazni). Otvoreno.

### 4.6a Opisi za prevoditelje (1. 12. 2026, odluka Kresimira – „kao description u Flutteru“)
- `begriffe.tsv`: **`znacenje`** (hr) prepisano za svih 5.814 šifri – jednoznačno, s primjerom, razlikuje šifru od drugih s istom riječju;
  novi stupac **`meaning`** (en) – opis za prevoditelje na sve jezike (glavni temelj prijevoda). Opus, 2 kruga.
- `wortliste_hr.tsv` / `wortliste_de.tsv`: novi stupac **`napomena`** na jeziku liste, samo gdje treba (2.265 hr, 2.011 de): drugo
  značenje koje se NE misli (Bank: Sitzbank, nicht Geldinstitut), vid, jednina/množina, upotreba (tschüss: nur beim Abschied), regionalno.
- U `begriffe.napomena` dopisano: **324 × „isto kao W-…“** (pravi sinonimi – podloga za pravilo o sinonimima) i **88 × „provjeriti: …“**
  (hr/de/en sidra se ne slažu, npr. najviše/höchstens/most, nego/als/but) – **ispraviti prije prijevoda**. Popis: `B_App/_tmp/znacenje/za_pregled.tsv`.
- Grokovi prijevodi (`SPRINT-52-01-Grok/`) odbačeni: 60–100 % „prijevoda“ je prepisani engleski, en lista ima 1.943 izmišljena unosa.
- Kopije prije promjena: `B_App/_tmp/znacenje/*_vorher.tsv`, `*_vor_opis.tsv`.

### 4.7 Alati za izradu popisa (spremljeno 1. 12. 2026)
- Cijela radna mapa (prije u scratchpadu sesije) je u **`B_App/content/lernen/_izrada/`** – opis u `README.md` tamo. Igra i editor tu mapu ne čitaju.
- `spoji_popis.py` – spaja dijelove agenata (`hr_01…10.tsv`, `de_01…10.tsv`) u `wortliste_hr.tsv` / `wortliste_de.tsv` i provjerava format, vrstu, oblik, razinu, bez brojeva i boja.
- `sifre.py <mapa> [--upis]` – iz `kod/<skupina>_izlaz.tsv` slaže šifre `W-PP-NNNN` (`begriffe.tsv`) i upisuje šifru uz svaku riječ; bez `--upis` samo javlja.
- Upute za agente: `UPUTE.md` (popis po području), `UPUTE_EN.md` (engleski, mapa `en/`), `UPUTE_KOD.md` (šifre, mapa `kod/`).
- Ostale podmape su međurezultati agenata – samo za trag. Za novi jezik (npr. latinski) polazište su `UPUTE_KOD.md` i `begriffe.tsv`.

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

## 10. Razrada modula (dogovor Kresimir ↔ Claude, 1. 12. 2026)

### 10.1 Odluke
1. **„Lernstrecke“ – DA:** lekcije su stanice na pruzi, vlak napreduje kako igrač uči (uklapa se u igru o vlaku).
2. **Proba bez Aboa – DA:** prve 2–3 lekcije besplatno, zatim Abo (`recht('abo')`).
3. **Cloze – ODMAH** (u prvoj verziji, ne kasnije) → treba skup rečenica po jeziku (10.5).
4. Prvi korak: **lokalni prototip de ↔ hr ↔ en** (10.7).

### 10.2 Gdje
- Poseban ulaz **„Lernen“** na naslovnici (kartica na Heute / stavka navigacije), odvojen od vožnje, lige i duela.
- Igrač bira samo **ciljni jezik**; materinji = jezik sučelja (`ui_sprache`).

### 10.3 Lernstrecke – struktura
- **Linija = područje** (01–10 iz `begriffe.tsv`: 05 čovjek, 06 kuća/hrana, 07 grad/priroda …).
- **Stanica = lekcija ~20 riječi** iste razine; redom A1 → B2, unutar razine po čestoći. Početak: linija 06, A1.
- Stanica je „osvojena“ kad su njezine riječi savladane (kutija ≥ 4).
- **Vožnja = ~10 pitanja, 3–4 minute**: mješavina novih riječi i riječi koje su na redu za ponavljanje.

### 10.4 Tri tipa pitanja – stupnjevi riječi
| Stupanj | Tip | Primjer (materinji hr, cilj de) |
| --- | --- | --- |
| 1 | prepoznavanje: ciljna riječ → značenje | *der Tisch* → stol / stolica / ormar / krevet |
| 2 | obrnuto: značenje → ciljna riječ | stol → *Tisch* / Stuhl / Schrank / Bett |
| 3 | pravopis: 4 zapisa, 1 točan | *Tisch* / Tish / Tiesch / Tisck |
| 4 | cloze: rečenica s prazninom | *Das Buch liegt auf dem ___.* → Tisch / … |
| 5 | savladano | ponavlja se sve rjeđe |

- **Krivi izbori (distraktori):** iste vrste i područja, slične razine; **nikad** par „isto kao“ ni vidski par (ista riječ u drugom jeziku).
- **Pravopisne varijante:** tipične pogreške jezika (de: umlaut, ie/ei, udvojena slova, ß/ss, veliko slovo; hr: č/ć, đ/dž, ije/je; en: udvojena slova, -ise/-ize) –
  generira skripta, agent provjerava da varijanta nije stvarna riječ.
- Prikaz: postojeći ABCD prikaz iz duela; materinji jezik se otkriva preko `Tipp` ⓘ.

### 10.5 Rečenice za cloze (novi sadržaj)
- Po šifri i jeziku 1–2 kratke, svakodnevne rečenice razine riječi, s označenom prazninom (`Das Buch liegt auf dem {Tisch}.`).
- Izvor: agenti po šifri iz `meaning` + riječi jezika + `napomena` (pravi oblik u rečenici: padež, rod, vid); hr primjeri iz `znacenje` kao polazište.
- Praznina = oblik riječi u rečenici (deklinacija/konjugacija); krivi izbori u istom obliku.
- Datoteka: `B_App/content/lernen/saetze_<jezik>.tsv` (`kod, nr, satz, loesung`).

### 10.6 Napredak
- **Stanje po riječi** (igrač × ciljni jezik × šifra): `kiste` 0–5, `faellig` (datum), `richtig`, `falsch`.
- **Kutije (Leitner):** razmaci 0 → 1 → 3 → 7 → 16 → 35 dana; točno = kutija gore, krivo = natrag u kutiju 1.
- **Pohrana:** prvo u pregledniku (`wieweit:lernen:<jezik>`, try/catch kao `…:ergebnisse`); sinkronizacija na račun kasnije, „samo dodaj“ (45-P2).
- **Ekran napretka (osobni):** savladane riječi X / 5.814 · dnevni niz · po liniji i razini (A1 ✓, A2 60 % …) · karta s osvojenim stanicama.

### 10.7 Prototip (prvi korak, lokalno)
- Jezici **de, hr, en** (sve kombinacije materinji ↔ cilj); linija 06, A1; stupnjevi 1–4 (s clozeom); napredak u pregledniku; ništa na webu.
- Kod: `web/scripts/lernen.mjs` (iz `begriffe.tsv` + `wortliste_<jezik>.tsv` + `saetze_<jezik>.tsv` → `data/lernen_<jezik>.json`),
  `web/lib/lernen.ts` (kutije, izbor pitanja, distraktori – bez DOM-a, kao `fahrt.ts`), stranica `Lernen`, tekstovi u `web/texte/de-DE.json`.

### 10.7a Prototip – što je ugrađeno (1. 12. 2026, lokalno, ništa objavljeno)
- **Sadržaj** (Opus, po jeziku): `content/lernen/schreibweise_<de|hr|en>.tsv` (`kod, anzeige, lemma, falsch` – prikaz, npr. „der Tisch“, i 3 kriva zapisa)
  i `content/lernen/saetze_<de|hr|en>.tsv` (`kod, nr, satz, ablenker` – 2 rečenice po riječi, praznina u `{…}` u pravom obliku, 3 kriva izbora u istom obliku).
  **133 riječi** (linija 06, A1) × 3 jezika, 266 rečenica po jeziku; skriptom provjereno (krivi zapis ≠ točan, 3 različita izbora).
- **Podaci:** `web/scripts/lernen.mjs` (`npm run lernen`; poziva ga i `build-data.mjs`, dakle `npm run dev`/`build`) → `public/daten/lernen.json`
  (7 stanica po 20 riječi; „isto kao“ i vidski parovi se nikad ne nude zajedno).
- **Logika:** `web/lib/lernen.ts` (bez DOM-a) – kutije 0–5 (razmaci 0/1/3/7/16/35 dana), tip pitanja po kutiji, vožnja od 10 pitanja:
  ponavljanje + do 6 novih riječi, svaka nova dvaput (prepoznavanje, pri kraju obrnuto); savladano od kutije 4; prve 3 stanice bez Aboa.
- **Stranica:** `web/components/Lernen.tsx` (prikaz `lernen`, `?ansicht=lernen`): izbor ciljnog jezika, brojke (gelernt / Tage in Folge / heute),
  Lernstrecke (stanice ✓ / 🚆 / 🔒), vožnja s ABCD prikazom iz duela (zvukovi duela), kod clozea ⓘ s riječju na materinjem jeziku.
  Materinji jezik iz jezika sučelja (de → de; hr/bs/sr → hr; ostalo → en).
- **Navigacija:** stavka „Lernen“ (nova ikona `IconLernen`) **samo uz `NEXT_PUBLIC_WIEWEIT_LERNEN=1`** u `web/.env.local` – bez toga se igra ne mijenja.
- Tekstovi: `lernen.*` i `navi.lernen` u `web/texte/de-DE.json` (hr/en prijevodi tekstova sučelja još nisu – vrijedi de-DE). CSS na kraju `globals.css`.
- Provjereno: `tsc` bez grešaka, `texte:pruefen` bez novih nalaza, simulacija vožnji (node). Kopije prije izmjena: `B_App/_tmp/lernen_proto/*.vorher`.
- **Isprobati (Kresimir):** u `web/.env.local` dodati `NEXT_PUBLIC_WIEWEIT_LERNEN=1` → `npm run dev` → `localhost:3000/de/` → „Lernen“
  (ili bez zastavice `localhost:3000/de/?ansicht=lernen`). Jezik sučelja hr → učiš de ili en; de → hr ili en.

### 10.9 Mreža linija i tarifne zone (odluke Kresimira 1. 12. 2026, nakon prototipa)
- **Mreža kao plan S-Bahna:** **linija = tema** (10 linija = 10 područja iz `begriffe.tsv`), **tarifna zona = razina** (A1 → A2 → B1 → B2).
  Svaka linija prolazi kroz zone; kratki ciljevi („još 3 stanice do kraja zone A1 na liniji 6“), cijela mreža kao veliki plan; presjedanje na druge linije.
- **Bez ograničenja** koliko stanica igrač prođe na dan (vožnji koliko hoće).
- **Jedan sustav za sve jezike:** iste teme, linije, zone, stanice, napredak i **iste šifre** – jezik mijenja samo riječi i prikaz.
- **Pregled uvijek na karti zemlje jezika koji se uči** (učiš njemački → karta Njemačke; hrvatski → Hrvatske; engleski → Velike Britanije).
  Danas imamo samo karte Njemačke → za ostale jezike shematski plan dok ne budu karte zemalja (iste karte trebaju i nove zemlje u glavnoj igri).
- **Stanice nose imena stvarnih gradova ciljne zemlje** i vode na **stranicu kolodvora (Bahnhof) na ciljnom jeziku** – tamo su i podaci o vožnjama
  na toj stanici (i ako igrač ne igra glavnu igru) i **poveznica na igru**. Isti grad može biti na više linija (presjedalište).
  Danas postoje stranice za 81 njemački kolodvor (`/de/bahnhof/<slug>/`); prijevod stranica kolodvora na ostale jezike – posao, ali ide brzo.
- Veličina mreže: A1 969 riječi (~48 stanica), A2 1.882 (~94), B1 2.775 (~139), B2 188 (~10) → **~290 stanica**.
- **Linija brojeva „Z“** (prijedlog, uz razradu): stanice 0–10 → 11–20 → desetice → 21–100 → stotice/tisuće → redni → sat → cijene → datumi;
  pitanja broj → riječ, riječ → broj, račun („sieben + fünf“ → zwölf), pravopis; krivi izbori tipične zamjene (17 ↔ 70, 25 ↔ 52); generira kod
  iz pravila CLDR (hr odvojeno, de spojeno, en s crticom).
- **Više života:** animacija vlaka do sljedeće stanice nakon vožnje, proslava dolaska (`Proslava`) s retkom o gradu, zvukovi (polazak, točno/krivo, dolazak).

**Koraci (prijedlog):**
- **52-P2a** sadržaj za cijelu zonu A1 (969 riječi × de/hr/en: prikaz, krivi zapisi, cloze) – agenti;
- **52-P2b** mreža: linije × zone × stanice (`stationen` s `zone`), gradovi za Njemačku po putovima kroz `netz_de`, shematski plan,
  karta Njemačke za ciljni jezik de s poveznicama na `/de/bahnhof/…`;
- **52-P2c** linija brojeva „Z“ (kod);
- **52-P2d** život: animacija, proslava, zvukovi;
- kasnije: karte i gradovi ostalih zemalja (s novim zemljama glavne igre), stranice kolodvora na svim jezicima.

**Izrađeno 1. 12. 2026 (lokalno):**
- **52-P2a ✓** cijela zona A1: `schreibweise_<de|hr|en>.tsv` i `saetze_<de|hr|en>.tsv` – de 968, hr 965, en 969 riječi (po 2 rečenice), 0 odbačenih;
  u podatke ulaze riječi koje imaju sva tri jezika → **964 riječi, 53 stanice** (zone A1 svih 10 linija).
- **52-P2b ✓** `lernen.mjs`: stanice po liniji i zoni (`06-A1-1`), gradovi za Njemačku kao put kroz `netz_de` (svaka linija iz drugog velikog grada,
  npr. L1 München → Augsburg → Ulm …, L6 Koblenz → Wiesbaden → Frankfurt …); stranica: traka 10 obojenih linija + „Zahlen“, naslovi
  „Tarifzone A1 …“, ime grada = poveznica na `/de/bahnhof/…`, gumb „Lernfahrt nach <grad>“, **karta Njemačke** (osvojene stanice = obojena polja,
  vlak 🚆) kad je ciljni jezik de; za hr/en shematski popis.
- **52-P2c ✓ linija „Brojevi“** (naziv na jeziku sučelja: „Zahlen“; odluka Kresimira: pitanja se ne spremaju, **generator** `web/lib/zahlen.ts`):
  zapis broja riječima de/hr/en **0 – 1.000.000**, redni brojevi, **sat** (govorni oblik: halb vier / pola četiri / half past three, četvrti) i
  **cijene** (vier Euro fünfzig / četiri eura i pedeset centi / four euros fifty; hr oblici euro/eura, cent/centa/centi). 14 stanica:
  0–10 · 11–20 · desetice · 21–99 · računi do 100 · 100–999 · 1.000–9.999 · do milijuna · redni 1.–31. · redni do 1.000. · sat (puni/pola) ·
  sat s četvrtima · cijene do 10 € · cijene do 100 €. Pitanja: broj → riječ, riječ → broj, račun (45 + 12 → pedeset sedam), pravopis, redni, sat,
  cijena; krivi izbori iz generatora (57 ↔ 75, ±1, ±10, sat ±1 – „halb vier“ ≠ 4:30, euro ↔ cent). Napredak po stanici (`stand.z`):
  osvojena nakon 20 točnih uz ≥ 80 %. Novi jezik = nova funkcija zapisa (pravila CLDR).
- **52-P2d ✓** život: zvuk polaska (`signal`) na početku vožnje; **dolazak** – mala traka stanica, vlak 🚆 se animirano vozi od polazne do
  aktualne stanice, rezultat, „još N riječi do <grad>“, zvuk `ziel`; **nova osvojena stanica** – konfeti, zvuk `erfolg`, „Station Ulm erobert!“ i
  (ciljni jezik de) **pozdrav i tekst grada** iz `content/routen/texte_de.yaml` (ujedno vježba čitanja). `prefers-reduced-motion` bez animacije.
- **U glavnoj igri (odluka Kresimira 1. 12. 2026):** stavka „Lernen“ u navigaciji je **uključena po zadanom** (Heute · Freunde · Duell · Reisen · Lernen);
  `NEXT_PUBLIC_WIEWEIT_LERNEN=0` u `web/.env.local` je skriva. Objava (build + deploy) – Kresimir.
- **Preuređenje pregleda (primjedbe Kresimira 1. 12. 2026):** raspored kao vožnja – na računalu/tabletu karta lijevo, sadržaj desno; na mobitelu
  mala karta gore (190 px). Karta **zumirana na odabranu liniju** (kadar kao dnevni trokut), **sve stanice linije s imenom**, pređeni dio u boji linije.
  Izbor linije = **padajući izbornik** u kartici linije (oznaka u boji, „Tarifzone A1 · 3 od 10 Stationen“, traka napretka, gumb „Lernfahrt nach …“
  odmah ispod – na mobitelu vidljiv bez listanja); zatim brojke i popis stanica po zonama. Karta i tijekom vožnje.
- **Navigacija na stranicama Workera** (kolodvori, Reisen): dodana stavka „Lernen“ (`worker/src/seiten.ts` → `?ansicht=lernen`).
- **Tekstovi sučelja** `lernen.*` + `navi.lernen` prevedeni na **hr-HR** i **en-GB** (68 ključeva); `texte:pruefen` bez nalaza.
- **Usput, glavna igra (test 1. 12. 2026, tablet u landscapeu):** prilagodba za otvorenu tipkovnicu vrijedila je samo za dodirne zaslone < 900 px;
  tablet u landscapeu (≥ 900 px) imao je računalni izgled i tipkovnica je prekrila pitanje/polje. Sada i na širim dodirnim zaslonima, **samo dok se tipka**:
  bez zaglavlja, karte, trake napretka, „wo“, obavijesti i navigacije, pitanje i polje preko cijele širine, stranica na vrh
  (`globals.css` kraj; `components/spiel/Partie.tsx` – uvjet `(pointer: coarse)`). Treba provjeriti na stvarnom tabletu nakon objave.

### 10.10 Plan učenja – cijela mreža (52-P3, odluke Kresimira 1. 12. 2026)

**Odluke:** sadržaj za A2/B1/B2 radi **Sonnet** (što ne valja, popravlja se poslije); **sinonimi su dvije šifre i uče se obje** (sad/sada, jetzt/nun –
dvije riječi, u istom pitanju se nikad ne nude zajedno); prije sadržaja ispravak 88 šifri „provjeriti“ (P3a).

**Mreža (riječi s hr i de, stanica = 20 riječi iste zone):**

| Linija | A1 | A2 | B1 | B2 | Stanica |
| --- | --- | --- | --- | --- | --- |
| 1 Kleine Wörter | 199 | 195 | 188 | 37 | 32 |
| 2 Tun & Machen | 194 | 351 | 320 | 8 | 45 |
| 3 Noch mehr Verben | 9 | 89 | 353 | 16 | 25 |
| 4 Wie ist es? | 84 | 219 | 465 | 34 | 42 |
| 5 Mensch & Körper | 87 | 155 | 280 | 57 | 30 |
| 6 Zuhause & Essen | 133 | 232 | 221 | 6 | 32 |
| 7 Stadt & Natur | 99 | 222 | 238 | 7 | 30 |
| 8 Arbeit & Geld | 83 | 194 | 260 | 4 | 29 |
| 9 Zeit & Gesellschaft | 63 | 148 | 246 | 16 | 26 |
| 10 Denken & Fühlen | 13 | 73 | 203 | 3 | 17 |
| **Ukupno** | **964** | **1.878** | **2.774** | **188** | **308** |

+ linija **Brojevi** (14 stanica, generator).

**Preporučeni redoslijed za igrača** (prikaz u izborniku ostaje slobodan – bez ograničenja):
1. **Početak:** Brojevi Z-1…Z-4 i A1 linija 6 (Zuhause & Essen) – konkretne, slikovite riječi, brz osjećaj uspjeha.
2. A1 linije 5, 7, 1 (Mensch & Körper, Stadt & Natur, Kleine Wörter) → zatim 2, 4, 8, 9 (glagoli, pridjevi, posao, vrijeme) → 3, 10.
3. Brojevi Z-5…Z-14 (računi, tisuće, redni, sat, cijene) uz A1.
4. Zona **A2** istim redom linija, zatim **B1**, na kraju **B2**.

**Trajanje (procjena):** vožnja = ~10 pitanja, do 6 novih riječi; savladana riječ treba ~4 točna odgovora kroz ~2 tjedna (razmaci 1/3/7 dana).
Jedna vožnja dnevno → zona A1 ≈ 6 mjeseci, A2 ≈ 1 godina, B1 ≈ 1,5 godina; dvije vožnje dnevno upola kraće. Uvijek postoji sljedeći cilj
(stanica ≈ 1–2 tjedna, zona na liniji ≈ 1–3 mjeseca) – dobro za Abo.

**Koraci:** **P3a** ispravak 88 šifri (Opus) · **P3b** sinonimi = dvije šifre ✓ · **P3c** sadržaj A2/B1/B2 – 4.840 riječi × de/hr/en (Sonnet, po liniji i zoni,
skriptna provjera) · **P3d** ovaj plan ✓ · **P3e** napredak na računu (`lern_fortschritt` + RPC „samo dodaj“, SQL izvodi Kresimir) · **P3f** dorada izgleda.

### 10.12 Opseg je zaključan (odluka Kresimira 2. 12. 2026)
- **Raspon učenja = naših 5.814 pojmova (`begriffe.tsv`) i više ih neće biti** – popis je zaključan. „Ne želim da budemo drugi Duolingo.“
- Polazište su bila **laka pitanja za glavni kviz**; Lernen je nastao usput i ide **besplatno uz Abo**, bez daljnjeg produbljivanja za sada.
- Dokumenti s ChatGPT-om (`A_Doku/AA_Strategija/01_…`, `02_…`, `03_…`, 2. 12.) vrijede: **najvažnije – `begriffe` idu u bazu kao paket po šifri:
  šifra (poveznica među jezicima) · pojam · pitanje (opis pojma) · točan odgovor · 3 distraktora (šifre)**; za početak hr, de, en.
- **Jedno pitanje po šifri** (5.814); distraktori jednom za sve jezike (**Opus**), tekstovi pitanja po jeziku (**Sonnet**), provjera **Opusom** – odobrio Kresimir.

### 10.15 Pravilo „Master 0 = njemački“ – za SAV sadržaj (odluka Kresimira 2. 12. 2026)
1. Sve se prvo radi na **njemačkom** (riječi, rečenice, opisi pojmova, izbor distraktora) – njemački je jedini izvor.
2. **Hrvatski i engleski su prijevodi njemačkog**, rade se tek nakon njega (među sobom paralelno) – nikad tri jezika paralelno.
3. Prijevod: **isto značenje i po mogućnosti isti gradivni elementi rečenice** (osoba, predmet, radnja, vrijeme, mjesto, redoslijed misli);
   **ništa dodano, ništa izmišljeno, ništa izostavljeno**; mijenja se samo što gramatika jezika traži; što se ne da 1 : 1 → označiti, ne izmisliti.
4. **Distraktori jednom, na njemačkom, kao šifre pojmova**; u prijevodu isti pojmovi – druga šifra samo ako bi u tom jeziku riječ postala
   ista/gotovo ista kao točna (i to se označi).
5. Provjera prema njemačkom originalu: isto značenje, ništa dodano/izostavljeno, točno jedan točan odgovor.
- Iznimka: inventar riječi (5.814 šifri, hr i de popis složeni neovisno pa spojeni) – to je popis, ne tekst.

### 10.16 Stanje 2. 12. 2026 navečer – sadržaj u bazi (Supabase), Lernen čita iz baze
- **Sadržaj (Master 0, de → hr + en):** 5.804 riječi × 3 (prikaz, krivi zapisi) · **11.602 paralelne rečenice × 3** (`saetze_<jezik>.tsv`:
  satz_id, kod, satz, loesung, ablenker = „šifra:oblik“) · **5.507 pitanja s opisom pojma** (`fragen.tsv` + `fragen_<jezik>.tsv`; funkcijske riječi
  bez opisa; 365 ispravaka provjere primijenjeno, 8 pitanja s ciljnom riječju u opisu izuzeto – `B_App/_tmp/lernen_fragen/izuzeto.tsv`) · 308 stanica.
- **Supabase:** migracije `20261202120000_sprint52_lernen_inhalt.sql` (tablice lern_*, + grant service_role) i `20261202150000_sprint52_lernen_lesen.sql`
  (stupac `gleich`, funkcije `lern_version`, `lern_struktur`, `lern_paket(jezik)`); upis `npm run supabase:lernen` (upsert).
- **Igra:** `web/lib/lernenDaten.ts` – struktura + paket materinjeg i ciljnog jezika iz baze, predmemorija u IndexedDB po verziji, stari jezici se brišu;
  bez baze rezerva `public/daten/lernen.json`. Opis pojma = stupanj 2 (`beschreibung`).
- **Fahrgast:** tri polja – Muttersprache (novo, localStorage `wieweit:muttersprache`, zadano = sučelje), Sprache der Oberfläche, Sprache der Fragen
  (zastavica igre → „Meine Spiele“).
- **Paralelni prikaz** (prekidač „Zweisprachig anzeigen“) kod opisa pojma i rečenice: isto pitanje na materinjem jeziku, isti pojmovi.
  **Izmjena (Kresimir 2. 12. 2026):** drugi jezik bez slova A–D, odgovori po abecedi; ni glavni odgovori više nemaju slova (bila su samo za usporedbu).

### 10.17 Ispravci nakon testa na webu (Kresimir, 2. 12. 2026)
- **Vožnja učenja po Regio karti** (`components/lernen/RegioFahrtKarte.tsx`): svaki set pitanja otvara malu Regio kartu – **regiju koja sadrži
  kolodvor na kojem je igrač na velikoj karti**, vožnja kreće odande (linija Brojevi ili grad ni na jednoj Regio karti → nasumična regija i stanica);
  **točan odgovor = vlak stanicu naprijed, netočan = stanicu natrag** (ne ispred polazne), animacija ~0,8 s, kamera prati vlak, pređene stanice =
  obojena polja. **Cijela linija na velikoj karti** ostaje za pregled i kad se završi stanica.
- **Vlak na velikoj liniji = DEKORACIJA (odluka Kresimira 2. 12. 2026):** uspješna vožnja od 10 pitanja (≥ 70 % točnih, `FAHRT_ERFOLG`)
  pomakne vlak jednu stanicu naprijed (`stand.zug[linija]`, `fahrtAbschliessen`); stvarno praćenje učenja (stupnjevi riječi, ponavljanje,
  izbor riječi) ostaje u pozadini „samo za nas“. Karta linije, 🚆 u popisu, „Lernfahrt nach …“ i polazni grad Regio karte prate položaj vlaka;
  dolazak „Angekommen in <grad>!“. Pločica „Lernfahrten“ (broj vožnji, `stand.fahrten`) umjesto „Antworten heute“.
- **Enter / tipke (računalo):** `components/ui/EnterTaste.tsx` – Enter = „Nächste Frage“ (vožnja), „Weiter/Nächste Frage“ (duel),
  „Weiter/Ankommen“ (Lernen); u Lernenu i 1–4 / A–D za izbor odgovora; ne reagira u polju za unos.
- **Karta:** kod bliskog zuma (kamera „folgt“) natpisi ~30 % manji od točaka i crta (`components/Karte.tsx`, faktor `ls`).
- **Mala proslava na kraju svake vožnje:** veliki postotak točnih („Alles richtig – volle Fahrt!“ / „Gut gefahren!“ / „Weiter üben …“),
  konfeti i zvuk uspjeha uz ≥ 70 % ili novu osvojenu stanicu.
- **„Zweisprachig“** prekidač stalno vidljiv u vožnji (pamti se); drugi jezik se prikazuje kod opisa pojma i rečenice (kod prepoznavanja,
  obrnutog i pravopisa bi otkrio odgovor).
- **Glavna igra, računalo:** karta se pri tipkanju više ne smanjuje na 120 px (bila je nepregledna – zumirana na vlak s ogromnim natpisima);
  smanjenje samo na dodirnim zaslonima.

### 10.13 Rečenice: njemački master, prijevod iste situacije (odluka Kresimira 2. 12. 2026)
- Rečenice za cloze se **ne pišu neovisno po jeziku** (prije: svaki jezik svoja situacija), nego strukturirano:
  1. **njemački master:** za svaki pojam prikaz + 3 kriva zapisa + **2 rečenice** s prazninom; svaka rečenica ima **šifru** (`<šifra pojma>-S1`, `-S2`);
     krivi izbori su **šifre pojmova** iz istog paketa + njemački oblik;
  2. **prijevod na hr i en:** ista situacija i značenje, praznina na istom pojmu u obliku jezika, krivi izbori **isti pojmovi** u obliku jezika
     (+ prikaz i krivi zapisi riječi na tom jeziku).
- Svrha: uz svaki pojam na svakom jeziku iste rečenice pod istim šiframa → **pregled na dva jezika odjednom** (ista misao jedna ispod druge);
  u bazu se upisuju uz šifru pojma i šifru rečenice.
- Prethodne neparalelne rečenice (A1 i 17 paketa P3c) zamjenjuju se. Izvedba 2. 12.: 76 paketa (`B_App/_tmp/lernen_saetze/S_<linija>_<zona>_<n>`),
  Sonnet, pipeline njemački → hr + en.

### 10.14 Lekcije, karte i prikaz (odluke Kresimira 2. 12. 2026)
- **Pet stupnjeva riječi** (razmaci 0/1/3/7/16 dana): 1 prepoznavanje → 2 **opis pojma** → 3 obrnuto → 4 pravopis → 5 cloze → savladano
  (ponavljanje mješovito: druga rečenica, opis, pravopis); krivo → natrag na stupanj 2. Funkcijske riječi (linija 1): stupanj 2 = prva rečenica, 5 = druga.
- Stanica = 20 riječi; vožnja = 10 pitanja (ponavljanja + do 5 novih, nova dvaput: prepoznavanje, pri kraju opis).
- **Kontrolni kolodvor** na kraju svake zone na svakoj liniji: 20 pitanja iz cijele zone, uz ≥ 80 % pečat zone (= Lern-Erfolg „Tarifzonen“).
- **Velike linije (10 tema) na glavnoj karti** (81 kolodvor): osmišljene trase kroz cijelu Njemačku kao ICE linije; duža linija se vraća drugim putem;
  presjedališta gdje se linije sijeku; osvojene stanice = obojena polja kao u glavnoj igri.
- **Dnevna vožnja** = ponavljanja sa svih linija kao mala linija na **Regio karti igračeve regije** (Heimat iz Fahrgasta, inače regija aktualne stanice).
- **Isti prikaz svugdje** (glavna igra, Regio, Duell, Lernen; i na računalu): zajednička komponenta okvira karte – **karta uvijek gore, landscape,
  zumirana na ono što prikazuje, listanjem odlazi gore** (kao dokle.eu). Mijenja i glavnu igru.
- HR i UK: ista struktura (karta zemlje + regije, alati `tools/netz.py`, `tools/karte_regio.py`); do tada shematski plan.

**Izrađeno 2. 12. (lokalno):**
- **57-01 velike linije:** točke trase u `content/lernen/linien_de.json` (10 linija, npr. L2 Rügen → Hamburg → Kassel → Berlin → Dresden → Nürnberg →
  Passau → München → Stuttgart → Saarbrücken → Aachen); `lernen.mjs` spaja najkraćim putem bez ponavljanja, prekratka linija se nastavlja kroz
  susjedne kolodvore. Pune linije (308 stanica) pokrivaju svih 81 kolodvora; na L1/L4–L7 poneki grad se pri povratku ponavlja – dorada točaka.
- **Pet stupnjeva** u `web/lib/lernen.ts` (`STUFEN = 5`, savladano = kutija 5; tip `beschreibung` čeka Sprint 55 – do tada stupanj 2 = prva rečenica,
  stupanj 5 = druga). **Prikaz:** u pitanju „Stufe 2/5“ / „Wiederholung“, nakon odgovora „↑ Stufe 3“ / „↓ Stufe 2“ / „gelernt ✓“; klik na stanicu
  otvara 20 riječi s pet točkica (●●●○○), riječ i značenje; dolazak: „N Wörter eine Stufe höher · M gelernt · K zurück auf Stufe 2“.
- **56-02 isti raspored svugdje (glavna igra, Regio, Duell, Lernen):** na računalu/tabletu više nema „karta lijevo fiksna / sadržaj desno“ –
  jedan stupac (`--stupac`), **karta gore**, landscape 16 : 9 (najviše `min(42dvh, 460px)`), u toku stranice (listanjem odlazi gore); mobitel isti
  (mala landscape karta gore). Okvir karte vožnje (`KartenRahmen`, `components/spiel/Teile.tsx`): „Ganze Strecke“ = kadar zumiran na trasu
  (kamera `dreieck`), ne cijela Njemačka. CSS na kraju `globals.css` (kopija prije: `B_App/_tmp/lernen_proto/globals.css.vor_56`).
  **Treba vizualna provjera** na računalu i mobitelu prije objave.
- **56-01 komponente (ponašanje isto):** `components/ui/AbcdAntworten.tsx` – zajednički ABCD popis (Duell i Lernen, prije dvaput isti kod);
  `components/ui/KartenFeld.tsx` – okvir karte gore; Lernen razdvojen u `components/lernen/` (Uebersicht, LernFahrt, LernAnkunft,
  KontrolleErgebnis, WortListe, ZahlenStrecke, LinienKarte, konstanten.ts), `components/Lernen.tsx` samo LernenAnsicht (726 → 144 redaka).
  Kopije prije: `B_App/_tmp/lernen_proto/*.vor_56`.
- **Kontrolni kolodvor:** redak „🎫 Kontrolle · Tarifzone A1“ na kraju svake zone (otključan kad su sve stanice zone osvojene), 20 izmiješanih pitanja,
  ne mijenja stupnjeve riječi; ≥ 80 % → pečat „Zone A1 geprüft ✓“ (konfeti), najbolji postotak u `stand.k`. Tekstovi de/hr/en.

### 10.11 Lern-Erfolge i Lernpunkte (odluka Kresimira 1. 12. 2026)
- **Zaseban sustav, prikazuje se samo u „Lernen“** – NE miješa se s Bahnpunkte ni Erfolgima glavne igre (dio Aboa, treba biti koristan).
- Jedino **pitanja** iz učenja smiju ulaziti u glavnu igru (laka jezična pitanja u vožnji – 4.3 / sprint 52-01).
- **Lernpunkte (prijedlog):** točan odgovor 1 · riječ savladana 5 · vožnja 10/10 10 · stanica osvojena 25 · zona na liniji završena 100 · svaki 7. dan zaredom 25.
  Vlastite razine („Lernstufe“) po uzoru na Stufe glavne igre.
- **Lern-Erfolge (prijedlog, po 8 razina Holz → Diamant):** Wortschatz (savladane riječi 25 · 100 · 250 · 500 · 1.000 · 2.000 · 3.500 · 5.000) ·
  Stationen (1 · 5 · 10 · 25 · 50 · 100 · 200 · 300) · Lernserie (3 · 7 · 14 · 30 · 60 · 100 · 200 · 365) · Tarifzonen (1 · 3 · 5 · 10 · 15 · 20 · 30 · 40) ·
  Zahlenprofi (1 · 2 · 4 · 6 · 8 · 10 · 12 · 14) · Fehlerfrei (vožnje 10/10: 5 · 20 · 50 · 100 · 200 · 350 · 500 · 750); kasnije Polyglott.
- **Osvojeno ostaje** (pravilo „samo dodaj“): dosegnuta razina Erfolga se pamti i ne pada kad riječ padne natrag u nižu kutiju.

### 10.8 Model podataka (nacrt – Supabase tek kod selidbe/sinkronizacije)
- **Za prototip baza nije potrebna:** riječi i rečenice su javni sadržaj → statični JSON uz igru (~1 MB za 3 jezika); napredak u pregledniku.
- Kad sadržaj seli u bazu (odluka „sva pitanja u bazu“) i kad se napredak sinkronizira na račun:

| Tablica | Stupci | Napomena |
| --- | --- | --- |
| `lern_begriffe` | `kod` PK, `vrsta`, `podrucje`, `meaning`, `znacenje_hr` | jedan red po značenju |
| `lern_woerter` | `kod`, `sprache`, `lema`, `oblik`, `razina`, `cestoca`, `napomena`; PK (`kod`, `sprache`) | riječ po šifri i jeziku |
| `lern_saetze` | `kod`, `sprache`, `nr`, `satz`, `loesung`; PK (`kod`, `sprache`, `nr`) | cloze |
| `lern_fortschritt` | `user_id`, `ziel_sprache`, `kod`, `kiste`, `faellig`, `richtig`, `falsch`, `geaendert`; PK (`user_id`, `ziel_sprache`, `kod`) | RLS: samo vlasnik; upis preko RPC „samo dodaj“ (upsert jednog reda), nikad čitanje povijesti |

- Veličina: sadržaj ~6.000 šifri × jezici = nekoliko MB; napredak ~1 red po naučenoj riječi po igraču.

## 9. Pravila izvedbe

Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše; git i deploy samo Kresimir (Claude git samo čita); bez testiranja bez izričite dozvole; sadržaj u YAML/datotekama, tekst sučelja nikad u kodu (`web/texte/`); na kraju „Što je ugrađeno" i testna lista za Kresimira.
