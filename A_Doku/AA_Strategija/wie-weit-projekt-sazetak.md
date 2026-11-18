# „Wie weit?" – sažetak projekta

*Stanje: 16. 11. 2026 · Gewerbe: dabrory.games · Domene: wieweit.com (glavna), wieweit.eu, wieweit.at, wieweit.ch*

Dnevna web-igra za njemačko govorno područje (Njemačka, Austrija, Švicarska) po uzoru na hrvatsku igru **Dokle?** (dokle.eu). Svaki dan ima 8 kategorija. Točan odgovor koji je dalo manje igrača donosi brže vozilo i više kilometara na putovanju po karti.

---

## 1. Status i donesene odluke

| Tema | Odluka | Datum |
| --- | --- | --- |
| Projekt | Ide se u izradu kao zaseban projekt pod Gewerbeom dabrory.games | 16. 11. 2026 |
| Tržište | DACH: Njemačka, Austrija, Švicarska | 16. 11. 2026 |
| Struktura | Tri odvojene rute (DE, AT, CH) koje se mogu kombinirati u DACH turu | 16. 11. 2026 |
| Naziv | „Wie weit?" (pandan „Dokle?"); brend s upitnikom, domena spojeno | 16. 11. 2026 |
| Domena .com | wieweit.com, kupljena na Cloudflare Registraru | 16. 11. 2026 |
| Domena .eu | wieweit.eu, kupljena na Namecheapu, preusmjerava se na .com (razmatrana kao glavna, ostaje .com: navika upisivanja .com, Švicarska nije u EU) | 16. 11. 2026 |
| Domena .at | wieweit.at, kupljena na INWX-u, preusmjerava se na .com | 16. 11. 2026 |
| Domena .de | wieweit.de je zauzeta (privatna testna stranica „Hallo Welt"); bez akcije, ponuda tek ako igra uspije | 16. 11. 2026 |
| Domena .ch | wieweit.ch, kupljena na INWX-u, preusmjerava se na .com | 16. 11. 2026 |
| Žig i naziv | Provjera čista: nema registriranog „Wie weit"/„Wieweit" ni postojeće igre ili aplikacije s tim imenom (vidi 7.) | 16. 11. 2026 |
| Pravila igre | 8 pitanja; 30 s po pitanju + 5 s čitanja; neograničeno pokušaja dok traje vrijeme; promašaj = 0 km | 16. 11. 2026 |
| Vozila | 7 razina: zu Fuß 15 · Fahrrad 30 · Bus 50 · Auto 70 · Zug 90 · Schnellzug 110 · Flugzeug 125 km (ne „ICE“: marka DB-a); cilj 1.000 km (8 × Flugzeug); detalji u `B_App/content/regeln.yaml` | 16. 11. 2026 |
| Rute | Više ruta po Njemačkoj s raskrižjima; svaki dan druga ruta (grafički drugačije); svi istog dana voze istu rutu | 16. 11. 2026 |
| Pitanje s rute | Svaki dan nasumično zamjenjuje jedno od 8 pitanja | 16. 11. 2026 |
| Mreža točaka | 81 točka, svaki Bundesland barem jedna (Bayern 14, BW 11, NRW 10); `B_App/content/routen/orte.yaml` | 16. 11. 2026 |
| Mreže AT i CH | AT 30 točaka (svih 9 Bundesländer), CH 35 točaka (svih 26 kantona); kraće rute, km vozila skaliraju se s ciljem rute | 16. 11. 2026 |
| Prve rute DE | Flensburg → Lindau, Bad Füssing → Sylt, Aachen → Görlitz, Rügen → Zugspitze; 1.000 km u igri, po 2 raskrižja (oba kraka vrijede isto km); `B_App/content/routen/de_*.yaml` | 16. 11. 2026 |
| Pitanja s rute | 5 po točki; šifre LAND-REGIJA-KRATICA-NN (npr. DE-SH-FLE-01); mape po zemlji/regiji/točki u `B_App/content/routenfragen/`; pilot SH, HH, HB = 35 pitanja | 16. 11. 2026 |
| Dva načina dnevno | **Hinfahrt** (rijedak odgovor = više km, kao Dokle) i **Rückfahrt** (čest odgovor = više km, kao Familien-Duell), ista ruta unatrag; svaki ima svoj set od 8 pitanja; pitanja za Rückfahrt kreiramo posebno (`modus` u YAML); statistika odvojeno po načinu; cilj: 2× vrijeme na stranici i prikazi reklama | 16. 11. 2026 |
| Monetizacija | Cilj, ali ne za start: sponzorirano vozilo, reklame (Hin- i Rückfahrt = 2× prikaza), plaćena verzija; detalji u 7. | 16. 11. 2026 |
| SEO | Od prvog deploya sve što tražilicama treba: meta i OpenGraph tagovi, schema.org, sitemap, hreflang DE/AT/CH, indeksirane stranice dana; detalji u 5. | 16. 11. 2026 |
| Prototip 1 | Next.js u `B_App/web`, ruta Flensburg → Lindau, 14 dana, samo Hinfahrt; radi lokalno i na mobitelu u kućnoj mreži (`npm run mobil`). Na web (wieweit.com) se zasad ne diže ni u kojem slučaju | 16. 11. 2026 |
| Jackpot i radar | 🚀 Rakete +175 km za 2 ručno odabrana odgovora po kategoriji (točni, ali neočekivani/duhoviti); može se proći cilj (bonus-dionica Lindau → Alpe → Lugano); radar iznad 110 % planirane duljine trase (`radar_ab_km: 1100`; odluka 17. 11., prije 1.250) = −50 km; sve u `regeln.yaml` | 16./17. 11. 2026 |
| Popisi odgovora | Velike kategorije trebaju 200–500 odgovora (Dokle: 485 marki automobila, 1.048 za kupaonicu); dugi rep bez procjene dobiva visoku rijetkost; prioritet prije novih pitanja | 16. 11. 2026 |
| Karta u prototipu | Manja mjesta uz rutu (GeoNames, CC BY 4.0), dionice obojene po vozilu, putokaz sa sljedeća 3 grada, kamera prati / cijela ruta; početna stranica drugačija nakon odigrane partije (kraj puta + odbrojavanje) | 16. 11. 2026 |
| Koncept 2 (Bahn) | Željeznica umjesto cesta; karta = Netzplan cijele mreže; svaki dan 3 polazne i 3 krajnje stanice, igrač bira svoj par (Von/Nach); Hinfahrt kroz mrežu, završava u najbližem gradu (posjećen); Rückfahrt kreće odande s novim pitanjima (čest odgovor vozi dalje) prema polaznoj; tko se vrati = Meister; na kraju Fahrstrecke + Reisebericht od odgovora, glasanje za najbolju priču dana. Detalji u 4. | 16. 11. 2026 |
| Prototip 2 | Koncept 2 u `B_App/web`: Fahrkarte Von/Nach (3 × 3 po danu), Netzplan cijele DE mreže (81 stanica, 153 veze), Hinfahrt → Endstation → Rückfahrt (1 − rijetkost) → Streckenmeister, Tagesbilanz s Fahrstrecke i Reiseberichtom; 7 dana; svijetla tema osnovna + tamna (prekidač) | 16. 11. 2026 |
| Tim | Kresimir + Claude (razvoj i sadržaj); ChatGPT po potrebi kao druga provjera činjenica | 16. 11. 2026 |

**Odbačeni nazivi:** wohinheute.eu (zauzeta, a „Wohin heute?" zvuči kao vodič za izlaske), kilometerfresser.eu (koristi je motoristička zajednica od 2006.).

---

## 2. Uzor: Dokle? (dokle.eu)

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

## 3. Tržište DACH

- U pretrazi nije nađena dnevna igra u stilu Pointlessa na njemačkom gdje anketu čine odgovori ostalih igrača.
- Srodno postoji: „Null gewinnt" (njemački Pointless na Das Erste, 2012–2013, ugašen), Krillion (krillion.lol, ista logika, ali na engleskom), Stadt Land Fluss aplikacije (nisu dnevne, nema zajednice), Familien-Duell (obrnuta logika, nagrađuje najčešći odgovor).
- Prednost: ljudi su jako vezani za svoj Landkreis, Bundesland i Kanton, a to je gorivo za lige i dijeljenje.
- Rizik: autori Dokle? ili netko drugi mogu prvi napraviti njemačku verziju.

---

## 4. Igra

### Koncept 2: Bahn-Netz (odluka 16. 11. 2026)

Zamjenjuje jednu fiksnu rutu dnevno. Osnovni princip ostaje: rjeđi odgovor vozi dalje.

- **Tema:** željeznica (Bahn), ne autoceste. Karta je Netzplan (shema linija kao S-/U-Bahn plan) cijele mreže DE/AT/CH, vizualni jezik dabrory loga (točke i crte).
- **Početna stranica = tražilica voznog reda:** polja **Von** i **Nach**. Svaki dan zadajemo **3 polazne i 3 krajnje stanice**; svaki igrač bira svoj par (9 kombinacija). Ponuda je ista za sve igrače tog dana.
- **Hinfahrt:** put ide kroz mrežu od Von prema Nach (najkraći put kroz mrežu, raskrižja mogu ponuditi izbor). Ovisno o km igrač završava u **gradu najbližem toj udaljenosti**; taj grad je posjetio (žig/zbirka).
- **Rückfahrt:** kreće **tamo gdje je Hinfahrt stala**, s **novim pitanjima obrnutog učinka** (najčešći odgovor vozi najdalje). Cilj je vratiti se na polaznu stanicu.
- **Meister:** tko se u Rückfahrtu vrati do polazne stanice, prešao je dionicu u oba smjera („Streckenmeister Göppingen–Hamburg“).
- **Kraj dana:** svi prođeni gradovi spajaju se u jednu **Fahrstrecke**, uz **Reisebericht** – kratku priču složenu od igračevih odgovora. Igrači glasaju za **najbolju priču dana** (namjerno drugačije od Dokleova „Biser dana“, koji glasa za krive odgovore).

Otvoreno za razradu:
- Kalibracija po paru: svaki par ima drugu duljinu; km vozila skaliraju se prema duljini puta (8 × najbrže = cilj), a usporedba igrača u % puta ili po paru.
- Rückfahrt: fiksni km po vozilu (tko je daleko otišao, ima dalek put natrag – napetost) ili skaliranje prema Hinfahrtu.
- Pitanje s rute: iz polazne stanice, grada u kojem se stoji ili grada kroz koji se prolazi.


### Rute

| Ruta | Prijedlog smjera | Napomena |
| --- | --- | --- |
| DE | sjever → jug, završava na Bodenskom jezeru (Lindau) | prva za prototip |
| AT | zapad → istok, Bregenz → Beč | spaja se na DE kod Bodenskog jezera |
| CH | Bodensko jezero (St. Gallen ili Konstanz) → Ženeva | spaja se na DE ili AT |

**Kombiniranje:**
- Igrač bira domaću rutu, a može igrati i druge dvije.
- Kilometri svih odigranih ruta zbrajaju se u DACH turu s vlastitom ljestvicom.
- Rijetkost se računa po ruti, pa manje zemlje nisu u nepovoljnom položaju.
- Sadržaj: 6–7 zajedničkih kategorija i 1–2 lokalne po ruti.

### Mehanika

- 8 kategorija dnevno, većinom zatvorene (savezne zemlje, kantoni, marke automobila, klubovi), najviše jedna otvorena. Svaka ima opis granica.
- Više pokušaja po kategoriji.
- Rijetkost → razina vozila → kilometri. Razine od pješačenja i bicikla do helikoptera, s lokalnim bojama (S-Bahn, Postauto, žičara).
- Svaki grad na ruti ima kratki šaljivi tekst, napisan jednom po ruti.
- Nakon igre: postotak igrača koje si prestigao, histogram, „Biser dana", „Glas naroda".
- Zadržavanje: kartica za dijeljenje s emoji vozilima, streak, lige po regiji, privatne lige, DACH tura.
- Reset u ponoć po srednjoeuropskom vremenu.

### Regije za lige

| Zemlja | Razina 1 | Razina 2 | Izvor granica |
| --- | --- | --- | --- |
| Njemačka | 16 Bundesländer | oko 400 Landkreisa i kreisfreie Städte | BKG VG250 (dl-de/by-2-0, besplatno uz navod „© BKG (godina) dl-de/by-2-0") |
| Austrija | 9 Bundesländer | Bezirke | provjeriti licencu (data.gv.at) |
| Švicarska | 26 Kantone | Bezirke | provjeriti licencu (swisstopo) |

VG250-EW sadrži i broj stanovnika po općini, što može poslužiti za težinu ili bodovanje.

### Jezik

- Normalizacija: mala slova, ä→ae, ö→oe, ü→ue, ß→ss, bez članova.
- Regionalni sinonimi broje se kao isti odgovor: Tomate = Paradeiser, Kartoffel = Erdäpfel, Fahrrad = Velo.

---

## 5. Tehnika

### Arhitektura

```mermaid
flowchart TB
    subgraph Klijenti
        WEB["Web igra (faza 1)<br/>Next.js ili lagan HTML/JS<br/>Cloudflare Pages"]
        APP["Flutter app (kasnije)<br/>iOS i Android"]
        ADM["Admin alat<br/>pregled pitanja i prijava"]
    end
    subgraph SB["Supabase, regija Frankfurt"]
        AUTH["Auth<br/>Google prijava, anonimni ID"]
        EF["Edge Functions<br/>validacija, bodovanje, statistika"]
        PG["Postgres<br/>kategorije, odgovori, igrači, lige, rute"]
    end
    CRON["Cron u ponoć"]
    LLM["LLM API<br/>popisi odgovora, predsortiranje prijava"]
    WEB --> SB
    APP --> SB
    ADM --> SB
    EF --> PG
    CRON --> SB
    SB --> LLM
```

- **Načelo:** sva logika (validacija, bodovanje, statistika) je na serveru. Klijenti samo šalju odgovore i prikazuju rezultat.
- **Web prvo:** igrači dolaze preko linkova (TikTok, WhatsApp), pa je brzo prvo učitavanje presudno.
- **Backend:** Supabase u Frankfurtu (DSGVO). Alternativa: Cloudflare Workers + D1 + Cron Triggers.
- **Karta:** statična slika po ruti s iscrtanim reljefom, ruta kao linija preko nje. Interaktivna karta nije potrebna.
- **Opterećenje:** prije lansiranja testirati nekoliko tisuća istovremenih predaja.

### Flutter ili web?

- Flutter daje Android, iOS i web iz jednog koda. Slaba točka mu je baš web: nekoliko MB prije prvog prikaza, nesiguran unos teksta na mobilnom Safariju, nema SEO-a ni pregleda linka.
- Preporuka: web za lansiranje, Flutter za aplikacije u drugoj fazi, a backend dijeljen od prvog dana.
- Ako sve ide u Flutter: izmjeriti vrijeme učitavanja na prosječnom Android mobitelu preko mobilnih podataka i dodati laganu HTML ljusku dok se Flutter učitava.

### Put do aplikacije na mobitelu

| Razina | Trud | Napomena |
| --- | --- | --- |
| PWA | sat-dva | `manifest.json` + service worker; push na iOS-u samo kad je dodana na početni zaslon |
| Google Play preko TWA | dan | PWABuilder ili Bubblewrap; organizacijski račun s D-U-N-S već postoji |
| App Store preko Capacitora | nekoliko dana | Apple odbija golu web stranicu u omotu (smjernica 4.2); potrebni nativni dodaci (push, haptika, widget); za iOS build treba Mac |

Plaćanje digitalnog sadržaja u store aplikacijama ide preko Googlea i Applea (15 % za male developere; EU pravila se zbog DMA-a mijenjaju).

### Karte i geopodaci (ako zatreba više od statične slike)

- OpenStreetMap podaci, prikaz s MapLibre GL JS.
- Tile hosting: OpenFreeMap (besplatno, bez API ključa i limita) ili Protomaps PMTiles na Cloudflare R2 (bez troškova prometa).
- Pravo rutiranje po cestama (ako ikad zatreba): OSRM ili GraphHopper, rute izračunate unaprijed.

---


### SEO (od prvog deploya)

Jeftino je napraviti odmah, skupo naknadno. Igra se dijeli i traži („Wie weit Rätsel heute“, „tägliches Quiz“), pa tražilice i pregledi linkova moraju raditi od prvog dana:
- Statički ili server-renderiran HTML (Next.js SSG/SSR): naslov, opis i pravila vidljivi bez JavaScripta.
- `<title>`, meta description i canonical za svaku stranicu; `lang="de"` i hreflang `de-DE`, `de-AT`, `de-CH` za `/de`, `/at`, `/ch`.
- OpenGraph i Twitter Card (slika rute, naslov, opis), da link u WhatsAppu, Instagramu i Facebooku izgleda dobro.
- schema.org (JSON-LD): `WebApplication`/`VideoGame`, `Organization` (dabrory.games), `FAQPage` za pravila.
- `sitemap.xml`, `robots.txt`, favicon i web manifest (PWA).
- Indeksirane stranice dana i arhive („Wie weit? vom 16. 11. 2026“) i stranice ruta i gradova (lokalni tekstovi iz `texte_de.yaml`). Odgovori dana tek nakon isteka dana, da se ne spojla.
- Brzina (Core Web Vitals): mala karta (webp), bez teških skripti.
- Google Search Console i Bing Webmaster Tools odmah nakon prvog deploya; preusmjeravanja .eu/.at/.ch → .com ostaju 301.

## 6. Sadržaj i moderacija

Trajni posao, otprilike 30–60 minuta dnevno. Zato se alat za pregled gradi prije same igre.

**Tijek jedne kategorije:**
1. Kategorija i opis granica.
2. LLM generira popis valjanih odgovora s aliasima, tipfelerima i AT/CH varijantama.
3. Početna rijetkost: LLM procjena + pregledi stranice na de.wikipedia.org.
4. Pregled u admin alatu: klik odobri ili odbij, dopiši alias.
5. Kategorija ulazi u raspored za jednu, dvije ili sve tri rute. Cilj je rezerva od 30 ili više dana.

**Prijave igrača („Fehlt was?"):** LLM sortira prijave u tri hrpe (vjerojatno točno, glupost, nejasno). Čovjek potvrđuje prvu hrpu skupno i ručno gleda samo nejasne. Nakon odobrenja bodovi se automatski preračunaju.

**Pregled sadržaja:** Kresimir i Claude; za provjeru činjenica po potrebi i ChatGPT. Popis otvorenih provjera: `B_App/content/PRUEFEN.md`.

---

## 7. Pravno i poslovno

- Prijavljena djelatnost Gewerbea dabrory.games već pokriva web-igru.
- Impressum i Datenschutzerklärung od prvog dana (obavezno uz Google prijavu). Za AT i CH provjeriti dodatne zahtjeve.
- Bez analitike s kolačićima (Cloudflare Web Analytics) nema cookie bannera.
- Plaćanje na webu: Paddle ili Lemon Squeezy kao Merchant of Record (sami obračunavaju PDV za EU i Švicarsku).
- Rute kao putanje: `/de`, `/at`, `/ch`, `/dach`.

### Monetizacija (cilj, ne za start)

Prvo igra i navika igrača, zarada kad promet postoji. Modeli, od najvrjednijeg:

1. **Sponzorirano vozilo** (uzor Dokle: od 16. 11. do 1. 12. 2026 najbrže vozilo je „HT optika“ umjesto Croatia Airlinesa, bez linka, logo vozi po karti). Marka plaća paušal za razdoblje i postaje dio igre: vidi je svaki igrač, kod najboljih odgovora i na podijeljenim rezultatima. Doseg mjerimo sami (partije, prikazi vozila). Primjer: „Diese Woche fliegst du mit …“.
2. **Reklame:** Hinfahrt i Rückfahrt daju dvostruko više posjeta i prikaza. Reklame ne smiju smetati igri (ne za vrijeme štoperice).
3. **Plaćena verzija** (uzor „Dokle Više?“): vlastito vozilo s vlastitom slikom, statistika, arhiva, lige; za vrijeme sponzorske kampanje pretplatnici zadržavaju svoje vozilo.

Pravila za DACH:
- Plaćeni sadržaj označiti („Anzeige“, „präsentiert von“), inače prijeti Abmahnung (UWG).
- Tuđe marke i logotipe samo uz ugovor. Šala s logom kao kod Dokle u Njemačkoj je rizična. Zato vozila imaju neutralna imena (Schnellzug umjesto ICE); prava marka dolazi tek kao sponzor.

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

---

## 8. Plan faza

```mermaid
flowchart LR
    P0["0 · Odluke<br/>naziv i domena ✓<br/>mreža i rute DE ✓<br/>pravila igre ✓"] --> P1["1 · Prototip DE<br/>1–2 vikenda<br/>14 dana ručnih pitanja<br/>test: obitelj, prijatelji"]
    P1 --> G1{"Je li zabavno?"}
    G1 -- da --> P2["2 · Alat za sadržaj<br/>admin i LLM pipeline<br/>moderacija prijava<br/>rezerva 30+ dana"]
    P2 --> P3["3 · Lansiranje DE<br/>web i PWA<br/>lige po Bundeslandu<br/>kartica za dijeljenje"]
    P3 --> G2{"Ima li stalnih igrača?"}
    G2 -- da --> P4["4 · Rute AT i CH<br/>lokalne kategorije<br/>DACH tura"]
    P4 --> P5["5 · App i pretplata<br/>Flutter<br/>push obavijesti<br/>plaćeni dodatak"]
```

Grube procjene (part-time uz Claude Code): igriv MVP 1–2 vikenda; robustna validacija, sadržajni pipeline, lige i plaćanje 1–2 mjeseca; održavanje sadržaja trajno.

---

## 9. Sljedeći koraci

- [x] wieweit.eu i wieweit.at dodane u Cloudflare (A zapisi @ i www → 192.0.2.1, proxied), nameserveri kiki/west postavljeni u Namecheapu i INWX-u
- [x] wieweit.eu: aktivna, 301 Redirect Rule „wieweit.eu to wieweit.com" (All incoming requests → `concat("https://wieweit.com", http.request.uri.path)`, preserve query string) radi
- [ ] wieweit.at: nakon aktivacije isto pravilo „wieweit.at to wieweit.com"
- [ ] wieweit.com: još nema DNS zapisa ni stranice (NXDOMAIN); riješiti s prvim deployem (Cloudflare Pages)
- [ ] wieweit.ch (kupljena na INWX-u): Cloudflare zona, nameserveri kiki/west u INWX-u, nakon aktivacije Redirect Rule „wieweit.ch to wieweit.com"
- [x] Provjera žiga „Wie weit": čisto, 16. 11. 2026 (vidi 7.)
- [ ] Odrediti trasu njemačke rute (početak, glavni gradovi, kraj kod Bodenskog jezera)
- [x] Tekstovi i lokalni pozdravi za 51 grad na 4 DE rute (`B_App/content/routen/texte_de.yaml`)
- [x] Kostur `B_App` (content/kategorien, plan/de, routen, tools, web) i `CLAUDE.md` s pravilima; sažetak ostaje u A_Doku
- [x] `tools/wikidata_kategorie.py`: Bundesländer DE/AT i Kantone CH s Wikidate, pregledi de.wikipedia, početna rijetkost
- [x] Wikidata skripta pokrenuta (model baza → varijante): 21 kategorija (Bundesländer, Kantone, elementi, zemlje, glavni gradovi)
- [x] `content/ideen.md`: 8 područja × 8 izvora, 271 ideja za kategorije
- [x] 94 kurirane kategorije za prototip (`quelle: llm`); ukupno 115 kategorija, 14+ po području za DE rutu = 14 dana
- [ ] Ručni pregled prema `B_App/content/PRUEFEN.md`
- [ ] `git init` u B_App (VS Code)
- [ ] Prototip DE

### Stanje 16. 11. 2026 (kraj dana) – sljedeće
- [x] Prototip Koncept 2 u `B_App/web` (Fahrkarte, Netzplan, Hin/Rück, Meister, Fahrtenbuch, Reisebericht, svi odgovori s km, teme)
- [x] 235 pitanja s rute, 115 kategorija s jackpotovima, engleski aliasi za zemlje i glavne gradove
- [ ] Pitanja za Rückfahrt (7 dana × 8; najčešći odgovor ne smije biti očit)
- [ ] Proširiti popise odgovora velikih kategorija na 200–500
- [ ] Kalibracija Rückfahrta i Streckenmeistera nakon igranja
- [ ] Pregled jackpotova i `B_App/content/PRUEFEN.md` (Kresimir)
- [ ] Netzplan kao shema linija (45°); mreže AT i CH
- [ ] Preostala pitanja s rute (NW, RP, SL, ostatak BW/BY, AT, CH)
- [ ] Pravna kontrolna lista (poglavlje 7)
- [ ] Git commit (od kostura ništa nije commitano)

## 10. Otvorena pitanja

- [ ] Točne trase ruta DE, AT i CH i točke spajanja
- [ ] Jesu li druge rute i DACH tura besplatne ili dio plaćenog dodatka
- [ ] Omjer zajedničkih i lokalnih kategorija po ruti
- [ ] Koliko sati tjedno je realno za projekt
- [ ] Kako doći do prvih 1.000 igrača (TikTok, Instagram, lokalni mediji)
- [ ] Prag za provjeru „Ima li stalnih igrača?"
- [ ] Next.js ili lagan HTML/JS za web klijent
- [ ] Sponzorirano vozilo kao model zarade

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
