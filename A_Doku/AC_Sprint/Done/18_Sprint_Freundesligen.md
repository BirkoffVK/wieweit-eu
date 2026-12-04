# 18 — Sprint Freundesligen: dovršetak (prijatelji = privatne lige)

> **Tko izvodi:** Claude (Opus) u sesiji s PC-om. Prebaciti u `A_Doku/AC_Sprint/18_Sprint_Freundesligen.md`.
> **Izvor:** Kresimir 22. 11. 2026 (s mobitela). Zamjenjuje nacrt `18_Sprint_Freunde.md` (zasebna prijateljska lista) –
> **odluka Kresimira 22. 11. 2026: prijatelji su privatne lige**, posebne liste prijatelja nema.
> **Stanje:** odluke L1–L5 donesene 22. 11. 2026. Sprint 13 i 15 testirani 22. 11. 2026 (Kresimir: „radi“) – izvedba.
> **Redoslijed:** 16 Bahnhöfe → 17 Reisen → **18 Freundesligen** → 19 Duell → 20 Bodovi i postignuća → pretplata.
> (Duel bira protivnika iz Freundesliga, zato su lige preduvjet.)

## 0. Prije početka (obavezno)
1. `B_App/CLAUDE.md`; `A_Doku/AC_Sprint/13_Pozivnice_i_lige.md`; `15_Sprint_UX_Konto_Freundesliga.md`; `19_Sprint_Duell.md`.
2. Kod: `web/components/Ligen.tsx`, `Konto.tsx`, `Fahrgast.tsx`, `lib/server.ts`, migracija Sprinta 13 (`liga_*`,
   `einladung_*`, `liga_grenzen`, `meine_ligen`).
3. Kresimirovi nalazi iz testa 13/15 upisati u odjeljak 2.

**Pravila rada (kao Sprint 15):** hrvatski u komunikaciji, njemački („du“) u igri; git, deploy, SQL Editor i `npm install`
samo Kresimir; build/preglednik samo uz dozvolu; ništa se ne briše; tajne nikad u chat; nema e-pošte osim nužne (kod za
prijavu); odluke s Kresimirom, **prijedlog Claude** nije odluka; na kraju „Što je ugrađeno“ + testna lista.

## 1. Odluke Kresimira
- **20. 11. 2026 (Sprint 13):** ligu gradi, organizira i poziva svaki prijavljeni član; gost ulazi pozivnicom; liga do
  100 članova; bez pretplate danas i jučer, s pretplatom više dana i više liga.
- **20. 11. 2026 (Sprint 15):** naziv „Freundesliga“ / „Freundesligen“, navigacija 👥 „Freunde“.
- **22. 11. 2026:**
  - **Prijatelji su privatne lige** – nema zasebne liste prijatelja; „moji prijatelji“ = članovi mojih Freundesliga.
  - **Netko može biti u više privatnih liga.**
  - **Broj članova i ukupan broj liga možda ograničiti pretplatom, ali tako da prosječni igrač ne treba pretplatu.**
    (Konačni brojevi u fazi pretplate; do tada vrijede brojevi iz `liga_grenzen`.)

## 2. Nalazi iz testa 13/15
- Kresimir 22. 11. 2026: Sprint 15 „sve radi“, Sprint 13 „radi“ – bez nalaza.

## 3. Pitanja (uz svako prijedlog Claude)
- **L1 – odluka Kresimira 22. 11. 2026: bez pretplate osnovati 3, član u 10 liga** (s pretplatom npr. 20 / 50; liga do
  100; konačno u fazi pretplate). Polazni tekst: sada bez pretplate gradi 2 / član u 5 liga, s
  pretplatom 10 / 30, liga do 100. *Prijedlog Claude:* bez pretplate **gradi 3, član u 10**, liga do 100 – obitelj, posao,
  prijatelji, klub i još pokoja stanu bez pretplate; s pretplatom npr. 20 / 50. Brojevi ostaju u bazi (`liga_grenzen`),
  promjena bez novog koda. Konačno u fazi pretplate.
- **L2 „Deine Mitspieler“ – odluka Kresimira 22. 11. 2026: da.** Jedan popis svih ljudi iz mojih Freundesliga (bez duplikata, s oznakom u kojim ligama smo
  zajedno) – odatle izazov na duel (Sprint 19). *Prijedlog:* da, na stranici 👥 Freunde ispod popisa liga.
- **L3 Blokiranje – odluka Kresimira 22. 11. 2026: da.** Igrač može blokirati drugog igrača (ne vidi njegove izazove, nikad nasumično uparen; u zajedničkoj
  ligi i dalje vidljiv u tablici). *Prijedlog:* da – potrebno za duel s nasumičnim igračima.
- **L4 Online-oznaka – odluka Kresimira 22. 11. 2026: samo uz dozvolu igrača** u Fahrgastu („Online-Status zeigen“),
  zadano isključeno.
- **L5 Što član vidi o drugom članu – odluka Kresimira 22. 11. 2026 (kako je predloženo):** ime, Heimat (ako je upisan), današnja vožnja u tablici lige tek kad ju je završio,
  zajedničke lige, (Sprint 19) međusobni dueli; nikad e-pošta.

## 4. Što se gradi (nakon testa i pitanja)
- Ispravci iz testa 13/15 (odjeljak 2).
- Ograničenja prema L1 (`liga_grenzen`, tekstovi „N von M …“).
- „Deine Mitspieler“ (L2) i kartica igrača (ime, Heimat, zajedničke lige; kasnije „Duell“).
- Blokiranje (L3), po potrebi online-oznaka (L4).
- Izvoz podataka (DSGVO) uključuje članstva i blokade; brisanje računa ih briše.

## 5. Model podataka (dopuna Sprintu 13, prijedlog Claude)
| Tablica / polje | Opis |
|---|---|
| `liga_grenzen()` | novi brojevi prema L1 (bez pretplate / s pretplatom) |
| `blockiert` | `user`, `blockiert_user`, `erstellt` (jednosmjerno) |
| `profiles` (+) | `online_zeigen` (bool, zadano false), `zuletzt_online` (ako L4) |
| funkcije | `meine_mitspieler()` (članovi mojih liga bez duplikata, zajedničke lige), `spieler_blockieren` / `spieler_entblocken` |

## 6. Nije u sprintu
Duel (19), bodovi i postignuća (20), konačna pravila pretplate, pretraga igrača po imenu, chat.

## 7. Što je ugrađeno (Claude, 22. 11. 2026 – provjereno `tsc` i SQL na lokalnom Postgresu, bez builda i preglednika)
Kopije izmijenjenih datoteka: `B_App/web/_tmp/sprint18-vorher-2026-11-22/` (`.txt`).

- **Migracija** `supabase/migrations/Done/20261122200000_sprint18_freundesligen.sql` (idempotentna, provjerena dvaput na
  lokalnom Postgresu 16 sa svim migracijama 02–16 i testnim podacima: 3 igrača, 2 lige, blokada, uklanjanje, spajanje):
  - `liga_grenzen`: bez pretplate **3 / 10**, s pretplatom 20 / 50, liga do 100 (L1);
  - `profiles.online_zeigen` (zadano false), `profiles.zuletzt_online`; `online_einstellen(p_an)`, `online_melden()` (L4);
  - tablica `blockiert` (jednosmjerno, briše se s računom), `spieler_blockieren`, `spieler_entblocken` (L3);
  - `meine_mitspieler()`: članovi mojih Freundesliga bez duplikata, zajedničke lige, ime, gost, Heimat (stanica ili
    mjesto), blokiran, online (samo uz dozvolu, zadnjih 5 min); plus blokirani koji više nisu u mojim ligama (L2, L5);
  - `ligen_merge` (spajanje uređaja s računom) prenosi i blokade; `daten_export` (DSGVO) + Freundesligen i blokade.
- **Igra:**
  - 👥 Freunde: ispod liga **„Deine Mitspieler“** – redak po igraču (🟢 online, „Gast“, „blockiert“, zajedničke lige);
    dodir otvara karticu: Heimat, „Gemeinsam in:“ (poveznice na lige), „Blockieren“ s potvrdom i objašnjenjem /
    „Blockierung aufheben“; ispod popis blokiranih koji više nisu u ligama; redak o vlastitom online-statusu → Fahrgast.
  - Fahrgast → „Dein Name im Spiel“: prekidač **„Online-Status zeigen“** (zadano isključeno).
  - Igra javlja „online“ pri otvaranju, povratku u karticu i svake 4 minute – samo ako je prekidač uključen (oznaka na
    uređaju, bez poziva inače).
  - Izvoz podataka (Fahrgast → Daten) sadrži Freundesligen i blokade.
- Tekstovi granica u igri dolaze iz baze („N von 3 eigenen Freundesligen“, „in N von 10 möglichen“).
- `fahrt` (Edge Function) se ne mijenja – spajanje računa već poziva `ligen_merge`.

## 8. Testna lista za Kresimira – ✅ migracija 18 izvršena i testirano 22. 11. 2026 (Kresimir: „radi sve“)
1. **SQL Editor:** `20261122200000_sprint18_freundesligen.sql` (cijela datoteka → Run). **Prije** testa igre – igra čita
   novo polje `online_zeigen`.
2. `npm run mobil` (ili build + Worker) → 👥 Freunde: ispod liga „Deine Mitspieler“ – svaki igrač jednom, i kad je u dvije
   tvoje lige („2 gemeinsame Freundesligen“).
3. Dodir na igrača: Heimat (ako ga je upisao), „Gemeinsam in:“ otvara ligu; „Blockieren“ → objašnjenje → potvrda →
   „· blockiert“; u tablici lige igrač je i dalje vidljiv; „Blockierung aufheben“.
4. Organizator ukloni blokiranog igrača iz lige → on ostaje u „Blockiert (nicht mehr in deinen Freundesligen)“ s „Aufheben“.
5. Granice: tekst „0 von 3 eigenen Freundesligen“ i „in N von 10 möglichen“; četvrta vlastita liga bez Aboa → poruka.
6. Fahrgast → „Online-Status zeigen“ uključi na jednom uređaju; na drugom (drugi igrač u istoj ligi) za najviše par minuta
   🟢 uz ime; isključi → 🟢 nestaje (najkasnije za 5 min).
7. Fahrgast → Daten → izvoz: sadrži `freundesligen` i `blockiert`.
8. Gost s blokadom se prijavi e-poštom (spajanje) → blokada ostaje.
