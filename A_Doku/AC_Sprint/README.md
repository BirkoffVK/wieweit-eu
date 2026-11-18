# Sprint dokumentacija — Wie Weit?

Ovaj direktorij definira prijelaz prototipa **Wie Weit?** iz dnevne igre sa šest ponuđenih stanica u portal putovanja zasnovan na **tri istaknute stanice dnevno**, službenoj dnevnoj vožnji, javnim stranicama putovanja i stanica te privatnom proizvodu **Meine Fahrtenbuch**.

## Redoslijed izvođenja

1. [00 — Glavni plan](00_MASTERPLAN_Tagesdreieck_Reisen_Fahrtenbuch.md)
2. [01 — Tagesdreieck: tri stanice dnevno](01_Sprint_Tagesdreieck_3_Stanice.md)
3. [02 — Identitet i prva službena vožnja](02_Sprint_Backend_Identitet_Prva_Sluzbena_Voznja.md)
4. [03 — Odgovori, moderacija, preračun i live podaci](03_Sprint_Odgovori_Moderacija_Preracun_Live.md)
5. [04 — Reisen, jučerašnji dan i glasanje](04_Sprint_Reisen_Jucerasnji_Dan_Glasanje.md)
6. [05 — Javne stranice stanica](05_Sprint_Stanice_Stranice_Statistike.md)
7. [06 — Meine Fahrtenbuch i pretplata](06_Sprint_Meine_Fahrtenbuch_Pretplata.md)
8. [07 — SEO, privatnost, sigurnost i operativa](07_Sprint_SEO_Privatnost_Operativa.md)
9. [08 — Migracija, QA i lansiranje](08_Sprint_Migracija_QA_Lansiranje.md)

## Pravilo odluka

Dokumente je predložio ChatGPT; **odluke se donose zajedno s Kresimirom**. Prije rada na sprintu Claude prolazi otvorena i
pretpostavljena pravila s Kresimirom; potvrđene odluke upisuju se u dokument s oznakom „odluka Kresimira, datum“.
Odluke iz razgovora imaju prednost pred prijedlozima u ovim dokumentima.

## Pravilo interpretacije

Ovi dokumenti opisuju ciljano ponašanje. Ako se razlikuju od starijih dokumenata ili komentara u kodu, primjenjuju se odluke iz ovoga paketa. Posebno su nadjačane stare pretpostavke o šest dnevnih stanica, tri odredišta po polazištu i spremanju svakog ponovljenog pokušaja.

Claude prije svakog sprinta mora ponovno pročitati aktualni kod i provjeriti `git status`. Ne smije brisati niti prepisivati postojeće korisničke ili paralelne izmjene. Svaki sprint treba završiti zasebno provjerljivim stanjem, bez automatskog slanja na udaljeni repozitorij.

## Stanje provedbe

| Sprint | Stanje | Datum |
|---|---|---|
| 01 Tagesdreieck | ✅ gotovo, testirano | 17. 11. 2026 |
| 02 Identitet i službena vožnja | ✅ 02a baza ✅, 02b Edge Function ✅, 02c igra ↔ Supabase ✅, 02d račun e-poštom ✅ (Scaleway, testirano); 02e Fahrgast ✅ – **sprint gotov** (kontakt@wieweit.com: **Zoho Mail Free** ✅ 18. 11. – Google Workspace odbačen, prijava blokirana) | 18. 11. 2026 |
| 03 Odgovori, moderacija, preračun | 🟡 odluke 18. 11. ✅; 03a baza (red za pregled) ✅ testirano; 03b preračun ✅; 03c admin stranica – lokalno radi (18. 11.), objava čeka; 03d igra ✅; 03e rijetkost, cron, e-pošta ✅ (ponoć provjeriti 19. 11.); 03f → Editor-aplikacija (kasnije); 03g LLM-pomoć ✅; objava admina ⏳ | 18. 11. 2026 |
| 04–08 | ⏳ nije započeto | |

Detalji provedbe su na kraju svakog sprint dokumenta (odjeljak „Stanje provedbe“). Tekuće stanje cijelog projekta: projektni dokument `claude/wieweit-stanje.md` i `B_App/CLAUDE.md`.
