# Sprint 85 – Skretnica (Weiche): duel točno / netočno iz postojećih duel-pitanja

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **izveden 12. 12. (i 85-05) – baza U BAZI, kod čeka build/deploy (igra → Worker → admin).**

## Osnova

Igra, pravila i tok već su odlučeni 28. 11. 2026: **`Done/Sprint-85/47_Sprint_Weiche_Duell.md`** (W1–W12, O1–O8, Erfolgi 8a) – vrijede i dalje,
osim promjena niže. Pri početku izvedbe 47 se premješta u ovu mapu kao prilog.

Ukratko (47): 90 s, točno → dalje, netočno −5 s; rezultat = broj točnih; uvijek asinkrono; isti niz tvrdnji za oba igrača;
prikaz: gore pitanje kako je u bazi, dolje **jedan od 4 odgovora**, igrač bira točno / netočno (povlačenje, dva gumba, tipke ← / →).

## Što se promijenilo od 28. 11. (zato ovaj sprint)

1. **Više jezika i skupina.** Duel je po skupini i jeziku (`duell_fragen.zielgruppe`, `duell_texte` po jeziku). Tvrdnja zato nije tekst
   nego **par (pitanje, ponuđeni odgovor)** – tekst dolazi iz `duell_texte` na jeziku igrača. **Bez prijevoda i bez API-ja**:
   Skretnica odmah postoji na svim jezicima na kojima postoji duel.
2. **Iz jednog pitanja 4 tvrdnje:** 1 točna + 3 netočne (`duell_optionen.richtig`). Aktivnih pitanja ~146.000 (svi jezici) → ~580.000 tvrdnji;
   po skupini ~11.000–13.000 pitanja → ~45.000–52.000 tvrdnji.
3. **Izuzeci (stanje baze 12. 12.):**
   - `typ = 'nicht_dazu'` – 128 pitanja (W8: ne koriste se).
   - Pitanja koja se pozivaju na ponuđene odgovore („Welches dieser …“, „… der folgenden“, „davon“) – u de-DE **1.398 od 12.719 (11 %)**.
     W9 je predvidio skraćivanje; s 15+ jezika skripta to ne može pouzdano → **u prvoj verziji izostaviti** (prepoznavanje po jeziku: popis izraza
     po jeziku ili oznaka u `pruefung` pri sljedećem prolazu druge sesije).
4. **Kategorije:** W3 je predvidio 9 velikih područja za oba duela; danas klasični duel radi s 24 grupe. Sprint 82 daje ikone za oba
   (24 + 9). → odluka O1.

## Koraci

### 85-01 Baza: tvrdnje
- Tablica `weiche_aussagen` (frage_id, opcija nr, richtig, zielgruppe, thema / bereich, aktiv) – puni je SQL funkcija iz aktivnih duel-pitanja
  (bez tekstova); izuzeci iz točke 3. Osvježavanje kad se promijeni izdanje duela (okidač ili gumb u adminu).
- Nastavak po 47 odj. 5 (duel tablice, niz od ~80 tvrdnji, Elo za Weiche, Fahrschein).

### 85-02 Server (Edge / SQL)
- Stvaranje duela, niz, provjera odgovora na serveru (točnost nikad u pregledniku prije odgovora), rezultat – po 47 odj. 4, 7.

### 85-03 Igra
- Zajednički početak (protivnik → područja → Klassisch / Weiche), komponenta skretnice, sat, pregled nakon duela – po 47 odj. 3.

### 85-04 Admin
- Izdanja › Duel: broj tvrdnji po skupini, izuzeto (s razlogom), gumb „Osvježi tvrdnje“.

### 85-05 Erfolgi, statistika, provjera, deploy
- Po 47 odj. 8a i 9.

## Odluke (prije izvedbe)

| # | Pitanje | Prijedlog |
|---|---|---|
| O1 | 9 područja (W3) ili 24 grupe za izbor u duelu | Odluka Kresimira; Skretnica radi s oba (tvrdnja nosi i grupu i područje). |
| O2 | Pitanja s pozivom na odgovore (11 %) | U prvoj verziji izostaviti; kasnije skraćivanje u drugoj sesiji. |
| O3 | Igra s više jezika (CH) | Kao klasični duel: isti niz, svaki igrač na svom jeziku. |

## Odluke Kresimira (12. 12. 2026)

- **O1: 9 velikih područja** za Skretnicu (izazivač bira 3). Klasični duel ostaje s 24 grupe (nije mijenjan).
- **O2: pitanja s pozivom na ponuđene odgovore izostavljena** (kasnije skraćivanje u drugoj sesiji).
- O3 po prijedlogu: isti niz za oba igrača, svaki na svom jeziku.

## Izvedeno (12. 12. 2026, Claude Code)

Skretnica je **vrsta postojećeg duela** (`duelle.variante` = klassisch | weiche) – izazov, otvoreni duel, poveznica, Revanche, nasumični par, rokovi,
Fahrschein i Bahnpunkte ostaju isti (47 O1, O5). Izazivač na početku (prije prvog odgovora) bira **Klassisch ◀ ▶ Weiche** (ista skretnica kao u igri, W12),
Weiche → 3 od 8 područja s pitanjima („regional“ nema duel-pitanja) → igra odmah. Redoslijed izbora (vrsta prije područja) razlikuje se od 47 W10
jer klasični duel bira temu po rundi.

- **85-01 baza** (`migrations/Done/20261212420000_sprint85_01_weiche.sql` + `…450000_…po_jeziku`, `…460000_…modus`, izvedeno):
  `weiche_fragen` (pitanje → jezik, područje, razlog izostavljanja), `weiche_verweis()` (izrazi po jeziku: de, en, hr/sr/bs, fr, it),
  `weiche_fragen_auffrischen(p_jezik)`. Stanje: **127.479 pitanja = ~510.000 tvrdnji**; izostavljeno 18.541 (poziv na odgovore, 7–16 % po jeziku) i 128 „nicht_dazu“.
  `duelle.variante`, `duelle.weiche_bereiche`; `weiche_niz` (80 tvrdnji, točnost samo na serveru), `weiche_spiel` (vrijeme po igraču),
  `weiche_antworten`, `weiche_wertung` (**poseban Elo**, O2).
- **85-02 server (SQL, bez Edgea):** `weiche_starten(duel, 3 područja)`, `weiche_niz_bauen` (bez nedavno viđenih pitanja oba igrača, stupanj 2 bez toga;
  najviše 2 zaredom iz istog područja; ≈ pola točnih), `weiche_zug(duel, odgovor)` – vrijeme drži server (90 − proteklo − 5 × greške, tolerancija 3 s),
  odgovor nosi rezultat, kod netočne tvrdnje i točan odgovor, i odmah sljedeću tvrdnju; `weiche_ende` (izazivač → protivnik, kao klasični),
  `weiche_abschliessen` (više točnih; jednako → manje grešaka; inače neriješeno; Elo), `weiche_detail` (pregled: tvrdnja, točan odgovor, objašnjenje,
  moj / protivnikov odgovor tek nakon kraja). `duell_schritt` (+ korak `weiche`, oznaka `weiche` kod izbora 1. runde), `duell_detail` (+ `variante`, rang po vrsti).
- **Proba (12. 12., transakcija poništena):** izazov → Weiche → 5 poteza (−5 s po grešci) → isteklo vrijeme → protivnik prihvaća, igra, rezultat, Elo, pregled – sve ispravno.
  Nalaz probe ispravljen: `modus` ne smije biti null (Skretnica = „ganz“).
- **85-03 igra:** `web/components/Weiche.tsx` (`VarianteWahl`, `WeicheBereiche`, `WeicheSpiel` – sat s poslužitelja, dok se čeka server sat stoji,
  povlačenje / gumbi / ← →, bljesak i zvuk točno / netočno; `WeicheTabelle` – pregled), uklopljeno u `Duell.tsx` (`DuellAnsicht`); `lib/server.ts`
  (`weicheStarten`, `weicheZug`, `weicheDetail`); CSS `.weiche*` (`globals.css`); tekstovi `duell.v_*`, `duell.w_*`, `tipp.weiche` (de/en/hr u bazi).
- **85-04 admin:** Inhalte › Izdanja – odjeljak „Weiche“ (pitanja, tvrdnje, izostavljeno po jeziku) i gumb „Aktualisieren“ (jezik po jezik, ~4 s po jeziku).
- **Provjera:** `tsc` igra i admin bez grešaka.

### 85-05 Erfolgi, statistika, popis (12. 12. 2026)

- **Baza** (`Done/20261212500000_sprint85_07_weiche_erfolge.sql`, `…510000_…meine_duelle_variante`, `…520000_…texte`): `fortschritt_duell` broji oba duela
  (duelle, pobjede, neriješeno, niz); „Perfektes Duell“, „Aufholjagd“ i Elo-Erfolg samo klasični. Nove metrike i Erfolgi (47 odj. 8a):
  **Weichensteller** (pobjede 1 … 500), **Schnellzug** (rekord 15 … 50 točnih), **Fehlerfrei** (bez greške uz ≥ 15 točnih, 1 … 400),
  Andenken **Erste Weiche** i **Beide Gleise** (isti dan pobjeda u obje vrste). Tekstovi de (obitelj) + en / hr; ostali jezici kroz Übersetzung.
  `weiche_profil()` (Elo, pobjede, rekord, prosjek točnih, točnost, ljestvica od 10 duela), `meine_duelle` + `variante`.
- **Igra:** Duell › Statistik – prekidač **Klassisch · Weiche** (`DuellProfil.tsx`, `Weiche.tsx` `WeicheStatistik`); popis duela: „Weiche · …“ ispred stanja.
- **Proba (poništena):** Skretnica do kraja → `weiche_duelle`, `weiche_best`, Andenken dodijeljen; profil i popis ispravni.
- **Ostaje:** osvježavanje `weiche_fragen` nakon promjene izdanja duela – gumb u adminu (Izdanja › Weiche).
