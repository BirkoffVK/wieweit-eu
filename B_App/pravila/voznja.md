# Vožnja: dan, bodovanje, prepoznavanje

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Pravila igre

Sve brojke (vrijeme, vozila, km, cilj, radar, rijetkost) su u bazi, tablica `regeln` – Sprint 79: jedan skup za sve igre, `spiel_regeln` je pogled po igri (64-01a; prije `content/regeln.yaml`,
sada u `_arhiva/`). Mijenjaju se samo u adminu **Betrieb › Regeln** (provjera i dnevnik u bazi). Edge ih čita iz baze (60 s cache),
build igre ih upisuje u `spiel.json` iz baze. Kod ih nikad ne upisuje ručno.

## Vožnja dana (Sprint 60, odluke Kresimira 4. 12. 2026)

- **Jedna vožnja dnevno, uvijek jedan smjer, ista za sve igrače:** trasa Von → cilj iz plana dana (`Tag`: `von`, `ziel`, `trasse`, `fragen`).
- **Cilj se više ne skriva (odluka Kresimira 30. 12. 2026; ukida skrivanje iz Sprinta 60):** tijekom vožnje karta crta cijelu trasu dana blijedo
  sivo sa svim njezinim kolodvorima i ciljem (`Karte` › `restGrau`), prijeđeni dio u boji preko nje. Isto na KO, IR i nacionalnoj karti i na maloj
  karti u pozadini (`Pozadina.tsx`). Bez obruba mogućih polja. Kartica na početku i dalje piše samo „Heute ab X“.
- **8 pitanja, sva iz Kataloga**; nema lokalnog pitanja ni Rückfahrta (oboje uklonjeno iz koda 4. 12. 2026). Vozila ostaju na glavnom ekranu
  (pozicije za prodaju). Server (`fahrt`) uzima Von i cilj iz dana, ne iz zahtjeva.
- Nakon Sprinta 61: paketi po 8 pitanja (po jedno iz 8 područja) složeni jednom u bazu, trase dana generirane posebno, raspored od 1. 11. 2026.

## Polja i bodovanje površinom

Karta je podijeljena na **polja** (Voronoi oko svih 81 točaka mreže, odrezano granicom Njemačke; izgled tarifnih zona).
Polja i površine (km²) računa `web/scripts/felder.mjs` pri buildu; bodovanje je u `web/lib/felder.ts` (bez DOM-a).
- Vozila i dalje određuju koliko km vlak ide po pruzi; **boduje se površina polja** u koja vlak uđe.
- Polje se računa **čim vlak uđe u njega**; polazno polje se računa odmah pri polasku.
- **Endstation = polje u kojem je vlak stao.**
- ~~Ocjena = % od mogućeg na trasi dana (površina polja)~~ – **73-02 (odluka Kresimira 8. 12. 2026): ocjena = % prijeđene trase po km**
  (`proz = 100 × km ÷ duljina trase`, `lib/fahrt.ts`, `RECHEN_VERSION = 3`; stare vožnje preračunate SQL-om 73-02b). Polja i km² ostaju za kartu,
  „N Felder erobert“ i „Deutschland erobert“ (udio površine Njemačke).
- Nakon vožnje igrač vidi pitanja i sve odgovore. Dani su apsolutni i ne ponavljaju se.
- Testmodus (Sprint 39, odluka Kresimira 27. 11. 2026): **samo prijavljeni računi s popisa `testmodus_emails`** (Admin → Einstellungen, do 5 adresa;
  baza `bin_tester()` / `ist_tester(uid)`; `lib/testmodus.ts` + `useTestmodus()`; Edge Function po zahtjevu). Kao odgovor broj = km vozila
  (15 … 175), 0 = ništa; izbor dana, „Tag zurücksetzen“, „Feier testen“, erkennung-ispis. Secret `WIEWEIT_TESTMODUS=0` gasi ga na serveru.
  Na dan otvaranja: popis isprazniti (inače igra testerima i dalje pokazuje alate) i secret staviti na 0, nikad obrisati (Sprint 109-07). Bez servera (lokalni razvoj) Testmodus je uvijek uključen.
- Rezultat dana sprema se u pregledniku (`wieweit:de:ergebnisse`: dnevni %, km², osvojena polja); stanje partije `wieweit:de:v3:tag:N`. Kasnije službena vožnja na serveru (Sprint 02).
- **Stanje dana: server je izvor istine (23. 12. 2026, Kresimir: „jednom zauvijek sinkronizirati“).** Lokalna kopija u pregledniku vrijedi samo
  dok server nije dostupan ili dok predaja čeka slanje (`offen`). Kad server odgovori: postoji službena vožnja → ona je stanje dana; ne postoji,
  a lokalno piše „gotovo“ (obrisano u Testmodusu, drugi račun) → lokalna kopija se briše i dan se vozi iznova (`Partie.tsx`). Kartice
  „danas odvoženo“ (`LigaWahl.tsx`) uz odgovor servera ne gledaju lokalno. Broj dana igre uvijek iz prvog dana rasporeda (`igre_liste.start`).

## Područja i raspored

8 stalnih područja (`bereich`), svaki dan po jedna kategorija iz svakog:
`geografie`, `natur`, `essen`, `sport`, `kultur`, `wissenschaft`, `alltag`, `offen`.
Ideje i varijante: `_arhiva/content/ideen.md` (arhiva).
**Katalog po područjima (odluka Kresimira 27. 11. 2026, Sprint 37-10b):** 24 grupe → 8 područja, **točno 3 po području** (zalihe ujednačene):
geografie 01·02·05 · natur 04·20·21 · essen („Essen & Zuhause“) 08·09·11 · sport („Sport & Freizeit“) 15·18·19 · kultur 13·14·24 ·
wissenschaft 10·16·22 · alltag 06·07·12 · offen 03·17·23; `regional` = pitanja s rute. Izvor: `content/katalog/e01/gruppen.yaml`
(editor → Područja); igra ga dobiva kao `katalog_gruppen` (build-data). Sve što se radi s pitanjima mora biti provedeno i u editoru.
**Ponavljanje (odluka 17. 11. 2026):** kategorija se vraća nasumično nakon 30–60 dana (prosjek ~45), nikad dvaput u istom danu;
isti `basis` ne isti dan. Svaki dan jedna `kurzliste` **ako je ima** (bira se ciljano, najviše jedna dnevno; bez nje dan ide dalje – odluka Kresimira 27. 11.).
**Sprint 61 (odluke Kresimira 4. 12. 2026) – dani igre slaže BAZA, sve se pokreće iz admina:** paketi od 8 pitanja (`tag_pakete`, `pakete_erzeugen`:
po jedno iz svakog područja, 5 leicht + 2 mittel + 1 schwer, krug = svako pitanje jednom), trase dana (`tag_trassen`, 700–1000 km; mreža `netz_orte` / `netz_kanten`, prvo punjenje
`npm run supabase:netz`; nove trase iz admina – `fahrt` radnja `trassen`, logika `web/lib/trassen.ts`), dan = trasa + sljedeći paket (`tag_erstellen` / `tage_erzeugen` → `daily_offers`); noću 30 dana unaprijed (pg_cron),
u adminu Inhalte › Bestand › Generator. Igra učitava dane iz baze (`lib/server.ts` `tageLaden`). Tag 1 = 1. 11. 2026.
`plan.mjs`, `supabase:tage`, `content/plan/` → `B_App/_tmp/sprint61_vorher/` (arhiva). Plan: `A_Doku/AC_Sprint/ZZ_kasnije/61_Sprint_Paketi_pitanja_i_trase.md`.
**Sprint 74 (Kresimir 8. 12. 2026) – trasa ≠ pitanja:** trasa dana jedna po karti (`daily_offers`); pitanja po ciljnoj skupini u `daily_offer_gruppe`
(javno) / `daily_offer_gruppe_content` (puno, samo server) – glavna skupina igre je zrcalo full_day, ostale (`tag_gruppe_erstellen`, sljedeći neiskorišten
paket) za `zielgruppen.aktiv` u `tag_erstellen` ili iz admina (`admin_tage_gruppe_erzeugen`). Igrač: jezik sadržaja → prva skupina tog jezika s pitanjima
toga dana (`tag_gruppe_waehlen`; igra `tage_gruppe`, Edge isto), inače glavna s prijevodom; `journeys.zielgruppe` (null = glavna). Status izdanja po skupini:
`katalog_izdanje_status` (admin Inhalte › Izdanja). Plan: `A_Doku/AC_Sprint/Done/Sprint-74/`.
**Svakodnevni postupak (9. 12. 2026) – sve klikom u adminu, kao čarobnjak:** prijevod (chat) → Editor (izbor, odobrenje) → Inhalte › Izdanja („Izdanje gotovo“)
→ Inhalte › Plan igre › **Plan pitanja** (1 skupina · 2 gotova izdanja · 3 od + broj dana · 4 pregled · 5 gotovo; `admin_plan_stand/vorschau/anwenden`,
dani po 7 preko `admin_plan_tage` jer admin poziv ima statement_timeout 8 s; točno N dana, dani iza ostaju; danas ako nema vožnji). Ispod: Stanje igre
(upozorenja s gumbom) i sklopljeno „Za testove i ispravke“ (brisanje dana). **Inhalte › Rute**: dopuna ruta, Rute po danima, „Promijeni“ → prozor s kartom
(polazište / cilj, Edge `trasse_aendern`, `lib/trassen.ts` `wunschVon/wunschZiel/seed`; samo dani bez vožnji, pitanja ostaju ista); `spiele.land` = zemlja karte.
Claude ne slaže dane / pakete SQL-om umjesto admina – za radni postupak uvijek gumb ili čarobnjak u adminu.
- **Admin bez dijaloga preglednika:** nikad `window.confirm` / `prompt` / `alert` – samo `admin-app/components/Dialog.tsx` (`frage()`, `eingabe()`).
- **SQL koji admin poziva:** uloga authenticated ima pg-safeupdate → `DELETE` / `UPDATE` uvijek s `WHERE` (i u funkcijama koje admin RPC zove; `where true`
  za cijelu tablicu). Test kao postgres to ne uhvati.
**Popis odgovora u YAML-u je stalan;** odgovori igrača spremaju se posebno, po pojavljivanju kategorije –
kad se kategorija vrati, njihov popis kreće od nule (rijetkost dok nema igrača = `seltenheit_start`).
**Stil pitanja:** svatko zna barem 3–5 odgovora; popis što duži (30+, bolje 50+); odgovori kratki;
jasne granice; svakodnevna formulacija bez stručnih izraza. Teško = traži znanje, ne stručne pojmove.
Otvorene kategorije (`typ: offen`) najmanje 100 odgovora, zatvorene 30+, pitanja s rute 20+ (osim `kurzliste`/`komplett`).
Nakon svake promjene sadržaja: `npm run pruefen` (0 grešaka).

## Plan paketa bez datuma (Sprint 108, Kresimir 27. 12. 2026) – vrijedi ispred starijih odlomaka o paketima

- **Svako izdanje mora u svakoj igri dati najmanje 20 dana bez ponavljanja.** Dan troši po jedno pitanje iz svakog od 8 područja, pa broj dana
  karte određuje njezino najslabije područje, a broj dana koji sigurno mogu izaći sve igre određuje najslabija karta.
- **Paketi se slažu posebno, bez datuma, i sve su igre jednako dugačke:** točno 20 dana po izdanju (`pakete_plan`: razina `ko` | `ir:<KARTA>` |
  `nac:<KARTA>` + izdanje + redni broj → 8 šifri, iste na svim jezicima). Višak pitanja ostaje nesložen (kasnije ide u sljedeće izdanje).
  Izdanje koje u nekoj karti nema 20 dana se ne slaže.
- Admin **Sadržaj › Paketi**: zbirni pregled po karti (`admin_paketi_pregled`), kvačice za izdanja i karte, jedan gumb za sve
  (`admin_plan_slozi`, karta po karta). Pojedini paketi i pitanja se ne prikazuju.
- **KO se više ne slaže po datumu:** `zajednicki_plan` je samo zapis koji je dan plana pao na koji datum; datum dobiva sljedeći slobodni dan
  plana tek kad raspored složi dan igre (`zajednicki_paket`). Bez rute se dan plana ne troši.
- **Rute bez datuma (108-05):** svaki plan ruta (karta, ili zemlja na karti IR lige) ima rute numerirane 1, 2, 3 … (`rute.plan`, `rute.nr`),
  cilj jednak broju dana pitanja (20 po izdanju). `rute_plan` je zapis koji je datum dobio koju rutu; „Složi rute“ po datumu uzima najprije
  slobodne rute niza. Dan igre treba paket i rutu: „sigurno dana“ karte je manji od ta dva broja.
- **Puštanje (108-08): jedan kalendar za sve igre** (`kalendar_izdanja`: datum → izdanje + dan plana), admin Čarobnjaci › Puštanje. Sve igre istog
  dana imaju isto izdanje i isti dan plana; n-ti dan kalendara = n-ta ruta. Od prvog dana kalendara stari paketi i krugovi ne vrijede, iza zadnjeg
  dana igre nemaju novih dana. U igru idu samo odobrena pitanja. Liga bez izdanja tih dana nema igru. Odvoženi dan se ne mijenja.
- Stanje i pojedinosti: `../A_Doku/AC_Sprint/Sprint-108/108_Sprint_Paketi_plan_bez_datuma.md`.

## Provjera odgovora (normalizacija)

Prije usporedbe s `name` i `aliase`, i unos i popis prolaze kroz isto:
1. mala slova, rezanje razmaka
2. ä→ae, ö→oe, ü→ue, ß→ss; ostali naglasci bez dijakritika (é→e)
3. bez članova na početku (der, die, das, den)
4. crtice, interpunkcija i višestruki razmaci → jedan razmak (`+` i `#` ostaju: C, C++, C#)

Regionalni sinonimi (Tomate = Paradeiser, Fahrrad = Velo) idu u `aliase` istog odgovora.

**Prepoznavanje po jeziku (65-03a, odluke Kresimira 5. i 6. 12. 2026):** `web/lib/erkennen.ts` je zajednička JEZGRA (razine, kratke riječi,
udaljenost, „Meinst du?“); pravila jezika su u modulu `web/lib/erkennen/<jezik>.ts` (članovi, dijakritika, kostur, nastavci, zvuk – sučelje
`erkennen/modul.ts`). Modul se bira po jeziku popisa (`Frage.sprache`, Edge `mitSprache`; bez jezika njemački); jezik bez modula → `allgemein.ts`.
Novi modul = datoteka + zapis u `MODULE` (erkennen.ts) + u `DATEIEN` (`scripts/supabase-sync.mjs`). Njemački modul se ne mijenja bez provjere
ključeva `normalized` u bazi. Razlog prepoznavanja je kod (`exakt`, `tippfehler:1`, `ja:<kod>` …), ne tekst. Importi modula s nastavkom `.ts`.
**Prepoznavanje pogrešaka – njemački modul (odluka 17. 11. 2026, kod: `web/lib/erkennen/de.ts`).** Njemački je težak za pisati,
pa igra oprašta pogreške. Male pogreške se **prihvaćaju odmah, bez pitanja** (igrač vidi „✓ Gezählt als X –
du hast „Y“ geschrieben“), ako vode na točno jedan odgovor:
- umlaut i ß u svakom zapisu: ä = ae = a, ö = oe = o, ü = ue = u, ß = ss = s; razmaci/crtice u složenicama
- isti „kostur“: udvojena slova, ck/k, tz/z, dt/t, th/t, ph/f, ie/i, y/i, c/k, v/f, rastezni h,
  jednina/množina i padežni nastavci (-e, -en, -n, -er, -s, -es)
- tipfeler: 1 slovo od 5 slova, 2 od 9 slova (zamjena susjednih slova = 1)
„Meinst du X?“ samo kad igra nije sigurna: unos blizu više odgovora, jedno slovo previše (od 7 slova),
isti zvuk (Kölner Phonetik), dio višedijelnog naziva. **Kratke riječi (do 4 slova) samo točno**, uz varijante umlauta.
Točan zapis uvijek pobjeđuje; ispravak nikad ne smije jedan točan odgovor pretvoriti u drugi.
Aliasi su i dalje potrebni za ono što algoritam ne može (sinonimi, strani oblici, bitno drukčiji zapisi: Portmonee).

**Sprint 92 (odluke Kresimira 15. 12. 2026, O1–O12) – unos, prepoznavanje i podrška za svaki jezik.** Redoslijed u `erkennen()`:
1 exakt → (falsch) → 2 Schreibweise → 2b pismo → 2c točna razlikovna riječ → 2d pismo s tipfelerom → 3 kostur / nastavci → 4 tipfeler →
5 razlikovna riječ s tipfelerom → 6 knapp → 7 klang. Točan naziv uvijek pobjeđuje.
- **Članovi i veznici** (`erkennen/funktionswoerter.ts`, jedna lista po jeziku): član na početku i veznik u sredini igrač ne mora pisati
  („Cid“ = „il Cid“, „Lago Garda“ = „Lago di Garda“). **Nastavci** (`erkennen/endungen.ts`): padež, množina, član na kraju („Москве“ = „Москва“).
  **Pismo** (`erkennen/pismo.ts`): latinica za ćirilicu, grčki, armenski, gruzijski i obrnuto („Moskva“ = „Москва“), samo kad su pisma različita.
  Ključ moderacije (`normalized`) se time ne mijenja – omotači čuvaju stari `schluessel`.
- **Razlikovna riječ** = riječ (od 4 slova) koja se unutar pitanja pojavljuje samo u jednom odgovoru: „Garda“ → „Meinst du Lago di Garda?“;
  zajednička riječ („Lago“, „Karamazov“) ne daje ništa (`teil:gemeinsam`). Lista u bazi `katalog_antworten_text.kurz` (+ `kurz_rucno`), igra je
  dobiva kao `Antwort.r`; bez nje jezgra računa istim kodom (`razlikovneRijeci`). **Nakon svake dopune odgovora pokrenuti generator**
  (admin › Inhalte › Izdanja › „Generiraj“, čarobnjaci korak „Izdanje gotovo“, ili `_tmp/razlikovna/generiraj.ts --upis`); ručno u Editoru › Katalog.
- **Odbijeni unosi** (`answer_rules` `falsch`) nikad ne dobivaju prijedlog ni prihvaćanje (razlog `falsch`); popis ostaje na serveru.
- Primjeri: `node scripts/erkennen-pruefen.ts` (web/). Sudari i provjere na podacima: `_tmp/razlikovna/` (`sudari.ts`, `razl_test.ts`).
  Plan i stanje: `../A_Doku/AC_Sprint/Done/Sprint-92/92_Sprint_Razlikovna_rijec.md`.

## Prepoznavanje odgovora (lekcije iz Dokle?)

Ovo je najosjetljiviji dio igre; Dokle? je na tome radio najviše nakon lansiranja.
- Male pogreške se priznaju odmah (vidi „Prepoznavanje pogrešaka“); veće ili dvosmislene → „Meinst du X?".
  **Nein** / Esc šalje točno ono što je upisano.
- ~~Unos od jedne riječi koji odgovara dijelu više naziva → ponudi najčešći (po `seltenheit_start`).~~ Sprint 92: samo **razlikovna riječ**
  (samo u tom odgovoru pitanja) → „Meinst du X?“; zajednička riječ ne daje ništa.
- Dvosmislen unos (isti alias kod više odgovora) → traži dopunu, ne „nicht gefunden". Naziv odgovora ima prednost pred istim aliasom drugog odgovora; od dva odgovora istog naziva vrijedi prvi (109-08, 28. 12. 2026.).
- Odbijeni pokušaji prikazuju se odvojeno od priznatih, s razlogom (`grenzen`).
- **Dopuna popisa samo u nacionalnim igrama** (Krešimir 29. 12. 2026.): u KO i IR igrač ne šalje nepriznate odgovore, ni sam ni automatski (okidač `journey_answers_kandidat`, `igre.razina <> 'nac'`). Veliki jezici nadjačali bi male, a popisi na svim jezicima ne mogu se održavati.
- `grenzen` uvijek vidljivo i istaknuto ispod pitanja.

## Bodovanje i ruta (lekcije iz Dokle?)

- **Kontinuirano bodovanje (odluka Kresimira 19. 11. 2026, Sprint 09e, `RECHEN_VERSION = 2`):** km odgovora =
  trasa × (1,5 % + 11 % × rijetkost) (`km_anteil_min/max` u pravilima – `spiel_regeln`, `kmFuer` u `web/lib/fahrt.ts`); vozilo je samo
  prikaz raspona. Raketa (jackpot) zadržava fiksni km; radar iznad 110 %.

- Rijetkost iz odgovora igrača koristi se tek od minimalnog broja odgovora dana;
  do tada vrijedi `seltenheit_start`. Prvi igrači ne smiju pomicati vozila.
- Duljinu rute kalibrirati tako da 8 najrjeđih odgovora (najbrže vozilo) stigne do cilja.
- Nemoguće visok rezultat (iznad teorijskog maksimuma) = kazna, ne cilj.
- **Rezultat vožnje je konačan čim je odigrana (45-P4, odluka Kresimira 29. 11. 2026):** boduje se rijetkošću s popisa (`seltenheit_start`);
  odgovori igrača služe samo za prikaz (udio, „Im Vergleich“), nema ponoćnog preračuna. Naknadno se preračunava samo vožnja igrača čiji je
  predloženi odgovor priznat (danas i jučer). Prekidač u Edge `fahrt`: `SELTENHEIT_AUS_SPIELERN`.
- Mobitel: pitanje, opis i polje vidljivi s otvorenom tipkovnicom; Pošalji radi na prvi dodir
  i ne zapinje kad mreža zakaže.
- Prijava mora raditi i u preglednicima unutar aplikacija (Instagram, TikTok, Messenger):
  igra se mora moći igrati bez prijave, a prijava bez skočnog prozora.

## Slaba veza, prekid i ponoć (25. 12. 2026, lekcije iz changeloga Dokla)
- **Veza:** provjera odgovora prekida se nakon 6 s i jednom se sama ponovi; zatim poruka `frage.nochmal_senden`, upis ostaje. Odgovor poslan prije isteka
  vremena vrijedi i kad server odgovori kasnije; nakon prekida ili „Meinst du …?“ pitanje ima još najmanje 10 s, jednom po pitanju.
- **Prekinuta službena vožnja** nastavlja se na istom pitanju (`…:v3:tag:N:lauf` u pregledniku, `Lauf` u `spiel/allgemein.ts`). Vrijeme pitanja teče i dok je
  stranica zatvorena, pa osvježavanje ne donosi prednost. Vožnja za zabavu se ne pamti; na drugi uređaj se ne prenosi.
- **Ponoć:** predaja i prijedlog odgovora do **00:30** po zoni igre (`game_date_open` u bazi i `ABSCHLUSS_MIN` u Edge funkciji `fahrt` – uvijek mijenjati oboje).
  Zatvaranje dana (`wieweit-tag-abschluss`) zato radi u :35, nikad prije tog roka.

## Početna rijetkost

**Katalog (`content/katalog`, Sprint 09e):** početna rijetkost iz posjećenosti de.wikipedia – udio = pv / zbroj pv pitanja,
r = 1 − ln(1 + 100·udio)/ln(101), ograničeno na 0,05–0,95; bez posjećenosti 0,95. Računa `web/scripts/katalog.mjs`
(za plan, build i pruefen); u igri pitanje ima id `kat_GG_PP_QQ`. U plan idu samo `status: bereit`, Katalog ima prednost pred
starim kategorijama, svako pitanje samo jednom, jedno dnevno iz iste podgrupe; težina = ručna ili percentili 4 : 2 : 1 iz
`leichtigkeit`; područje iz pitanja ili `gruppen.yaml`. Stare kategorije (niže) ostaju dok Katalog ne preuzme sve.

Dva ulaza, isti raspon (0,05–0,95, unutar kategorije):
- **`pv_score`**: pregledi članka na de.wikipedia, medijan mjeseca u zadnjih 36 mjeseci
  (otporno na skokove zbog vijesti), log-normalizirano. Bez članka = 0,95.
- **`schaetzung`**: procjena koliko se igrača sjeti tog odgovora (LLM ili čovjek).

`seltenheit_start = 0,7 × schaetzung + 0,3 × pv_score`; bez procjene vrijedi samo `pv_score`.

Zašto procjena dominira: pregledi mjere zanimanje, a ne prisjećanje. Iskrivljuju ih vijesti
(izbori, nesreće) i članci kod kojih grad i država dijele ime (Bremen, Salzburg, Genf).
Kod ponovnog pokretanja skripta preuzima postojeće `schaetzung` vrijednosti.
Kasnije: ovo je samo početak; s igračima rijetkost sve više određuju stvarni odgovori.
