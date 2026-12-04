# 60 — Sprint: Vožnja dana „Vozi od“ (jedna trasa, 8 pitanja, bez regio, bez lokalnog pitanja)

> **Stanje:** dogovor 4. 12. 2026 (Kresimir, razgovor u vlaku); **plan 60-01 napisan 4. 12. – čeka Kresimirovu potvrdu** (odj. 3). Sprint 59 gotov.
> Veza: `59_Sprint_Katalog_u_bazi.md` › 3b (cijeli dogovor), `61_Sprint_Paketi_pitanja_i_trase.md` (generator dana, paketi pitanja, testni podaci).

## 1. Dogovor

- **Jedna vožnja dnevno, uvijek jedan smjer**, ista za sve igrače. Tagesdreieck (3 kolodvora, izbor polazišta i odredišta) otpada.
- **Na početku igrač vidi samo „Vozi od: X“**; **do kud je vožnja išla saznaje tek na kraju** – razlog za gledanje karte.
- **Nema Rückfahrta** (već isključen postavkom `rueckfahrt: false` u `content/regeln.yaml`; kod je ostao).
- **Vozila ostaju na glavnom ekranu** – pozicije za kasniju prodaju (ne skrivati u ⓘ).
- **8 pitanja dnevno, sva iz Kataloga**, jednaka po vrsti; **lokalno pitanje (pitanja s rute) se ukida**.
- **Regio lige i regio karte se ukidaju.**
- **Stari podaci iz baze se brišu** – točan popis tablica na potvrdu prije brisanja (60-09).

## 2. Popis – što ovisi o čemu (60-01, pretraga koda 4. 12.)

| Tema | Gdje (glavna mjesta) |
| --- | --- |
| **Tagesdreieck / izbor kolodvora** | početni ekran `web/components/spiel/Partie.tsx`, `spiel/Teile.tsx` (kartica „Woher fährst du? / Wohin?“), `Karte.tsx` (trokut, Von/Nach oznake, `k-wegweiser` = km do cilja), `lib/dreieck.ts`, `scripts/plan.mjs` + `dreieck.mjs` (plan format 2: A, B, C), `build-data.mjs`, server `fahrt` (provjera izbora), Worker `seiten.ts` / `bahnhof.ts` (stranice dana i kolodvora), `Tagesbilanz.tsx` („Sylt → Aachen“), `globals.css` (`.fahrkarte.dreieck-wahl`), tekstovi `fk.*` / `start.*` u `de-DE.json` |
| **Otkrivanje cilja** | sve što danas unaprijed pokazuje Nach: oznaka cilja i trasa na karti, `k-wegweiser`, natpis gumba „X km“, `Tagesbilanz`/`Fahrtenbuch` (to ostaje – kraj vožnje) |
| **Lokalno pitanje** | `lib/fahrt.ts` (16), `build-data.mjs` (`je_ort`, 16), `plan.mjs` (14), `spiel/allgemein.ts`, server `fahrt`, `supabase-tage.mjs`, `testdaten.mjs`, `content/routenfragen/` |
| **Regio lige i karte** | `content/spiele.yaml` (5 regio igara + `regio_regeln`), `content/katalog-regio/`, `content/plan/de-regio-*`, `web/data/karte_de-regio-*`, `scripts/plan-regio.mjs`, `spiel.mjs`, `spiele.mjs`, `katalog.mjs` (regio grana), `lib/liga.ts`, `Spiel.tsx`, `LigaWahl.tsx`, `Abo.tsx` (Regio u pretplati), `Fahrgast.tsx`, `Statistik.tsx`, `Tagesbilanz.tsx` (čipovi „Regio danas“), `Ligen.tsx`, `app/de/regio/[regio]/page.tsx`, Worker `index.ts` / `seiten.ts` (32+26 – stranice i Reisen regija), server `fahrt` (19), `supabase-duell.mjs` (dueli po igri), Lernen `RegioFahrtKarte.tsx` (vožnja učenja po regio karti – **već ima rezervu: bez regio podataka glavna karta**) |
| **Rückfahrt (mrtav kod)** | server `fahrt` (58), `lib/fahrt.ts` (19), `Vergleich.tsx` (17), `server.ts`, `build-data.mjs`, `plan.mjs`, `Karte.tsx`, `Gruppe.tsx`, `Duell.tsx`, admin `Antworten.tsx` / `Regeln.tsx` / `Zahlen.tsx` / `Spieler.tsx`, `regeln.yaml` |
| **Baza (stari podaci)** | dani (`daily_offers`, `daily_offer_content`), vožnje i rezultati, brojači i statistika, regio igre u `spiele`, regio lige; popis na potvrdu u 60-09 |

## 3. Odluke prije izvedbe (Kresimir)

1. **Koliko strogo sakriti cilj:** **(a)** samo u sučelju – cilj se ne prikazuje do kraja, ali podaci dana u pregledniku ga sadrže (tko gleda u alate preglednika, vidi ga) –
   **prijedlog**, jednostavno; **(b)** strogo – server otkriva trasu tek na kraju vožnje (više posla u `fahrt` i formatu dana).
2. **Prijelaz do Sprinta 61** (novi dani dolaze iz generatora tek u 61): **prijedlog** – postojeći dani se čitaju kao jedna trasa (prvi par trokuta A → B), lokalno
   pitanje se izostavlja (privremeno 7 pitanja); u 61 dolaze pravi dani s 8 pitanja od 1. 11.
3. **Rückfahrt kod:** **prijedlog** – ukloniti sada (svejedno diramo `fahrt` i `lib/fahrt.ts`; manje koda za održavanje).
4. **Regio adrese** (`/de/regio/…`): **prijedlog** – preusmjeriti na `/de/` (stare poveznice ne pucaju).

**Odluke Kresimira 4. 12. 2026:** 1 – **samo u sučelju**; Von i cilj (i duljina cijele dionice) ostaju u planu i podacima dana, igraču se cilj pokaže na kraju ·
2 – prijelaz **nebitan** (nitko ne koristi igru; stari podaci se brišu, novi dolaze u 61) · 3 – **Rückfahrt kod se uklanja**, dokumentira se stvarno stanje ·
4 – regio adrese **preusmjeriti na `/de/`**. Pretpostavka Claudea (potvrditi): cilj se otkriva **na kraju vožnje** (ne tek na kraju dana).

## 4. Koraci (mali podsprintovi; nakon svakog build / deploy ili SQL – Kresimir)

| Korak | Što | Tko pokreće |
| --- | --- | --- |
| 60-01 | ✅ Popis i plan (ovaj dokument) | – |
| 60-02 | **Format dana „jedna trasa“**: plan i `build-data` daju Von, cilj i trasu (prijelaz: prvi par postojećeg trokuta); `lib/fahrt.ts` bez izbora; bez lokalnog pitanja | build |
| 60-03 | **Server `fahrt`**: vožnja bez izbora kolodvora, bez lokalnog pitanja, bez Rückfahrta (ako odluka 3 = da) | deploy `fahrt` |
| 60-04 | **Početni ekran**: „Vozi od: X“ + vozila + jedan gumb; karta bez cilja i bez trase unaprijed; bez `k-wegweiser` km do cilja; tekstovi | build |
| 60-05 | **Kraj vožnje**: otkrivanje cilja na karti (cijela trasa + oznaka cilja), Tagesbilanz / Fahrtenbuch „od X do Y · km“ | build |
| 60-06 | **Regio van**: `spiele.yaml`, regio sadržaj i karte u `_tmp/` (arhiva), igra (izbornik liga, čipovi, Abo, Statistik), Lernen na glavnoj karti, Worker (stranice regija → preusmjeravanje) | build + worker deploy |
| 60-07 | **Rückfahrt kod van** (igra, admin, `regeln.yaml`) – ako odluka 3 = da | build + admin deploy |
| 60-08 | **Dokumentacija**: `B_App/CLAUDE.md` (Tagesdreieck, Rückfahrt, regio), README | – |
| 60-09 | **Brisanje starih podataka u bazi** – popis tablica na potvrdu, zatim SQL | SQL (Kresimir) |

### Stanje izvedbe (4. 12. 2026)

**Paket 1 napisan (60-02 … 60-05 + Rückfahrt u zajedničkoj logici i serveru)** – `npx tsc` čist za igru i Worker:
- `lib/typen.ts` – `Tag` format 3 (`von`, `ziel`, `trasse`, `fragen`); bez Rückfahrt pravila i `routenfragen`; `lib/tagplan.ts` (provjera dana) umjesto `lib/dreieck.ts`
  (arhiva `_tmp/sprint60_vorher/`); `lib/fahrt.ts` – `tagPfad`, `endeBerechnen`, bez lokalnog pitanja i Rückfahrta; `lib/felder.ts` bez povratnog puta.
- `scripts/build-data.mjs` – dani format 3; **prijelaz do Sprinta 61:** stari plan (format 2) čita se kao prvi par trokuta, pitanja = hinfahrt (8 po danu).
- Početni ekran (`Partie.tsx`): „Fahrt des Tages · Tag N“, pravilo, **„Heute ab X“ + ⓘ „Wohin die Fahrt geht, siehst du am Ende.“**, karta samo s polazištem, gumb
  „Abfahrt in X“, vozila ostaju. Tijekom vožnje: karta crta trasu **samo do vlaka** (`Karte` › `verdeckt`), bez obruba mogućih polja, natpis „X km gefahren“
  umjesto „noch X bis Y“. Kraj vožnje: Tagesbilanz pokazuje Von → cilj · km i cijelu dionicu.
- Server `fahrt`: Von i cilj iz plana dana (zahtjev ih više ne šalje); bez akcije `rueck`, bez Rückfahrt grana u odgovoru, kandidaturi, Tagesstandu i preračunu
  (RPC funkcije u bazi nepromijenjene – za Rückfahrt dobivaju null). Kopija prije: `_tmp/sprint60_vorher/fahrt_index.ts.txt`.
- `lib/server.ts`, `Vergleich.tsx` (bez kartice Rückfahrt), `LigaExtras.tsx`, `Abo.tsx`, `lib/liga.ts` prilagođeni.
- `scripts/supabase-tage.mjs` – dan format 3, `stations = [von, ziel]`; **PREMOSNICA do Sprinta 61:** `public_day.trassen["von>ziel"]` (≈10 SQL funkcija statistike
  i Reisena čita duljinu trase odande – u 61 se prepisuju).
- Worker `seiten.ts`: karta i popis trasa po parovima kolodvora dana (2 ili 3).
- Novi tekstovi (de/hr/en): `start.fahrt_tag`, `start.ab`, `start.ziel_geheim`, `start.ziel_geheim_label`, `fahrt.gefahren`.
- **60-09 SQL napisan** (`supabase/migrations/Done/20261204110000_sprint60_09_alte_daten_loeschen.sql`) – **popis potvrdio Kresimir 4. 12. 2026** (računi, plaćanja, sadržaj i answer_rules ostaju). **✅ Izvedeno 4. 12. 2026** (DELETE umjesto TRUNCATE zbog answer_rules → answer_reviews).

**Izvedeno uz paket 1 (Kresimir 4. 12.):** brisanje starih podataka ✅ · migracija `20261204120000_sprint60_stations_zwei.sql` (stations 2–3) ✅ · `supabase:tage -- --alle` ✅.

**Paket 2 napisan (4. 12. 2026)** – `tsc` čist za igru, Worker i admin:
- **60-06 regio van:** `content/spiele.yaml` samo glavna igra; regio sadržaj, planovi, karte, `public/daten` regio, `plan-regio.mjs`, `spiel.mjs`, `app/de/regio/`
  → arhiva `_tmp/sprint60_vorher/regio/`; `spiele.mjs` / `build-data.mjs` / `plan.mjs` / `package.json` bez regio grana; igra: bez stranice regio pristupa
  (`RegioSperre`), bez čipova „Regio heute“, bez regio adresa (`ligaAusUrl`, `reisenUrl`), bez otvaranja lige po trokutu, odlomak pravila van; Worker:
  `/de/regio/…` → 301 na `/de/` (Reisen regije → `/de/reisen/…`), regio karte i 404 regije van. Infrastruktura za više glavnih igara ostaje (HR/UK).
- **60-07 Rückfahrt van:** Fahrtenbuch/Fahrgast/Statistik lokalno (bez `rueck_result`, bez Streckenmeistera), `TagesErgebnis`, `meineFahrten`, `Ende.meister`,
  `Karte` (bez rueck polja/linija), admin Zahlen (stupac `fahrten_rueck`).
- **60-08:** `B_App/CLAUDE.md` – vožnja dana umjesto Tagesdreiecka/Rückfahrta, regio ukinut (kopija prije `_tmp/sprint60_vorher/CLAUDE_vor_60.md`).
- Ostaje za kasnije: stari tekstovi u `de-DE.json` (Tagesdreieck, Rückfahrt, regio – `texte:pruefen` ih javlja kao nekorištene), `tools/netz.py` regio grana,
  regio grane u serveru (`spielRechtPruefen`) i statistici (mrtve – nema regio igara), `testdaten.mjs` (prepisuje se u 61).

### 60-10 Karta izvan glavnog fokusa – odluke Kresimira 4. 12. 2026 (izvedeno isti dan)

- **Prvi ekran dana:** samo „Heute ab X“, gumb i vozila (kasnije plaćeni logotipi partnera) – **bez karte**.
- **Pitanja:** uvijek bez karte (u svim igrama); **nakon odgovora** velika karta s vožnjom prema rezultatu, zatim gumb „Nächste Frage“ (kao dosad).
- **Kraj vožnje / Tagesbilanz:** karta s **beskrajnom animacijom** (bez gumba Replay): polako dionica po dionica, vlak nosi ikonu vozila, šarene crtice
  po vozilu; **dva prolaza u krug** – 1. cijela trasa u kadru, 2. zumirano na vlak i malo sporije. „Smanji pokrete“ → statična karta.
- **Dueli:** bez karte (već bez).
- **Lernen:** **izbornik linija bez karte** (Brojevi + 9 linija, napredak); **otvorena linija** = karta na kojoj se vlak vozi od početka linije do
  spremljene točke, zatim kartica linije i stanice (gumb „← Alle Linien“); **tijekom lekcije bez karte**; **nakon lekcije od 10 pitanja** (dolazak) vlak
  vozi od stare do nove točke (napredak se sprema kao i dosad – `stand.zug`). Regio karta vožnje učenja (`RegioFahrtKarte`) uklonjena (arhiva).
- Novi tekst: `lernen.alle_linien` (de/hr/en).

### 60-11 Čišćenje ostataka Regio i Rückfahrta (4. 12. 2026, izvedeno)
- **Web igra:** maknuti `REGIO`, regio grane (Fahrgast, Fahrtenbuch, Statistik zbirni redak „Regio – alle Regionen“, Ligen `+Regio`, Abo/LigaWahl
  komentari), mrtvi CSS (`.rueck`, `.rueck-sperre`, `.marke-regio`, `.liga-liste .zu`), `rueck` iz `lib/netz.ts` (`ortBei`, `voraus` maknut).
  Mehanizam više glavnih igara (de + kasnije hr) ostaje.
- **Podaci:** `data/spiele/de-regio-*.json`, `content/routen/netz_de-regio-*.yaml`, `tools/karte_regio.py` → `B_App/_tmp/sprint60_vorher/regio/`;
  build-data briše stare `*-regio-*` datoteke; `supabase:sync` → `spieldaten.ts` samo `de`.
- **Edge Function `fahrt`:** maknuta provjera prava za Regio (`spielRechtPruefen`, `regio_offen`); `SPIEL_RE` = samo glavne igre.
- **Worker:** maknuti blok „Regio heute“, Regio naslovi/opisi, Rückfahrt u stranici dana i u „Deine Fahrt“ (tekst „ohne Rückfahrt“);
  **/de/reisen/ za današnji dan više ne otkriva cilj** – „Heute ab X“. Novi tekstovi: `worker.tag_strecke`, `worker.die_strecke`, `worker.heute_text`
  (de/hr/en; ostali jezici do prijevoda njemački).
- **Admin:** KI-paketi samo po glavnoj igri (bez Regio paketa).
- **Tekstovi:** oko 60 nekorištenih ključeva (Regio, Rückfahrt, stari Start s 3 kolodvora, Replay) maknuto iz svih 50 jezika; admin `app_alle_fragen`, `st_sp_fahrten_rueck`.
- **Erfolg** `regio_reisender` maknut iz `content/erfolge.yaml`.
- **SQL (Kresimir):** `20261204130000_sprint60_11_regio_aus_der_basis.sql` – briše 5 Regio igara iz `public.spiele`, isključuje Erfolg.
- **Ostaje za Sprint 61** (ionako se prepisuje): `scripts/plan.mjs` (Rückfahrt planiranje), `scripts/testdaten.mjs`, regio grana u `scripts/katalog.mjs`
  i `supabase-duell.mjs`, SQL funkcije s `regio_offen` / `public_day.trassen`, Worker tip `rueck` u odgovorima baze.
