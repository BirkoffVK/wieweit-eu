# 37-08 — Sprint: proslava Erfolga (najviše jedna dnevno) i javna stranica Erfolga

> **Stanje:** izvedeno 26. 11. 2026 (Claude), **SQL izvršen**; test proslave i 3D ikona vozila otvoren (odj. 4 i 6); javna stranica
> radi tek s Workerom (lokalno `npm run dev` u `worker/` ili nakon deploya kod objave).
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
- **Baza:** `supabase/migrations/Done/20261127140000_sprint37_08_proslava_erfolge_seite.sql` – stupci `profiles.erfolge_gesehen`,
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

## 7. Dopuna 27. 11. 2026 – testni gumb za proslavu (zahtjev Kresimira: „proslavu treba uključiti prisilno“)
- Fahrgast → „Test (Prototyp)“ (samo `TESTMODUS` i Supabase način): gumb **„Feier testen (höchster Erfolg)“** – pokreće proslavu s
  **najvišom dosegnutom razinom** igrača (iz `mein_fortschritt`; bez dosegnute razine prvi Erfolg na Holz), „+ N weitere“ = broj Erfolga s
  barem jednom razinom. **Baza se ne mijenja** (bez `erfolge_gefeiert`), oznaka „danas slavljeno“ ostaje kakva jest – prava proslava radi i dalje.
- Kod: `components/Proslava.tsx` (`PROSLAVA_TEST`, `testDaten`), `components/Ansichten.tsx` (gumb u `MehrTeil`), tekst `test.proslava`.
  Stare datoteke: `B_App/_tmp/start_legende_vor_2026-11-27/`. `tsc`, `texte:pruefen` ✓. Prije objave nestaje s `TESTMODUS`.
- **Test:** Fahrgast → dolje „Feier testen“ → prozor (konfeti, fanfara ako zvuk nije 🔇, značka, „Kilometer · Gold“ …, tekst cilja,
  „+ N weitere“ → Erfolge); Teilen; Weiter / Esc / dodir izvan zatvara; svijetla i tamna tema, mobitel.
- **Test Kresimira 27. 11. (08:26):** prozor radi („Rarität · Diamant“, „+ 10 weitere“); **„+ N weitere“ nije radio** – vodio je na Fahrgast i
  skrolao do kartice (iz Fahrgasta se ništa nije vidjelo). **Ispravak:** otvara se stranica **Erfolge** (`ANSICHT_EVENT` „erfolge“). `tsc` ✓.
  **Test:** „Feier testen“ → „+ N weitere“ → stranica Erfolge (svi Erfolgi s razinama); „‹“ natrag na Fahrgast.

## 8. 37-08b – drugi dijalog s popisom novih Erfolga (odluka Kresimira 27. 11. 2026, 08:31)
> „treba otvoriti drugi dialog gdje će svi erfolge biti izlistani. ta proslava mora biti nešto posebno, ne redovna stranica koja se uvijek može otvoriti“
- „+ N weitere“ više **ne vodi na stranicu Erfolge** – otvara **drugi dijalog** u proslavi: „N neue Erfolge“, po retku značka (48 px),
  „Name · Razina“ (stavka zbirke: ime + „Neues Andenken“) i tekst cilja; popis se pomiče (najviše ~55 % visine); **Zurück** natrag na
  proslavu, **Weiter** / Esc / dodir izvan zatvara sve.
- **Baza:** `20261127160000_sprint37_08b_proslava_liste.sql` – `erfolge_neu()` vraća i `liste` (po Erfolgu najviša nova razina, istim
  redom kao glavna, najviše 40); **`anzahl` = broj novih Erfolga** (prije broj razina – nakon preračuna 8 razina istog Erfolga brojalo se 8 puta).
  Lokalno (Postgres 16, sve migracije redom) provjereno: popis i redoslijed, nakon `erfolge_gefeiert` prazno, nova razina isti dan → `feiern` false, anon odbijen.
- **Igra:** `components/Proslava.tsx` (drugi dijalog, testni gumb puni isti popis), `lib/server.ts` (`ErfolgNeuZeile`, `liste`),
  `globals.css` (`.proslava-liste`, `.pl-zeilen`), tekst `proslava.liste_titel`. Stare datoteke: `B_App/_tmp/start_legende_vor_2026-11-27/`.
  `tsc`, `texte:pruefen` ✓.
- **Za Kresimira:** 1. SQL Editor: `20261127160000_sprint37_08b_proslava_liste.sql` → Run (za pravu proslavu; testni gumb radi i bez toga).
  2. Test: „Feier testen“ → „+ N weitere“ → dijalog s popisom (značke, razine, tekstovi; pomicanje kod dugog popisa) → Zurück → Weiter;
  mobitel, svijetla i tamna tema.

