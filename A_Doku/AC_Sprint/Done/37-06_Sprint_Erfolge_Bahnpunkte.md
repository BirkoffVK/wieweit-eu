# 37-06 — Sprint: Erfolge, Bahnpunkte i admin za Erfolge

> **Stanje:** dogovoreno i **izvedeno 26. 11. 2026** (Claude) – **SQL 37-06 i 37-06b izvršen, preračun radi, stranica Erfolge testirana (26. 11.); ostatak testa otvoren** (odj. 5;
> dijelove je zamijenio katalog v2 iz 37-07: Erobert po ligi izbačen, Bahnhöfe broji sve lige). Prethodi: Sprint 20, 37-05.

## 1. Dogovoreno (odluke Kresimira 26. 11. 2026)
- **Stranica Erfolge – prijedlog prihvaćen:** gore razina („Stufe 12“), Bahnpunkte, traka do sljedeće razine, ovaj mjesec, 3 značke;
  „Fast geschafft“ (3 najbliža cilja); kartice `Erfolge | Bahnpunkte` (filtar Alle · Erreicht · Offen; povijest Bahnpunkte po danu i izvoru);
  Erfolg sa stupnjevima (jedna kartica po obitelji, traka do sljedeće razine); rijetkost „x % der Spieler“; tajni kao „???“ s nagovještajem.
- **Admin → stranica za sve Erfolge:** naziv, tekst, prag, razina, Bahnpunkte po Erfolgu; izvori Bahnpunkte (km, cilj, duel …) i pragovi
  razina – sve se podešava u adminu i sprema u bazu (`erfolge.yaml` ostaje samo početno punjenje).
- **Bahnpunkte za grupni izazov:** odigran +10, 1. mjesto +20 (samo kad su gotova barem 3 igrača), najviše 3 grupna izazova dnevno.
- **Smanjiti zaradu Bahnpunkte** („ne želim milijunske brojeve u igri“; testni račun ima ~6.500 nakon 2 mjeseca testnih podataka).
  Prijedlog Claude: km ÷ 20 (prije ÷ 10), cilj +10 (prije +20); točne brojke – potvrditi; kasnije fino u adminu.
- **Bahnpunkte zamijeniti za besplatne karte za duele** („najbolje tako trošiti“) – način otvoren (odj. 2).

- **Zarada smanjena odmah (26. 11., 16:08):** `content/erfolge.yaml` → otprilike pola: km ÷ 20, cilj 10, serija 25, Raketa 5, priznat odgovor 10,
  duel 15 / 8 / 3, Tagessieger u Freundeslizi 5. U bazu: `npm run supabase:erfolge` (u `web/`, preračuna sve igrače).
- **Bahnpunkte gesamt / Guthaben – da** (razina iz ukupnih, troši se samo Guthaben).
- **Tečaj – da:** 200 Bahnpunkte = 1 Fahrschein, 500 = 1 Gruppenfahrschein; zamijenjene vrijede kao besplatne (7 dana, zaliha 10 / 5).
- **Erfolgi zajedno za sve lige** (po ligi samo karta / kolodvori) – ali **organizirati**; Kresimir dosad nije pregledao popis.
- **Do 8 razina po Erfolgu** (umjesto bronca / srebro / zlato).
- Odgovori članova u Freundeslizi (kompaktni prikaz 26. 11.) – u redu.

- **Vizualni identitet – odluke Kresimira 26. 11. 2026 (16:28):**
  - Jedna riječ = jedna stvar. Vozila (zu Fuß … Rakete) ostaju **samo za odgovore** u vožnji.
  - **Razina igrača = „Stufe“ + broj** (npr. „Stufe 12“), bez naziva; može ići i preko 8.
  - **Razine Erfolga = materijali:** Holz · Stein · Kupfer · Bronze · Silber · Gold · Platin · Diamant (u igri npr. „Serie · Gold“).
  - **Značka govori sve:** boja podloge = skupina Erfolga (ista za cijelu skupinu), ikona = Erfolg (obitelj), rub = razina (materijal).
    Rub dvostruko deblji od prve probe.
  - **Smjer znački prihvaćen** (3D iz Blendera, teal + žuta, metalni rub). **Cijeli vizualni identitet u tom stilu:** ikone u
    Blenderu (Erfolgi, vozila, ostalo). Logo u Blenderu – proba napravljena.
  - Probe: `A_Doku/AB_Art/blender-proba/` (`proba-erfolge.blend`, `proba-logo.blend`, `pregled-*.png`).
  - **Boje skupina – potvrđeno 26. 11. (16:36):** Fahren #1C6E8C · Wissen #5B3F8C · Karte #2E7D4F · Duell #A23B3B ·
    Gemeinsam #B0386E · Züge #1F3A68 · Geheim #2B2B33.
  - **Navigacija ostaje SVG** (izgleda dobro na mobitelu i webu); na računalu natpis 16 px (prije 14), ikona 24 px.
    **Logo u zaglavlju** veći (1,75 em, malo veći od najvećeg teksta, ne dominira) – `globals.css`, 26. 11.
  - **Ikone u Blenderu – postupak:** ikona se crta kao SVG (`AB_Art/blender-proba/ikone/*.svg`, boje žuta / tamna / bijela),
    Blender je uvozi, izvlači i zaobljuje (isti „napuhani“ izgled kao logo) i stavlja na značku. Proba: po jedna ikona za svih
    7 skupina (`proba-ikone.blend`, `pregled-ikone.png`). Zatim sve ostale ikone Erfolga, vozila i ostalo u istom stilu.
  - **Ikone napravljene (26. 11., nakon „odgovaraju mi ikone, idemo“):** `A_Doku/AB_Art/blender/`
    - `ikone_svg.py` → `svg/erfolge|fahrzeuge|sonstiges/*.svg` (izvor, ime = id obitelji / vozila);
    - `render_ikone.py` (Blender: `scena()`, `erfolg()`, `stufe()`, `fahrzeug()`, `frei()`), `ikone.blend`;
    - `render/erfolge/<id>.png` (podloga u boji skupine + ikona, bez ruba), `render/stufen/<1–8>-<materijal>.png` (samo rub) –
      u igri se slažu jedno preko drugoga (CSS), pa nema 31 × 8 slika; `render/fahrzeuge/` (krug u boji vozila, bez metalnog ruba –
      rub je samo za Erfolge); `render/sonstiges/` (Fahrschein, Gruppenfahrschein, Bahnpunkte, Radar); `pregled.py`, `render/pregled-sve*.png`.
    - 512 px PNG; za igru se pretvaraju u WebP (128 / 256 px) pri izvedbi 37-06.
  - **Sve ikone završene (26. 11., 17:01 – „sve ikone koje nam mogu trebati riješimo sada“):** 42 Erfolga (30 obitelji + „?“ + 11 tajnih:
    mitternacht, fruehaufsteher, geblitzt, punktlandung, knapp_daneben, doppelrakete, einsamer_wolf, heimspiel, feiertag, gleichstand,
    aufholjagd – prije otkrivanja „?“), 8 rubova razina, 8 vozila, 12 ostalih (fahrschein, gruppenfahrschein, bahnpunkte, radar, stufe –
    šesterokut za broj razine, tausch – zamjena Bahnpunkte za karte, streckenmeister, abo, fenster_frueh / pendler / mittag / feierabend).
    Logo: `render/logo/logo-3d.png` (1024 px) i ikone aplikacije `app-icon-512 / 192 / 180`, `-maskable`, `-tamno` (`logo.blend`).
    Navigacija ostaje SVG. U igru se ugrađuje s izvedbom 37-06 (ikona aplikacije u `web/public` tada, staro u `_tmp`).

## 2. Katalog – prihvaćen (Kresimir 26. 11., 17:01: „ok je za raspodjelu“)
Razine Holz → Diamant (I–VIII), Bahnpunkte po razini: I 5 · II 10 · III 20 · IV 30 · V 50 · VI 75 · VII 100 · VIII 150.

| Skupina | Erfolg (obitelj) | Razine (prag) |
|---|---|---|
| Fahren | Fahrten (službene, sve lige) | 1 · 7 · 30 · 100 · 250 · 500 · 1000 |
| Fahren | Serie (dana zaredom) | 3 · 7 · 14 · 30 · 60 · 100 · 200 · 365 |
| Fahren | Ziel erreicht | 1 · 5 · 25 · 50 · 100 · 250 |
| Fahren | Kilometer | 1.000 · 5.000 · 10.000 · 25.000 · 50.000 · 100.000 · 250.000 · 500.000 |
| Fahren | Großer Tag (sve otvorene lige u danu) | 1 · 5 · 25 · 100 |
| Fahren | Regio-Reisender (različite Regio lige) | 1 · 3 · 5 |
| Wissen | Raketen | 1 · 5 · 10 · 25 · 50 · 100 · 200 |
| Wissen | Volltreffer (sva pitanja vožnje priznata) | 1 · 5 · 25 · 100 |
| Wissen | Rarität (najrjeđi odgovor dana) | 1 · 5 · 25 · 100 |
| Wissen | Tagesbester (Fahrgast Nr. 1) | 1 · 5 · 25 · 100 |
| Wissen | Mitautor (predani odgovor primljen) | 1 · 5 · 25 |
| Karte (po ligi) | Erobert (% površine) | 10 · 25 · 50 · 75 · 90 · 100 |
| Karte (po ligi) | Bahnhöfe (% kolodvora) | 10 · 25 · 50 · 75 · 100 |
| Karte (po ligi) | Landesmeister (savezne zemlje cijele) | 1 · 3 · sve |
| Duell | Duelle gespielt | 1 · 10 · 50 · 100 · 250 · 500 · 1000 |
| Duell | Duelle gewonnen | 1 · 10 · 25 · 50 · 100 · 250 · 500 |
| Duell | Siegesserie | 3 · 5 · 10 · 20 |
| Duell | Perfektes Duell (15/15) | 1 · 5 · 25 |
| Duell | Duell-Rang (najviši Elo) | 1100 · 1200 · 1300 · 1400 · 1500 · 1600 |
| Gemeinsam | Gruppen-Herausforderung gestartet | 1 · 10 · 50 |
| Gemeinsam | Gruppensieg | 1 · 10 · 50 · 100 |
| Gemeinsam | Volle Zehn (10/10 u grupnom) | 1 · 10 |
| Gemeinsam | Freundesligen (član) / Gründer | 1 · 3 · 5 / 1 |
| Gemeinsam | Mitspieler | 5 · 10 · 25 · 50 · 100 |
| Gemeinsam | Liga-Tagessieger | 1 · 10 · 50 · 100 |
| Gemeinsam | Werber (pozvani koji su se pridružili) | 1 · 5 · 25 |
| Züge | Frühzug (sve vožnje u prozoru) | 1 · 5 · 25 · 100 |
| Züge | Pendlerzug | 1 · 10 · 50 · 200 |
| Züge | Mittags- / Feierabendzug (duel u prozoru) | 10 · 50 · 200 |
| Geheim | 11 postojećih (Mitternacht, Frühaufsteher, Geblitzt, Punktlandung, Knapp daneben, Doppelrakete, Einsamer Wolf, Heimspiel, Feiertag, Gleichstand, Aufholjagd) | 1 |

## 3. Otvoreno
1. ~~Katalog~~ – prihvaćen 26. 11. (Mittags-/Feierabendzug ostaje jedna obitelj, Gründer uz Freundesligen, Duell-Rang ostaje kad je osvojen).
2. ~~Nazivi razina~~ – riješeno 26. 11.: materijali (Erfolgi), „Stufe“ + broj (igrač).
3. ~~Boje skupina~~ – potvrđeno 26. 11.
4. ~~Ikone~~ – sve gotove 26. 11. (odj. 1). Sljedeće: izvedba 37-06.

## 4. Izvedba (Claude, 26. 11. 2026)
**Baza** – `B_App/supabase/migrations/Done/20261127100000_sprint37_06_erfolge.sql` (nakon 37-05; idempotentno; dvaput izvedeno na
lokalnom Postgresu 16 s testnim podacima – izračun, razine, Bahnpunkte, zamjena, admin i punjenje provjereni):
- tablice `erfolg_familien` (41 obitelj iz `content/erfolge.yaml`, upisane u samoj migraciji), `erfolg_stufen_erreicht`, `bahnpunkte_tausch`;
  izvor `gruppe` u `punkte_buchungen`, razlog `tausch` u `fahrscheine`; stari popis (Sprint 20) ostaje u bazi, neaktivan; stare značke ispražnjene;
- `fs_stufe` → `{nr, ab, naechste}` (Stufe + broj), `fs_guthaben`, `fs_getauscht`;
- `fortschritt_berechnen` iznova: metrike zajedno za sve lige + karta po ligi; nove metrike (Großer Tag, Regio-Ligen, Tagesbester,
  Duelle, Elo-maks., grupni izazov, Volle Zehn, Frühzug/Pendlerzug/Mittags- i Feierabendzug iz karata prozora); razine 1–8;
  Bahnpunkte za grupni izazov (+10 / +20 od 3 gotova, najviše 3 dnevno) i za razine Erfolga (`punkte[razina]`);
- novi okidači: grupni izazov (igrač gotov / izazov završen), karta iz prozora;
- RPC: `mein_fortschritt` (gesamt, Guthaben, Stufe, obitelji s razinama i rijetkošću, povijest 30 dana, zamjene), `abzeichen_setzen`
  (`familie@spiel`), `abzeichen_info`, `spieler_info`, `spieler_karte` (značke), `fahrt_punkte` (nove razine), `bahnpunkte_tauschen`,
  DSGVO izvoz (+ razine, zamjene);
- admin: `admin_erfolge`, `admin_erfolg_setzen`, `admin_bp_setzen`, `admin_fortschritt_neu`; `erfolge_laden` (nove obitelji/ključevi,
  `ueberschreiben` prepiše).
- Dijelovi migracije i sastavljač: `B_App/_tmp/3706_teile/` (`python3 zusammensetzen.py` ponovno složi migraciju iz yaml-a).

**Igra** – `components/Erfolge.tsx` iznova (`Abzeichen` = podloga + rub, `StufeZeichen` = šesterokut s brojem, stranica Erfolge:
glava s Stufe, Bahnpunkte, trakom, ovaj mjesec, Guthaben i odabrane značke; „Fast geschafft“ (3 najbliža); kartice Erfolge | Bahnpunkte;
filtar Alle · Erreicht · Offen; karta po obitelji sa slikom, razinom (materijal), sljedećim pragom, trakom, točkicama razina i
„x % der Spieler“; tajni „???“ s nagovještajem; Bahnpunkte: Guthaben, zamjena 1 Fahrschein / 1 Gruppenfahrschein, po ligi, zadnjih
30 dana po danu i izvoru, zadnje stavke, zamjene); Tagesbilanz s novim razinama; značke uz ime (Freundesliga, kartica igrača).
`lib/server.ts` (tipovi, `bahnpunkteTauschen`, greške `bp:`), `texte/de-DE.json` (+ stufe_mat, skupine, zamjena; – stari nazivi
Erfolga i vozila-razina), `globals.css`, `scripts/texte-pruefen.mjs`. Stara datoteka: `B_App/_tmp/web_vor_37_06/`.
**Ikone** – `web/public/erfolge/` (42 + `rand/1–8`), `ikonen/` (12), `fahrzeuge/` (8, za kasnije); **ikona aplikacije** nova
(`icon-192/512.png`, `-maskable`, `apple-touch-icon.png`, manifest); stare u `B_App/_tmp/ikone_alt/`.
**Admin** – kartica „Erfolge“ (`admin/erfolge.js`): izvori Bahnpunkte, razina, zamjena (s primjerima razina), sve obitelji po skupinama
(naziv, tekst, nagovještaj, pragovi, Bahnpunkte po razini, tajni, aktivan, koliko igrača po razini), „Alle neu berechnen“.
**Skripta** – `npm run supabase:erfolge` za novi oblik (`--trocken`, `--ueberschreiben`).
Provjereno: `tsc` (web), `texte:pruefen` „Sve u redu“, `texte:admin`. Igra nije pokretana (nema builda ni preglednika).
Werber je neaktivan (nema praćenja pozivnica) – uključiti u adminu kad se doda.

## 5. Za Kresimira – redom
1. SQL Editor: `20261127100000_sprint37_06_erfolge.sql` → Run.
2. Admin → **Erfolge** → „Alle neu berechnen“ (ili `npm run supabase:erfolge` u `web/`). Tvoj račun dobiva razine i novu Stufe.
3. Test:
   1. Fahrgast: kartica „… Bahnpunkte · Stufe N“ sa šesterokutom; „noch … bis Stufe N+1“.
   2. Erfolge: glava, „Fast geschafft“, kartice Erfolge | Bahnpunkte, filtar; slike znački (svijetla i tamna tema, mobitel).
   3. Karta Erfolga: razina (npr. „Gold“), sljedeći prag, traka, točkice, „x % der Spieler“; tajni kao „???“ s nagovještajem.
   4. Karte: Erobert / Bahnhöfe / Landesmeister posebno po ligi („· Regio Nord“).
   5. Značke: dodir na dosegnuti Erfolg → ★, najviše 3; vide se uz ime u Freundeslizi i na kartici igrača.
   6. Bahnpunkte: Guthaben, „Eintauschen“ 1 Fahrschein (200) i 1 Gruppenfahrschein (500) – broj karata raste, Guthaben pada;
      pri punoj zalihi „Vorrat voll“; bez dovoljno Guthabena gumb ugašen.
   7. Zadnjih 30 dana po danu i izvoru; „Letzte Bahnpunkte“ s razinama Erfolga; „Eingetauscht“.
   8. Tagesbilanz nakon vožnje: „+N Bahnpunkte · … · Stufe N“ i „Neuer Erfolg: … · Holz“ sa značkom.
   9. Grupni izazov odigran do kraja → +10 Bahnpunkte (izvor „Gruppen-Herausforderung“).
   10. Admin → Erfolge: promijeni prag ili Bahnpunkte jednog Erfolga, spremi, „Alle neu berechnen“ → u igri novo stanje;
       promijeni `stufe_basis` → primjeri razina se mijenjaju; neispravan unos (npr. „7, 3“) → poruka.
   11. Nova ikona aplikacije (Zum Home-Bildschirm na mobitelu).

## 6. 37-06b – preračun u obrocima (26. 11. 2026, 17:40)
Test Kresimira: nakon SQL-a i preračuna stranica Erfolge prazna, Bahnpunkte stari (6.256, Stufe 21) → preračun nije prošao.
Mogući uzroci: „Alle neu berechnen“ za sve igrače u jednom zahtjevu prelazi vremensko ograničenje (sve se poništi) ili greška u
izračunu po igraču (bila je samo upozorenje u logu). Ispravak `20261127110000_sprint37_06b_neu_berechnen.sql`: obroci od 20 igrača
(`fortschritt_teil`, admin i `supabase:erfolge` ponavljaju do kraja s napretkom „x / y“), greške u tablici `fortschritt_fehler`
i prikaz u adminu / skripti (broj + zadnja greška). Usput: „Insgesamt alle km“ (prag 1000 pogrešno kao „alle“) ispravljeno.
**Za Kresimira:** SQL 37-06b → admin → Erfolge → „Alle neu berechnen“ (traje dok se ne pojavi „… Spieler neu berechnet“);
ako javi grešku, poslati tekst greške.

**17:45 – drugi pokušaj:** prvi „Alle neu berechnen“ javio je „canceling statement due to statement timeout“, a i obrok od 20 igrača
je bio predug. Sada je obrok ograničen vremenom (~4 s po zahtjevu, lokalno 150 igrača × 40 dana ≈ 0,2 s po igraču). Gumb
„Alle neu berechnen“ premješten na vrh stranice, uz poruku. **Za Kresimira:** SQL 37-06b još jednom → Run, admin osvježiti → gumb.

## 7. Dopuna 27. 11. 2026 – oznaka odabrane značke (odluka Kresimira: „varijanta 2“)
- Odabrani Erfolg (značka uz ime, najviše 3) više nema dvostruki žuti okvir – uz naziv stoji mala oznaka **„★ Abzeichen“** (žuta pločica).
- Kod: `components/Erfolge.tsx` (`ErfolgKarte`), `app/globals.css` (`.erf-abz-marke`), tekst `erfolge.abzeichen_marke`.
  Stare datoteke: `B_App/_tmp/start_legende_vor_2026-11-27/`. `tsc`, `texte:pruefen` ✓.
- **Gdje:** Fahrgast → kartica Bahnpunkte / Stufe (gore) → stranica Erfolge → kartica „Erfolge“; dodir na dosegnuti Erfolg = odabir / micanje.
  Značke se vide gore na stranici Erfolge (ispod Bahnpunkte), u Freundeslizi uz ime i na kartici igrača.
- **Test:** odaberi / makni značku – oznaka se pojavi / nestane, bez žutog okvira; 4. značka → poruka; svijetla i tamna tema, mobitel (oznaka ne lomi naslov ružno).
- **Vraćeno 27. 11. (08:44, Kresimir: „vrati žuti okvir, to je bilo ok, samo nisam znao gdje to mogu vidjeti“):** žuti okvir i ★ kao prije;
  oznaka „★ Abzeichen“ i tekst `erfolge.abzeichen_marke` uklonjeni. Gdje se odabire i vidi: gore pod „Gdje“.

