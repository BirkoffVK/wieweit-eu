# Sprint 81 – Igra s više jezika (Švicarska: chd · chf · chi)

Složeno 11. 12. 2026 iz razgovora s Kresimirom (nastavak Sprinta 80). **Prijevode i pitanja radi druga sesija (Claude Desktop s agentima –
germanizmi, jezično neutralna / uravnotežena pitanja); ovaj sprint radi samo bazu i aplikaciju.**

## Odluke Kresimira (11. 12. 2026)

1. **Model A: jedna igra za cijelu Švicarsku** – jedna trasa dana, ista pitanja, jedna ljestvica; igrač bira Deutsch / Français / Italiano.
2. **Odgovor vrijedi na bilo kojem od tri jezika** (nazivi i aliasi na svakom jeziku); odgovor = ista šifra → statistika zajedno.
3. **Duel jedan:** ista pitanja, isti točni odgovori i distraktori, prikaz na jeziku igrača.
4. **Rijetkost:** ono što imamo (pregledi iz osnovnog jezika); ostalo dolazi od igrača.
5. **Temelj je postojeći izvor de-CH** (proširuje se na chf, chi).
6. **Šifra igre ostaje IG006-K-CH-L-chd** – chd je osnovni jezik, chf i chi dodatni.
7. **Izbornik jezika:** zemlja s jednim jezikom = jedna stavka; Švicarska = skupina s tri podizbora.
8. Duel je ionako asinkron, igrači ne komuniciraju izravno – miješanje jezika u jednoj igri nije problem.

## Polazno stanje (pregled 11. 12.)

- Tekstovi već po jeziku: `katalog_fragen_text` / `katalog_antworten_text` (edition, zielgruppe, code, **sprache**; odgovor: name, aliase,
  pv_monat) i `duell_texte` (code, sprache) – 1:1 prijevod s aliasima stane bez promjene tablica.
- Jedan jezik svugdje: `igre.jezik`, `zielgruppen.sprache`; dan se slaže jednom (`tag_fragen_bauen(paket, sprache)` → `daily_offer_content.full_day`,
  `public_day`): pitanje `frage/grenzen`, odgovor `{k, n, a, s, j}` samo na jeziku igre.
- Edge `fahrt`: `spielSprache` (2 slova preko `jezici.ui_sprache`), `mitSprache` (modul prepoznavanja), udio po `journeys.sprache` (prag 20 po jeziku).
- Duel: `duell_inhalt(id, sprache)` već bira tekst po jeziku s pričuvom na jezik pitanja; `anzeige_sprache()` vraća 2 slova (de iz de-CH) – za
  chf/chi treba vraćati našu oznaku.
- `igra_fuer_geraet`: igra po `jezici.geraet` i `igre.jezik` – fr-CH / it-CH danas ne nalaze švicarsku igru.
- Izbornik: `sprachGruppen` (`web/lib/texte.ts`) grupira po jeziku.

## Oblik (prijedlog Claudea)

- **Jezici izvora:** `zielgruppen.dodatni_jezici text[]` (de-CH: `{chf, chi}`); jezici igre = `igre.jezik` + dodatni jezici njezina izvora.
  Ostale igre: prazno → ponašanje kao danas.
- **Novi jezici:** `jezici` chf (Français (Suisse), ui fr-CH, uređaj fr-CH) i chi (Italiano (Svizzera), ui it-CH, uređaj it-CH);
  `ui_sprachen` fr-CH (osnova fr-FR) i it-CH (osnova it-IT) – sučelje nasljeđuje, kao de-CH.
- **Dan (JSON):** osnovni jezik ostaje gdje jest (`frage`, `grenzen`, `n`, `a`, `s`); uz to `l` po jeziku:
  pitanje `l: {chf: {frage, grenzen}, chi: {…}}`, odgovor `l: {chf: {n, a}, chi: {n, a}}`. Rijetkost `s` iz osnovnog jezika.
  Stari dani i igre s jednim jezikom nemaju `l` – igra i Edge rade kao danas.

## Podsprintovi

### 81-00 Brisanje cijele igre (admin)
Kresimir 11. 12.: „brisanje cijele igre koja je složena … slaganje nove je jednostavno“; smije i s vožnjama igrača (uz upozorenje);
Freundesligen se prebacuju u igru koju admin izabere (nema skrivene „zadane igre“).
- Baza (`Done/20261211160000_sprint81_00_igra_loeschen.sql`): `admin_igra_loeschen_info(igra)` (dani, vožnje, dueli, lige, igrači, zakupi, ciljne
  igre – prvo iste karte) i `admin_igra_loeschen(igra, potvrda = šifra igre, igra za lige)` u obrocima (vožnje 1000, dueli 300, dani 20 po pozivu;
  admin zove dok `fertig`). Briše vožnje, duele (+ traženje, Elo igre), dane (kaskada: sadržaj, statistika, moderacija dana), `katalog_objave`,
  dnevnu statistiku igre, igru; `profiles.igra` → null (automatski po jeziku uređaja). Zakup partnera → odbijeno (`igra:partner`).
  Ostaju karta, mreža, rute, izvori, izdanja, paketi, tekstovi, Erfolgi i Bahnpunkte. Dnevnik: `igra_geloescht`.
- Admin `Igre.tsx` › uređivanje igre › blok „Obriši igru“ (stanje, izbor igre za lige, potvrda upisom šifre u `eingabe`, napredak).
- Tekstovi `admin.ig_lo_*` (de/en/hr) u bazi i `texte-admin/de-DE.json`.
- Stanje 11. 12.: SQL izveden; probno brisanje u poništenoj transakciji nije pokrenuto (odbijeno kao brisanje na produkciji) – funkcija nije isprobana;
  admin čeka build + deploy.

### 81-01 Baza: jezici izvora i igre
- `jezici` chf, chi; `ui_sprachen` fr-CH, it-CH; `zielgruppen.dodatni_jezici` (de-CH: chf, chi); provjera da su oznake iz `jezici`.
- `igra_jezici(igra) → text[]` (osnovni + dodatni); `igra_fuer_geraet` traži i po dodatnim jezicima (fr-CH / it-CH → švicarska igra).
- Igrač: jezik sadržaja u igri s više jezika = jezik igre čiji `ui_sprache` odgovara sučelju igrača (fr-CH → chf), inače osnovni.

### 81-02 Baza: dan na više jezika
- `tag_fragen_bauen` dodaje `l` za dodatne jezike (pitanje i odgovori); `public_day` nosi `l` samo za pitanja (bez odgovora, kao danas).
- Postojeći dani švicarske igre: ponovno složiti iz paketa kad stignu prijevodi (gumb/čarobnjak u adminu, ne SQL umjesto admina).

### 81-03 Edge `fahrt`: prepoznavanje na tri jezika, statistika zajedno
- Indeks odgovora iz naziva i aliasa **svih** jezika igre, svaki normaliziran svojim modulom (de / fr / it; jezik bez modula → `allgemein`).
- Prikaz naziva odgovora na jeziku igrača (`l[jezik].n`, inače osnovni).
- Udio i „3 najčešća“ za igru s više jezika broje se pod osnovnim jezikom igre (zajedno); `journeys.sprache` ostaje jezik upisa (moderacija).
- Moderacija: novi alias vrijedi za sve jezike igre (ista šifra).

### 81-04 Igra (web): pitanja i odgovori na jeziku igrača
- Igra čita `l[jezik]` za pitanje, granice, popis odgovora nakon vožnje; bez `l` kao danas.
- Reisen / stranice dana na Workeru: isto (`reisen_fragen`).

### 81-05 Duel
- `anzeige_sprache()` za igru s više jezika vraća chd / chf / chi (naša oznaka), inače kao danas; `duell_inhalt` već ima pričuvu na osnovni.
- Izbor pitanja ostaje po izvoru (de-CH) – isti duel za sve tri.

### 81-06 Admin
- Izdanja, Jezici u igri, Izvor: stanje prijevoda po svakom jeziku izvora (chd / chf / chi); uvoz prijevoda (Batch / Pojedinačno) za chf i chi.
- Izvor: polje „dodatni jezici“.

### 81-07 Izbornik jezika po zemlji (prije 80-04)
- Zemlja s jednim jezikom = jedna stavka (zastava + naziv); Švicarska = skupina s Deutsch / Français / Italiano (de-CH, fr-CH, it-CH).
- `sprachGruppen` (`web/lib/texte.ts`) – igra (`SprachKnopf`, `Fahrgast`) i Worker.

## Redoslijed i deploy

81-01 → 81-02 (SQL, Claude izvodi) → 81-03 + 81-04 + 81-05 (kod; Kresimir build + deploy) → 81-06 (admin) → 81-07.
Dok prijevodi chf / chi ne stignu, švicarska igra radi kao danas (samo chd).

## Stanje

- Plan odobren 11. 12. („plan je odobren idemo“).
- **81-01 izvedeno** (`Done/20261211170000_sprint81_01_jezici_izvora.sql`): jezici chf / chi, ui_sprachen fr-CH / it-CH (osnova fr-FR / it-IT,
  izvan izbornika), `zielgruppen.dodatni_jezici` (+ okidač provjere, de-CH = {chf, chi}), `igra_jezici`, `igra_jezik_za`, `igra_fuer_geraet`
  po dodatnim jezicima. Provjera: CH = {chd, chf, chi}; fr-CH → chf, it-IT → chi, de-CH / en → chd; uređaj fr-CH / it-CH / de-CH → CH igra,
  de-DE → DE, fr-FR → GB (kao prije).
- **81-02 izvedeno** (`Done/20261211180000_sprint81_02_dan_vise_jezika.sql`): `tag_fragen_bauen(paket, jezik, dodatni)` s „l“, `raspored_tag`
  predaje dodatne jezike i upisuje „jezici“ u dan. Provjera: de + {hr, en} → l na svih 8 pitanja; bez dodatnih isti JSON kao prije.
  Postojeći CH dani nemaju „l“ dok ih se ne složi nanovo nakon prijevoda.
- **81-03 u kodu (Edge `fahrt/index.ts`, čeka deploy; deno nije lokalno – bez provjere tipova):** IgraInfo.jezici, `inhaltSprache`, `naJeziku`
  (pitanje i nazivi na jeziku igrača, aliasi i nazivi svih jezika u prepoznavanju, o = osnovni naziv), moderacija svih jezika igre,
  udio „*“ (svi jezici zajedno), `uiAus` (zahtjev nosi ui).
- **81-04:** igra `lib/server.ts` (tageLaden: pitanje iz l po `igra_jezik_za`; zahtjev šalje ui, u igri s više jezika sprache = jezik sučelja);
  baza `Done/20261211190000_sprint81_04_reisen_vise_jezika.sql` (`reisen_fragen`: tekst iz l, top odgovori svih jezika zajedno) – izlaz za
  postojeće dane identičan (md5 prije / poslije).
- **81-05 izvedeno** (`Done/20261211200000_sprint81_05_duel_vise_jezika.sql`): `anzeige_sprache()` za igru s više jezika vraća chd / chf / chi
  (igra igrača ili igra po jeziku sučelja); inače kao prije (provjereno na admin računu: „de“).
- **81-06:** baza `Done/20261211210000_sprint81_06_izvor_jezici.sql` (`admin_izvor_jezici`, `admin_izvor_dodatni_setzen`, tekstovi);
  admin `IzvorJezici.tsx` u čarobnjaku Novi izvor (korak 1: izbor jezika; korak 5: stanje) i u Izdanjima (stanje ispod izvora s dodatnim jezicima).
  de-CH: chf / chi 0 / 165 pitanja, 0 / 12.201 odgovor, 0 / 12.035 duel.
- **81-07 u kodu:** `sprachGruppen` po zemlji + `sprachKurzName` (web/lib/texte.ts, worker/src/texte.ts), `SprachOptionen` (SprachKnopf, Fahrgast),
  Worker `seiten.ts`. fr-CH / it-CH dolaze u izbornik kvačicom „U izborniku“ (Jezici u igri) kad bude sadržaja.
- tsc: igra, Worker, admin bez grešaka; `texte:pruefen` bez novih nalaza u izmijenjenim datotekama.
- **Čeka:** build + deploy igre, Workera, Edge `fahrt`, admina. Nakon prijevoda (druga sesija): CH dane složiti nanovo (Plan pitanja / Rute u adminu).
- **81-08 izvedeno** (Kresimir: „uredi i tablicu Jezici u igri … ima li još negdje“; `Done/20261211220000_sprint81_08_tri_slova_ostatak.sql`):
  Jezici u igri – dodatni jezici izvora (fr-CH → chf, it-CH → chi) broje svoje tekstove prema osnovnom jeziku izvora (chd: 165 · 12.390 · 60.175 ·
  45; admin `SprachenImSpiel.tsx` gesamt_red / inhalt, ostali redci kao prije); `orte_sprache` bez rezanja na 2 slova + jezik sučelja → jezik
  sadržaja u igri s više jezika (chd → 45 kolodvora); `spiel_upis_sprache` (jezik upisa igre: at / chd → de) u `fahrt_sprache`,
  `kandidat_eintragen`, `admin_frage` (prije prva dva slova oznake igre: at, ch); `fragen_texte` / `tag_sprache_texte` primaju 3 slova.
  Admin: `Netz.tsx` osnovni jezik tekstova kolodvora = cijela oznaka karte (chd), `IzvorPrilagodba.tsx` polazni jezik samo ako takvi tekstovi postoje.
- **81-09 izvedeno** (`Done/…230000_sprint81_09_worker_orte_sprachen.sql`, `…230100_…09b…`): `worker_daten.orteSprachen` – naše oznake (at, chd,
  chf, chi) pod jezikom sučelja (de-AT = 50, de-CH = 45); Worker `orteSprache.ts` traži punu oznaku sučelja, pa 2 slova. Popravlja i AT
  (prije se „at“ na Workeru nikad nije našao).
- Tekstovi švicarskih kolodvora: svih 45 pod **chd** (prepisano u 80-03).
- **81-10 zavičaj igrača za RS i BA** (Kresimir: „nema mjesta iz geonames za bosnu i srbiju … napravi 1 i 2 uz razumljiviju poruku … i kao dodatno
  dugme“): uzrok – GeoNames Postal Codes za BA ne postoje (404), za RS postoje (1.155) ali bez okruga. Edge `fahrt/obrisRegija.ts` (pokrajina
  iz obrisa karte po koordinatama, okvir područja za brzinu; kod = oznaka iza „RS-“ ili redni broj kad oznake nisu jedinstvene – BA „BA-BIH“),
  `heimat.ts`: izvor „plz“ (bez pokrajine → obris) i novi „orte“ (GeoNames export/dump, naseljena mjesta P bez PPLX/H/Q/W, bez PLZ), greške
  kao kodovi `heimat_*`; admin `KartaSadrzaj.tsx` drugi gumb + tekst greške (`admin.kz_fehler_*`, `Done/20261211240000_sprint81_10_zavicaj_texte.sql`).
  Lokalna proba: RS 1.152 mjesta u 25 okruga (17 ms), BA 17.061 mjesto u 18 područja (89 ms), nijedno izvan karte. Čeka deploy Edgea i admina.
  Obrisi: RS-19 nazvan „Pomoravski“ (= Rasinski), RS nazivi bez dijakritika; BA nazivi miješano engleski / lokalni – igrač ih vidi u zavičaju.
- **81-11 izvedeno** (Kresimir: „ne uspoređuj s njemačkim, ed_01 smo izbacili – ili ima ili nema“; `Done/20261211260000_sprint81_11_jezici_ima_nema.sql`):
  Jezici u igri – sadržaj (pitanja, odgovori, duel, kolodvori) ✓ / – s brojem na prelazak mišem, brojeno po oznaci sadržaja (de-AT → at,
  de-CH → chd, fr-CH → chf, inače 2 slova); Sučelje i Postignuća postotak. Zamjenjuje usporedbu iz 81-08 (gesamt_red). Tekst `admin.sp_hinweis` u bazi.
- **81-12 izvedeno** (`Done/20261211270000_sprint81_12_gruppen_namen_jezik.sql`): nazivi grupa i tema po jeziku – tablica `gruppen_namen_text`
  (izvor, šifra, jezik; osnovni ostaje u `gruppen_namen`), `admin_gruppen_namen` / `admin_gruppe_name_setzen` s jezikom (samo dodatni jezik
  izvora), stanje u `admin_izvor_jezici` (grupe). Igra `lib/server.ts` (tageLaden: nazivi tema na jeziku sadržaja), admin `Gruppen.tsx`
  (izbor jezika), `IzvorJezici.tsx` (nazivi grupa). Čeka deploy igre i admina.
- **Dopuna prijevoda za drugu sesiju:** `B_App/_tmp/ch_dopuna/UPUTA.md` + `ch_dopuna.json` – chi pitanje 02.02.10, odgovori chf 177 / chi 170,
  nazivi grupa 168 × chf / chi (stanje 11. 12.: duel, kolodvori, sučelje, Erfolgi potpuni).
- **Zatvoreno 11. 12. (Kresimir: „ostaju jezici kako je“):** prijevode radi chat (Haiku Batch po metodi), ne admin – Jezici › Pojedinačno / Batch i
  Sadržaj › Pitanja ostaju kakvi jesu (njihovi postoci su iz starog modela „njemački master“, ne prepravljaju se). Bilješka:
  admin Übersetzung (Pojedinačno / Batch, `lib/uebersetzung.ts`, `Uebersetzen.tsx`, `UebersetzungBatch.tsx`) sprema
  prijevod pod prva dva slova ciljnog jezika sučelja (fr-CH → fr) i nudi pitanja glavnog izvora – za chf / chi ne odgovara.
