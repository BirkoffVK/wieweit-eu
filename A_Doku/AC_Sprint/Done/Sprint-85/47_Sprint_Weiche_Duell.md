# 47 – Sprint: „Weiche“ – duel točno / netočno (druga vrsta duela) + zajednički početak oba duela (9 područja, uvijek asinkrono)

> **Stanje:** dogovoreno u razgovoru 28. 11. 2026 (Kresimir + Claude). **Samo dokument – ništa se ne izvodi dok Kresimir ne da znak.**
> **Način rada (odluka Kresimira 28. 11. 2026):** Claude u projektu piše sprint dokumente; kod izvodi **Claude Code u VS Codeu (Opus 5.5, high)**.
> Claude u projektu ne dira kod; stanje projekta (`wie-weit-stanje.md`, README, PLAN) vodi Claude u projektu.
> **Prenumerirano 28. 11. 2026: prije 43.** **Redoslijed:** 43 Apple → 44 višejezičnost → 45 admin → 46 editor → **47 Weiche (ovaj)** – tablice Weiche od prvog dana s igrom (`spiel`), tvrdnje generira editor (46).
> Vrijede zlatna pravila UI/UX (`KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md`, odj. 1) – posebno 1.7 (tekst) i 1.8 (prvo mobitel) –
> te pravila iz `B_App/CLAUDE.md` (ne testirati bez zahtjeva, git/deploy/SQL radi Kresimir, ništa se ne briše, sve s pitanjima i u editoru).

---

## 1. Ideja

Iz baze duel-pitanja (cilj ≈ 50–60.000 pitanja, svako s 4 odgovora i oznakom koji je točan) nastaje **druga vrsta duela**:
igrač vidi pitanje i **jedan** odgovor i odlučuje – je li to točan odgovor? Lijevo **falsch**, desno **richtig** – kao **skretnica**.
Weiche je **izbor uz klasični duel** (ne zasebna igra): pri pokretanju duela bira se vrsta – npr. „Klassisch“ / „Weiche“.

## 2. Odluke Kresimira 28. 11. 2026

| # | Odluka |
|---|---|
| W1 | Točno / netočno ostaje kao **druga verzija duela** – jedan izbor koji se ubacuje u Duell. Ime **„Weiche“ (skretnica)** se sviđa. |
| W2 | **Vrijeme: 90 sekundi.** Točan odgovor – ide dalje bez kazne; **netočan oduzima 5 s**. Rezultat = **broj točnih odgovora** na kraju. |
| W3 | **Izazivač bira teme**, ali iz **manjeg izbora: 9 velikih područja**. Bira **3 područja**. **9 područja vrijedi i za klasični duel** (umjesto dosadašnjih 24 teme Kataloga) – zajedničko i jednako za obje vrste. |
| W4 | **U oba duela pitanja su izmiješana nasumično: najviše dva zaredom iz istog područja, zatim promjena** (npr. Geografie, Sport, Sport, Natur, Geografie, Geografie, Natur …). |
| W10 | **Zajednički početak za oba duela, redom:** 1. **protivnik** (prijatelj, nasumično, otvoreni – kod izazova iz kartice igrača, Freundeslige ili Revanchea već je zadan, pa se korak preskače) → 2. **3 od 9 područja** → 3. **vrsta: Klassisch ili Weiche** (zadnja). Sve je **jednako do zadnjeg koraka**, tek tada se ide lijevo ili desno. Jednostavni izbori, brže. Kad igra krene, **samo se odgovara** – nema biranja područja usred duela (ni u klasičnom). |
| W12 | **Treći izbor (Klassisch / Weiche) grafički i tehnički uređen jednako kao odgovaranje u Weiche** – ista skretnica: ista komponenta, povlačenje lijevo/desno, dva gumba, tipke ← / →. **Lijevo Klassisch, desno Weiche** (potvrđeno 28. 11.). Igrač tako pokret skretnice nauči već pri izboru. |
| W11 | **Uvijek asinkrono** – i klasični duel i Weiche. Igranje po rundama kad su oba online (odluka 24. 11.) **se ukida**. |
| W5 | Tvrdnje se **generiraju iz baze duel-pitanja** i spremaju u **posebne tablice** („tako je najbrže“). |
| W6 | **Prikaz bez slaganja rečenica:** gore pitanje točno kako je u bazi, dolje jedan od 4 odgovora (veliko); igrač odlučuje richtig / falsch. |
| W7 | **Jedno pitanje najviše jednom po duelu:** iz svakog pitanja bira se jedna od 4 varijante; omjer richtig/falsch u duelu ≈ pola-pola (s malo slučajnosti, ne točno 50 %). |
| W8 | **Pitanja „Was gehört NICHT dazu?“ (`typ = 'nicht_dazu'`) u Weiche se ne koriste** – dvostruka negacija pod satom je zamka. (Moguća kasnija varijanta: samo uljez kao tvrdnja – ne u prvoj verziji.) |
| W9 | **Pitanja koja se pozivaju na ponuđene odgovore** („Welches *dieser* …“, „Welche *der folgenden* …“, „… *davon*“ i sl.) skripta prepoznaje i **izostavlja ili kratko skraćuje** („Welches dieser Länder …“ → „Welches Land …“). Bez prepisivanja smisla. |

Pravilo koje iz W7 slijedi i za klasični duel: **tvrdnje iz pitanja koje je igrač već vidio – u bilo kojoj vrsti duela – ne ponavljaju se** (inače Weiche otkriva odgovore klasičnog duela i obrnuto).

## 3. Igra – kako izgleda

```
┌──────────────────────────────┐
│ Geografie · 23 richtig · 0:41│   ← područje, broj točnih, preostalo vrijeme
│                              │
│  Welches Bundesland liegt    │
│  an der Küste?               │   ← pitanje (gore, manjim slovima)
│                              │
│          HESSEN              │   ← jedan odgovor (dolje, veliko)
│                              │
│ ◀ falsch           richtig ▶ │   ← skretnica: povlačenje lijevo / desno
└──────────────────────────────┘
```

- **Unos:** povlačenje prstom lijevo/desno **i** dva velika gumba (44 px+) **i** tipke ← / → na računalu – pristupačnost (VoiceOver/TalkBack: gumbi s nazivom „richtig“ / „falsch“, pitanje i odgovor čitljivi).
- **Povratna informacija:** odmah nakon odgovora kratko (zeleno / crveno + zvuk iz `lib/klang.ts`); kod netočnog sat vidljivo skoči −5 s.
- **Kraj:** kad sat dođe do 0 (i ako odgovor oduzme više nego što je ostalo – kraj odmah).
- **Neriješeno:** jednak broj točnih → pobjeđuje **manje grešaka**; ako je i to isto → **neriješeno** (prijedlog Claudea, prihvaćen u razgovoru).
- **Nakon duela (oba gotova):** pregled svih tvrdnji oba igrača – pitanje, prikazani odgovor, točno/netočno, tko je što odgovorio, **točan odgovor pitanja** i **rečenica objašnjenja** (`antworten[].erklaerung` – već postoji). Revanche / Teilen kao kod klasičnog duela.
- Tekst po pravilu 1.7 – minimalno; svi tekstovi u `de-DE.json` (Sprint 37), ⓘ-tooltip s 1–2 rečenice pravila.

**Zašto kazna od 5 s radi (izračun 28. 11.):** nasumično tapkanje (1 s, 50 %) ≈ 13 točnih; igrač koji zna (3 s, 90 %) ≈ 23;
brz igrač koji zna (2 s, 95 %) ≈ 38. Znanje jasno pobjeđuje pogađanje, brzina čitanja je dodatna prednost.

## 4. Tok duela

**Zajednički početak (W10) – mijenja i klasični duel:**
1. Duell → **protivnik** (preskače se ako je zadan izazovom) → **3 od 9 područja** → **skretnica: Klassisch ◀ ▶ Weiche** (ista komponenta kao odgovaranje u Weiche, W12) – izborom vrste duel odmah kreće.
2. Igra: samo odgovaranje. Pitanja / tvrdnje izmiješani po W4 (najviše dva zaredom iz istog područja).
3. Kraj: rezultat kad su oba gotova (uvijek asinkrono – W11).

**Posljedice za klasični duel (dosad: 5 rundi × 3 pitanja, izazivač bira temu po rundi, 24 teme, po rundama kad su oba online):**
- izbor područja seli se na početak (3 od 9) – biranje teme po rundi i pravilo „ponuđena tema se ne ponavlja“ otpadaju;
- 15 pitanja izmiješano po W4; **5 pitanja po području** (potvrđeno 28. 11.);
- 20 s po pitanju ostaje; način „po rundama kad su oba online“ se uklanja (W11);
- prikaz rundi u pregledu nakon duela → prikaz po pitanjima (ili po područjima) – Claude Code predlaže najjednostavnije.

**Weiche:**
- **Asinkrono, kao klasični duel (Sprint 19/30):** izazivač odmah igra svojih 90 s; protivnik kasnije igra **isti niz tvrdnji istim redom**; rezultat tek kad su oba gotova.
- **Niz:** pri stvaranju duela server složi niz od **≈ 80 tvrdnji** (u 90 s nitko ne stigne više od ~50–60) po pravilima W3, W4, W7, W8, W9 i pravilu neponavljanja (odj. 2).
- **Izazov:** isti ulazi kao klasični duel (Duell starten, Freund herausfordern, iz kartice igrača, Revanche) – uz izbor vrste duela.
- Rokovi, otvoreni / nasumični duel, gosti, Fahrschein – **sve isto kao klasični duel** (O1, O5); poseban Elo (O2); izlazak usred igre = poraz (O8).

## 5. Podaci (posebne tablice – W5)

Prijedlog za Claude Code (konačne nazive i stupce odrediti nakon čitanja postojeće sheme `duell_fragen`, `duelle`, `duell_runden`):

**`weiche_aussagen`** – izvedeni podaci, uvijek se mogu ponovno generirati iz `duell_fragen`:
- `id` (stabilan: npr. `<duell_frage_id>_<indeks odgovora 0–3>` – ponovno generiranje ne smije pokvariti stare duele)
- `frage_id` → `duell_fragen.id`, `frage` (tekst – nakon W9 skraćivanja), `antwort` (tekst prikazanog odgovora)
- `richtig` (boolean) – **nikad u preglednik prije odgovora** (isto načelo kao `duell_fragen.antworten`)
- `bereich` (jedno od 9 područja), `thema` (grupa Kataloga), `schwierigkeit`, `liga`
- `erklaerung` (iz odgovora), `unsicher` (boolean – automatska provjera), `aktiv`, `test`

**`weiche_duelle`** – duel: igrači, izabrana 3 područja, niz tvrdnji (popis id-jeva), status, rokovi, rezultati (točno / greške) oba igrača.

**`weiche_antworten`** – po igraču i tvrdnji: odgovor (richtig/falsch), točno da/ne, vrijeme od početka (ms).

**Neponavljanje:** pri slaganju niza isključiti tvrdnje čije je **pitanje** (`frage_id`) igrač već vidio – u Weiche **ili** u klasičnom duelu (`duell_runden` / odgovori klasičnog duela). Isto pravilo dodati i u klasični duel (pitanja viđena u Weiche ne dolaze u klasični).

**9 područja:** ista podjela kao Statistik → Wissen (raspored Kataloga, `content/katalog/e01/gruppen.yaml`; u bazi `duell_fragen.bereich` / `thema`). Claude Code provjerava da se svako pitanje može pridružiti jednom od 9 područja.

## 6. Generiranje tvrdnji (editor – „sve s pitanjima i u editoru“)

- Skripta u `B_App/editor` (npr. `npm run weiche`, uz postojeći `duell.mjs`) + prikaz u editoru (broj tvrdnji po području, izostavljena pitanja s razlogom, `unsicher`).
- Koraci: učitati aktivna duel-pitanja → izostaviti `nicht_dazu` (W8) → prepoznati pozivanje na ponuđene odgovore (W9: izostaviti ili skratiti – popis uzoraka u skripti, izvještaj svih skraćenih) → za svako preostalo pitanje 4 tvrdnje → automatska provjera sumnjivih (npr. odgovor koji se pojavljuje kao točan u drugom pitanju iste teme sa sličnim tekstom; prazni/predugi tekstovi) → `unsicher` → učitavanje u bazu (npr. `npm run supabase:weiche`, `-- --trocken`, `-- --ohne-test`) u obrocima kao `supabase:duell`.
- Skripta usput ispisuje koliko pitanja otpada po W8 i W9 i koliko tvrdnji ostaje po području (samo izvještaj, ne poseban korak – odluka 28. 11.).
- `unsicher` tvrdnje ne ulaze u igru dok ih Claude (u projektu) ne pregleda – popis kao Excel/CSV u `content/duell/weiche/`.

## 7. Server i brzina

- **Provjera na serveru** (odluka 17. 11.: odgovori se provjeravaju na serveru) – točnost tvrdnje nikad u pregledniku prije odgovora.
- Igra traži povratnu informaciju odmah (zbog −5 s), pa svaki potez ide na server (Edge Function `fahrt` ili nova akcija). Supabase je u Frankfurtu – očekivano desetci ms;
  **Claude Code mjeri** stvarno kašnjenje s mobitela. Sat se zaustavlja dok se čeka odgovor servera (da kašnjenje ne kažnjava igrača).
- Server bilježi vrijeme svakog odgovora i sam računa preostalo vrijeme i kraj (klijent samo prikazuje).
- Sljedeća tvrdnja (bez točnosti) šalje se zajedno s odgovorom na prethodni – nema praznog čekanja.

## 8. Odluke o otvorenim pitanjima (Kresimir 28. 11. 2026)

| # | Pitanje | Odluka |
|---|---|---|
| O1 | Troši li Weiche **Fahrschein**? | **da** – isto kao klasični (jedan izazov = jedan Fahrschein) |
| O2 | **Rang** | **poseban Elo za Weiche** (klasični zadržava svoj) |
| O3 | **Ime u igri** | **„Klassisch“ / „Weiche“** |
| O4 | 9 područja i za klasični duel | **da** (W3, W10) |
| O4b | Klassisch: raspodjela 15 pitanja | **5 po području** |
| O5 | Gosti, otvoreni i nasumični duel, rok 24 h | **sve isto za oba duela** |
| O6 | **Regio** pitanja | **nema posebnih Regio pitanja ni Regio izbora u duelu** – Regio pitanja su upakirana u zajednički skup (unutar 9 područja), isto za oba duela. Claude Code provjerava kako su Regio duel-pitanja (`liga = de-regio-…`, `bereich = regional`) sada označena i pridružuje ih jednom od 9 područja. |
| O7 | Bahnpunkte, statistika, Erfolgi | **računa se isto kao klasični duel + nekoliko novih Erfolga** – razrada u odj. 8a (potvrđeno 28. 11.) |
| O8 | Igrač izađe usred igre | **izgubio** – izlazak usred igre = poraz (po O5 vrijedi za oba duela). **Kratki prekid veze do ~10 s ne računa se kao izlazak; oba igrača izašla → oba poraz**, nitko ne dobiva bodove za pobjedu (potvrđeno 28. 11.). |

### 8a. Bahnpunkte, statistika i Erfolgi za Weiche (O7 – potvrđeno 28. 11.)

**Bahnpunkte – isto kao klasični duel:** iste vrijednosti za pobjedu / neriješeno / poraz kao klasični (iz admina „Erfolge“, nakon smanjenja u 37-06);
poraz izlaskom (O8) = vrijednost za poraz. Dnevne granice i zamjena za karte (200 → 1 Fahrschein) vrijede jednako.

**Postojeći Duell-Erfolgi broje oba duela** (npr. „gewonnene Duelle“ broji pobjede u Klassisch i Weiche zajedno).

**Statistika (Duell-statistika 37-01, Statistik 37-10/37-12):** prekidač **Alle · Klassisch · Weiche**; za Weiche dodatno: najbolji rezultat (najviše
točnih u 90 s), prosjek točnih po duelu, točnost (%), Elo Weiche uz Elo Klassisch. Ljestvica duela: zasebna za svaki Elo.

**Novi Erfolgi** (po pravilima kataloga v2 – 8 razina Holz … Diamant, pragovi iz simulacije prosječnog igrača kao u 37-07; nazivi prijedlog):

| Erfolg | Što broji | Razine (prijedlog, simulacija može promijeniti) |
|---|---|---|
| **Weichensteller** | pobijeđeni Weiche-duelli | 1 · 5 · 15 · 30 · 60 · 120 · 250 · 500 |
| **Schnellzug** | najbolji rezultat u jednom Weiche-duelu (točni u 90 s) | 15 · 20 · 25 · 30 · 35 · 40 · 45 · 50 |
| **Fehlerfrei** | Weiche-duelli bez ijedne greške uz najmanje 15 točnih | 1 · 3 · 10 · 25 · 50 · 100 · 200 · 400 |

**Andenken (jednokratno):** „Erste Weiche“ (prvi odigrani Weiche-duel) · „Beide Gleise“ (isti dan pobjeda u Klassisch i u Weiche).

## 9. Što Kresimir testira (kad sprint bude izveden)

1. Duell starten → protivnik → 3 od 9 područja → skretnica Klassisch / Weiche – isti tok za obje vrste do zadnjeg koraka; izazov iz kartice igrača / Freundeslige / Revanche preskače izbor protivnika. Skretnica izbora izgleda i radi isto kao skretnica u Weiche (povlačenje, gumbi, ← / →).
1a. Klassisch: nakon starta nema biranja područja; 15 pitanja izmiješano, najviše dva zaredom iz istog područja; uvijek asinkrono (nema čekanja na protivnika po rundama).
2. Pitanje gore, odgovor dolje; povlačenje lijevo/desno, gumbi i tipke ← / → rade.
3. Netočan odgovor: sat skoči −5 s; točan: bez kazne; brojač točnih raste.
4. Nikad isto pitanje dvaput u jednom duelu; najviše dvije tvrdnje zaredom iz istog područja.
5. Nema pitanja „Was gehört nicht dazu?“ ni „Welches dieser …“.
6. Protivnik dobiva isti niz istim redom; rezultat tek kad su oba gotova.
7. Pregled nakon duela: točan odgovor i objašnjenje uz svaku tvrdnju.
8. Neriješeno: jednako točnih → manje grešaka pobjeđuje.
9. Mobitel (mobilni podaci): nema primjetnog čekanja između tvrdnji.
10. VoiceOver/TalkBack: gumbi „richtig“ / „falsch“ čitljivi.
11. Pitanje viđeno u Weiche ne dolazi u klasičnom duelu (i obrnuto).
12. Weiche troši jedan Fahrschein; Elo Weiche zaseban od Elo Klassisch.
13. Izlazak usred igre (zatvoriti aplikaciju / drugi prikaz) → duel izgubljen; kratki prekid veze (do ~10 s) nije izlazak; oba izašla → oba poraz.
14. Bahnpunkte nakon Weiche kao nakon klasičnog duela; novi Erfolgi i Andenken se dodjeljuju (odj. 8a).

## 10. Prompt za Claude Code (kad Kresimir da znak)

```
Komunikacija na hrvatskom. Prije rada pročitaj B_App/CLAUDE.md i A_Doku/AC_Sprint/ZZ_kasnije/47_Sprint_Weiche_Duell.md (cijeli).
Pravila: ne testiraj bez mog zahtjeva (samo tsc / deno check / parser SQL-a), git, deploy i SQL radim ja, ništa ne briši
(kopije u _tmp), sve s pitanjima mora biti i u editoru, tekstovi u de-DE.json, zlatna pravila UI/UX.
Preduvjet: Sprintovi 44 (višejezičnost – temelj) i 46 (editor) su gotovi; sve nove tablice od prvog dana s igrom (spiel).
Korak 1 (pa stani): plan izvedbe po odjeljcima 4–8 i popis datoteka koje mijenjaš – javi mi prije izmjena.
Odluke iz odj. 8 i 8a vrijede; ništa što nije zapisano ne odlučuj sam – pitaj me. Na kraju svakog koraka upiši „Stanje provedbe“ na dno dokumenta 47
i napiši mi što trebam pokrenuti (SQL, naredbe) i što testirati.
```

---

## Dodatak – ostalo iz razgovora 28. 11. 2026

Naziv („WieWeit? – Quiz“), domene, više jezika, Abo i obiteljski Abo, Google i Apple prijava, samo PWA i bez obavijesti – **odlučeno 28. 11.**,
zapisano u `A_Doku/AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md` (u projektu `claude/wieweit-odluke-2026-11-28.md`).

## Ulaz iz Sprinta 44-03b (odluka Kresimira 28. 11. 2026: „stupci sada, funkcije u 47“)

U ovom sprintu, uz novi početak duela, **sve funkcije duela postaju svjesne igre** (oko 25 funkcija – popis u dokumentu 44, „Stanje provedbe“ 44-03):
- `duelle.spiel`, `duell_suche.spiel`, `duell_wertung.spiel` postoje od 44-03b (zadano `standard_spiel()`, danas `de`); funkcije ih još ne pune ni čitaju.
- Protivnik (izazov, nasumično, poveznica, Revanche) i pitanja (`duell_fragen.liga`) **samo iz iste igre**; traženje (`duell_suche`) po igri.
- **Elo posebno za svaku igru (O6):** ključ `duell_wertung` → `(user_id, spiel)`, `on conflict (user_id, spiel)`, ljestvica i profil po igri.
- Weiche tablice od prvog dana sa stupcem igre.
