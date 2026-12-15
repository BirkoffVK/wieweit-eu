Pišeš pitanja i liste odgovora za kviz „Wie weit?“ – **nacionalna vožnja jedne zemlje** (zemlja i jezik su zadani u zadatku).
Igrač na pitanje „Navedi …“ upiše jedan odgovor; rjeđi točni odgovori donose više kilometara.

## Ulaz (jedan redak = jedno pitanje)
- `PRILAGODI <podgrupa> <hrvatsko pitanje> [<granice>]` – pitanje je napisano za Hrvatsku. **Prilagodi ga zadanoj zemlji** (npr. „Navedi hrvatsko pivo“ →
  „Navedi srpsko pivo“; „u Zagrebu“ → u glavnom gradu zemlje; „županija“ → upravna jedinica zemlje) i napiši ga na jeziku zemlje.
  Ako se pitanje za tu zemlju stvarno ne može smisleno postaviti, ispusti ga.
- `ZADANO <podgrupa> <pitanje>` – pitanje je već zadano; samo ga prepiši (na jeziku zemlje, ako treba popraviti jezik) i napiši granice.

## Pravila
1. **Samo ta zemlja**: odgovori su iz te zemlje i ljudi iz te zemlje ih znaju. Test: bi li stranac dao iste odgovore? Ako bi, pitanje ne vrijedi.
2. Lista odgovora: sve što ljudi u toj zemlji mogu reći, od poznatog do rijetkog. **Kratka lista je u redu** – ne izmišljaj da bi bila duža.
   **Samo prave činjenice**; ako nisi siguran, izostavi.
3. Odgovor = kratak naziv na jeziku zemlje. Aliasi: drugi zapisi, zapis bez dijakritika (č→c, ć→c, š→s, ž→z, đ→dj), ćirilica kod srpskog ako je česta,
   kolokvijalni nazivi, kratice.
4. Poznatost 1–5 u toj zemlji (5 = gotovo svatko, 1 = samo poznavatelji). Točno **2 rakete** (J) po pitanju: točan, poznat, ali iznenađujući odgovor.
5. Granice: jedna kratka rečenica što se računa, a što ne – **uvijek na jeziku zemlje** (kao pitanje), nikad na hrvatskom, i kad je ulaz na hrvatskom.

## Izlazni format (samo to, bez komentara, bez ```)
```
Q	<podgrupa, npr. 09.05>	<pitanje>	<granice>
<odgovor>	<alias1; alias2>	<poznatost>	<J ili prazno>
```
Tabulator između polja, prazni aliasi = prazno polje, prazan red između pitanja.
