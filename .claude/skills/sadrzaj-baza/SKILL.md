---
name: sadrzaj-baza
description: Haiku Batch i upis sadržaja u bazu za Wie weit? - procjena troška i odobrenje, slanje i preuzimanje, česte greške Batcha, SQL datoteke, izvođenje, seljenje u Done, provjera baze, registar i VACUUM. Koristi prije svakog slanja u Batch i kad pitanja, odgovori, prijevodi ili duel idu u Supabase.
---

# Batch i baza

## Haiku Batch

- **Samo Haiku** (`claude-haiku-5-5`). Sonnet radi iz pretplate, preko agenata.
- Slanje bez `--da` samo ispiše procjenu. Pokaži procjenu i traži „da“; jedno „da“ za cijeli dogovoreni posao vrijedi i za ponavljanje palih paketa unutar tog iznosa.
- Stvarni trošak je često 2-3 puta veći od procjene po znakovima, kod prijevoda najviše. Reci to unaprijed, a na kraju javi stvarni iznos iz `batch/stanje.json`.
- Ključ se čita iz korisničke mape. Nikad ga ne ispisuj i ne stavljaj u datoteke projekta.
- Razmišljanje: **poznatost bez** (`thinking: disabled`), **pisanje, provjera i prijevod s** (`effort: low`, sastavljanje pitanja `high`).
- `custom_id` smije imati samo slova, brojke, `_` i `-` (do 64 znaka), pa točke u šiframa zamijeni.
- Prazan ili prekinut odgovor je najčešće `max_tokens`: smanji paket i ponovi samo taj.
- Šalji sve lige usporedno, čekaj u pozadini i u međuvremenu radi drugo.

## SQL

- Datoteke u `B_App/supabase/migrations/`, ≤ 0,9 MB, ime `<vrijeme>_<posao>_<igra>_NNN_….sql`; abecedni red = red izvođenja.
- `insert … on conflict do nothing`, `freigabe = false`, `qa = '00'`. Prije izvođenja usporedi zbroj redaka u SQL-u s konačnim popisima.
- **Tuđe datoteke u `migrations/` ne diraj** (druga sesija ili raniji sprint).

## Upis

- Radi po izvoru i u obrocima, nikad cijela tablica odjednom; igra radi dok se upisuje. Nikad `VACUUM FULL`.
- Više datoteka: `B_App/tools/izdanje/izvedi_sql.ps1 -Uzorak "<uzorak>*.sql"`. Izvodi redom, seli u `Done/`, staje na grešci i pri ponovnom pokretanju nastavlja.
- Upis u bazu traži dozvolu. Ako je izvođenje odbijeno, ne zaobilazi ga: pripremi sve do kraja i daj Kresimiru gotovu naredbu za klik.
- Jedna datoteka (iz `B_App/web`, putanja **apsolutna**): `npx supabase db query --remote --yes -f "C:/…/datoteka.sql"`. Čitanje: `--read-only` umjesto `--yes`.

## Nakon upisa

1. Usporedi bazu s konačnim popisima: pitanja, odgovori i tekstovi po ligi **i jeziku**; `freigabe` mora biti 0.
2. `izdanje.py registar <razina> <igra>` za svaku ligu.
3. Statistika tablica: pogledaj `pg_stat_user_tables`. Baza to često sama napravi; `VACUUM (ANALYZE)` samo ako fali.
4. Razlikovne riječi (`_tmp/razlikovna/generiraj.ts` ili čarobnjak, korak „Izdanje gotovo“).
5. Zapis: dokument sprinta i memorija, s brojkama i stvarnim troškom.
6. **Složeni dani nose vlastitu kopiju** pitanja i odgovora (`daily_offer_content.full_day`): promjena u katalogu ne ulazi u dane koji su već složeni. Nakon svake dopune ili ispravka ponovno složi pogođene dane bez vožnji, s istom rutom i paketom (`raspored_tag(…, true)`; obrazac: `20261229152000_dani_osvjezi.sql`). Dan s vožnjama vraća `gesperrt`; ondje se mijenja samo popis pojedinog pitanja (obrazac: `content/izdanja/ed_03/nac/dopuna_hr_pjesme/gradi.ts`).
7. **Pregled lista po jezicima:** izvoz radi po jezicima koje pitanje stvarno ima, ne samo po `quelle_sprache` (Kavkaz: izvor `uk`, tekstovi az/hy/ka). Prije upisa pokreni provjeru pisma (`content/izdanja/ed_03/ir/pregled_29_12/rad/pismo.mjs`): nalazi nazive u krivom pismu.

8. **Brisanje vožnji ne vraća brojače.** `fahrt_histogramm`, `daily_summary`, `bahnhof_tag`, `frage_zaehler` (+ `_sprache`, `answer_daily_stats`) i `statistik_tag` zadržavaju obrisane vožnje („102 vožnji danas“ umjesto 6, 29. 12.), i za buduće dane. Nakon brisanja probnih vožnji ponovno ih sve izračunaj iz `journeys`; obrasci: `Done/20261229200000` do `20261229204000_…_iz_voznji.sql`.

Odobrenje, `admin_izdanje_status` i objava su Kresimirovi.
