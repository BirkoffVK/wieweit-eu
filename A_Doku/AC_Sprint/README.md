# Sprint dokumentacija — Wie Weit?

Ovaj direktorij definira prijelaz prototipa **Wie Weit?** iz dnevne igre sa šest ponuđenih stanica u portal putovanja zasnovan na **tri istaknute stanice dnevno**, službenoj dnevnoj vožnji, javnim stranicama putovanja i stanica te privatnom proizvodu **Meine Fahrtenbuch**.

## Kako je mapa složena (od 23. 11. 2026)

| Mapa | Što je unutra |
|---|---|
| korijen `AC_Sprint/` | **samo ono na čemu se sada radi** (pospremljeno 12. 12. 2026): mape `Sprint-82/` … `Sprint-88/` (ikone kategorija i nova verzija), `IDEJA_…`, aktualni `NASTAVAK_2026-12-13.md` i ovaj README |
| `ZZ_kasnije/` | sprintovi koji čekaju duže vremena (premješteni 12. 12. 2026): 41 / 42 zatvoreni test, 43 Apple, 47 Weiche, 48–51 test i lansiranje, 56 sučelje, 61 – ostaje 61-07, 63 – ostaje 63-07, 65-08 ručni prolaz hr/en, 71 – ostaje 71-05 |
| `Done/` | završeni sprintovi: 00 (glavni plan), 01–06, 09–20, 22–32 (25–32 premješteni 25. 11. 2026); 37, 37a, 37-01 … 37-13, 38, 39, 39b, 40 (premješteni 28. 11. 2026 – izvedeni, SQL i deploy gotovi, ostatak testova ide kroz zatvoreni test 41/42); 44, 45, 45-02c2, 52 (+ `project_lernmodus_koncept.md`, `sprint_52-01_ostali_jezici_liste.md`), 53, 54, 58, 59, 60, 62, stari `NASTAVAK_…` (2.–4. 12.), `PLAN_Duell_Spil_i_Sifre.md`, `PLAN_Skaliranje.md`, `PLAN_sljedeci_sprintovi.md`, `PROMPT_nastavak_duell_master.md` (premješteni 5. 12. 2026); 64, 65 (bez 65-08), 67, 68, 70, `NASTAVAK_2026-12-05/06` (premješteni 7. 12. 2026); `NASTAVAK_2026-12-08` (premješten 9. 12. 2026), `NASTAVAK_2026-12-10` (premješten 10. 12. 2026); 57 i mape `Sprint-72/` … `Sprint-86/`, `Sprint-89/` (premješteni 12. 12. 2026 – izvedeni i deployani; ostaci u „Ostaci iz zatvorenih sprintova“ niže); `Sprint-90/` (premješten 14. 12. 2026 – izveden i deployan); `Sprint-91/` (premješten 15. 12. 2026 – duel bez traženja, red čekanja; izveden i deployan); `Sprint-92/` (premješten 15. 12. 2026 – razlikovna riječ, članovi, nastavci, pismo, kurz + falsch; izveden i deployan); `Sprint-88/` (premješten 15. 12. 2026 – onboarding i sustav čarobnjaka; izveden, deployan, provjeren) |
| `KORIJEN-Sprint-21/` | dokumenti koji vrijede stalno: zlatna pravila UI/UX (`21_Sprint_VAZNO_UI_UX_procjena.md`) i dva prompta za duel-pitanja (`19a_Prompt_V9_…`) |
| `Arhive-Not-Done/` | neizvršeni nacrti kao izvorni materijal: mapa `Sprint21 - prva kontrola/` (procjena, 87 nalaza, odluke, snimke, stari nacrti 25–31, ChatGPT-ova revizija) te stari 07 i 08; 46 (editor kao lokalni alat – zamijenjen Sprintom 71, 7. 12. 2026); `SPRINT-52-01-Grok/` (Grokove liste riječi – odbačene) |
| `_tmp/` | kopije prije izmjena – ništa se ne briše |

**Podsprintovi (odluka Kresimira 25. 11. 2026):** novi posao uz postojeći sprint dobiva broj tog sprinta + „-01“, „-02“ …
(npr. `37-01_Sprint_Duell_Statistik.md`), da brojevi sprintova ostanu pod kontrolom.

## Sprintovi koji slijede – nova numeracija (odluka Kresimira 28. 11. 2026)

Svi nedovršeni sprintovi prenumerirani po novom redoslijedu; podsprintovi imaju jedinstven broj (npr. 45-01). **Sve izvodi Claude Code u VS Codeu**;
Claude u projektu piše sprint dokumente i vodi stanje. Zatvoreni test (`41_Testplan_Zatvoreni_test.md`, `42_Dnevnik_testa.md`) **čeka (odluka Kresimira 28. 11. 2026): test i dnevnik rade se kad budu gotove sve izmjene koje slijede (44 …)**. Aktualni koraci: **`NASTAVAK_2026-12-13.md`** (12. 12.: Sprint 87-02…05, 87-08 i 90-01…06, 90-17 izvedeni, deployano 13. 12.).

### Otvoreno – stanje 12. 12. 2026 (u korijenu 82–88 = nova verzija; ostalo čeka duže → `ZZ_kasnije/`)

Sprintovi 57, 72–86 i 89 izvedeni su i deployani i nalaze se u `Done/`. Nijedan SQL ne čeka izvođenje (`supabase/migrations/` prazan osim `Done/`).

| # | Sprint | Dokument | Stanje |
|---|---|---|---|
| 87 | Interrail - 87-01 razrada: Vožnja na tri razine (zajedničko 152 pitanja 1:1 - Interrail 27 regija - lokalno) | `Sprint-87/87_Koncept_Interrail.md`, `Sprint-87/87-01_Koncept_Voznja_tri_razine.md`, `Sprint-87/87-01a_Interrail_popis_regija.md` (27 regija, dogovoreno) | plan `Sprint-87/87_Plan_podsprintova.md`; **87-02 … 87-05 i 87-08 izvedeni 12. 12.** (razina pitanja, 27 IR regija + admin Igre › Interrail, obrisi dijelova, čarobnjak IR karte, zajednička vožnja: razina igre + dnevni plan) – čeka deploy Edgea i admina; sljedeće 87-06 (Kresimir: karta IR-DACH) |
| 88 | ~~Novi onboarding~~ ✅ zatvoren 15. 12. 2026 | `Done/Sprint-88/88_Sprint_Onboarding.md` | izveden i deployan |
| 92 | Prepoznavanje unosa za sve jezike: razlikovna riječ („Garda“ → „Meinst du Lago di Garda?“), članovi/veznici, nastavci, pismo (latinica ↔ ćirilica/grčki/armenski/gruzijski), lista `kurz` i `falsch` | `Sprint-92/92_Sprint_Razlikovna_rijec.md` | dogovoreno 15. 12. (O1–O12) – izvodi Claude Code u VS Codeu |
| 63 | Jedinstvene šifre sadržaja, prijevod iz admina | `ZZ_kasnije/63_Sprint_Jedinstvene_sifre_sadrzaja.md` | ostaje **63-07**: testni podaci iznova i pregled |
| 61 | Paketi pitanja i trase dana | `ZZ_kasnije/61_Sprint_Paketi_pitanja_i_trase.md` | ostaje **61-07** – zajednički pregled statistika i ispravci (uz 63-07) |
| 71 | Editor u adminu | `ZZ_kasnije/71_Sprint_Editor_u_adminu.md` | ostaje **71-05** uvoz klasifikacije K1–K6, stari editor u `_arhiva` |
| 65-08 | Ručni prolaz kroz igru na hr-HR i en-GB | `ZZ_kasnije/65-08_Prolaz_hr_en.md` | ručni prolaz otvoren (Kresimir) |
| 47 | Weiche (duel točno/netočno) + zajednički početak duela | `Sprint-85/47_Sprint_Weiche_Duell.md` | osnova Sprinta 85 (premješteno u Sprint-85/) – izvedeno kroz 85 |
| 56 | Sučelje glavne igre po zlatnim pravilima | `ZZ_kasnije/56_Sprint_Sucelje_zlatna_pravila.md` | 56-01 … 56-05 izvedeni; Statistik / Freunde / Duell po snimkama nakon objave |
| 43 | Prijava s Appleom | `ZZ_kasnije/43_Sprint_Prijava_Apple.md` | čeka Appleovo odobrenje |
| 41 / 42 | Zatvoreni test i dnevnik testa | `ZZ_kasnije/41_Testplan_Zatvoreni_test.md`, `ZZ_kasnije/42_Dnevnik_testa.md` | kad budu gotove izmjene koje slijede |
| 48 | Test s pravim ljudima i njemački tekstovi | `ZZ_kasnije/48_Sprint_Test_s_ljudima_i_njemacki.md` | – |
| 49 | Završna UX korekcija i odluka „ide / ne ide“ | `ZZ_kasnije/49_Sprint_Zavrsna_UX_korekcija.md` | – |
| 50 | SEO, privatnost, sigurnost i operativa (+ otvorene pravne točke iz 45-02c2) | `ZZ_kasnije/50_Sprint_SEO_Privatnost_Operativa.md` | – |
| 51 | Migracija, QA i lansiranje | `ZZ_kasnije/51_Sprint_Migracija_QA_Lansiranje.md` | – |

### Ostaci iz zatvorenih sprintova (12. 12. 2026) – odluke ili „kasnije“, ne zasebni sprint

| Iz | Što | Dokument |
|---|---|---|
| 57 | trajekti nemaju oznaku u bazi ni na karti | `Done/57_Sprint_Karte_Hrvatska_UK.md` |
| 73 | „Zadnje vožnje“ i brzina admina izmjeriti; „Ganze Strecke“ bez cilja (odluka); Stihl u Znanosti, veliko slovo odgovora, pv na kopije pitanja (odluke); rod u es / it / fr nepregledan | `Done/Sprint-73/73_Sprint_Ispravci_nakon_pregleda.md` (odjeljak „Otvoreno nakon izvedbe“) |
| 74 | Mreža → Prijevod; Zaliha (pregled stanja) preurediti | `Done/Sprint-74/74_Sprint_Izdanja_i_plan_igre.md` |
| 75 | izvještaj partnera po skupini; javne stranice zovu `sponsoren(igra)` = glavna skupina; Editor › Duel odobrenje po pitanju; Lernen bs/sr → hr (odluka) | `Done/Sprint-75/75_Sprint_Sadrzaj_po_ciljnoj_skupini.md` |
| 77 | ljestvica po karti (svi jezici zajedno) | `Done/Sprint-77/77_Sprint_Cista_baza_i_sifre.md` |
| 79 | tempo „po dionici“ – čeka odluku | `Done/Sprint-79/79_Sprint_Carobnjaci_bez_Claudea.md` |
| 81 | CH dani nanovo + prvi test igre s više jezika; zavičaj RS | `NASTAVAK_2026-12-13.md` |
| 85 | osvježavanje Skretnice nakon promjene izdanja duela – gumb u adminu (Izdanja › Weiche), noćni posao po potrebi | `Done/Sprint-85/85_Sprint_Skretnica.md` |
| 86 | kontrast pozadine provjeriti na uređaju;  | `Done/Sprint-86/86_Sprint_Izgled_pozadine.md` |
| 90 | pregled svih prikaza (320 / 375 / 430 px i računalo, svijetlo i tamno, hr / de / en + Švicarska); nekorišteni ključevi teksta (popis, brisanje samo uz Kresimira) | `Done/Sprint-90/90_Sprint_Sucelje_prije_onboardinga.md` (90-16) |


### Završeno (u `Done/`, premješteno 5., 7. i 12. 12. 2026)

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
| 57 | Karte Hrvatska i UK | `Done/57_Sprint_Karte_Hrvatska_UK.md` | ✅ hr i gb aktivne, 57-11 deployan |
| 72 / 73 | UI/UX pregled i ispravci | `Done/Sprint-72/`, `Done/Sprint-73/` | ✅ izvedeni 8. 12., deployani |
| 74 | Izdanja i plan igre | `Done/Sprint-74/` | ✅ 74-01 … 74-07 (hr-HR igra radi) |
| 75 | Sadržaj po ciljnoj skupini | `Done/Sprint-75/` | ✅ 75-01 … 75-06 deployani |
| 76 | Prijevod duela po ciljnoj skupini | `Done/Sprint-76/` | ✅ sve skupine u bazi; dorade radi druga sesija |
| 77 | Čista baza i vlastite šifre | `Done/Sprint-77/` | ✅ 10. 12. |
| 78 | Sadržaj bez builda + admin čarobnjaci | `Done/Sprint-78/` | ✅ 10. 12., objavljen |
| 79 | Čarobnjaci bez Claudea | `Done/Sprint-79/` | ✅ deployan |
| 80 | Oznake jezika 2–3 slova, ch → chd | `Done/Sprint-80/` | ✅ 11. 12.; 80-04 zamijenio Sprint 81 |
| 81 | Švicarska na tri jezika (chd / chf / chi) i ostatak | `Done/Sprint-81/` | ✅ deployan 12. 12. |
| 82 | Vlastite ikone kategorija (33, bez emojija) | `Done/Sprint-82/` | ✅ 12. 12., deployan |
| 83 | Reisen u Putnik, 4 gumba u navigaciji | `Done/Sprint-83/` | ✅ 12. 12., deployan |
| 84 | Jezik slijedi zemlju (+ 84-04 upozorenje u adminu) | `Done/Sprint-84/` | ✅ 12. 12., deployan |
| 85 | Skretnica (Weiche): 9 područja, poseban Elo, Erfolgi, statistika | `Done/Sprint-85/` (osnova `47_…`) | ✅ 12. 12., deployan |
| 86 | Pozadine u bojama zemlje (D: mreža, trasa dana, 128 krajolika), i na stranicama Workera | `Done/Sprint-86/` | ✅ 12. 12., deployan |
| 89 | Zastave u zaglavlju (sve zemlje, font zastava za Windows), „Moje igre“ na vrhu Putnika, zadane tri igre, tanja trasa | `Done/Sprint-89/` | ✅ 12. 12., deployan |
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
