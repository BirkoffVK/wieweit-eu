# Wie weit? – pravila projekta

Dnevna web-igra za DACH (Njemačka, Austrija, Švicarska) po uzoru na Dokle? (dokle.eu).
Svaki dan 8 kategorija; rjeđi točan odgovor daje brže vozilo i više kilometara na ruti.
Glavna domena: **wieweit.com** (.eu, .at i .ch preusmjeravaju na nju).

Cijeli koncept, odluke i otvorena pitanja: `../A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`.
Pročitaj ga prije većih odluka.

## Sadržaj bez builda (Sprint 78-00, 10. 12. 2026) – vrijedi ispred starijih odlomaka niže

**Sav sadržaj je u bazi (Supabase) i uređuje se u adminu; build i deploy samo za promjenu KODA.** U gitu su samo kod i alati.
- Igra: podaci igre, obris karte, nazivi kolodvora po jeziku, zavičaj – iz Workera `/daten/*` (`igre.json`, `igra/<igra>.json`,
  `karta/<KARTA>.json`, `orte/<igra>_<jezik>.json`, `heimat/<LAND>.json`, `texte/<jezik>.json`, `verzija.json`); `lib/liga.ts` drži kopiju na
  uređaju po verziji. Nema `web/data/`, `public/daten/`, `build-data.mjs`, `npm run data`.
- Worker: stranice (Reisen, kolodvori, Erfolgi, sitemap, ljuska igre za svaku aktivnu kartu) iz `worker_daten()` (`src/inhalt.ts`); `daten.json`
  nosi samo CSS. Slike Erfolga i vozila: Storage `erfolge` / `fahrzeuge`, Worker ih poslužuje na `/erfolge/<ikona>.webp`, `/fahrzeuge/<id>.webp`.
- Edge `fahrt`: mreža i polja iz `karta_geometrie` (admin › Netz › „Objavi mrežu“), zavičaj i zabranjene riječi iz baze.
- Tekstovi: baza `ui_texte`; u repozitoriju samo `web/texte/de-DE.json` i `web/texte-admin/de-DE.json` (ugrađena rezerva + novi ključevi;
  build ih registrira i osvježava iz baze). Novi tekst admina: ključ u `texte-admin/de-DE.json` + upis u `ui_texte` (de/en/hr).
- Promjene `inhalt_verzija` (okidači na tablicama sadržaja) prazne predmemoriju Workera i kopiju igre; igrač vidi promjenu za ≤ 60 s.
- Zavičaj nove zemlje: `python tools/orte_plz.py <LAND>` → SQL u `supabase/migrations/` → izvesti.
- Stari kod, YAML, generirani podaci: `B_App/_arhiva/kod_2026-12-10/`; veliki izvozi (duel/katalog ed_01, slike, stari podaci): `../_arhiva/` (nije u gitu).
- Popis i stanje: `../A_Doku/AC_Sprint/Done/Sprint-78/78-00_Sadrzaj_bez_builda_popis.md`.

## Rad na bazi dok igrači igraju (Sprint 98, Kresimir 17. 12. 2026)

Nova izdanja i sadržaj pripremaju se uz igru u tijeku. Instanca ima ≈ 1 GB RAM-a (shared_buffers 256 MB) uz bazu od 4,5+ GB: puni prolaz
kroz veliku tablicu ide s diska i istiskuje iz memorije podatke igrača. Prostor je jeftin, procesor i memorija nisu.
- **Uvijek po izvoru (i izdanju), nikad cijela tablica** – u funkcijama, preračunima, brojanjima i skriptama. Filtar mora pogoditi indeks
  ili particiju prozora (`zielgruppe`, `edition`). Primjer: `katalog_stufen_aktualisieren(izvor, izdanje)`; cijela verzija bez argumenata samo
  iznimno.
- **Nikad `VACUUM FULL` dok igra radi** (zaključa cijelu tablicu i za čitanje – 44 s na `katalog_antworten_text`). Nakon velikih upisa
  `VACUUM (ANALYZE)`; FULL samo uz dogovor s Kresimirom, noću.
- **Veliki UPDATE / INSERT po izvoru i u obrocima** (≤ 1 MB SQL-a po zahtjevu), ne jedna naredba preko svih izvora.
- **Teške admin funkcije s `pg_advisory_xact_lock`** (dvije iste se ne vrte istodobno); igrači nikad ne čekaju na takvo zaključavanje.
- Nova ili promijenjena funkcija nad velikim tablicama: prije predaje `EXPLAIN (ANALYZE)` za jedan izvor; ako se pojavi milijunski međurezultat
  ili sort na disk, prepisati redoslijed spoja. Potrošnja: `extensions.pg_stat_statements` (samo čitanje).
- Plan i mjerenja: `../A_Doku/AC_Sprint/Sprint-98/98_Sprint_Zdravlje_baze_admin_funkcije.md`.

## Sučelje (Sprint 90, 12.–13. 12. 2026) – vrijedi ispred starijih odlomaka o Fahrgastu, Statistici i naslovnici

- **Putnik (Fahrgast)** u 6 blokova + „Moj napredak“ (Erfolgi, putni dnevnik, statistika); 🔊 samo u Putnik › Postavke, ne u zaglavlju.
- **Statistika** je zasebna stranica s karticama (pregled, dnevnik, karta, znanje, duel) i izborom igre; ulazi iz Tagesbilanza (postotak → Überblick).
- **Heute: tri kartice vožnji** (`LigaWahl.tsx` `LigaLeiste`) – moje igre, stanje dana „–“ / „83 % ✓“, „{n} / 3“; poslije razina (`info.razina`: zajedničko → IR → zemlja).
  Tagesbilanz: glavni gumb **„Sljedeća vožnja“** (prva neodvožena od mojih), kad su sve odvožene glavni je „Pokreni duel“.
- **Znak igre** (`components/SpielZnak.tsx`): zastava iz jezika sučelja igre ili slika `/znakovi/<igre.znak>.webp` (IR, zajednička); bez slike ništa.
  Popisi igara po skupinama Moje - Zajedničke - Interrail - Zemlje (`SpielOptionen.tsx`) – nigdje sve igre u jednom redu.
- **Jezik duela** = jezik sučelja igrača → osnovni jezik izvora duela (`spieler_duell_jezik`; fr-CH → chd, caf → cae); u duelu redak „Duel: {zastava} {jezik}“.
- **Pozadina zemlje** na svim prikazima osim velike karte; mala karta s vožnjom dolje lijevo **samo na Heute dok vožnja traje**; IR karta: boje i krajolik prate
  zemlju i područje kolodvora vlaka. **Naglasak u boji zemlje** `--land-a/b/c` (`useLandFarben`) samo na tri mjesta (kartica vožnje, kartica dana, znak u zaglavlju).
- Stranice Workera: znakovi mojih igara i boje iz pohrane preglednika (`wieweit:meine_spiele`, `wieweit:land:<KARTA>`, `wieweit:pozadina:<KARTA>`).
- Plan i izvedba: `../A_Doku/AC_Sprint/Sprint-90/90_Sprint_Sucelje_prije_onboardinga.md`.

## Trenutna faza

**Prototip njemačke rute (DE).** Cilj: provjeriti s obitelji i prijateljima je li igra zabavna.
- Statična web-stranica. **Dva načina** (prekidač u `web/.env.local`, vidi `supabase/README.md`): Supabase način (anonimna sesija,
  prepoznavanje i službena vožnja na serveru, `spiel.json` bez popisa odgovora) i lokalni prototip (`NEXT_PUBLIC_WIEWEIT_LOKAL=1`
  ili bez Supabase podataka: popisi u pregledniku, ništa se ne šalje). Veza sa serverom: `web/lib/server.ts`.
- **Sprint 02 (u tijeku, 17. 11.):** Supabase (Frankfurt) – anonimna prijava, jedna službena vožnja po danu,
  provjera odgovora na serveru. Baza, pravila i postavljanje: `supabase/README.md`. Klijent nikad ne piše rezultate,
  a tajni ključ (`sb_secret_…`) je samo u `web/.env.local` (nikad `NEXT_PUBLIC_`, nikad u git).
- **Fahrgast (02e, 18. 11.):** javno ime Spitzname ili `Fahrgast-` + 8 znamenki (skriveni UUID nikad se ne prikazuje,
  pravo ime ne pitamo nikad); Heimat „Zuhause“ / Heimatbahnhof / Ort (bez PLZ-a u bazi). Vidi `supabase/README.md`.
- **Sprint 04 (19. 11. 2026, `A_Doku/AC_Sprint/Done/04_…`):** po pitanju jedan kandidat za popis (igrač bira nakon vožnje);
  ~~puni popis odgovora tek kad je dan zatvoren (00:15)~~ – **ukinuto u Sprintu 67 (6. 12. 2026): puni popis s km, udjelom igrača (od 20 vožnji)
  i „3 najčešća“ (igrači ili naša procjena) odmah nakon vožnje; admin Inhalte › Odgovori dana (`admin_antworten_tag`); Sprint 68: sva statistika
  odgovora po jeziku sadržaja igrača (`journeys.sprache` → `answer_daily_stats.sprache`, `frage_zaehler_sprache`), prag 20 po jeziku**; „Im Vergleich“ nakon vožnje (od 20 vožnji); navigacija
  Heute · Reisen · Karte · Mehr (Statistik na Fahrgast, upute „So funktioniert's“ pod ❓); javne stranice dana i `/de/reisen/`
  slaže Cloudflare Worker (`worker/`) iz funkcija `reisen_*` (pragovi u bazi); „Perle des Tages“ i glasanje otpadaju.
- **Provjera SQL-a (Claude):** migracije se mogu izvesti na lokalnom Postgresu 16 u kontejneru (`/usr/lib/postgresql/16/bin`,
  zamjena za Supabase auth: uloge anon/authenticated/service_role, shema auth s users, uid(), jwt()) – sve migracije redom.
- Lige i plaćanje (Paddle) kasnije.
- **Logika igre bez DOM-a je zajednička s serverom:** `web/lib/erkennen.ts`, `felder.ts`, `netz.ts`, `fahrt.ts`, `typen.ts`
  kopiraju se u `supabase/functions/_shared/lib/` (`npm run supabase:sync`). Nakon promjene u tim datotekama ili u
  karta.ts: `npm run supabase:sync` → deploy funkcije (78-00: pravila i mreža su u bazi – bez builda).
  U `lib/` samo relativni importi (bez `@/`). Tijek vožnje (trasa dana, pitanja, Endstation) je u `lib/fahrt.ts`.
- Logiku bodovanja i provjere odgovora drži u jednom modulu bez ovisnosti o DOM-u,
  jer kasnije prelazi na server (Edge Functions).

## Struktura

```
B_App/
  CLAUDE.md
  content/
    plan/de/      raspored: tag-XX.yaml – **Sprint 60: jedna trasa dana Von → cilj (format 3: von, ziel, trasse, fragen – 8 pitanja iz Kataloga)**;
                  do Sprinta 61 (novi generator: paketi pitanja odvojeno od trasa, raspored od 1. 11. 2026) postoje stari dani format 2 (Tagesdreieck),
                  koje `build-data.mjs` čita kao prvi par trokuta (premosnica)
    spiele.yaml   ⚠️ NIJE izvor istine (64-02c): igre su u bazi `public.spiele` (admin Inhalte › Netz); datoteku čita još samo editor i skripte prvog punjenja
    katalog/      baza pitanja iz Kataloga (Sprint 09, izdanja Sprint 11): e<NN>/gruppen.yaml + e<NN>/GG/GG.PP.QQ.yaml (pitanje + odgovori s pv_monat); puni je `npm run import` u editor/ iz source-liste/ (Excel od ChatGPT-a = ulaz, ne baza); uređuje se u editoru; u plan idu samo `status: bereit`
    source-liste/ ulazne Excel liste (ChatGPT) – samo čitanje; DE-DE/ = glavna igra
    duell-master/ izvor duel-pitanja (duell_de_GG.json) – u bazu `npm run supabase:duell` (prvo punjenje, 63-01)
    lernen/       Lernen: pojmovi, riječi, rečenice, opisi (de/hr/en) – u bazu `npm run supabase:lernen`
    (arhivirano 5. 12. 2026 u `B_App/_arhiva/content/`: duell-generator/, duell/ (stari YAML tijek + `npm run duell`), routenfragen/, _tmp/,
     source-liste/DE-R1…R5, routen/_tmp/, PRUEFEN.md, ideen.md, 63-08: kategorien/ – ništa se ne koristi; Excel strukture Kataloga u `A_Doku/AA_Strategija/`)
    routen/       prazno (64-04a): mreža, tekstovi, nazivi po jeziku, slike i činjenice kolodvora žive u bazi / Storageu (admin Inhalte › Netz).
                  64-02c: mreža (kolodvori, veze) i igre žive u bazi (`netz_orte`, `netz_kanten`, `spiele`) – admin Inhalte › Netz;
                  `orte.yaml` / `netz_de.yaml` u `_arhiva/`; nova karta: `routen/orte_<igra>.yaml` + `netz_<igra>.yaml` (tools/netz.py) → `npm run supabase:netz`
  supabase/       baza: migrations/ (SQL – samo nove, još neizvedene; izvedene se premještaju u migrations/Done/), functions/ (Edge Functions) – vidi supabase/README.md
  worker/         Cloudflare Worker (Sprint 04f): statična igra (web/out) + stranice Reisen iz baze (/de/reisen/…, sitemap) – vidi worker/README.md
  editor/         urednik sadržaja (Sprint 09; zasad lokalno – odluka Kresimira 29. 11. 2026: u Sprintu 46 na web, pitanja u posebnom gitu): uvoz Excel → content/katalog – vidi editor/README.md
  (admin/)        STARI admin (Sprint 03c, statičan) – 1. 12. 2026 premješten u `_tmp/admin_stari_45-04`, ne koristi se (zamijenio ga admin-app)
  admin-app/      NOVA admin aplikacija (Sprint 45, makete odobrene 29. 11. 2026): Next.js kao igra, statični export za admin.wieweit.com;
                  izgled i tekstovi iz web/ (kopf.css, globals.css, texte.ts – ključevi admin.app_*), nikad u paketu igre. **Od 1. 12. 2026 na
                  admin.wieweit.com iza Cloudflare Accessa (45-04)**; deploy `npm run build` + `npx wrangler@4 deploy` (`wrangler.jsonc`: workers.dev
                  isključen – ne mijenjati). `npm run dev` → localhost:3001; uputa admin-app/ANLEITUNG.md
  tools/          skripte za prikupljanje i provjeru sadržaja (Python, samo stdlib)
                  orte_plz.py: popis mjesta s PLZ-om (GeoNames DE/AT/CH, `tools/.cache/geonames/`) za Fahrgast → Ort
                  bahnhof_medien.py: slike (Commons) i činjenice (Wikidata) za stranice kolodvora → content/routen/
                  bahnhof_medien.yaml (freigabe: false) + web/public/bahnhof/<id>.jpg; pokreće Kresimir (Sprint 16)
  web/            igra: Next.js, statični export; YAML → data/spiel.json pri dev/build (vidi web/README.md)
```

## Jezik

- **Tekst sučelja nikad izravno u kodu (Sprint 37, odluka Kresimira 25. 11. 2026):** svaki tekst koji igrač vidi ide u
  `web/texte/de-DE.json` i čita se preko `t()` / `tn()` / `tx()` (`web/lib/texte.ts`; Worker: `worker/src/texte.ts`, isti JSON).
  **65-00a: izvor je baza `ui_texte`** – `web/texte*/` su zrcalo (build: `scripts/texte-sync.mjs`). Novi ključ = upis u `de-DE.json`;
  postojeći tekst (i njemački) mijenja se samo u adminu – nikad ne uređivati postojeće tekstove u datotekama.
- **Sve što igra kaže, javi ili pokaže ide kroz izbor jezika (Kresimir 5. 12. 2026):** ništa upisano u kod; greške baze kao kod `podrucje:kod`
  (→ `db.*`), nikad tekst; sadržaj (pitanja, odgovori, duel, kolodvori) na jeziku sučelja igrača; odgovori se provjeravaju na jeziku igrača.
  Server (`fahrt`) šalje kod greške, ne tekst. Pravila i oblik: `web/texte/README.md`. Prije predaje sprinta: `npm run texte:pruefen`.
- **Jezik sučelja ≠ jezik igre (Sprint 44, odluka Kresimira 28. 11. 2026)** – u igri, adminu i editoru: `ui_sprache` (gumbi, natpisi) i
  `spiel` (karta, pitanja, ljestvica; njezin `sprache` iz `spiele.yaml`), nikad jedno za oboje. Novi jezik sučelja = nova datoteka u
  `web/texte/` bez izmjene koda (igra je učitava po odabiru, Worker po kolačiću `wieweit_ui`, admin `?sprache=`); pseudo-jezik `xx`
  (Testmodus) pokazuje tekst koji nije izvučen. Naziv svugdje **„WieWeit? – Quiz“** (kratko „WieWeit?“). Plan: `A_Doku/AC_Sprint/44_…`.
- **Prompt za KI (moderacija) u potpunosti na jeziku igre, nikad na jeziku sučelja admina** (odluka Kresimira 29. 11. 2026): `tIn(jezikIgre, ključ)`
  u `web/lib/texte.ts`; ključevi prompta popisani u `web/texte/README.md`.
- **Objašnjenja preko `Tipp` (odluka Kresimira 25. 11. 2026, zlatno pravilo 1.9):** pojam koji treba objašnjenje dobiva ⓘ
  (`web/components/Tipp.tsx`) – dodir otvara oblačić s jednom rečenicom; tekst i oznaka (`aria-label`) u `de-DE.json` (`tipp.*`).
  **Obavezno za svaku novu stranicu i opciju.** Nikad ⓘ unutar gumba/poveznice; objašnjenje ne stoji stalno na ekranu (pravilo 1.7).
- Više jezika (odluka 25. 11. 2026): igrači se grupiraju po jeziku (de-DE, de-AT, de-CH, fr-FR …), svaki jezik ima svoju kartu i svoje
  popise pitanja; jezik i zona igre su u `content/spiele.yaml` (`sprache`, `zeitzone`).
- Igra, sadržaj i ključevi u YAML-u: **njemački** (`frage`, `antworten`, `seltenheit_start`).
- Dokumentacija, komentari u kodu i komunikacija s Kresimirom: **hrvatski**.
- Nazivi u kodu (varijable, funkcije): engleski ili njemački, dosljedno unutar datoteke.

## Format kategorije

```yaml
id: kantone_ch
frage: "Nenne einen Schweizer Kanton"
grenzen: "Što vrijedi, što ne. Igrač ovo vidi."
bereich: geografie        # jedno od 8 područja (vidi niže)
schwierigkeit: mittel     # leicht | mittel | schwer (raspodjela po danu: Sprint 61)
basis: kantone            # izvor podataka; više kategorija (varijanti) može dijeliti isti
typ: geschlossen          # geschlossen = konačan popis | offen = otvorena kategorija
komplett: true            # popis je potpun (zatvoren skup, npr. 16 Landeshauptstädte) – npm run pruefen ne traži minimum
kurzliste: true           # samo kratki zatvoreni popisi (planeti, horoskop …): jedan dnevno ako ga ima – tu igrači upisuju smiješne krive odgovore
modus: hinfahrt           # hinfahrt | rueckfahrt (u kojem setu se pojavljuje; bodovanje je isto); bez polja = hinfahrt
routen: [ch]              # na kojim rutama se može pojaviti
quelle: "wikidata:Q23058" # ili "llm", "manuell"
stand: "2026-11-16"
antworten:
  - id: zuerich           # slug: mala slova, ä→ae, razmaci → -
    name: "Zürich"        # prikazni oblik
    aliase: ["Kanton Zürich", "ZH", "Zurich"]
    wikidata: Q11943
    artikel: "Kanton Zürich"
    pageviews_365: 900000   # medijan mjeseca (36 mj.) × 12
    pv_score: 0.45          # rijetkost samo iz pregleda
    schaetzung: 0.05        # procjena: koliko se ljudi toga sjeti (null = nema)
    seltenheit_start: 0.17  # 0 = svi to kažu, 1 = nitko; računa skripta
    jackpot: true           # samo kod 2 ručno odabrana odgovora po kategoriji (🚀 Rakete)
```

**Jackpot (🚀 Rakete):** svaka kategorija ima točno 2 odgovora s `jackpot: true`. Točni, poznati,
ali neočekivani ili duhoviti (Quietscheente u kupaonici), ne opskurni. Vrijede više od Flugzeuga
(km i radar u pravilima igre – baza `spiel_regeln`). Dugi rep popisa ne treba procjenu: bez `schaetzung` dobiva visoku rijetkost.

## Pravila igre

Sve brojke (vrijeme, vozila, km, cilj, radar, rijetkost) su u bazi, tablica `regeln` – Sprint 79: jedan skup za sve igre, `spiel_regeln` je pogled po igri (64-01a; prije `content/regeln.yaml`,
sada u `_arhiva/`). Mijenjaju se samo u adminu **Betrieb › Regeln** (provjera i dnevnik u bazi). Edge ih čita iz baze (60 s cache),
build igre ih upisuje u `spiel.json` iz baze. Kod ih nikad ne upisuje ručno.

## Vožnja dana (Sprint 60, odluke Kresimira 4. 12. 2026)

- **Jedna vožnja dnevno, uvijek jedan smjer, ista za sve igrače:** trasa Von → cilj iz plana dana (`Tag`: `von`, `ziel`, `trasse`, `fragen`).
- Igrač na početku vidi samo **„Heute ab X“**; **cilj i cijela dionica otkrivaju se tek na kraju vožnje** (karta tijekom vožnje: `Karte` › `verdeckt`
  crta trasu samo do vlaka, bez obruba mogućih polja). Skrivanje je samo u sučelju – podaci dana u pregledniku sadrže cilj.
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
  (15 … 175), 0 = ništa; izbor dana, „Tag zurücksetzen“, „Feier testen“, erkennung-ispis. Secret `WIEWEIT_TESTMODUS=0` gasi sve. Prije
  objave ništa ne treba isključivati – popis se isprazni. Bez servera (lokalni razvoj) Testmodus je uvijek uključen.
- Rezultat dana sprema se u pregledniku (`wieweit:de:ergebnisse`: dnevni %, km², osvojena polja); stanje partije `wieweit:de:v3:tag:N`. Kasnije službena vožnja na serveru (Sprint 02).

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

## Kategorije bez Wikidate (`quelle: "llm"`)

Kurirani i otvoreni popisi (vrste B i C iz `_arhiva/content/ideen.md`) nemaju preglede.
Format je isti, ali bez `wikidata`, `artikel`, `pageviews_365` i `pv_score`;
`seltenheit_start = schaetzung`. Procjena je složena po redoslijedu učestalosti
(najčešći odgovor prvi) i može se ručno ispraviti po odgovoru.
Otvorene kategorije imaju `typ: offen`: popis je samo početak, igrači ga dopunjuju.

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
- Dvosmislen unos (isti alias kod više odgovora) → traži dopunu, ne „nicht gefunden".
- Odbijeni pokušaji prikazuju se odvojeno od priznatih, s razlogom (`grenzen`).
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

## Pravila

- **Ne kopirati Dokle:** ni izgled, ni fontove, ni tekstove, ni nazive vozila. Preuzimamo samo mehaniku.
- Sadržaj se mijenja u YAML datotekama, ne u kodu.
- Skripte nikad ne pregaze ručno uređenu kategoriju: ako datoteka postoji, pišu `<id>.neu.yaml`.
  Usporedi u VS Codeu, prenesi što želiš, pa `.neu.yaml` obriši.
- Wikidata je CC0; pregledi s Wikimedia API-ja šalju User-Agent `wieweit-dev/0.1 (https://wieweit.com)`.
- Nikakvi osobni podaci igrača u repozitoriju.
- Bez tuđih marki i logotipa u igri (vozila neutralna, npr. Schnellzug, ne ICE); marka samo kao označeni sponzor.
- SEO od prvog deploya: server-renderiran HTML, title/description/canonical, OpenGraph, schema.org JSON-LD,
  sitemap, robots, hreflang de-DE/de-AT/de-CH (detalji u sažetku, poglavlje 5).

## Naredbe

```bash
python tools/wikidata_kategorie.py --liste            # baze i njihove varijante
python tools/wikidata_kategorie.py elemente_gas       # jedna kategorija
python tools/wikidata_kategorie.py --basis laender    # sve varijante jedne baze
python tools/wikidata_kategorie.py --alle             # sve
```

Skripta radi po modelu **baza → varijante**: `BASEN` = jedan Wikidata upit
(npr. članice UN-a s kontinentom), `KATEGORIEN` = varijante kao Python filtri nad tom bazom.
Nova varijanta postojeće baze = samo novi zapis u `KATEGORIEN` s `filter` i `erwartet`.
`erwartet` je raspon za provjeru; izvan njega skripta upozori.
Pregledi se pamte u `tools/.cache/` (nije u gitu).
Na Windowsu umjesto `python` po potrebi `py`.

## Izdanja i objava (Sprint 11, odluke Kresimira 20. 11. 2026)

- Svaki očišćeni set pitanja = izdanje (`content/katalog/e01/`, Regio `content/katalog-regio/<ime>/e01/`), id `kat_e01_GG_PP_QQ`.
- Nova lista se prije ulaska u bazu čisti ovdje u chatu i prolazi Wikipediju; tek tada `npm run import`.
- Paketi uzimaju samo `status: bereit` + `freigabe: true` (+ `aktiv`) iz baze; kada je pitanje bilo u igri bilježi `katalog_objave` (61-03).
  Objavljeno pitanje uvoz ne dira. Detalji: `A_Doku/AC_Sprint/Done/11_Izdanja_i_objava.md`.
- **Supabase je jedini izvor istine (Kresimir 5. 12. 2026, 63-08):** igra, admin i Edge ne čitaju sadržaj iz datoteka; build igre slaže samo mrežu,
  kartu, polja i pravila (prijelaz – Sprint 64 ih seli u bazu). Što zastari ide u `_arhiva/` (ništa se ne briše). Arhivirani: `kategorien/`, `routenfragen/`.
- **QA sadržaja (27. 11. 2026):** Excel u `source-liste/DE-DE` je Gemini-pregledana verzija (1440 „Spremno“, odgovori
  `Aktivno`/`Neaktivno`). `Neaktivno` = spojen u alias drugog odgovora ili uljez → **ne ulazi u igru** (filtar u
  `web/scripts/katalog.mjs`), ostaje u YAML-u. `npm run import -- --freigabe` postavlja „Spremno“ + `entwurf` → `bereit`
  + `freigabe` i označava kratke popise (≤12 aktivnih: `kurzliste`+`komplett`, ≤20: `komplett`). Alias koji je ime/alias
  drugog aktivnog odgovora ostaje samo kod češćeg. Ispravke sadržaja idu u Excel (list `Audit_Protokoll`), ne u YAML.
  Nalaz: `A_Doku/AC_Sprint/Done/39_Inhalt_QA_Katalog.md`.

## Fahrtenbuch (Sprint 06a, odluke Kresimira 20. 11. 2026)

- Detalji vožnji starijih od jučer samo s pravom `fahrtenbuch_archive` (tablica `entitlements`; RLS + Edge funkcija).
  Detalji: `A_Doku/AC_Sprint/Done/06_Sprint_Meine_Fahrtenbuch_Pretplata.md`.

## Abo i proba (Sprint 06b, odluke Kresimira 20. 11. 2026)

- **Wie weit? Abo 3,99 €/mj ili 29,99 €/god** (CHF isto) preko **Paddlea** (račun dabrory.games); proba **14 dana** bez
  kartice, jednom po računu, 1 Regio liga po izboru ali ne domaća (Heimat). Otkaz jednim klikom (Paddle portal).
- **23. 11. 2026: Regio lige besplatne uz prijavu** (`recht` 'spiel' = prijavljen; migracija `…150000_regio_kostenlos.sql`) –
  „ako smo besplatni, onda smo besplatni“ (posjete → sponzori na vozilima). Što ostaje u Abou, odlučuje se u fazi pretplate.
- Pitanje „smije li?“ samo preko baze: `public.recht(user, 'fahrtenbuch' | 'spiel' + spiel | 'premium')`; igra čita
  `mein_status()`. Prava: `entitlements` (`abo` iz webhooka, `probe`, staro `fahrtenbuch_archive` za test).
- Webhook: Edge funkcija `paddle` (potpis) → `paddle_ereignis()` (idempotentno po event_id, redoslijed po occurred_at).
- Tajne `PADDLE_API_KEY`, `PADDLE_WEBHOOK_SECRET` (+ `PADDLE_UMGEBUNG=live` za pravi račun) samo u Supabase secrets;
  u `web/.env.local` samo javno: `NEXT_PUBLIC_PADDLE_CLIENT_TOKEN`, `NEXT_PUBLIC_PADDLE_PREIS_MONAT`, `…_JAHR`.
- Fahrtenbuch je mjesečni kalendar (`?ansicht=fahrgast&fahrt=JJJJ-MM-DD`); stariji dani bez Aboa: samo km.

## Jedna aplikacija za sve lige (Sprint 12, odluke Kresimira 20. 11. 2026)

- Jedna aplikacija za sve glavne igre (Sprint 60: Regio lige ukinute; `/de/regio/…` → 301 na `/de/`); infrastruktura za više igara ostaje za HR / UK (Sprint 57).
- Aktivna liga: `web/lib/liga.ts` (žive vrijednosti, `ligaLaden`/`ligaSetzen`, `LIGA_EVENT`). Podatke lige čitati pri
  iscrtavanju ili u funkciji – **nikad u konstanti na razini modula**. Promjena lige iznova složi igru (`key = liga`).
- Igra dana je u `web/components/spiel/` (Partie, Tagesbilanz, Antworten, Teile, allgemein); `components/Spiel.tsx` je ljuska.
- Podaci liga za preglednik: Worker `/daten/igra/<igra>.json` iz baze (78-00h); u igru nije ugrađena nijedna igra.
- Jedan build (`npm run build` = `build:alle`). Detalji: `A_Doku/AC_Sprint/Done/12_Jedna_aplikacija_lige.md`.

## Privatne lige i pozivnice (Sprint 13, odluke Kresimira 20. 11. 2026)

**Sprint 18 (odluke Kresimira 22. 11. 2026):** prijatelji = privatne lige (nema zasebne liste prijatelja); netko može biti
u više liga; bez pretplate osnovati 3 / član u 10 (pretplata 20 / 50, `liga_grenzen`) – prosječni igrač bez pretplate;
„Deine Mitspieler“ (`meine_mitspieler`), blokiranje (`blockiert`, jednosmjerno, blokirani ostaje u tablici zajedničke
lige), oznaka online samo uz dozvolu (`profiles.online_zeigen`, zadano isključeno). Član vidi ime, Heimat, zajedničke
lige – nikad e-poštu. Detalji: `A_Doku/AC_Sprint/Done/18_Sprint_Freundesligen.md`.

- Ligu i dvoboj smije kreirati/organizirati svaki prijavljeni član; gost ulazi preko pozivnice. Bez pretplate danas i
  jučer; pretplata = više dana i više liga (`liga_grenzen`). Liga do 100 članova, tablica nad Bundesligom.
- Sve preko funkcija baze (`liga_*`, `einladung_*`, `meine_ligen`); igrači nemaju izravan pristup tablicama.
- Pozivnica: kod 6 znakova, poveznica `…/?einladung=KOD`; prikaz `web/components/Ligen.tsx` (navigacija 👥 Freunde).
- **Naziv za igrača (odluka Kresimira 20. 11. 2026): „Freundesliga“ / „Freundesligen“** (Bundesliga = glavna igra,
  Regio-Liga = regionalna); u kodu, bazi i URL-u ostaje `ligen`/`liga_*`.

## UX: račun i Fahrgast (Sprint 15, 20. 11. 2026)

- Fahrgast redom: Konto/Anmelden · Abo · Fahrtenbuch · Bilanz · Name · Heimat · Daten · Hilfe; odjeljci imaju id `fg-<bereich>`.
  Skok: `fahrgastOeffnen("abo")` / `bereichZeigen()` u `components/Konto.tsx`, adresa `?ansicht=fahrgast&bereich=abo`.
- Odjava briše spremljene dane računa u pregledniku (`wieweit:<liga>:v3:tag:*`, `…:ergebnisse`, `…:nachberechnet:*`; tema ostaje).
- Razvojni alati (`TestTag`, brisanje spremljenih vožnji) samo za testere (`useTestmodus()`, Sprint 39).
- Zaglavlje: natpis „Anmelden“ samo na 600–899 px (73-01: na ≥ 900 px zaglavlje je u stupcu `--stupac`, uvijek sažeto – bez „– Quiz“ i natpisa).
- Detalji: `A_Doku/AC_Sprint/Done/13_Pozivnice_i_lige.md`.

## Prijava Googleom (Sprint 25-0, odluka Kresimira 23. 11. 2026)
- Uz e-poštu s kodom: gumb „Mit Google anmelden“ (`components/Konto.tsx`); Apple slijedi kad bude Apple Developer račun.
- Isti tok kao e-pošta: gost → `linkIdentity` (isti identitet postaje račun; u Supabaseu mora biti uključen „Allow manual linking“);
  Google-račun već ima račun → prijava + `zusammenfuehren()`. Kod: `lib/server.ts` (`oauthStarten`, `oauthRueckkehr`).
- U preglednicima unutar aplikacija (Instagram, TikTok, Facebook) gumb se ne prikazuje – ondje ostaje e-pošta.
- Googleov znak je iznimka od pravila „bez tuđih marki“: samo službena, nepromijenjena datoteka `public/anmelden/google-g.png`.
- Adrese za povratak moraju biti u Supabase → Authentication → URL Configuration → Redirect URLs; Client Secret samo u Supabaseu.
- Detalji i testna lista: `A_Doku/AC_Sprint/Done/25-0_Sprint_Prijava_Google_Apple.md` (Apple dio → `AC_Sprint/ZZ_kasnije/43_Sprint_Prijava_Apple.md`).

## Stranice kolodvora (Sprint 16, odluke Kresimira 21. 11. 2026)
- **Jedna stranica po mjestu** `/de/bahnhof/<id s „-“>/` za sve lige (252 mjesta: 81 Bundesliga + 171 Regio); podaci po ligi.
  Izgled kao igra (isto zaglavlje, navigacija, tema, podnožje – `worker/src/seiten.ts` `rahmen`).
- Brojke samo za vožene kolodvore (`befahren`), inače „Noch nicht befahren“; dani u trokutu samo za kolodvore trokuta,
  uz dan polasci/dolasci (ispod 5 „<5“); javno **3 najčešća odgovora** (`reisen_konst.top = 3`, migracija 16).
- Slike i činjenice (64-04a): baza `netz_orte` (stanovnici, visina kao brojevi; slika s autorom, licencom i odobrenjem) + Storage `bahnhof`;
  uređivanje u adminu Inhalte › Netz. Objavljuje se samo odobrena slika s autorom i licencom (provjera u bazi). Bez slika ljudi.
- Tekstovi kolodvora (gruss + text): baza `netz_texte` po kolodvoru i jeziku (64-03a), uređivanje u adminu Inhalte › Netz.
- **Naziv i rečenica kolodvora na jeziku igrača (64-03b–d):** egzonimi iz Wikidate (admin Netz), rečenice kroz Übersetzung › Batch; build →
  `public/daten/orte/<igra>_<jezik>.json`; igra `ortsSpracheLaden` (lib/liga.ts), Worker `src/orteSprache.ts` (getteri po jeziku zahtjeva).
  Pozdrav ostaje izvoran. Novi prikaz naziva kolodvora uvijek preko `ST[id].name` (igra) / `O[id].n` (Worker) – nikad naziv kopiran u konstantu.
- Iz igre `components/BahnhofLink.tsx`: redak Von → Nach (prije Abfahrt), Tagesbilanz, Fahrtenbuch – **nikad usred vožnje**.
- Detalji: `A_Doku/AC_Sprint/Done/16_Sprint_Bahnhoefe.md`.

## Reisen za sve lige (Sprint 17, odluke Kresimira 22. 11. 2026)
- `/de/reisen/…` (Worker); Sprint 60: Regio Reisen ukinut (`/de/regio/<ime>/reisen/…` → 301 na `/de/reisen/…`).
- Stranica dana: kratke kartice tri kolodvora (pozdrav, prva rečenica, slika, poveznica) – puni tekst samo na stranici
  kolodvora; „Am selben Tag“ vodi na isti dan u ostalim ligama; `/de/reisen/` ima blok „Regio heute“.
- U igri: `reisenUrl()` (`components/Navi.tsx`) vodi na Reisen aktivne lige.
- Detalji: `A_Doku/AC_Sprint/Done/17_Sprint_Reisen.md`.

## Duell (Sprint 19, odluke Kresimira 20. i 22. 11. 2026)
- Igraju i gosti (odluka 23. 11. 2026, prekidač `duell_konst()->'gaeste'`; gost → račun zadržava duele).
- **Tok (odluka 23. 11. 2026):** izazivač odmah igra cijeli duel (5 rundi × 3 pitanja, sam bira područja), protivnik dobiva
  izazov tek tada i igra ista pitanja kad hoće; 20 s po pitanju, bez odgovora = netočno (prekidač `zeitlimit`); rezultat
  i tuđi odgovori tek kad su oba gotova; rok 24 h po igraču; Elo za sve duele. Nakon duela: Revanche (`duell_revanche`),
  Teilen, poziv u Freundesligu u igri (`liga_direkt_einladungen`, `duell_liga_einladen`, `liga_einladung_antworten`).
- Protivnik: član zajedničke Freundeslige (izazov) ili nasumično među online igračima uz potvrdu; otvoreni duel odmah (bez čekanja).
- Pitanja (od 63-01): izvor `content/duell-master/`, u bazi `duell_fragen` / `duell_optionen` / `duell_texte`; prvo punjenje `npm run supabase:duell` u web/.
  Stari tijek (`content/duell/` + `npm run duell`) arhiviran u `_arhiva/content/` (5. 12. 2026).
- Baza: migracija 19b, sve preko funkcija `duell_*` (RPC), brojke u `duell_konst()`; rješenje pitanja nikad ne ide u
  preglednik prije odgovora. Detalji: `A_Doku/AC_Sprint/Done/19_Sprint_Duell.md`.
- Igra (19c): `components/Duell.tsx` u prikazu 👥 Freunde (Ligen.tsx); `useDuellDran` (Spiel.tsx) → broj na Freunde
  (`Navi` prop `marke`); `DUELL_EVENT` nakon svake radnje; ⚔️ u Fahrtenbuchu (`duell_fahrtenbuch`).

## Bahnpunkte i Erfolge (Sprint 20; preuređeno u 37-06, odluke Kresimira 26. 11. 2026)
- **Jedna riječ = jedna stvar:** vozila (zu Fuß … Rakete) samo za odgovore u vožnji; razina igrača = **„Stufe“ + broj**
  (prag n = `stufe_basis · (n − 1)^stufe_exponent`); razine Erfolga = **materijali** Holz · Stein · Kupfer · Bronze · Silber ·
  Gold · Platin · Diamant (`stufe_mat.1…8`).
- **Erfolg = obitelj s TOČNO 8 razina** (37-07, „uniformnost“; `erfolg_familien`: gruppe, metrik, stufen[8], punkte[8], text_eins, ikona);
  **zbirka Andenken** = Erfolg čija je metrika **zbroj svih događaja** stavki (37-07b: prag 1 = svaki put, prag > 1 = jednom; `andenken_anzahl`;
  razine 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000; stavke = retci sa `sammlung = 'andenken'`, 1 prag, bez Bahnpunkte, tajne s `hinweis`). Dosegnute razine `erfolg_stufen_erreicht` (nikad se ne brišu). Sve zajedno za sve lige. Katalog 15 + zbirka:
  `A_Doku/AC_Sprint/Done/37-07_Sprint_Erfolge_Katalog_v2.md` (pragovi iz simulacije prosječnog igrača). Preračun svih: u obrocima (`fortschritt_teil`).
- **Brojke i tekstovi Erfolga žive u bazi** i podešavaju se u adminu („Erfolge“: `admin_erfolge`, `admin_erfolg_setzen`,
  `admin_bp_setzen`; „Alle neu berechnen“ ukinut 29. 11. 2026). `content/erfolge.yaml` je samo početno punjenje
  (`npm run supabase:erfolge` dodaje nove, `-- --ueberschreiben` prepiše). Nazivi Erfolga nisu u datoteci jezika.
  **Po jeziku (44-09, O3):** osnova (de-DE) u `erfolg_familien`, prijevodi u `erfolg_texte` (prazno = osnova); tekst uvijek preko
  `erfolg_text(familie, jezik, polje)` – igrač na svom jeziku sučelja (`ui_sprache_von`), javna stranica na jeziku zahtjeva (`erfolge_oeffentlich(p_sprache)`),
  admin uređuje po izabranom jeziku (`admin_erfolg_setzen` s `sprache`).
- **Guthaben** = zarađeno − zamijenjeno (`bahnpunkte_tausch`); `bahnpunkte_tauschen(art, anzahl)`: 200 = 1 Fahrschein,
  500 = 1 Gruppenfahrschein (`fahrscheine.grund = 'tausch'`, vrijede kao besplatne: rok i zaliha). Greške `bp:xxx` → `erfolge.fehler_xxx`.
- Grupni izazov: +10 odigran, +20 1. mjesto (od 3 gotova), najviše 3 dnevno (izvor `gruppe`).
- **Proslava (37-08): najviše jedna dnevno** – `ProslavaHost` (`components/Proslava.tsx`) pita `erfolge_neu()` (najviša nova razina +
  „weitere“), nakon prikaza `erfolge_gefeiert(bis)`; baza pamti `profiles.erfolge_gesehen` i `profiles.proslava_tag`. Okidači: otvaranje,
  promjena prikaza, povratak u karticu, duel, `ERFOLGE_PRUEFEN` (Tagesbilanz). Usred vožnje ne. Teilen → `/de/erfolge/<id>/`.
- **Javna stranica Erfolga (37-08, Worker):** `/de/erfolge/`, `/de/erfolge/<id>/` iz `erfolge_oeffentlich()` (katalog + udio igrača,
  zbirno, i anon; tajne stavke bez imena) – `worker/src/erfolge.ts`; u sitemapu.
- **„Samo dodaj“ (45-P2, odluka Kresimira 29. 11. 2026):** Erfolgi i Bahnpunkte se upisuju jednom, pri događaju (`fortschritt_fahrt`,
  `fortschritt_duell`, `fortschritt_gruppe_*`, `fs_trg_fenster`, `fs_liga_werte`); osvojeno ostaje, ništa se ne ispravlja unatrag; moderacija i
  preračun vožnje ne pokreću ništa. Noću `fortschritt_nacht` samo za zatvoren dan (Einsamer Wolf, Rarität, Tagesbester, pobjeda u ligi, priznati
  odgovori). Puni izračun `fortschritt_berechnen` zove još samo spajanje gosta s postojećim računom (jednom, Edge `fahrt`) i brisanje testnog dana;
  gumb „Alle neu berechnen“ je ukinut – cijela baza se nikad ne preračunava, promjene pragova vrijede za buduće događaje. **Novi okidač ili funkcija u bazi:
  nikad puni izračun ni čitanje povijesti igrača pri događaju; ništa teško često.** Specifikacija: `A_Doku/AC_Sprint/45_…` („45-P1 … P3“). Igra čita `mein_fortschritt`, `spieler_info`, `liga_monat`, `fahrt_punkte`; značke `abzeichen_setzen`
  (`familie@spiel`, do 3).
- **Ikone (Blender):** izvor `A_Doku/AB_Art/blender/` (`ikone_svg.py` → `render_ikone.py`); u igri `web/public/erfolge/<ikona>.webp`
  (podloga u boji skupine + slika), `erfolge/rand/<1–8>.webp` (rub = razina, slaže se preko), `ikonen/` (stufe, bahnpunkte,
  fahrschein …), `fahrzeuge/`. Prikaz: `components/Erfolge.tsx` (`Abzeichen`, `StufeZeichen`, `StufeMarke`, stranica Erfolge,
  `FahrtPunkte`, `LigaMonatTabelle`). Detalji: `A_Doku/AC_Sprint/Done/37-06_Sprint_Erfolge_Bahnpunkte.md`.

## Statistika i Mediadaten (Sprint 22, odluke Kresimira 23. 11. 2026)
- Za sada **samo admin** (`admin/statistik.js`, kartica „Statistik“); javna stranica tek kad se imamo čime hvaliti.
- **Aktivni igrač** = taj dan vožnja **ili** duel-pitanje; svaki se broji jednom. Samo zbrojevi po danu – nikad pojedinačni
  igrači, bez IP-adresa i kolačića. Regije: Regio lige kao približna slika; mjesto stanovanja se ne pita.
- Baza: snimak `statistik_tag` (noću `statistik_nacht`, 23:35 UTC), `admin_statistik(von, bis, gruppe, spiel)` (danas
  uživo), izvoz CSV i ispis u PDF. Nova mjera = `statistik_tag_werte` + stupac u `statistik.js`.
- Posjete: **Cloudflare Web Analytics** – `NEXT_PUBLIC_CF_ANALYTICS_TOKEN` (igra), `CF_ANALYTICS_TOKEN` (Worker);
  prazno = bez skripte (lokalno); postavlja se kod objave. Detalji: `A_Doku/AC_Sprint/Done/22_Sprint_Statistik_Mediadaten.md`.

## Sponzori na vozilima (Sprint 23, odluke Kresimira 23. 11. 2026)
- Mjesto = vozilo u ligi (8 po ligi); prikaz nakon odgovora, u Tagesbilanzu, legendi i Fahrtenbuchu – logo + ime +
  „Anzeige“, vozilo ostaje neutralno; nikad u tekstu za dijeljenje ni u duelu; razine Bahnpunkte bez sponzora.
- Unos: `content/sponsoren.yaml` + logo u `web/public/sponsoren/` → `npm run supabase:sponsoren` (web/) + deploy.
- **Povijest ostaje:** zakup se nikad ne briše (`storniert` / `archiv_ausblenden`); kod započetog zakupa ne mijenjaju se
  spiel, fahrzeug, von ni logo (baza odbija). Igra bira zakup po datumu vožnje (`lib/sponsoren.ts`, `components/Sponsor.tsx`).
- Prikazi iz vožnji (`statistik_fahrzeug_tag`), klikovi `sponsor_klick` – samo zbrojevi; izvještaj u adminu (Statistik →
  Sponsoren). Detalji: `A_Doku/AC_Sprint/Done/23_Sprint_Sponzori_Vozila.md`.
- **37-09 Partner (odluke 26. 11.):** prodaja **po tjednima (pon–ned) iz admina „Partner“** (`admin/partner.js`, `admin_partner*`);
  logo u **Supabase Storage** (bucket `partner`, upis samo admin, bez prepisivanja; `sponsor_buchungen.logo_url`); prodano vozilo u
  igri = **logo umjesto ikone** (`FahrzeugBild` + `spiel`/`datum`); 8 vozila na početnoj (od 37-11: `Legende gross`, odjeljak `.start-fahrzeuge`, 2 × 4 s nazivom i km).
  Dogovor po zakupu: tjedna cijena, TKP, jamstvo (kombinacija). Brojke: prikaz u vožnji (po odgovoru), prikaz naslovnice
  (`startseite_gesehen`, jednom po igraču/danu/ligi, mobil/desktop, sat → `partner_start`, `statistik_start_tag`), doseg, klikovi;
  bez admina i testnih vožnji; dan −2 i stariji `fest` (ne prepisuje se); zakup kraj + 2 dana → `abschluss` (zaključan izvještaj).
  PDF/CSV: izvještaj za partnera, osnova za račun (račun se izdaje izvan admina), svi zakupi, Mediadaten.
  `content/sponsoren.yaml` samo još za testni zakup.

## Zvuk (Sprint 24, odluke Kresimira 23. 11. 2026)
- Uključen od početka, tih i kratak; 🔊/🔇 u zaglavlju i u Mehr (izbor `wieweit:klang`); bez glazbe, vibracije i klizača.
- Zvukovi = datoteke `web/public/klang/<ime>.mp3` (generirane: `tools/klang_erzeugen.py`; popis u `LIESMICH.md`) –
  bolja datoteka pod istim imenom zamjenjuje zvuk bez promjene koda. Kod: `lib/klang.ts` (`klang`, `fahrzeugKlang`).
- Samo igra i duel (vozilo / Signalstörung, cilj, radar, Erfolg, duel); nikad Reisen, Bahnhöfe, admin, dijeljenje, gumbi.

## Fahrscheine, Gruppenfahrscheine i prozori (Sprint 37-04 / 37-05, odluke Kresimira 24.–26. 11. 2026)
- **Fahrschein** = jedan duel koji igrač pokreće (plaća samo pokretač; primljeni izazov uvijek besplatan); **Gruppenfahrschein** =
  grupni izazov u Freundeslizi, 1 karta za do 5 protivnika, bez povrata, **bez Elo** (`gruppen_duelle`, `gruppen_teilnehmer`,
  `gruppen_antworten`; funkcije `gruppe_*`, `liga_gruppen*`; prikaz `components/Gruppe.tsx`, kartica „Gruppe“ u Freundeslizi).
- Besplatno: početak 5 + 2; osnova +1 za sve službene vožnje dana; **Frühzug / Pendlerzug** (sve vožnje dana započete i završene u
  prozoru) množe osnovu; **Mittagszug / Feierabendzug** (završen duel u prozoru) +1 grupna; zaliha 10 / 5, rok 7 dana.
  Abo 300 + 60 od dana sklapanja pretplate; paket 2000 + 600 bez roka. Proba: 7 dana, pregledi kao Abo, inače Konto.
- **Prava:** `recht('premium')` = pregledi (Abo + proba); `recht('abo')` = samo pravi Abo (granice liga, karte iz Aboa, paket).
- **Sve brojke i vremena** u `fahrschein_einstellungen` – mijenjaju se u adminu (**Einstellungen**, `admin/einstellungen.js`,
  `admin_einstellung_setzen`), nikad u kodu. Pregled karata: admin → Statistik → „Fahrscheine“ (`admin_fahrscheine`).
- **Vremenska zona igrača** (za prozore): Worker `POST /api/zone` uzima `request.cf.timezone` (IP) i upisuje `profiles.zeitzone`
  preko `zeitzone_melden` s tajnom (`WIEWEIT_ZONE_GEHEIM` u Workeru = `server_geheimnisse.zone_worker` u bazi); bez nje Europe/Berlin.
- Sve računa baza (`fahrscheine_auffuellen`, `fahrscheine_stand`, okidači); igra samo prikazuje (`components/Fahrscheine.tsx`).
  Detalji: `A_Doku/AC_Sprint/Done/37-04_Sprint_Fahrscheine.md`, `37-05_Sprint_Gruppenfahrscheine_Zeitfenster.md`.

## Statistika igrača (Sprint 37-10, odluke Kresimira 27. 11. 2026)
- Jedna stranica **Statistik** (`components/Statistik.tsx`, prikaz `statistik`, natrag na Fahrgast); pločice u Fahrgastu otvaraju odjeljak
  (`statistikOeffnen(odjeljak, liga)`). Čipovi „Alle · lige“ (zadano sve lige; karta / „erobert“ tada Bundesliga).
- Sve brojke iz baze: `meine_statistik(p_spiel)`; razine provjerava baza – gost ništa, Konto pregled + Wissen ukratko (ostalo zaključano
  s gumbom „Mit Abo freischalten“ / „7 Tage gratis testen“), Abo i proba (`recht('premium')`) sve. Zaključani dijelovi se ne šalju.
- „Abo se ne reklamira“ = bez iznenadnih skočnih prozora; gumb za Abo na zaključanom sadržaju je u redu (Kresimir 27. 11.).
- Detalji: `A_Doku/AC_Sprint/Done/37-10_Sprint_Statistik_Spieler.md`.

## Naslovnica (Sprint 37-11, odluke Kresimira 27. 11. 2026)
- „Čisto i jednako svugdje“: početna je `seite ohne-karte start-seite` – jedan stupac i na računalu, **bez stalne karte lijevo**
  (karta lijevo ostaje samo tijekom vožnje).
- **37-11b (27. 11.): jedna širina svugdje** – igra i Worker na računalu: zaglavlje i sadržaj u istom stupcu od **980 px** (`.seite.ohne-karte`,
  Worker `.kopf` / `.inhalt`), bez posebnih širina po stranici; isti favicon (SVG logo); **bez „Tag N“ u zaglavlju**; red liga tirkizan i na Workeru.
- **37-11c: zaglavlje, navigacija i čipovi (red liga) imaju JEDAN izvor – `web/app/kopf.css`.** Igra ga uvozi, Worker ga pri deployu kopira u svoj
  `stil.css` (`vorbereiten.mjs` → `daten.kopfCss`). Nikad ne pisati ta pravila u `globals.css` ni u `worker/src/stil.ts`. Širina stupca je
  `--stupac` u `globals.css` (`:root`). HTML zaglavlja u Workeru (`seiten.ts` `rahmen`) mora imati iste klase kao `Kopf` / `Navi` u igri.
- **37-11d:** vozila i na Workeru kao slike iz Blendera, prodano vozilo = logo partnera (`worker/src/klient.ts`, „Deine Fahrt“); stil vozila i
  oznake partnera (`.fz-bild`, `.fz-logo`, `.sponsor`, `.sp-anzeige`) također u `kopf.css`.
- Redoslijed (Sprint 60): kartica „Heute ab X“ → mala karta samo s polazištem → Abfahrt → **vozila 2 × 4**
  (`<Legende … gross />`: ikona 60 px, naziv, „+km“; prodano vozilo `SponsorMarke kurz`) → Duell → sljedeći prozor.
- Ne kopirati izgled Doklea – preuzeto je samo načelo (jedan stupac, vozila kao glavni lik).

## Automatsko osvježavanje na novu verziju (Sprint 40, odluka Kresimira 27. 11. 2026)
- Bez service workera: build upisuje oznaku u kod i u `out/version.json` (`web/next.config.mjs`); `web/lib/version.ts` provjerava pri povratku
  u prvi plan i svakih 15 min, a osvježava tiho pri povratku iz pozadine ili promjeni prikaza – **samo kad ništa nije u tijeku**.
- **Novo stanje koje se ne smije prekinuti** (igra u tijeku, nespremljen unos, plaćanje) dobiva `useVersionSperre(aktiv)` (u komponenti) ili
  `versionSperre(ime, an)` (izvan komponente). Polje s fokusom i vidljiv dijalog (`role="dialog"` / `aria-modal`) blokiraju sami.
- Detalji: `A_Doku/AC_Sprint/Done/40_Sprint_Automatsko_osvjezavanje.md`.

## Pravilo dodirljivosti (Kresimir 27. 11. 2026)
- „Ako je neka pločica klikabilna, mora nešto raditi – ili nije klikabilna. Jednostavno pravilo.“ Element koji izgleda dodirljivo (pokazivač,
  promjena ruba pri prelasku, ›) mora otvoriti popis, skočiti na odjeljak ili otvoriti stranicu; čisti prikaz nema efekt dodira.
  Primjer: Statistik → Antworten (`KachelKlick` u `components/Statistik.tsx`: s `onClick` gumb, bez njega samo prikaz; ⓘ izvan gumba).

