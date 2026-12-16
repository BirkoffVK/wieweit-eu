# Metoda: sadržaj za novu ciljnu skupinu (prijevod / prilagodba) – Haiku Batch + Claude

Dogovor Kresimira 10. 12. 2026, nakon Vožnje de-AT i de-CH (dva jezika za **0,08 $**, sve u bazi isti dan).
**Ova pravila vrijede za sve sljedeće prijevode i prilagodbe** (Vožnja, Duel, Lernen; sr-RS, bs-BA, en-US/CA/AU, novi jezici).

> **Od Sprinta 79 (Kresimir 10. 12. 2026: „ja radim sam … AI promptom koji ja kopiram u LLM i rezultat vratim u čarobnjak“)** postoji i put
> **bez Claudea i bez API-ja**: čarobnjaci u adminu slažu prompt, Kresimir ga kopira u bilo koji LLM, odgovor lijepi natrag, admin provjeri i upiše.
> Novi izvor pitanja › korak 5 (polazište + razlike T/R/A/N/X ili prijevod svega – isti postupak kao `_tmp/voznja_*`), Novo izdanje › nova pitanja,
> Novi jezik sučelja › sučelje i Erfolgi, Nova karta › nazivi, tekstovi i slike kolodvora. Batch (Übersetzung › Batch) ostaje za velike količine.
> Pravila ispod vrijede kad prijevod radi Claude (batch).

## Zlatna pravila
1. **Prvo razgovor i plan**, tek onda rad. Plan kaže: izvor, ciljne skupine, koraci, procjena troška.
2. **Model za batch je samo Haiku 5.5** (Anthropic Batch API, ključ u `%USERPROFILE%\.anthropic_wieweit_key`). **Sonnet se ne pušta bez razgovora**:
   što će raditi, procjena troška, zašto nam treba. (Pouka iz duela: Sonnet pregled = 22 $ od 27 $, na nevažne pojmove.)
3. **Nijedan batch bez izričitog „da“** i ispisane procjene (`posalji` bez `--da` samo ispiše procjenu).
4. **Skripta prije modela**: sve što se može strojno (kopija, ß → ss, pravopis, oznake, provjere šifri) radi skripta, besplatno.
   Model dobiva samo ono što skripta ne može.
5. **Model predlaže, ne piše u sadržaj**: Haiku vraća prijedloge (izmjene), kopija ostaje netaknuta dok se prijedlozi ne pregledaju.
6. **Pregled radi Claude sam, u chatu, do kraja**: dobro primijeni, krivo ili sumnjivo izbaci – bez pitanja Kresimiru, bez ljudskog uzorka.
   Pojedini pojam je nevažan u zbroju svih odgovora; vrijeme, tokeni i novac nisu.
7. **Što nedostaje, dopiše Claude u chatu** (lokalna pitanja, procjena učestalosti) – limit chata se koristi pametno, API se ne troši.
8. **Upis u bazu bez odobrenja** (`freigabe = false`, `qa = '00'`), skupina ostaje neaktivna; odobrenje i uključivanje su u adminu
   (Editor › Katalog, Inhalte › Izdanja). SQL izvodi Claude (≤ 1 MB po datoteci) i premješta u `migrations/Done/`.
9. **Stanje uvijek na disku**: radni folder s `README.md` (stanje + brojke + trošak) i bilješka u memoriji.
10. Prompt caching samo ako je zajednički dio upita velik (≥ nekoliko tisuća tokena); za kratke upute ne vrijedi.
11. **Geografija mora pripadati zemlji skupine.** Pouka iz en-US/CA/AU (10. 12. 2026): en-GB je iz de-DE naslijedio pitanja
    „city on the Rhine / Danube“ i „town on the North Sea / Baltic Sea“. Tekst pitanja zvuči općeeuropski, ali su popisi pretežno njemačka mjesta
    (Xanten, Büsum). Ta su pitanja prošla u tri nove skupine, pa je naknadno trebalo izbaciti 15 pitanja u 7 varijanti. Zato se u koraku 2,
    **prije batcha**, pregledaju sva geografska pitanja izvora: grupe 01, 02 i 05, pitanja s `geltung` koji nije zemlja skupine, rijeke, mora, jezera,
    planine i prijevoji. Ne gleda se samo tekst pitanja, nego **porijeklo odgovora**. Ako je većina odgovora iz zemlje koja nije zemlja skupine,
    pitanje se izostavlja i zamjenjuje lokalnim. Izvor se ne smatra čistim samo zato što je već varijanta (en-GB, hr-HR …): nosi i ono što je on naslijedio.
    Popis izostavljenih pitanja s brojem odgovora ide u `README.md` prije slanja batcha.
12. **Sadržaj skupine samo na jeziku skupine** (Kresimir 10. 12. 2026): ne dodaju se de/hr retci ni prijevodi samo radi ujednačenosti s drugim
    varijantama. Procjena učestalosti novih odgovora upisuje se u redak jezika skupine. Raniji uzorak (AT/CH) ne kopira se slijepo.

## Tijek (6 koraka)
| # | Korak | Tko / čime | Trošak |
|---|---|---|---|
| 1 | **Izvoz izvora iz baze** (read-only, `npx supabase db query --remote --read-only`) → `izvor/*.json` | skripta | 0 |
| 2 | **Kopija u ciljnu skupinu**: zielgruppe, `qa = '00'`, strojne izmjene (npr. de-CH ß → ss, stari oblik ostaje alias); izostaviti sadržaj vezan uz zemlju izvora (geografija) i označiti pitanja za preformulaciju; provjere (duple šifre, tekst bez odgovora, odgovor bez pitanja) | skripta | 0 |
| 3 | **Haiku batch** – samo prilagodba: novi aliasi (regionalni nazivi), poznati lokalni odgovori koji nedostaju (najviše 5 po pitanju), tekst pitanja vezanog uz zemlju, isključenje odgovora koji zbog novog teksta ne vrijedi. Izlaz u kratkom formatu (`= šifra` ili blok `Q/T/A/N/X`), paketi po ~4 pitanja, `effort: low`. Najprije procjena, pa „da“, pa slanje | Haiku 5.5, Batch | Vožnja AT+CH: 0,08 $ |
| 4 | **Pregled prijedloga**: svaki redak ok / krivo / sumnjivo; krivo i sumnjivo izbaciti (brojevi redaka zapisani u skripti); skripta primijeni ostalo, preskače alias koji već postoji kod bilo kojeg odgovora istog pitanja (nema dvoznačnosti) | Claude u chatu + skripta | 0 |
| 5 | **Dopuna**: procjena učestalosti za nove odgovore (razina 1–5 → pv kao percentil postojećih odgovora pitanja, `pv_quelle = 'schaetzung'`); lokalna pitanja umjesto izostavljenih (5 po skupini, 2 jackpota po pitanju; samo na jeziku skupine, pravilo 12) | Claude u chatu + skripta | 0 |
| 6 | **SQL i upis**: `final/` → `migrations/<datum>_<vrsta>_<izdanje>_<skupina>_NN.sql` (`jsonb_populate_recordset`, bez generiranih stupaca) → izvesti → provjera brojki u bazi → `Done/`. **Vožnja: zatim razlikovne riječi** (Sprint 92) za skupinu i svaki njezin jezik – `B_App/_tmp/razlikovna/generiraj.ts <skupina>:<jezik> … --upis` (Claude, isti kod kao igra) ili admin › Inhalte › Izdanja › „Generiraj“ ispod skupine (čarobnjaci Novi izvor / Novo izdanje: korak „Izdanje gotovo“) | skripta + Claude | 0 |

Na kraju: kratak izvještaj Kresimiru (što je u bazi, brojke, trošak, što nedostaje) – bez traženja pregleda.

## Uzorak (referenca)
`B_App/_tmp/voznja_varijante/` – Vožnja ed_02 de-DE → de-AT, de-CH:
- `voznja.py` (`kopiraj`, `posalji [--da]`, `stanje`, `preuzmi`, `spoji`), `upute/<skupina>.md` (upute za Haiku),
- `primijeni.py` (pregled: `IZBACI`), `lokal_podaci.py` + `dodaj.py` (procjena + lokalna pitanja), `sql_bauen.py` (SQL),
- `README.md` – stanje i brojke. SQL: `B_App/supabase/migrations/Done/20261210400000_voznja_ed02_de-AT|de-CH_01…17.sql`.

Za Duel (4 odgovora) uzorak je `B_App/_tmp/duell_varijante/` (Sprint 76) – isti tijek, ali **bez Sonnet pregleda cijelog seta**;
pregled radi Claude po ovim pravilima. Za novi jezik (ne varijantu) vidi i `B_App/content/lernen/METODA_novi_jezik.md`. Pravilo „Master 0 = njemački“ ukinuto je 10. 12. 2026: jezici i karte su nezavisni.

## Što razlikuje vrstu posla
| Posao | Primjer | Haiku radi |
|---|---|---|
| **Varijanta istog jezika** | de-AT, de-CH iz de-DE; en-US/CA/AU iz en-GB | samo prilagodbu (aliasi, lokalni odgovori, tekst vezan uz zemlju) – većina pitanja ostaje „=“ |
| **Bliski jezik** | sr-RS, bs-BA iz hr-HR | prijevod svega + prilagodba; nakon toga Claude pregled (ne Sonnet) i skriptna provjera riječi izvornog jezika |
| **Novi jezik** | es, tr, it … | prijevod iz najbližeg postojećeg izvora, paketi; pilot prije cijelog; geografija po pravilu 11 |
