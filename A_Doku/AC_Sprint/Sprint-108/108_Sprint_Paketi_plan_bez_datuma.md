# Sprint 108 – paketi pitanja: zbirni pregled, 20 dana za sve igre, KO bez datuma (27. 12. 2026)

Stanje (27. 12. 2026): **108-01 … 108-05 izvedeni u kodu i bazi. Čeka objavu Edge funkcije `fahrt` i admina (Krešimir), zatim probu oba gumba.**

## Odluke (Krešimir, 27. 12. 2026)

- Pojedini paket i njegova pitanja nisu bitni. Bitan je **jedan broj: koliko dana sigurno mogu izaći sve igre**, a određuje ga najslabija igra.
  Iz pregleda se vidi u kojim igrama treba još pitanja.
- **Svako izdanje mora u svakoj igri dati najmanje 20 dana bez ponavljanja.** ed_04 to ispunjava, ed_03 se dopunjava, zatim ed_05 (60 dana).
  Poslije se pitanja smiju ponavljati u drugačijim mješavinama.
- **Sve igre jednako dugačke:** točno 20 dana po izdanju. Višak ostaje nesložen i kasnije prelazi u ed_05.
- Paketi se slažu **posebno, bez datuma**. I rute će se slagati posebno. Čarobnjak za puštanje igre zatim samo spaja rutu + paket + datum + jezik.
- **KO se ne smije slagati po datumu.** Ista pitanja isti dan na svim jezicima ostaju.
- Šifre paketa nastavljaju brojčanik; dosadašnji (probni) paketi ostaju u bazi.
- Kartica „Pitanja“ postaje **„Duel“** i pokazuje samo duel. Duel i Učenje su posebne stvari.

## Mjerenje (27. 12. 2026)

71 karta s pitanjima (1 KO, 24 IR, 46 nacionalnih). ed_04: sve imaju 20–24 dana, sigurno 20. ed_03: 5–18 dana, nijedna nema 20, 13 karata nema
ed_03, do 20 dana fale ukupno 1.444 pitanja. Cijela tablica: `../MJERENJE_2026-12-27_dana_po_igri.md`. Dopunu ed_03 radi druga sesija.

## Izvedeno

### 108-01 Plan paketa i pregled (baza)

`Done/20261228110000_108_01_paketi_plan.sql`
- `pakete_plan` (razina, izdanje, nr → 8 šifri): jedan red = jedan dan, isti za sve jezike karte, bez datuma.
- `admin_paketi_pregled(cilj = 20)`: po karti i izdanju pitanja po području, dana (najslabije područje), što fali, složeno. Jedan prolaz kroz
  `katalog_fragen` (≈ 38.000 redaka, 0,3 s).
- `plan_slozi` / `admin_plan_slozi(razina, izdanje, dana = 20, iznova)`: točno `dana` dana, po jedno pitanje iz svakog područja. Višak ostaje
  nesložen (prvo kratke liste, zatim težina koje ima previše). Teška i srednja pitanja dijele se ravnomjerno po danima, najviše jedna kratka
  lista dnevno, različite podgrupe koliko zaliha dopušta. Premalo pitanja → ništa; već složeno → ostaje, osim uz „Složi iznova“.
- Proba (poništena): KO, MT, IR-DACH, HR, PL u ed_04 → 20 dana, 160 različitih šifri, 8 područja svaki dan; KO ed_03 → „premalo“ (11).

### 108-02 KO bez datuma (baza + admin)

`Done/20261228111000_108_02_ko_bez_datuma.sql`
- `zajednicki_plan` dobiva `izdanje` + `nr`: zapis koji je dan plana pao na koji datum. `zajednicki_paket`: datum bez zapisa uzima sljedeći
  slobodni dan plana izdanja igre. Broj paketa je redni broj dana (prije: dani od 1. 1. 2000.).
- `tage_erzeugen`, `admin_raspored_anwenden`: bez rute se dan plana ne troši; KO raspored smije onoliko novih dana koliko je slobodnih dana plana.
- `admin_zajednicki_plan`: uz stanje po datumu i izdanje, složeno, slobodno.
- Admin: `ZajednickiPlan.tsx` više nema „Složi plan“ po datumu (samo stanje i poveznica na Pakete); KO čarobnjak (`Liga.tsx`) računa doseg
  plana = zadnji dan s datumom + slobodni dani. `admin_zajednicki_plan_erzeugen` ostaje u bazi, ali se ne nudi.
- Proba (poništena): KO igra s probnim planom → 7 novih dana (15.–21. 1. 2027., dani plana 1–7), dani bez rute nisu ništa potrošili.

### 108-03 Pregled na kartici Paketi (admin)

- `PaketiPregled.tsx`: kvačice izdanja gore, „Sigurno dana za sve igre“ + tko koči, „Složeno dana“, tablica po karti (od najslabije) s kvačicom
  „uključeno“, dana po izdanju, ukupno i što koči (područja ispod 20, koliko fali). Gumbi „Složi 20 dana za sve označene“ i „Složi iznova“.
- `Paketi.tsx`: pregled je cijela stranica; uz izabranu igru samo njezin red, a stari popis paketa otvara se na klik.
- Tekstovi: `Done/20261228112000_108_03_tekstovi_paketi_duel.sql` (de, en, hr) + `web/texte-admin/de-DE.json`.

### 108-04 Kartica „Duel“ (admin)

- `Fragen.tsx` = samo duel (i traženje šifre). `PitanjaBrojke.tsx`: zajednički izbor jezika i „Prebroji“; brojke Vožnje po grupi su na
  Sadržaj › Vožnja, Učenja po liniji na Učenje.

### 108-05 Rute bez datuma i stupac Rute (baza + Edge + admin)

Odluka (Krešimir 27. 12.): stupac Rute u istoj tablici, cilj = dani pitanja označenih izdanja (20 po izdanju), postojeće rute ostaju.

`Done/20261228120000_108_05_rute_bez_datuma.sql`, `Done/20261228121000_108_06_tekstovi_rute.sql`
- `rute.plan` + `rute.nr`: svaki plan ruta (karta, ili zemlja koja vozi na karti IR lige: MT, IS, LU) ima rute numerirane 1, 2, 3 … bez datuma.
  `rute_plan` ostaje zapis koji je datum dobio koju rutu. Postojeće rute iz rasporeda dobile su brojeve po prvom datumu (većinom 1–30).
  Stare rute izvan rasporeda (oko 1.500) ostaju nenumerirane i ne broje se.
- Edge `fahrt`, radnja `rute_niz { karta, broj }`: nove rute generatora u niz plana (`rute_niz_upisati`). Radnja `rute` (po datumu) uzima
  najprije slobodne rute niza (`rute_slobodne`), generator samo za ostatak. Ruta koja dobije datum bez broja dobiva ga u `rute_plan_tag`.
- `admin_rute_pregled()`: po planu broj ruta, slobodnih i ima li karta mrežu kolodvora.
- Admin `PaketiPregled.tsx`: stupac „Rute“, stupac „Sigurno dana“ = manji od dana pitanja i broja ruta, gumb „Složi rute do N za sve označene“
  (karta po karta, greška jedne karte ne zaustavlja ostale).
- Stanje nakon upisa (27. 12.): 57 planova ima 30 ruta (IR-IBER 31, KO-EU 33), IS i MT imaju mrežu a 0 ruta, 17 karata nema mrežu kolodvora
  (IR regije izvan Europe, KO-NA, KO-SA) pa ne mogu dobiti rute.
- Raspored se nije mijenjao: dan i dalje dobiva rutu po datumu (`rute_plan`). Spajanje niza s datumom ide u čarobnjak puštanja igre.

### 108-07 ed_04 aktivan (28. 12.)

- ed_03 i ed_04 aktivni su istovremeno (`Done/20261228130000_108_07_ed04_aktivan.sql`). Aktivno izdanje samo smije u igru; dane mu daje kalendar.

### 108-08 Čarobnjak puštanja (baza + admin, 28. 12.)

Odluka (Krešimir 28. 12.): biram izdanje i datum početka, nastane 20 dana za sve igre; zatim sljedeće izdanje; dva izdanja zajedno daju 40 dana.

`Done/20261228131000_108_08_kalendar_izdanja.sql`, `Done/20261228132000_108_09_tekstovi_pustanje.sql`
- `kalendar_izdanja` (datum → izdanje, dan plana): jedan kalendar za sve igre. `proba` = dani prije „Počni ispočetka“, izdanje je opet slobodno.
- `kalendar_paket(igra, datum)`: paket iz `pakete_plan`, samo odobrena pitanja. Od prvog dana kalendara vrijedi samo kalendar; iza zadnjeg dana
  satni posao više ne dodaje dane iz starih krugova. Dok je kalendar prazan, sve radi kao prije.
- n-ti dan kalendara = n-ta ruta plana. Dan na kojem je netko vozio ostaje kakav jest.
- `igra_razine`: MT, IS, LU sada imaju razinu svoje zemlje. `tag_fragen_izvor`: izdanje iz samog pitanja (KO smije miješati izdanja; bez objave Edgea).
- Admin `Pustanje.tsx`, Čarobnjaci › Puštanje: 1 izdanja i početak (redom ili naizmjence) · 2 provjera (dopuna IR, odobrenje, rute, odvoženi dani) ·
  3 slaganje (igru koje nema stvori isključenu, izvore samo dopisuje) · 4 uključivanje igara. Prekid: ponovno pokrenuti s istim datumom i izborom.
- Proba (poništena): KO-EU, KO-NA, KO-SA, KO-OC, IR-DACH, IR-ANDI, IR-AU, MT, AR; ed_04 pa ed_03, po 8 pitanja; KO na de, hr, fr.
  Stranica nije isprobana u pregledniku (prijava u admin), samo tipovi i build.

## Otvoreno

8. **Drugo izdanje za 31 ligu** (IR: ANDI, AU, CA-E, CA-W, KARIB, KONUS, MXCA, US-MT, MW, NE, PAC, SC, SE; nac: AR BO CL CO CR CU EC GT HN MX NI NZ PA
   PE PY SV UY VE): imaju samo ed_04, za 40 dana fali oko 4.960 pitanja. Bez toga u danima ed_03 nemaju igru.
   Ed_03 za njih radi sesija „Dopuna ed_03 za Europu na 20 dana“ (28. 12.); pri upisu AU-E i AU-SW idu u IR-AU, Ontario u IR-CA-E neaktivno.
9. Rute: KO-NA, KO-SA i KO-OC imaju 30, za 40 dana trebaju još 10 svaka.
10. Pitanja ed_04 nisu odobrena; 13 IR liga izvan Europe čeka potvrdu dopune (oboje korak 2 čarobnjaka, Krešimir).
11. KO-EU ima probne vožnje do 7. 1. 2027.: ti se dani ne mijenjaju dok se probni podaci ne obrišu.

1. **Objava admina** (Krešimir), s njom i čarobnjak puštanja.
2. (zastarjelo, rješava 108-08) **KO igra (Europe) ima raspored do 14. 1. 2027.** i vozi ed_03, koje ima 11 dana. Novi dani nastaju tek kad ed_03 dođe na 20 dana i složi
   se, ili kad igra prijeđe na ed_04.
7. Mreže kolodvora za 17 karata bez mreže (IR regije izvan Europe, KO-NA, KO-SA); karta za `nac:MX` ne postoji.
5. `Igre › Pitanja po razinama` (`admin_razine_pregled`) i dalje računa dane kao pitanja / 8; točan broj je na kartici Paketi.
6. (riješeno u 108-08) Razina nacionalnih igara na IR karti.

### 108-11 Pregled paketa: red po KO karti (28. 12.)

- Krešimir: na kartici Paketi bio je jedan KO red, a KO igre su četiri (KO-EU, KO-NA, KO-SA, KO-OC). Sada svaka karta ima svoj red i svoje rute; pitanja i plan paketa ostaju zajednički (slažu se jednom).
- „Prijevod nepotpun“ više se ne javlja za IR ligu s dva izvora istog jezika (IR-AU). SQL `Done/20261228140000_108_11_paketi_nepotpuno.sql`.
- KO-OC (41 kolodvor, 43 veze) uz pravilo 200–1000 km daje najviše oko 34 rute, pa slaganje do 40 pada. Uz 2000 km (kao IR-AU) lokalna proba daje svih 40. Pravilo je 28. 12. postavljeno na 2000 km, a KO-NA, KO-SA i KO-OC dobile su nazive karata (`Done/20261228141000_108_12_ko_oc_pravilo_nazivi.sql`). Na karti KO-OC nema novozelandskih kolodvora – otvoreno.

### 108-13 Čarobnjak puštanja: slaganje paketa (28. 12.)

- Krešimir je u koraku 2 vidio „nema pitanja“ za 31 ligu, a pitanja su postojala: nisu bili složeni paketi. Čarobnjak sada razlikuje „paketi nisu složeni“, „pitanja samo za n dana“ i „nema pitanja“.
- Novi gumb u koraku 2 „Složi pakete (n)“ slaže po 20 paketa ligama kojima fale (postojeće ne dira); korak 3 upozori ako paketi još fale. Novo izdanje (ed_05) tako se vidi u koraku 1 čim ima pitanja za 20 dana, i prije slaganja paketa.
- SQL `Done/20261228142000_108_13_kalendar_paketi.sql` i `Done/20261228142100_108_13_tekstovi.sql` izvedeni. Kod čeka build i objavu admina nakon što završi korak 3; gumb nije isproban u pregledniku.

### 108-14 KO igre: prijevod u oba izdanja i znak kontinenta (28. 12.)

- Nalaz (Krešimir, igrač iz Paname): sučelje španjolsko, KO pitanja engleska. Uzrok: `tag_fragen_tekstovi` je uzimala samo izdanje prvog izvora jezika, pa je 20 od 40 dana svake KO igre (Amerike i Oceanija ed_03, Europa ed_04) bilo bez prijevoda. Propust iz 108-08.
- SQL `Done/20261228150000_108_14_ko_jezici_dana.sql`: izdanje = izdanje pitanja; složenim danima dopisani tekstovi (pitanja i rute isti); KO-SA dobila izvor es-MX (Srednja Amerika igra na mxs).
- Znak: KO-SA i KO-NA davale su zastave Saudijske Arabije i Namibije; sada globus (`SpielZnak.tsx`, `worker/src/seiten.ts`). Čeka objavu igre.
- Otvoreno: KO ed_03 na kanadskom francuskom riješen u 108-17; Kuba nije ni na jednoj KO karti; 12 novih zemalja nema naziv (`land.*`).

### 108-15 Znakovi 13 IR liga izvan Europe (28. 12.)

- Simboli po odobrenoj tablici: ljama, pingvin, tukan, palma, klokan, rep kita, los, neboderi, kukuruz, breskva, kaubojski šešir, kaktus, val s daskom. Crtež i boje u `A_Doku/AB_Art/blender/ir_zastave_svg.py`, render `render_zastave.py` (Blender u pozadini), pregled `render/_zastave_novi.png`.
- Slike u Storageu `znakovi`, SQL `Done/20261228151000_108_15_ir_znakovi.sql` (`ir_regije.znak`, `igre.znak`); sve IR igre imaju znak.

### 108-16 Učenje bez varijanti (28. 12.)

- Krešimir: uči se samo osnovni jezik, varijante se upućuju na njega. `lernen=false` za 16 varijanti (at, us, chd, brp, mxs …); u Učenju ostaje 39 jezika, svi s riječima i objavljenom kartom (latinsku je objavio Krešimir 28. 12.). SQL `Done/20261228160000_108_16_lernen_bez_varijanti.sql`.

### 108-17 Québec: KO ed_03 (28. 12.)

- 152 KO pitanja i 36.491 odgovor na kanadskom francuskom: osnova fr-FR, prilagodba za Québec (Haiku), provjera značenja (Haiku) i Claudeov pregled. pv prepisan iz engleskog (cae) retka. Trošak Batcha 0,36 $. Radna mapa `content/izdanja/ed_03/ko/caf_prilagodba/`, SQL `Done/20261228170000_108_17_ko_ed03_caf_001…005.sql`.
- Svih 40 složenih dana KO-NA ima caf (prije je u 148 mjesta falio). Razlikovne riječi upisane za cijeli `en-CA:caf`, dakle i za ed_04, koji ih dotad nije imao.
- Nalaz: francuski ed_03 (fr-FR) na dijelu šifara ima **drugi pojam** nego en-CA (poljski gradovi pomaknuti za redak; Rolls-Royce = Mondaine, Ferrari = Victorinox …). Kod kopiranja prijevoda među izvorima ista šifra ne jamči isti pojam.
- Otvoreno: caf u KO ed_04 je čista kopija francuskoga (nije prilagođen Québecu), namjerno nije diran.

### 108-18 Brojevi u Učenju za sve jezike (28. 12.)

- Linija „Brojevi“ postojala je samo za hr, de, en. Sada `web/lib/zahlenJezici.ts` ima pravila za preostalih 36 jezika: glavni brojevi do 1.000.000, redni do 1.000 (irski i malteški do 100), sat, cijene.
- Provjera: `tools/lernen/brojevi_provjera.py` (usporedba s ICU iz Windowsa; latinski tamo ne postoji), 327.600 generiranih pitanja bez greške, tipovi čisti. U pregledniku nije isprobano. Najmanje sigurni: irski, malteški, gruzijski, armenski, azerski i latinski (sat i cijene) – vrijedi ih dati izvornom govorniku.
- Ispravljeno usput: krivi odgovori rednih brojeva iznad 1.000 (hr je znao dati „undefined“).
- Latinski: nazivi 14 stanica linije Brojevi, SQL `Done/20261228180000_108_18_lernen_brojevi_la.sql`.
- **Čeka objavu igre** (Krešimir).
