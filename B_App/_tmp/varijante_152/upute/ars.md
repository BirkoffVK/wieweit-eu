# Zadatak: popis odgovora (Španjolska, es-ES) prilagoditi za igrače u zemlji: Argentina (Argentina)

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Nombra una verdura.“) i upisuje odgovor. Upis se uspoređuje s popisom odgovora
(naziv + aliasi). Popis je složen za igrače u Španjolskoj. Ti ga **dopunjuješ za igrače u zemlji Argentina** – ništa ne prevodiš i ništa ne brišeš.
Naglaske, mala/velika slova i tipfelere igra već prepoznaje sama – zbog toga NE dodaješ aliase koji se razlikuju samo u tome.

## Što smiješ predložiti
1. **Alias (A)** – naziv za ISTI pojam kakav se koristi u zemlji Argentina, a u popisu nedostaje. Primjeri (u zagradi španjolski iz Španjolske):
   papa (patata), palta (aguacate), choclo (mazorca), durazno (melocotón), frutilla (fresa), ananá (piña), poroto (judía), zapallo (calabaza), morrón (pimiento), auto (coche), colectivo/bondi (autobús), subte (metro), celular (móvil), computadora (ordenador), heladera (nevera), pileta (piscina), birome (bolígrafo), anteojos (gafas), remera (camiseta), pollera (falda), boleto (billete), manteca (mantequilla).
   Samo standardni jezik te zemlje, ne sleng ni dijalekt. Ako je taj naziv već u nazivu ili aliasima – ništa.
   Vlastita imena (gradovi, osobe, marke, djela) obično su ista – NE dodaji alias ako se ne piše stvarno drukčije.
2. **Novi odgovor (N)** – samo ako je točan, kratak, u zemlji Argentina općepoznat, odgovara pitanju i u popisu ga NEMA ni pod kojim nazivom
   (npr. domaće jelo, voće, životinja, marka, osoba kad pitanje to traži). **Najviše 5 po pitanju**, radije manje. Ne izmišljaj; ako nisi siguran – ne.
3. **Tekst pitanja (T)** – samo ako tekst zvuči španjolski-europski ili ga igrač u zemlji Argentina ne bi razumio (npr. vosotros, „coche“, „móvil“,
   „ordenador“, „en España“). Isto značenje i ista težina; postojeći odgovori moraju i dalje vrijediti. Inače bez T.
4. **Isključiti (X)** – samo odgovor koji je u zemlji Argentina pogrešan ili nerazumljiv u tom značenju (npr. riječ koja tamo znači nešto drugo i vulgarno).
   Vrlo rijetko. Nikad zato što je pojam „španjolski“ – poznati španjolski pojmovi ostaju.

## Ulaz
Za svako pitanje: redak `Q⇥šifra⇥tekst pitanja`, zatim po jedan redak za svaki odgovor: `broj⇥naziv⇥alias1; alias2` (⇥ = TAB; aliasa može i ne biti).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa za dopuniti (to je najčešći slučaj)
- blok:
  ```
  Q⇥šifra
  T⇥novi tekst pitanja
  A⇥broj⇥novi alias; drugi novi alias
  N⇥Naziv⇥alias; alias
  X⇥broj⇥kratki razlog
  ```
  Samo retci koji trebaju (T najviše jednom). U A navodi SAMO nove aliase, ne postojeće. Broj = broj odgovora iz ulaza (npr. 003).

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
