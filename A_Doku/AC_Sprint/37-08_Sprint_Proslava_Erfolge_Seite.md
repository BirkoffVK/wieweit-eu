# 37-08 — Sprint: proslava Erfolga (najviše jedna dnevno) i javna stranica Erfolga

> **Stanje:** izvedeno 26. 11. 2026 (Claude), čeka SQL, deploy Workera (kod objave) i test Kresimira (odj. 5).
> Prethodi: 37-07 / 37-07b (`37-07_Sprint_Erfolge_Katalog_v2.md`). Kresimir 26. 11., 19:01: „idemo dalje“.

## 1. Odluke Kresimira 26. 11. 2026
- „Proslava mi se sviđa. Treba biti tako da igrač ima 1 ili nijednu proslavu po danu, ne pretjerivati“; „proslava 1 na dan ok + više“.
- „Ovo s javnom stranicom za Erfolge je super za objavu, bez DSGVO.“

## 2. Proslava
- **Najviše jedna dnevno.** Prikazuje se **najviša nova razina** (Erfolg prije stavke zbirke, viša razina, više Bahnpunkte, novija);
  ostale nove kao „+ N weitere“ (vodi na Erfolge u Fahrgastu).
- Prozor: „Neuer Erfolg“ / „Neues Andenken“, velika značka (rub razine + ikona, mali skok), „Kilometer · Gold“, tekst cilja,
  malo konfeta (bez animacije kad sustav traži manje pokreta), fanfara (`erfolg.mp3`, poštuje 🔇), **Teilen** i **Weiter** (Esc, dodir izvan).
- **Teilen** dijeli tekst „„Kilometer · Gold“ in Wie weit? geschafft 🏅“ i adresu javne stranice tog Erfolga (`/de/erfolge/<id>/`;
  stavka zbirke → stranica zbirke). Bez imena i podataka igrača.
- **Kada:** nakon vožnje (Tagesbilanz, poslije gonga cilja), pri otvaranju igre, promjeni prikaza, povratku u karticu preglednika i nakon
  duela – tako se slave i razine iz duela, grupnog izazova i noćnog preračuna. Usred vožnje (pitanja) se ne prikazuje – čeka kraj.
- **Baza pamti:** `profiles.erfolge_gesehen` (do kada su nove razine viđene) i `profiles.proslava_tag` (dan zadnje proslave).
  Razine dobivene nakon današnje proslave čekaju sutra (tada najviša + „weitere“). Postojeće razine se ne slave naknadno.
- Fanfara iz Tagesbilanza (Sprint 24) prebačena u proslavu – nema dvostrukog zvuka.

## 3. Javna stranica Erfolga (Worker)
- **`/de/erfolge/`** – svi Erfolgi po skupinama (Fahren, Wissen, Karte, Duell, Gemeinsam, Züge, Sammlung): značka, ime, raspon
  „5 offizielle Fahrten. … 1.000 offizielle Fahrten.“; gumb „Jetzt spielen“.
- **`/de/erfolge/<id>/`** – jedan Erfolg: velika značka, tablica 8 razina (materijal, cilj, Bahnpunkte, **% igrača**), napomena tko je
  „igrač“; kod zbirke Andenken i popis „Was zählt“ (tajne „???“ s nagovještajem, % igrača koji su ga našli); „Jetzt spielen“, „Alle Erfolge“.
- **Bez podataka o igraču:** samo katalog i zbirni udjeli (`erfolge_oeffentlich`, smije i anon). Slika za pregled (og:image) = ikona Erfolga.
- U sitemapu (`/de/erfolge/` + svaki Erfolg); cache 1 h. Adresa pod `/de/` kao Reisen i Bahnhöfe (prijedlog Claude – `/erfolge/` je mapa slika igre).

## 4. Izvedba (Claude, 26. 11. 2026)
- **Baza:** `supabase/migrations/20261127140000_sprint37_08_proslava_erfolge_seite.sql` – stupci `profiles.erfolge_gesehen`,
  `profiles.proslava_tag` (postojeći igrači: „viđeno do sada“), `erfolge_neu()`, `erfolge_gefeiert(p_bis)`, `erfolge_oeffentlich()`.
  Lokalno dvaput izvedeno; provjereno: nova razina → `feiern`, nakon `erfolge_gefeiert` ništa do sutra, anon smije samo javnu funkciju.
- **Igra:** `components/Proslava.tsx` (novo, `ProslavaHost` u `Spiel.tsx`), `lib/server.ts` (`erfolgeNeu` – bez stvaranja gosta,
  `erfolgeGefeiert`, `ERFOLGE_PRUEFEN`), `Erfolge.tsx` (Tagesbilanz javlja proslavi umjesto fanfare; `fuell` izvezen), `globals.css`.
- **Worker:** `worker/src/erfolge.ts` (novo), `index.ts` (rute, sitemap), `seiten.ts` (sitemap), `stil.ts` (značka, tablica).
  Stare datoteke: `B_App/_tmp/worker_vor_37_08/`.
- **Tekstovi:** `proslava.*` (8), `eseite.*` (14). `tsc` (web, worker), `texte:pruefen` „Sve u redu“, `texte:admin`; stranice Workera
  složene probno iz lokalnih podataka. Igra nije pokretana.

**Za Kresimira:**
1. SQL Editor: `20261127140000_sprint37_08_proslava_erfolge_seite.sql` → Run.
2. Test proslave (Ctrl+F5): odvozi vožnju koja donosi novu razinu → poslije gonga prozor s najvišom razinom (+ N weitere); Teilen kopira /
   dijeli tekst i adresu; Weiter zatvara. Ista ili druga nova razina isti dan → bez prozora. (Za ponovni test: u SQL Editoru
   `update profiles set proslava_tag = null, erfolge_gesehen = now() - interval '1 day' where id = '<tvoj id>';` i u pregledniku
   obrisati `wieweit:proslava:tag`.)
3. Duel koji donese razinu → proslava pri povratku na neki prikaz (ako danas još nije bilo proslave).
4. Javna stranica: radi tek s Workerom (`npm run dev` u `worker/` – localhost:8787/de/erfolge/, ili nakon deploya kod objave).

## 5. Slijedi / otvoreno
- Poveznica „Alle Erfolge“ iz igre (Fahrgast → Erfolge) na javnu stranicu – kad Worker bude online.
- Veća slika za pregled (1200 × 630) po Erfolgu – kasnije, ako dijeljenje zaživi.

## 6. Dopuna 26. 11. 2026 (19:20): vozila u odgovorima kao 3D ikone
- Iz vizualnog identiteta (odluke Kresimira 26. 11.: „cijeli vizualni identitet u Blender 3D stilu“; ikone vozila odobrene „odgovaraju mi
  ikone, idemo“): emoji vozila zamijenjen ikonom `web/public/fahrzeuge/<id>.webp` – nova komponenta `components/FahrzeugBild.tsx`
  (nepoznato vozilo / slika se ne učita → emoji kao prije; naziv vozila kao alt i tooltip).
- Mjesta: odgovor tijekom vožnje i nakon pitanja (`Partie.tsx`), popis svih odgovora i filtar vozila (`Antworten.tsx`), Tagesbilanz
  (redci vožnje), legenda i Wegweiser (`spiel/Teile.tsx`), Fahrtenbuch, odgovori članova u Freundeslizi (`LigaExtras.tsx`).
- Ostaje emoji: tekst za dijeljenje („🚗🚆✈️…“), oznaka vozila na karti, testni redak. Stare datoteke: `B_App/_tmp/vor_fahrzeugbild/`.
- `tsc` ✓. **Test:** vožnja (ikona uz odgovor), legenda na početku, „Alle Antworten“, Tagesbilanz, Fahrtenbuch, Freunde → Antworten;
  svijetla i tamna tema, mobitel (ikone ne smiju razvući redak).
- **Dopuna 19:25 (Kresimir: „ikone su premale na web i na mob“):** veće ikone – Fahrtenbuch / Tagesbilanz 40 px (stupac 44 px), odgovor
  tijekom vožnje 44 px, legenda 44 px, „Alle Antworten“ 30 px, Freunde → Antworten 34 px, Wegweiser 22 px.
- **Odluka Kresimira 26. 11. 2026 (19:25): „vozila bih prodavao po tjednima. Kada je prodano, umjesto naše ikone bit će logo partnera
  za period.“** – `FahrzeugBild` uz `spiel` + `datum` sam traži zakup (postojeći `sponsoren`, razdoblje von–bis); prodano vozilo → logo
  partnera u istom krugu (bijela podloga); u retku ostaju ime partnera i „Anzeige“ (drugi logotip skriven). Vrijedi u vožnji, Tagesbilanzu,
  legendi, Fahrtenbuchu i Freunde → Antworten. „Alle Antworten“ i Wegweiser zasad s našim ikonama.
  **Test:** testni zakup (Musterfirma, `npm run supabase:sponsoren`) – na dan zakupa u tim prikazima logo umjesto ikone; dan bez zakupa – ikona.
