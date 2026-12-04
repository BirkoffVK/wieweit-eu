# 37-02 — Sprint: Freunde – stanje dana, karta vožnji, statistika lige

> **Stanje:** napisano i izvedeno 25. 11. 2026 (Claude), čeka Kresimirov test – odjeljci 8 i 9.
> **Izvor:** razgovor 25. 11. 2026 – „Freunde su sljedeća stranica koju trebamo obogatiti, isti princip kao za Duel, ali to pokazuje
> vožnje po karti“. Prijedlog Claude, Kresimir: „slažem se s rasporedom … idemo“.
> **Numeracija:** podsprint uz 37 (odluka 25. 11.: broj sprinta + „-01“, „-02“ …).

## 1. Cilj
Stranica Freunde (Freundesligen) dobiva isto što je Duell dobio u 37-01: **pregled odmah gore, kartice umjesto naslova, statistiku po
razini (Gast · Konto · Abo), ⓘ objašnjenja** – a kao posebnost **kartu na kojoj se vide vožnje svih članova lige** i zajednički
postotak („Zusammen erobert“). Mobitel prvo, bez suvišnog teksta, svi tekstovi u `web/texte/de-DE.json`.

## 2. Raspored
**Popis liga (prva stranica Freunde)**
1. Naslov „Freundesligen“ s ⓘ (što je Freundesliga).
2. Kartice `Ligen | Mitspieler` – dugi popis Mitspieler više ne stoji ispod liga.
3. Svaka liga u jednom retku sa stanjem dana: „Heute 5/12 · du 2.“ ili „Heute 5/12 · du fehlst noch“ (+ „von …“ kad nije tvoja).
4. Jedan red s dva gumba: „+ Freundesliga gründen“ i „Code eingeben“ (polje za kod otvara se tek na dodir) – bez naslova
   „Neue Freundesliga“ i „Einladungscode“.

**Stranica jedne lige**
1. **Kartica lige:** broj članova, „heute 5/12“, tvoje mjesto danas, tvoje mjesto u mjesecu (Bahnpunkte), **„Zusammen erobert … %“** (ⓘ).
2. Kartice `Heute | Monat | Statistik`:
   - **Heute:** ‹ dan › (Gast/Konto: danas i jučer; Abo: i stariji dani), **karta s vožnjama svih članova u bojama** (dodir na ime u
     legendi ističe tu vožnju), ispod tablica dana kao do sada.
   - **Monat:** mjesečna tablica Bahnpunkte (kao do sada).
   - **Statistik:** pločice lige (najbolja vožnja, najviše pobjeda dana, najdulja serija) i redak po članu: dani, Ø %, pobjede dana,
     najbolja vožnja, serija.
3. Ispod: pozivnica, upravljanje ligom, izlaz – kao do sada.

## 3. Razine
| | Gast / Konto | Abo |
|---|---|---|
| Stanje dana na popisu liga | ✓ | ✓ |
| Heute i jučer (karta + tablica) | ✓ | ✓ |
| Stariji dani (karta + tablica) | – | ✓ (postojeće pravilo baze) |
| Monat (Bahnpunkte) | ✓ | ✓ |
| Statistik | tekući mjesec | cijela povijest |

Gosti smiju biti članovi lige (odluka 20. 11.), pa vide isto što i Konto. Abo se ne reklamira (odluka 24. 11.).

## 4. Pravila
- **Pobjeda dana** = najbolji % u ligi tog dana (vožnja s radarom = 0 %); kod jednakog postotka pobjedu dobivaju svi. Dan bez
  ijednog postotka iznad 0 nema pobjednika.
- **Serija** = uzastopni dani s vožnjom; trenutna serija vrijedi ako je zadnja vožnja danas ili jučer.
- **„Zusammen erobert“** = sva polja koja su članovi tog dana osvojili zajedno, kao udio cijele Njemačke (isti način kao „Deine Karte“).
- **Karta vožnji drugih** vidi se i prije vlastite vožnje – tablica dana i do sada pokazuje svačije od–do i dokle je stigao, pa karta
  ne otkriva ništa novo (pitanje 2 iz prijedloga; prijedlog Claude – promijeniti ako Kresimir želi drukčije).
- Freundesliga je uvijek nad glavnom igrom (Bundesliga): karta lige uvijek je karta Njemačke, i kad je aktivna Regio liga.

## 5. ⓘ (Tipp, zlatno pravilo 1.9)
Uz naslov „Freundesligen“ (bilo), „Zusammen erobert“, „Pobjede dana“ (pločica i stupac), Ø %, serija, „Monat“-mjesto u kartici lige
(Bahnpunkte) i uz legendu karte. Tekstovi `tipp.liga_*`.

## 6. Podaci
- **Karta dana** nastaje u igri iz postojeće dnevne tablice (`liga_tabelle`: od, do, km): trasa (`hinPfad`) i osvojena polja
  (`feldFolge`, `eroberteIds`) računaju se isto kao za vlastitu vožnju. Komponenta `Karte` dobiva neobavezni `karte` (obris
  Njemačke), da karta lige ne uzme obris aktivne Regio lige.
- **`meine_ligen_heute()`** – po ligi: koliko je članova danas vozilo, je li igrač vozio, njegovo mjesto danas.
- **`liga_statistik(p_liga)`** – po razini: Konto/Gast tekući mjesec, Abo sve; po članu dani, Ø %, najbolja, pobjede dana, serija i
  najdulja serija; rekord lige. Samo za članove.
- Nema novih tablica ni stupaca. Migracija: `supabase/migrations/Done/20261125140000_sprint37_02_freunde.sql`.

## 7. Izvan sprinta
- Karta mjeseca (sva polja lige kroz mjesec) – kasnije, ako bude želje.
- Mjesto u mjesecu po % (sada po Bahnpunkte, kao mjesečna tablica).

## 8. Izvedba (25. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261125140000_sprint37_02_freunde.sql` – `meine_ligen_heute()`, `liga_statistik(p_liga)`.
  Sintaksa provjerena parserom (pglast); na bazi nije pokrenuto.
- **Igra:**
  - `web/components/LigaExtras.tsx` (novo): `useLigaTag` (trase i polja dana iz tablice), `LigaKopf` (3 pločice: mjesto
    danas, mjesto u mjesecu, „Zusammen erobert“ + redak „m Mitglieder · n gefahren“), `LigaKarte` (karta s vožnjama u bojama, legenda
    s imenima – dodir ističe jednu vožnju), `LigaStatistikTab` (3 pločice lige + tablica Tage · Ø % · Siege · Serie).
  - `Ligen.tsx`: kartice `Ligen | Mitspieler`; redak lige „Heute 5/12 · du 2.“ / „· du fehlst noch“ (+ „von …“); jedan red
    „Freundesliga gründen“ + „Code eingeben“ (polje na dodir); stranica lige: kartica, kartice `Heute | Monat | Statistik`,
    ‹ dan › za sve (bez Aboa do jučer), karta iznad tablice dana.
  - `Karte.tsx`: neobavezni `karte` (obris) – karta lige uvijek Njemačka. `lib/server.ts`: tipovi i pozivi. `globals.css`.
- **Tekstovi:** 37 novih (`ligen.*`, `tipp.liga_*`); maknuti nekorišteni `ligen.neue`, `ligen.einladungscode`, `ligen.gestern`,
  `ligen.du_organisierst` (vlastite lige više ne pišu „du organisierst“ – mjesto u retku zauzima stanje dana; 👑 ostaje u tablici).
- **ⓘ (zlatno pravilo 1.9):** uz naslov „Freundesligen“, na sve 3 pločice kartice lige, uz legendu karte, na 3 pločice statistike i uz
  stupac „Ø %“.
- **Bez migracije:** popis liga pokazuje broj članova kao prije; kartica „Statistik“ javlja da nema veze.
- **Nakon prvog testa (25. 11., Kresimir):** kartica „Heute“ na stranici lige zove se **„Tag“** (pokazuje i jučer/starije dane).
- **Dopuna – Regio lige po danima (25. 11., odluka Kresimira):** Regio liga je otvorena isti dan za sve igrače (`regio_offen`); na
  kartici „Tag“ ispod ‹ dan › čipovi: **prvo Bundesliga, zatim Regio lige otvorene taj dan**. Odabir pokazuje tablicu, kartu (karta
  regije) i pločice za tu igru; promjena dana vraća na Bundesligu. Rezultati su već spremljeni po ligi (journeys ↔ daily_offers.country).
  Migracija `20261125180000_sprint37_02_liga_regio.sql` (`liga_tabelle(p_liga, p_datum, p_spiel)` + `spiel`, `spiele`; stara
  verzija zamijenjena). „Zusammen erobert“ za Regio = udio karte regije (ⓘ tekst prilagođen). Statistik i „Heute n/m“ na popisu
  liga ostaju za Bundesligu; Monat (Bahnpunkte) ionako zbraja sve.
- **Dopuna 2 – Statistik po Regio ligama (25. 11., odluka Kresimira):** na kartici „Statistik“ čipovi „Bundesliga | Regio …“ (igre
  koje su članovi vozili u razdoblju, prvo Bundesliga); sve brojke (pločice, tablica, pobjede dana, serije) za odabranu igru. Migracija
  `20261125190000_sprint37_02_statistik_regio.sql` (`liga_statistik(p_liga, p_spiel)` + `spiel`, `spiele`; stara verzija zamijenjena).
- **Dopuna 3 (25. 11., Kresimir nakon testa):** čipovi igara (Tag i Statistik) **vodoravno se listaju** (kao lige na Ranglisti:
  prst, kotačić, ‹ ›). Na kartici Statistik **šarena karta osvojenog u razdoblju** za odabranu igru: svako polje u boji člana koji ga je
  najčešće osvojio (jednako često – onaj više u tablici), legenda s imenima i brojem „njegovih“ polja (dodir = samo njegova polja),
  redak „Zusammen erobert: … % der Karte“ (ⓘ). `Karte` dobiva `feldFarben`. Migracija `20261125200000_sprint37_02_statistik_karte.sql`
  (`liga_statistik` vraća i `heute`, `fahrten`).
- **Dopuna 4 – redak lige (25. 11., „može napravi“):** u istoj visini: **desno tvoj % danas** ili žuta oznaka **„Fahren“** (vodi
  ravno na vožnju Bundeslige); drugi redak „1/10 gefahren · du 1. ▲ · Monat 2. · vorne: Anna 61 %“ – strelica prema jučer (▲ bolje,
  ▼ lošije), mjesto u mjesečnoj tablici (Bahnpunkte), „vorne: …“ kad nisi prvi (inače organizator, sitno), „+Regio Nord“ kad su
  članovi danas vozili Regio ligu. Migracija `20261125210000_sprint37_02_ligen_zeile.sql` (`meine_ligen_heute` – nova polja).
  Maknuti nekorišteni `ligen.heute_stand`, `ligen.du_platz`, `ligen.du_fehlst`.
- **Dopuna 5 – odgovori članova u tablici dana (25. 11., odluke Kresimira):** ispod trase člana „Antworten ▾“ rasklapa njegovu vožnju:
  pitanje, odgovor, vozilo (+ logo sponzora ako je to vozilo toga dana prodano), km, rijetkost „x % gleich“ (tijekom dana međustanje)
  i oznaka „wie du“ kad ste dali isti odgovor. **Pravila (provodi server):** samo prijavljeni (gost ne vidi); Konto samo današnji
  dan, Abo svi dani; **danas tek nakon vlastite službene vožnje** u toj igri (inače bi se prepisivali rijetki odgovori). Radi i za
  Regio dane. Migracija `20261125220000_sprint37_02_liga_antworten.sql` (`liga_antworten(p_liga, p_user, p_datum, p_spiel)`).
- **Dopuna 6 – usporedba odgovora (25. 11., 20:15, odluka Kresimira):** uz svaki odgovor „x % vom Max.“ = koliko je od najboljeg
  mogućeg na tom pitanju osvojeno (najrjeđi odgovor = `km_anteil_max` × duljina trase = 100 %; Raketa prikazana kao 100 %; računa igra).
  Novi sitni redak, redom važnosti: **mjesto u ligi** na tom pitanju po km („Liga 2/6“), najbolji odgovor u ligi („Bestes: … +87 km“,
  ne kad je to tvoj), najčešći odgovor svih igrača („Häufigste: … 31 %“, ne kad je to tvoj), udio bez odgovora („14 % ohne Antwort“).
  Na uskom mobitelu zadnje stavke otpadaju (ispod 480 px bez „ohne“, ispod 400 px bez „Häufigste“, ispod 340 px samo mjesto).
  Ista pravila vidljivosti kao dopuna 5. Migracija `20261125235000_sprint37_02_antworten_vergleich.sql`.
- **Također 25. 11. (uz 37-01):** popravljena greška „Maximum update depth exceeded“ u traci liga na Ranglisti (Duell).
- `tsc` prolazi, `npm run texte:pruefen` „Sve u redu“. Kopije prije izmjena: `B_App/_tmp/variante-c-vorher-2026-11-25/` (`*-vor-37-02.*`).

## 9. Što testirati (Kresimir)
1. **SQL Editor:** pokrenuti `20261125140000_sprint37_02_freunde.sql`.
2. **Freunde – popis:** kartice Ligen | Mitspieler; u svakoj ligi „Heute n/m · du 2.“ ili „· du fehlst noch“; gumbi „Freundesliga
   gründen“ i „Code eingeben“ (polje se otvara na dodir, „Beitreten“ radi kao prije); gost – „gründen“ vodi na prijavu.
3. **Stranica lige:** gore 3 pločice (mjesto danas, Monat, Zusammen erobert) s ⓘ; kartice Heute | Monat | Statistik.
4. **Heute:** karta s vožnjama svih članova u bojama, legenda s imenima (dodir = samo ta vožnja, opet dodir = sve); ‹ › na jučer
   (bez Aboa dalje ne ide, s Abo i stariji dani); tablica dana kao prije (i „Heute fahren“, uklanjanje člana).
5. **Statistik:** „Dieser Monat“ (Konto) / „Seit Beginn“ (Abo); Beste Fahrt, Meiste Tagessiege, Längste Serie; tablica po članu,
   tvoj redak istaknut.
6. **Aktivna Regio liga:** karta lige i dalje Njemačka s pravim trasama.
7. **Mobitel:** tablica statistike stane (ime se skraćuje), legenda se lomi u retke, ⓘ lako pogoditi.
8. **Regio po danima:** SQL Editor – `20261125180000_sprint37_02_liga_regio.sql`. Na danu kad su Regio lige otvorene, ispod
   ‹ dan › čipovi „Bundesliga | Regio …“; Regio pokazuje tablicu članova koji su je vozili, kartu regije i „Zusammen erobert“ regije;
   ‹ › vraća na Bundesligu; dan bez otvorene Regio lige – nema čipova.
9. **Statistik po Regio:** SQL Editor – `20261125190000_sprint37_02_statistik_regio.sql`. Na kartici Statistik čipovi s Regio ligama
   koje su članovi vozili; odabir mijenja sve brojke; bez Regio vožnji – nema čipova.
10. **Karta u Statistik:** SQL Editor – `20261125200000_sprint37_02_statistik_karte.sql`. Šarena karta za odabranu igru, legenda
    (dodir = samo polja jednog člana), „Zusammen erobert … % der Karte“; čipovi na mobitelu vodoravno (Tag i Statistik).
11. **Redak lige:** SQL Editor – `20261125210000_sprint37_02_ligen_zeile.sql`. Desno % ili „Fahren“ (dodir → vožnja, i kad je
    aktivna Regio liga – prebaci na Bundesligu); drugi redak: gefahren · du n. ▲/▼ · Monat n. · vorne/organizator · +Regio; na
    mobitelu ne prelazi u dva retka (dugi tekst se skraćuje „…“).
12. **Odgovori članova:** SQL Editor – `20261125220000_sprint37_02_liga_antworten.sql`. Kartica Tag: „Antworten ▾“ ispod trase;
    prije tvoje današnje vožnje „Die Antworten siehst du nach deiner eigenen Fahrt.“; nakon nje 8 odgovora s vozilom, km, „% gleich“,
    „wie du“, logo sponzora kod prodanog vozila; jučer: Konto nema gumb, Abo ga ima; gost nema gumb.
13. **Usporedba odgovora:** SQL Editor – `20261125235000_sprint37_02_antworten_vergleich.sql`. U „Antworten ▾“ uz km „x % vom Max.“
    (rijedak odgovor blizu 100 %, čest nizak, bez odgovora 0 %); ispod sitno „Liga n/m · Bestes … · Häufigste … · x % ohne Antwort“;
    suzi prozor / mobitel – stavke s kraja otpadaju, mjesto u ligi ostaje.

## Dopuna 26. 11. 2026 (odluka Kresimira, 18:43): natpis lige na karti
- Karta dana i karta statistike u Freundeslizi imaju u gornjem lijevom kutu natpis prikazane lige („Bundesliga“ / „Regio Ost“ …),
  tekst iz `ligaName` (postojeći ključevi). `LigaExtras.tsx` (`.karte-liga` u `globals.css`). Test: Tag i Statistik, Bundesliga i Regio, svijetla i tamna tema.
- **26. 11. 2026 (18:59):** čipovi „Bundesliga · Regio …“ na kartici Tag nisu se vidjeli jer migracija `20261125180000_sprint37_02_liga_regio.sql`
  nije bila pokrenuta (u bazi stara `liga_tabelle(uuid,date)`); Kresimir je pokrenuo – **radi**. Ostale migracije 37-02 provjerene upitom (sve ✓).

## Ispravak 27. 11. 2026 – gumb „Fahren“ u retku Freundeslige
- Test Kresimira (08:45): ujutro (još nitko nije vozio) svaki redak lige prekriven bijelim gumbom „Fahren“ preko cijele širine – naziv lige se
  ne vidi. Uzrok: opće pravilo `.ligen-liste button` (širina 100 %, bijela podloga, rešetka) jače od `.lz-fahren` (dopuna 4).
- Ispravak: jači selektor `.ligen-liste li.lz > button.lz-fahren` – žuta pilula desno, širina po tekstu (`app/globals.css`).
- **Test:** Freunde → Ligen prije današnje vožnje: naziv i podaci lige vidljivi, desno žuto „Fahren“; dodir vodi na Heute; nakon vožnje desno tvoj %.

