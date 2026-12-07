# hr-HR – ed_02 za ciljnu skupinu hrvatski / Hrvatska

Radna mapa za drugu ciljnu skupinu **hr-HR**. Osnova: `A_Doku/AA_Strategija/wie-weit-ciljne-skupine-i-ed02.md`, izvor pitanja = de-DE ed_02
(168 pitanja, `../de-DE/`). Pregled 7. 12. 2026 (Claude, u razgovoru, bez agenata).

## Sadržaj
- `_izvoz/<grupa>.tsv` – izvoz iz baze 7. 12. 2026 (de-DE ed_02 s hr tekstovima strojnog prijevoda od 6. 12., samo čitanje).
  Stupci: `frage_code · antwort_code · aktiv · de · de_aliase · pv · hr · hr_aliase`; redak `#` = pitanje (de, hr, granice).
- `izmjene/<grupa>.txt` – sve izmjene po grupi (čitljivo, može se ispravljati; sintaksa u `alati/apply.py`).
- `<grupa>.tsv` – rezultat: `frage_code · antwort_code · aktiv · de · hr · hr_aliase · aenderung · napomena`.
- `neu/01_hr.txt` – nova pitanja grupe 01 samo za hr-HR.
- `alati/izvoz.py` (JSON iz baze → `_izvoz/`), `alati/apply.py <grupe>` (izmjene → `<grupa>.tsv`, javlja duplikate),
  `alati/view.py <grupa> [pitanja]` (kratki prikaz), `alati/sql_hrhr.py` (→ `supabase/migrations/20261207200000_hrhr_ed02.sql`).

## Pravila pregleda (7. 12. 2026)
- Pogled hrvatskog igrača: naziv kakav se u Hrvatskoj stvarno koristi (*Ivica i Marica, Izvrnuto obrnuto, ulješura, šarafciger*).
- Nazivi mjesta: hrvatski egzonim samo kad je ustaljen (*Beč, Budimpešta, Kišinjev*); izmišljeni prijevodi vraćeni na izvorni naziv
  (*Neuburg an der Donau*, ne „Neuburg na Dunavu“; *Schreckhorn*, ne „Strašni rog“).
- Hr aliasi: kolokvijalni i regionalni izrazi (*francuz, colštok, hilti, ringišpil*), stručni sinonimi, kratki oblik imena.
  Bez njemačkih naziva kao aliasa (bez miješanja jezika); kvačice i padeži se ne upisuju (prepoznavanje ih samo oprašta).
- Automatski: vlastito ime jednako u de i hr → kraći oblici iz de aliasa (*Klagenfurt, Krems*); `kratko` (npr. „Nacionalni park X“ → „X“);
  veliko početno slovo kao u de popisu.
- Dva odgovora koja su na hrvatskom isti pojam → drugi se **isključuje u hr-HR** (šifra ostaje; npr. Zahnweh = Zahnschmerzen = *zubobolja*).
- Posjećenost (pv) se prepisuje iz de retka; za nova pitanja procjena A–F (A 20000 · B 6000 · C 2000 · D 600 · E 150 · F 40).

## Stanje 7. 12. 2026
- **159 pitanja** se kopira u hr-HR; 9 se ne kopira jer K1 ne pokriva Hrvatsku (01.01.10, 01.01.11, 01.02.07, 01.03.08, 01.05.11, 01.05.12,
  03.01.10, 04.01.04, 04.06.02).
- Odgovori: 1.142 ispravljena hr naziva, 85 novih prijevoda (odgovori dodani u de 7. 12.), 790 redaka s novim hr aliasima,
  112 kratkih aliasa, 82 automatska, 292 isključena u hr-HR. Ukupno 6.282 hr retka mijenja SQL (uključujući veliko početno slovo).
- **Grupa 01** (njemačka geografija) za hr-HR: Dunav (01.01.13) + 6 novih pitanja – Sava ili Drava (01.01.14), Dalmacija (01.02.12),
  Istra ili Kvarner (01.02.13), sjedište županije (01.03.18), Slavonija (01.04.13), turističko mjesto na Jadranu (01.05.19); 272 odgovora.
- Grupe 03 i 04 imaju za hr-HR 6 odnosno 5 pitanja (izbor 5 od 7 i dalje moguć).
- Preostale napomene provjere duplikata su lažne (kostur riječi): Poloj/Polje, Nintendo DS/DSi, Wii/Wii U.

## Sljedeće
1. ~~SQL~~ **izveden 7. 12. 2026** (`migrations/Done/20261207200000_hrhr_ed02.sql`). Provjera: hr-HR ed_02 = 165 pitanja (159 + 6),
   11.863 aktivnih i 471 isključenih odgovora, nijedan aktivan bez hr naziva; de-DE ed_02 nepromijenjen (168).
2. U adminu Editor › Katalog, skupina hr-HR, ed_02: pregled, izbor 5 od 7 po grupi, odobrenje.
3. Skupina hr-HR: `zielgruppen.izdanja = {02}` i `aktiv` kad bude spremna; Generator › „Zamijeni buduće pakete“ (hr-HR).
