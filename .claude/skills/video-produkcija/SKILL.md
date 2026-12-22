---
name: video-produkcija
description: Vodi izradu jednog videa Wie weit? (epizoda EPNN ili oglas) od priče do datoteke spremne za render - učita skillove za modele i animacije, scenu i kvalitetu, zatim kontekst baš tog videa. Koristi kad Kresimir kaže npr. „kreni s EP31“, „napravi novi video“, „doradi epizodu“ ili /video-produkcija EP31.
argument-hint: "EP31 | nova priča | oglas za <karta/jezik>"
---

# Video produkcija

Video: **$ARGUMENTS** (ako je prazno, uzmi video iz Kresimirove poruke).

## 1. Učitaj znanje

Alatom Skill učitaj redom: `video-modeli-animacije`, `video-scena-reklama`, `video-kvaliteta`. Njihove dodatne datoteke otvori kad na njih dođe red.

## 2. Učitaj kontekst videa

- Datoteka epizode `A_Doku/AB_Art/Video-Sprint/V-NN-*.md`: priča, odluke, stanje. **Tamo je sve što vrijedi samo za ovaj video.**
- Ako je nema: pročitaj priču u fondu i skriptu epizode pa je napravi po [predlozak-epizode.md](predlozak-epizode.md).
- Postojeća skripta `kompleti/epNN_*.py`, ako postoji.

## 3. Radi

1. **Plan** na popisu zadataka: modeli, animacije, scena, slaganje, pogled, predaja. Ako je Kresimir već rekao da kreneš, ne traži ponovno potvrdu. Pitaj samo ako
   se mijenja priča ili kraj.
2. **Popis predmeta i pokreta:** što postoji, što je novo. Upiši u datoteku epizode.
3. **Strana kamere i raspored** po licima, prije modela, jer određuje što se na modelu vidi.
4. **Modeli** (usporedna gradnja), zatim **nove animacije**.
5. **Skripta epizode** `epNN_<kratko>_krug2.py`, pa `krug2.sh`.
6. **Pogled na sličice** i jedan krug ispravaka (`video-kvaliteta`).
7. **Predaja** i zapis: stanje u datoteci epizode, katalozi, primjedbe.

## Kako radi s Kresimirom

- Hrvatski, kratko, obični izrazi. Brzina je važna: predaj rezultat, pa pitaj.
- Jedan video odjednom. Sljedeći počinje tek kad Kresimir kaže.
- „Ostavi kako je“ znači da se datoteka više ne dira.
- Ništa se ne briše, ne commita i ne objavljuje. Render MP4 pokreće Kresimir.
