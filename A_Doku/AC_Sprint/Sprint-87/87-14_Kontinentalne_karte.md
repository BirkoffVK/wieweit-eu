# 87-14 Kontinentalne karte – plan podsprintova

Složeno 15. 12. 2026. Status: **plan – ništa izvedeno.** Odluke Kresimira 15. 12.: O1 ✅, O2 ✅, O4 ✅ (bez CY i BY), O6 otpada,
O7 kasnije – kad Europa proradi, O3 ✅ jedna igra. Otvoreno: O5 (nakon probe).
Osnova: odluke Kresimira 14. 12. (`87_Plan_podsprintova.md`, odjeljak 87-14) i razgovor 15. 12.:
„ne moramo imati karte svih zemalja – zemlje se dodaju kasnije“; time postoje **tri veličine karte**: zemlja, Interrail regija, kontinent.

## Ideja

Kontinentalna karta radi kao Interrail karta: **ništa se ne crta nanovo**, sve se uzima s karata zemalja – kolodvori, veze, nazivi,
tekstovi, slike, boje i krajolici. Razlika je samo u gustoći (veliki gradovi i čvorišta, ≈ 300–500 kolodvora) i u igri
(svi igrači kontinenta isti dan istu trasu i ista pitanja, svaki na svom jeziku, 8 pitanja).

Zemlja bez karte nije na kontinentalnoj karti. Kad dobije kartu, dodaje se jednom radnjom – postojeće rute ostaju.

## Polazno stanje (baza 15. 12.)

- IR karta: šifra `IR-…` (`karte_kod_check`), države karte iz `ir_regije.dijelovi` (`karta_laender`), obris spojen iz obrisa država
  (`lib/obrisSpoji.ts`), kolodvori s karata država (`admin_netz_ir_kandidati` / `admin_netz_ir_uvoz`), pozadina i boje prate vlak (87-06b/c).
- Prepoznavanje „IR karte“ po šifri: 19 mjesta u kodu (igra, Worker, Edge, admin), 6 funkcija u bazi, 4 provjere (`karte`, `rute`, `ir_regije`, `katalog_fragen`).
- `admin_netz_uvoz` briše i ponovno upisuje mrežu, a **kartu koja ima rute odbija** (`admin:netz_hat_rute`) – zemlja se danas ne može dodati kasnije.
- Zajednička vožnja (87-08): `igre.razina = 'zajednicko'`, plan `zajednicki_plan` (isti kodovi isti dan za sve), 8 pitanja; ljestvica
  „Zajednička“ (`razina:zajednicko`) već spaja sve igre te razine. **Zajedničkih igara u bazi još nema** – nema ničega za seliti.
- Šifre ruta: od danas `IR-DACH-R00001` (`Done/20261215240000_ir_rute_kod.sql`) – isti oblik vrijedit će za kontinent.

## Podsprintovi

| # | Naziv | Što | Ovisi o |
|---|---|---|---|
| **87-14a** | Kontinent u bazi | šifra karte kontinenta (O1) u provjerama `karte`, `rute`, igre; popis zemalja kontinenta (O2) → `karta_laender`; sva mjesta koja danas prepoznaju „IR karta“ dobivaju „karta od više zemalja“ (IR ili kontinent) – igra, Worker, Edge, admin; admin Igre › Interrail: odjeljak **Kontinenti** (zemlje, koje imaju kartu) | – |
| **87-14b** | Čarobnjak: nova kontinentalna karta | korak 1 „Nova kontinentalna karta“ (zona Europe/Berlin); korak 2 obris iz zemalja (samo razina država); korak 3 kolodvori s karata zemalja s **filtrom gustoće** (metropole + veliki gradovi + čvorišta, cilj 300–500, ručno dodaj / makni) i veze (dulje dionice, preko granica); koraci 4–6 nazivi, tekstovi i slike preuzeti s karata zemalja; pozadina: boje i krajolici zemlje u kojoj je vlak | 87-14a |
| **87-14c** | Dodaj zemlju kasnije | nova radnja u koraku 3 **„Dodaj zemlju“**: kolodvori i veze nove zemlje (i veze prema susjedima) dodaju se **bez brisanja** – smije i kad karta već ima rute; postojeće rute ostaju; isto za IR karte (npr. IR-EXYU kad stignu ME, MK, XK, AL) | 87-14b |
| **87-14d** | Igra na kontinentu | **jedna igra** razine `zajednicko` na kontinentalnoj karti (O3): popis **jezik → izvor** (hr → hr-HR, pl → pl-PL …; 152 pitanja su u 49 izvora s istim šiframa – ništa se ne kopira); dan = šifre zajedničkog plana, tekst i lista iz izvora jezika igrača; jedna ruta, jedna ljestvica; 8 pitanja; pravila rute (O5) | 87-14a |
| **87-14e** | Igrač | **tri zastave = tri veličine karte** (Kresimir 15. 12.): kontinentalna, IR i nacionalna – više se ne biraju proizvoljno; izbor ostaje samo ako je zemlja igrača u više IR karata (npr. DE u DACH i Simplonu) – tada igrač bira IR kartu (i kasnije); zajednička = kontinentalna igra (igrač igra na jeziku sučelja) (`lib/liga.ts` `standardSpiele`); putanja `/ko-eu/` (Worker); kolodvori vode na stranicu kolodvora karte zemlje (kao IR); prikaz karte cijele Europe na mobitelu (trasa dana u fokusu) – provjera na stvarnoj karti | 87-14d |
| **87-14f** | Karta Europa (pilot) | Kresimir u adminu složi kartu kontinenta čarobnjakom, Claude popravlja što zapne; zatim igre po jezicima, raspored, aktiviranje | 87-14b … e |
| **87-14g** | Sjeverna Amerika | ista karta za US + CA (O7) | 87-14f |

Redoslijed: 87-14a → b → c (može odmah iza b) → d → e → f → g. Svaki podsprint: SQL u `migrations/` → izvođenje → `Done/`;
kod: igra `npm run build` → Worker → Edge → admin (po potrebi).

## Odluke za Kresimira

| # | Pitanje | Prijedlog |
|---|---|---|
| **O1** | Šifra karte kontinenta | `KO-EU` (Europa), `KO-NA` (Sjeverna Amerika), kasnije `KO-SA`. Dva slova (`EU`) ne može – dva slova su država. Šifre ruta `KO-EU-R00001`, adresa igre `/ko-eu/`. |
| **O2** | Gdje stoji popis zemalja kontinenta | U postojećoj tablici IR regija s oznakom vrste („kontinent“) – obris, kandidati kolodvora i pozadina rade odmah, bez nove tablice. U adminu se prikazuju odvojeno. |
| **O3** | Jedna igra s više jezika ili igra po jeziku | ✅ **Jedna igra** (Kresimir 15. 12.). Bez kopiranja: igra ima popis jezik → izvor; 152 pitanja imaju iste šifre u svih 49 izvora. |
| **O4** | Zemlje Europe | 14. 12.: s GB, IE, TR, UA, MD, MT; bez IS, RU, KZ. 15. 12. (O12): **Cipar, Rusija i Bjelorusija nigdje** → prijedlog: bez CY i BY (u 14. 12. bili su uključeni). |
| **O5** | Pravila rute kontinenta | 1.500 / 2.500 km, zračna linija 900 km (npr. Hamburg–Beč–Zagreb–Beograd). Konačno nakon prve probe generatora na pravoj mreži. |
| ~~O6~~ | ~~Zajednička igra na karti zemlje~~ | otpada (Kresimir 15. 12.) |
| **O7** | Sjeverna Amerika | **Kasnije – kad Europa proradi** (Kresimir 15. 12.). |

## Izvedeno

### 87-14a Kontinent u bazi (15. 12. 2026) ✅ baza; Worker, Edge i admin čekaju deploy
- **Baza** (`Done/20261215250000_sprint87_14a_kontinent.sql`): `ir_regije.vrsta` (`ir` / `kontinent`; šifra `IR-…` odnosno `KO-XX`);
  `karte_kod_check` i `rute_kod_check` primaju `KO-XX` (`KO-EU`, `KO-EU-R00001`). **KO-EU upisan**: 48 zemalja (sve zemlje europskih IR regija
  bez IS; CY, BY, RU, KZ nisu ni bile), 41 jezik (jezici IR regija + ga, ru).
- Funkcije: `admin_ir_speichern` (KO-XX → kontinent), `admin_ir_regije` (+ vrsta; kontinent: igre na njegovoj karti, pitanja = 152 zajednička),
  `admin_igra_neu` (karta KO-… → razina `zajednicko`), `admin_netz_ir_kandidati` / `admin_netz_ir_uvoz` / `karta_pozadina` (IR **ili** KO),
  `admin_ed_optionen` (kontinent se ne nudi kao IR razina pitanja). Tekstovi `admin.ir_kontinenti*`, `admin.ir_neu_kontinent` (hr / en u bazi, de u `texte-admin`).
- **Kod:** Worker `daten.ts` (4 putanje), Edge `fahrt` (`SPIEL_RE`, `KARTA_RE`), admin `lib/orte.ts` (+ `viseZemalja()`), `Netz.tsx`, `Igre.tsx`
  (karta KO → zajednička, bez izbora razine), `Karta.tsx` (obris iz zemalja), `KartaMreza.tsx` (kolodvori s karata zemalja), `KartaPozadina.tsx`;
  Igre › Interrail: odjeljak **Kontinenti** (tablica, „Novi kontinent“).
- Do 87-14b: kartu KO-EU već je moguće otvoriti preko „Nova Interrail karta“ (regija KO-EU je na popisu) – filtar gustoće kolodvora dolazi s 87-14b.

**Za Kresimira:** deploy Edgea (`npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` iz `B_App`), Workera i admina
(`npm run build` + `npx wrangler@4 deploy`).

### 87-14b Čarobnjak: nova kontinentalna karta (15. 12. 2026) ✅ admin (čeka build + deploy); tekstovi u bazi
- **Korak 1:** blok „Nova kontinentalna karta“ (kontinent bez karte, zona zadano Europe/Berlin, jezik karte zadano en); popis IR regija više ne nudi kontinent.
- **Korak 2:** „Složi obris iz regije“ za kontinent spaja jedinice svake države u **jedan obris države** (`lib/obrisSpoji.ts`, `poDrzavi`; bez nove biblioteke –
  ispuna u mrežu 0,5 px, zatvaranje rupa, rub u petlje). Europa: **45 država, 282 kB** (bez spajanja 1.670 jedinica, 1 MB). GI, MC, VA manji od 1 px otpadaju.
  Krim je u obrisu Ukrajine iz Natural Eartha izvan (siv, kao susjed).
- **Ispravak za sve IR karte:** jedinice s istom šifrom u Natural Earthu (BA-BIH × 9, HR-12 × 2, IE, LV, AZ, MD) prije su otpadale (spajanje po šifri) –
  sada ulazi svaka jedinica. IR karte složene prije (IR-DACH, IR-EXYU …) zadrže stari obris dok se korak 2 ne ponovi.
- **Korak 3:** „Preuzmi kolodvore s karata zemalja“ za kontinent ne uzima sve, nego predlaže **≈ 400** (najveći grad svake zemlje, zatim po stanovnicima
  uz razmak iz površine kontinenta); broj do 1.000, GeoNames gumb skriven (zemlja bez karte nije na karti). Proba na stvarnim podacima (20 karata zemalja,
  1.051 kolodvor): 400 → **320 kolodvora**, razmak 85 km, ≈ 715 veza (najdulja 340 km). Veze preko mora (Jadran, La Manche) admin briše u Mreži, kao kod IR.
- **Razmak po veličini grada** (Kresimir 15. 12.: „izbor kolodvora mora uzimati u obzir veličinu grada“): `lib/mreza.ts` `razmakPoVelicini` –
  grad veličine N-tog kandidata traži min km, veći manje (do 0,3 ×), manji više (do 2 ×); vrijedi za sve prijedloge (karte zemalja, kontinent,
  Dodaj zemlju). Europa prije: 320 kolodvora, izostavljeni Düsseldorf, Dortmund, Essen, Liverpool, Edinburgh, Firenze, Priština, a uzeta sela od 1.000 st.;
  sada **400 kolodvora, najmanji 45.000 st.**, izostavljeni samo gradovi tik uz veće (Bonn, Mainz, Heidelberg).
- Koraci 4–6 i pozadina rade kao za IR kartu (nazivi, tekstovi i slike s karata zemalja; boje i krajolik zemlje u kojoj je vlak).
- Tekstovi `admin.ka_ko_*`, `admin.km_ko_*` (`Done/20261215260000_sprint87_14b_tekstovi.sql`).

### 87-14c Dodaj zemlju kasnije (15. 12. 2026) ✅ baza; admin čeka build + deploy
- **Baza** (`Done/20261215270000_sprint87_14c_dodaj_zemlju.sql`): `admin_netz_dodaj(karta, orte, kanten)` – kolodvori s karte zemlje (osnovno, slika, visina,
  tekstovi i nazivi kao `admin_netz_ir_uvoz`) i veze dodaju se na kartu IR ili kontinenta **bez brisanja**; smije i kad karta ima rute. Provjere: izvor = karta
  države ove karte, nova šifra ispravna i još nije na karti, oba kraja veze na karti. `admin_netz_ir_kandidati` vraća `na_karti` (ista Wikidata ili isto mjesto).
  Proba u transakciji (poništeno): probni kolodvor s karte HR na IR-EXYU (30 ruta) – 1 kolodvor, 1 veza, tekst hr; rute 30 → 30.
- **Admin** `KartaDodajZemlju.tsx` u koraku 3 (karta od više zemalja koja već ima kolodvore): izbor zemlje (samo kolodvori koji nisu na karti i leže
  u obrisu), „Pripremi“ – kontinent: po stanovnicima uz razmak od postojećih kolodvora; IR: svi kolodvori zemlje; karta s postojećim (sivo) i novim
  kolodvorima, kvačice; veze iznova, sprema se samo veza s barem jednim novim kolodvorom. Nakon dodavanja: „Objava mreže“ (korak 8).
- Tekstovi `admin.km_dz_*`.

### 87-14d Igra na kontinentu (15. 12. 2026) ✅ baza; Edge i admin čekaju deploy
- **Model:** jedna igra na karti KO-EU (razina `zajednicko`, jezik igre `en`), u `quellen` osnovni izvor + po jedan izvor za svaki jezik. Jedna igra →
  jedan raspored → **ista ruta i isti paket za sve**; 8 pitanja iz zajedničkog plana (kao 87-08).
- **Baza** (`Done/20261215280000_sprint87_14d_igra_kontinent.sql`, `…280100_…tekstovi_pitanja.sql`, `…280200_…igre_liste.sql`):
  `igra_izvori_jezika(igra)` (jezik → izvor; jezik izvora prije dodatnih), `igra_jezici` za KO = svi jezici izvora; `raspored_tag` za KO: dan na osnovnom
  jeziku **bez popisa odgovora ostalih jezika** (bilo bi ≈ 7 MB po danu), ali s **tekstom pitanja na svim jezicima** (`tag_fragen_tekstovi`, javni dan ≈ 25 kB);
  `tag_fragen_izvor(kat, izvor, izdanje, jezik)` (service_role) – pitanja dana iz izvora jezika po šiframa, id pitanja osnovni, odgovor dobiva `o` = osnovni
  naziv iste šifre (zajednička statistika); `admin_kontinent_izvori(karta, jezik)` – prijedlog izvora (Europa: **38 izvora, 40 jezika**; bez izvora: lb);
  `igre_liste`: putanja `/ko-eu/` i `laender` za kontinent (izlaz postojećih igara isti – md5).
- **Edge** `fahrt`: `IGRE.jezici` za KO s izvorom po jeziku; `tagKontinent` – igrač dobiva cijeli popis svog jezika (cache 5 min po danu i jeziku),
  prepoznavanje samo na svom jeziku, odluke moderacije svog jezika; bez izvora → osnovni dan.
- **Admin** Igre › igra na karti KO: gumb **„Izvori svih jezika kontinenta“** (zatim Spremi).
- Proba (transakcija, poništeno): igra IG010-K-KO-EU-L-en, 40 jezika; pl-PL → pl, de-AT → at, fr-CH → chf, lb-LU → en; hr/pl dan iz svog izvora,
  isti id pitanja, ≈ 125 kB po jeziku.
- Otvoreno: lb nema izvor sa zajedničkim pitanjima (igrač dobiva osnovni en); nazivi grupa (teme) iz osnovnog izvora.

**Za Kresimira (redom):** deploy Edgea + admina → Nova kontinentalna karta KO-EU (koraci 1–8; pravila rute npr. 1500 / 2500 / 900) → Igre › Nova igra
(karta KO-EU, jezik en) → „Izvori svih jezika kontinenta“ → Spremi → Raspored › Zajednička vožnja (plan) → Spiel starten. **Ne aktivirati prije 87-14e.**

### 87-14e Igrač: tri zastave (15. 12. 2026) ✅ kod igre; čeka build igre + Worker
- `web/lib/liga.ts`: **tri igre = kontinent, Interrail, zemlja** (`standardSpiele`) – zajednička = igra kontinenta čija je zemlja igrača dio (`laender`),
  dok je nema zajednička igra na karti zemlje; IR = izbor iz profila ako je valjan, inače po jeziku (CH) / prva; zemlja = nacionalna igra iz profila,
  inače prva igra s kojom je igrač došao. Dok kontinent ili IR igra nije aktivna, mjesto popunjavaju DE / GB / AT (uvijek tri kartice – kao 87-09).
  Profil (`spiele`) više ne bira igre proizvoljno – daje samo zemlju i izabranu IR igru. `irIzbor()` = IR igre zemlje igrača.
- `Spiel.tsx`: profil se uskladi s tri složene igre (prepiše se kad se razlikuju – nova igra kontinenta / IR ili stari proizvoljni izbor);
  stara logika `wieweit:spiele_auto` uklonjena.
- `Fahrgast.tsx` (Moje igre): tri igre bez dodavanja i uklanjanja; **izbornik Interrail igre samo kad je zemlja u više IR karata** (DE: DACH i Simplon),
  promjena i kasnije. Natpis `razina.ir` (postoji na svim jezicima – bez novog teksta).
- Tekstovi `fahrgast.spiel_dazu` / `spiel_entfernen` više se ne koriste (ostaju u bazi).

**Za Kresimira:** web `npm run build` → Worker `npm run deploy`. Nakon toga, kad su karta, igra i raspored Europe gotovi (87-14d), igru KO-EU aktivirati –
igrači je dobivaju kao prvu zastavu.

## Što ne dira

- Karte zemalja, IR karte, njihove rute i igre ostaju kakve jesu.
- Pitanja: 152 zajednička pitanja i zajednički plan već postoje (87-08) – nema novog sadržaja ni Batcha.
- Liste zajedničkih pitanja zaključane kod objave (pravilo 14. 12.) – vrijedi i za kontinent.
