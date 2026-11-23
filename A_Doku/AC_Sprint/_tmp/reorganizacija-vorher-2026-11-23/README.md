# Sprint dokumentacija — Wie Weit?

Ovaj direktorij definira prijelaz prototipa **Wie Weit?** iz dnevne igre sa šest ponuđenih stanica u portal putovanja zasnovan na **tri istaknute stanice dnevno**, službenoj dnevnoj vožnji, javnim stranicama putovanja i stanica te privatnom proizvodu **Meine Fahrtenbuch**.

## Redoslijed izvođenja

1. [00 — Glavni plan](00_MASTERPLAN_Tagesdreieck_Reisen_Fahrtenbuch.md)
2. [01 — Tagesdreieck: tri stanice dnevno](01_Sprint_Tagesdreieck_3_Stanice.md)
3. [02 — Identitet i prva službena vožnja](02_Sprint_Backend_Identitet_Prva_Sluzbena_Voznja.md)
4. [03 — Odgovori, moderacija, preračun i live podaci](03_Sprint_Odgovori_Moderacija_Preracun_Live.md)
5. [04 — Reisen, jučerašnji dan i glasanje](04_Sprint_Reisen_Jucerasnji_Dan_Glasanje.md)
6. [05 — Javne stranice stanica](05_Sprint_Stanice_Stranice_Statistike.md)
7. [06 — Meine Fahrtenbuch i pretplata](06_Sprint_Meine_Fahrtenbuch_Pretplata.md)
8. [07 — SEO, privatnost, sigurnost i operativa](07_Sprint_SEO_Privatnost_Operativa.md)
9. [08 — Migracija, QA i lansiranje](08_Sprint_Migracija_QA_Lansiranje.md)
10. [09 — Editor-aplikacija](09_Editor_Aplikacija.md)
11. [10 — Regio](10_Regio.md)
12. [11 — Izdanja i objava](11_Izdanja_i_objava.md)
13. [12 — Jedna aplikacija za sve lige](12_Jedna_aplikacija_lige.md)
14. [13 — Pozivnice i privatne lige](13_Pozivnice_i_lige.md)
15. [14 — UX pregled](14_UX_pregled.md)
16. [15 — Sprint UX: račun, početni zaslon, Freundesliga](15_Sprint_UX_Konto_Freundesliga.md)

## Pravilo odluka

Dokumente je predložio ChatGPT; **odluke se donose zajedno s Kresimirom**. Prije rada na sprintu Claude prolazi otvorena i
pretpostavljena pravila s Kresimirom; potvrđene odluke upisuju se u dokument s oznakom „odluka Kresimira, datum“.
Odluke iz razgovora imaju prednost pred prijedlozima u ovim dokumentima.

## Pravilo interpretacije

Ovi dokumenti opisuju ciljano ponašanje. Ako se razlikuju od starijih dokumenata ili komentara u kodu, primjenjuju se odluke iz ovoga paketa. Posebno su nadjačane stare pretpostavke o šest dnevnih stanica, tri odredišta po polazištu i spremanju svakog ponovljenog pokušaja.

Claude prije svakog sprinta mora ponovno pročitati aktualni kod i provjeriti `git status`. Ne smije brisati niti prepisivati postojeće korisničke ili paralelne izmjene. Svaki sprint treba završiti zasebno provjerljivim stanjem, bez automatskog slanja na udaljeni repozitorij.

## Stanje provedbe

| Sprint | Stanje | Datum |
|---|---|---|
| 01 Tagesdreieck | ✅ gotovo, testirano | 17. 11. 2026 |
| 02 Identitet i službena vožnja | ✅ 02a baza ✅, 02b Edge Function ✅, 02c igra ↔ Supabase ✅, 02d račun e-poštom ✅ (Scaleway, testirano); 02e Fahrgast ✅ – **sprint gotov** (kontakt@wieweit.com: **Zoho Mail Free** ✅ 18. 11. – Google Workspace odbačen, prijava blokirana) | 18. 11. 2026 |
| 03 Odgovori, moderacija, preračun | 🟡 odluke 18. 11. ✅; 03a baza (red za pregled) ✅ testirano; 03b preračun ✅; 03c admin stranica ✅ lokalno; 03d igra ✅; 03e rijetkost, cron, e-pošta ✅ (ponoć provjeriti 19. 11.); 03f → Editor-aplikacija (kasnije); 03g LLM-pomoć ✅; objava admina → posao prije objave (Sprint 08) | 18. 11. 2026 |
| 04 Reisen, jučerašnji dan | 🟡 odluke 19. 11. (bez glasanja, pragovi 3/5/20, Worker za stranice dana, okvir „Deine Fahrt“); 04a–04h ✅ (04f lokalno testirano); objava Workera → posao prije objave | 19. 11. 2026 |
| 05 Stanice | ✅ 05a–05e (19. 11.; čeka ručni test i odobrenje 30 tekstova); 05f slike i zanimljivosti kasnije; partnerske poveznice umjesto AdSensea | 19. 11. 2026 |
| 06 Fahrtenbuch i pretplata | 🟡 06a ✅ (Fahrtenbuch, prava pristupa, glavna igra samo Hinfahrt) – čeka migraciju 06a i test · 06b ✅ ugrađeno (Paddle Abo 3,99/29,99, proba 14 dana, Regio prema pretplati, otkaz jednim klikom, Fahrtenbuch kalendar) – **testirano u Paddle sandboxu** (kupnja, webhook, portal, otkaz) | 20. 11. 2026 |
| 09 Editor-aplikacija | ✅ 09a–09f (uvoz, posjećenost, editor, moderacija → YAML, Katalog i kontinuirano bodovanje u igri, zalihe i alati) – čeka Kresimirov test | 19. 11. 2026 |
| 11 Izdanja i objava | ✅ izdanja (e01), freigabe/veroeffentlicht, objava pri supabase:tage, uvoz uvijek sve, testni sadržaj označen – čeka Kresimirov test | 20. 11. 2026 |
| 10 Regio | 🟡 10a ✅ · 10b ✅ (5 Regio igara: kolodvori, mreže, karte, plan, igra s 6 pitanja bez Rückfahrta, server, build:alle, editor --regio) – čeka migracije 10a/10b, test i Regio pitanja | 20. 11. 2026 |
| 12 Jedna aplikacija za lige | ✅ ugrađeno (izbornik liga, /de/regio/<ime>/ ulazi, Spiel.tsx rastavljen u components/spiel/, bez Rückfahrta, Fahrtenbuch sve lige; Claude: build + playwright lokalno) – čeka Kresimirov test sa serverom | 20. 11. 2026 |
| 13 Pozivnice i lige | ✅ osnova ugrađena (👥 Ligen: gründen, pozivnica ?einladung=KOD, gost, tablica danas/jučer, organizator; baza lokalno provjerena) – čeka migraciju 13, deploy fahrt i test · dvoboj sljedeći | 20. 11. 2026 |
| 14 UX pregled | ✅ nalazi i odluke zapisani (Freundesliga; Worker stranice kasnije) | 20. 11. 2026 |
| 15 Sprint UX | ✅ ugrađeno (Konto/Anmelden na vrhu Fahrgasta + skokovi, „Anmelden“ u zaglavlju, odjava s porukom i čišćenjem, Abfahrt iznad karte, rastavljanje imena, Freundesliga, Mehr, Regio-Sperre s cijenom, gumbi 44 px; Claude: tsc, deno check, build + snimke u Chromeu) – **Kresimir testirao 22. 11. 2026: sve radi** | 22. 11. 2026 |
| 16 Bahnhöfe | 🔧 izveden 22. 11. (Claude, samo tsc) – 171 tekst i 252 slike odobreni, migracija 16 izvršena; ✅ Kresimir testirao 22. 11. 2026: sve OK | 22. 11. 2026 |
| 17 Reisen | 🔧 izveden 22. 11. (Claude, samo tsc; odluke R1–R7) – dnevne stranice za sve lige, kartice kolodvora, „Regio heute“, „Am selben Tag“, napomena o km; ✅ Kresimir testirao 22. 11. 2026: sve OK | 22. 11. 2026 |
| 18 Freundesligen | 🔧 izveden 22. 11. (Claude, tsc + SQL lokalno; odluke L1–L5) – granice 3/10, „Deine Mitspieler“, blokiranje, online uz dozvolu; ✅ migracija izvršena, Kresimir testirao 22. 11. 2026: radi sve | 22. 11. 2026 |
| 19 Duell | 🔧 sve odluke 22. 11.; 19a pitanja ✅ (prompt `19a_…`, uvoz `npm run duell`, 52 testna); 19b baza ✅ (migracija 19b + zeitplan izvršeni 23. 11., `npm run supabase:duell` – 52 pitanja u bazi; lokalno 78 provjera, 0 grešaka); **19c igra ✅ ugrađeno** (23. 11.: i za goste – `…110000_…_gaeste.sql`; **novi tok: cijeli duel odjednom, protivnik ista pitanja, 20 s po pitanju, rezultat kad su oba gotova** – `…120000_…_ganz.sql` + `…130000_…_zeitlimit.sql`; nakon duela Revanche / Teilen / poziv u ligu – `…140000_…_danach.sql`; otvoreni duel odmah; 👥 Freunde: Duelle, izazov iz Mitspielera, nasumično/otvoreni duel, 20 s, objašnjenja, pregled rundi, broj „Du bist dran“, ⚔️ u Fahrtenbuchu; Claude: tsc) – čeka Kresimirov test (lista u `19_…`, odj. 8) | 23. 11. 2026 |
| 20 Bodovi i postignuća | ✅ izveden 23. 11. (Claude, tsc + SQL lokalno 38 provjera): Bahnpunkte, 8 razina vozila, 50 Erfolga (po ligi + Duell & Freunde + 11 tajnih), značke uz ime, mjesečna tablica u Freundeslizi, „+… Bahnpunkte“ u Tagesbilanzu; migracije `…160000_sprint20_…` + `…160100_sprint20_zeitplan.sql`, `npm run supabase:erfolge`; **Regio besplatno uz prijavu** (`…150000_regio_kostenlos.sql`) – čeka migracije, deploy `fahrt` i test (lista u `20_…`, odj. 8) | 23. 11. 2026 |
| 21 VAŽNO: procjena UI/UX | ✅ procjena izvedena 23. 11. (Claude, tri kruga u pregledniku): 87 nalaza, ocjena prema zlatnim pravilima, zlatno pravilo 1.7 (tekst), prijedlozi sprintova 25–31 – sve u mapi `Sprint21 - prva kontrola/`; Sprint 25 čeka Kresimirov znak | 23. 11. 2026 |
| 24 Zvuk | ✅ izveden 23. 11. (Claude, tsc): 17 generiranih zvukova (`web/public/klang/`, generator `tools/klang_erzeugen.py`), `lib/klang.ts` (Web Audio), 🔊/🔇 u zaglavlju i Mehr; vozilo / Signalstörung, cilj, radar, Erfolg, duel (otkucaji, točno/netočno, pobjeda/poraz) – bez migracije i deploya; čeka test (lista u `24_…`, odj. 4) | 23. 11. 2026 |
| 23 Sponzori na vozilima | ✅ izveden 23. 11. (Claude, tsc + SQL lokalno 33 provjere): mjesto = vozilo u ligi, logo + „Anzeige“ nakon odgovora / Tagesbilanz / legenda / Fahrtenbuch, „Dein Logo hier?“, knjiga zakupa koja se nikad ne briše (povijest ostaje), prikazi iz vožnji i klikovi, admin izvještaj + ponuda mjesta; `content/sponsoren.yaml` → `npm run supabase:sponsoren` – migracija i `supabase:sponsoren` gotovi 23. 11.; čeka test (lista u `23_…`, odj. 4) | 23. 11. 2026 |
| 22 Statistika i Mediadaten | ✅ izveden 23. 11. (Claude, tsc + SQL lokalno 32 provjere): admin „Statistik“ (dan / tjedan / mjesec, povratak D1/D7/D30, igre, CSV, ispis u PDF), noćni snimak `statistik_tag`, Cloudflare Web Analytics pripremljen (token prazan) – migracije izvršene 23. 11.; čeka test (lista u `22_…`, odj. 10) | 23. 11. 2026 |

**Kresimir 23. 11. 2026: svi gotovi sprintovi (01–18) istestirani** – oznake „čeka test / migraciju“ u retcima iznad su time zastarjele; otvoren je samo Sprint 19 Duell (19b + 19c ugrađeni 23. 11. – čeka test).

Redoslijed i otvorena pitanja: `PLAN_sljedeci_sprintovi.md`; ideja o modelu besplatno + sponzori: `IDEJA_besplatno_sponzori.md`.

Detalji provedbe su na kraju svakog sprint dokumenta (odjeljak „Stanje provedbe“). Tekuće stanje cijelog projekta: projektni dokument `claude/wieweit-stanje.md` i `B_App/CLAUDE.md`.
