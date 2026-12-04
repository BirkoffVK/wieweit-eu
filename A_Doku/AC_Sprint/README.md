# Sprint dokumentacija — Wie Weit?

Ovaj direktorij definira prijelaz prototipa **Wie Weit?** iz dnevne igre sa šest ponuđenih stanica u portal putovanja zasnovan na **tri istaknute stanice dnevno**, službenoj dnevnoj vožnji, javnim stranicama putovanja i stanica te privatnom proizvodu **Meine Fahrtenbuch**.

## Kako je mapa složena (od 23. 11. 2026)

| Mapa | Što je unutra |
|---|---|
| korijen `AC_Sprint/` | sprintovi koji slijede (43–51, nova numeracija 28. 11.) i dokumenti zatvorenog testa (`41_Testplan_Zatvoreni_test.md`, `42_Dnevnik_testa.md`); ovaj README, `PLAN_sljedeci_sprintovi.md`, `IDEJA_…` |
| `Done/` | završeni sprintovi: 00 (glavni plan), 01–06, 09–20, 22–32 (25–32 premješteni 25. 11. 2026); 37, 37a, 37-01 … 37-13, 38, 39, 39b, 40 (premješteni 28. 11. 2026 – izvedeni, SQL i deploy gotovi, ostatak testova ide kroz zatvoreni test 41/42) |
| `KORIJEN-Sprint-21/` | dokumenti koji vrijede stalno: zlatna pravila UI/UX (`21_Sprint_VAZNO_UI_UX_procjena.md`) i dva prompta za duel-pitanja (`19a_Prompt_V9_…`) |
| `Arhive-Not-Done/` | neizvršeni nacrti kao izvorni materijal: mapa `Sprint21 - prva kontrola/` (procjena, 87 nalaza, odluke, snimke, stari nacrti 25–31, ChatGPT-ova revizija) te stari 07 i 08 |
| `_tmp/` | kopije prije izmjena – ništa se ne briše |

**Podsprintovi (odluka Kresimira 25. 11. 2026):** novi posao uz postojeći sprint dobiva broj tog sprinta + „-01“, „-02“ …
(npr. `37-01_Sprint_Duell_Statistik.md`), da brojevi sprintova ostanu pod kontrolom.

## Sprintovi koji slijede – nova numeracija (odluka Kresimira 28. 11. 2026)

Svi nedovršeni sprintovi prenumerirani po novom redoslijedu; podsprintovi imaju jedinstven broj (npr. 45-01). **Sve izvodi Claude Code u VS Codeu**;
Claude u projektu piše sprint dokumente i vodi stanje. Zatvoreni test (`41_Testplan_Zatvoreni_test.md`, `42_Dnevnik_testa.md`) **čeka (odluka Kresimira 28. 11. 2026): test i dnevnik rade se kad budu gotove sve izmjene koje slijede (44 …)**. Sljedeći je **Sprint 44**.

| # | Sprint | Dokument | Prije | Stanje |
|---|---|---|---|---|
| 43 | Prijava s Appleom (+ povezivanje računa, podsjetnik ključa) | `43_Sprint_Prijava_Apple.md` | 25-0 dio B | Apple plaćen i upisan 28. 11. – **čeka Appleovo odobrenje (~48 h)**; do tada se ne izvodi |
| 43-01 | Igra, Worker, admin i skripte na `https://auth.wieweit.com` | `Done/43-01_Sprint_Supabase_adresa_auth.md` | novo | ✅ 28. 11. (20:16) |
| 44 | Višejezičnost – temelj s jednim jezikom (de-DE); jezik sučelja ≠ igra u igri, adminu i editoru | `44_Sprint_Visejezicnost_temelj.md` | 44 | ✅ **gotov 29. 11.** (svi SQL izvedeni; testovi s 41/42): 44-01 ✅ naziv + jezični paketi + `xx` (build/deploy, testirano) · 44-02 ✅ poruke baze kao kodovi (SQL izveden) · 44-03a/b ✅ zona i igra u bazi, stupci igre u duelima (SQL izveden, provjera OK) · 44-04 ✅ adrese `/de/`, `/` po zapamćenoj igri / jeziku, poddomene-ulazi (deploy, radi) · 44-05 ✅ profil – jezik sučelja, do 3 igre, zastavice (SQL izveden) · 44-06 ✅ admin – jezik i igra, red za pregled po igri (SQL izveden) · 44-07 ✅ skripte i sadržaj po igri (`spielPfade`, `kat_<igra>_…`) · 44-08a ✅ editor: `--spiel`, skripte editora po igri (tekstovi editora → Sprint 46; editor na web + poseban git za pitanja → 46) · 44-09 ✅ tekstovi Erfolga po jeziku u bazi (SQL izveden) · **Sprint 44 kod gotov** – sljedeći 45 (admin aplikacija) – stanje u dokumentu, odj. „Stanje provedbe“ |
| 45 | Admin aplikacija – 4 grupe (Heute · Inhalte · Spieler · Betrieb), isti izgled kao igra, uputa; **45-01** osnova · **45-02** Spieler/Bestand/System/dnevnik · **45-03** uloge | `45_Sprint_Admin_aplikacija.md` | 45 | dokument 28. 11.; makete prije gradnje |
| 46 | Editor aplikacija – sve tri vrste pitanja (Katalog, Duell, Weiche), jezici, git za sadržaj | `46_Sprint_Editor_aplikacija.md` | novo | nacrt 28. 11. – razgovor prije izvedbe |
| 47 | Weiche (duel točno/netočno) + zajednički početak oba duela (9 područja, uvijek asinkrono) | `47_Sprint_Weiche_Duell.md` | 43 | dokument 28. 11., sve odluke donesene |
| 48 | Test s pravim ljudima i njemački tekstovi | `48_Sprint_Test_s_ljudima_i_njemacki.md` | 33 | – |
| 49 | Završna UX korekcija i odluka „ide / ne ide“ (ulaz: dnevnik 42) | `49_Sprint_Zavrsna_UX_korekcija.md` | 34 | – |
| 50 | SEO, privatnost, sigurnost i operativa (+ Google verifikacija; `auth.wieweit.com` ✅ 28. 11.) | `50_Sprint_SEO_Privatnost_Operativa.md` | 35 | – |
| 51 | Migracija, QA i lansiranje (+ novi projekt; Supabase Pro ✅ 28. 11.) | `51_Sprint_Migracija_QA_Lansiranje.md` | 36 | – |
| 52 | Mod za učenje jezika (Lernen): 5.814 pojmova de/hr/en u bazi, linije, Kontrolni kolodvor, Brojevi; metoda novih jezika (Haiku) | `52_Sprint_Mod_Ucenja_Jezika.md` | novo – 1. 12. | modul objavljen 1. 12.; sadržaj de/hr/en u Supabaseu 2. 12.; es-ES čeka odluku |
| 53 | Nadopuna pitanja za vožnje (Katalog e01; duell-master se ne dira) | `53_Sprint_Nadopuna_pitanja_voznji.md` | novo – 1. 12. | u tijeku (čeka kraj Wikipedia dohvata, `npm run pruefen`) |
| 54 | Prostorna pripadnost pitanja (svijet / kontinent / regija / zemlja) | `54_Sprint_Prostorna_pripadnost_pitanja.md` | novo – 1. 12. | klasifikacija 1.642 pitanja gotova; 23 nova pitanja nakon Wikipedia dohvata |
| 56 | Sučelje glavne igre po zlatnim pravilima: temelj (varijable, 44 px), zajednički elementi kao u adminu, ekrani, tekst, vizualni pregled | `56_Sprint_Sucelje_zlatna_pravila.md` | novo – 2. 12. | 56-01/02 izvedeni; 56-03, 56-04 dio 1, 56-05a izvedeni 2. 12.; **56-04 dio 2 (kartica, odjeljak, pločice) i 56-05 Lernen/Erfolge izvedeni 3. 12.** – čeka build + deploy; Statistik/Freunde/Duell nakon objave po snimkama |
| 57 | Karte za Hrvatsku (5 regija, otoci kao pruge, ~81 kolodvor) pa UK – nove glavne igre `hr` i `gb` | `57_Sprint_Karte_Hrvatska_UK.md` | novo – 2. 12. | dokument 2. 12.; nakon 56 |
| 59 | Katalog pitanja u bazi: ed_01 (pv: fehlt = 1, mehrdeutig – Claudeova procjena) + ed_02 (23 nova pitanja S54), njemački master; rijetkost, odabir i sastavljanje dana u bazi; igra čita bazu | `59_Sprint_Katalog_u_bazi.md` | novo – 3. 12. | **✅ gotov 4. 12.** (59-01 … 59-04: Katalog e01+e02 u bazi, 7 tablica); e02 pv dopuna kasnije |
| 60 | Vožnja dana „Vozi od“: jedna trasa, jedan smjer, cilj se otkriva na kraju; 8 pitanja iz Kataloga; bez Rückfahrta, regio liga i lokalnog pitanja; brisanje starih podataka | `60_Sprint_Voznja_dana_Von.md` | novo – 4. 12. | dogovor 4. 12.; nakon 59 |
| 61 | Paketi pitanja (8/dan, jednom u bazu) odvojeni od trasa dana; raspored od 1. 11. 2026; testni podaci ~300 igrača + Kresimirov račun | `61_Sprint_Paketi_pitanja_i_trase.md` | novo – 4. 12. | dogovor 4. 12.; nakon 60 |
| 62 | Jezik sadržaja: duel-pitanja s jezikom i masterom; admin Inhalte › Fragen (po jeziku i grupama: Duell, Katalog, Lernen) i › Spielplan | `62_Sprint_Jezik_sadrzaja_admin.md` | novo – 4. 12. | 62-01 objavljen 4. 12. |
| 63 | Jedinstvene šifre sadržaja: pitanje i odgovor isti broj u svakom jeziku (Duel kao Lernen, Katalog po šifri odgovora), dodjela šifre novim odgovorima, prijevod iz admina (prompt) | `63_Sprint_Jedinstvene_sifre_sadrzaja.md` | novo – 4. 12. | plan 4. 12. |
| 58 | Kraj vožnje otvara Fahrtenbuch (otvoren + pomak na njega) | `58_Sprint_Kraj_voznje_Fahrtenbuch.md` | novo – 2. 12. | ✅ izvedeno 2. 12. (lokalno provjereno; čeka build + deploy) |

Strateške odluke 28. 11.: `../AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md`. Stari dokumenti 33–36 i stari 43 (Weiche) su u `_tmp/vor_2026-11-28/`.
U tablicama niže brojevi 25-0, 33–36, 43 su **stari** (zapis).

## Sprintovi – numeracija od 23. 11. (zapis) (nova numeracija – odluka Kresimira 23. 11. 2026)

| Novi | Sprint | Dokument | Stari broj | Nalaza |
|---|---|---|---|---|
| 25-0 | **Dodatak:** prijava Googleom (odmah), zatim Appleom (kad bude račun; prije 33) | `25-0_Sprint_Prijava_Google_Apple.md` | novo – odluka 23. 11., bez prenumeriranja | – |
| 25 | Greške, netočni i suvišni tekstovi | `Done/25_Sprint_Greske_i_tekstovi.md` | 25 | 27 |
| 26 | Tok vožnje i duela na mobitelu | `Done/26_Sprint_Tok_na_mobitelu.md` | 26 | 13 |
| 27 | Prvi dolazak | `Done/27_Sprint_Prvi_dolazak.md` | 27 | 4 |
| 28 | Tagesbilanz i „što sad?“ | `Done/28_Sprint_Tagesbilanz_sto_sad.md` | 28 | 8 |
| 29 | Navigacija i struktura | `Done/29_Sprint_Navigacija_i_struktura.md` | 29, prvi dio (29a) | 9 |
| 30 | Duell V2 | `Done/30_Sprint_Duell_V2.md` | 29, drugi dio (29b) | 6 |
| 31 | Pristupačnost i dosljedan izgled | `Done/31_Sprint_Pristupacnost_i_izgled.md` | 30 | 8 |
| 32 | Reisen i Bahnhöfe + ostatak pregleda | `Done/32_Sprint_Reisen_Bahnhoefe_ostatak.md` | 31 | 8 |
| **37** | **Izvršava se prvi:** izvlačenje teksta iz koda – temelj za više jezika (**izveden 25. 11., testiran 26. 11.**; popis tekstova iz baze: `37a_…`) | `Done/37_Sprint_Izvlacenje_teksta.md` | novo – odluka 25. 11.: sljedeći broj po redu, 33–36 ostaju | – |
| 37-01 | Duell – statistika, ljestvica i razine Gast · Konto · Abo (**izveden 25. 11., testiran 26. 11.**) | `Done/37-01_Sprint_Duell_Statistik.md` | novo – 25. 11. | – |
| 37-02 | Freunde – stanje dana, karta vožnji svih članova, statistika lige (**izveden 25. 11., testiran 26. 11.**) | `Done/37-02_Sprint_Freunde_Karte_Statistik.md` | novo – 25. 11. | – |
| 37-03 | Kartica igrača (svuda ista), izazov na duel svima, skrivanje detaljne statistike (**izveden 25. 11., testiran 26. 11.**) | `Done/37-03_Sprint_Kartica_igraca.md` | novo – 25. 11. | – |
| 37-04 | Fahrscheini: 5 + dnevno +1/+1 (7 dana, najviše 10), Abo 300 mjesečno (postavka), paket 2000 za 30 €; trošenje/povrat u bazi (**izveden 25. 11., testiran 26. 11.**, s 37-04b) | `Done/37-04_Sprint_Fahrscheine.md` | novo – 25. 11. | – |
| 37-05 | Gruppenfahrscheine (grupni izazov u Freundeslizi), vremenski prozori (Frühzug/Pendlerzug/Mittagszug/Feierabendzug), nova besplatna dodjela 10/5, Abo 300/60 od datuma pretplate, paket 2000/600 (**izveden 26. 11., SQL izvršen – test u tijeku**) | `Done/37-05_Sprint_Gruppenfahrscheine_Zeitfenster.md` | novo – 26. 11. | – |
| 37-06 | Erfolge (nova stranica, stupnjevi, rijetkost), admin za Erfolge i Bahnpunkte, manja zarada Bahnpunkte, zamjena za karte, grupni izazov u Bahnpunkte, ikone iz Blendera, Stufe + broj (**izvedeno 26. 11., SQL izvršen – test u tijeku**) | `Done/37-06_Sprint_Erfolge_Bahnpunkte.md` | novo – 26. 11. | – |
| 37-07 | Katalog Erfolga v2: 15 Erfolga × 8 razina, zbirka Andenken (22 stavke, broji zbroj svih događaja 1 … 1000 – 37-07b), simulacija 10 d / 3 mj / 1 g; zatim proslava (1 dnevno) i javna stranica Erfolga (**katalog izveden 26. 11., SQL izvršen – test u tijeku**) | `Done/37-07_Sprint_Erfolge_Katalog_v2.md` | novo – 26. 11. | – |
| 37-08 | Proslava Erfolga (najviše 1 dnevno, najviša nova razina + „weitere“, Teilen) i javna stranica `/de/erfolge/` (Worker, bez podataka o igraču) (**izvedeno 26. 11., SQL izvršen – test u tijeku**; 37-08b drugi dijalog „+N weitere“ – čeka SQL) | `Done/37-08_Sprint_Proslava_Erfolge_Seite.md` | novo – 26. 11. | – |
| 37-09 | Partner: prodaja vozila po tjednima iz admina, logo u Storageu (umjesto ikone u igri), 8 vozila ispod karte, prikazi u vožnji i na naslovnici, doseg, zaključavanje, PDF/CSV (izvještaj, osnova za račun, Mediadaten) (**izvedeno 26. 11., SQL izvršen – test u tijeku**) | `Done/37-09_Sprint_Partner.md` | novo – 26. 11. | – |
| 37-10 | Statistika igrača: jedna stranica s odjeljcima (Fahrten-kalendar, top 5, Karte po saveznoj zemlji, Serien, Geblitzt, Verlauf i usporedba sa svima, Wissen po područjima), Gast ništa / Konto malo + gumb Abo / Abo i proba sve (**potvrđeno i izvedeno 27. 11.; 37-10b: 9 područja u dva stupnja, raspored Kataloga 3 grupe po području – čeka `npm run data`, SQL i test**) | `Done/37-10_Sprint_Statistik_Spieler.md` | novo – 27. 11. | – |
| 37-11 | Naslovnica čisto i jednako svugdje: jedan stupac, karta tek nakon izbora polazišta, vozila 2 × 4 s nazivom i km (**izvedeno 27. 11., čeka test**); **37-11b:** jedna širina 980 px u igri i na Workeru, isti favicon, bez „Tag N“ u zaglavlju, tirkizni red liga (izvedeno 27. 11., čeka build + deploy); **37-11c:** jedan izvor CSS-a zaglavlja `web/app/kopf.css` (igra uvozi, Worker kopira pri deployu), `--stupac`, 🌙 uvijek na računalu (izvedeno, build + deploy ✓, izmjereno 1180/1000/390 px – isto); **37-11d:** vozila na Workeru kao u igri + logo partnera (izvedeno, čeka build + deploy) | `Done/37-11_Sprint_Naslovnica.md` | novo – 27. 11. | – |
| 37-12 | Statistik v2 (ukupno km, odgovori, originalnost, po redu pitanja, dani u tjednu, % duljine, promašaji, početno slovo), moje prijave odgovora, kartica Aboa; avatari otvoreno (**potvrđeno 12:03 i izvedeno 27. 11.; čeka SQL i test**) | `Done/37-12_Sprint_Statistik_v2_Abo_kartica.md` | novo – 27. 11. | – |
| 37-13 | Ponovna vožnja danas, vožnja starijih dana iz Fahrtenbucha (nur zum Spaß), favoriti dana; tjedni izazov ne (**izvedeno 27. 11., čeka SQL i test**) | `Done/37-13_Sprint_Ponovna_voznja_Favoriti.md` | novo – 27. 11. | – |
| 38 | Procjena spremnosti za zatvoreni online test (žuto: 6 blokada – plan dana, SQL, poddomena + Worker, Edge Function, e-pošta, ručni prolaz) | `Done/38_Procjena_spremnosti_zatvoreni_test.md` | 27. 11. | – |
| 40 | Automatsko osvježavanje na novu verziju: provjera `version.json` (povratak u prvi plan, svakih 15 min), tiho osvježavanje samo na sigurnom prikazu, nikad usred vožnje / duela / prijave / plaćanja / uređivanja; bez service workera (**potvrđeno i izvedeno 27. 11., čeka build + deploy i test**) | `Done/40_Sprint_Automatsko_osvjezavanje.md` | novo – 27. 11. (povod 39b) | – |
| 44 | **Višejezičnost – temelj s jednim jezikom (de-DE)**: jezik sučelja i igra odvojeni od korijena (igra, admin, editor), `/de/`, poddomene kao preusmjeravanje, jezični paketi po odabiru, pseudo-jezik `xx`, poruke iz baze kao kodovi, zona iz igre, skripte po igri(**dokument 28. 11., čeka znak; redoslijed 44 → 45 → 43**) | `44_Sprint_Visejezicnost_temelj.md` | novo – 28. 11. | – |
| 45 | **Admin aplikacija** – jednostavna i jasna kao igra, struktura po zadacima (Heute, Antworten, Spieler, Inhalte, Partner, Zahlen, Regeln, System), isti izgled kao igra, faze 45a/45b/45c (uloge); makete na odobrenje prije gradnje (**dokument 28. 11., čeka znak**) | `45_Sprint_Admin_aplikacija.md` | novo – 28. 11. | – |
| 43 | **Weiche** – duel točno/netočno (90 s, −5 s za grešku) + zajednički početak oba duela (protivnik → 3 od 9 područja → skretnica Klassisch/Weiche), uvijek asinkrono (**dokument 28. 11., čeka znak; izvodi Claude Code**). Strateške odluke istog dana: `../AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md` | `43_Sprint_Weiche_Duell.md` | novo – 28. 11. | – |
| 33 | Test s pravim ljudima i njemački tekstovi | `33_Sprint_Test_s_ljudima_i_njemacki.md` | 21b | – |
| 34 | Završna UX korekcija i odluka „ide / ne ide“ | `34_Sprint_Zavrsna_UX_korekcija.md` | novo (u ChatGPT-ovoj reviziji: 32) | – |
| 35 | SEO, privatnost, sigurnost i operativa | `35_Sprint_SEO_Privatnost_Operativa.md` | 07 | – |
| 36 | Migracija, QA i lansiranje | `36_Sprint_Migracija_QA_Lansiranje.md` | 08 | – |

- 83 nalaza procjene su u Sprintovima 25–32, svaki točno jednom. Izvan sprintova (4): F3 (što pretplata nudi – odgođeno), E5 (nestaje s testnim
  pitanjima), H2 (brzina – Sprint 50), M4 (primjeri u Regio pitanjima – za autore pitanja).
- Novi dokumenti spajaju Claudeovu procjenu, ChatGPT-ovu reviziju i odluke Kresimira. Što je iz revizije, u svakom je dokumentu u odjeljku
  „Dopune iz revizije“ i vrijedi kao **prijedlog** dok Kresimir ne odluči; otvorena pitanja su na kraju dokumenta.
- ChatGPT-ovi sprintovi 32–36 iz prve verzije (pisani bez uvida u procjenu) nisu preuzeti – ChatGPT ih je u reviziji sam povukao.
- U gotovim i arhiviranim dokumentima brojevi sprintova i putanje ostaju **stari**.
- **Stanje 28. 11. 2026:** igra je od 27. 11. online na `https://test.wieweit.com` (zatvoreni test, dev Supabase). 37 … 37-13, 38, 39, 39b i 40 izvedeni,
  svi SQL-ovi izvršeni, build + deploy napravljeni – dokumenti premješteni u `Done/`; preostale točke testnih lista iz tih dokumenata
  provjeravaju se kroz `41_Testplan_Zatvoreni_test.md`, nalazi u `42_Dnevnik_testa.md` (ulaz za Sprint 49). Zaglavlje, navigacija i čipovi
  igre i Workera iz jednog izvora `web/app/kopf.css` (37-11c/d, riješeno 27. 11.). U korijenu otvoreno: 25-0 dio B (Apple), 33–36.
- Sprintovi 25–32 izvršeni i istestirani (Kresimir, 25. 11. 2026), dokumenti u `Done/`. **Stanje 27. 11. 2026:** 37 … 37-04 testirani; 37-05 … 37-09 izvedeni, SQL izvršen – testovi u tijeku; zatim 33.

## Gotovi sprintovi – izvorni redoslijed (mapa `Done/`)

1. [00 — Glavni plan](Done/00_MASTERPLAN_Tagesdreieck_Reisen_Fahrtenbuch.md)
2. [01 — Tagesdreieck: tri stanice dnevno](Done/01_Sprint_Tagesdreieck_3_Stanice.md)
3. [02 — Identitet i prva službena vožnja](Done/02_Sprint_Backend_Identitet_Prva_Sluzbena_Voznja.md)
4. [03 — Odgovori, moderacija, preračun i live podaci](Done/03_Sprint_Odgovori_Moderacija_Preracun_Live.md)
5. [04 — Reisen, jučerašnji dan i glasanje](Done/04_Sprint_Reisen_Jucerasnji_Dan_Glasanje.md)
6. [05 — Javne stranice stanica](Done/05_Sprint_Stanice_Stranice_Statistike.md)
7. [06 — Meine Fahrtenbuch i pretplata](Done/06_Sprint_Meine_Fahrtenbuch_Pretplata.md)
8. [07 — SEO, privatnost, sigurnost i operativa](Arhive-Not-Done/07_Sprint_SEO_Privatnost_Operativa.md) → novi **Sprint 35**
9. [08 — Migracija, QA i lansiranje](Arhive-Not-Done/08_Sprint_Migracija_QA_Lansiranje.md) → novi **Sprint 36**
10. [09 — Editor-aplikacija](Done/09_Editor_Aplikacija.md)
11. [10 — Regio](Done/10_Regio.md)
12. [11 — Izdanja i objava](Done/11_Izdanja_i_objava.md)
13. [12 — Jedna aplikacija za sve lige](Done/12_Jedna_aplikacija_lige.md)
14. [13 — Pozivnice i privatne lige](Done/13_Pozivnice_i_lige.md)
15. [14 — UX pregled](Done/14_UX_pregled.md)
16. [15 — Sprint UX: račun, početni zaslon, Freundesliga](Done/15_Sprint_UX_Konto_Freundesliga.md)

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
| 21 VAŽNO: procjena UI/UX | ✅ procjena izvedena 23. 11. (Claude, tri kruga u pregledniku): 87 nalaza, ocjena prema zlatnim pravilima, zlatno pravilo 1.7 (tekst), prijedlozi sprintova 25–31 – sve u mapi `Arhive-Not-Done/Sprint21 - prva kontrola/`; Sprint 25 čeka Kresimirov znak | 23. 11. 2026 |
| 24 Zvuk | ✅ izveden 23. 11. (Claude, tsc): 17 generiranih zvukova (`web/public/klang/`, generator `tools/klang_erzeugen.py`), `lib/klang.ts` (Web Audio), 🔊/🔇 u zaglavlju i Mehr; vozilo / Signalstörung, cilj, radar, Erfolg, duel (otkucaji, točno/netočno, pobjeda/poraz) – bez migracije i deploya; čeka test (lista u `24_…`, odj. 4) | 23. 11. 2026 |
| 23 Sponzori na vozilima | ✅ izveden 23. 11. (Claude, tsc + SQL lokalno 33 provjere): mjesto = vozilo u ligi, logo + „Anzeige“ nakon odgovora / Tagesbilanz / legenda / Fahrtenbuch, „Dein Logo hier?“, knjiga zakupa koja se nikad ne briše (povijest ostaje), prikazi iz vožnji i klikovi, admin izvještaj + ponuda mjesta; `content/sponsoren.yaml` → `npm run supabase:sponsoren` – migracija i `supabase:sponsoren` gotovi 23. 11.; čeka test (lista u `23_…`, odj. 4) | 23. 11. 2026 |
| 22 Statistika i Mediadaten | ✅ izveden 23. 11. (Claude, tsc + SQL lokalno 32 provjere): admin „Statistik“ (dan / tjedan / mjesec, povratak D1/D7/D30, igre, CSV, ispis u PDF), noćni snimak `statistik_tag`, Cloudflare Web Analytics pripremljen (token prazan) – migracije izvršene 23. 11.; čeka test (lista u `22_…`, odj. 10) | 23. 11. 2026 |

**Kresimir 23. 11. 2026: svi gotovi sprintovi (01–18) istestirani** – oznake „čeka test / migraciju“ u retcima iznad su time zastarjele; otvoren je samo Sprint 19 Duell (19b + 19c ugrađeni 23. 11. – čeka test).

**Kresimir 23. 11. 2026 (17:52): sprintovi 20, 22, 23 i 24 uzeti su kao istestirani** – svi sprintovi 01–06, 09–20 i 22–24 su u mapi `Done/`; dokument 21 (zlatna pravila) je u `KORIJEN-Sprint-21/`. Putanje u tablici iznad su iz vremena izvedbe.

**Kresimir 27. 11. 2026: sve migracije do `20261127150000_sprint37_09_partner.sql` izvršene, deploy `fahrt` i `npm run supabase:duell` (25–32) napravljeni.** Duel-pitanja se još izrađuju (možda i ~40.000); u bazi zasad 52 testna.

Redoslijed i otvorena pitanja: `PLAN_sljedeci_sprintovi.md`; ideja o modelu besplatno + sponzori: `IDEJA_besplatno_sponzori.md`.

Detalji provedbe su na kraju svakog sprint dokumenta (odjeljak „Stanje provedbe“). Tekuće stanje cijelog projekta: projektni dokument `claude/wieweit-stanje.md` i `B_App/CLAUDE.md`.
