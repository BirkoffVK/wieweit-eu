# „Wie weit?“ – sažetak projekta

*Stanje: 25. 11. 2026 (odjeljak 6 – sadržaj: 7. 12. 2026) · Gewerbe: dabrory.games · Domene: wieweit.com (glavna), wieweit.eu, wieweit.at, wieweit.ch*

Dnevna web-igra za njemačko govorno područje po uzoru na hrvatsku igru **Dokle?** (dokle.eu). Svaki dan tri kolodvora i osam pitanja;
točan odgovor koji je dalo manje igrača vozi dalje po karti željezničke mreže. Uz dnevnu vožnju igra ima Regio lige,
Freundesligen s prijateljima i Duell.

> Kompaktna verzija koja odgovara današnjem stanju (napisana 23. 11. 2026). Prethodna verzija – stanje 16. 11. 2026, s rutama DE/AT/CH,
> Hinfahrtom i Rückfahrtom i Reiseberichtom – je u `arhive/wie-weit-projekt-sazetak_2026-11-16.md`.
> Tekuće stanje i naredbe: `wie-weit-stanje.md` · sprintovi: `../AC_Sprint/` (`README.md`; završeno u `Done/`) ·
> pravila za rad i detalji igre: `B_App/CLAUDE.md`.

---

## 1. Načela projekta

| # | Načelo | Što znači | Odluka |
| --- | --- | --- | --- |
| 1 | **Prvo mobitel** | Zlatno pravilo 1.8: igra se projektira za mobitel i jednu ruku; računalo je prilagodba. Glavna radnja je uvijek vidljiva i dohvatljiva – ne smije nestati iza karte, tipkovnice ili donje navigacije. | Kresimir 23. 11. 2026 |
| 2 | **Svaka riječ mora zaslužiti mjesto** | Zlatno pravilo 1.7: za svaku riječ pitanje „može li se bez nje?“. Ostaje ono bez čega igrač pogriješi, nešto nepovratno izgubi ili plati. | Kresimir 23. 11. 2026 |
| 3 | **„Ako smo besplatni, onda smo besplatni“** | Igranje je besplatno: Bundesliga bez prijave, Regio lige uz prijavu, Freundesligen i Duell. Prosječni igrač ne treba pretplatu. | Kresimir 21.–23. 11. 2026 |
| 4 | **Zarada od posjeta, ne od zaključavanja** | Sponzorska mjesta na vozilima s oznakom „Anzeige“; bez AdSensea i praćenja. Pretplata samo za dodatke – koje, još je otvoreno. | Kresimir 19.–23. 11. 2026 |
| 5 | **Duell je drugi stup igre** | Razlog da igrač ostane nakon dnevne vožnje: vlastito mjesto u navigaciji, jedan gumb „Duell starten“, po rundama kad su oba igrača online, 24 teme iz Kataloga. | Kresimir 23. 11. 2026 |
| 6 | **Pristupačnost je dio izrade** | Ne dodatak na kraju: WCAG 2.2 AA, dodirne površine 44 px kao mjerilo projekta, stariji igrači su publika. BFSG provjeriti prije objave. | Kresimir 23. 11. 2026 |
| 7 | **Ne žurimo online** | Sve lokalno do Sprintova 35 i 36. Prije objave test s pravim ljudima i odluka „ide / ne ide“. | Kresimir 23. 11. 2026 |
| 8 | **Poštena igra** | Bez manipulativnih obrazaca, otkaz jednim klikom, e-pošta samo kad mora, pravo ime se nikad ne traži. | Kresimir 18.–22. 11. 2026 |
| 9 | **Odluke zajedno** | Odlučuje Kresimir; prijedlog Claudea, ChatGPT-a ili Geminija nije odluka. | Kresimir 18. 11. 2026 |

Zlatna pravila UI/UX u cijelosti: `../AC_Sprint/KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md`.

---

## 2. Igra danas

- **Tagesdreieck:** svaki dan tri kolodvora; igrač bira polazište i cilj.
- **Jedna službena vožnja** po igraču i danu; ostalo je „Nur zum Spaß“, bez zapisa.
- **Pitanja:** Bundesliga 8, Regio lige 6; 30 s po pitanju, više pokušaja dok vrijeme traje.
- **Bodovanje:** što rjeđi točan odgovor, to više kilometara; vozilo je samo prikaz. Uz kilometre se broje osvojena polja karte.
  Rakete za neočekivane odgovore; radar iznad 110 % duljine trase. Rijetkost je konačna u ponoć.
- **Lige u jednoj aplikaciji:** Bundesliga (cijela Njemačka) i pet Regio liga – Nord, Ost, West, Südwest, Bayern.
- **Freundesligen:** prijatelji su privatne lige; pozivnica poveznicom ili kodom, gost može igrati bez prijave.
- **Duell:** 5 rundi × 3 pitanja, 20 s po pitanju, protivnik igra kad stigne (rok 24 h); i za goste. Slijedi Duell V2 (Sprint 30).
- **Bahnpunkte i Erfolge:** bodovi za vožnje i duele, razine s nazivima vozila, 50 postignuća, značke uz ime.
- **Javne stranice:** Reisen (stranica svakog dana) i Bahnhöfe (stranica svakog kolodvora) – za tražilice i dijeljenje.
- **Zvuk:** tih i kratak, s prekidačem.

**Uklonjeno od 16. 11.:** cestovna tema i rute DE/AT/CH s DACH turom, Rückfahrt i Streckenmeister, Reisebericht, glasanje.

---

## 3. Zarada i troškovi

- **Sponzorska mjesta na vozilima** (izvedeno, Sprint 23): mjesto = vozilo u ligi; logo i „Anzeige“ nakon odgovora, u Tagesbilanzu, legendi i
  Fahrtenbuchu; slobodna mjesta „Dein Logo hier?“; prikazi i klikovi se broje; povijest zakupa se ne briše.
- **Brojke za prodaju** (Sprint 22): statistika u adminu; javno tek kad se imamo čime hvaliti.
- **Bez AdSensea**; partnerske poveznice možda kasnije.
- **Pretplata** (ugrađeno, Paddle, testirano u sandboxu): 3,99 € mjesečno ili 29,99 € godišnje, proba 14 dana, otkaz jednim klikom.
  Danas otvara starije dane Fahrtenbucha i povijest liga. **Cijena 3,99 €/mj. potvrđena 25. 11.** Duel nosi pretplatu:
  Fahrscheini (besplatni 7 dana, iz Aboa 300–400 mjesečno, paket 2000 za ~30 € samo za pretplatnike kad potroše svoje);
  pretplatnik smije ista pitanja igrati ponovno bez ulaska u rezultat; ostatak paketa otvoren
  (`../AC_Sprint/IDEJA_Duell_drugi_kviz.md`, odjeljak 7).
- **Troškovi:** ≈ 50–100 € mjesečno kod 10 000 igrača dnevno; realan udio pretplatnika 2–5 %.

---

## 4. Prijava i račun

- Igra se može igrati **bez prijave**; prijava se nikad ne nameće.
- **Danas:** e-pošta i jednokratni kod (bez lozinke).
- **Odluka Kresimira 23. 11. 2026: dolazi i prijava Googleom i Appleom** („to je danas standard“) – zamjenjuje odluku od 17. 11. („bez Googlea i Applea“).
  Dodatak 25-0: Google odmah, Apple kad bude plaćen račun (prije Sprinta 33).
- Što uz to treba znati (provjereno 23. 11. 2026 u dokumentaciji Supabasea i Mete):
  - Supabase podržava Google, Apple, Facebook i dvadesetak drugih davatelja.
  - **Google** ne radi u preglednicima unutar aplikacija (Instagram, TikTok – pouka iz Dokle) → e-pošta s kodom ostaje.
  - **Apple** traži plaćeni Apple Developer račun i tajni ključ koji se obnavlja svakih 6 mjeseci.
  - **Facebook** je moguć, ali traži provjeru tvrtke kod Mete – nije odlučeno.
- Igrač dobiva ime „Fahrgast-…“, nadimak po želji; Heimat dobrovoljno.

---

## 5. Tehnika

- **Igra:** web, Next.js (`B_App/web`). **Cloudflare Worker** služi igru i slaže javne stranice (`B_App/worker`).
- **Supabase (Frankfurt):** baza, prijava i funkcija `fahrt` – pravila i provjera odgovora su na poslužitelju.
- **Admin** (moderacija, statistika) i **Editor-aplikacija** (pitanja, popisi) rade lokalno.
- **E-pošta:** Scaleway za kodove, Zoho za `kontakt@wieweit.com`. **Plaćanje:** Paddle. **Analitika:** Cloudflare Web Analytics, bez kolačića.
- **Aplikacija u trgovinama** (Google Play, App Store) nije u planu do objave; ikona za početni zaslon mobitela dolazi u Sprintu 28.
  Razrada iz 16. 11. je u arhiviranoj verziji.

---

## 6. Sadržaj i moderacija

- **Katalog:** izdanje e01, 24 grupe i **1.642 pitanja (~122.000 odgovora)** nakon Sprinta 53 (1. 12. 2026: dopuna očitih svakodnevnih
  odgovora + 202 šira sestrinska pitanja; ništa se ne briše, samo dodaje); pitanje se ne ponavlja; nova izdanja otprilike svaka tri mjeseca.
- **Njemački master („Master 0“, odluka Kresimira 2. 12. 2026):** sav sadržaj nastaje prvo na njemačkom (tekstovi, rečenice, opisi, izbor
  distraktora kao šifre); hrvatski, engleski i ostali jezici su **prijevodi njemačkog** (među sobom paralelno, nikad paralelno s njemačkim) –
  isto značenje, po mogućnosti isti gradivni elementi rečenice, **ništa dodano, izmišljeno ni izostavljeno**; povezuje ih šifra.
- **Prostorna pripadnost pitanja (Sprint 54, 1. 12. 2026):** svako pitanje vrijedi na jednoj razini – **svijet** · **kontinent** (EU, NA, SA, OZ;
  Amerika = dva kontinenta) · **regija** = kulturna skupina zemalja, ne jezik (DACH, Benelux, Norden, Britansko otočje, Iberija, Baltik,
  Balkan, Sjeverna Amerika, Latinska Amerika) · **zemlja**. Uz to: odgovori `universal` (jezgra se prevodi) ili `lokal` (svaka zemlja svoj popis)
  i predložak za lokalni ekvivalent („Bundesland“ → upravna jedinica vlastite zemlje). Prvi rezultat: ~70 % kataloga je opće znanje.
- **Pripadnost odgovora:** i „univerzalno“ pitanje nema svugdje isti popis – **jezgra** (vrijedi svugdje, prevodi se) + **dodaci** po regiji/zemlji
  (Fluss: Dunav svi, Sava u HR, Paraná u BR); popis za zemlju = jezgra + njezini dodaci; **rijetkost po zemlji**. Odgovori se označavaju pri prijevodu po zemlji.
- **Nalazi u zasebnim datotekama po šifri** (klasifikacija, prijevodi …), spajanje kasnije. **Kad se sadržaj očisti, sva pitanja idu u bazu**
  (Katalog, Duell, Weiche, Lernen) – datoteke su bile dobre za nastanak, za masovan rad su prenezgrapne.
- **Popisi odgovora:** početna rijetkost iz posjećenosti Wikipedije; čišćenje prije uvoza – u bazu idu samo čisti podaci.
- **Novi točni odgovori** vrijede taj dan; u stalni popis ulaze uz Kresimirovo odobrenje. Tipfeleri i sinonimi su trajni aliasi.
- **Duel-pitanja:** dva prolaza – Gemini prvi popis, ChatGPT kontrola.
- **Ciljne skupine (7. 12. 2026):** sadržaj i igre po **jeziku + području** – 12 skupina (de-DE, de-AT, de-CH, hr-HR, sr-RS, bs-BA,
  hr/sr/bs-DACH = dijaspora, en-GB, en-US, en-AU); svako pitanje i svaki odgovor pripada jednoj skupini (ista šifra može postojati u više skupina
  kao kopija za prilagodbu). Detalji: `wie-weit-ciljne-skupine-i-ed02.md`.
- **ed_02 = paket za lansiranje:** 120 temeljito pročišćenih pitanja (24 grupe × 5 = 15 dana × 8) po skupini; ed_01 (~1.500) ostaje bazen.
  de-DE pripremljen 7. 12. (168 kandidata, izbor 5 od 7 u editoru).
- **Editor je dio admina** (Sprint 71): Editor › Katalog – tekst, odgovori, aliasi, učestalost A–F, KI-pomoć (prompt → LLM → Primijeni),
  premještanje u izdanje, kopija u skupinu. Generator slaže pakete po skupini i izdanjima (Sprint 70).
- **Tim:** Kresimir i Claude; ChatGPT i Gemini za pripremu sadržaja i drugu provjeru.

---

## 7. Put do objave

| Sprint | Što |
| --- | --- |
| 25 | Greške, netočni i suvišni tekstovi |
| 26 | Tok vožnje i duela na mobitelu |
| 27 | Prvi dolazak |
| 28 | Tagesbilanz i „što sad?“ |
| 29 | Navigacija i struktura |
| 30 | Duell V2 |
| 31 | Pristupačnost i dosljedan izgled |
| 32 | Reisen, Bahnhöfe i ostatak pregleda |
| 33 | Test s pravim ljudima i njemački tekstovi |
| 34 | Završna UX korekcija i odluka „ide / ne ide“ |
| 35 | SEO, privatnost, sigurnost i operativa |
| 36 | Migracija, QA i lansiranje – prvi put na internetu |
| **37** | **Izvlačenje teksta iz koda – temelj za više jezika; izvršava se prvi, prije 33** |

Sprintovi 25–32 ispravljaju 83 nalaza procjene UI/UX od 23. 11. Sprintovi 01–32 su završeni i istestirani (`../AC_Sprint/Done/`,
stanje 25. 11.). Tržište: prvo Njemačka; ostali jezici i države poslije – vidi odjeljak 7a.

## 6a. Mod učenja jezika (Sprint 52, koncept 1. 12. 2026 – nije započet)

- **Mala podrška učenju, ne tečaj:** učimo **čitati i prepoznati kako se riječ piše**. Pošteno obećanje: „kroz igru uvježbaš riječi i kako se pišu“.
- **Abo-pogodnost**, poseban ulaz na naslovnici, napredak vezan uz račun (razmaknuto ponavljanje). Bilo koja kombinacija jezika: materinji = sučelje, ciljni = sadržaj.
- **Samo ABCD** (bez upisa, zvuka i gramatike kao predmeta): **vokabular** (opis → riječ), **cloze** (rečenica s prazninom), **pravopis** (4 zapisa, 1 točan).
- Dvostruka vrijednost: prodajni alat za Abo i **laka pitanja** (glagoli, pridjevi, brojevi) kojih glavnoj igri nedostaje.
- **Temelj – zajednički rječnik po šiframa** (`B_App/content/lernen/`): **5.814 šifri** `W-PP-NNNN` (šifra = jedno značenje, prevodi se);
  `wortliste_hr.tsv` i `wortliste_de.tsv` (riječ po šifri, rod/vid, razina, čestoća, napomena za prevoditelje na jeziku liste);
  `begriffe.tsv` s hrvatskim objašnjenjem (`znacenje`) i **engleskim opisom za prevoditelje (`meaning`)** – kao `description` u Flutteru.
- Brojevi (računi, zapis riječima po pravilima CLDR) i boje (pločica u boji) dolaze posebno. Latinski – Kresimirov prijedlog kao prvi dodatni jezik.
- **Prije prijevoda na ostale jezike:** 88 šifri „provjeriti“ (hr/de/en se ne slažu) i pravilo za sinonime (324 para „isto kao“); hrvatski provjerava
  Kresimir, njemački njegova djeca. Prijevod po šifri iz `meaning` + hr/de/en. Grokovi prijevodi (`../AC_Sprint/Arhive-Not-Done/SPRINT-52-01-Grok/`) odbačeni – neupotrebljivi.
- Detalji: `../AC_Sprint/Done/52_Sprint_Mod_Ucenja_Jezika.md`.

---

## 7a. Jezici i države (odluka Kresimira 25. 11. 2026)

- Cilj: više država i više izvornih govornika – **ista mehanika i isto sučelje, drugi jezik sučelja i pitanja**.
- **Svaki jezik igra na karti svoje zemlje** (francuski – Francuska, talijanski – Italija, turski – Turska …).
- **Njemačka, Austrija i Švicarska su tri zasebna jezika** (de-DE, de-AT, de-CH), svaki sa svojom kartom – svatko voli vidjeti „svoj“ njemački.
- **Promjena dana prema vremenskoj zoni domicilne države** svake igre.
- **Igrači se grupiraju po jeziku, ne po državi** u kojoj žive; za svaki jezik posebni popisi pitanja – samo tako je igra fer.
- **Freundesliga je unutar jednog jezika**; jedan igrač smije igrati više jezika/država.
- PWA: igra se instalira s iste stranice, sa sučeljem na jeziku korisnika.
- Prvi korak: **Sprint 37 – izvlačenje teksta iz koda**, izvršava se prije svega ostalog (`../AC_Sprint/37_Sprint_Izvlacenje_teksta.md`).
- **Tri jezika igrača i karta (odluke Kresimira 2. 12. 2026):**
  - **materinji jezik** (s kojeg uči – Lernen; uvijek promjenjiv u profilu) · **jezik sučelja** (gumbi, tekstovi) · **jezik pitanja** (bira igrač);
    sva tri se zadano postavljaju na jezik uređaja; ako se sučelje i pitanja razlikuju, igra pita **na kojoj karti** igrač želi voziti
    (pri prvom otvaranju, kasnije u Fahrgastu).
  - **Pitanja dana zajednička po jezičnoj varijanti** (jezik-ZEMLJA: es-MX ≠ es-AR, de-DE ≠ de-AT); **rijetkost** po toj varijanti preko svih karata.
  - **Ljestvice zajedničke po paru karta + jezik pitanja.** Karta određuje trasu, kolodvore i lokalna pitanja s rute (moraju postojati na jeziku
    pitanja, inače pitanje iz kataloga). Jezik pitanja smije biti drukčiji od zemlje karte.
  - **Svaka zemlja: standardizirana karta** – ~81 veliki kolodvor + regije s ~50 kolodvora; kolodvori sa šiframa, linije = popisi šifri kolodvora.
  - **Učitava se samo što treba:** jezik uređaja; promjena jezika učita novi i obriše stari s uređaja. Sadržaj (i Lernen) je u bazi za sve jezike,
    uređaj drži samo svoje jezike. Plan dana po jezičnoj varijanti (danas po igri) – promjena za sprint novih zemalja.

---

## 8. Otvorena strateška pitanja

1. Što pretplata nudi uz Fahrscheine (cijena 3,99 € potvrđena; ostatak paketa – `IDEJA_Duell_drugi_kviz.md`, odjeljak 7.4).
2. Facebook prijava – da ili ne (Google i Apple su u dodatku 25-0).
3. Kako doći do prvih 1.000 igrača (TikTok, Instagram, lokalni mediji) – marketinga još nema.
4. Redoslijed jezika i država (de-AT, de-CH, fr-FR …) i adrese po jeziku – kada (odjeljak 7a).
5. Aplikacija u trgovinama – da ili ne, i kada.
6. BFSG – vrijedi li izuzeće za najmanje tvrtke (pravna provjera prije objave).

Otvorena pitanja pojedinih sprintova su na kraju svakog sprint-dokumenta.

---

## 9. Naziv, domene i žig

| Tema | Odluka | Datum |
| --- | --- | --- |
| Naziv | „Wie weit?“ (pandan „Dokle?“); brend s upitnikom, domena spojeno | 16. 11. 2026 |
| wieweit.com | glavna domena, Cloudflare Registrar | 16. 11. 2026 |
| wieweit.eu | Namecheap, preusmjerava se na .com | 16. 11. 2026 |
| wieweit.at, wieweit.ch | INWX, preusmjeravaju se na .com | 16. 11. 2026 |
| wieweit.de | zauzeta (privatna testna stranica); bez akcije, ponuda tek ako igra uspije | 16. 11. 2026 |
| Vozila | neutralna imena (Schnellzug, ne „ICE“); prava marka dolazi samo kao označeni sponzor | 16. 11. 2026 |

**Odbačeni nazivi:** wohinheute.eu (zauzeta, a „Wohin heute?“ zvuči kao vodič za izlaske), kilometerfresser.eu (koristi je motoristička zajednica od 2006.).

Sljedeća dva odlomka prepisana su doslovno iz verzije od 16. 11. 2026.

### Provjera žiga „Wie weit"

1. TMview (tmdn.org/tmview): pretražuje DPMA, EUIPO i nacionalne urede odjednom.
2. Filtrirati Nice klase 9 i 41 (po želji 42), status „Registered" i „Filed".
3. Probati varijante: „Wie weit", „Wieweit", „Wie-weit", uključiti slične rezultate.
4. DPMAregister izravno (register.dpma.de → Marken → Einsteigerrecherche), zbog najsvježijih prijava.
5. EUIPO eSearch plus s klasama 9 i 41.
6. Švicarska posebno: swissreg.ch, ako nije u TMview.

„Wie weit" je obična fraza, pa je teško registrirati sam naziv. Ako igra uspije, vrijedi registrirati logo (naziv + grafika).

### Rezultat provjere (16. 11. 2026)

| Provjera | Rezultat |
| --- | --- |
| TMview „wie weit" (19 pogodaka) | Nema registriranog „Wie weit" kao samostalnog naziva. Jedini blizak: „Wie weit würdest Du gehen ?!" (terre des hommes Deutschland e.V., DE, kombinirani žig, klase 16, 35, 36, 38, 41, 45, registriran). Nizak rizik, ali u logu i komunikaciji izbjegavati „…würdest du gehen" i njihov crveni rukopisni stil. „Wie weit wirst du gehen?" (First1 Networks, klase 25, 28, 41) je istekao. Ostalo su nevažni pogoci („wie weiter", „Wien", „zweit"). |
| TMview „wieweit" | Samo „konfliktwieweiter.ch" (CH, klase 1 i 13, Ended), nevažno |
| EUIPO | Nema pogodaka |
| Werktitel: Google Play, App Store, web | Nema igre ni aplikacije „Wie weit" |

Zaključak: zeleno svjetlo za „Wie weit?". Ovo je vlastita procjena, a ne pravni savjet.

**Dopuna 29. 12. 2026.:** wieweit.org je stranica za sustavni coaching i razvoj timova (Njemačka; domena od 23. 12. 2025., dakle prije naše). Drugi posao, drugi logotip i boje. TMview za „wieweit“ i dalje samo „konfliktwieweiter.ch“ (istekao), pa ni oni nemaju objavljen žig. U oglasima ne koristiti njihovu rečenicu „Wie weit willst du gehen?“ ni ljubičasto-tirkizni W.

---

## 10. Uzor: Dokle? (dokle.eu)

Prepisano doslovno iz verzije od 16. 11. 2026.

### Činjenice

- Autor: Alan Baudoin, hrvatski TikToker i softverski inženjer. Igru je razvio uz pomoć AI-ja („vibe coding").
- Razvoj: oko 2 tjedna, tjedan izrade i tjedan testiranja s desetak prijatelja.
- 32.000 partija u prvih 24 sata, 120.000 igrača u 4 dana. Na dan #15 bilo je 116.579 završenih partija u jednom danu.
- Brojke su interno konzistentne (iza + ispred + ti = ukupno, postotak odgovara), a o igri je pisalo desetak hrvatskih portala. Brojke dolaze od autora, ali hype je stvaran.
- Regionalne verzije: dokle.eu/ba („Dokle, bolan?", Bijeljina → Neum) i dokle.eu/rs.
- Ruta HR: Vukovar → Zagreb → Pula (trajekt Merag–Valbiska) → Split → Dubrovnik (1.200 km) → Budva (1.800 km).
- Zarada: „Dokle Više?" za 2,99 €/mj.: ponovno igranje, propušteni dani, druge karte.

### Tehnika (iz F12)

| Dio | Što koriste |
| --- | --- |
| Framework | Next.js (App Router) s Turbopackom |
| Auth i baza | Supabase (kolačići `sb-…-auth-token`) |
| Prijava | Google One Tap (`g_state`) |
| Praćenje igrača | HttpOnly kolačići `dokle_pid` i `dokle_dev` (UUID igrača i uređaja, anonimno prije prijave) |
| Karta | Jedna statična slika `map/hr-okolica.webp`; reljef iz AWS Terrain Tiles (SRTM, GMTED2010, ETOPO1), granice i rijeke iz Natural Earth |
| Ruta | Unaprijed zadana linija; kilometri su udaljenost duž nje, bez pravog rutiranja |
| Statistika | Endpoint `utrka?dan=YYYY-MM-DD` (0,3–0,7 kB) |
| Zvuk | Sintetiziran u pregledniku (Web Audio API) |
| Fontovi | Overpass, Barlow Semi Condensed, vlastiti „Dokle Tocka" (stil prometnih znakova) |

### Kako rješavaju teške dijelove

- **Validacija:** opis granica svake kategorije, više pokušaja po kategoriji, gumb „Prijavi da fali" (igrač odabere koji nepriznati pokušaj želi da se računa).
- **Hladni start:** početna rijetkost svakog odgovora je procjena Claudea kombinirana s pregledima stranice na Wikipediji u zadnjih 365 dana. Ta procjena čini 25–75 % konačne rijetkosti, a ostatak određuju odgovori igrača. Otvorena pitanja se više oslanjaju na igrače, a mjerljiva na procjenu.
- **Sadržaj:** autor svaku večer pregleda 8 pitanja za sljedeći dan. Rezerva je oko 45 dana.
- **Moderacija:** oko 3.000 prijava dnevno, otprilike pola su gluposti. Sve se radi ručno. I s više od 6.000 prihvaćenih odgovora, pitanje „Strani film" i dalje je dobivalo desetke filmova kojih nema u bazi.
- **Sadržaj koji nastaje sam:** „Biser dana" (najsmješniji krivi odgovori, npr. 1.038 ljudi je upisalo „Kanada" kao saveznu državu SAD-a), „Glas naroda" (top 3 i „Sjetio se samo jedan").
- **Problemi:** infrastruktura je na dan lansiranja zapela.

### Lekcije iz changeloga (dokle.eu/ceste, prvih 15 dana)

Dokle? je u prvih 15 dana (1.–16. 11. 2026) objavio 44 promjene. Što preuzimamo:

**Prepoznavanje odgovora (najviše posla nakon lansiranja)**
- Približno napisan duži naziv → „Meinst du X?" (D3). Gumb **Nein** / Esc šalje točno upisano (D12).
- Jedna riječ („Müller") → ponudi najčešći odgovor s tom riječi (D13).
- Dvosmisleno ime (otac/sin, dva grada istog imena) → zamoli dopunu, ne „nema odgovora" (D11).
- Za mjesta jedan službeni izvor (kod njih popis naselja 2021.), da granica bude jasna (D4).
- Opis pitanja vizualno istaknut; igrači ga inače ne čitaju, a on sužava što vrijedi (D10).
- Odbijeni pokušaji u zasebnoj kartici, s razlogom odbijanja (D8, D12).

**Bodovanje i ruta**
- Rijetkost se ne smije mijenjati od prvih igrača dana: početna procjena vrijedi dok nema dovoljno odgovora (D1).
- Duljinu rute kalibrirati prema maksimumu: kod njih su svi prijevozi morali dobiti +20 %, da 8 najbržih stigne do cilja (D1).
- Cilj tek kad je stvarno dosegnut; ispod toga zadnje mjesto i koliko fali (D12).
- „Radar": nemoguće visok rezultat (kod njih > 1.800 km od 1.200) = kazna (D13).
- Naknadno priznat odgovor preračunava se svugdje, i u ligama (D13), bez zastoja igre (D14).

**Tijek pitanja i mobitel**
- Štoperica po pitanju, uz **5 s za čitanje** prije starta (bilo 3 s) (D8). → otvorena odluka za nas.
- S otvorenom tipkovnicom pitanje, opis i polje vidljivi bez skrolanja (D8).
- Pošalji radi na prvi dodir, ne zapinje kad mreža zakaže, igra sama pokušava ponovno (D7, D13).

**Prijava i infrastruktura**
- **Google prijava ne radi u preglednicima unutar aplikacija (Instagram, Messenger)** → prijava bez skočnog prozora (D4). Za nas kritično zbog TikToka i Instagrama.
- Navala u ponoć: 7. dan vlastiti server, 9. dan brži sustav za start i provjeru (D7, D9). Test opterećenja prije lansiranja je obavezan.
- Zvuk: jedan zvuk odjednom, bez playera na zaključanom ekranu iPhonea (D9, D12).

**Društveno i zarada**
- Glas naroda od 1. dana, Biser dana s glasanjem od 7. dana.
- Prijave „fali odgovor" vezane uz račun; status na profilu; ponovno slanje s poveznicom na dokaz (D7).
- Lige: reset tablica, postavke, poruke („putokaz"), reakcije, zastavica uz odgovor s druge rute (D7–D15).
- **Dokle Više?** (D8): ponovna igra, arhiva, statistika, vlastito vozilo, druge karte (Italija, **Njemačka**, Nepal).
- **Sponzorirano vozilo** (D15): avion je bio „Croatia Airlines", sada ga do 1. 12. zamjenjuje „HT optika". Model zarade bez pretplate i reklama, zanimljiv za DACH.
- Regionalne verzije 10. dan; u ligama se broji prva odigrana država (D10).

### Lekcija

Kod je gotov za 1–2 tjedna. Stalni posao su svakodnevni popisi odgovora i moderacija. Autorova prava prednost bila je distribucija, jer je već imao veliku TikTok publiku.

---

## 11. Tržište DACH

Prepisano doslovno iz verzije od 16. 11. 2026.

- U pretrazi nije nađena dnevna igra u stilu Pointlessa na njemačkom gdje anketu čine odgovori ostalih igrača.
- Srodno postoji: „Null gewinnt" (njemački Pointless na Das Erste, 2012–2013, ugašen), Krillion (krillion.lol, ista logika, ali na engleskom), Stadt Land Fluss aplikacije (nisu dnevne, nema zajednice), Familien-Duell (obrnuta logika, nagrađuje najčešći odgovor).
- Prednost: ljudi su jako vezani za svoj Landkreis, Bundesland i Kanton, a to je gorivo za lige i dijeljenje.
- Rizik: autori Dokle? ili netko drugi mogu prvi napraviti njemačku verziju.

---

## Izvori

- [dokle.eu](https://dokle.eu/)
- [Bug.hr – intervju s autorom Dokle?](https://www.bug.hr/zabava/domaci-tiktoker-napravio-igru-koja-je-u-manje-od-24-sata-postala-hit-64050)
- [Net.hr – 120.000 igrača u 4 dana](https://net.hr/hot/zvijezde/igra-dokle-zaludila-je-tisuce-igraca-a-njezin-autor-otkrio-to-mi-nije-bilo-na-kraj-pameti-362731d8-db8c-11f1-96ed-9600040c8f8e)
- [BH-index – Dokle, bolan?](https://www.bh-index.com/dokle-bolan-stigao-u-bih-rijetki-odgovori-ubrzavaju-put-od-bijeljine-do-neuma/)
- [Null gewinnt – Wikipedia](https://en.wikipedia.com/wiki/Null_gewinnt)
- [Krillion – SimilarLabs](https://similarlabs.com/de/p/krillion)
- [BKG – Nutzungsbedingungen VG250](https://sgx.geodatenzentrum.de/web_public/gdz/lizenz/deu/nutzungsbedingungen_vg250.pdf)
- [OpenFreeMap](https://openfreemap.org)
- [Protomaps – Cloud Storage for PMTiles](https://docs.protomaps.com/pmtiles/cloud-storage)
- [Dokle? – Stanje na cestama (changelog)](https://dokle.eu/ceste)
- [Projektni koncept (online dokument)](https://claude.ai/artifact/SoUSs5vojPtufgLdTN3kwX)
- [Supabase – Social Login](https://supabase.com/docs/guides/auth/social-login) i [Sign in with Apple](https://supabase.com/docs/guides/auth/social-login/auth-apple) (prijava, 23. 11. 2026)
- [Meta – Access Levels](https://developers.facebook.com/docs/graph-api/overview/access-levels/) (Facebook prijava, 23. 11. 2026)
