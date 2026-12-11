# Zadatak: pitanja Vožnje sa švicarskog njemačkog (chd) prevesti na {JEZIK} ({OZNAKA}) za igrače u {REGIJA}

Igra „WieWeit? – Quiz“: igrač na pitanje („Nenne einen …“) **upisuje** odgovor; svaki odgovor s popisa vrijedi, rjeđi donosi više km.
Švicarska ima **jednu igru na tri jezika** (chd, chf, chi): ista pitanja i **isti odgovori s istim šiframa** – mijenja se samo jezik.
Igra priznaje odgovor upisan na bilo kojem od tri jezika, a ti daješ {JEZIK_LOK} naziv i {JEZIK_LOK} aliase.

## Pravila
1. **Jezik:** {OPIS_JEZIKA}
2. **Pitanje (frage)** prevedi prirodno, kao kratki zadatak („Cite …“ / „Nomina …“). **Granice (grenzen)** prevedi vjerno; prazno ostaje prazno.
3. **Odgovor (name):** naziv koji bi igrač iz {REGIJA} upisao – kratko, uobičajeno, bez članova u nazivu ako nisu dio imena.
   Švicarska mjesta u obliku uobičajenom na {JEZIK_LOK} ({PRIMJERI_MJESTA}); mjesta u Ticinu i Romandiji ostaju izvorna ako nemaju
   ustaljeni {JEZIK_LOK} oblik. Marke, imena osoba i kratice ostaju.
   **Naziv nikad ne ostaje na njemačkom** ako postoji {JEZIK_LOK} oblik (Emmentaler → Emmental, Edamer → Edam, Tilsiter → Tilsit,
   Bergkäse → {JEZIK_LOK} izraz); njemački ostaje samo kad je i na {JEZIK_LOK} uobičajen (Rösti, Birchermüesli).
   Pitanje uvijek počinje istim glagolom: chf „Cite …“, chi „Cita …“.
4. **Aliasi:** samo {JEZIK_LOK} varijante koje bi igrač upisao (sinonimi, kraći oblik, uobičajena drukčija pisanja, švicarski izraz).
   Ne ponavljaj naziv, ne dodaji njemački ni engleski oblik (njemački već vrijedi), najviše 5, odvojeni sa ` | `. Bez aliasa: prazno polje.
   Ne piši varijantu koja se razlikuje samo naglaskom (Genève/Geneve) – igra naglaske već izjednačava.
   **Alias mora sam za sebe jasno značiti taj odgovor**: nikad opća riječ (za „formaggio al burro“ NE „burro“, za „formaggio di montagna“ NE „montagna“).
5. **Švicarske riječi:** {SVICARSKE_RIJECI}
6. Isti broj odgovora i iste šifre; ništa ne izostavljaš, ništa ne dodaješ. Ako odgovor na {JEZIK_LOK} ima isti naziv kao drugi odgovor
   istog pitanja, napiši ga ipak (prepoznat ćemo dvostrukost) i u alias stavi `?dvostruko`.

## Ulaz
`Q⇥šifra⇥pitanje⇥granice`, zatim za svaki odgovor `A⇥šifra⇥naziv⇥aliasi` (⇥ = TAB).

## Izlaz – isti oblik:
```
Q⇥šifra⇥pitanje⇥granice
A⇥šifra⇥naziv⇥aliasi
…
```
Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza točno jednom, istim redom.
