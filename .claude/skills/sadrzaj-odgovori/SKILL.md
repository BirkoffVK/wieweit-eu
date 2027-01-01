---
name: sadrzaj-odgovori
description: Rad na listama odgovora igre Wie weit? - Sonnet pregled, dugi rep (produljenje lista), Haiku čišćenje, poznatost, prijevod na druge jezike i provjera prijevoda. Koristi kad treba produljiti ili očistiti liste, prevesti pitanja i odgovore, pokrenuti agente za dopunu ili kad je u listi krivi jezik ili krivi odgovori.
---

# Odgovori: dopuna, čišćenje, prijevod

Upute koje vrijede: IR `A_Doku/AA_Strategija/wie-weit-ir-dopuna-uputa.md`, prijevod `A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md`.
Upute za agente: `B_App/tools/izdanje/upute/` (`pregled.md`, `dugi_rep.md`); pregled i dugi rep u jednom prolazu: `B_App/content/izdanja/ed_04/nac/DOPUNA4_UPUTA.md`.

## Tko što radi

- **Haiku (Batch):** čišćenje, poznatost, prijevod. Jeftino i dosta dobro.
- **Sonnet (agenti iz pretplate):** pregled i dugi rep. Agent dobije uputu, svoje mape i zabranu svega ostalog; najviše 2-3 manje zemlje po agentu. Pilot nije potreban.
- **Claude:** spaja, gleda sumnjivo, popravlja, dopisuje.

## Mjerilo

- **Pogled igrača, ne pedantno.** Vrijedi ono što bi igrač prihvatio kao točno.
- Pojam se ne izbacuje zato što je iz drugog dijela svijeta.
- Agenti pišu iz vlastitog znanja i kod dugog repa izmišljaju, najviše kod malih mjesta, hotela, mostova i klubova. Zato **nakon svakog dugog repa ide čišćenje**, i to na cijeloj listi.
- Kratke liste ostaju kratke ako su pitanje i tema dobri, ali **najviše 5 odgovora u paketu znači da točan odgovor igrača većinom ne prolazi**: provjeri prije objave i dopuni. Ako u stvarnosti postoje samo 1-2 odgovora, proširi pitanje. Obrazac (uputa, provjera drugim agentom, spajanje, SQL): `content/izdanja/ed_03/nac/dopuna_kratkih/` (28. 12.).
- Kad se odgovor izbaci jer je isti pojam kao drugi, njegov zapis mora postati alias tog drugog (`& šifra|zapis|cilj`).
- Prije gašenja starog odgovora ispiši šifru **i naziv** uz razlog: agent zna pogriješiti broj (ugasio bi točan Tori umjesto krivog Tootsi).

## Redoslijed

1. `pregled-paketi` → agenti → `pregled-spoji`
2. `dugi-rep-paketi` → agenti → `dugi-rep-spoji`
   Jeftinije (27. 12., US/CA/AU/MX, ≈ 0,55 $ po zemlji): `dugi_rep_batch.py 04 posalji <ISO> --da` (3 kuta), `preuzmi`, pa `--krug 2` (po abecedi i podvrstama, jače razmišljanje). Prvi krug doda oko 20 odgovora po listi, drugi još oko 40.
3. Čišćenje. Nacionalne: `content/izdanja/ed_04/nac/batch_cisti.py`, zatim `cisti_nac.py` (oba imaju `--pod`); za novo izdanje kopiraj obrazac.
4. Poznatost: samo KO i IR (bez razmišljanja, 3 prolaza, medijan). Nacionalne je preskaču, stupanj 1-5 dolazi iz pisanja.
   Nakon čišćenja i odabira još jedan Sonnet pregled samo točnosti, 1 agent po zemlji: `zadnji_pregled.py gradi|primijeni <ISO>` + `upute/zadnji_pregled.md` (našao 1 %: strani lanci, marke umjesto trgovina, slova abecede, „Prezime, Ime“). Zatim `popravi_oblike.py` („Houston, Texas“ → „Houston“) i ponovno odabir.
5. Odabir (`sadrzaj-pitanja`), **tek onda prijevod**, da se ne plaća prijevod rezerve.
6. `prijevod` → `preuzmi` → `prijevod-spoji`, uz razmišljanje (`effort: low`).

## Prijevod: na što paziti

- Mora biti 0 redaka bez prijevoda; što fali, pošalji ponovno samo to (`prijevod-dopuna`).
- **Pitanja o riječima nekog jezika** (izreke, dijalekt, imena jela) zadržavaju izvorne odgovore. Obrazac: `content/izdanja/ed_04/nac/ispravci_prijevoda.py`, pokreni ga nakon **svakog** `prijevod-spoji`.
- Početni glagol: `ujednaci_glagol.py <ISO …>`, prije SQL-a.
- Krivi susjedni jezik u retku: nb/da, cs/sk, sr/bs/hr, lv/lt, fr/lb, de/lb, mt/en.
- Granice se znaju zalijepiti uz tekst pitanja ili sadržavati krivo slovo; pogledaj nekoliko pitanja po ligi.
- Nakon svakog prijevoda `prijevod_susjed.py 04 <igra> <jezik> [nac]`: nalazi prijevod upisan na susjedni redak. Zatim pogledaj dvostruke nazive (dva izvorna pojma, isti prijevod).
- **Jezik i pismo provjeri skriptom nakon svakog prijevoda** (pitanje, granice i nazivi): riječ s pomiješanom ćirilicom i latinicom, tekst na susjednom jeziku, naziv latinicom u bg/el/mk/uk/hy/ka, granice u uglatim zagradama. Obrazac: `content/izdanja/ed_04/nac/dopuna_604/brza/` (29. 12. nađeno 4.554 naziva i 2.900 tekstova). Dva odgovora istog naziva su bezopasna, igra priznaje prvi.
- **Granice ne smiju isključiti ono što igrač prirodno upiše** („državna banka“, „samo ATP“): radije proširi pitanje nego gasi točne odgovore.
- Isti `pv` na svim jezicima, prepisuje se s izvora.
- **Prijevod preuzet iz drugog izvora** (npr. fr-FR → caf): ista šifra ne jamči isti pojam. Najprije provjeri značenje svakog retka prema izvornom jeziku; kod krivog pojma stari naziv ne smije ostati ni kao alias. Obrazac: `content/izdanja/ed_03/ko/caf_prilagodba/` (`znacenje.py`, `primijeni.py`).

## Zapis

Prije zamjene gotove datoteke ostavi kopiju (`.prije_<što>`). Ništa se ne briše.
- **IR regije izvan Europe i SAD-a**: nakon čišćenja uvijek još `zadnji_pregled.py gradi <R> --ir` + 4 nova Sonnet agenta (čišćenje samo je u MXCA izbacilo 2 %, dodatni pregled još 575 krivih). Izbačeno pročitaj sam; preuzak nalaz vrati, nepotvrđeno iz izvještaja izbaci.
- **Velika dopuna jedne teme u svim ligama** (lektira, pjesme): obrazac `content/izdanja/ed_03/nac/lektira_29_12/` (`UPUTA.md`, `PROVJERA.md`, `spoji.mjs`). Kod drugog čitanja gledaj i što je izbačeno: provjera zna izbaciti točno zbog pretpostavke (srpski pisci u BiH i Crnoj Gori vraćeni). Ime autora nije alias djela. Kad se dvojnik gasi, njegov naziv dodaj kao alias preživjelom.
- **Prije SQL-a traži ostatke obrade** u nazivima i aliasima: `→`, `->`, `=>`, `familiarity`, `sin alias`, `no alias`, `format:`, samostalan `-` (29. 12. nađeno 35 u bazi).
- **Broj odgovora ne pokazuje je li popis kratak.** Mjerilo je koliko točnih odgovora stvarno postoji: 45 naslova školske lektire ili 54 engleska nogometaša sa SP-a je prekratko, a 7 pasmina je potpuno. Prije objave agent za svako otvoreno pitanje napiše što bi igrač rekao, a nema (30. 12.: 164 jako kratka pitanja u samo 5 dana). Obrazac (paketi, uputa, provjera drugim agentom, `spoji.mjs`, `radno/upis.sh`): `content/izdanja/ed_03/nac/dopuna_A_30_12/`.
- **Kad se zatvoren popis čisti, provjeri što ostaje.** Ako ostane 3-5 odgovora, proširi pitanje ili granicu (30. 12. mađarski vjetrovi).
