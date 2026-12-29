# Sprint 97 – ed_04xx: novo izdanje pitanja (ed_04 i svako sljedeće)

Stanje: **odluke O1–O6 donesene 17. 12. (odjeljak „Odluke“), O7 kasnije; 97-00 … 97-04 IZVEDENI 17. 12.
(97-03 oznake tema 0,093 $; 97-04 banka 1.337 tema, Sonnet agenti); 97-05 KO ed_04: pisanje, pregled, dugi rep i čišćenje izvedeni (177 pitanja, 25.021 odgovor); poznatost (0,143 $) i odabir izvedeni – 167 pitanja, 20 dana; prijevod u 48 izvora POTPUN (8,80 $ + dopuna 1,36 $); SQL U BAZI 17. 12. (49 izvora + chf/chi/caf, 167 pitanja / 24.467 odgovora svugdje, freigabe=false, ed 04 u_pripremi); 97-06 IR ed_04: pisanje 12 liga IZVEDENO (1,54 $, 2.100 kandidata nakon provjere, medijan 13–23 odgovora → dugi rep nužan); pregled, dugi rep i čišćenje IZVEDENI 17. 12. (1.801 pitanje, 101.655 odgovora, medijan 36–70) – slijedi poznatost (Batch, procjena + „da“)**, ostalo plan. Nastao 17. 12. 2026.

„ed_04xx“ = ovaj dokument je podloga za **ed_04** i za svako sljedeće izdanje (ed_05, ed_06 …): isti postupak, isti alati, isti podsprintovi.
Što se od izdanja do izdanja mijenja, piše u odjeljku „Sljedeća izdanja“.

Kresimir (17. 12. 2026): ed_03 je gotov na preko 30 jezika i tri razine, sadržaja ima za oko dva tjedna bez ponavljanja. Treba plan kako
ed_04 složiti ispočetka tako da se pitanja **ne ponavljaju unutar pojedine igre**, da opet bude sadržaja za **15–20 dana**, da se **poveća
broj duel pitanja**, i da se to ponavlja **svakih desetak dana**. Haiku u Batchu gdje god može, Sonnet za složenije, Opus u sesiji
kompletira i upisuje u bazu.

Vrijede sve postojeće upute – ovaj sprint ih ne mijenja, nego ih povezuje u jedan tijek:
`wie-weit-ir-pitanja-uputa.md`, `wie-weit-ir-dopuna-uputa.md`, `wie-weit-nac-pitanja-uputa.md`, `wie-weit-metoda-prijevod-sadrzaja.md`.

## Polazište (mjereno u bazi 17. 12. 2026, samo čitanje)

| Razina | Izvora | Pitanja ed_03 | Odobreno | Odgovora po listi (medijan) |
|---|---|---|---|---|
| KO | 49 (1:1) | 152 | 6.232 od 7.448 | 206 |
| IR | 12 liga | 154–178 po ligi (2.015) | 1.522 | 88 |
| nac | 45 zemalja | 103–187 po zemlji (7.074) | 1.556 | 32 |
| Duel | 42 skupine | ed_02 491.542 + ed_03 274.309 | – | 16.081–20.453 po skupini |

Baza: 4.575 MB od 12 GB (katalog 1.579 MB, duel 1.837 MB). Izdanja u `katalog_editionen`: samo `03`.

**Dani bez ponavljanja danas** (paketi prvog kruga, `pakete.runde = 1`):

| Izvor | Dana | Izvor | Dana | Izvor | Dana |
|---|---|---|---|---|---|
| de-DACH | 18 | hr-EXYU | 15 | hr-HR | 12 |
| fr-FRMC | 18 | pl-V4 | 14 | de-DE | 10 |
| nl-BENELUX | 18 | sv-NORD | 13 | sr-RS | 10 |
| en-BRIT | 17 | es-IBER | 11 | de-CH 9, sl-SI 9, de-AT 8, sr-ME 7, bs-BA 6 |  |
| it-APEN | 16 | | | mk-MK 4, sq-XK 2 | |

### Nalaz 1 – dani ovise o matrici, ne o broju pitanja

`pakete_erzeugen_jezik` za svaki dan uzima **po jedno pitanje iz svakog od 8 područja** (`geografie`, `natur`, `essen`, `sport`, `kultur`,
`wissenschaft`, `alltag`, `offen`; 24 grupe = 3 grupe po području), od toga **1 teško, 2 srednja, 5 lakih**, najviše jedno pitanje po podgrupi
(`basis`) i najviše jedna kratka lista po danu. Kad jedna kombinacija područje × težina presuši, krug staje i počinje ponavljanje.

Primjer: hr-HR ima 186 nacionalnih pitanja, a daje 12 dana – područja imaju 12 do 37 pitanja, pa najslabije područje određuje broj dana.
KO: 152 pitanja, područja 11 do 21.

### Nalaz 2 – težina se računa po izvoru, a ne po razini

`katalog_fragen_spiel` određuje `stufe` rangom po `leichtigkeit` **unutar izvora i izdanja** (gornjih 4/7 lako, 2/7 srednje, 1/7 teško), bez
obzira na razinu. U izvoru zemlje zajedno su KO i nacionalna pitanja, a KO liste su poznatije, pa nacionalna pitanja ispadaju teška:

| Izvor | KO (L / M / S) | nac (L / M / S) |
|---|---|---|
| hr-HR | 114 / 37 / 1 | 79 / 60 / 47 |
| de-DE | 104 / 40 / 8 | 78 / 51 / 38 |
| bs-BA | 114 / 34 / 4 | 58 / 52 / 39 |
| mk-MK | 114 / 34 / 4 | 32 / 39 / 32 |

Dan traži 5 lakih, pa 79 lakih daje najviše 15 dana, 32 laka najviše 6. Teška i srednja ostaju neiskorištena.
`stufe` se može zadati i izravno: `katalog_fragen.meta ->> 'schwierigkeit'` ima prednost pred rangom (danas nijedno pitanje to nema).

### Nalaz 3 – prijelaz s izdanja na izdanje

`raspored_naechstes_paket` uzima sljedeći paket po šifri među svim paketima čiji su (izvor, izdanje) u `igre.quellen`; kad dođe do kraja,
vraća se na prvi. Posljedice:
- igra može imati isti izvor s dva izdanja (`03` i `04`) – funkcija rasporeda to podnosi; **ostale funkcije i admin treba provjeriti** (97-01);
- paketi drugog kruga ed_03 već postoje (svi izvori imaju `runde = 2`) i imaju manju šifru od budućih paketa ed_04 → igra bi prije ed_04
  odigrala ponavljanje. Prije uključivanja ed_04 treba obrisati buduće pakete ed_03 kruga 2 i više.
- KO ide drugim putem (`zajednicki_plan`, `zajednicki_paket`), izdanje uzima iz prvog izvora igre (`quellen -> 0`).

## Načela

1. **Piše se po matrici.** Cilj izdanja je broj dana, a ne broj pitanja. Za D dana treba D pitanja po području.
2. **Težina se zadaje.** Svako pitanje ed_04 dobiva `meta.schwierigkeit` kod upisa (rang unutar područja i razine) – matrica je tada točna i ne
   ovisi o tome što je još u izvoru.
3. **Isto pitanje = ista šifra, različito pitanje = različita šifra** – vrijedi i između izdanja. Šifre ed_04 nikad ne ponavljaju stare.
4. **Ponavljanje se sprječava tri puta**: prije pisanja (zabranjene teme u upitu), nakon pisanja (skripta, preklapanje odgovora), u pregledu (Sonnet).
5. **Skripta prije modela, Haiku prije Sonneta, Sonnet prije Opusa.** Sve što je strojno, radi skripta besplatno.
6. **Liste KO i IR se zaključavaju kod objave** – dugi rep, poznatost i prijevod moraju biti gotovi prije objave. Nacionalne liste nakon objave
   dopunjuju igrači; kratke nacionalne liste ostaju kratke ako su pitanje i tema dobri.
7. **Upis bez odobrenja** (`freigabe = false`, `qa = '00'`); odobrenje i pokretanje radi Kresimir u čarobnjacima KO / IR / nac.
8. **Stanje na disku**: radna mapa izdanja s `README.md` (stanje, brojke, trošak) i bilješka u memoriji.

## Cilj po igri – matrica

Za **20 dana**: 160 pitanja = 20 po području; ukupno 100 lakih, 40 srednjih, 20 teških.
Po području: četiri područja 13 L + 5 M + 2 S, četiri područja 12 L + 5 M + 3 S.
Generator bira nasumično i može stati dan ili dva ranije, zato **+1 pitanje po području** (168) i rezerva kod pisanja:

| | Kandidata (piše se) | Nakon pregleda | U izdanje | Dana |
|---|---|---|---|---|
| Puna igra (KO, IR, veće zemlje) | ≈ 210 (26 po području) | ≈ 185 | 168 | 20 |
| Mala zemlja (prijedlog O4) | ≈ 135 | ≈ 115 | 104 | 12 |

Unutar područja kandidati se raspoređuju po tri grupe i po podgrupama (najviše 2–3 po podgrupi), da pravilo „jedno pitanje po podgrupi dnevno“
ne zaustavi generator.

## Izdanje i šifre

- `katalog_editionen`: novo izdanje `04` (naziv `ed_04`); grupe `katalog_gruppen` kopija s `03` (168 redaka). SQL piše i izvodi Claude.
- Šifre (jedinstvene po izvoru, `katalog_fragen_code_uidx`; `kat_id` slaže baza):

| Razina | ed_03 | ed_04 i dalje |
|---|---|---|
| KO | `GG.PP.NN`, NN ≤ 29 | `GG.PP.30` … `.69` (slobodan blok između osnove i IR-a) |
| IR | blok regije (DACH 70+, EXYU 85+, BRIT 100+ … ISTOK 220+) | nastavak u istom bloku; kad blok ne stane, prvi slobodan broj iznad svih brojeva te podgrupe u svim izvorima |
| nac | `GG.PP.<ISO><NN>` | sljedeći `NN` iza najvećeg postojećeg za tu podgrupu i zemlju |

- Prije upisa provjera: nijedna nova šifra ne postoji ni u jednom izvoru ni izdanju s drugim pitanjem.
- Šifre odgovora: `<pitanje>_<NNN>` kao i dosad.

## Registar tema i banka tema

**Registar tema** (jednom, zatim se samo dopunjuje): za svaku igru (izvor + razina) sva postojeća pitanja – šifra, podgrupa, tekst pitanja,
20 najpoznatijih odgovora i **oznaka teme** (2–5 riječi na engleskom, npr. „rivers of the country“, „TV quiz hosts“). Oznake piše Haiku Batch
(≈ 9.250 pitanja, jedan zahtjev po igri). Engleska oznaka omogućuje usporedbu preko jezika. Mjesto: `B_App/content/izdanja/registar/<igra>.tsv`.
Nakon svakog upisa izdanja registar se dopuni iz baze.

**Banka tema** (jednom za više izdanja): Sonnet napiše teme unaprijed, s registrom kao zabranjenim popisom:

| Banka | Što je | Količina | Pokriva |
|---|---|---|---|
| KO | teme za cijeli kontinent, jezično neutralne, „Europe and the Americas“ | ≈ 650 | 3 izdanja |
| IR predložak | tema s mjestom za regiju („… poznato u cijeloj regiji“), bez vezanosti uz jezik | ≈ 650 | 3 izdanja × 12 liga |
| nac predložak | tema s mjestom za zemlju; test: „bi li Nijemac, Francuz ili Amerikanac dao iste odgovore?“ | ≈ 650 | 3 izdanja × 45 zemalja |
| nac vlastite | 20–30 tema koje ima samo ta zemlja (Sonnet po zemlji, na jeziku zemlje) | po izdanju | – |

Banka je razvrstana po području i podgrupi (≈ 80 tema po području), s oznakom očekivane težine. Svako izdanje uzima sljedeći dio banke.
Za IR i nac svaku temu predloška Claude razvrsta po igri: A (vrijedi) / B (prilagoditi) / VAN (ne vrijedi za tu regiju ili zemlju) – kao kod
IR-EXYU iz IR-DACH i kod zemalja iz HR predloška.

## Tri mreže protiv ponavljanja (unutar igre)

1. **Prije pisanja** – Haiku u upitu dobiva postojeća pitanja te igre za tu podgrupu, **na jeziku igre** (pouka: postojeća pitanja na drugom
   jeziku vuku temu prema toj zemlji), s izričitim „ovo već postoji, ne ponavljaj ni u drugom obliku“.
2. **Nakon pisanja – skripta** (besplatno):
   - normalizirani tekst pitanja prema registru igre;
   - **preklapanje odgovora**: 30 najpoznatijih odgovora novog pitanja prema svakoj postojećoj listi iste igre;
     `|A ∩ B| / min(|A|, |B|)` ≥ 0,5 → isto pitanje (izbaciti), 0,3–0,5 → sumnjivo (u pregled). Hvata isto pitanje i kad je tekst drugačiji.
   - isto i među kandidatima istog izdanja.
3. **Pregled – Sonnet** dobiva sumnjive parove i odlučuje; dvojbeno se izbacuje (rezerva to pokriva).

Preklapanje **između razina** (nac prema IR i KO) skripta samo ispisuje kao upozorenje – setovi su razdvojeni pri nastanku (odluka 16. 12.).

## Tijek jednog izdanja

Radna mapa: `B_App/content/izdanja/ed_NN/<razina>/<igra>/` (`izvor/`, `kandidati/`, `pregled/`, `final/`, `README.md`).
Alat: `B_App/tools/izdanje/izdanje.py <ed> <razina> <igra> <korak>` – nastaje u 97-02 iz postojećih alata (stupac „Uzorak“).

| # | Korak | Tko | Uzorak (postojeći alat) |
|---|---|---|---|
| 1 | Izvoz izvora iz baze, registar, matrica po igri (koliko po području) | skripta | `_tmp/ir_regije/regija.py`, `_tmp/nac_pitanja/<zemlja>/izvor/` |
| 2 | Teme izdanja iz banke; razvrstavanje A / B / VAN po igri; vlastite teme zemlje | Sonnet + Claude | `_tmp/ir_exyu_pitanja/`, `_tmp/nac_pitanja/predlozak/zemlje.mjs` |
| 3 | Pitanja i liste na jeziku igre: tekst, 2 rakete, lista bez granice („piši dok ti pada na pamet još jedan“), poznatost 1–5; jedan zahtjev po podgrupi ili paketu od 4–6 pitanja, `effort: high` | Haiku Batch | `regija.py posalji`, `_tmp/nac_pitanja/predlozak/bauen.mjs` |
| 4 | Strojna provjera: format, dupli odgovori, jezik i pismo, mreža 2 | skripta | `regija.py pregled`, `popravi_jezik.py` |
| 5 | Pregled: izvan regije ili zemlje, mali zatvoreni skupovi, činjenice u listama, točno 2 rakete, sumnjivi parovi | Sonnet (agent po igri) | `_tmp/ir_regije/<REG>/odabir.py`, `upute_pregled.md` |
| 6 | Dugi rep: KO i IR obavezno; nac jedno produljenje, kratke liste ostaju | Sonnet (agenti, po ~20 pitanja; IR drugi prolaz zemlju po zemlju) | `_tmp/dopuna_ir/<reg>/sonnet/`, `spoji_ir.py` |
| 7 | Poznatost linearno (KO, IR): 3 prolaza, medijan, `pv_monat = 400 + 1000 × %`, `thinking: disabled`; nac: pv iz stupnja 1–5 | Haiku Batch | `_tmp/dopuna_ir/poznatost.py` |
| 8 | **Odabir po matrici**: `leichtigkeit` iz 5 najpoznatijih → rang unutar područja → 21 po području → `meta.schwierigkeit`; ostatak u rezervu za sljedeće izdanje | skripta | novo (97-02) |
| 9 | Prijevod (`effort: low`, razmišljanje uključeno): KO en-GB → ostali izvori u valovima; IR → jezici lige; višejezične zemlje (CH, BE, LU, CA, MT); varijante kopija + prilagodba | Haiku Batch | `_tmp/prijevod_152_val*/`, `_tmp/varijante_152/var.py`, `_tmp/dopuna_ir/prijevod_ir.py` |
| 10 | Pregled prijevoda: što fali, krivi jezik u retku (nb/da, cs/sk, sr/bs/hr, lv/lt, fr/lb, de/lb), udio „prijevod = izvor“ po pitanju, pismo | skripta + Claude | `prijevod_ir.py tsv`, `pregled.py` |
| 11 | SQL (≤ 1 MB po datoteci) → izvesti → provjera brojki (isti broj redaka i isti pv na svim jezicima) → `migrations/Done/` | Claude (Opus) | `sql_ir.py`, `sql_bauen.py`, `sql_upis.py` |
| 12 | Razlikovne riječi za svaki izvor i jezik; registar dopuniti; README i memorija | Claude | `_tmp/razlikovna/generiraj.ts` |
| 13 | Odobrenje po razini i izvoru, `dopuna_gotova` (IR), brisanje paketa ed_03 kruga 2+, izvor `04` u igri, novi paketi, raspored | **Kresimir, admin** | čarobnjaci KO / IR / nac |

Redoslijed 7 → 8 je bitan: težina se zna tek nakon poznatosti, pa se tek tada bira po matrici.

### Po razini

| | KO | IR (12 liga) | nac (45 zemalja) |
|---|---|---|---|
| Izvor pisanja | en-GB, zatim 1:1 u 48 izvora | jezik izvora lige | jezik zemlje |
| Tema | cijeli kontinent | cijela regija, nikad jedna zemlja, ne vezano uz jezik | samo ta zemlja, usko je poželjno |
| Dugi rep | da, na en prije prijevoda | da, prije objave | jedno produljenje, zatim igrači |
| Poznatost | linearno, Haiku Batch | linearno, svi aktivni odgovori lige | stupanj 1–5 iz pisanja |
| Prijevod | 48 izvora + varijante | jezici lige (tablica u `wie-weit-ir-dopuna-uputa.md`) | samo višejezične zemlje |
| Lista nakon objave | zaključana | zaključana | otvorena (moderacija) |

Redoslijed jezika i igara kao dosad: prvo gdje su korisnici (DACH, Ex-YU, veliki jezici, Simplon), mali jezici zadnji.

## Duel – povećanje bazena

Danas 16.081–20.453 pitanja po skupini (ed_02 iz en-GB + ed_03 iz odgovora 152 KO lista). Cilj ed_04: **+ ≈ 10.000 po jeziku**.

| | Izvor | Postupak | Očekivano po jeziku |
|---|---|---|---|
| A | odgovori **novih KO lista** (pv ≥ 2.000) | kao duel ed_03: en-GB ciljevi (stil A pripadnost, B trag; distraktori iste vrste) → prijevod na ostale skupine → 3 provjere Haiku | ≈ 6.500 |
| B | **„domaći duel“**: odgovori IR i nacionalnih lista koje su već na jeziku skupine (ed_03 + ed_04) | Haiku Batch piše pitanje izravno na jeziku – **bez prijevoda**; za male jezike samo stil A (pripadnost) | 2.000–4.000 |
| C (po potrebi) | odgovori ed_03 KO lista ispod dosadašnjeg praga (dugi rep je u međuvremenu dopunjen) | kao A | prema pragu |

- Ponavljanje u duelu: ključ (jezik, točan odgovor, vrsta pitanja) prema cijelom bazenu jezika; `duell_fragen.katalog_code` ostaje veza na
  odgovor liste – isti odgovor iste liste ne ulazi dvaput.
- B ide po skupini (`de-AT` dobiva liste `nac:AT` i IR-DACH), pilot na jednom velikom jeziku prije ostalih.
- Nakon upisa: čarobnjak Duel i Skretnica, korak Izdanja pa korak Skretnica (osvježenje `weiche_fragen`).
- Uzorak: `_tmp/duel_152/` (`gen.py`, `pr.py`, `var.py`, `tr.py`), `_tmp/duel_jezici/` (`prevedi.py`, `provjera.py`).

## Podsprintovi

| # | Što | Tko | Uvjet |
|---|---|---|---|
| 97-00 | (po odluci O6) ed_03 nacionalna pitanja: `meta.schwierigkeit` po rangu unutar razine i područja → više dana iz postojećeg sadržaja, bez novih pitanja | skripta + SQL | „da“ |
| 97-01 | Provjera koda: igra s izvorom na dva izdanja (`igre.quellen`, `igra_razine`, `admin_igra_spremnost`, `admin_liga_izvori`, `admin_liga_odobri`, Edge `tag_fragen_izvor`, `zajednicki_plan_erzeugen`, čarobnjaci); izdanje `04` + grupe | Claude | odluka O2 |
| 97-02 | Alat `tools/izdanje/` iz postojećih `_tmp/` alata; odabir po matrici; registar iz baze | Claude | – |
| 97-03 | Oznake tema za registar (≈ 9.250 pitanja) | Haiku Batch | procjena + „da“ |
| 97-04 | Banka tema: KO, IR predložak, nac predložak | Sonnet | dogovor o Sonnetu (O5) |
| 97-05 | KO ed_04: pitanja → pregled → dugi rep → poznatost → odabir 168 | Haiku Batch + Sonnet | procjena + „da“ |
| 97-06 | IR ed_04, liga po liga (redoslijed O1) | Haiku Batch + Sonnet | procjena + „da“ |
| 97-07 | nac ed_04, zemlja po zemlja (redoslijed O1); vlastite teme zemlje | Haiku Batch + Sonnet | procjena + „da“ |
| 97-08 | Prijevodi: KO valovi, IR jezici liga, višejezične zemlje, varijante | Haiku Batch | procjena + „da“ po valu |
| 97-09 | Upis u bazu, provjere, razlikovne riječi, registar | Claude | – |
| 97-10 | Duel A (iz KO ed_04) | Haiku Batch | procjena + „da“ |
| 97-11 | Duel B („domaći duel“), pilot pa ostali jezici | Haiku Batch | procjena + „da“ |
| 97-12 | Objava: odobrenje, paketi, raspored, Skretnica | Kresimir, admin | – |
| 97-13 | Uputa `AA_Strategija/wie-weit-novo-izdanje-uputa.md` iz onoga što se u ed_04 pokazalo + redak u `CLAUDE.md` | Claude | nakon ed_04 |

## Kalendar

**ed_04 (prvi put, s izradom alata i banke):**

| Dan | Što |
|---|---|
| 1 | 97-01, 97-02, 97-03; banka tema (97-04); pilot jedne IR lige i jedne zemlje |
| 2 | pisanje svih igara prvog vala (Batch preko noći), strojna provjera, pregled |
| 3 | dugi rep KO i IR, poznatost, odabir po matrici |
| 4 | prijevodi (KO valovi, IR), duel A i B |
| 5 | upis, provjere, razlikovne riječi; odobrenje i paketi (Kresimir) |

**Svako sljedeće izdanje (banka i alati postoje):** 2–3 dana rada, pokrenuti najkasnije 5 dana prije nego što zadnja igra potroši prethodno izdanje.

| Kada | Što |
|---|---|
| T − 5 | registar iz baze, teme iz banke, pisanje (Batch) |
| T − 4 | pregled, dugi rep |
| T − 3 | poznatost, odabir, prijevodi |
| T − 2 | upis, duel |
| T − 1 | odobrenje, paketi, raspored (Kresimir) |
| T | prvi dan novog izdanja |

## Trošak (gruba procjena iz dosadašnjih računa – prije svakog slanja točna procjena)

| Stavka | Temelj | Procjena |
|---|---|---|
| Oznake tema za registar | – | ≈ 0,3 $ |
| Pisanje pitanja, svih 58 igara | IR ≈ 0,15–0,25 $ po ligi; nac 13 zemalja 0,24 $ | ≈ 6 $ |
| Poznatost KO + IR | 0,1–0,3 $ po ligi | ≈ 4 $ |
| Prijevod IR i višejezičnih zemalja | 0,2–0,5 $ po ligi | ≈ 5 $ |
| Prijevod KO (≈ 168 lista × ≈ 200 odgovora × 48 izvora) | IR-APEN: 0,21 $ za 17.400 prijevoda | ≈ 26 $ |
| Duel A | duel ed_03: ≈ 27 $ | ≈ 27 $ |
| Duel B | samo pisanje, bez prijevoda | ≈ 10 $ |
| **API ukupno, puno izdanje** | | **≈ 75–85 $** |

- Stvarni trošak prijevoda dosad je bio 1,5–3 × procjene (dugi popisi, razmišljanje troši izlaz).
- Sonnet (banka, pregled, dugi rep): agenti iz pretplate, najviše 20 odjednom; Sonnet u Batchu samo uz poseban dogovor
  (nac 13 zemalja u Batchu ≈ 4 $ → 45 zemalja ≈ 14 $).
- Promo kredit API-ja ističe **29. 12. 2026** – stanje uzeti s konzole, ne procjenjivati iz glave.
- Pravila ostaju: Batch samo Haiku, nijedan batch bez procjene i „da“ (iznimka u centima: IR dopune, odluka 17. 12.).

## Odluke Kresimira (17. 12. 2026)

| # | Odluka |
|---|---|
| O1 | **Prvo aktivne igre** (do kraja 17. 12. bit će ih puno). Redoslijed po zastupljenosti jezika: **engleski, njemački, francuski, španjolski, portugalski, talijanski**, zatim **hrvatski, srpski, bosanski, makedonski, slovenski, albanski**. |
| O2 | **ed_04 je posebno izdanje i ne miješa se s ed_03.** Ništa se ne dira u izvorima igara, paketima ni rasporedu ed_03. Kad ed_04 bude gotovo, Kresimir sam preslaže pakete po igrama. → 97-01 se svodi na izdanje `04` + grupe i provjeru da upis ed_04 ne mijenja ništa u igrama ed_03; brisanje paketa ed_03 kruga 2+ i izvor `04` u igri nisu dio izvedbe (korak 13 = Kresimir, kasnije). |
| O3 | **Svako izdanje na 20 dana** (ed_04 i sva sljedeća): 168 pitanja po igri. |
| O4 | **Sve igre otprilike 20 dana**, i male zemlje (nema smanjene matrice od 104). Gdje zemlja ne daje dovoljno dobrih tema, to se javlja s brojkom, ne rješava se slabim pitanjima. |
| O5 | **Sonnet iz pretplate** (agenti). |
| O6 | **Da – 97-00 IZVEDEN 17. 12.** (vidi „97-00 – izvedba“). |
| O7 | Disk: odlučuje se kad se zna stvarna veličina izdanja. Baza je 17. 12. 4,47 GB od 12 GB (admin, Sustav); po potrebi se opet povećava. |

### 97-00 – izvedba (17. 12. 2026)

- SQL `B_App/supabase/migrations/Done/20261217120000_sprint97_00_tezina_nac_ed03.sql`: svih **7.074** nacionalnih pitanja ed_03 (45 izvora)
  dobilo je `meta.schwierigkeit` rangom unutar izvora i područja, samo među nac pitanjima, u omjeru **5 : 2 : 1** (= dnevni paket; pogled
  ima 4 : 2 : 1). KO i IR nisu dirani; postojeći paketi nisu dirani – vrijedi za pakete koji se slože nakon toga.
- Primjer (odobrena pitanja, L / M / S): hr-HR 79/60/47 → 116/45/25; mk-MK 32/39/32 → 64/26/13.
- **Dani prvog kruga** (simulacija algoritma `pakete_erzeugen_jezik`, medijan 15 izvlačenja, samo odobrena pitanja):

| Izvor | prije | poslije | najslabije područje |
|---|---|---|---|
| mk-MK | 4 | 6 | 6 |
| sq-XK | 6 | 9 | 9 |
| de-AT, sl-SI | 9 | 10 | 10 |
| de-CH | 8 | 9 | 9 |
| sr-RS | 10 | 11 | 11 |
| de-DE, hr-HR, bs-BA, sr-ME | 10, 12, 6, 7 | isto | 10, 12, 6, 7 |

- **Pouka za ed_04:** nakon ispravka težine dane određuje **najslabije područje** (najmanje pitanja u jednom od 8 područja) – točno
  „dani = min po području“. Zato je matrica po području (21 po području) presudna, a ne ukupni broj pitanja.

### 97-01 – izvedba (17. 12. 2026)

SQL `B_App/supabase/migrations/Done/20261218010000_sprint97_01_izdanje_04.sql` (izveden):
- `katalog_editionen`: **`04` / `ed_04` sa statusom `u_pripremi`** (ne `aktiv`) – `igra_daten` i `spiel_daten_lesen` i dalje uzimaju grupe
  iz najvećeg izdanja sa statusom `aktiv` = 03.
- `katalog_gruppen`: 168 redaka kopija s `03` (kod, ober, naziv, područje).
- **„Vrata“ izdanja** – četiri funkcije koje su skupljale pitanja razine preko SVIH izdanja sada gledaju samo izdanja sa statusom `aktiv`:

| Funkcija | Što bi ed_04 bez vrata promijenio u igrama ed_03 |
|---|---|
| `admin_kontinent_izvori` (KO čarobnjak, „Složi igru“) | izvor po jeziku bira se po broju KO pitanja → ed_04 (168) bi istisnuo ed_03 (152) i upisao se u `igre.quellen` KO igre |
| `admin_liga_izvori` (IR / nac čarobnjak) | popis izvora dobio bi i red ed_04: koraci „izvori / odobrenje / igra“ crveni, „Odobri“ bi odobrio i ed_04, „Složi igru“ upisao ed_04 u `igre.quellen` |
| `zajednicki_plan_erzeugen` (KO plan) | zaliha šifri razine `ko` iz svih izdanja → odobrena ed_04 pitanja ušla bi u plan, a `zajednicki_paket` (izdanje iz igre = 03) pao bi s `zajednicko:fragen_fehlen` |
| `admin_razine_pregled` | broj pitanja / dana po razini zbrajao bi oba izdanja |

- Nova funkcija `admin_izdanje_status(izdanje, 'aktiv' | 'u_pripremi')` (samo admin, zapis u protokol) – uključenje ed_04 u igre je
  korak 13 (Kresimir); gumb u adminu još ne postoji (otvoreno, uz korak 13).
- Ostalo je već bilo po izvoru i izdanju iz `igre.quellen` i nije dirano: `pakete_erzeugen_jezik`, `raspored_naechstes_paket`,
  `admin_igra_spremnost`, `admin_pakete_neispravni`, `admin_bestand`, `admin_liga_odobri` (zadano izdanje), `tag_fragen_izvor` i Edge `fahrt`
  (izdanje iz `igre.quellen`), `zajednicki_paket`, pogled `katalog_fragen_spiel` (rang po izvoru i izdanju), `katalog_stufen_aktualisieren(izvor, izdanje)`.
  Šifre ed_04 su nove (KO 30–69, IR nastavak bloka, nac sljedeći NN), pa se kat_id ed_03 nigdje ne sudara.

**Provjera neutralnosti (mjereno u bazi):** otisak (md5) 85 izlaza za svih 20 aktivnih igara – `admin_liga_izvori`, `admin_igra_spremnost`,
`raspored_naechstes_paket`, `igra_daten → katalog_gruppen`, `admin_kontinent_izvori('KO-EU')`, `admin_razine_pregled`,
`spiel_daten_lesen → gruppen`, zaliha KO plana:
1. prije i poslije migracije: **85 / 85 isto**;
2. u transakciji koja se poništila, s **305 probnih ed_04 pitanja** (152 KO en-GB + 152 KO de-DE, odobrena; IR de-DACH; nac de-DE): **85 / 85
   isto** – jedina razlika je popis „mogući izvori“ u `admin_igra_spremnost` (ponuda odobrenih izvora u čarobnjaku, ne mijenja igru), a
   kontrolna zaliha KO plana BEZ vrata se promijenila (dokaz da je proba djelovala). EXPLAIN izmijenjenog KO upita: 1,5 ms, indeksi.

Pravilo za upis ed_04 (u alatu): `razina` se upisuje izričito – okidač `katalog_fragen_razina_auto` bi nove KO šifre (30+) inače označio kao
`nac:<zemlja izvora>`.

### 97-02 – izvedba (17. 12. 2026)

Alat **`B_App/tools/izdanje/`** (`izdanje.py`, `zajednicko.py`, `upute/`, `README.md`): `izdanje.py <ed> <razina> <igra> <korak>` za korake 1–11
(izvoz i matrica, pisanje, kandidati, strojna provjera s mrežom 2, paketi i spajanje za Sonnet pregled i dugi rep, poznatost, **odabir po
matrici**, simulacija dana, prijevod, SQL ≤ 1 MB, provjera baze) + `registar` i `oznake` (97-03). Batch samo uz `--da`.
- Odabir: 21 po području razvučeno po podgrupama, ≤ 3 kratke liste po području (20 po igri), rang lakoće (5 najpoznatijih) → 13 L / 5 M / 3 S
  u `meta.schwierigkeit`, nove šifre iz baze, ostatak u rezervu, manjak po području javlja se brojkom (O4).
- Simulacija generatora (Python preslika `pakete_erzeugen_jezik`) na ed_03 daje isto kao 97-00: hr-HR 12, mk-MK 6, de-DE 10 dana.
- Probni prolaz (nac HR, 186 probnih kandidata): mreža 2 izbacila sve kopije postojećih lista (preklapanje 1,0), šifre `GG.PP.HR02+`,
  SQL 5 datoteka ≤ 0,6 MB; probne datoteke obrisane, ništa nije upisano.
- **Registar** iz baze: `B_App/content/izdanja/registar/<igra>.tsv`, **58 igara, 9.241 pitanje** (KO 152, 12 IR, 45 zemalja), stupac
  `oznaka` prazan (puni 97-03). Izvoz traje ≈ 11 min (2 upita po igri, po izvoru i indeksu; vrijeme je pokretanje `npx`).

### 97-03 – izvedba (17. 12. 2026, „da“ Kresimir)

- Procjena 0,08 $ (114 zahtjeva po 120 pitanja). Batch `msgbatch_016LpMuhATFPkX59FFTZ4QQ5`: ulaz 0,90 M + izlaz 0,18 M tokena = **0,091 $**.
- Haiku je u dijelu izlaza izostavio šifru („03<TAB>oznaka“) – `oznake-spoji` tada uparuje po redoslijedu zahtjeva (kad se broj redaka
  poklapa). 242 retka (nac-GB, nac-XK, nac-BA) s preskočenim retkom poslana ponovno (`msgbatch_01FJSQrQbVaTiUToHsG4ZVwU`, **0,002 $**).
- **Ukupno 0,093 $. Svih 9.241 pitanja u 58 igara ima oznaku teme** (`content/izdanja/registar/<igra>.tsv`, stupac `oznaka`).
- Oznake su po igri (7.862 različite): ista tema u dvije igre ne mora imati iste riječi („Birds of prey“ / „birds of prey of Kosovo“), pa
  usporedba preko igara (banka tema 97-04) ide bez razlike velikih slova i sadržajno (Sonnet), ne kao točno podudaranje.

### Veličina u bazi (mjereno 17. 12. 2026)

| Dio | MB |
|---|---|
| Katalog ed_03 (sve razine): `katalog_antworten_text` 1.120, `katalog_antworten` 437, pitanja i tekstovi 21 | ≈ 1.580 |
| Duel ed_03 (274.309 pitanja = 36 % duela; udio u `duell_fragen`, `duell_optionen`, `duell_texte`, `inhalt_codes`) | ≈ 850 |
| **ed_03 ukupno** | **≈ 2,4–2,5 GB** |
| Duel ed_02 (492.392 pitanja, isti udio) – **u igri** (ed_02 i ed_03 `fertig` za sve skupine, `duell_izdanje_status`); ne arhivira se | ≈ 1.520 |

Kresimir 17. 12.: vrijednost je sadržaj na 35+ jezika; prostor je jeftin, pazi se na procesor → Sprint 98 (brže admin funkcije).

Duel stoji ≈ 3,1 KB po pitanju (4 opcije kao zasebni retci, tekst svake opcije po jeziku, šifra svake opcije u `inhalt_codes` –
3,07 mil. redaka). Odgovor liste kataloga ≈ 375 B po retku teksta (3,13 mil. redaka; KO liste su 1:1 u 48 izvora).
Procjena ed_04 iz toga: katalog ≈ 1,6 GB + duel (+10.000 × 42 skupine ≈ 420.000 pitanja) ≈ 1,3 GB → **≈ 2,9 GB**.

### Prijedlozi (izvorno)

| # | Pitanje | Prijedlog |
|---|---|---|
| O1 | **Opseg prvog vala**: svih 58 igara ili prvo aktivne (KO, 12 IR, 10 nacionalnih s igrom), ostalih 35 zemalja kad dobiju igru | prvo aktivne – oko pola posla |
| O2 | **ed_04 uz ed_03 ili umjesto njega** | uz: igra potroši ed_03, zatim ed_04; izvor igre dobiva i `04`; paketi ed_03 kruga 2+ se brišu |
| O3 | **Veličina i ritam**: 20 dana svakih 10 dana proizvodi dvostruko više nego što se troši | ed_04 na 20 dana (zaliha), zatim ≈ 100 pitanja po igri (12 dana) svakih 10 dana |
| O4 | **Male zemlje** (XK, MK, ME, LU, MT, IS …) teško daju 168 novih nacionalnih pitanja po izdanju | 104 pitanja (12 dana) |
| O5 | **Sonnet**: agenti iz pretplate ili Batch | pretplata; Batch samo ako tjedni limit ne dopušta |
| O6 | **97-00**: popraviti težinu ed_03 nacionalnih pitanja odmah (više dana bez novih pitanja; mijenja buduće pakete) | da, prije ed_04 – najjeftiniji dobitak |
| O7 | **Disk**: puno izdanje ≈ + 2,4 GB (katalog ≈ 1,6, duel ≈ 0,8); baza 4,6 od 12 GB | nakon ed_05 odlučiti: arhivirati najstarije izdanje ili proširiti disk |

### 97-04 – izvedba (17. 12. 2026, „pokreni 97-04“ Kresimir)

Banka: `B_App/content/izdanja/banka/` (`banka_ko.tsv`, `banka_ir.tsv` s `{REGION}`, `banka_nac.tsv` s `{COUNTRY}`; README).
- **Pisanje:** 24 Sonnet agenta (razina × područje), svaki ≈ 81 tema po podgrupama ed_04 uz popis postojećih oznaka iz registra (97-03)
  kao zabranu → 2.115 kandidata.
- **Pregled:** drugih 24 Sonnet agenta, kandidat po kandidat prema postojećim temama: ok 1.213, fix 160 (dopunjen `{REGION}`, izoštrene
  granice), drop 742 (isto što postoji ili preformulacija, duplikat u banci, preusko, stručno, ne pripada razini). Strojno još: 19 IR tema
  bez `{REGION}` (KO-tipa) i 17 istih tema u dva područja izbačeno.
- **Rezultat: 1.337 tema** – KO 524 (53–76 po području), IR 423 (29–79), nac 390 (30–64). Težina L : M : S ≈ 5 : 4 : 0,5 (procjena; teške se
  dobiju tek mjerenjem poznatosti, pa S nije presudan).
- **Kapacitet:** za ed_04 (21 po području) dostaje svugdje. Za sva 3 izdanja (63 po području i razini) KO dostaje osim geografie (53);
  **IR i nac nedostaje** u nekim područjima – IR geografie 29, natur 39, alltag 42, wissenschaft 43; nac alltag 30, kultur 43, sport 45.
  Dopuna banke prije ed_05 (drugi krug agenata samo za ta područja) – po dogovoru.

### 97-05 – priprema (17. 12. 2026)

Kresimir: manje teških tema je u redu (težina iz banke je ionako procjena).
- **Alat:** novi korak `teme` (`izdanje.py <ed> <razina> <igra> teme`) – 26 tema po području iz banke, krug po podgrupama, težina
  16 L / 6 M / 4 S koliko banka ima, `{REGION}` / `{COUNTRY}` zamijenjeni nazivom igre → `izvor/teme.json`, zapis u `banka/iskoristeno.tsv`
  (teme drugih izdanja se preskaču). `pisanje` s temama piše točno jedno pitanje po temi. Izvoz uzima nazive podgrupa na jeziku izvora
  (`gruppen_namen`), ne njemački.
- **KO ed_04:** izvoz (152 postojeća pitanja), 208 tema (8 × 26; S 0–3 po području), zahtjevi za pisanje spremni u
  `content/izdanja/ed_04/ko/ko/batch/` – 142 zahtjeva (po podgrupi), **nije poslano**.

**Procjena 97-05 (Haiku Batch; Sonnet agenti iz pretplate bez troška API-ja):**

| Korak | Što | Procjena | Realno (1,5–3 ×) |
|---|---|---|---|
| 3 pisanje | 208 pitanja s listama, en-GB | 0,14 $ | do 0,40 $ |
| 5, 6 pregled + dugi rep | ≈ 22 Sonnet agenta (paketi po 20) | – | – |
| 7 poznatost | ≈ 200 pitanja × ≈ 120 odgovora × 3 prolaza | ≈ 0,15 $ | do 0,45 $ |
| 9 prijevod | 168 pitanja u 48 KO izvora (svi osim en-GB) | ≈ 3 $ | do ≈ 8 $ |
| **Ukupno** | | **≈ 3,3 $** | **do ≈ 9 $** |

Prijevod je gotovo sav trošak; točnu procjenu daje alat nakon odabira (`prijevod` bez `--da`), prije slanja posebno pitati.

**Pisanje izvedeno (17. 12., „da“ Kresimir):** `msgbatch_012MnFeitBG4GLKd7VKeZ2iK`, ulaz 0,12 M + izlaz 0,44 M tokena = **0,117 $**.
208 kandidata → strojna provjera: **197 dalje** (20 sumnjivih u `pregled/sumnjivo.tsv`), 11 izbačeno (8 isto kao drugi kandidat, 3 isto kao
postojeće KO pitanje). Liste su kratke: medijan 29 odgovora (14–133), 102 pitanja ispod 30 – dugi rep (korak 6) je za KO nužan.

**Pregled, dugi rep, čišćenje (17. 12., Sonnet agenti iz pretplate):**
- Pregled (10 agenata): 197 → **177** (20 izbačeno; netočni odgovori maknuti, nekoliko novih raketa).
- Dugi rep (9 agenata): +23.643 odgovora. Agenti sami javljaju neujednačenu kakvoću (rubni, duplikati pod drugim imenom); dva su agenta
  pustila svoju skriptu čišćenja preko cijele mape `dugi_rep/izlaz` (samo neispravni retci i duplikati imena unutar datoteke – provjereno: svih
  177 datoteka postoji; prazne samo K0203_02 i K1804_01, jer su popisi prijestolnica i članica FIFA-e već bili potpuni).
- **Čišćenje dugog repa** (novi korak, 13 agenata, `ciscenje/`): svaki novi odgovor prema pitanju, granicama i osnovnom popisu – netočno,
  izvan pitanja, gotovo-duplikat, ne na engleskom → van. **Maknuto 4.638, ostaje 19.005.** Ukupno **25.021 odgovor**, medijan 108 po pitanju
  (25–543). Pouka: dugi rep Sonnet agenata bez drugog prolaza nije za igru (rijedak krivi odgovor donosi najviše km) – čišćenje ugraditi u alat.
- Poznatost pripremljena: 621 zahtjev (3 prolaza), procjena **0,15 $** (realno do 0,45 $). Prijevod s ovim duljinama: ≈ 0,11 $ po jeziku ×
  48 izvora ≈ **5 $** (realno do ≈ 12 $) – točna procjena nakon odabira.

**Poznatost i odabir (17. 12., „da“ Kresimir):** `msgbatch_01SwGRaCdvA8N5qZLy8sWBmk`, ulaz 0,91 M + izlaz 0,39 M = **0,143 $**
(4 zahtjeva prekinuta na max_tokens – 129 odgovora bez procjene, pv iz stupnja 1–5). Ukupno 97-05 dosad **0,259 $**.
- Odabir po matrici: **167 pitanja** (104 L / 40 M / 23 S), **24.467 odgovora**, šifre od `01.01.30`; 10 u rezervi; **manjak geografie 1** (O4:
  javlja se brojkom). Simulacija: **20 dana** (medijan 15 izvlačenja).
- Prijevod pripremljen: 1.344 zahtjeva (48 izvora × 28 paketa po 6 pitanja), ≈ 10,6 M ulaz + ≈ 16,9 M izlaz tokena = **≈ 4,75 $**
  (realno do ≈ 10 $), **nije poslano**.

**Prijevod (17. 12., „da“ Kresimir):** `msgbatch_01Y2QDZj18fuS8Uqyh43wq4E`, ulaz 17,1 M + izlaz 31,8 M = **8,80 $** (1,85 × procjene; razmišljanje
troši izlaz). Dio paketa od 6 pitanja prekinut na max_tokens (32k): po jeziku 0–34 pitanja bez prijevoda i 0–1.515 odgovora bez prijevoda
(najviše es, ru, ars, de, cos). „prijevod = izvor“ 1–57 % (latinica ≈ 45 %, ćirilica / gruzijski / armenski 1–9 %; en varijante 88–99 %).
- Novi korak **`prijevod-dopuna`**: samo ono što fali, jedno pitanje po zahtjevu (najviše 120 odgovora), uputa jezika iz prvog slanja;
  `prijevod-spoji` sada nadopunjuje odgovore istog pitanja. Pripremljeno 1.347 zahtjeva, 116.170 odgovora (≈ 10 % prijevoda) ≈ **0,63 $** (realno ≈ 1–1,5 $, po omjeru prvog slanja), **nije poslano**.
- Pouka: za KO s dugim listama (≈ 145 odgovora) paket = 2–3 pitanja, ne 6.
- **Dopuna (17. 12., „da“ Kresimir):** `msgbatch_01X6HNE7dfBpRBNzFpBhjWBb`, ulaz 2,1 M + izlaz 5,0 M = **1,36 $** (2,2 × procjene).
  Nakon `prijevod-spoji`: **svih 48 jezika 167 / 167 pitanja, 0 odgovora bez prijevoda.** „Pismo krivo“: posuđenice u latinici (Saint/San…,
  emoji, smartphone, supercar, boy bands) – ispravno; ispravljeno ručno samo mk 13.06.30 „суперheroj“ → „суперхерој“ (u final/mk.json –
  ponovni `prijevod-spoji` bi to pregazio). Ukupno 97-05 KO: **10,41 $** Batch (pisanje 0,12 + poznatost 0,14 + prijevod 10,16).

## Zamke (iz dosadašnjih pouka)

- Haiku bez strogih uputa piše pitanja za jednu zemlju i male zatvorene skupove, a liste prekida rano; izmišlja činjenice pri prilagodbi.
- Haiku 5.5: **poznatost bez razmišljanja** (inače prazan izlaz), **prijevod s razmišljanjem** (`effort: low`; inače ostavlja jezik izvora).
- Prijevod zna vratiti cijeli paket neprevedeno, 4 stupca ili susjedni jezik (lv → švedski, hy / ka → latinica ili ćirilica, mk ← srpski).
- `custom_id` samo `[a-zA-Z0-9_-]{1,64}` – točke u šiframa zamijeniti.
- Duplikati uvijek prema **svježem izvozu baze**, ne prema starom izvozu na disku.
- Aliase postojećim odgovorima ne dodavati automatski (podudaranje daje krive).
- Sonnet izlaz ne upisivati bez pregleda; agenti pišu samo alatom Write, svaki u svoje datoteke.
- Veliki upisi izvor po izvor; pratiti disk; nakon velikih UPDATE-a `VACUUM`.
- Odgovori za Europu i obje Amerike – pregled ne izbacuje pojmove iz drugih dijelova svijeta.
- Nova pitanja ne smiju ponoviti A pitanja predloška; nove teme zemlje ne smiju ponoviti predložak.

## Sljedeća izdanja (ed_05, ed_06 …)

Ponavlja se: koraci 1–13 i podsprintovi 05–12 s novim brojem izdanja (`ed_05` → podsprintovi u istom dokumentu ili `97-xx` po izdanju –
kako Kresimir odluči). Ne ponavlja se: 97-01, 97-02, 97-03 (registar se samo dopunjuje), 97-04 (banka pokriva 3 izdanja; nova banka kod ed_07).

Po izdanju se mijenja samo:
- broj izdanja i blok šifri (sljedeći slobodni brojevi);
- dio banke tema koji se uzima;
- veličina (O3) i popis igara (nove igre ulaze s punom matricom);
- rezerva iz prethodnog izdanja (kandidati koji su prošli pregled, a nisu stali u matricu) ulazi prva.

Mjerilo uspjeha izdanja (upit nakon generiranja paketa): **dana u prvom krugu po izvoru** = planirani broj dana ± 1.

**97-06 IR ed_04 – pisanje (17. 12., „da“ Kresimir):** 12 liga × 208 tema (banka IR, `{REGION}` = naziv regije), 129 zahtjeva po ligi,
12 batcheva, ukupno **1,54 $** (procjena 1,70 $). Nakon strojne provjere 158–186 pitanja po ligi (ukupno 2.100), medijan 13–23 odgovora.
Ispravak alata: `igra_cfg` je zvao `karta_laender` (uloga samo za čitanje nema pravo) – upit bi dobio „Europe and the Americas“ bez zemalja;
sada zemlje iz `ir_regije.dijelovi`, a bez regije alat staje. Teme nisu razvrstane A / B / VAN po ligi – nepripadne izbacuje pregled.

**97-06 IR ed_04 – pregled, dugi rep, čišćenje (17. 12., Sonnet agenti iz pretplate):**
- **Ispravak glagola:** Haiku je u svim ligama prepisao engleski „Name“ (10–130 pitanja po ligi) i napisao 6 pitanja na njemačkom –
  ručno zamijenjeno glagolom lige (Cita, Noem, Nenne, Navedi, Cite, Nombra, Numește, Nämn, Wymień, Adını çək, TR „… söyle.“); `upute/pisanje.md` pravilo 4 dopunjeno.
- **Pregled** (12 agenata): 1.801 pitanje ostaje (BRIT 150, DACH 138, FR 154, IBER 158, APEN 173, EXYU 150, BENELUX 134, V4 141, NORD 106, JIE 164, ISTOK 113, TR 130).
- **Dugi rep** (91 paket, 43 agenta u dva vala): 76.296 novih odgovora. Agenti su pisali Bash heredocima i nekoliko ih je „čistilo“ cijelu mapu `izlaz`
  (samo duplikati imena) – u drugom valu zabranjeno u uputi. 60 redaka popravljeno (stupanj u sredini, naziv = samo znak → alias).
- **Čišćenje** (48 paketa, 48 agenata, `ir-*/ciscenje/`, skripta `ir/cisti_ir.py gradi|primijeni`, aliasi prikazani da se vide spojeni pojmovi):
  **maknuto 9.479, ostaje 66.817** novih. BENELUX K1106_02 agent preskočio – pregledao Claude (47 parfemskih kuća, sve ostaju).
  Ukupno **101.655 odgovora**, medijan po ligi: BRIT 70, FR 63, NORD 59, DACH 58, TR 57, BENELUX 56, V4 55, APEN 53, IBER 52, JIE 44, EXYU 41, ISTOK 36.
  `kandidati/dopunjeno.json` (prije čišćenja: `dopunjeno.json.prije_ciscenja`).
- **Dalje:** poznatost (Haiku Batch, procjena + „da“), odabir, simulacija, prijevod na dodatne jezike (procjena + „da“), SQL, provjera baze, VACUUM (ANALYZE).


**97-07 nac ed_04 – dugi rep i čišćenje (19. 12. 2026):**
- **Način rada:** ujutro „sve iz pretplate“ (Sonnet agenti: dugi rep 4 po zemlji, čišćenje 1 agent po paketu od ≈ 1.900 novih odgovora,
  `nac/cisti_nac.py gradi|primijeni`); popodne Kresimir: **Haiku na Batch API, Sonnet iz pretplate samo kad treba** (štedjeti pretplatu).
  Novi alat `nac/batch_cisti.py posalji|stanje|preuzmi ISO … [--nedostaju] [--da]` – jedan zahtjev po pitanju, rezultat
  `nac-XX/ciscenje/izlaz_batch.json`, zatim `cisti_nac.py primijeni XX`. **Pouka:** Haiku 5.5 troši izlaz i na razmišljanje –
  s `max_tokens 2000` ≈ 550 / 1.538 pitanja bez odgovora (baš velike liste); s 12.000 sve prošlo. Haiku izbacuje 20–30 % (kao Sonnet).
- **Dugi rep spojen i očišćen (35 lige), novih odgovora ostaje:** DE 8.908, AT 10.218, CH 6.395, BE 6.259, FR 9.998, GB 12.467, PT 6.764,
  IT 10.828, ES 8.019, HR 6.486, BA 4.745, RS 5.802, MK 3.269, SI 4.083, XK 4.132, AL 4.855, ME 4.913, NL 7.822, DK 6.526, IE 6.996,
  LT 4.083, EE 4.934, FI 4.446, LV 4.406, NO 7.044, BG 3.903, SE 5.499, CZ 6.911, GR 4.478, SK 5.550 (Sonnet čišćenje);
  AM 1.886, AZ 3.083, PL 5.970, RO 4.690, MD 6.105, UA 3.943, HU 4.196 (Haiku Batch čišćenje, ≈ 1,2 $ po tarifi alata).
- **Spojeno, čišćenje NIJE pokrenuto:** GE 2.611, TR 6.811, IS 8.933, MT 8.214 novih (Haiku Batch procjena ≈ 0,36 $ – čeka „da“).
- **LU:** dugi rep nije napisan (11 paketa u `nac-LU/dugi_rep/`, 0 izlaza).
- Ništa u bazi. **Dalje:** čišćenje GE/TR/IS/MT, LU dugi rep, zatim `odabir --po-podrucju 24` + simulacija (cilj ≥ 20 dana u svim ligama),
  dopune gdje fali, prijevod višejezičnih (CH, BE, LU, MT …), SQL (≤ 1 MB, freigabe=false), provjera-baze, VACUUM (ANALYZE).

**97-07 nac ed_04 – završetak sadržaja (22. 12. 2026):**
- **Sve 42 nacionalne lige imaju konačan odabir** (`nac-XX/final/`): 7.838 pitanja, 358.963 odgovora (417.178 tekstova s prijevodima). Simulacija najgoreg
  od 50 izvlačenja: ≥ 20 dana u svim ligama, osim ME 19 (medijan 20).
- **Čišćenje:** GE, TR, IS, MT, LU (Haiku Batch). LU dugi rep: 4 Sonnet agenta, 217 pitanja.
- **Novi odabir `odabir --duge-prvo`** (`izdanje.py`): duge liste prve, kratke (≤ 12 odgovora) samo u područja s manjkom, isprobava 21–27 po području i
  12–24 kratkih lista; pitanja s manje od 5 odgovora idu u rezervu. Pola liga ispod 20 dana riješeno je samo time.
- **Dopuna 4** (`nac-XX/dopuna4/`, uputa `nac/DOPUNA4_UPUTA.md`): MK SI XK EE LT LV BG HU SK AM AZ GE AL RS – 52 nove široke teme u `banka_nac.tsv`
  (sport, kultura), Haiku pisanje, 9 Sonnet agenata (pregled + dugi rep u jednom prolazu), Haiku čišćenje; +505 pitanja u kandidatima.
  Pouka: teme čiji su odgovori rečenice („što roditelji govore“) ne valjaju – unos se ne može prepoznati.
- **Prijevod:** BE fr/de, CH chf/chi, LU de/fr, MT mt potpun; `nac/ispravci_prijevoda.py` (nakon svakog `prijevod-spoji`): isti početni glagol, pitanja o
  riječima jezika zadržavaju izvorne odgovore. `nac/ujednaci_glagol.py`: jednina glagola.
- Trošak 22. 12.: 2,11 $ (Batch).
- **U BAZI 22. 12. (Kresimir pokrenuo `B_App/tools/izdanje/izvedi_sql.ps1`):** 362 datoteke `20261222*_ed04_nac_*.sql` u `Done/`, `freigabe = false`. Provjera svih
  42 liga prema `final/`: 7.838 pitanja, 358.963 odgovora, 417.178 tekstova odgovora, bez neslaganja. Registar svih 42 nac igara osvježen.
- **Dalje (Kresimir):** odobrenje, `admin_izdanje_status('04', 'aktiv')`, objava kroz čarobnjake KO / IR / nac.

**97-10 / 97-11 duel ed_04 – početak (22. 12. 2026):**
- **Odluke (Kresimir):** duel je živi bazen (ed_02 i ed_03 ostaju, ed_04 dodaje paket); KO pitanja jednom na engleskom pa 1:1 na sve jezike; IR jednom po regiji pa
  na jezike regije; nacionalna samo u paket svoje zemlje. Ništa se ne isključuje: pitanje s greškom se popravlja. Zamjenjuje plan B „pisanje posebno po jeziku“.
- Alat `B_App/tools/izdanje/duel.py`, upute `upute/duel.md`, skill `sadrzaj-duel`. Isprobano na izmišljenim odgovorima; u Batch ništa nije poslano.
- KO: 167 lista, 8.725 ciljeva (pv ≥ 10.400), 300 zahtjeva, procjena pisanja 0,89 $. Čeka „da“.
- Procjena cijelog paketa: KO ≈ 32 $, IR ≈ 13 $, nacionalna ≈ 13 $ (IR i nac uz najviše 15 ciljeva po pitanju).
- Otvoreno: 99-05 (Skretnica čita oznake); zemlje bez vlastitog paketa (BE, IE, ME, MD, AL, XK) – prijedlog: zajednički paket, zemlja piše u pitanju.

### Duel KO, engleski izvornik (22. 12. 2026.) – GOTOV na disku, nije u bazi

`B_App/content/izdanja/ed_04/duel/ko/gotovo_en-GB.json`: 8.497 pitanja (228 odgovora preskočeno, činjenica nije bila sigurna). Tri uvjerljiva distraktora ima 8.223 pitanja.
Provjera: Sonnet pregled, slijepo rješavanje (8.471 od 8.472 kao ključ), sporna ispravljena. Sljedeće: prijevod iz pretplate, jezik po jezik (prvo jedan, izmjeriti limit), zatim SQL, IR i nacionalni dio.
Otvoreno: BE, IE, ME, MD, AL i XK nemaju svoj duel paket (prijedlog: zajednički jezični paket, zemlja uvijek u pitanju).

## Njemački duel KO (22. 12.)
Engleski izvor zaključen nakon potpunog pregleda objašnjenja (623 ispravljena, oko 40 pitanja). Njemački: 8.497/8.497 prevedeno, Sonnet pregled ispravio 1.971 pitanje (`ed_04/duel/ko/prijevod/final/de.json`); slijepa provjera u tijeku. Ništa još nije u bazi. Tjedni limit 3 % → 5 % (njemački + pregled engleskog). Dalje: ostali jezici istim postupkom.

## Duel KO, ostali jezici (22. 12., navečer)
- **Na disku, prevedeno i pregledano (svaki 8.497):** de, hr, sl, pl, fr, es, it, pt, nl, sk, cs (`ed_04/duel/ko/prijevod/final/<j>.json`). U bazi još ništa.
- **U tijeku:** hu, ro, bg, el. **Pripremljeni:** tr, uk, ru, da, sv, nb, fi, is, ga, mt, lb, et, lv, lt, az, hy, ka, mk, sq. **Na kraju prilagodbom:** sr, bs (hr), at, chd (de), chf (fr), chi (it), us, au, cae (en).
- **Izvor se popravlja usput** iz nalaza svakog jezika; popis svih promjena: `prijevod/kasne_izmjene.txt` (22. 12.: 123 pitanja). Prije upisa svaki gotov jezik mora proći **zadnji krug** po `upute/duel_kasne_izmjene.md`.
- Nakon toga SQL (en-GB + jezici, `weiche`, `weiche_grund`, status izdanja), pokreće Kresimir. Zatim IR duel i nacionalni dio.

## IR i nacionalna izvan Europe (27. 12. 2026.)
- **IR, 11 regija** (US 6, CA 3, AU 2), po 192 pitanja, 371.734 odgovora, iz pretplate. **U bazi i provjereno 10** (pitanja, odgovori i tekstovi po jeziku jednaki popisima, `freigabe = false`, registar osvježen). AU-SW (330500, 24 datoteke) čeka upis.
- **Nacionalna US, CA, AU, MX** (Haiku Batch, Sonnet pregled): US 192 pitanja / 15.479 odgovora, CA 192 / 12.513 (cae + caf), AU 189 / 10.109, MX 192 / 9.784. Simulacija 24 / 24 / 23 / 24 dana. SQL `20261227340100`–`340400` (44 datoteke) provjeren, čeka upis. Trošak Batcha 4,09 $.
- Upis: `izvedi_sql.ps1 -Uzorak "202612273*.sql"` (68 datoteka), zatim provjera baze i registar (`ir AU-SW`, `nac US CA AU MX`).
- **Dalje:** IR Meksiko i Srednja Amerika (IR-MXCA). Ostatak Latinske Amerike čeka, bez Brazila. Javno otvaranje igre: 1. 1. 2027. (ispravak 28. 12.: to nije zabrana uključivanja).

## 27. 12. 2026 – IR-MXCA (Meksiko i Srednja Amerika) spremna za upis
- SAD, Kanada, Australija: svih 11 IR regija i nacionalna pitanja US/CA/AU/MX **u bazi**, provjereno prema popisima, `freigabe` 0, registar osvježen.
- IR-MXCA: 192 pitanja, 25.089 odgovora (mxs), 24 dana bez ponavljanja; cijelo iz pretplate (Sonnet). Izbačena 2 pitanja (luke ili plovila; dobitnici Latin Grammyja). Dodatni pregled točnosti izbacio 575 odgovora.
- SQL: `20261227350100_ed04_ir_mxca_*.sql` (17), upis radi Kresimir. Poslije upisa: provjera baze, `izdanje.py registar ir MXCA`.
- Alat: `zadnji_pregled.py gradi|primijeni <R> --ir` (dodatni pregled i za IR regije). Regija bez zapisa u `lokalne_igre.json`: dodati ga (jezik, opis, zemlje, `opseg`, `glagol`) prije koraka `plan`.
- Provjereno po znanju modela, ne na internetu; najslabija mjesta su rijetka brda, rijeke, špilje i mali muzeji Srednje Amerike.
- Sljedeće: IR-KARIB, IR-ANDI, IR-KONUS (bez Brazila).

## 27. 12. 2026 – duel za SAD, Kanadu, Meksiko i Australiju
- IR-MXCA je u bazi i provjerena (192 / 25.089), registar osvježen.
- Iz 16 listi (nac US/CA/AU/MX + 12 IR regija, `--po 15`) napisano, pregledano, slijepo riješeno i zaključano 43.549 pitanja (`duel/<mapa>/gotovo.json`), sve iz pretplate (Sonnet, oko 17 % tjednog limita).
- Za bazu 41.914: us 18.073, cae 8.079, au 7.778, mxs 5.281, caf 2.703. Izostavljeno: ponavljanja (`duel/svijet_izostavljeno.json`) i 12 pitanja s prostim riječima ili novijim tragedijama (`duel/svijet_zakrpa.json`).
- SQL: `20261228110000_ed04_duel_svijet_*` (31, neaktivno) + `20261228100000_ed04_ispravci_odgovora.sql` (uvredljivi i krivi nazivi u listama). Upis pokreće Kresimir; poslije: provjera baze.
- Alati: `duel_svijet_sql.py`, `duel_ir_zakljucaj.py <mape>`, `SVOJ_JEZIK` / `DUEL_REZERVA` u `duel.py`.
- **Otvoreno (odluka Kresimira):** `duel_jezik` šalje mxs → es i caf → fr, pa nova meksička i quebečka pitanja nitko ne vidi dok ti jezici ne dobiju svoj duel. Prijedlog: vlastiti duel, dopunjen varijantom 8.497 zajedničkih pitanja ed_04 (es → mxs, fr → caf).

## 27. 12. 2026 – Dopuna ed_03 na 20 dana: KO Europe U BAZI

Odluka 27. 12.: svako izdanje u svakoj igri najmanje 20 dana bez ponavljanja (20 aktivnih pitanja u svakom od 8 područja). Mjerenje: `A_Doku/AC_Sprint/MJERENJE_2026-12-27_dana_po_igri.md`.

- **KO ed_03: 152 → 164 pitanja.** Novih 12: geografie 9, natur 2, offen 1. Ponovljeno mjerenje (de-DE, en-GB, hr-HR): alltag 21, essen 21, geografie 20, kultur 21, natur 20, offen 20, sport 20, wissenschaft 21 → **20 dana**.
- Nova pitanja (šifra, engleski izvornik, odgovora): 01.04.32 poluotok (392), 01.04.33 pustinja (201), 01.06.30 poznata ulica ili trg (596), 02.03.31 glavni grad u Aziji, Africi ili Oceaniji (128), 02.05.31 vulkan (703), 02.06.31 država u Africi (54), 04.06.30 vodopad (474), 05.04.31 poznata crkva ili katedrala (966), 05.04.32 poznati dvorac ili palača (793), 05.05.30 more (116), 20.03.32 ptica grabljivica (265), 23.02.31 carstvo ili veliko kraljevstvo iz povijesti (368). Ukupno 5.056 odgovora, po 2 rakete. Nijedna tema nije u ed_03 ni ed_04 (registar i `provjera`).
- **Sve iz pretplate, bez Batcha:** pisanje i dugi rep Sonnet agenti, čišćenje i poznatost agenti, prijevod 36 jezika × 5 Sonnet agenata (180 agenata, oko 120 tis. tokena svaki; najviše 64 odjednom), 15 varijanti kopijom (at, chd, chf, bef, caf, chi, us, au, cae, ars, cls, cos, mxs, pes, ves).
- **Baza:** 298 datoteka `20261227170620_ed03_ko_*.sql` izvedeno i u `Done/`. 49 izvora × 12 pitanja = 588, 247.744 odgovora, 624 teksta pitanja, 262.912 tekstova odgovora (52 para izvor + jezik). Provjera po izvoru i jeziku prema `final/` (broj, zbroj pv, md5 naziva i pitanja): **0 razlika**, `freigabe = false` svugdje. Registar `ko.tsv` osvježen (331 = 164 + 167).
- **Težina:** svih 12 upisano kao `schwer` (`meta.schwierigkeit`), jer je de-DE imao samo 8 teških. Po procjeni poznatosti pitanja su laka do srednja; mijenja se u adminu. Stanje po pravilu 1 + 2 + 5: de-DE 20 dana (20 teških, 40 srednjih, 104 laka), en-GB 18 (92 laka), hr-HR 13 (13 teških). Težina starih pitanja je po izvoru različita (`katalog_stufen`), pa broj dana po težini nije isti na svim izvorima.
- `20261227170620_ed03_ko_299_stufen.sql` **nije izveden** (preračunao bi težinu svih ed_03 pitanja na 49 izvora, a nova nisu odobrena); leži u `B_App/content/izdanja/ed_03/ko/ko/dopuna/sql_neizvedeno/`.
- Radna mapa: `B_App/content/izdanja/ed_03/ko/ko/dopuna/` (`final/<jezik>.json`; skripte `prijevod.py`, `ispravci_prijevoda.py`, `dotjeraj.py`, `sql_provjera_dopuna.py`, `provjera_baze_dopuna.py`).
- Provjereno po znanju modela, ne na internetu. Prevoditelji su sami označili nesigurne nazive, najviše rijetke ptice grabljivice i manje poznate crkve, dvorce i vodopade na malim jezicima (mt, ga, sq, is, hy, ka); ti nazivi nisu posebno pregledani.
- **Dalje (Kresimir):** odobrenje 12 pitanja u čarobnjaku KO.
- **Pouka za skillove (nije upisana, izmjena skilla bila je blokirana):** KO prijevod iz pretplate = 5 Sonnet agenata po jeziku s datotekom zadatka, format `broj|naziv|drugi nazivi`; nakon `prijevod-spoji` uvijek `dotjeraj.py` (dvostruki nazivi su gotovo samo trgovi i dvorci istog imena), varijante tek nakon toga; `_stufen.sql` ne izvoditi dok pitanja nisu odobrena.

### Sljedeće: IR i nacionalne igre Europe (čeka Kresimirovu potvrdu)

Fali do 20 po području: **1.343** (IR 12 regija 137, nacionalne 42 zemlje 1.206; bez US, CA, AU). Rezerve ed_04 (`final/rezerva.json`, ≥ 5 odgovora, isto područje) pokrivaju 725, za pisanje ostaje oko 618 (IR ≈ 88, nacionalne ≈ 530, najviše alltag, sport, wissenschaft). Druga mogućnost: višak ed_04 iznad 20 po području.
- **Odluka 27. 12. (Krešimir): Meksiko i Quebec dobivaju svoj duel.** Varijanta 8.497 pitanja u izradi (`prijevod/mxs`, `prijevod/caf`). Veza `duel_jezik` prebacuje se tek kad su njihova pitanja uključena (čarobnjak Duel i Skretnica), inače bi ostali bez duela.

**Ispravak 27. 12.:** igre za SAD, Kanadu, Meksiko i Australiju još NE postoje (u bazi su samo jezici, pitanja, odgovori i duel), pa tamo nema igrača. Veza `duel_jezik` (mxs → mxs, caf → caf) dio je otvaranja tih igara: najprije uključiti duel pitanja, zatim prebaciti vezu, pa otvoriti igru.

### Vlastiti duel za Meksiko i Quebec (27. 12. 2026.)
- Zajedničkih 8.497 pitanja prilagođeno: mxs 3.612, caf 1.670 promijenjenih blokova (iz pretplate, oko 3 % tjednog limita). SQL `20261228120000_ed04_duel_ko_{mxs,caf}_*`.
- 39 pitanja iz listi ponavljalo se sa zajedničkima i izostavljeno je (`duel/svijet_ponavlja_ko.json`).
- **Čeka upis, stanje koje baza mora imati:** us 18.073, cae 8.079, au 7.778, mxs 13.755, caf 11.184 = **58.869** novih ed_04 pitanja, sva neaktivna (cae, us i au uz to već imaju po 8.497 zajedničkih). 46 datoteka `202612281*.sql`, uključeni ispravci odgovora i jedan ispravak španjolskog teksta (marlin).
- Naslovi filmova i serija za Meksiko i Quebec su po znanju modela, bez weba.

## 27. 12. 2026 – Dopuna ed_03 na 20 dana: IR i nacionalne igre Europe, 1. dio (rezerve ed_04) U BAZI

Krešimir 27. 12.: „Da, prvo rezerve“ (IR i nacionalne igre Europe ulaze u dopunu; najprije rezerve ed_04, ostatak se piše).

- **Iz rezervi ed_04 uzeto 659 pitanja** u 54 igre (12 IR regija, 42 zemlje): 14.921 odgovor na jeziku izvora, 99 parova izvor + jezik, 23.112 tekstova odgovora. Uvjeti: ≥ 5 odgovora, isto područje, najviše 12 kratkih lista po igri, bez ponavljanja prema registru igre (isti tekst ili preklapanje 30 najpoznatijih odgovora ≥ 0,5; 0,3-0,5 pregledano ručno, 31 izbačeno ručno).
- **Baza:** 216 datoteka `20261227210000_ed03_{ir,nac}_*.sql` izvedeno i u `Done/`. Provjera po igri i jeziku prema `final/` (broj, zbroj pv, md5 naziva i pitanja): **0 razlika**, `freigabe = false`, po 2 rakete. 54 datoteke `_stufen.sql` **nisu izvedene** (`B_App/content/izdanja/ed_03/dopuna_rezerve/sql_neizvedeno/`).
- **Jedno pitanje naknadno isključeno:** `01.04.226` (az-ISTOK, najviše planine Kavkaza) ponavlja ed_04 pitanje iste igre; `aktiv = false` (`Done/20261227213000_ed03_ir_istok_ponavljanje_van.sql`), izvađeno iz `final/` u `dopuna/izbaceno/`. Uzrok: registri IR regija nisu sadržavali ed_04. Naknadna provjera svih 660 prema `ed_04/…/final/`: samo to jedno.
- **Mjerenje nakon rezervi** (`dopuna_rezerve/mjerenje_nakon_rezervi.md`, upit `baza/mjerenje.sql`): IR-BENELUX je na 20 dana; ostale 53 igre još trebaju **684** pitanja (IR 89, nacionalne 595). Najviše fali wissenschaft (≈ 320) i sport (≈ 190), zatim alltag, natur, geografie.
- Prijevod za 15 igara s više jezika: 40 Sonnet agenata iz pretplate (245 pitanja, 7.869 odgovora, oko 90 tis. tokena po agentu). Pet varijanti kopijom (chi = it, at i chd = de, chf = fr).
- Ispravljeni krivi drugi nazivi u izvoru ed_04 koje su našli prevoditelji (Boris kao drugi naziv Arkadija Strugackog, Heilige Stede, Hallerbos, Odiliapeel, gume s čavlima): samo u dopuni ed_03, `dopuna_rezerve/ispravci.py`. **Isti nazivi su i dalje krivi u ed_04.**
- Radna mapa: `B_App/content/izdanja/ed_03/dopuna_rezerve/` (`odaberi.py`, `van_rucno.json`, `glagoli.py`, `prijevod_rez.py`, `dotjeraj_rez.py`, `provjeri_final.py`, `sql_provjera_rez.py`, `provjera_baze_rez.py`, `odabir.json`); pitanja po igri u `ed_03/<ir|nac>/<igra>/dopuna/final/<jezik>.json`.
- **Pouke (izmjena skillova bila je blokirana, zato ovdje):** prije dopune osvježiti registar SVIH igara (IR registri su imali samo ed_03); rezerve ed_04 sadrže tematske dvojnike ispod praga 0,5, pa raspon 0,3-0,5 uvijek pročitati; teme čiji su odgovori rečenice (nezaboravni sportski trenuci) izbaciti i iz rezervi; početni glagol rezervi ujednačiti s ed_03 iste igre prije prijevoda.

## 27. 12. 2026 – Dopuna ed_03 na 20 dana: IR i nacionalne igre Europe, 2. dio (nova pitanja) U BAZI

**Stanje: sve 54 europske IR i nacionalne igre imaju u ed_03 najmanje 20 aktivnih pitanja u svakom od 8 područja = 20 dana.** Mjerenje nakon upisa: `B_App/content/izdanja/ed_03/dopuna_pisanje/mjerenje_nakon_dopune.md` (isti upit `dopuna_rezerve/baza/mjerenje.sql`). Po težini svaka igra ima najmanje 20 teških, 40 srednjih i 100 lakih. US, CA i AU ostaju za kasnije (8-9 dana).

- **Napisano i upisano 684 pitanja** u 53 igre (IR 11 regija 89, nacionalne 42 zemlje 595; IR-BENELUX je već bio na 20): wissenschaft 313, sport 176, alltag 67, natur 42, geografie 41, offen 29, kultur 14, essen 2. Odgovora na jeziku izvora 27.320 (IR 6.632, nacionalne 20.688), po 2 rakete, jedna kratka lista. Uzeto je točno koliko fali do 20; višak je rezerva.
- **Tijek (sve iz pretplate, bez Batcha):** teme po igri i području (banka + vlastite teme, `teme.py`, `teme2.py`) → pisanje Haiku agenti u dva vala (oko 150 agenata) → `pregled.py provjera` prema registru igre (ed_03 + ed_04): ostalo 1.110 kandidata → Sonnet pregled s dugim repom (118 agenata): 95 pitanja van, lista dopunjeno s 22.092 odgovora → odabir → za IR još pregled točnosti (14 Sonnet agenata) i poznatost (51 Haiku agent, 3 prolaza, medijan) → prijevod 15 igara s više jezika (38 Sonnet agenata, 23.200 prijevoda odgovora, 386 pitanja; pet varijanti kopijom) → `dotjeraj_rez.py`, `provjeri_final.py`.
- **Baza:** 215 datoteka `20261227230000_ed03_{ir,nac}_*.sql` + 5 datoteka `20261227233000_ed03_ir_apen_*.sql` (zamjena, vidi dolje) izvedeno i u `Done/`: 684 aktivna pitanja, 1.102 teksta pitanja, 27.320 odgovora, 53.044 teksta odgovora (95 parova izvor + jezik). Provjera po igri i jeziku prema `final/` (broj, zbroj pv, md5 naziva i pitanja, rakete): **0 razlika**, `freigabe = false`, `qa = '00'`. 54 datoteke `_stufen.sql` **nisu izvedene** (`dopuna_pisanje/sql_neizvedeno/`). Registri svih 53 igara osvježeni. Statistika tablica svježa (autoanalyze 27. 12.), `VACUUM` nije trebao.
- **Rezerva za ed_05:** 321 pregledano pitanje koje nije trebalo (nacionalne 286, IR 35) u `ed_03/<ir|nac>/<igra>/dopuna2/kandidati/rezerva.json`.
- **Što sam odlučio sam (za Kresimirov pogled):**
  - izbacio 9 pitanja čitanjem (`dopuna_pisanje/izbaceno_claude.json`): tema „grad na velikoj rijeci“ bez granice u četiri IR regije (NORD, BRIT, DACH, EXYU), tri granična u IR-IBER, jedno u IR-APEN i jedno kosovsko koje ponavlja 21.04.XK02;
  - **IR-APEN, zamjena nakon upisa:** ista tema o rijeci ostala je u IR-APEN kao `01.01.91` (nije bilo drugog kandidata), a igra već ima `01.02.130` „veliki grad kroz koji teče rijeka“. Zato je `01.01.91` isključeno (`aktiv = false`, 126 odgovora ostaje u bazi neaktivno), a umjesto njega upisano `02.04.88` „Cita un golfo o uno stretto del Mar Mediterraneo.“ (77 odgovora, it + mt + en + chi). Pitanje i listu napisao sam ja, bez Sonnet pregleda; poznatost 3 Haiku prolaza. Skripta `dopuna_pisanje/zamjena_apen.py`. Prvi pokušaj (doline s imenom) odbačen jer ponavlja ed_04 `04.04.132` (`_arhiva/zamjena_dolina/`);
  - za Kosovo (natur) napisao jedno pitanje sam, bez Sonnet pregleda: `21.05.XK05` „Përmend një perime që rritet në kopshtin e shtëpisë në Kosovë.“ (28 odgovora);
  - IR-TR `24.01.92` (pisci romana i priča): pregled je tražio izbacivanje, ponovljeni pregled s napomenom ga je zadržao;
  - granični slučajevi ponavljanja koji su ostali: MD parkovi i rezervati prema šumskim područjima (0,50), MK proizvodi sa sela prema voću (0,57);
  - početni glagol ujednačen s ed_03 iste igre (AL „Përmend“, SI „Naštej“);
  - IR-TR `13.03.254` (TV voditelji): po poznatosti cijele regije na vrhu su njemački voditelji, turski su niže.
- **Nije provjereno na internetu:** sve je po znanju modela. Prevoditelji su sami označili nesigurne nazive (malteški nazivi lovnih ptica i stijena, latvijski i litavski oblici zemljopisnih imena, češki, slovački i mađarski oblici poljskih nizina, gruzijska i armenska transkripcija jezera i izvođača); ti nazivi nisu posebno pregledani.
- Radna mapa: `B_App/content/izdanja/ed_03/dopuna_pisanje/` (`pisanje.py`, `pregled.py`, `poznatost.py`, `odaberi2.py`, `odabir2.json`, dnevnici `sql_gradnja.log`, `upis.log`, `provjera_baze.log`, `registar.log`); pitanja po igri u `ed_03/<ir|nac>/<igra>/dopuna2/final/<jezik>.json`. Skripte iz `dopuna_rezerve/` rade i za ovaj val uz `DOPUNA_POD=dopuna2`.
- Potrošnja (procjena iz izvještaja agenata): Haiku oko 11 mil. tokena (pisanje 6, poznatost 5), Sonnet oko 16,5 mil. (pregled 12,5, prijevod 4).
- **Dalje (Kresimir):** odobrenje novih pitanja u čarobnjacima IR i nacionalnih liga; nakon odobrenja težina (`_stufen.sql` ili admin). Kad ed_03 bude odobren, višak iznad 20 po području seli u ed_05 (odluka 27. 12.).
- **Pouke (izmjena skillova bila je blokirana, zato ovdje):**
  - nacionalne teme sa svakodnevnim predmetima i pojavama („što je u sportskoj torbi“, „što se mjeri kod kuće“) prolaze pregled gotovo uvijek; teme s imenima (znanstvenici, sportaši male zemlje) Haiku puni izmišljenim ili stranim imenima, pa ih treba dati Sonnetu ili izbjeći;
  - prag ponavljanja 0,5 na kratkim listama izbacuje previše; koristiti 0,65 za automatsko izbacivanje, 0,5-0,65 označiti i pročitati;
  - agenti znaju krivo prepisati putanju izlaza ili pisati u susjednu mapu: nakon svakog vala prebrojiti datoteke po igri i potražiti zalutale; što fali, ponoviti jednim agentom;
  - Sonnet pregled s dugim repom u istom prolazu udvostruči liste (ovdje +22.092 odgovora na 1.015 pitanja);
  - IR tema bez zemljopisne granice („grad na velikoj rijeci“) nema kraja liste i ne valja;
  - temu koju pišem sam prije pisanja provjeriti u registru igre u SVIM područjima (doline su u ed_04 bile pod natur, ne geografie);
  - popis igara za petlju u Git Bashu pisati bez `\r` (Python na Windowsu piše CRLF), inače alat javlja „Nema izvora“.

## 27. 12. 2026 – Dopuna ed_03 na 20 dana: nac:US, nac:CA, nac:AU U BAZI

Krešimirov nalog 27. 12. („pošalji na dopunu i te tri igre“). Ista metoda kao za Europu: prvo rezerve ed_04, zatim nova pitanja samo za slaba područja, točno do 20.

| Igra | Prije | Rezerve ed_04 | Nova pitanja | Nakon | Dana |
|---|---:|---:|---:|---:|---:|
| nac:US | 152 (9 dana) | 22 (1.136 odg.) | 5 (401 odg.) | 179 | 20 |
| nac:AU | 145 (9 dana) | 9 (302 odg.) | 20 (789 odg.) | 174 | 20 |
| nac:CA | 136 (8 dana) | 24 (793 odg.) | 9 (579 odg.) | 169 | 20 |

- **Baza:** 24 datoteke izvedene i u `Done/`: `20261228010000_ed03_nac_{au,ca,us}_*.sql` (rezerve: 55 pitanja, 79 tekstova pitanja, 2.231 odgovor, 3.024 teksta odgovora) i `20261228020000_ed03_nac_{au,ca,us}_*.sql` (nova: 34 pitanja, 43 teksta pitanja, 1.769 odgovora, 2.348 tekstova odgovora). Sve `freigabe = false`, `qa = '00'`, po 2 rakete. Provjera baze prema `final/` po igri i jeziku: 0 razlika u oba dijela. 6 datoteka `_stufen.sql` **nije izvedeno** (`B_App/content/izdanja/ed_03/dopuna_svijet/sql_neizvedeno/`).
- **Mjerenje nakon upisa** (`dopuna_svijet/mjerenje_nakon_dopune.md`): sve tri igre imaju ≥ 20 u svakom području; po težini US 23 / 45 / 111, AU 22 / 44 / 108, CA 21 / 42 / 106 (teško / srednje / lako). Time svih 57 IR i nacionalnih igara ed_03 ima ≥ 20, uz KO Europe (164).
- **Kanada:** model Švicarske, isto pitanje i ista šifra na `cae` i `caf`. Prijevod na kanadski francuski 4 Sonnet agenta (33 pitanja, 1.372 odgovora), 0 bez prijevoda, 0 dvostrukih.
- **Radne mape:** rezerve `ed_03/nac/nac-<ISO>/dopuna/`, nova pitanja `…/dopuna2/`, zajedničko `ed_03/dopuna_svijet/` (teme, zadaci, odabir, prijevod, mjerenje). Skripte iz `dopuna_rezerve/` rade za ove tri igre uz `DOPUNA_SKUP=svijet` (stanje prije izmjene u `dopuna_rezerve/_arhiva/prije_svijet/`).
- **Pisanje:** 61 tema, 6 Haiku agenata; pregled 4 Sonnet agenta (55 pitanja; 0 izbačenih pitanja, 8 odgovora van, 1.469 dodanih). Drugog prolaza čišćenja nije bilo (kao ni kod europskih nacionalnih); svih 34 odabranih lista pročitao sam sam.
- **Rezerva za ed_05:** 21 pregledano pitanje (AU 10, CA 7, US 4) u `dopuna2/kandidati/rezerva.json`.
- **Što sam odlučio sam:**
  - 26 tema iz banke zamijenio vlastitima (AU 15, CA 9, US 2; `dopuna_svijet/vlastite_teme_svijet.json`), jer su ponavljale postojeća pitanja igre u drugoj podgrupi (glumci, prezimena, TV kanali, sveučilišta, izumi …) ili nisu imale smisla za zemlju (granični prijelazi Australije, „football“ u Kanadi);
  - izbacio 8 napisanih pitanja čitanjem (`dopuna_svijet/izbaceno_claude.json`, s razlogom): AU potresi i tuče, hrana za put autom, dječji stripovi, trgovine elektronikom; CA neboderi Toronta, regionalni kabelski operateri, poznate godine; US neboderi. Još dva je izbacila skripta (AU internet-operateri i sportski komentatori, isto kao ed_04);
  - tri australske liste napisao sam ja (Sonnet ih je pregledao kao i ostale): `22.06.AU02` osobe i životinje na novcu (Haiku je dao samo 3 odgovora), `16.03.AU02` radijski voditelji, `22.04.AU05` znanstvene i prirodoslovne TV emisije i voditelji;
  - iz `16.02.US02` (kratice u porukama) maknuo „WTF“;
  - u kanadskom prijevodu maknuo 4 kriva druga naziva (bouilloire, Toccata, briquet, poisson), u `cae` jedan („first triple axel“ uz Donalda Jacksona).
- **Pouke:**
  - teme iz banke za ove tri igre prije pisanja usporediti s CIJELIM registrom igre, ne samo s istom podgrupom: ed_03 i ed_04 zajedno već pokrivaju većinu općih tema, pa banka u istom području daje ponavljanja;
  - kad Haiku napiše vrlo kratku listu iz opreza (novac), bolje je da listu napiše Claude nego da se tema baci;
  - `prijevod_rez.py gradi` bez filtra po skupu složi zadatke i za tuđe igre; filtar je sada u skripti.
- **Nije provjereno:** točnost je po znanju modela, ne s interneta; nazive koje su prevoditelji označili nesigurnima (nekoliko alata i strojeva na francuskom, „fils“ umjesto „Jr.“) nisam posebno provjeravao; težina novih pitanja nije preračunata (`_stufen.sql`).
- **Potrošnja (pretplata, bez Batcha):** Haiku ≈ 0,66 mil. tokena (6 agenata), Sonnet ≈ 0,8 mil. (4 pregleda, 4 prijevoda).
- **Ostaje Krešimiru:** odobrenje u čarobnjacima nacionalnih liga US, CA i AU; težina nakon odobrenja.

## 27. 12. 2026 – nac:CA ed_03: 12 starih pitanja prevedeno na kanadski francuski (caf), U BAZI

Krešimirov nalog 27. 12. („Prevedi svih 12“, bez zamjene). 12 starih, odobrenih pitanja igre nac:CA nije imalo francuski tekst, pa je francuski imao 17 pitanja u području natur te po 19 u sport i offen.

- **Šifre:** `01.01.15`, `01.02.14`, `01.03.19`, `02.01.01`, `02.02.10`, `03.01.10`, `03.03.10`, `04.01.12`, `04.03.09`, `04.06.12`, `05.06.08`, `18.03.03`.
- **Upisano:** samo caf redci – 12 tekstova pitanja i 798 tekstova odgovora (svi odgovori, i 12 neaktivnih u `04.03.09`, da broj cae = caf). `pv` i `pv_quelle` prepisani iz cae. Datoteke `20261228030000_ed03_nac_ca_caf12_001/002` izvedene i u `Done/`.
- **Provjera baze:** svih 169 aktivnih pitanja nac:CA ima tekst pitanja na caf; odgovora cae 5.722 = caf 5.722 po svakom pitanju; francuski ima ≥ 20 u svakom od 8 područja (`B_App/content/izdanja/ed_03/dopuna_svijet/caf12/provjera_nakon.md`). Upisano = konačni popis (0 razlika); 798 cae redaka i `freigabe` / `aktiv` tih 12 pitanja nepromijenjeni.
- **Prijevod:** 3 Sonnet agenta iz pretplate (≈ 0,27 mil. tokena), pročitao sam svih 12 lista. Radna mapa `ed_03/dopuna_svijet/caf12/` (ulaz, izlaz agenata, `spoji.py`, `sql.py`, `rucno.json`).
- **Što sam odlučio sam:** `St. John's` ostaje naziv (uz „Saint-Jean de Terre-Neuve“ i „Saint-Jean“ kao druge nazive), jer je sam „Saint-Jean“ dvosmislen; kod dva jezera dodao uobičajeni francuski naziv („Lac des Deux Rivières“, „Grand Lac“); kodovi vozila i lanci hotela ostali su isti kao na engleskom; četiri para istog naziva u `04.03.09` (aktivan + neaktivan, npr. „Marée de vive-eau“) ostavljena su jer su takva i na engleskom.
- **Nije provjereno / nije napravljeno:** francuski nazivi manjih alpskih prijevoja i nekoliko riječi o plimi po znanju modela, ne s interneta; razlikovne riječi (`kurz`) za nove caf retke nisu složene (kao ni za ostale današnje upise – korak „Izdanje gotovo“ u čarobnjaku). Pitanja su odobrena, pa su francuski tekstovi odmah vidljivi u igri.
- **Pouka:** nakon dopune igre s dva jezika (CA, CH) provjeriti i STARA pitanja: broj pitanja s tekstom po jeziku i po području, ne samo nova.

## 27.–28. 12. 2026 – Latinska Amerika i Novi Zeland: 17 nacionalnih igara i IR-KARIB, IR-ANDI, IR-KONUS U BAZI

Krešimirov nalog 27. 12.: „pustaj sve redom i kad to sve bude gotovo treba raditi i duel pitanja“, uz odobrenje za SQL i Haiku Batch. Sve je upisano `freigabe = false`; igre (`igre`), odobrenje i objava su Krešimirovi. Javno otvaranje igre: 1. 1. 2027. (ispravak 28. 12.: to nije zabrana uključivanja).

**Nacionalne igre ed_04 (jedan jezik po igri):**

| Zemlja | Skupina | Jezik | Pitanja | Odgovora | Dana (najgore izvlačenje) |
|---|---|---|---|---|---|
| Argentina | es-AR | ars | 192 | 9.522 | 24 (24) |
| Čile | es-CL | cls | 167 | 8.046 | 20 (20) |
| Kolumbija | es-CO | cos | 192 | 8.690 | 24 (23) |
| Peru | es-PE | pes | 192 | 7.548 | 24 (23) |
| Venezuela | es-VE | ves | 192 | 7.518 | 24 (23) |
| Bolivija | es-BO | pes | 190 | 7.296 | 22 (22) |
| Ekvador | es-EC | cos | 192 | 7.738 | 23 (23) |
| Paragvaj | es-PY | ars | 190 | 6.423 | 21 (20) |
| Urugvaj | es-UY | ars | 168 | 7.226 | 20 (20) |
| Kuba | es-CU | es | 192 | 7.010 | 24 (24) |
| Kostarika | es-CR | mxs | 176 | 7.434 | 20 (20) |
| Gvatemala | es-GT | mxs | 192 | 7.155 | 23 (22) |
| Honduras | es-HN | mxs | 191 | 7.098 | 23 (23) |
| Nikaragva | es-NI | mxs | 176 | 6.685 | 20 (20) |
| Panama | es-PA | mxs | 168 | 6.447 | 20 (20) |
| Salvador | es-SV | mxs | 191 | 7.028 | 23 (23) |
| Novi Zeland | en-NZ | en | 192 | 9.646 | 24 (24) |

Ukupno 3.153 pitanja i 128.510 odgovora. SQL: `20261228211100` … `20261228212700_ed04_nac_<xx>_*` (135 datoteka, sve u `Done/`, uključujući `_stufen.sql`). Provjera baze po igri i razini: broj pitanja i odgovora = konačni popis, `freigabe` 0. Registri osvježeni.

**IR regije ed_04:** IR-KARIB (es-KARIB, jezik es) 192 pitanja / 24.570 odgovora; IR-ANDI (es-ANDI: cos, pes, ves) 192 / 32.561 po jeziku; IR-KONUS (es-KONUS: ars, cls) 192 / 31.124 po jeziku; svaka 24 dana. SQL `20261228200100`, `…200200`, `…200300_ed04_ir_*` (83 datoteke u `Done/`). Dodatni jezici regije (pes, ves, cls) su kopija 1:1, bez prijevoda.

**Tijek nacionalnih:** teme iz banke i `teme/nac_izvan_europe.txt` → Haiku Batch pisanje → Sonnet pregled (uputa `upute/pregled_latam.md`) → dopuna slabih područja (još 866 pitanja kroz isti put) → dugi rep Batchem (dva kruga, K i D pitanja) → Haiku čišćenje cijelih lista → odabir `--duge-prvo` → zadnji pregled točnosti (17 Sonnet agenata, po jedan po zemlji) → ponovni odabir → SQL.

**Trošak Batcha (stvarno, `batch/stanje.json`):** 15,02 $ za svih 17 zemalja (0,80–1,05 $ po zemlji). IR regije su rađene samo iz pretplate.

**Što sam odlučio sam:**
- zadnji pregled je maknuo 110–248 odgovora po zemlji (ukupno oko 2.800); vratio sam ono što je bilo prestrogo (KFC u Argentini, Walmart u Salvadoru, Costa del Este i Zona Libre u Panami, Cumbayá u Ekvadoru, Claudia Poll i Óscar Duarte u Kostarici);
- 20 pitanja izbačeno ručno (`kandidati/van_rucno.json`) jer su odgovori rečenice ili se ne mogu prepoznati: izgovori za nevježbanje, izgovori učenika, dio izgovora navijača, poslovi koji se obavljaju internetom, „Grad: nadimak“;
- iz lista maknuti prosti izrazi (dijelovi tijela, psovke, „Shithead“, „Ser un pájaro“ i slično), ukupno 45 odgovora;
- kad su liste nakon čišćenja pale među kratke pa je najgore izvlačenje palo ispod 20 dana (PY 17, SV 18, HN 19), dopisao sam odgovore iz vlastitog znanja: Salvador 24 liste (oko 130 odgovora), Honduras 3 liste, Paragvaj 3 liste; iz tri salvadorske liste maknuo krive odgovore (Juan Carlos Plata je Gvatemalac, Santa Tecla nije nadimak, Walter Ferretti);
- svako pitanje počinje s „Nombra“ / „Name“, 18 pitanja je dobilo točku na kraju.

**Pouke:**
- `--duge-prvo` je nužan: obični odabir je više zemalja ostavio ispod 20 dana zbog granice kratkih lista (najviše 3 po području, 20 ukupno);
- zadnji pregled smanji dio lista ispod 13 odgovora, pa nakon njega uvijek ponovno odabir i simulacija; gleda se najgore izvlačenje, ne medijan;
- pregledači izbacuju i poznate odgovore (ocjena 4–5): izbačeno s tom ocjenom pročitati prije primjene;
- teme „izgovor za …“ i „što se radi internetom“ Haiku piše kao rečenice; izbaciti ih već iz tema;
- naredba registra je `izdanje.py registar nac <ISO>` (ne `izdanje.py 04 nac <ISO> registar`);
- `provjera-baze` broji skupinu i izdanje bez razine: za es-AR, es-CL, es-CO, es-PE i es-VE pribraja i 167 pitanja kontinentalne igre, pa nacionalno treba brojati upitom po `razina`;
- `duel.py … izvor` čita liste iz baze: pokreće se tek kad je upis gotov.

**Nije provjereno / nije napravljeno:** točnost je po znanju modela, ne s interneta; odgovori koje sam dopisao imaju stupanj 2; razlikovne riječi (`kurz`) nisu složene (korak „Izdanje gotovo“); `popravi_oblike.py` za ove zemlje nema pravila, pa nije ništa mijenjao.

## 28. 12. 2026 – duel pitanja za Latinsku Ameriku i Novi Zeland: prvi dio (ZASTARJELO, vidi sljedeći odlomak; stali na Krešimirov nalog „završavamo za danas“)

Duel postoji samo po jeziku, pa svaka mapa ide u duel svog jezika; pitanja se ne prevode, a zemlja (ili otok) uvijek piše u pitanju.

| Jezik | Mape | Stanje |
|---|---|---|
| es | ir-KARIB (2.788), nac-CU | KARIB zaključan; CU nije pisan |
| cos | ir-ANDI (2.754), nac-CO, nac-EC | ANDI zaključan; CO napisan i pregledan (2.716), slijepi krug i strogo čitanje PREKINUTI (voditelja je zaustavio Krešimir), 1 ponavljanje otvoreno; EC nije pisan |
| ars | ir-KONUS (2.757), nac-AR, nac-UY, nac-PY | KONUS zaključan; AR gotov (2.745), nije zaključan; UY i PY nisu pisani |
| cls | nac-CL | gotov (2.404), nije zaključan |
| pes | nac-PE, nac-BO | oba gotova (2.661 i 2.594), nisu zaključani |
| ves | nac-VE | gotov (2.654), nije zaključan |
| mxs | nac-GT, nac-SV, nac-HN, nac-NI, nac-CR, nac-PA | nije pisano |
| en | nac-NZ | nije pisano |

- **Gotovo:** tri IR mape (8.299 pitanja) napisane, pregledane, riješene naslijepo, strogo pročitane i zaključane (`gotovo.json`). Iz njih je preko `svijet_zakrpa.json` izbačeno 9 pitanja (potres na Haitiju 2010., uragani María i Matthew, poplava u La Plati 2013., pet pitanja o ubojicama i otmičarima iz liste 13.01.258).
- **Pripremljeno za sve:** `duel.py 04 nac <ISO> izvor --po 15` i `pisi_paketi` izvedeni za svih 17 zemalja (43.773 cilja; mape `content/izdanja/ed_04/duel/nac-<ISO>/`). Zadaci voditelja: `duel/_la/voditelj_nac_<ISO>.md` (slaže ih `duel/_la/voditelji_nac.py`).
- **Stanje pet gotovih mapa (AR, CL, PE, VE, BO; 13.058 pitanja):** `spoji` bez problema, pregled, slijepi krug, strogo čitanje i uzorak 60 prošli. Za odluku prije zaključavanja: povijesna pitanja o državnim udarima, Pinochetu i smrti Perónovih (AR 23.06, CL 23.01 i 23.06) te „secuestro virtual“ (PE 16.06.PE02_004); nesigurne šifre su u izvještajima voditelja (BO 14 šifri, VE 6, CL 5, PE 7, AR 2).
- **Greške u listama Vožnje koje su našli voditelji (ISPRAVLJENO 28. 12., vidi dno):** AR 19.05.AR01 „Mariela Antoniussi“ (treba Antoniska); CL 15.01.CL02 stih himne „recibe los votos“, krivi drugi nazivi „Puerto Monte“, „Villarica“, „Flaite = flaca“; VE „Malta Polar“ (Maltín Polar), „Sierra“ (Pez sierra), „Metegol“; KARIB „Giselle“ (Gisselle), „sal = azúcar“, „La Citadelle = Sans Souci“; ANDI 13.03.255 Germán Garmendia je Čileanac.
- **Nastavak:** (0) nac-CO: dovršiti slijepi krug i strogo čitanje (isti zadatak voditelja, od koraka slijepo); (1) pet gotovih mapa zaključati `duel_ir_zakljucaj.py 04 nac-<ISO>`, mapu po mapu; (2) pokrenuti voditelje za EC, PY, UY, CU, CR, GT, HN, NI, PA, SV, NZ (najviše 6 odjednom, svaki do 9 agenata); (3) prije SQL-a pretražiti proste riječi i tragedije; (4) `duel_svijet_sql.py 04 <vrijeme> ars cls cos pes ves es en mxs` (rječnik `J` je već proširen, kopija `tools/izdanje/_arhiva/duel_svijet_sql.prije_la.py`), upis neaktivno. Za `mxs` skripta ponovno složi i meksičke mape; upis je `on conflict`, pa ne šteti.
- **Potrošnja (Ultra, tjedno):** 56 % prije IR duela i zadnjeg pregleda, 59 % nakon njih; preostalih 11 voditelja procjena oko 10–12 %.
- **Odluka za Krešimira:** tablica `duel_jezik` danas šalje ars, cls, cos, pes i ves na duel `es`. Nova pitanja su pisana za duel vlastitog jezika (kao mxs). Da ih igrači vide, treba ili varijanta duela za svaki od tih pet jezika (kao mxs iz es, oko 1,5 % tjednog limita po jeziku) ili ih upisati u `es`. Moj prijedlog: varijante, jer bi u `es` španjolski igrači dobili oko 30.000 pitanja o Latinskoj Americi.
- **ODLUKA Krešimira 28. 12.:** ars, cls, cos, pes i ves dobivaju svoj duel (kao mxs: varijanta zajedničkih pitanja po jeziku, `duel_varijanta.py`). Taj dan se više ništa ne radi; nastavak od točke (0) gore, zatim varijante.

## 28. 12. 2026 – duel za Latinsku Ameriku i Novi Zeland: GOTOVO, SVE U BAZI (neaktivno)

Svih 17 nacionalnih i 3 IR mape su napisane, pregledane, riješene naslijepo, strogo pročitane i zaključane; ars, cls, cos, pes i ves dobili su i svoju varijantu 8.497 zajedničkih pitanja. Stanje provjereno u bazi (pitanja, 4 odgovora, 1 točan, tekstovi; uključeno 0):

| Jezik | Skupina | Zajednička (KO) | Iz listi | Mape |
|---|---|---|---|---|
| ars | es-AR | 8.497 | 10.076 | ir-KONUS, nac-AR, nac-UY, nac-PY |
| cls | es-CL | 8.497 | 2.399 | nac-CL |
| cos | es-CO | 8.497 | 8.057 | ir-ANDI, nac-CO, nac-EC |
| pes | es-PE | 8.497 | 5.194 | nac-PE, nac-BO |
| ves | es-VE | 8.497 | 2.645 | nac-VE |
| mxs | es-MX | 8.497 (od 27. 12.) | 19.490 (14.232 nova: GT, SV, HN, NI, CR, PA) | uz nac-MX i ir-MXCA |
| es | es-ES | 8.497 (od ranije) | 5.322 | ir-KARIB, nac-CU |
| en | en-GB | 8.497 (od ranije) | 2.639 | nac-NZ |

- **Novo u bazi: 93.049 pitanja** (50.564 iz listi, 42.485 zajedničkih u pet varijanti). SQL u `Done/`: `20261228220000` (es, en), `20261228220500` (mxs), `20261228221000` (KO, pet jezika), `20261228222000` (liste, pet jezika).
- **Zaključano po zemlji:** AR 2.745, CL 2.404, CO 2.716, PE 2.661, VE 2.654, BO 2.578, EC 2.710, PY 2.434, UY 2.363, CU 2.666, CR 2.434, GT 2.635, HN 2.600, NI 2.390, PA 2.344, SV 2.469, NZ 2.693. U SQL nije ušlo ono što je već postojalo u istom jeziku (`svijet_izostavljeno.json`).
- **Varijante:** osnova je mxs (ne es), pa su latinoamerički naslovi već riješeni; `duel_varijanta.py` ima pet novih redaka u `IZ`, uputa `upute/duel_varijanta_la.md` (svih pet jezika u jednom čitanju), voditelj `duel/_la/voditelj_varijante_la.md`. Prilagođeno: ars 2.007, cls 1.717, cos 1.492, pes 1.447, ves 1.541. Slijepi krug 4.896 pitanja, ispravljena 42 bloka (ti nisu ponovno riješeni naslijepo). Sezone su za ars, cls i pes obrnute gdje pitanje spominje mjesec.
- **Izbačeno preko `svijet_zakrpa.json`:** još 3 (NZ biciklistica umrla 2021.; UY dvije karnevalske skupine koje nitko nije potvrdio). Novi ključ `svuda` mijenja riječ i u pitanju: ars „concha“ (kućica puža) → „caparazón“, jer je ondje prosta.
- **Alati:** `duel/_la/zakljucaj.sh <ISO …>` (spoji → zaključaj → pretraga), `duel/_la/trazi_osjetljivo.py`, `duel/_la/provjera_baze.sql` (5 s). Kopije prije izmjene: `_arhiva/duel_sql.prije_la.py`, `duel_varijanta.prije_la.py`.
- **Pouke:** (1) varijante upisati PRIJE pitanja iz listi, da `duel_svijet_sql.py` sam izbaci ponavljanja; (2) prije zaključavanja uvijek ponoviti `spoji`, jer druge mape u međuvremenu dodaju ponavljanja; (3) najčešći nalaz: odgovor je radnja („Tomar mate“), a pitanje traži imenicu („¿Qué bebida…?“); pisac to mora znati unaprijed; (4) proste riječi tražiti po zemlji, ne samo zajednički popis.
- **Potrošnja (Ultra, tjedno):** 64 % → 74 % za Kolumbiju (dovršetak), 11 zemalja i pet varijanti.

**Za Krešimira:**
1. `duel_jezik` i dalje šalje ars, cls, cos, pes, ves i mxs na `es`. Prebaciti (jezik → isti jezik, čarobnjak Duel i Skretnica) **tek kad su pitanja uključena**.
2. `es` (Španjolska) dobiva 5.322 pitanja o Karibima i Kubi, a `en` (Velika Britanija) 2.639 o Novom Zelandu, jer Kuba i Novi Zeland nemaju svoj duel. Ako to ne želiš, uključiti bez izvora `duell-ed_04-svijet` ili dati zemljama svoj duel.
3. Povijest ostavljena kao povijest: državni udari i Pinochet (CL), smrt Peróna (AR), Malvinas 1982 (AR, KONUS, zajednička), građanski i nogometni rat (SV), sukob 1980-ih (NI), covid (NZ, SV). U ars je pitanje 04.03.30_020 preoblikovano u „bajo administración británica … Puerto Stanley (Puerto Argentino)“.
4. Greške u listama Vožnje: ispravljene istog dana, vidi „Ispravci lista“ niže.

**Nije provjereno:** činjenice po znanju modela, ne s interneta; nesigurne šifre su u izvještajima voditelja (najviše radijske postaje PA/GT/HN, karnevalske skupine UY, manji klubovi).

### Ispravci lista (Krešimir 28. 12.: „Da, ispravi“) – U BAZI
SQL `Done/20261228230000_ed04_ispravci_odgovora_la.sql` i `…230100_ed04_ispravci_duela_la.sql`; popis i skripta `nac/_la/ispravci_28_12.py` (mijenja i `final/`, `kandidati/dopunjeno.json` i `svijet_zakrpa.json`, kopije `.prije_ispravka`); provjera `nac/_la/provjera_ispravaka.sql`.
- **21 naziv ili drugi naziv:** AR Mariela Antoniska; CL himna „Dulce Patria, recibe los votos“, Villarrica, bez „Puerto Monte“, „pan batido“ uz pan amasado i „flaca“ uz flaite, „Me gustan los estudiantes“ nije Nerudina; VE Maltín Polar, Futbolito, José Luis Rodríguez; PY Paraguay Refrescos = Paresa (Coca-Cola); CR Iglesia (ne Catedral) … de Heredia; PA Scarlett Martínez = Río Hato, „Retenes“ umjesto „alcabalas“; NI Iglesia de Santo Domingo, Registro Civil, „Chante“ umjesto peruanskog „jato“; NZ Sonny Bill Williams, Hinemoa; KARIB Gisselle, sol nije „azúcar“.
- **7 odgovora isključeno (`aktiv = false`):** PY „Acepar“ kao šećer (čeličana) i „Mbopi“; EC dva prekršaja sa SOAT-om (ukinut); UY „Lágrimas y Candombe“ i „Yeyé de Melilla“ (nepotvrđeni); ANDI Germán Garmendia (Čileanac).
- **10 izmjena u 9 duel pitanja** s istim nazivima.
- **Ostavljeno jer je točno:** VE „Sierra“ (riba), KARIB „Trucha = Lobina“ (tako se na Kubi zove grgeč) i „La Citadelle = Sans Souci“ (isti nacionalni park).
- **Ostavljeno jer nije sigurno:** AR „Milonga del moro Juan“, HN „Mariquitas“, radijske postaje i manji klubovi iz izvještaja voditelja.
- **Pouka:** šifra duel pitanja u bazi zadržava točke (`VE4-NAC-22.01.VE01-007`); samo `_` postaje `-`.


## 28. 12. 2026 – IR lige: Australija 1, Kanada 2 (odluka Krešimira)

Stare karte imale su premalo kolodvora (AU-E 20, AU-SW 23, CA-E 13, Ontario 7), pa je generator ruta stao prije 60 ruta. Nove lige:

| Liga | Dijelovi | Kolodvora | Pravilo rute (zračno) |
|---|---|---|---|
| IR-AU | cijela Australija | 41 | 200–2000 km (450) |
| IR-CA-E | Ontario, Québec, atlantske provincije | 19 | 200–2000 km (300) |
| IR-CA-W | Manitoba, Saskatchewan, Alberta, Britanska Kolumbija, Yukon, Sjeverozapadni teritoriji | 16 | 200–2000 km (300) |

- SQL `20261228120000_ir_australija_1_kanada_2.sql` pokreće Krešimir: briše IR-AU-E, IR-AU-SW, IR-CA-ON (karte i regije) i stare kolodvore IR-CA-E, postavlja regije, zone, pravila i objedinjene obrise. Zatim u adminu za sve tri karte: mreža, objava, aktiviranje, rute.
- Pitanja ostaju: `en-AUE` + `en-AUSW` → `ir:IR-AU` (384, oko 48 dana).
- **Ontario (`en-CAON`, 192) je u `ir:IR-CA-E`, ali `aktiv = false`:** paket dana uzima se iz jednog izvora, a liga vozi i na francuskom, pa bi igrač na francuskom dobio dan bez teksta. Uključiti tek nakon prijevoda na `caf` (tada i `dodatni_jezici = {caf}`). Do tada liga ima 192 pitanja iz `fr-CAE` (caf + cae, 24 dana).
- Nunavut nije ni u jednoj ligi (odluka Krešimira 28. 12.): Iqaluit se ionako ne bi učitao jer Baffinova otoka nema u obrisu Kanade, a istočna karta je bez Nunavuta oko 40 % veća.
- Za ed_05: `content/izdanja/lokalne_igre.json` još ima stare regije (trebaju za mape ed_04); prije pisanja dodati IR-AU i proširiti IR-CA-E.

## 28. 12. 2026 – SVI DUELI UKLJUČENI (Krešimir: „uključi sve duele što ima“)

- ed_04 aktivan na svih 49 skupina, 538.835 pitanja; aktivno ukupno 1.304.686 (ed_02 491.542, ed_03 274.309). SQL `Done/20261228134000_ed04_duel_ukljuci_<jezik>.sql`, uz osvježenu Skretnicu i snimke za admin.
- **Prije toga popravak:** `duell_quelle_jezik` je es-MX, es-AR … svrstavao u `es`, a fr-CAE u `fr` (`Done/20261228133000_108_10_duel_jezik_skupina.sql`). Bez toga bi pitanja dobili igrači u Španjolskoj i Francuskoj.
- `duel_jezik`: mxs, ars, cls, cos, pes, ves i caf vode na svoj duel. Najmanje po temi: ves 135, cls 158, caf 174 (granica 15); Skretnica najmanje 801 po području (granica 20).
- Ostaje isključeno: 850 pitanja de-CH ed_02, ugašena pojedinačno ranije.
- Uključeno je i: Kuba i Karibi u `es`, Novi Zeland u `en`.
- **lb ed_04 (8.497) isti dan opet isključen** (Krešimir; `Done/20261228135000_ed04_duel_iskljuci_lb.sql`): oko 18 % pitanja s jezičnom greškom, čeka izvornog govornika; ed_02 i ed_03 ostaju. Aktivno je dakle 48 skupina i 530.338 pitanja ed_04.

## 28. 12. 2026 – ed_03 izvan Europe (Krešimir: „Da, kreni“, Haiku Batch, kredit 23 $)

Osnova su postojeća pitanja ed_03, a zamijenjeno je samo ono što je vezano uz zemlju ili regiju. Sve `freigabe = false`.

**Nacionalna (18 zemalja, 3.303 pitanja): U BAZI i provjereno** (broj pitanja, odgovora i tekstova po zemlji; odobreno 0):
NZ 214, AR 190, MX 192, PA 167, HN 192, CO 189, EC 176, CL 167, SV 191, GT 168, CR 168, CU 192, NI 176, VE 168, UY 201, BO 168, PY 192, PE 192. Svaka zemlja ≥ 20 dana i u najgorem izvlačenju. SQL `20261228230000_*` i `20261228240000_ed03_nac_*`.

**Interrail (15 izvora, 2.621 pitanja, 252.102 odgovora):** US-NE 192, US-MW 192, US-SE 191, US-SC 191, US-MT 190, US-PAC 191 (SE, SC, MT, PAC i na mxs), CA-E 167 (caf + cae), CA-ON 191, CA-W 192, AU-E 147 + AU-SW 45, ANDI 167 (cos, pes, ves), KONUS 188 (ars, cls), KARIB 187, MXCA 190. Svaka liga ≥ 20 dana. SQL `20261228250000_ed03_ir_*` (11 izvora) i `20261228260000_ed03_ir_us_*` (SE, SC, MT, PAC).
- **Australija:** jedan odabir za cijelu ligu (`ir-AU`, 24 dana), podijeljen na izvore en-AUE i en-AUSW, razina `ir:IR-AU`. Generator paketa podržava više izvora u IR ligi.
- **Ontario:** razina `ir:IR-CA-E`, preveden na caf i djelomično uključen isti dan (niže).

**Alati** (`content/izdanja/ed_03/nac/_la/`, `ed_03/ir/_svijet/`): `slozi.py` (osnova + država + regija + rezerve), `zadnji.py` (završni pregled točnosti), `poznatost.py` + `ocijeni.py`, `prevedi.py`, `provjeri_sifre.py`, `zavrsi.sh`. Izmjene zajedničkih alata: `izdanje.py` (`S…` pitanja zadržavaju europsku šifru, `aktiv` iz postavki), `zajednicko.py` i `lokalne_igre.json` (`liga`, `aktiv`, IR-AU), `dugi_rep_batch.py` (`--ir`, `--pod`), `zadnji_pregled.py` (`--ed`), `ir_agenti.py`.

**Trošak:** Batch 20,41 $ stvarno (nacionalna 13,22 $, Interrail 7,19 $).

**Pouke:**
1. Zajednička pitanja (cijela država ili jezik) pišu se, čiste, ocjenjuju i prevode JEDNOM, pa se kopiraju u regije. Zato je 15 IR izvora koštalo upola manje od 18 zemalja.
2. Izlaz za poznatost spajati po NAZIVU, ne po broju retka: Haiku mijenja redoslijed stupaca.
3. Prijevod se spaja s popisom kakav je bio u trenutku slanja. Nakon promjene poznatosti mijenjaju se redni brojevi, pa prijevod ode na krivi odgovor.
4. `odabir` za IR ide redom, regija po regija. Pokrenut usporedno, dao je istu šifru različitim pitanjima (ispravljeno prije upisa).
5. Haiku ubacuje ćirilična slova u latinične nazive: `_la/cirilica.py` prije SQL-a.
6. Prijevod na srodni španjolski: tražiti samo razlike i pročitati ih. Haiku mijenja i ustanove (DIAN → SUNAT), što nije isti odgovor.
7. Kratke liste (≤ 12) ograničavaju dane, jer ide najviše jedna dnevno: produljiti ih prije pisanja novih pitanja (Peru s 15 na 23 dana).

**Za Krešimira:** odobrenje pitanja ed_03 (18 zemalja i IR lige), zatim `pakete_plan` (točno 20 dana po ligi, samo postojeće razine) kroz čarobnjak puštanja. Činjenice su provjerene po znanju modela, ne s interneta.
**Upis:** SVE U BAZI i provjereno 28. 12. (18 zemalja i svih 15 IR izvora; broj pitanja, odgovora i tekstova po jeziku jednak disku; odobreno 0). Registar osvježen.

### Ontario na kanadskom francuskom (Krešimir 28. 12.: „da prevedi i ontario“) – U BAZI
- Prevedeno svih 383 pitanja i 48.408 odgovora (ed_03 191, ed_04 192) na `caf`; `en-CAON` ima `dodatni_jezici = {caf}`. SQL `Done/20261228270000_ontario_caf_*`.
- **Uključeno 120 (ed_03) i 163 (ed_04).** Ostala su isključena jer liga istu temu već ima iz `fr-CAE`: ed_03 65 istih šifri i 6 gotovo istih, ed_04 29 gotovo istih. Popis: `ed_03/ir/_svijet/ontario/iskljuceno.json`. Ne uključivati ih naknadno.
- Istočna Kanada sada: ed_03 287 pitanja (najslabije područje 28), ed_04 355 (najslabije 40).
- Alat: `ed_03/ir/_svijet/ontario.py` (posalji, preuzmi, provjeri), `ontario_sql.py`. Trošak 0,62 $; ukupno Batch 28. 12. za ed_03 i Ontario 21,03 $.
- **Pouke:** (1) kad se dvije lige spoje, usporediti teme PRIJE uključivanja; (2) nakon prijevoda još jedan Haiku krug „javi samo krive retke“ (0,19 $) nađe prave greške, ali i sam pogriješi („Patrick Roy“ → „Marc-André Fleury“), pa ispravke uvijek pročitati; (3) mjesta, ulice i bendovi ostaju izvorni, a uz prevedene naslove i ustanove ide engleski kao drugi naziv.
