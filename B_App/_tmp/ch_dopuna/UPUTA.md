# Švicarska – dopuna prijevoda chf / chi (11. 12. 2026)

Za sesiju koja prevodi (Claude Desktop / chat). Prijevod po metodi `A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md`
(Haiku Batch uz procjenu i „da“, pregled i dopunu radi Claude sam, SQL u `B_App/supabase/migrations/` pa izvesti → `Done/`).

Izvor: **de-CH**, izdanje **02**, osnovni jezik **chd** (švicarski njemački). Ciljni jezici: **chf** (francuski, Švicarska), **chi** (talijanski, Švicarska).
Sve stavke s točnim šiframa i njemačkim tekstom: **`B_App/_tmp/ch_dopuna/ch_dopuna.json`** (`odgovori`, `pitanja`, `grupe`).

## 1. Jedno pitanje Vožnje – chi

| Šifra | chd |
|---|---|
| 02.02.10 | Nenne eine Sehenswürdigkeit oder ein Wahrzeichen der Schweiz. (bez granica) |

Redak chi **već postoji s praznim tekstom** → `update`, ne `insert`:

```sql
update public.katalog_fragen_text set frage = '…', qa = '00', geaendert = now()
 where zielgruppe = 'de-CH' and edition = '02' and code = '02.02.10' and sprache = 'chi';
```

## 2. Odgovori Vožnje bez prijevoda – chf 177, chi 170

Popis: `ch_dopuna.json` → `odgovori` (sprache, pitanje, code, frage_chd, name_chd, aliase_chd). Razasuti po ~80 pitanja, najviše 5–8 po pitanju.

**Pažnja – dio je vjerojatno namjerno izostavljen:** na ciljnom jeziku bi dao isti naziv kao neki drugi odgovor istog pitanja
(npr. Metro i U-Bahn → „métro“, Fahrschein i Billett → „billet“, Trambahn i Tram → „tram“). Za takve:
- ako postoji razlikovni naziv koji igrač stvarno piše → upiši ga;
- ako ne postoji → **ne upisivati duplikat** (igra tada pokazuje njemački naziv i priznaje ga; odgovor ista šifra). Popiši ih na kraju kao „namjerno bez prijevoda“.

Upis kao postojeći chf / chi redci: `qa = '00'`, brojevi pregleda (`pv_*`) **prepisani iz chd retka** (pravilo „PV iz njemačkog“), aliasi samo na ciljnom jeziku:

```sql
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, qa)
select c.edition, c.zielgruppe, c.code, 'chf', '<naziv>', array['<alias>']::text[], c.pv_monat, c.pv_quelle, c.pv_hinweis, c.pv_zeitraum, c.pv_excel, '00'
  from public.katalog_antworten_text c
 where c.zielgruppe = 'de-CH' and c.edition = '02' and c.code = '<code>' and c.sprache = 'chd'
on conflict (edition, zielgruppe, code, sprache) do nothing;
```

## 3. Nazivi grupa i tema – chf i chi (NOVO, 168 × 2)

24 grupe (01 … 24) i 144 podgrupe (01.01 … 24.06) – nazivi tema u duelu i grupa pitanja. Popis: `ch_dopuna.json` → `grupe` (kod, name_chd),
npr. `01 = Schweizer Städte & Regionen`, `01.01 = Städte an Flüssen`. Prevesti na francuski i talijanski kako ih koristi Švicarac
(kratko, kao naslov teme; „Schweizer …“ → „… suisses“ / „… svizzere“).

Nova tablica (Sprint 81-12): **`public.gruppen_namen_text`** (zielgruppe, kod, sprache, name, qa). Osnovni naziv (chd) ostaje u `gruppen_namen`.

```sql
insert into public.gruppen_namen_text (zielgruppe, kod, sprache, name, qa) values
  ('de-CH', '01', 'chf', '…', 'ki'),
  ('de-CH', '01', 'chi', '…', 'ki')
on conflict (zielgruppe, kod, sprache) do update set name = excluded.name, qa = excluded.qa, geaendert = now();
```

Provjera nakon upisa (treba 168 / 168):

```sql
select sprache, count(*) from public.gruppen_namen_text where zielgruppe = 'de-CH' group by 1;
```

Pojedini naziv se kasnije ispravlja u adminu: Sadržaj › Grupe › izvor de-CH › Jezik chf / chi.

## Nakon upisa

Admin › Čarobnjaci › Novi izvor (de-CH, korak 1 / 5) i Sadržaj › Izdanja pokazuju stanje po jeziku (pitanja, odgovori, duel, nazivi grupa).
Švicarske dane složiti nanovo u adminu (Plan pitanja / Rute), da dan dobije chf / chi.
