# Sprint 70 – Generator po ciljnoj skupini (7. 12. 2026)

Odluke Kresimira 7. 12. 2026: svako pitanje (s odgovorima) pripada **jednoj ciljnoj skupini**; generator se pokreće posebno za
svaku skupinu i radi samo s njezinim pitanjima. Budući paketi se zamjenjuju, prošli dani ostaju kakvi jesu.
Osnova: `A_Doku/AA_Strategija/wie-weit-ciljne-skupine-i-ed02.md`.

## Prije (ed_02, izvedeno 7. 12.)
168 kandidata de-DE premješteno ed_01 → ed_02 s popravljenim odgovorima; 23 stara pitanja ed_02 → ed_01; sve veze na kat_id
prepisane. SQL: `supabase/migrations/Done/20261207100100…100300_ed02_*`. Detalji: `B_App/content/klassifikation/de-DE/README.md`.

## 70-01 ✅ izvedeno 7. 12. 2026 – `Done/20261207110000_sprint70_01_generator_zielgruppe.sql` (skripta `supabase/alati/sprint70_01.py`)
- `zielgruppen` – 12 skupina (de-DE … en-AU), `aktiv` = generator smije raditi (zasad samo de-DE).
- `katalog_fragen.zielgruppe` – ed_02 → de-DE; ed_01 bez skupine (ne ulazi u nove pakete).
- `spiele.zielgruppe` – igra `de` koristi pakete de-DE.
- `tag_pakete.zielgruppe`, PK (spiel, zielgruppe, runde, nr).
- `katalog_fragen_spiel`: težina se računa **unutar skupine** (4/7 leicht · 2/7 mittel · 1/7 schwer) i samo nad pitanjima u igri.
  Za de-DE: 96 · 48 · 24.
- `pakete_erzeugen(spiel, zielgruppe[, seed])`; stari poziv `pakete_erzeugen(spiel[, seed])` = omotač (skupina iz `spiele`).
- `pakete_ersetzen(spiel, zielgruppe)` – zadržava pakete dana koji već postoje (daily_offers), briše ostale, slaže novi krug.
- `tag_erstellen` – uzima paket skupine svoje igre.
- Rezultat: 67 paketa zadržano (dani 1–67 postoje), novi krug 2 = **19 paketa** samo iz ed_02 (152 od 168 pitanja,
  svaki paket 5 leicht + 2 mittel + 1 schwer). Kad se potroše, `tag_erstellen` sam slaže novi krug iz iste skupine.

## 70-02 ✅ SQL izveden 7. 12. 2026 – `Done/20261207120000_sprint70_02_izdanja_ersetzen_sprache.sql` (skripta `supabase/alati/sprint70_02.py`)
- `zielgruppen.izdanja` – iz kojih izdanja skupina slaže pakete (prazno = sva njezina izdanja); de-DE → 02. `pakete_erzeugen` to poštuje.
- `tag_erstellen` čita pitanja i odgovore na jeziku skupine (`zielgruppen.sprache`), ne više fiksno `de`.
- `katalog_fragen_spiel`: posjećenost za težinu na jeziku skupine pitanja.
- Admin RPC: `admin_zielgruppe_stand`, `admin_zielgruppe_izdanja_setzen`, `admin_pakete_ersetzen` (dnevnik).
- Admin Inhalte › Generator (Fragenpakete): ciljna skupina igre, kvačice izdanja s brojem pitanja, gumb „Künftige Pakete ersetzen“.
  Novi tekstovi `admin.app_gen_pk_*` (de/hr/en). **Čeka: build + deploy admina** (`npm run build` + `npx wrangler@4 deploy` u admin-app).

## 70-03 ✅ SQL izveden 7. 12. 2026 – `Done/20261207130000_sprint70_03_generator_po_skupini.sql`
Kresimir: „sve ide po ciljnim skupinama, pripremamo već sada“.
- `admin_zielgruppen_uebersicht(spiel)` – sve skupine (pitanja, izdanja s brojem pitanja, paketi, iskorišteno).
- `admin_pakete_erzeugen(spiel, zielgruppe)`, `admin_pakete_ersetzen(spiel, zielgruppe)` (dnevnik).
- `pakete_ersetzen`: iskorišteni paketi (postojeći dani) vrijede samo za skupinu koju igra koristi; za ostale su svi paketi budući.
- Admin Plan igre preuređen: **Postavke paketa** (izbornik ciljne skupine sa svih 12 + broj pitanja, oznaka „(igra)“; kvačice izdanja)
  → pločice (provjera plana, rute, slobodni paketi izabrane skupine) → **Paketi pitanja** (Zamijeni buduće pakete · Novi krug)
  → Složi dane → Rute → Brisanje. Tekstovi `admin.app_gen_pk_*` (de/hr/en). **Čeka: build + deploy admina.**

## Za editor (dogovor 7. 12. 2026)
- Izbacivanje pitanja iz ciljne skupine (npr. 2 od 7 po grupi) radi se u budućem editoru, ne sada. → **izvedeno u 71-04a** (Editor › Katalog: premjesti u izdanje) i 71-04b (ukloni iz skupine).

## Otvoreno
- Admin pregled grupa (`admin_fragen_uebersicht` ima `edition = '01'` za popis grupa).
- Dani po skupini: danas jedna igra (`de`) = jedna skupina; za više skupina treba dan po (igra, skupina) – `daily_offers`, Edge, igra.
