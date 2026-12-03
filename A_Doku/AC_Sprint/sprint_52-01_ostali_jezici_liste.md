# Sprint 52-01 — Ostali jezici: liste najčešćih riječi

> **Stanje:** dogovoreno.  
> **Svrha:** generirati frekvencijske liste (~3000 najčešćih riječi) za sve žive jezike sučelja (osim već gotovih HR i DE, i bez latinskog).  
> **Napomena:** ovaj dokument je arhivski zapis dogovora. Gotove liste se generiraju posebno i lijepe u radni folder.

## 1. Cilj

Pripremiti usklađene liste najčešćih riječi za sve jezike u kojima već postoji sučelje, kako bi se:
- mogle označiti `lernbar` stavke za mod učenja jezika,
- ubacivati 2 laka jezična pitanja u svaku dnevnu vožnju,
- kasnije proširiti šifarski sustav pojmova na ostale jezike.

## 2. Jezici

**Već gotovo:**
- hrvatski (`wortliste_hr.tsv`)
- njemački (`wortliste_de.tsv`)

**Za generiranje (živi jezici, bez latinskog):**
bg, bs, cs, da, el, en, es, et, fi, fr, ga, hu, is, it, lt, lv, mk, mt, nb, nl, pl, pt, ro, sk, sl, sq, sr, sv, tr, uk

(varijante istog jezika dijele istu listu: npr. en-GB/en-US, es-ES/es-MX, de-DE/de-AT/de-CH, fr-FR/fr-CA/fr-BE, pt-PT/pt-BR, sr-RS/sr-ME, sq-AL/sq-XK)

## 3. Format liste (dogovoreno)

Svaka lista je TSV s ovim stupcima:

| Stupac | Opis |
|--------|------|
| `kod` | W-PP-NNNN (privremeno po jeziku ili usklađeno sa `begriffe.tsv` gdje je moguće) |
| `pozicija` | Rank u frekvencijskoj listi jezika (1 = najčešća riječ, do ~3000) |
| `lema` | Osnovni oblik riječi |
| `oblik` | Rod / vid (gdje ima smisla; prazno inače) |
| `razina` | A1 / A2 / B1 / B2 |
| `cestoca` | 1 (top ~1000), 2 (~2000), 3 (~3000) |
| `znacenje` | Kratko objašnjenje (hr ili en) |
| `en` | Engleski prijevod |

## 4. Principi izrade

- Izvor: znanje modela (bez preuzimanja zaštićenih frekvencijskih rječnika).
- Fokus na svakodnevnim, kratkim, općim riječima koje su kandidati za `lernbar`.
- Vlastite imenice, kratice i specijalizirani termini se izbjegavaju ili stavljaju niže.
- Svako značenje = zaseban redak gdje je dvoznačnost bitna.
- Brojevi i boje nisu u ovim listama (dolaze posebno).

## 5. Redoslijed rada

1. Dogovor o formatu (ovo).
2. Generiranje po jeziku (ili u grupama).
3. Korisnik lijepi gotove TSV u svoj folder i dalje obrađuje (provjera, usklađivanje šifri, označavanje `lernbar`).

## 6. Otvoreno / kasnije

- Točno mapiranje na postojeće šifre iz `begriffe.tsv`.
- Označavanje `lernbar` i `wortart`.
- Generiranje konkretnih ABCD pitanja (vokabular / cloze / pravopis) iz ovih lista.
- Odabir koja 2 jezična pitanja idu u dnevnu vožnju.

---

*Dokument nastao u razgovoru s Grok-om, 1. 12. 2026.*
