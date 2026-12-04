---
name: project-lernmodus-koncept
description: "Koncept moda za učenje jezika (razgovor 1. 12. 2026): Abo-opcija, samo ABCD, podrška čitanju – ne tečaj; analiza vrsta riječi u duell-master"
metadata:
  node_type: memory
  type: project
  originSessionId: a084bfc0-fd50-4a77-a998-c0419bc5b260
  modified: 2026-12-01T14:12:07.287Z
---

Razgovor s Kresimirom **1. 12. 2026** (nakon dodavanja jezika sučelja; vidi [[project-sprint45-stanje]] 45-03). Još nema sprint-dokumenta — ovo je dogovoreni koncept prije pisanja.

**Cilj (Kresimirov rez, doslovno „jednostavan i jasan"):** upakirati naš kviz-sadržaj kao **malu besplatnu podršku učenju novog jezika — učimo ljude ČITATI i kako se riječ PIŠE.** NIJE tečaj jezika (govor, slušanje, gramatika → za to postoje pravi tečajevi). To je ujedno **prodajni alat**. Smije voditi igrača u glavnu igru.

**Odluke:**
- Zaseban **mod**, poseban ulaz na naslovnici (odvojeno od liga/vožnji/duela). **Samo uz Abo** (`recht('abo')`). Napredak **vezan uz račun** (SRS – razmaknuto ponavljanje; može početi lokalno u pregledniku kao `…:ergebnisse`, poštujući „ništa teško često" [[project-erfolge-ohne-neuberechnung]]).
- Uči se **bilo koja kombinacija jezika** koje imamo (sučelje na materinjem, sadržaj na ciljnom; `ui_sprache ≠ spiel_sprache` to već omogućuje).
- **Samo ABCD (prepoznavanje)** — nema slobodnog upisa (→ nema posla oko `erkennen` po jeziku), nema zvuka/govora. **Faza 2 (produkcija/tipkanje/audio/gramatika) OTPADA.**
- Dva tipa pitanja na ISTOM engineu (`frage/richtig/falsch`): (1) **vokabular** – definicija→riječ, suprotnosti, brojevi; (2) **cloze** – rečenica s izostavljenom riječju + 4 izbora (pokriva i zamjenice, prijedloge, članove u kontekstu). Cloze je „samo drukčije formulirano ABCD".

**Novi sadržaj (Kresimirova ideja):** dodati laka pitanja za **glagole, pridjeve, brojeve** (i preko cloze zamjenice/prijedloge) — baza je ~97 % imenica, pa toga nemamo, a treba nam. Dvostruka korist: temelj za učenje + laka pitanja koja zadržavaju korisnike. **Oprez:** selektivno s ubacivanjem čistih lakih pitanja u *dnevnu vožnju* (zastavni proizvod) da je ne pojeftine; prirodnije u mod učenja i casual duel-pakete.

**Predložene oznake pitanja (za sprint):** `geltung: allgemein|national|regional`, `lernbar: true`, `wortart` (nomen/verb/adjektiv/zahl…), `format: wort|luecke`. 3 kriva izbora moraju biti ISTE vrste riječi.

**Analiza matične baze `content/duell-master`** (njemačka, osnova za sve; 81.839 odgovora, 60.053 jedinstvenih = 73 %):
- **~97 % odgovora su imenice** → podjela po vrsti riječi nije koristan filtar za postojeći sadržaj.
- Od jednorječnih imenica (76 % baze): **~65 % opća/naučiva** (Ingwer, Yacht, U-Bahn), **~27 % vlastita** (Venedig, Paderborn, Gorenje), **~6 % kratice/kodovi** (GPS, RO, EBE).
- Vlastite se koncentriraju u datotekama **01–04 (geografija)** + 13/14/16/23 (serije/glazba/marke/mitologija); naučive u 05/06/08/09/10/11/12/19/20/21.
- **Visoka jedinstvenost (73 %) je LOŠA za učenje** — tečaj treba frekvencijsku jezgru (~1.000–1.500 čestih riječi), ne rep rijetkih složenica. Prvoklasni vokabular ≈ 30–40 % baze.
- **Cijena sadržaja:** vokabular (brojevi, boje, suprotnosti) = napiši jednom → prevedi na sve; cloze-gramatika = piše se po jeziku (ne prevodi se 1:1).

**Why:** mod je zamišljen kao jeftin dodatak postojećem kviz-sadržaju i Abo-poluga, ne kao novi proizvod; pošteno obećanje bez preobećavanja.
**How to apply:** kad se krene pisati sprint — v1 = vokabular + cloze na ABCD, Abo, poseban ulaz, SRS; definirati `lernbar` kao opća imenica + svakodnevno/često + prevodivo 1:1 (ne samo „nije vlastita imenica"). Prije opsega razmotriti pilot: brojanje naučivih riječi protiv frekvencijske liste. Komunikacija hrvatski; ništa ne mijenjati bez zahtjeva ([[feedback-samo-trazeno]]), git samo čitanje ([[feedback-git-samo-citanje]]).
