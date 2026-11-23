# Wie weit? – sljedeći sprintovi (popis, 21./22. 11. 2026; ažurirano 23. 11. 2026, redoslijed 22–24, sprintovi 25–31 iz 21a)

> Nastalo u razgovoru s mobitela 21./22. 11. 2026 (projekt na claude.ai), prebačeno na disk 22. 11. 2026.
> Povezano: `IDEJA_besplatno_sponzori.md`.
> **Zlatna pravila UI/UX** (vrijede za svaki sprint): `21_Sprint_VAZNO_UI_UX_procjena.md`, odjeljak 1.

## Redoslijed
| # | Sprint | Dokument | Stanje |
|---|---|---|---|
| 16 | Bahnhöfe (stranice kolodvora) | `16_Sprint_Bahnhoefe.md` | ✅ gotov, testiran 22. 11. (deploy: Kresimir) |
| 17 | Reisen (dnevne stranice) | `17_Sprint_Reisen.md` | ✅ gotov, testiran 22. 11. (deploy: Kresimir) |
| 18 | Freundesligen dovršiti (prijatelji = privatne lige) | `18_Sprint_Freundesligen.md` | ✅ gotov, testiran 22. 11. (deploy igre: Kresimir) |
| 19 | Duell | `19_Sprint_Duell.md` | ✅ 23. 11. (cijeli duel odjednom, 20 s, gosti, Revanche / Teilen / poziv u ligu); pitanja: Gemini + ChatGPT QA (prompti `19a_Prompt_V9_…`) |
| 20 | Bodovi i postignuća | `20_Sprint_Bodovi_Postignuca.md` | ✅ izveden 23. 11. – migracije i deploy gotovi; `npm run supabase:erfolge` i test (odj. 8) |
| 22 | Statistika i Mediadaten (igrač + cijela igra, za prodaju oglasnog prostora) | `22_Sprint_Statistik_Mediadaten.md` | ✅ izveden 23. 11. – migracije izvršene; čeka test (odj. 10) |
| 23 | Sponzorska mjesta na vozilima (logo, oznaka „Anzeige“, brojanje prikaza) | `23_Sprint_Sponzori_Vozila.md` | ✅ izveden 23. 11. – migracija i `supabase:sponsoren` gotovi; čeka test (odj. 4) |
| 24 | Zvuk | `24_Sprint_Zvuk.md` | ✅ izveden 23. 11. – bez migracije; čeka test (odj. 4) |
| 21 | **VAŽNO: cjelovita procjena UI/UX (zlatna pravila)** | `21_Sprint_VAZNO_UI_UX_procjena.md`, sve u mapi **`Sprint21 - prva kontrola/`** (pregled `00_README.md`, izvještaj `01_…`, odluke `02_…`, tekst `03_…`, sprint-dokumenti `25_…`–`31_…`, snimke) | **21a prvi krug gotov 23. 11.** (igra kao gost, mobitel / računalo, obje teme) – **nalazi i sprintovi prihvaćeni (Kresimir 23. 11., odj. 6)**; dodan prolaz po tekstu (odj. 7); **drugi i treći krug gotovi 23. 11.** (duel udvoje, prijavljeni igrač, Reisen, Bahnhöfe, Freundesliga udvoje, Regio vožnja) – 87 nalaza, jedan težine 4 (O1: pad igre Regio → Bundesliga); ocjena prema zlatnim pravilima 🟢 4 · 🟡 15 · 🔴 6; dodano zlatno pravilo 1.7 (tekst); 21b test s 5 ljudi |
| 25–31 | **Iz 21a, prihvaćeno 23. 11.:** 25 greške, netočni i suvišni tekstovi · 26 tok vožnje i duela na mobitelu · 27 prvi dolazak · 28 Tagesbilanz i „što sad?“ · 29 navigacija i Duell (Duell u navigaciji umjesto Karte, jedan gumb „Duell starten“) · 30 pristupačnost i izgled · 31 Reisen, Bahnhöfe i ostatak pregleda. Odluke 23. 11. (16:01): duel po rundama kad su oba online; teme duela = 24 grupe Kataloga, jednom ponuđena se ne ponavlja | `Sprint21 - prva kontrola/25_…`–`31_…` | **sljedeći: 25 – čeka Kresimirov znak („ne krećemo još“)** |
| – | Pretplata, opseg besplatnog/plaćenog | `IDEJA_besplatno_sponzori.md` | odgođeno; **23. 11.: Regio besplatno uz prijavu** (načelo „ako smo besplatni, onda smo besplatni“) |
| 07 | SEO, privatnost, operativa | `07_Sprint_SEO_Privatnost_Operativa.md` | nakon 21 i sprintova iz 21a |
| 08 | Migracija, QA, lansiranje | `08_Sprint_Migracija_QA_Lansiranje.md` | nakon 07 |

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

## Kresimirovi testovi koji čekaju (gotovi sprintovi)
Sprintovi 01–19 istestirani (Kresimir 23. 11. 2026); sve migracije do `20261124110000_sprint23_sponsoren.sql` izvršene, `npm run supabase:sponsoren` pokrenut (23. 11.).
**Sprint 20:** migracije i deploy `fahrt` gotovi (23. 11.); `npm run supabase:erfolge`, testna lista u `20_…`, odjeljak 8. Pravo testiranje s više korisnika kad prva verzija ode na internet. **Iz 21a: u bazi trenutno nema aktivnih Erfolga – provjeriti.**
**Sprint 22:** migracije izvršene (23. 11.); testna lista u `22_…`, odjeljak 10.
**Sprint 23:** migracija i `npm run supabase:sponsoren` gotovi (23. 11.); testna lista u `23_…`, odjeljak 4.
**Sprint 24:** bez migracije i deploya, testna lista u `24_…`, odjeljak 4.

## Pitanja i odgovori (sadržaj, paralelno)
- Postoji: izdanja (e01), Katalog 24 grupe / 1440 pitanja (grupe 01–06 uvezene), editor, posjećenost, Regio pitanja po
  regiji, rezerva ≈ 150 dana.
- Posao: ChatGPT grupe 07–24 i Regio pitanja → čišćenje ovdje prije uvoza; Wikipedia-provjera (~7500 pitanja);
  češljanje ponavljanja Regio ↔ Bundesliga; duel-pitanja (Sprint 19).
