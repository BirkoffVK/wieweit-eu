# 16 — Sprint Bahnhöfe: stranice kolodvora (dovršetak)

> **Stanje:** NACRT (Claude, 21. 11. 2026, napisan s mobitela – PC nije bio spojen). Prebaciti u
> `A_Doku/AC_Sprint/16_Sprint_Bahnhoefe.md`. **Odluke O1–O6 i O8 donesene 21. 11. 2026**, O7 kasnije.
> **Redoslijed (odluka Kresimira 21. 11. 2026):** Bahnhöfe → Reisen (dnevne stranice) → Duell → Freundesligen dovršiti →
> tek onda pretplata i opseg besplatnog/plaćenog. Dnevna stranica gradi se od stranica kolodvora, zato Bahnhöfe prvi.

## 0. Prije početka (obavezno)
1. `B_App/CLAUDE.md`, `A_Doku/AC_Sprint/05_Sprint_Stanice_Stranice_Statistike.md` (odluke i stanje 05a–05e),
   `B_App/worker/README.md`, `B_App/supabase/README.md`, `A_Doku/AC_Sprint/14_UX_pregled.md`.
2. Pročitati stvarni kod: `worker/` (slaganje HTML-a za `/de/bahnhof/…`), migracija `20261119140000_sprint05b_bahnhof.sql`
   (`bahnhof_seite`, `bahnhof_liste`), `content/routen/orte*.yaml`, `orte_regio.yaml`, `netz_de-regio-*.yaml`,
   `texte_de.yaml`, `web/components/Fahrgast.tsx` (Bahnhofsseite).
3. Upisati u odjeljak 3 izmjereno polazno stanje (snimke 360/380/1280 px, svijetla/tamna tema).

**Pravila rada (kao Sprint 15):** komunikacija na hrvatskom, tekstovi na stranicama njemački („du“); git, deploy, SQL Editor
i `npm install` samo Kresimir; build i preglednik samo uz izričitu dozvolu (na početku pitati – za izgled stranica je
potrebno; Worker lokalno `wrangler dev` + lažni Supabase u Claudeovu okruženju); ništa se ne briše (staro u `_tmp`);
tajne nikad u chat; odluke s Kresimirom („odluka Kresimira, datum“), **prijedlog Claude** nije odluka; na kraju „Što je
ugrađeno“ + testna lista, README tablica, po potrebi `B_App/CLAUDE.md`.

## 1. Što već postoji (Sprint 05, 19. 11. 2026)
- 05a: tekst i pozdrav za svih 81 stanica (**30 novih odobreno 22. 11. 2026**, s ispravcima iz `16a_Pregled_30_tekstova_kolodvora.md`); `wikipedia:` u `orte.yaml` gdje se
  naslov razlikuje (Lindau, Oldenburg).
- 05b: `bahnhof_seite(id)` – dani u trokutu, start/cilj/durchfahren/Endstation (ispod 5 „<5“), broj Heimatbahnhof
  fahrgasta, lokalna pitanja koja su se već pojavila; `bahnhof_liste()`. **Migracija 05b pokrenuta** (Kresimir, 22. 11. 2026).
- 05c: Worker `/de/bahnhof/` (81 po saveznim zemljama, 🎫 današnje) i `/de/bahnhof/{slug}/` (pozdrav, tekst, karta mreže sa
  susjedima, Steckbrief, „Heute im Spiel – Jetzt spielen“, statistika s napomenom „keine Fahrgastzahlen der Bahn“, dani,
  lokalna pitanja), kanonski slug (`Frankfurt_Oder` → `frankfurt-oder`), 404 za nepoznato, sitemap samo stanice koje su
  bile u trokutu, poveznice sa stranica dana i `/de/reisen/`.
- 05d: Fahrgast → „Bahnhofsseite“ uz Heimatbahnhof. 05f (slike, zanimljivosti) odgođeno.
- UX pregled 20. 11.: Bahnhof stranice **nisu gotove** i nisu pregledane (odluka Kresimira 20. 11. 2026).

## 2. Odluke
- **O1 Izgled – odluka Kresimira 21. 11. 2026: kao igra.** Isto zaglavlje s markom i navigacijom Heute · Freunde · Reisen ·
  Karte · Mehr (vodi u igru `/?ansicht=…`), Poppins, boje, svijetla/tamna tema iz `wieweit:theme`, isto podnožje.
  *Prijedlog Claude (tehnika):* jedna zajednička CSS datoteka za Worker stranice s varijablama iz `globals.css`
  (bez Next.js-a, bez JS-a osim teme), mobitel prvo.
- **O2 Jedna stranica po mjestu – odluka Kresimira 21. 11. 2026:** `/de/bahnhof/{slug}/` za **sve igre** (Bundesliga i
  Regio-lige); statistika i „Heute im Spiel“ po ligi. **Veliki kolodvori iz Bundeslige moraju biti i na Regio kartama.**
  *Napomena Claude:* po brojkama iz 20. 11. (81 + 171 nova = 252 = Nord 49 + Ost 55 + West 51 + Südwest 49 + Bayern 48)
  izgleda da su kolodvori Bundeslige već u Regio mrežama svoje regije – **provjeriti na disku** (`netz_de-regio-*.yaml`,
  karte `karte_de-regio-*.json`) i dopuniti ako nedostaje. Otvoreno: tekstovi za 171 novo mjesto (Claude piše, Kresimir
  odobrava) – u ovom sprintu ili u fazama po regiji.
- **O3 Slike – odluka Kresimira 21. 11. 2026: prihvaćeno.** Jedna slika po mjestu s Wikimedia Commons (slobodna licenca),
  skripta u `tools/` predlaže, Kresimir potvrđuje u YAML-u (`content/routen/bahnhof_medien.yaml`: datoteka, autor, licenca,
  poveznica); umanjena slika se sprema kod nas (ne hotlink), atribucija ispod slike. Bez slika ljudi.
- **O4 Zanimljivosti i brojke – odluka Kresimira 21. 11. 2026: prihvaćeno.** Nekoliko činjenica iz Wikidate (npr. broj
  stanovnika, nadmorska visina, godina prvog spomena), **uvijek s izvorom i datumom**, generira skripta, Kresimir odobrava;
  poveznica na Wikipediju.
- **O5 Lokalna pitanja – odluka Kresimira 21. 11. 2026:** javno **3 najčešća odgovora, isto kao u Bundesligi** (dnevne
  stranice), tek kad je dan zatvoren.
- **O6 Poveznice i brojanje – odluke Kresimira 21. 11. 2026 (22:38 i 22:49):**
  - **Popis dana na stranici kolodvora („Im Tagesdreieck“) samo za kolodvore trokuta** – usputni kolodvori se u taj
    pregled ne spremaju. Svaki dan poveznica na dnevnu stranicu `/de/reisen/JJJJ-MM-TT` (vidi 4C).
  - **Brojanje ostaje** (05b: start, cilj, durchfahren, Endstation po kolodvoru), ali **samo za kolodvore kroz koje se
    stvarno vozilo** (kolodvor bez ijedne vožnje nema brojke, nego tekst „noch nicht befahren“).
  - **Poveznice na stranice tih kolodvora smiju** – i na kolodvore kroz koje se vozilo (ne samo trokut): npr. u Tagesbilanzu
    usputni kolodvori i Endstation vode na svoje stranice.
  - *Tumačenje Claude (potvrditi):* „samo kolodvori koji su bili voženi“ = kolodvor kroz koji je prošla barem jedna vožnja.
  - Izbor trokuta na Heute: gumb **bira** stanicu, zato poveznica nije cijeli gumb – mala ikona ⓘ uz ime ili poveznica u
    retku „Von → Nach“ ispod izbora (*prijedlog Claude*, odabrati pri izvedbi sa snimkama).
  - **Usred vožnje bez poveznice** (ne prekidati pitanje i sat); otvara se u istoj kartici, stanje dana je spremljeno.
- **O7 Partnerske poveznice i sponzor – odluka Kresimira 21. 11. 2026: vidjet ćemo kasnije.** U ovom sprintu ništa.
- **O8 Indeksiranje – odluka Kresimira 21. 11. 2026: da.** U Google tek kad je stanica bila u trokutu i ima tekst; do
  objave sve `noindex` (`INDEXIEREN`, Sprint 08).

## 3. Polazno stanje (izmjeriti na početku)
- Snimke `/de/bahnhof/` i 3 stanice (u današnjem trokutu, bila u trokutu, nikad) na 360, 380, 1280 px, obje teme.
- Popis: što od 05c stvarno radi s pravim podacima (nakon migracije 05b), što izgleda drukčije od igre.
- Jesu li svi kolodvori Bundeslige u Regio mrežama i kartama svoje regije (O2).

## 4. Zadaci
- **A. Preduvjeti:** migracija 05b ✅ (22. 11. 2026); 30 tekstova odobreno ✅ (22. 11. 2026, `16a_…`); Claude provjerio `bahnhof_seite` na lokalnom Postgresu s testnim podacima (Regio stanice, `spiel`) ✅ 22. 11. 2026.
- **B. Izgled (O1):** zajednički predložak Worker stranica (zaglavlje, navigacija, tema, podnožje) – isti se koristi i za
  Reisen; mobitel prvo; dodirne površine ≥ 44 px; kontrast kao u igri.
- **C. Stranica kolodvora:** redoslijed blokova (prijedlog Claude): pozdrav + ime → „Heute im Spiel – Jetzt spielen“ (ako je
  u današnjem trokutu, po ligi) → tekst → slika (O3) → Steckbrief (zemlja/kanton, regija, u kojim ligama je kolodvor,
  polje km², susjedi s km, Wikipedia, činjenice O4) → karta mreže → statistika iz igre (s napomenom, po ligi: start,
  cilj, durchfahren, Endstation – samo ako je kolodvor bio vožen, inače „noch nicht befahren“) → **„Im Tagesdreieck“:
  popis dana kad je kolodvor bio u trokutu, svaki dan poveznica na dnevnu stranicu `/de/reisen/JJJJ-MM-TT`** (po ligi;
  uz dan koliko ih je tu krenulo / tu stiglo, ispod 5 „<5“) → lokalna pitanja s 3 najčešća odgovora (O5) → poveznice na
  susjedne kolodvore.
- **D. Popis `/de/bahnhof/`:** po saveznim zemljama, 🎫 današnje, filtar po ligi (Bundesliga / Regio …); pretraga po imenu
  (bez JS-a: sidra po slovima ili jednostavan `<details>`).
- **E. Regio kolodvori (O2):** podaci iz `orte_regio.yaml`, statistika po `spiel`; provjera/dopuna velikih kolodvora
  Bundeslige u Regio mrežama i kartama; tekstovi (faza po dogovoru).
- **F. Slike i zanimljivosti (O3, O4):** skripta u `tools/` (stdlib, User-Agent kao ostale), YAML za odobrenje, prikaz s
  atribucijom; `npm run pruefen` provjerava da svaka slika ima licencu i autora.
- **G. Poveznice iz igre (O6):** izbor na Heute (ⓘ / redak Von → Nach), Tagesbilanz (polazište, cilj, usputni kolodvori,
  Endstation), Fahrtenbuch; ne usred vožnje; `web/components/spiel/` i `Fahrtenbuch.tsx` (pazi Sprint 12: podaci lige
  pri iscrtavanju).
- **H. SEO:** title/description/canonical, OpenGraph (slika iz O3), schema.org JSON-LD (Place / TrainStation – odlučiti),
  hreflang de-DE/de-AT/de-CH, sitemap, `noindex` prema O8.
- **I. Cache i trošak:** Worker cache 1 h; provjeriti broj upita po stranici (252 stranice × posjeti) – po potrebi noćna
  tablica statistike umjesto živog računanja.

## 5. Nije u sprintu
Dnevne stranice Reisen (sljedeći sprint – koristi predložak iz B; poveznice iz 4C vode na njih), Duell, pretplata/model,
partnerske poveznice i sponzor (O7), pravni tekstovi (Sprint 07), objava Workera i domene (Sprint 08), AT/CH mreže.

## 6. Što se ne smije pokvariti
Igra i `?ansicht=…` poveznice natrag u igru; izbor stanica na Heute (gumb bira, ne vodi van); kanonski slugovi i 404;
pragovi „<5“ (nikad pojedinačni igrač); popisi odgovora ne smiju u javnost osim 3 najčešća; `web/lib/*` koje
`supabase:sync` kopira na server.

## 7. Što je ugrađeno (Claude, 22. 11. 2026 – provjereno samo `tsc`, bez builda i snimki, po dogovoru)
Kopije svih izmijenjenih datoteka prije sprinta: `B_App/web/_tmp/sprint16-vorher-2026-11-22/`.

- **Migracija** `supabase/migrations/Done/20261122100000_sprint16_bahnhof.sql`: `reisen_konst.top` 5 → 3 (O5, vrijedi i za
  dnevne stranice); `bahnhof_seite` vraća `befahren` (O6: je li ijedna službena vožnja krenula, stigla, prošla ili stala
  ovdje) i uz svaki dan trokuta `start` / `ziel` (ispod 5 „<5“). Provjereno na lokalnom Postgresu 16 sa svim migracijama
  02–16 i testnim podacima (Bundesliga + Regio Nord, prolaz kroz kolodvor, nevožen kolodvor).
- **Worker** (`worker/`):
  - `scripts/vorbereiten.mjs`: 252 mjesta svih 6 liga (pozicija na karti svake lige, polje, susjedi), karte po ligi,
    odobreni mediji iz `bahnhof_medien.yaml`.
  - `src/bahnhof.ts` (novo napisan): jedna stranica po mjestu s podacima po ligi; „Heute im Spiel“ po ligi s poveznicom na
    igru te lige; slika s autorom/licencom; Steckbrief (Bundesland, regija, lige, polje po ligi, činjenice s izvorom i
    datumom, susjedi, Wikipedia); karta po ligi; statistika samo ako je vožen, inače „Noch nicht befahren“; dani u trokutu
    s polascima/dolascima (Bundesliga → `/de/reisen/<datum>/`, Regio dani bez poveznice – „Die Tagesseiten der Regio-Ligen
    folgen.“, Sprint 17); pitanja s 3 odgovora; JSON-LD `Place` (geo, adresa, Wikipedia, slika).
  - Popis `/de/bahnhof/`: pilule za ligu (`?liga=…`, noindex), oznake liga (B/N/O/W/S/By), 🎫 danas, `<details>` A–Z,
    grupe po saveznim zemljama.
  - `src/seiten.ts`: zajednički okvir **kao igra** (marka, Heute · Freunde · Reisen · Karte · Mehr, ?, 👤, gumb za temu
    🌙/☀️ koji koristi isti `wieweit:theme`, podnožje dabrory.games + izvori + „Fotos: Wikimedia Commons“), og:image,
    hreflang de-DE/de-AT/de-CH/x-default, JSON-LD; dnevne stranice prikazuju 3 odgovora.
  - `src/index.ts`: RPC po ligi mjesta (najviše 2), popisi svih 6 liga, `?liga` u ključu cachea, karte
    `/de/reisen/karte-de-regio-<ime>.svg`, sitemap s Regio mjestima. `src/stil.ts`: nove klase, 44 px na dodir.
- **Slike i činjenice (O3/O4):** `tools/bahnhof_medien.py` (stdlib) – Wikipedia → Wikidata (P18 slika, P1082+P585
  stanovnici, P2044 visina) → Commons (autor, licenca, umanjena slika 960 px u `web/public/bahnhof/<id>.jpg`, samo JPEG) →
  `content/routen/bahnhof_medien.yaml` sa `freigabe: false` (postoji li datoteka: `.neu.yaml`). `npm run pruefen` javlja
  grešku za odobrenu sliku bez autora/licence/datoteke ili činjenicu bez izvora/datuma.
- **Tekstovi (E):** 171 tekst za Regio mjesta upisan u `texte_de.yaml` (Entwurf Claude) – pregled
  `16b_Pregled_171_tekst_Regio.md` (20 tvrdnji provjereno na webu, 8 ispravljeno); **odobrio Kresimir 22. 11. 2026**. Sada sva 252 mjesta imaju tekst.
- **Poveznice iz igre (O6):** `web/components/BahnhofLink.tsx`; redak Von → Nach ispod izbora trokuta (*izbor Claude
  između ⓘ i retka – potvrditi*; gumbi i dalje samo biraju), Tagesbilanz (Von → Nach, „bis Endstation“, Tagesdreieck,
  „über“, „Durchfahren“, Abfahrt u Fahrtenbuchu), Fahrtenbuch (Von → Nach dana, Abfahrt, Endstation). Usred vožnje ništa.
- **Nije provjereno u pregledniku** (dogovor: samo tsc) – izgled stranica, širine 360/380/1280 i teme provjerava Kresimir.
- *Tumačenje Claude (potvrditi):* „befahren“ = barem jedna službena vožnja kroz kolodvor; stanovnici/visina kao jedine
  automatske činjenice (ostalo ručno u YAML-u).

## 8. Testna lista za Kresimira – ✅ testirano 22. 11. 2026 (Kresimir: „sve je ok“)
1. ✅ **SQL Editor (Kresimir 22. 11. 2026):** `20261122100000_sprint16_bahnhof.sql` (cijela datoteka → Run). Provjera:
   `select public.reisen_konst() ->> 'top';` → `3`; `select public.bahnhof_seite('hamburg') ->> 'befahren';` → `true`/`false`.
2. ~~**Tekstovi:** pročitati `16b_…`, javiti ispravke.~~ ✅ odobreno 22. 11. 2026.
3. ✅ **Mediji (22. 11. 2026):** skripta pokrenuta, 252/252 slike, Cham/Heide/Hof/Norden ispravljeni (`wikipedia:` u
   `orte_regio.yaml`), sve odobreno (`freigabe: true`), `npm run pruefen` 0 grešaka. Postupak za ubuduće: iz `B_App`: `python tools/bahnhof_medien.py` (internet, nekoliko minuta) → pregledati
   `content/routen/bahnhof_medien.yaml` i slike u `web/public/bahnhof/`; prikladne staviti na `freigabe: true`
   (slika bez ljudi u prvom planu, autor i licenca popunjeni); zatim `npm run pruefen` u `web/` → 0 grešaka.
4. `npm run build` u `web/`, `npm run dev` u `worker/` → http://localhost:8787.
5. `/de/bahnhof/` na mobitelu i računalu: izgleda kao igra (zaglavlje, navigacija Heute/Freunde/Reisen/Karte/Mehr vodi u
   igru, tema ista i gumb 🌙/☀️ radi, podnožje); pilule lige filtriraju; A–Z se otvara.
6. Stanice: u današnjem trokutu (🎫, „Heute im Spiel“ vodi u igru te lige) / bila u trokutu (dani s polascima/dolascima,
   Bundesliga dan vodi na `/de/reisen/<datum>/`) / samo vožena kroz (brojke, bez dana) / nikad („Noch nicht befahren“).
7. Regio mjesto (npr. `/de/bahnhof/uelzen/`) i mjesto u dvije lige (`/de/bahnhof/hamburg/`): jedna stranica, podaci i
   karta po ligi; Hamburg na karti Regio Nord.
8. Slika s autorom i licencom (nakon koraka 3), činjenice s izvorom i datumom; pitanja s 3 odgovora (i na dnevnoj stranici).
9. Iz igre (kroz Worker, ne `npm run mobil`): redak Von → Nach vodi na stranice kolodvora, gumbi i dalje biraju; tijekom
   vožnje nema poveznica; Tagesbilanz i Fahrtenbuch poveznice rade; povratak u igru – stanje dana ostalo.
10. Nepostojeći kolodvor `/de/bahnhof/xyz/` → 404; `/de/bahnhof/?liga=nesto` → cijeli popis.
11. Deploy (kad je sve OK): migracija (1), Worker i igra (tekstovi su odobreni).
