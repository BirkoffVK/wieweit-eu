# Sprint 98 – zdravlje baze: brže admin funkcije, rad na sadržaju dok igrači igraju

Stanje: **98-01…04 IZVEDENI 17. 12. 2026** (Kresimir „da“); 98-05 (ponovno mjerenje) za tjedan dana. Nastao 17. 12. 2026.

## Izvedba (17. 12. 2026)

| # | SQL (`B_App/supabase/migrations/Done/`) | Provjera | Prije → poslije |
|---|---|---|---|
| 98-01 | `20261217130000_sprint98_01_pogled_tezine.sql` | stari i novi pogled: 9.473 / 9.473 retka, **0 razlika** | jedan izvor 6,6 s → 0,14 s (hladno 1,2 s) |
| 98-02 | `20261217131000_sprint98_02_tezina_po_izvoru.sql` – `katalog_stufen_aktualisieren(izvor, izdanje)`; `admin_pakete_igra`, `admin_ed_umziehen` (staro + novo izdanje), `admin_ed_entfernen` zovu verziju po izvoru; cijela verzija dobila zaključavanje | snimka hr-HR 338 / 338, 0 razlika | osvježavanje 17 s → 0,13–0,54 s; paketi igre ≈ 24 s → ≈ 1 s (procjena: snimka + zaliha) |
| 98-03 | `20261217132000_sprint98_03_ko_plan.sql` – zaliha iz de-DE, ostale šifre iz snimke | zaliha 152 / 152, 0 razlika | 17,6 s → 1,1 s |
| 98-04 | pravila u `B_App/CLAUDE.md` („Rad na bazi dok igrači igraju“) | – | – |

Kod igre, admina i Edgea nije mijenjan (iste funkcije, isti argumenti i rezultati; nova je samo `katalog_stufen_aktualisieren(text, text)`,
pravo izvođenja postgres + service_role kao i stara).

Kresimir (17. 12. 2026): pripremanje novih izdanja mora ići bez straha dok igrači paralelno igraju. Slaganje paketa treba ubrzati.
Ovo vrijedi za zdravlje cijelog sustava, ne samo za ed_04.

## Polazište

**Instanca baze** (`pg_settings`): `shared_buffers` 256 MB, `effective_cache_size` 768 MB (≈ 1 GB RAM), 2 paralelna radnika,
`work_mem` 3,5 MB. Baza ima 4,47 GB, a samo `katalog_antworten_text` 1,1 GB. Velike tablice ne stanu u memoriju.
Upit koji pročita cijelu veliku tablicu ide s diska i iz memorije istiskuje podatke koje trebaju igrači. Zato je pravilo
**„uvijek po izvoru, nikad cijela tablica“** važnije od same brzine.

**Potrošnja od 15. 12. 20:37 do 17. 12.** (≈ 40 h): baza je radila ≈ 56 min, gotovo sve admin i rad na sadržaju; igrači se ne vide.

| Funkcija | Poziva | Prosjek | Udio |
|---|---|---|---|
| `admin_pakete_igra` | 58 | 23,8 s | 41 % |
| `katalog_stufen_aktualisieren` (samostalno) | 2 | 20–25 s | – |
| `zajednicki_plan_erzeugen` (KO plan) | 1 | 17,6 s | – |
| `admin_kurz_stand` | 93 | 2,1 s | 6 % |
| `admin_izdanja_pregled` | 37 | 1,2 s | 1 % |
| `admin_raspored_rute_zamijeni` | 15 | 1,4 s | 1 % |
| `admin_raspored_anwenden` | 69 | 0,8 s | 2 % |
| `admin_izvor_jezici`, `admin_stanje_snimi_izvor` | 135, 229 | 0,6 s, 0,3 s | 5 % |
| `vacuum (full) katalog_antworten_text` | 1 | 44 s | – |

## Nalazi

### N1 – pogled težine računa krivim redoslijedom
`katalog_fragen_spiel` (CTE `top5`) najprije spoji pitanja izvora s tekstovima odgovora samo po (izdanje, izvor, jezik), a tek onda
po odgovoru. Za hr-HR to je 338 pitanja × 41.056 odgovora = **13,9 mil. međuredaka**.
- jedan izvor: **6,6 s**; svi izvori: **16,5 s** (puni prolaz kroz 3,1 mil. tekstova, sort na disk).
- Prepisano (spoj `katalog_antworten` → `zielgruppen` → `katalog_antworten_text` po šifri odgovora, bez nepotrebnog spoja s pitanjem):
  jedan izvor **0,25 s** (26 ×), svi izvori 15,3 s. **Rezultat isti: 0 razlika** (usporedba svih redaka: kat_id, stufe, bereich).

### N2 – paketi jedne igre preračunavaju težinu svih izvora
`admin_pakete_igra` → `katalog_stufen_aktualisieren()` = `delete` cijele `katalog_stufen` + `insert` iz cijelog pogleda (≈ 17 s),
zatim `pakete_erzeugen_jezik` još jednom čita pogled za taj izvor (≈ 6,6 s). Ukupno ≈ 24 s za jednu igru.
Isto zovu `admin_ed_umziehen` i `admin_ed_entfernen`. `katalog_stufen` čitaju `tag_fragen_bauen` (dani igre), `admin_bestand`,
`admin_ed_fragen`, `admin_ed_frage` – snimka je dobra zamisao, samo se ne smije svaki put graditi cijela.

### N3 – KO plan čita pogled za svih 48 izvora
`zajednicki_plan_erzeugen` uzima područje, težinu i podgrupu „iz de-DE, inače prve skupine“, ali čita pogled za sve izvore (17,6 s).
de-DE ima svih 152 KO pitanja.

### N4 – ostalo je prihvatljivo
`admin_kurz_stand` (1,8 s za hr-HR) i brojači izvora rade po izvoru preko indeksa; vrijeme je čitanje s diska (hladna memorija), ne loš
plan. Ne dirati sada; ponovno izmjeriti nakon 98-01…03.

### N5 – zaključavanje
`VACUUM FULL` drži **ACCESS EXCLUSIVE** zaključavanje cijele tablice: dok traje (44 s za `katalog_antworten_text`), nitko ne može čitati
odgovore – ni igra. Obični `VACUUM (ANALYZE)` ne zaključava čitanje ni pisanje.

## Podsprintovi

| # | Što | Očekivano |
|---|---|---|
| 98-01 | `katalog_fragen_spiel` prepisan (isti stupci, isti rezultat; provjera 0 razlika prije i nakon zamjene) | izvor 6,6 s → 0,25 s |
| 98-02 | `katalog_stufen_aktualisieren(p_zielgruppe, p_edition)` – osvježi samo taj izvor i izdanje (`delete … where zielgruppe = … and edition = …` + `insert` iz pogleda za taj izvor); bez argumenata ostaje cijela (rijetko, gumb). `admin_pakete_igra` osvježava samo izvore igre; `admin_ed_umziehen` / `admin_ed_entfernen` samo izvor koji mijenjaju | paketi igre 24 s → ≈ 1 s |
| 98-03 | `zajednicki_plan_erzeugen`: zaliha iz pogleda filtriranog na de-DE (filtar ide u particiju → 0,25 s); šifre koje de-DE nema – iz ostalih izvora samo za te šifre | 17,6 s → < 1 s |
| 98-04 | Pravila rada uz igrače (u `B_App/CLAUDE.md` i uputu izdanja): nikad `VACUUM FULL` dok igra radi – samo `VACUUM (ANALYZE)` (FULL samo uz dogovor, noću); veliki UPDATE / INSERT po izvoru i u obrocima ≤ 1 MB; teške admin funkcije s `pg_advisory_xact_lock` (dvije se ne vrte istodobno); brojanja i preračuni uvijek po izvoru, nikad cijela tablica | – |
| 98-05 | Ponovno mjerenje: `pg_stat_statements` nakon tjedan dana rada (reset prije), popis najskupljih upita igrača kad dođe promet | – |

98-01…03 su zamjene funkcija i pogleda (`create or replace`), bez promjene podataka i bez promjene koda igre, admina ili Edgea.
Pogled se mijenja s istim stupcima istim redom (inače `create or replace view` odbija). SQL piše i izvodi Claude; prije zamjene usporedba
starog i novog rezultata, nakon zamjene ista usporedba i vrijeme za tri izvora (hr-HR, de-DE, en-GB).

## Kasnije (ne sada)

- **Instanca (compute):** ≈ 1 GB RAM uz 4,5 GB bazu je dovoljno za današnji promet (gotovo samo admin). Kad dođu igrači, prvi lijek je
  veća instanca (više RAM-a za indekse vožnje, duela i dana), ne brisanje sadržaja. Odlučiti prema 98-05.
- Šifre duel opcija u `inhalt_codes` (3,07 mil. redaka, ≈ 0,5 GB): provjeriti tko ih koristi prije bilo kakvog prijedloga.
