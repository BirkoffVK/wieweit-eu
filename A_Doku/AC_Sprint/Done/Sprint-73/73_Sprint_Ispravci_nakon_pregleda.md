# Sprint 73 – ispravci nakon ponovljenog pregleda (igra i admin)

Izvor: dva pregleda od 8. 12. 2026. sa snimkama ekrana.
Status: **složeno 8. 12.; svih 11 podsprintova izvedeno 8. 12. (odjeljak „Izvedeno“ u svakoj datoteci), SQL izveden. Čeka build/deploy Kresimira i otvorene odluke (vidi „Otvoreno nakon izvedbe“).**

## Otvoreno nakon izvedbe (8. 12.)

- 73-10 #2 tablica „Zadnje vožnje“ – uzrok nije u kodu; provjeriti nakon deploya admina.
- 73-10 #17 brzina admina – nije izmjereno (treba mjerenje u pregledniku, F12 › Network).
- 73-06 #5 „Ganze Strecke“ tijekom vožnje ne pokazuje cilj (cilj je namjerno skriven) – odluka.
- 73-11: Stihl u području Znanost (premještaj = nova šifra); veliko početno slovo u prikazu odgovora (pravilo u kodu, i „pješice“ iz 73-09); prijenos novih pv na kopije pitanja u drugim skupinama – odluke.
- ~~73-08 #4 Lernen: rečenice po liniji~~ – izvedeno (73-08b).
- 73-03: rod u es / it / fr nije pregledan.
- ~~73-04: stranice kolodvora otkrivale današnji cilj~~ – ispravljeno u bazi (73-04b).

- Pregled igre: [72_Ponovljeni_pregled_test_2026-12-08.md](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md)
- Pregled admina: [72_Ponovljeni_pregled_admin_2026-12-08.md](../Sprint-72/72_Ponovljeni_pregled_admin_2026-12-08.md)
- Snimke (179): [`../Sprint-72/snimke/`](../Sprint-72/snimke/) – `gost-…` / `prij-…` = igra, `admin-…` = admin; `de` / `hr` = jezik; `mob` (375 px) / `pc` (1280 px).

## Kako raditi (za Opus u VS Codeu)

1. Prije rada pročitaj `B_App/CLAUDE.md` i `A_Doku/AA_Strategija/wie-weit-izvor-istine.md`.
2. Uzmi **jedan** podsprint (datoteka `73-NN_….md`). Svaki je samostalan: nalaz → snimka → što napraviti → gdje.
3. **Nalazi su već provjereni u pregledniku 8. 12.** – ne otvaraj test ni admin da ih ponovno potvrđuješ. Snimku otvori alatom Read (putanja je uz svaki nalaz). Ono što *nije* provjereno piše izričito u odjeljku „Otvoreno“.
4. Stupac **„Gdje“ je pretpostavka po nazivu datoteke** – kod pri pregledu nije otvaran. Potvrdi u kodu prije izmjene.
5. Tekstovi sučelja: izvor je baza (Supabase). Izmjena ide kroz `web/texte/*.json` odnosno `web/texte-admin/*.json` + SQL u `migrations/`, kako je rađeno u Sprintu 72. Master je njemački; hr i en su prijevodi istog značenja.
6. Git: samo čitanje. Bez commita i pusha. Build i deploy radi Kresimir (igra: prvo web `npm run build`, zatim worker `npm run deploy`; admin: build + `npx wrangler@4 deploy`).
7. Na kraju podsprinta dopiši u njegovu datoteku odjeljak **„Izvedeno“** (što, koje datoteke, koji ključevi, koji SQL) – kao u Sprintu 72.

## Odluke Kresimira (8. 12.)

| Tema | Odluka |
|---|---|
| Postotak na bilanci („60 % der Strecke erobert“) | **Mijenja se oznaka, ne mjera.** Mjeri se udaljenost u km od maksimalno moguće trase; statistike i prikazi su u % osvojene trase. Oznaka i objašnjenje ⓘ moraju to reći. → 73-02 |
| „Bundesliga“ / „Regio-Liga“ | **Više ne postoje.** Postoji samo jedna liga, različita po jeziku i jezičnoj varijanti. Sve stare nazive ukloniti u igri i adminu. → 73-04, 73-09 |
| „Tvoja karta“ (9,5 % ↔ Statistika 91,8 %) | **Treba provjera** odakle se čita, pa ispravak. → 73-07 |
| „Zamijeni buduće pakete“ (admin) | **Ostaje glavni gumb** – utječe samo na ono što će tek biti odigrano. Nije nalaz. |
| Izlaz iz službene vožnje | **Da, treba** – izlaz s potvrdom i jasnom posljedicom. → 73-05 |
| Kartica „Testni podaci“ u adminu | **Ostaje i na produkciji.** „Stvori testne podatke“ dobiva potvrdu prije pokretanja; e-adresa u obrascu ostaje vidljiva. → 73-09 |
| Naziv jedine lige | **Bez imena.** Samo „Ljestvica“; gdje treba razlikovati, dodaje se jezik („Ljestvica · hrvatski (Hrvatska)“). Duel tema „Nogomet i Bundesliga“ (nogometna) ostaje. → 73-04, 73-09 |
| Prag upozorenja za zalihu paketa | **Manje od 14 dana** = boja upozorenja. → 73-10 #6 |

## Podsprintovi

| # | Naslov | Aplikacija | Prioritet | SQL / tekstovi |
|---|---|---|---|---|
| [73-01](73-01_Font_i_sirina_stranice.md) | Font „ć / đ“ i širina stranice na PC-u | web (+ admin font) | A | ne |
| [73-02](73-02_Postotak_i_bilanca_dana.md) | Postotak osvojene trase i bilanca dana | web | A | tekstovi |
| [73-03](73-03_Tekstovi_bez_padeza.md) | Tekstovi bez padeža i roda; sitni tekstovi | web | A | tekstovi |
| [73-04](73-04_Jedna_liga_Putovanja_Kolodvori.md) | Jedna liga: Putovanja i Kolodvori | web | A | tekstovi |
| [73-05](73-05_Voznja_pitanje_i_stoperica.md) | Vožnja: istek, stoperica, prijelazni izgled | web | A / B | tekstovi |
| [73-06](73-06_Karta.md) | Karta: nazivi, vozilo, „Ganze Strecke“ | web | B | ne |
| [73-07](73-07_Tvoja_karta_Statistika_Putnik.md) | Tvoja karta (provjera), Statistika, Putnik | web | A / B | možda |
| [73-08](73-08_Duel_Ucenje_putokaz.md) | Duel, Učenje, putokaz | web | B | tekstovi |
| [73-09](73-09_Admin_tekstovi_i_stanja.md) | Admin: brojač odgovora, opasni gumbi, nazivi | admin | A | tekstovi |
| [73-10](73-10_Admin_izgled_i_brzina.md) | Admin: izgled, Editor, mobitel, brzina | admin | B | ne |
| [73-11](73-11_Sadrzaj_pitanja.md) | Sadržaj pitanja i odgovora (nije kod) | sadržaj | – | sadržaj |

**Predloženi redoslijed:** 01 → 02 → 03 → 04 (vidi ih svaki igrač) → 09 (admin, kratko) → 05 → 07 → 06 → 08 → 10. 73-11 se radi odvojeno, u razgovoru, ne u kodu.

## Što nije dirano i ne treba dirati

Sve iz tablica „Što iz Sprinta 72 radi“ u oba pregleda (poglavlje 2) – potvrđeno da radi.
