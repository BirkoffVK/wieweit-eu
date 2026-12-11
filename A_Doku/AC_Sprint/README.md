# Sprint dokumentacija — Wie Weit?

Ovaj direktorij definira prijelaz prototipa **Wie Weit?** iz dnevne igre sa šest ponuđenih stanica u portal putovanja zasnovan na **tri istaknute stanice dnevno**, službenoj dnevnoj vožnji, javnim stranicama putovanja i stanica te privatnom proizvodu **Meine Fahrtenbuch**.

## Kako je mapa složena (od 23. 11. 2026)

| Mapa | Što je unutra |
|---|---|
| korijen `AC_Sprint/` | **samo ono što još treba napraviti** (pospremljeno 10. 12. 2026): otvoreni sprintovi (43, 47–51, 56, 57, 61 – ostaje 61-07, 63 – ostaje 63-07, 65-08 ručni prolaz hr/en, 71 – ostaje 71-05), mape `Sprint-72/` i `Sprint-73/` (izvedeno, čeka deploy i provjeru → zatim `Done/`), `Sprint-74/`, `Sprint-75/`, `Sprint-76/`, `Sprint-77/`, `Sprint-78/` (izveden i objavljen 10. 12.), `Sprint-79/` (izveden 10. 12., čeka deploy), `Sprint-80/` (chd, oznake 2–3 slova – izveden 11. 12.), `Sprint-81/` (Švicarska na 3 jezika i ostatak – izveden 11. 12., čeka deploy), zatvoreni test (`41_Testplan_Zatvoreni_test.md`, `42_Dnevnik_testa.md`), `IDEJA_…`, aktualni `NASTAVAK_2026-12-12.md` i ovaj README |
| `Done/` | završeni sprintovi: 00 (glavni plan), 01–06, 09–20, 22–32 (25–32 premješteni 25. 11. 2026); 37, 37a, 37-01 … 37-13, 38, 39, 39b, 40 (premješteni 28. 11. 2026 – izvedeni, SQL i deploy gotovi, ostatak testova ide kroz zatvoreni test 41/42); 44, 45, 45-02c2, 52 (+ `project_lernmodus_koncept.md`, `sprint_52-01_ostali_jezici_liste.md`), 53, 54, 58, 59, 60, 62, stari `NASTAVAK_…` (2.–4. 12.), `PLAN_Duell_Spil_i_Sifre.md`, `PLAN_Skaliranje.md`, `PLAN_sljedeci_sprintovi.md`, `PROMPT_nastavak_duell_master.md` (premješteni 5. 12. 2026); 64, 65 (bez 65-08), 67, 68, 70, `NASTAVAK_2026-12-05/06` (premješteni 7. 12. 2026); `NASTAVAK_2026-12-08` (premješten 9. 12. 2026), `NASTAVAK_2026-12-10` (premješten 10. 12. 2026) |
| `KORIJEN-Sprint-21/` | dokumenti koji vrijede stalno: zlatna pravila UI/UX (`21_Sprint_VAZNO_UI_UX_procjena.md`) i dva prompta za duel-pitanja (`19a_Prompt_V9_…`) |
| `Arhive-Not-Done/` | neizvršeni nacrti kao izvorni materijal: mapa `Sprint21 - prva kontrola/` (procjena, 87 nalaza, odluke, snimke, stari nacrti 25–31, ChatGPT-ova revizija) te stari 07 i 08; 46 (editor kao lokalni alat – zamijenjen Sprintom 71, 7. 12. 2026); `SPRINT-52-01-Grok/` (Grokove liste riječi – odbačene) |
| `_tmp/` | kopije prije izmjena – ništa se ne briše |

**Podsprintovi (odluka Kresimira 25. 11. 2026):** novi posao uz postojeći sprint dobiva broj tog sprinta + „-01“, „-02“ …
(npr. `37-01_Sprint_Duell_Statistik.md`), da brojevi sprintova ostanu pod kontrolom.

## Sprintovi koji slijede – nova numeracija (odluka Kresimira 28. 11. 2026)

Svi nedovršeni sprintovi prenumerirani po novom redoslijedu; podsprintovi imaju jedinstven broj (npr. 45-01). **Sve izvodi Claude Code u VS Codeu**;
Claude u projektu piše sprint dokumente i vodi stanje. Zatvoreni test (`41_Testplan_Zatvoreni_test.md`, `42_Dnevnik_testa.md`) **čeka (odluka Kresimira 28. 11. 2026): test i dnevnik rade se kad budu gotove sve izmjene koje slijede (44 …)**. Aktualni koraci: **`NASTAVAK_2026-12-12.md`** (Sprint 80 i 81 izvedeni 11. 12. 2026).

### Otvoreno (korijen mape)

| # | Sprint | Dokument | Stanje |
|---|---|---|---|
| 78 | Sadržaj bez builda (sav sadržaj u bazi) + admin po poslovima: 9 čarobnjaka (Pokretanje igre, Nova karta, Novi izvor, Novo izdanje, Novi jezik sučelja, Raspored+, Testni podaci, Novi zakup), izbornik 9 grupa, spremnost igre i karte, 89 obrisa država (Natural Earth), satni posao zatvaranja dana | `Sprint-78/78_Sprint_Admin_carobnjaci.md`, `Sprint-78/78-00_Sadrzaj_bez_builda_popis.md` | ✅ izveden 10. 12.; deploy igra, Worker, Edge, admin 10. 12.; poslovi uključeni |
| 79 | Čarobnjaci bez Claudea: kolodvori i veze (GeoNames + Wikidata), nazivi, tekstovi i slike kolodvora, prilagodba izvora (T/R/A/N/X), sučelje, nova pitanja, zavičaj – AI samo kao prompt za kopiranje | `Sprint-79/79_Sprint_Carobnjaci_bez_Claudea.md` | ✅ izveden 10. 12.; čeka deploy Edge + admin |
| 77 | Čista baza i vlastite šifre: karta (`HR`) · jezik (`hr`) · igra (`IG001-K-HR-L-hr`) · ruta (`HR-R00042`) · paket (`hr-P00017`) · raspored; duel ed_01 u datoteke, reset baze, ostaci razvoja, admin | `Sprint-77/77_Sprint_Cista_baza_i_sifre.md` (+ 77-01 … 77-10) | nacrt 10. 12. – čeka pregled i otvorene odluke O1–O6 |
| 72 | UI/UX pregled igre i admina (7. 12.), ponovljeni pregledi 8. 12., 179 snimki | `Sprint-72/72_Sprint_UI_UX_pregled_test_i_admin.md` | svih 12 podsprintova izvedeno 8. 12., SQL izveden; čeka build/deploy i provjeru → `Done/` |
| 73 | Ispravci nakon ponovljenog pregleda (73-01 … 73-11) | `Sprint-73/73_Sprint_Ispravci_nakon_pregleda.md` | svih 11 izvedeno 8. 12., SQL izveden; čeka deploy; otvorene odluke u odjeljku „Otvoreno nakon izvedbe“ |
| 74 | Izdanja i plan igre (status izdanja po skupini, pitanja dana po skupini, čarobnjak Plan pitanja, Rute s kartom) | `Sprint-74/74_Sprint_Izdanja_i_plan_igre.md` | 74-01 … 74-06 izvedeni i deployani 8./9. 12.; ostaje **74-07** pokretanje hr-HR |
| 75 | Sadržaj po ciljnoj skupini igrača (duel, sponzori, Erfolgi u Batchu) | `Sprint-75/75_Sprint_Sadrzaj_po_ciljnoj_skupini.md` | 75-01 … 75-06 izvedeni 9. 12. – čeka deploy (fahrt, igra, Worker, admin) i test; ostaci 75-06 kasnije |
| 76 | Prijevod duel-pitanja ed_02 po ciljnoj skupini (Anthropic Batch API: Haiku + Sonnet pregled) – de-AT, de-CH, sr-RS (latinica), bs-BA; engleski kasnije | `Sprint-76/76_Sprint_Prijevod_duela_po_skupini.md` | 76-01 ✅ 9. 12. (47.296 pitanja u bazi, neaktivni, ≈ 27 $); otvoreno 76-02 … 76-11 (hrvatske riječi, geografija/Katalog skupine, uključivanje, uzorak, ćirilica, en-US/CA/AU); **batch samo uz dogovor** |
| 63 | Jedinstvene šifre sadržaja (isti broj pitanja i odgovora u svakom jeziku), dodjela šifri novim odgovorima, prijevod iz admina (Übersetzung › Batch / Einzeln – Katalog, Duel, Lernen) | `63_Sprint_Jedinstvene_sifre_sadrzaja.md` | 63-01 … 63-06d izvedeni 5. 12.; **63-07a** (status prijevoda u Fragen) napisan; ostaje 63-07: testni podaci iznova i pregled |
| 61 | Paketi pitanja i trase dana u bazi, generator i testni podaci iz admina | `61_Sprint_Paketi_pitanja_i_trase.md` | 61-01 … 61-06 ✅ 4. 12.; ostaje **61-07** – zajednički pregled statistika i ispravci (uz pregled 63-07) |
| 71 | Editor u adminu (zamjenjuje nacrt 46) | `71_Sprint_Editor_u_adminu.md` | 71-01 … 71-04b izvedeni 7. 12.; ostaje **71-05** uvoz klasifikacije K1–K6, stari editor u `_arhiva` |
| 65-08 | Ručni prolaz kroz igru na hr-HR i en-GB (zadnji korak Sprinta 65) | `65-08_Prolaz_hr_en.md` | automatska provjera 6. 12.; ručni prolaz otvoren |
| 57 | Karte za Hrvatsku pa UK – nove glavne igre `hr` i `gb` | `57_Sprint_Karte_Hrvatska_UK.md` | 57-01 … 57-10 izvedeni 9. 12. – **hr i gb aktivne**, Hrvatska radi u igri; **57-11** čeka deploy (fahrt + admin); test UK karte |
| 47 | Weiche (duel točno/netočno) + zajednički početak duela (3 područja na startu, igra bez prekida, uvijek asinkrono) | `47_Sprint_Weiche_Duell.md` | sve odluke donesene; čeka znak Kresimira |
| 56 | Sučelje glavne igre po zlatnim pravilima | `56_Sprint_Sucelje_zlatna_pravila.md` | 56-01 … 56-05 izvedeni 2./3. 12.; Statistik / Freunde / Duell po snimkama nakon objave |
| 43 | Prijava s Appleom | `43_Sprint_Prijava_Apple.md` | čeka Appleovo odobrenje |
| 41 / 42 | Zatvoreni test i dnevnik testa | `41_Testplan_Zatvoreni_test.md`, `42_Dnevnik_testa.md` | kad budu gotove izmjene koje slijede |
| 48 | Test s pravim ljudima i njemački tekstovi | `48_Sprint_Test_s_ljudima_i_njemacki.md` | – |
| 49 | Završna UX korekcija i odluka „ide / ne ide“ | `49_Sprint_Zavrsna_UX_korekcija.md` | – |
| 50 | SEO, privatnost, sigurnost i operativa (+ otvorene pravne točke iz 45-02c2) | `50_Sprint_SEO_Privatnost_Operativa.md` | – |
| 51 | Migracija, QA i lansiranje | `51_Sprint_Migracija_QA_Lansiranje.md` | – |

### Završeno (u `Done/`, premješteno 5. i 7. 12. 2026)

| # | Sprint | Dokument | Stanje |
|---|---|---|---|
| 43-01 | Igra, Worker, admin i skripte na `https://auth.wieweit.com` | `Done/43-01_Sprint_Supabase_adresa_auth.md` | ✅ 28. 11. |
| 44 | Višejezičnost – temelj (jezik sučelja ≠ igra) | `Done/44_Sprint_Visejezicnost_temelj.md` | ✅ 29. 11. |
| 45 | Admin aplikacija (admin.wieweit.com) | `Done/45_Sprint_Admin_aplikacija.md`, `Done/45-02c2_Blokada_Brisanje_Pravila.md` | ✅ objavljen 1. 12.; sitnice (ispis / CSV partnera, `admin_fahrscheine`) kad zatrebaju; pravne točke → 50 |
| 52 | Mod za učenje jezika (Lernen) | `Done/52_Sprint_Mod_Ucenja_Jezika.md` | ✅ objavljen 1. 12., sadržaj de/hr/en u bazi; novi jezici preko admina (63-06d) |
| 53 | Nadopuna pitanja za vožnje (Katalog e01) | `Done/53_Sprint_Nadopuna_pitanja_voznji.md` | ✅ ušlo u Katalog u bazi (59) |
| 54 | Prostorna pripadnost pitanja | `Done/54_Sprint_Prostorna_pripadnost_pitanja.md` | ✅ klasifikacija; 23 nova pitanja = e02 (59-02) |
| 58 | Kraj vožnje otvara Fahrtenbuch | `Done/58_Sprint_Kraj_voznje_Fahrtenbuch.md` | ✅ 2. 12. |
| 59 | Katalog pitanja u bazi (e01 + e02) | `Done/59_Sprint_Katalog_u_bazi.md` | ✅ 4. 12. |
| 60 | Vožnja dana „Vozi od“ | `Done/60_Sprint_Voznja_dana_Von.md` | ✅ 4. 12. (stari podaci obrisani, Regio uklonjen) |
| 62 | Jezik sadržaja, admin Inhalte › Fragen | `Done/62_Sprint_Jezik_sadrzaja_admin.md` | ✅ 4. 12.; otvoreno prešlo u 63 |
| 64 | Supabase kao jedini izvor istine – ostatak datoteka iz builda | `Done/64_Sprint_Supabase_jedini_izvor.md` | ✅ premješten 7. 12. |
| 65 | Sve na jeziku igrača | `Done/65_Sprint_Sve_na_jeziku_igraca.md` | ✅ premješten 7. 12.; ostaje ručni prolaz `65-08_Prolaz_hr_en.md` (korijen) |
| 67 | Odgovori otvoreni odmah, 3 najčešća, „Odgovori dana“ u adminu | `Done/67_Sprint_Odgovori_otvoreni.md` | ✅ 6. 12. |
| 68 | Statistika odgovora po jeziku sadržaja | `Done/68_Sprint_Statistika_po_jeziku.md` | ✅ 6. 12. |
| 70 | Generator po ciljnoj skupini | `Done/70_Sprint_Generator_zielgruppe.md` | ✅ 7. 12. |
| 46 | Editor aplikacija (lokalni alat) | `Arhive-Not-Done/46_Sprint_Editor_aplikacija.md` | zamijenjen Sprintom 71 (7. 12.) – u `Arhive-Not-Done/` |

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
| 44 | **Višejezičnost – temelj s jednim jezikom (de-DE)**: jezik sučelja i igra odvojeni od korijena (igra, admin, editor), `/de/`, poddomene kao preusmjeravanje, jezični paketi po odabiru, pseudo-jezik `xx`, poruke iz baze kao kodovi, zona iz igre, skripte po igri(**dokument 28. 11., čeka znak; redoslijed 44 → 45 → 43**) | `Done/44_Sprint_Visejezicnost_temelj.md` | novo – 28. 11. | – |
| 45 | **Admin aplikacija** – jednostavna i jasna kao igra, struktura po zadacima (Heute, Antworten, Spieler, Inhalte, Partner, Zahlen, Regeln, System), isti izgled kao igra, faze 45a/45b/45c (uloge); makete na odobrenje prije gradnje (**dokument 28. 11., čeka znak**) | `Done/45_Sprint_Admin_aplikacija.md` | novo – 28. 11. | – |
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

Redoslijed i otvorena pitanja: `Done/PLAN_sljedeci_sprintovi.md`; ideja o modelu besplatno + sponzori: `IDEJA_besplatno_sponzori.md`.

Detalji provedbe su na kraju svakog sprint dokumenta (odjeljak „Stanje provedbe“). Tekuće stanje cijelog projekta: projektni dokument `claude/wieweit-stanje.md` i `B_App/CLAUDE.md`.
