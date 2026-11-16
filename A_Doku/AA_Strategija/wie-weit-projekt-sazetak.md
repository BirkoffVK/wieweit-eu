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
| Tim | Kresimir: razvoj. Sin: možda sadržaj na njemačkom (još otvoreno) | otvoreno |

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

## 6. Sadržaj i moderacija

Trajni posao, otprilike 30–60 minuta dnevno. Zato se alat za pregled gradi prije same igre.

**Tijek jedne kategorije:**
1. Kategorija i opis granica.
2. LLM generira popis valjanih odgovora s aliasima, tipfelerima i AT/CH varijantama.
3. Početna rijetkost: LLM procjena + pregledi stranice na de.wikipedia.org.
4. Pregled u admin alatu: klik odobri ili odbij, dopiši alias.
5. Kategorija ulazi u raspored za jednu, dvije ili sve tri rute. Cilj je rezerva od 30 ili više dana.

**Prijave igrača („Fehlt was?"):** LLM sortira prijave u tri hrpe (vjerojatno točno, glupost, nejasno). Čovjek potvrđuje prvu hrpu skupno i ručno gleda samo nejasne. Nakon odobrenja bodovi se automatski preračunaju.

**Uloga sina (ako se uključi):** provjera kategorija i formulacija na izvornom njemačkom, humor (tekstovi za gradove, „Biser dana"), pregled u admin alatu, osjećaj Gen Z za ono što se dijeli.

---

## 7. Pravno i poslovno

- Prijavljena djelatnost Gewerbea dabrory.games već pokriva web-igru.
- Impressum i Datenschutzerklärung od prvog dana (obavezno uz Google prijavu). Za AT i CH provjeriti dodatne zahtjeve.
- Bez analitike s kolačićima (Cloudflare Web Analytics) nema cookie bannera.
- Plaćanje na webu: Paddle ili Lemon Squeezy kao Merchant of Record (sami obračunavaju PDV za EU i Švicarsku).
- Rute kao putanje: `/de`, `/at`, `/ch`, `/dach`.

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
    P0["0 · Odluke<br/>naziv i domena ✓<br/>trasa DE rute<br/>uloga sina"] --> P1["1 · Prototip DE<br/>1–2 vikenda<br/>14 dana ručnih pitanja<br/>test: obitelj, prijatelji"]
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
- [ ] Razgovarati sa sinom o ulozi; ako pristane, neka složi prvih 14 dana kategorija
- [x] Kostur `B_App` (content/kategorien, plan/de, routen, tools, web) i `CLAUDE.md` s pravilima; sažetak ostaje u A_Doku
- [x] `tools/wikidata_kategorie.py`: Bundesländer DE/AT i Kantone CH s Wikidate, pregledi de.wikipedia, početna rijetkost
- [ ] Pokrenuti skriptu lokalno (`python tools/wikidata_kategorie.py --alle`) i pregledati rezultate
- [ ] `git init` u B_App (VS Code)
- [ ] Prototip DE

## 10. Otvorena pitanja

- [ ] Točne trase ruta DE, AT i CH i točke spajanja
- [ ] Jesu li druge rute i DACH tura besplatne ili dio plaćenog dodatka
- [ ] Omjer zajedničkih i lokalnih kategorija po ruti
- [ ] Broj pokušaja po kategoriji
- [ ] Koliko sati tjedno je realno za projekt
- [ ] Kako doći do prvih 1.000 igrača (TikTok, Instagram, lokalni mediji)
- [ ] Prag za provjeru „Ima li stalnih igrača?"
- [ ] Next.js ili lagan HTML/JS za web klijent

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
- [Projektni koncept (online dokument)](https://claude.ai/artifact/SoUSs5vojPtufgLdTN3kwX)
