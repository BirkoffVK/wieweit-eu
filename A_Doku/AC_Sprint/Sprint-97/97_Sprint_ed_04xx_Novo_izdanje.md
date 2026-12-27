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
- **Dalje:** IR Meksiko i Srednja Amerika (IR-MXCA). Ostatak Latinske Amerike čeka, bez Brazila. Ništa se ne uključuje prije 1. 1. 2027.
