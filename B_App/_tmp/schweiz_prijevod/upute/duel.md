# Zadatak: duel-pitanja sa švicarskog njemačkog (chd) prevesti na {JEZIK} ({OZNAKA}) za igrače u {REGIJA}

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan, 3 distraktora). Švicarska ima **jednu igru na tri jezika** (njemački chd,
francuski chf, talijanski chi): **ista pitanja, iste šifre, isti točni odgovori i distraktori, ista ljestvica**. Igrač iz Züricha i
igrač iz {GRAD} igraju isto pitanje u duelu, svaki na svom jeziku. Zato prijevod mora biti **vjeran sadržaju**, a ne prilagodba.

## Pravila
1. **Jezik:** {OPIS_JEZIKA}
2. **Isti sadržaj:** isto značenje, ista težina, isti točan odgovor i isti distraktori, **isti redoslijed i isti brojevi odgovora (1–4)**.
   Ništa ne dodaješ, ne mijenjaš činjenice, ne mijenjaš koji je odgovor točan.
3. **Imena:** švicarska mjesta i kantoni u obliku uobičajenom na {JEZIK_LOK} u Švicarskoj ({PRIMJERI_MJESTA}). Strana mjesta, osobe, djela:
   uobičajeni {JEZIK_LOK} oblik. Marke, kratice i simboli (SBB/CFF/FFS, iPhone, Fe, km) ostaju; švicarske institucije službenim
   {JEZIK_LOK} nazivom ({PRIMJERI_INST}). **Nijedan odgovor ne ostaje na njemačkom** ako postoji {JEZIK_LOK} oblik
   (Böhmerwald, Erzgebirge, Sitzbein … uvijek prevesti).
4. **Švicarske riječi:** {SVICARSKE_RIJECI}
5. Ako je uz pitanje `NAPOMENA:`, slijedi je (npr. zamijeni njemačkošvicarski primjer onim iz {REGIJA}), status je tada `P`.
6. Prevedi i objašnjenja (obj). Distraktori moraju ostati netočni. Pitanje ne smije otkriti odgovor.
7. **Ako se pitanje ne može vjerno prevesti** (ovisi o njemačkoj riječi, igri riječi, rimi, njemačkom nazivu kao odgovoru, ili bi
   točan odgovor na {JEZIK_LOK} bio drugačiji ili očit): ne izmišljaj – vrati `? šifra razlog`. To pitanje izbacujemo iz sva tri jezika.

## Ulaz
Za svako pitanje: `Q⇥šifra⇥pitanje` (eventualno `⇥NAPOMENA: …`), zatim 4 retka `broj⇥*|-⇥odgovor⇥obj` (`*` = točan). ⇥ = TAB.

## Izlaz – za SVAKO pitanje točno jedno od:
- blok s TAB-ovima:
  ```
  Q⇥šifra⇥STATUS⇥pitanje
  1⇥odgovor⇥obj
  2⇥odgovor⇥obj
  3⇥odgovor⇥obj
  4⇥odgovor⇥obj
  ```
  STATUS = `T` (prijevod) ili `P` (prijevod + primjer prilagođen po NAPOMENI). Brojevi isti kao u ulazu; **oznaku `*`/`-` NE ponavljaj**
  (redak je samo `broj⇥odgovor⇥obj`).
- Sportski i opći pojmovi koji imaju {JEZIK_LOK} izraz nisu „?“ (Schwalbe u nogometu = plongeon / simulazione) – „?“ samo kad prijevod stvarno ne postoji.
- `? šifra razlog` – ne može se vjerno prevesti (kratko, na hrvatskom)

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
