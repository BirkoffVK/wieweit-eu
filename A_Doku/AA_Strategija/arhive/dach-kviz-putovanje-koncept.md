# DACH dnevni kviz-putovanje – projektni koncept

*Stanje: 16. 11. 2026 · Autor: Kresimir · Radni naziv: otvoren*

---

## 1. Ideja i cilj

Dnevna web-igra za njemačko govorno područje (Njemačka, Austrija, Švicarska). Svaki dan ima 8 kategorija. Točan odgovor koji je dalo manje igrača donosi brže vozilo i više kilometara na putovanju po karti.

- **Uzor:** dokle.eu (Hrvatska). Na dan #15 igra je imala 116.579 završenih partija u jednom danu.
- **Zašto DACH:** dnevnu igru ovog tipa na njemačkom nisam našao. Ljudi su jako vezani za svoj Landkreis, Bundesland i Kanton, a to je gorivo za lige i dijeljenje.
- **Publika:** Gen Z i mlađi milenijalci. Dolaze preko linkova (WhatsApp, TikTok, Instagram) i igraju na mobitelu.
- **Tim:** Kresimir (razvoj, tehnika). Sin možda preuzima sadržaj na njemačkom (pitanja, popisi odgovora, humor); još nije dogovoreno.

---

## 2. Što smo naučili od Dokle?

Kod nije težak dio. Teško je svaki dan imati točne popise odgovora i stalno pregledavati prijave igrača. Autor je igru napravio za otprilike dva tjedna: tjedan razvoja i tjedan testiranja s desetak prijatelja.

| Područje | Kako radi Dokle? | Za nas |
| --- | --- | --- |
| Stack | Next.js (Turbopack), Supabase (auth i baza), Google One Tap prijava | Isti pristup je dobar: logika na serveru, tanki klijent |
| Karta | Jedna statična slika (`hr-okolica.webp`), reljef AWS Terrain Tiles, granice Natural Earth, ruta je zadana linija | Karta po ruti kao slika, kilometri duž unaprijed zadane rute |
| Validacija | Opis granica kategorije, više pokušaja po kategoriji, gumb „Prijavi da fali" | Preuzeti sva tri, plus njemačke varijante (ä/ae, ß/ss, AT/CH izrazi) |
| Hladni start | Početna rijetkost = procjena Claudea + pregledi stranice na Wikipediji (365 dana), težina 25–75 %, ostatak daju igrači | Isto s de.wikipedia.org |
| Sadržaj | Autor svaku večer pregleda 8 pitanja, rezerva oko 45 dana | Prije lansiranja najmanje 30 dana pripremljenih pitanja |
| Moderacija | Oko 3.000 prijava dnevno, otprilike pola su gluposti, sve ručno | LLM predsortira, čovjek potvrđuje samo nejasne |
| Rast | Autor je TikToker s velikom publikom; 32.000 partija u prvih 24 sata | Treba nam plan za prvih 1.000 igrača |
| Zarada | „Dokle Više?" 2,99 €/mj.: ponovno igranje, propušteni dani, druge karte | Sličan model, ali tek kad igra ima stalne igrače |

Autor kaže i da je infrastruktura na dan lansiranja zapela. Opterećenje treba testirati prije prvog vala igrača.

---

## 3. Ključne odluke za DACH

### Odluka: tri odvojene rute koje se mogu kombinirati

Svaka zemlja ima svoju rutu i svoju dnevnu igru, kao dokle.eu, dokle.eu/ba i dokle.eu/rs. Rute su položene tako da se mogu spojiti u jednu veliku DACH turu.

| Ruta | Prijedlog smjera | Napomena |
| --- | --- | --- |
| DE | sjever → jug, završava na Bodenskom jezeru (Lindau) | najduža ruta, najviše regija |
| AT | zapad → istok, počinje kod Bregenza, završava u Beču | nastavlja se na DE kod Bodenskog jezera |
| CH | počinje kod Bodenskog jezera (St. Gallen ili Konstanz), završava u Ženevi | nastavlja se na DE ili AT |

Smjerovi su prijedlog; točne trase odredit ćemo u fazi prototipa.

**Kako se kombiniraju**

- Igrač bira **domaću rutu** (DE, AT ili CH). Ona mu se nudi svaki dan.
- Može igrati i **druge dvije rute** istog dana.
- Kilometri svih odigranih ruta zbrajaju se u **DACH turu** s vlastitom ljestvicom.
- **Rijetkost se računa po ruti:** odgovor uspoređuješ s igračima iste rute. Austrijanci tako ne gube bodove zato što je Njemaca deset puta više.
- **Otvoreno:** jesu li druge dvije rute i DACH tura besplatne ili dio plaćenog dodatka.

**Sadržaj po ruti**

- 6–7 **zajedničkih kategorija** za sve tri rute (jedan sadržaj, manje posla).
- 1–2 **lokalne kategorije** po ruti (npr. Bundesliga, ÖFB ili Super League klubovi; Kantone; austrijska jela).
- Popisi odgovora za zajedničke kategorije imaju AT i CH varijante od prvog dana.

### Regije za lige

| Zemlja | Razina 1 | Razina 2 | Izvor granica |
| --- | --- | --- | --- |
| Njemačka | 16 Bundesländer | oko 400 Landkreisa i kreisfreie Städte | BKG VG250, besplatno uz navod izvora (dl-de/by-2-0) |
| Austrija | 9 Bundesländer | Bezirke | provjeriti licencu (data.gv.at) |
| Švicarska | 26 Kantone | Bezirke | provjeriti licencu (swisstopo) |

Igrač pri prvom igranju bira svoj Landkreis, Bezirk ili Kanton. Lige su onda automatske („Göppingen vodi u Baden-Württembergu"), uz privatne lige s prijateljima.

### Jezične varijante

- Normalizacija prije usporedbe: mala slova, ä→ae, ö→oe, ü→ue, ß→ss (Švicarska ionako ne koristi ß), bez članova (der/die/das).
- Regionalni sinonimi broje se kao isti odgovor: Tomate = Paradeiser, Kartoffel = Erdäpfel, Fahrrad = Velo.
- Kod kategorija po regiji (npr. hrana) mogu se brojati i kao zasebni odgovori, ako to stvara zanimljivu rijetkost. Odluka po kategoriji.

---

## 4. Mehanika igre

Dnevno 8 kategorija. Svaki odgovor donosi kilometre prema rijetkosti, a ukupni kilometri pomiču igrača duž rute.

- **Kategorije:** većinom zatvorene, s konačnim popisom (savezne zemlje, kantoni, marke automobila, nogometni klubovi, kemijski elementi). Najviše jedna otvorena dnevno („Nešto u kupaonici"). Svaka ima opis granica.
- **Pokušaji:** više pokušaja po kategoriji dok ne pogodiš valjan odgovor, kao u Dokle?. Broj pokušaja treba odrediti.
- **Bodovanje:** rijetkost → razina vozila → kilometri. Razine od pješačenja i bicikla preko autobusa, regionalnog vlaka, autoceste i brzog vlaka do aviona i helikoptera, s lokalnim bojama (S-Bahn, Postauto, žičara u Alpama).
- **Ruta:** svaki grad na ruti ima kratki šaljivi tekst. Piše se jednom po ruti, ne svaki dan.
- **Nakon igre:** postotak igrača koje si prestigao, histogram, „Biser dana" (najsmješniji krivi odgovori), „Glas naroda" (top 3 i „Sjetio se samo jedan").
- **Zadržavanje:** kartica za dijeljenje s emoji vozilima, streak, lige po regiji i privatne lige, DACH tura.
- **Reset:** u ponoć po srednjoeuropskom vremenu, isto za sve tri rute.

---

## 5. Tehnička arhitektura

Prvo web, a cijela logika igre je od prvog dana na serveru, tako da se Flutter aplikacija kasnije samo spoji na isti backend.

```mermaid
flowchart TB
    subgraph Klijenti
        WEB["Web igra (faza 1)<br/>Next.js, Cloudflare Pages<br/>statične karte i rute"]
        APP["Flutter app (kasnije)<br/>iOS i Android<br/>push obavijesti, widget"]
        ADM["Admin alat<br/>pregled pitanja i prijava<br/>radi i na mobitelu"]
    end
    subgraph SB["Supabase, regija Frankfurt"]
        AUTH["Auth<br/>Google prijava<br/>anonimni ID uređaja"]
        EF["Edge Functions<br/>validacija i bodovanje<br/>statistika dana"]
        PG["Postgres<br/>kategorije, odgovori<br/>igrači, lige, rute"]
    end
    CRON["Cron u ponoć<br/>zaključa dan<br/>objavi nove kategorije"]
    LLM["LLM API<br/>popisi odgovora<br/>predsortiranje prijava"]

    WEB --> SB
    APP --> SB
    ADM --> SB
    EF --> PG
    CRON --> SB
    SB --> LLM
```

Validacija i bodovanje postoje samo u Edge Functions, pa web i aplikacija ne mogu dati različite rezultate.

- **Web:** Next.js ili lagan HTML/JS na Cloudflare Pagesu. Brzo prvo učitavanje je presudno jer igrači dolaze preko linkova.
- **Backend:** Supabase u regiji Frankfurt (DSGVO). Auth, Postgres i Edge Functions na jednom mjestu. Dokle? na istoj kombinaciji podnosi više od 100.000 partija dnevno.
- **Rute u bazi:** svaka ruta (DE, AT, CH) je zaseban zapis s linijom trase, gradovima i točkom spajanja na susjednu rutu. Partija se veže uz rutu; DACH tura je zbroj partija po igraču.
- **Karta:** statična slika po ruti s unaprijed iscrtanim reljefom, ruta kao linija preko nje. MapLibre i tile-servis nisu potrebni. Za DACH turu jedna pregledna karta sve tri rute.
- **Aplikacija:** Flutter u drugoj fazi (`supabase_flutter`, push, widget). Do tada PWA.
- **Opterećenje:** prije lansiranja test s nekoliko tisuća istovremenih predaja odgovora.

---

## 6. Sadržaj i moderacija

Sadržaj je trajni posao od otprilike 30–60 minuta dnevno. Zato prvo gradimo alat za pregled, a tek onda samu igru.

**Tijek pripreme jedne kategorije**

1. Kategorija i opis granica (što vrijedi, što ne).
2. LLM generira popis valjanih odgovora s aliasima, tipfelerima i AT/CH varijantama.
3. Početna rijetkost: LLM procjena + pregledi stranice na de.wikipedia.org.
4. Pregled u admin alatu: jedan klik odobri ili odbij, dopiši alias.
5. Kategorija ulazi u raspored za jednu, dvije ili sve tri rute. Cilj je stalna rezerva od 30 ili više dana.

**Prijave igrača („Fehlt was?")**

- LLM svaku prijavu sortira u tri hrpe: vjerojatno točno, vjerojatno glupost, nejasno.
- Čovjek potvrđuje prvu hrpu skupno i ručno gleda samo nejasne.
- Nakon odobrenja bodovi se automatski preračunaju za sve igrače s tim odgovorom.

**Uloga sina (ako se uključi)**

- Izvorni njemački: provjera kategorija, prirodnih formulacija i regionalnih izraza.
- Humor: tekstovi za gradove na rutama, „Biser dana".
- Pregled u admin alatu, može i s mobitela.
- Generacija Z: osjećaj za to što je zanimljivo i što se dijeli.

---

## 7. Pravno i poslovno

Prijavljena djelatnost Gewerbea dabrory.games (razvoj i prodaja vlastitih igara preko online platformi) već pokriva web-igru, pa tu ne treba ništa mijenjati.

- **Impressum i Datenschutzerklärung** na stranici igre od prvog dana. Uz Google prijavu to nije opcionalno. Za korisnike iz AT i CH provjeriti postoje li dodatni zahtjevi.
- **Kolačići:** bez analitike s kolačićima (Cloudflare Web Analytics) nema bannera.
- **Plaćanje:** na webu Paddle ili Lemon Squeezy kao Merchant of Record (sami obračunavaju PDV za EU i Švicarsku). U store aplikacijama naplata preko Googlea i Applea.
- **Domena:** vlastita kratka domena, ne poddomena. Za DACH je neutralna domena (.com, .app, .eu) bolja od .de, jer .de Austrijancima i Švicarcima zvuči „njemački". Rute kao putanje: `/de`, `/at`, `/ch`, `/dach`.
- **Naziv:** prije kupnje domene provjeriti zauzetost žiga (DPMA, EUIPO) i domene.

---

## 8. Plan faza i otvorena pitanja

Prvo prototip samo za njemačku rutu i alat za sadržaj. Austrijska i švicarska ruta dolaze tek kad njemačka ima stalne igrače.

```mermaid
flowchart LR
    P0["0 · Odluke<br/>naziv i domena<br/>trase ruta<br/>uloga sina"] --> P1["1 · Prototip DE<br/>1–2 vikenda<br/>14 dana ručnih pitanja<br/>test: obitelj, prijatelji"]
    P1 --> G1{"Je li zabavno?"}
    G1 -- da --> P2["2 · Alat za sadržaj<br/>admin i LLM pipeline<br/>moderacija prijava<br/>rezerva 30+ dana"]
    P2 --> P3["3 · Lansiranje DE<br/>web i PWA<br/>lige po Bundeslandu<br/>kartica za dijeljenje"]
    P3 --> G2{"Ima li stalnih igrača?"}
    G2 -- da --> P4["4 · Rute AT i CH<br/>lokalne kategorije<br/>DACH tura"]
    P4 --> P5["5 · App i pretplata<br/>Flutter za iOS i Android<br/>push obavijesti<br/>plaćeni dodatak"]
```

Dvije provjere zaustavljaju projekt prije skupih koraka: ako prototip nije zabavan, alat za sadržaj se ne gradi; ako nema stalnih igrača, nema AT i CH.

**Otvorena pitanja**

- [ ] Radni naziv i domena (provjeriti žig i slobodne domene)
- [ ] Točne trase ruta DE, AT i CH i točke spajanja
- [ ] Jesu li druge rute i DACH tura besplatne ili dio plaćenog dodatka
- [ ] Omjer zajedničkih i lokalnih kategorija po ruti
- [ ] Hoće li se sin uključiti i u kojoj ulozi
- [ ] Koliko sati tjedno je realno za projekt
- [ ] Kako doći do prvih 1.000 igrača (TikTok, Instagram, lokalni mediji)
- [ ] Prag za provjeru „Ima li stalnih igrača?"
- [ ] Broj pokušaja po kategoriji

---

## Izvori

- [Bug.hr – intervju s autorom Dokle?](https://www.bug.hr/zabava/domaci-tiktoker-napravio-igru-koja-je-u-manje-od-24-sata-postala-hit-64050)
- [dokle.eu](https://dokle.eu/)
- [BKG – Nutzungsbedingungen VG250](https://sgx.geodatenzentrum.de/web_public/gdz/lizenz/deu/nutzungsbedingungen_vg250.pdf)
