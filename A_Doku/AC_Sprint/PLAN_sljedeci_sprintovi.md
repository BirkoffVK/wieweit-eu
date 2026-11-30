# Wie weit? – sljedeći sprintovi (popis, 21./22. 11. 2026; ažurirano 23. 11. 2026: redoslijed 22–24; **nova numeracija 25–36** i nove mape; stanje 28. 11. 2026)

> Nastalo u razgovoru s mobitela 21./22. 11. 2026 (projekt na claude.ai), prebačeno na disk 22. 11. 2026.
> Povezano: `IDEJA_besplatno_sponzori.md`.
> **Zlatna pravila UI/UX** (vrijede za svaki sprint): `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md`, odjeljak 1.
> **Mape (23. 11. 2026):** gotovo u `Done/`, neizvršeni nacrti u `Arhive-Not-Done/`, stalni dokumenti u `KORIJEN-Sprint-21/`; u korijenu su sprintovi koji slijede.

## Redoslijed
| # | Sprint | Dokument | Stanje |
|---|---|---|---|
| 16 | Bahnhöfe (stranice kolodvora) | `Done/16_Sprint_Bahnhoefe.md` | ✅ gotov, testiran 22. 11. (deploy: Kresimir) |
| 17 | Reisen (dnevne stranice) | `Done/17_Sprint_Reisen.md` | ✅ gotov, testiran 22. 11. (deploy: Kresimir) |
| 18 | Freundesligen dovršiti (prijatelji = privatne lige) | `Done/18_Sprint_Freundesligen.md` | ✅ gotov, testiran 22. 11. (deploy igre: Kresimir) |
| 19 | Duell | `Done/19_Sprint_Duell.md` | ✅ 23. 11. (cijeli duel odjednom, 20 s, gosti, Revanche / Teilen / poziv u ligu); pitanja: Gemini + ChatGPT QA (prompti `KORIJEN-Sprint-21/19a_Prompt_V9_…`) |
| 20 | Bodovi i postignuća | `Done/20_Sprint_Bodovi_Postignuca.md` | ✅ gotov – uzet kao istestiran (Kresimir 23. 11.) |
| 22 | Statistika i Mediadaten (igrač + cijela igra, za prodaju oglasnog prostora) | `Done/22_Sprint_Statistik_Mediadaten.md` | ✅ gotov – uzet kao istestiran (Kresimir 23. 11.) |
| 23 | Sponzorska mjesta na vozilima (logo, oznaka „Anzeige“, brojanje prikaza) | `Done/23_Sprint_Sponzori_Vozila.md` | ✅ gotov – uzet kao istestiran (Kresimir 23. 11.) |
| 24 | Zvuk | `Done/24_Sprint_Zvuk.md` | ✅ gotov – uzet kao istestiran (Kresimir 23. 11.) |
| 21 | **VAŽNO: cjelovita procjena UI/UX (zlatna pravila)** | pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md`; procjena: `Arhive-Not-Done/Sprint21 - prva kontrola/` (pregled `00_README.md`, izvještaj `01_…`, odluke `02_…`, tekst `03_…`, snimke, ChatGPT-ova revizija) | ✅ procjena gotova 23. 11. (tri kruga, 87 nalaza, jedan težine 4: O1; prema zlatnim pravilima 🟢 4 · 🟡 15 · 🔴 6); ChatGPT-ova revizija pročitana i ugrađena u nove sprint-dokumente kao prijedlozi |
| 25–36 | **Sprintovi koji slijede – nova numeracija (odluka Kresimira 23. 11.)** – tablica ispod | dokumenti u korijenu `AC_Sprint/` | 25–32 ✅ izvedeni 24. 11., testirani 25. 11. (dokumenti u `Done/`); 33–36 slijede |
| 37, 37-01 … 37-04 | Tekstovi iz koda, Duell-statistika, Freunde, kartica igrača, Fahrscheine | `Done/37…` | ✅ testirani 26. 11. |
| 37-05 … 37-13 | Gruppenfahrscheine i prozori, Erfolge i Bahnpunkte, katalog v2 i Andenken, proslava i javna stranica Erfolga, Partner, Statistik igrača (v1, v2), naslovnica (jedan izvor CSS-a `kopf.css`), ponovna vožnja i favoriti | `Done/37-…` | ✅ izvedeni 26./27. 11., svi SQL-ovi i deploy gotovi; ostatak testa kroz zatvoreni test (41/42) – u `Done/` od 28. 11. |
| 38, 39, 39b, 40 | Procjena spremnosti za zatvoreni test, QA sadržaja Kataloga (1439 pitanja uvezeno, plan 60 dana), Testmodus na Androidu, automatsko osvježavanje na novu verziju | `Done/38…40` | ✅ 27. 11. – **igra online na `test.wieweit.com`** |
| 41 / 42 | Testni plan zatvorenog testa (≈ 120 koraka) / dnevnik nalaza (ulaz za Sprint 49) | korijen `AC_Sprint/` | ⏸ čeka (odluka Kresimira 28. 11.): test i dnevnik kad budu gotove sve izmjene koje slijede |
| 43 | Prijava s Appleom (prije 25-0 dio B) | `43_Sprint_Prijava_Apple.md` | Apple Developer plaćen i upisan 28. 11. (nova.rjesenja@gmail.com) – ⏸ čeka Appleovo odobrenje (~48 h) |
| 43-01 | Igra, Worker, admin i skripte na `https://auth.wieweit.com` (Supabase Custom Domain, aktivna 28. 11.) | `Done/43-01_Sprint_Supabase_adresa_auth.md` | ✅ 28. 11. (20:16), prijava Googleom radi |
| 44 | Višejezičnost – temelj s jednim jezikom (de-DE); jezik sučelja ≠ igra u igri, adminu i editoru | `44_Sprint_Visejezicnost_temelj.md` | ✅ **gotov 29. 11.** (svi SQL izvedeni; testovi s 41/42): 44-01 ✅ naziv + jezični paketi + `xx` (build/deploy, testirano) · 44-02 ✅ poruke baze kao kodovi (SQL izveden) · 44-03a/b ✅ zona i igra u bazi, stupci igre u duelima (SQL izveden, provjera OK) · 44-04 ✅ adrese `/de/`, `/` po zapamćenoj igri / jeziku, poddomene-ulazi (deploy, radi) · 44-05 ✅ profil – jezik sučelja, do 3 igre, zastavice (SQL izveden) · 44-06 ✅ admin – jezik i igra, red za pregled po igri (SQL izveden) · 44-07 ✅ skripte i sadržaj po igri (`spielPfade`, `kat_<igra>_…`) · 44-08a ✅ editor: `--spiel`, skripte editora po igri (tekstovi editora → Sprint 46; editor na web + poseban git za pitanja → 46) · 44-09 ✅ tekstovi Erfolga po jeziku u bazi (SQL izveden) · **Sprint 44 kod gotov** – sljedeći 45 (admin aplikacija) – stanje u dokumentu, odj. „Stanje provedbe“ |
| 45 | Admin aplikacija – 4 grupe (Heute · Inhalte · Spieler · Betrieb), uputa; 45-01 osnova · 45-02 Spieler/Bestand/System · 45-03 uloge | `45_Sprint_Admin_aplikacija.md` | 📄 dokument 28. 11.; makete prije gradnje |
| 46 | Editor aplikacija – Katalog, Duell, Weiche; jezici; git za sadržaj | `46_Sprint_Editor_aplikacija.md` | 📄 nacrt 28. 11. |
| 47 | Weiche (duel točno/netočno) + zajednički početak oba duela (prije 43) | `47_Sprint_Weiche_Duell.md` | 📄 dokument 28. 11., odluke donesene |
| – | **Duel-pitanja: špil (brojač „izdano“), omjer težine 40 / 40 / 20, brojač po odgovoru, šifre pitanja, izdanja i poseban git** – prije uvoza 80.000 pitanja; ista logika za Weiche | `PLAN_Duell_Spil_i_Sifre.md` | 📄 plan 30. 11. (odluke Kresimira; koraci D0–D7; ništa izvedeno) |
| 48–51 | Test s ljudima i njemački (prije 33) · završna UX i „ide / ne ide“ (34) · SEO, privatnost, operativa + Google verifikacija (35) · migracija, QA, lansiranje + novi Supabase projekt (36) | `48_…` … `51_…` | – (Supabase Pro i `auth.wieweit.com` ✅ 28. 11. navečer, pomaknuto naprijed) |
| – | Strateške odluke 28. 11.: naziv „WieWeit? – Quiz“, jezici na putanjama + poddomene kao preusmjeravanje, do 3 jezika besplatno, Abo za sve jezike, obiteljski Abo, Google + Apple, Supabase Pro + `auth.wieweit.com`, samo PWA, bez obavijesti | `../AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md` | ✅ odlučeno |
| – | Pretplata, opseg besplatnog/plaćenog | `IDEJA_besplatno_sponzori.md` | odgođeno (odlučiti prije Sprinta 50 – prijedlog); **23. 11.: Regio besplatno uz prijavu** (načelo „ako smo besplatni, onda smo besplatni“) |

### Sprintovi 25–36 (numeracija od 23. 11. – zapis; 25-0 dio B → 43, 33 → 48, 34 → 49, 35 → 50, 36 → 51)
| Novi | Sprint | Dokument | Stari broj | Nalaza |
|---|---|---|---|---|
| 25-0 | **Dodatak:** prijava Googleom (odmah), zatim Appleom (kad bude račun; prije 33) | `25-0_Sprint_Prijava_Google_Apple.md` | novo – odluka 23. 11., bez prenumeriranja | – |
| 25 | Greške, netočni i suvišni tekstovi | `25_Sprint_Greske_i_tekstovi.md` | 25 | 27 |
| 26 | Tok vožnje i duela na mobitelu | `26_Sprint_Tok_na_mobitelu.md` | 26 | 13 |
| 27 | Prvi dolazak | `27_Sprint_Prvi_dolazak.md` | 27 | 4 |
| 28 | Tagesbilanz i „što sad?“ | `28_Sprint_Tagesbilanz_sto_sad.md` | 28 | 8 |
| 29 | Navigacija i struktura | `29_Sprint_Navigacija_i_struktura.md` | 29, prvi dio (29a) | 9 |
| 30 | Duell V2 | `30_Sprint_Duell_V2.md` | 29, drugi dio (29b) | 6 |
| 31 | Pristupačnost i dosljedan izgled | `31_Sprint_Pristupacnost_i_izgled.md` | 30 | 8 |
| 32 | Reisen i Bahnhöfe + ostatak pregleda | `32_Sprint_Reisen_Bahnhoefe_ostatak.md` | 31 | 8 |
| 33 | Test s pravim ljudima i njemački tekstovi | `33_Sprint_Test_s_ljudima_i_njemacki.md` | 21b | – |
| 34 | Završna UX korekcija i odluka „ide / ne ide“ | `34_Sprint_Zavrsna_UX_korekcija.md` | novo (u ChatGPT-ovoj reviziji: 32) | – |
| 35 | SEO, privatnost, sigurnost i operativa | `35_Sprint_SEO_Privatnost_Operativa.md` | 07 | – |
| 36 | Migracija, QA i lansiranje | `36_Sprint_Migracija_QA_Lansiranje.md` | 08 | – |

Redoslijed: 25 → 26 → 27 → 28 → 29 → 30 → 31 → 32 (✅) → 37 … 37-13, 38–40 (✅, umetnuto 25.–27. 11.) → zatvoreni test 41/42 (u tijeku) → **nova numeracija 28. 11.: 43 Apple → 44 višejezičnost → 45 admin (45-01 … 45-03) → 46 editor → 47 Weiche → 48 test s ljudima → 49 završna UX → 50 SEO/privatnost → 51 lansiranje.** Sve izvodi Claude Code u VS Codeu. Javno online tek u 50 / 51.
Izvan sprintova: F3 (pretplata – odgođeno), E5, H2 (brzina – Sprint 50), M4.

## Odluke (zapisane redom; brojevi sprintova u njima su **stari** – 29 = novi 29 + 30, 30 = 31, 31 = 32, 21b = 33, 07 = 35, 08 = 36)
- Odluke Kresimira: 21. 11. (Reisen, Bahnhöfe, Duell, pa lige, pa pretplata); 22. 11. (Bahnhöfe prije Reisena;
  **prijatelji su privatne lige** – nema zasebne liste prijatelja; netko može biti u više privatnih liga; broj članova i
  liga možda ograničiti pretplatom, ali tako da **prosječni igrač ne treba pretplatu**; treba sprint za bodove i
  postignuća; **nakon ovih sprintova nova procjena cijelog UI/UX** po poznatim pravilima – Sprint 21, „VAŽNO“, pravila su
  zlatno pravilo projekta). Freundesligen su preduvjet duela (Sprint 18); mjesto Sprinta 20 je prijedlog Claude.
- Pitanja i odgovori teku paralelno (bez sadržaja nema objave); duel-pitanja radi ChatGPT po formatu iz Sprinta 19.
- Do faze pretplate pravila iz Sprinta 06b ostaju; gdje je pitanje „besplatno ili s Aboom“, ostaviti lako promjenjivo.
- E-pošta samo kad mora (kod za prijavu) – odluka Kresimira 22. 11. 2026.
- **Odluka Kresimira 23. 11. 2026 – redoslijed:** Statistika i Mediadaten → sponzorska mjesta na vozilima → zvuk →
  Sprint 21 (i ispravci svega što nađe) → 07 → 08. **Ne žurimo online:** nema ranije testne verzije na serveru (prijedlog
  Claudea „08a Test-Online“ odbijen); sve se radi lokalno, na internet tek u 07/08. Do tada barem dio duel-pitanja
  verificiran (dva prolaza: Gemini prvi popis, ChatGPT QA – prompti V9).
- **Odluke Kresimira 23. 11. 2026 – Sprint 22:** Mediadaten za sada samo u adminu (javno tek kad se imamo čime
  hvaliti); izvori baza + Cloudflare Web Analytics; statistika za igrača ostaje kakva jest. **Duel-pitanja:** kad
  Kresimir javi da su pitanja u Excelu, ona su odobrena → `npm run duell -- --freigabe`; prompti V9 zamijenili stari 19a.
  Aktivni igrač = vožnja ili duel; izvoz CSV + ispis u PDF; regije = Regio lige + države iz Cloudflarea.
- **Odluke Kresimira 23. 11. 2026 – Sprint 23:** mjesto = vozilo u ligi; logo + „Anzeige“ nakon odgovora, u Tagesbilanzu
  i legendi (ne u dijeljenju, ne u duelu); „Dein Logo hier?“ samo Tagesbilanz/legenda; unos YAML + naredba; prikazi iz
  vožnji, klikovi; izvještaj u adminu; **povijest ostaje** (zakup po datumu, nikad se ne briše; i u Fahrtenbuchu).
- **Odluke Kresimira 23. 11. 2026 – Sprint 24:** zvuk uključen, tih i kratak, 🔊/🔇; zvukovi vozila, Signalstörung, cilj,
  radar, Erfolg, duel; **Claude generira sve zvukove** (A, bez licenci; zamjenjivi po imenu datoteke); bez glazbe,
  vibracije i klizača; bez zvuka na Reisen/Bahnhöfe/admin/dijeljenju.
- **Kresimir 23. 11. 2026 – Sprint 21:** dozvola za build, preglednik i snimke; „sve se može i smije mijenjati“; nalaz u
  jednom dokumentu s prijedlogom sprintova od 25 nadalje (`21a_…`). Nalazi i redoslijed 25 → 30 prihvaćeni; „igra ima
  previše nepotrebnog teksta“ → prolaz po tekstu (`21a_…`, odj. 7: ≈ 1570 → ≈ 530 riječi). Otvoreno: C5 (usporedba ispod
  20 vožnji). Pravila za tekst su od 23. 11. zlatno pravilo 1.7 („može li se bez te riječi?“); drugi i treći krug
  pregleda, odluke i sprint-dokumenti 25–31: mapa `Sprint21 - prva kontrola/`. „Ne krećemo još sa sprintom 25.“
- **Odluke Kresimira 23. 11. 2026 (18:11) – načela i prijava:** prihvaćena načela projekta (prvo mobitel, pravilo 1.7, Duell kao drugi stup,
  „ako smo besplatni, onda smo besplatni“, put do objave s testom s ljudima i odlukom „ide / ne ide“, pristupačnost kao dio izrade) – upisana u
  novi `A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`. **Prijava i Googleom i Appleom** uz e-poštu s kodom – **dodatak 25-0** (odluka 18:30): Google odmah, prije Sprinta 25; Apple kad bude plaćen račun, prije Sprinta 33; bez prenumeriranja.

## Kresimirovi testovi koji čekaju (gotovi sprintovi)
**Stanje 27. 11. 2026 (Kresimir):** sve migracije do `20261127150000_sprint37_09_partner.sql` izvršene; deploy `fahrt` i
`npm run supabase:duell` (25–32) napravljeni; Erfolgi su u bazi (katalog v2, 37-07) – nalaz C6 riješen. ~~Otvoreni testovi 37-05 … 37-09~~ → **od 28. 11.: svi otvoreni testovi idu kroz `41_Testplan_Zatvoreni_test.md` (online, test.wieweit.com), nalazi u `42_Dnevnik_testa.md`.** Stavke ispod su stari zapis.

**Kresimir 23. 11. 2026 (17:52): sprintovi 20, 22, 23 i 24 uzeti su kao istestirani** – stavke ispod ostaju kao zapis. Otvoreno je samo: u bazi nema aktivnih Erfolga (nalaz C6 – Sprint 25).

Sprintovi 01–19 istestirani (Kresimir 23. 11. 2026); sve migracije do `20261124110000_sprint23_sponsoren.sql` izvršene, `npm run supabase:sponsoren` pokrenut (23. 11.).
**Sprint 20:** migracije i deploy `fahrt` gotovi (23. 11.); `npm run supabase:erfolge`, testna lista u `20_…`, odjeljak 8. Pravo testiranje s više korisnika kad prva verzija ode na internet. **Iz 21a: u bazi trenutno nema aktivnih Erfolga – provjeriti.**
**Sprint 22:** migracije izvršene (23. 11.); testna lista u `22_…`, odjeljak 10.
**Sprint 23:** migracija i `npm run supabase:sponsoren` gotovi (23. 11.); testna lista u `23_…`, odjeljak 4.
**Sprint 24:** bez migracije i deploya, testna lista u `24_…`, odjeljak 4.

## Pitanja i odgovori (sadržaj, paralelno)
- Postoji: izdanja (e01), Katalog 24 grupe / 1440 pitanja (grupe 01–06 uvezene), editor, posjećenost, Regio pitanja po
  regiji, rezerva ≈ 150 dana.
- Posao: ChatGPT grupe 07–24 i Regio pitanja → čišćenje ovdje prije uvoza; Wikipedia-provjera (~7500 pitanja);
  češljanje ponavljanja Regio ↔ Bundesliga; duel-pitanja (Sprint 19) – **još se izrađuju (27. 11.: veliki posao, možda i ~40.000 pitanja;
  u bazi zasad 52 testna).**
