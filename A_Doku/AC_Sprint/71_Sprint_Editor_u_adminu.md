# 71 – Sprint: Editor u adminu (specifikacija, nacrt 7. 12. 2026)

> **Stanje:** nacrt za pregled (Kresimir). Ništa se ne gradi prije potvrde.
> Zamjenjuje nacrt Sprinta 46 (lokalni editor, YAML) – odluke od tada: Supabase je jedini izvor istine, sve se uređuje u adminu,
> ciljne skupine i izdanja (7. 12. 2026). Stari editor (`B_App/editor`) ide u `B_App/_arhiva/` kad editor u adminu preuzme Katalog.

## 1. Odluke (Kresimir 7. 12. 2026)
1. **Editor je dio admina** – nova glavna stavka „Editor“, ista prijava i zaštita (Cloudflare Access), isti izgled, ista baza.
2. **Pitanje i odgovori nose polje ciljne skupine** (za koji jezik i područje vrijede). Isto izvorno pitanje (npr. 06.01.01) može postojati
   u više skupina; šifra je jedinstvena **unutar skupine**.
3. **Pomoć KI-ja** po postojećem sustavu (kao KI-provjera u Antworten): editor složi prompt → kopiraj → zalijepi u LLM → odgovor u drugo
   polje → „Primijeni“. Bez API-ja.
4. **Redoslijed:** Katalog → Duel → Weiche.

## 2. Što editor radi – postupak de-DE od 7. 12. kao ekrani
| Korak | Ručno 7. 12. | U editoru |
|---|---|---|
| Izbor | skripta + klasifikacija K1–K6 | popis po skupini · izdanju · grupi, s oznakama i kvalitetom podataka |
| Pitanje | – | tekst, granice, oznake K1–K6, status, izdanje, skupina; izbacivanje iz skupine |
| Odgovori | TSV + izmjene | tablica: dodaj (šifra sama), isključi (šifra ostaje), aliasi, učestalost A–F |
| Kvaliteta | ručna procjena | upozorenja: bez učestalosti, malo odgovora, dupli nazivi/aliasi, sumnjivi odgovori |
| Prijenos | SQL premještanje | premjesti u izdanje · kopiraj u drugu skupinu (start za prilagodbu) |
| Prilagodba | – | za skupinu (npr. de-AT): popis za zemlju, aliasi skupine, prijevod |
| Objava | generator | odobrenje (freigabe) u skupini → Plan igre › „Zamijeni buduće pakete“ |

## 3. Model podataka (71-01, SQL)
- `katalog_antworten.zielgruppe` (novo) – odgovor vrijedi u toj skupini; za postojeće = skupina pitanja.
- Jedinstvenost: `katalog_fragen (zielgruppe, code)` i `katalog_antworten (zielgruppe, code)` umjesto globalnog `code`.
  Pitanja bez skupine (ed_01 bazen) ostaju jedinstvena kao danas.
- **kat_id mora razlikovati skupine** (danas `kat_e<izdanje>_<šifra>`). Prijedlog: `kat_<skupina>_e<izdanje>_<šifra>`, npr.
  `kat_dede_e02_06_01_01`; za pitanja bez skupine ostaje `kat_e01_…`. Promjena za 168 pitanja de-DE = isti postupak kao 7. 12.
  (sve veze prepisane u jednoj transakciji; igrača još nema). Funkcije koje čitaju izdanje iz kat_id (`katalog_antwort_kod`) dobivaju
  novi format. **Za odluku:** ovaj format ili drugi.
- Tekstovi i dalje po jeziku (`*_text.sprache`); jezik skupine = `zielgruppen.sprache`.
- Oznake K1–K6 u bazu (stupci uz `geltung`, `antworten_art`): K3 `kultur`, K4 `listen_art`, K6 `fachgrad`; po odgovoru K6 opcionalno.
- Dnevnik promjena: svaka izmjena pitanja/odgovora u `admin_protokoll` (tko, što, staro → novo).

## 4. Ekrani (admin › Editor)
**4.1 Popis pitanja**
```
Editor  [Katalog] Duel Weiche
Skupina [de-DE ▾]  Izdanje [ed_02 ▾]  Grupa [sve ▾]  Status [svi ▾]  Traži [_______]
┌──────────┬──────────────────────────────┬────┬──────┬─────┬──────┬──────────┐
│ Šifra    │ Pitanje                      │ K6 │ Odg. │ pv  │ Odob.│ Upozor.  │
│ 06.01.01 │ Nenne ein Werkzeug, das …    │ 1  │  89  │100% │  ✓   │          │
│ 04.06.02 │ Nenne einen Nebenfluss …     │ 2  │  70  │ 98% │  ✓   │ 10 isklj.│
└──────────┴──────────────────────────────┴────┴──────┴─────┴──────┴──────────┘
[Kopiraj odabrana u skupinu …]  [Premjesti u izdanje …]  [Ukloni odobrenje]
```
**4.2 Pitanje** – zaglavlje (šifra, skupina, izdanje, status, odobrenje), tekst i granice na jeziku skupine, oznake K1–K6,
gumbi: Spremi · Ukloni iz skupine · Kopiraj u skupinu … · Povijest.

**4.3 Odgovori** (ispod pitanja)
```
Traži [____]  Prikaz: [aktivni ▾]   + Novi odgovor   [KI: nedostajući odgovori] [KI: učestalost] [KI: aliasi]
┌──────────────┬─────────────────┬──────────────────────┬────┬───────┬────────┐
│ Šifra        │ Naziv           │ Aliasi               │ Raz│ pv    │ Izvor  │
│ 06.01.01_001 │ Hammer          │                      │ A  │ 20000 │ claude │
│ 06.01.01_094 │ Dübel (novo)    │                      │ C  │  2000 │ claude │
│ 04.06.02_064 │ Saar  ⊘ isklj.  │                      │    │       │ wiki   │
└──────────────┴─────────────────┴──────────────────────┴────┴───────┴────────┘
```
- Razina A–F postavlja pv (A 20000 · B 6000 · C 2000 · D 600 · E 150 · F 40); ručni pv i dalje moguć; izvor `wiki` / `claude` / `ručno`.
- Isključi = `aktiv false`, šifra ostaje zauvijek; nova šifra = sljedeći broj (nikad ponovno iskorištena).
- Upozorenja: naziv = alias drugog odgovora, dupli nazivi, odgovor bez pv, < 25 odgovora.

**4.4 KI-pomoć** (isti tijek kao KI-provjera): gumb složi prompt u vidljivo polje → „Kopiraj prompt“ → odgovor u drugo polje →
„Primijeni“ → pregled promjena (novo / izmijenjeno) prije spremanja. Vrste:
| Prompt | Vraća | Primjena |
|---|---|---|
| Nedostajući odgovori | redci `naziv · aliasi · razina` | novi odgovori s novim šiframa |
| Učestalost | redci `šifra · razina` | pv po razini, izvor `claude` |
| Aliasi | redci `šifra · alias; alias` | dodani aliasi |
| Sumnjivi odgovori | redci `šifra · razlog` | prijedlog za isključivanje (potvrda) |
| Klasifikacija K1–K6 | `šifra pitanja · K1 · … · K6` | oznake pitanja |
| Prilagodba za skupinu | popis za zemlju + aliasi skupine | odgovori u ciljnoj skupini |
Prompt uvijek nosi pravila (njemački izvornik, pogled igrača u toj zemlji, samo očite greške, format odgovora).

**4.5 Kopiranje u skupinu** – izaberi pitanja → ciljna skupina → kopija pitanja i odgovora (ista šifra, nova skupina, `qa = neu`,
bez odobrenja) → prijevod (postojeći Batch prijevoda) → prilagodba (KI) → pregled → odobrenje.

## 5. Podsprintovi
- **71-01** model: `zielgruppe` na odgovorima, jedinstvenost po skupini, novi kat_id (+ prepisivanje veza), K-oznake u bazu, dnevnik.
- **71-02** Editor › Katalog: popis (4.1), pitanje (4.2), odgovori (4.3) – uređivanje, dodavanje, isključivanje, razine A–F.
- **71-03** KI-pomoć (4.4): nedostajući odgovori, učestalost, aliasi, sumnjivi.
- **71-04** skupine: premjesti u izdanje, kopiraj u skupinu, ukloni iz skupine (4.5) – uključuje izbor 5 od 7 za ed_02.
  Podijeljeno: **71-04a** izdanje + skupno odobrenje · **71-04b** kopiranje/uklanjanje (nakon 71-01b).
- **71-05** uvoz klasifikacije K1–K6 i rezultata iz `content/klassifikation/` u bazu; stari editor u `_arhiva`.
- kasnije: Duel (isti obrazac), Weiche.

## 6. Odluke Kresimira 7. 12. 2026 (odgovori na otvorena pitanja)
1. kat_id sa skupinom: **`kat_<skupina>_e<izdanje>_<šifra>`** (npr. `kat_dede_e02_06_01_01`).
2. **ed_01 dobiva skupinu de-DE** (kao ed_02).
3. **Svi admini smiju uređivati** (nema posebne uloge urednika).

## 7. Izvedeno
- **71-01a ✅ 7. 12. 2026** – `supabase/migrations/Done/20261207140000_sprint71_01a_zielgruppe_kat_id.sql` (skripta `supabase/alati/sprint71_01a.py`):
  ed_01 → de-DE; `katalog_antworten.zielgruppe` (126.262 odgovora, okidač upisuje skupinu novim odgovorima); obje kolone NOT NULL;
  kat_id = `kat_dede_e01_…` / `kat_dede_e02_…` (generirani stupac, `SET EXPRESSION`); sve veze prepisane (povijest, statistika,
  paketi, dani, znanje igrača – nijedna viseća); 5 funkcija čita kat_id s oznakom skupine (`fragen_texte`, `katalog_kod_der_frage`,
  `katalog_frage_text`, `katalog_antwort_kod`, `katalog_antwort_neu`; `wissen_fahrt` je već prihvaćao oznaku); težina unutar
  (skupina, izdanje): ed_01 855/428/214, ed_02 96/48/24.
- **71-01b ✅ 7. 12. 2026** – `Done/20261207170000_sprint71_01b_skupina_u_kljucu.sql` (skripta `supabase/alati/sprint71_01b.py`):
  `zielgruppe` i u `katalog_fragen_text`, `katalog_antworten_text`, `katalog_objave`; ključevi `(edition, zielgruppe, code[, sprache | spiel, tag])`,
  strani ključevi s kaskadom pri brisanju i promjeni; `code_uidx` → `(zielgruppe, code)`. **Broj nove šifre odgovora i dalje preko svih
  skupina** (ista šifra = isti odgovor svugdje). Okidač `katalog_zielgruppe_setzen`: redak bez skupine dobiva skupinu roditelja samo ako je
  jednoznačna, inače greška. 18 funkcija i 2 pogleda spajaju po skupini; `fragen_texte`, `katalog_frage_text`, `katalog_antwort_kod`,
  `katalog_kod_der_frage`, `katalog_antwort_neu`, `tag_sprache_texte` traže pitanje po kat_id; `katalog_antwort_text(šifra, jezik[, kat_id])`.
  Übersetzung: šifra jednom, upis u sve skupine s tom šifrom kojima jezik nedostaje (postojeći tekst se ne prepisuje). Proba s kopijom u
  hr-HR (poništena): vlastiti kat_id `kat_hrhr_e02_…`, novi odgovor u kopiji `_090` ne vidi se u de-DE. Stari uvoz iz YAML-a
  (`web/scripts/supabase-katalog.mjs`) → `_arhiva/kod_2026-12-07/`. K-oznake K3/K4/K6 idu s uvozom klasifikacije (71-05).
- **71-02 ✅ 7. 12. 2026 (SQL izveden, admin čeka build + deploy)** – `Done/20261207150000_sprint71_02_editor_katalog.sql`:
  RPC `admin_ed_optionen`, `admin_ed_fragen`, `admin_ed_frage`, `admin_ed_frage_speichern`, `admin_ed_antwort_speichern`,
  `admin_ed_antwort_aktiv`, `admin_ed_antwort_neu` (svi admini, dnevnik `ed_*`; pv odgovora vrijedi za sve jezike; dupli naziv/alias
  odbijen; nova šifra = sljedeći broj, nikad ponovno). Admin: nova stavka **Editor › Katalog** (`components/EditorKatalog.tsx`,
  `app/editor/katalog/`): postavke (skupina · izdanje · grupa · prikaz · traži) → popis (težina, odgovori, bez pv, isključeni, odobrenje)
  → pitanje (tekst, granice, K1, K2, odobrenje; pločice) → odgovori (novi s razinom A–F; tablica: naziv, aliasi, razina, pv, izvor,
  Spremi, Isključi/Uključi; oznaka „novo“; dupli crveno). Tekstovi `admin.ed_*` (de/hr/en), Hilfe „Šest područja“.
- **71-03 ✅ 7. 12. 2026 (bez SQL-a, admin čeka build + deploy)** – KI-pomoć u Editor › Katalog između pitanja i odgovora
  (`components/EditorKi.tsx`, koristi RPC iz 71-02). Četiri gumba: nedostajući odgovori (`Naziv|Alias; Alias|Razina`), učestalost
  (`Šifra|Razina`), aliasi (`Šifra|Alias; Alias`), sumnjivi (`Šifra|Razlog`). Prompt na jeziku skupine (zasad samo njemački izvornik
  `admin.ed_ki_p_*`), s pitanjem, granicama i popisom aktivnih odgovora; pravilo pogleda igrača i „samo očite greške“. Odgovor KI-ja
  → „Pregledaj“: tablica prijedloga s kvačicama i napomenama (već postoji, nepoznata šifra, sukob aliasa, nepoznata razina → C;
  sumnjivi neoznačeni) → „Primijeni (n)“: novi odgovori s novim šiframa / pv po razini (izvor `claude`) / dodani aliasi / isključivanje.
  Klasifikacija K1–K6 i prilagodba za skupinu dolaze s 71-04/71-05.
- **71-04a ✅ 7. 12. 2026 (SQL izveden, admin čeka build + deploy)** – `Done/20261207160000_sprint71_04a_editor_izdanje.sql`:
  strani ključevi na `(edition, code)` (tekstovi pitanja, odgovori, tekstovi odgovora, objave) dobili `ON UPDATE CASCADE`;
  interna `katalog_kat_id_umschreiben(staro, novo)` prepisuje sve veze (povijest, statistika, pravila, brojači, paketi, dani, znanje
  igrača, gruppen_antworten); RPC `admin_ed_umziehen(zg, edition, codes[], ziel)` (dnevnik `ed_umzug`, težine ponovno izračunate) i
  `admin_ed_freigabe(zg, edition, codes[], freigabe)` (dnevnik `ed_freigabe`). Probno premještanje 02.01.01 (transakcija poništena):
  100 odgovora, 300 tekstova i 2 paketa s novim kat_id, staro bez ostatka. Admin: kvačice u popisu (i „označi sve“) → traka
  „Označeno n · u izdanje [▾] · Premjesti · Odobri · Ukloni odobrenje · Poništi oznake“; premještanje uz potvrdu i napomenu
  „Zamijeni buduće pakete“. **Izbor 5 od 7 za ed_02:** Izdanje ed_02 + Grupa → označi 2 → u izdanje ed_01 → Premjesti; na kraju
  Plan igre › Generator › „Zamijeni buduće pakete“.
- **71-04b ✅ 7. 12. 2026 (SQL izveden, admin čeka build + deploy)** – `Done/20261207180000_sprint71_04b_kopija_u_skupinu.sql`:
  `admin_ed_kopieren(zg, edition, codes[], ziel)` – isto izdanje i šifre, svi tekstovi i svi odgovori (i isključeni), bez odobrenja; pitanje
  koje ciljna skupina već ima se preskače (dnevnik `ed_kopie`). `admin_ed_entfernen(zg, edition, codes[])` – samo ako šifra postoji i u drugoj
  skupini (`editor:jedina_skupina`) i pitanje nikad nije bilo u igri ni u paketu (`editor:u_igri`) (dnevnik `ed_entfernt`). Proba (poništena):
  2 kopirana, ponovno 0 + 1 preskočeno, uklanjanje kopije radi, obje zaštite rade. Admin: u traci „u skupinu [▾] · Kopiraj · Ukloni iz skupine“.
  Tijek za novu skupinu: kopiraj → (Übersetzung ako jezik nedostaje) → prilagodba (KI-pomoć) → odobri → Generator.
- Zastarjelo: `web/scripts/katalog.mjs` / `pruefen.mjs` čitaju još YAML (`content/katalog/`) – u `_arhiva` sa starim editorom (71-05).
