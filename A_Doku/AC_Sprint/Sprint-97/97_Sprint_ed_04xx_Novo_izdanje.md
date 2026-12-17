# Sprint 97 – ed_04xx: novo izdanje pitanja (ed_04 i svako sljedeće)

Stanje: **odluke O1–O6 donesene 17. 12. (odjeljak „Odluke“), O7 kasnije; 97-00 IZVEDEN 17. 12.**, ostalo plan. Nastao 17. 12. 2026.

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

### Veličina u bazi (mjereno 17. 12. 2026)

| Dio | MB |
|---|---|
| Katalog ed_03 (sve razine): `katalog_antworten_text` 1.120, `katalog_antworten` 437, pitanja i tekstovi 21 | ≈ 1.580 |
| Duel ed_03 (274.309 pitanja = 36 % duela; udio u `duell_fragen`, `duell_optionen`, `duell_texte`, `inhalt_codes`) | ≈ 850 |
| **ed_03 ukupno** | **≈ 2,4–2,5 GB** |
| Duel ed_02 (492.392 pitanja, isti udio) | ≈ 1.520 |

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
