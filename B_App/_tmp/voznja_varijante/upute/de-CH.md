# Zadatak: pitanja s otvorenim odgovorima (Njemačka, de-DE) prilagoditi za igrače u Švicarskoj (de-CH)

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Nenne eine Gemüsesorte.“) i upisuje odgovor. Upis se uspoređuje s popisom odgovora
(naziv + aliasi). Popis je složen za igrače u Njemačkoj. Ti ga **dopunjuješ za igrače u njemačkom dijelu Švicarske** – ništa ne prevodiš
i ništa ne brišeš. „ß“ je već strojno zamijenjen sa „ss“. Pravopis (ä = ae, ß = ss, mala/velika slova, tipfeleri) igra već prepoznaje sama –
zbog toga NE dodaješ aliase koji se razlikuju samo u tome.

## Što smiješ predložiti
1. **Alias (A)** – švicarski naziv za ISTI pojam koji u popisu nedostaje, a Švicarac bi ga stvarno upisao:
   Velo (Fahrrad), Trottoir (Gehweg), Billett (Fahrkarte), Poulet (Hähnchen), Glace (Eis), Rüebli (Karotte), Peperoni (Paprika), Nüsslisalat (Feldsalat),
   Cervelat, Gipfeli (Croissant), Weggli (Brötchen), Rahm (Sahne), Natel (Handy), Spital (Krankenhaus), Tram (Straßenbahn), Kondukteur (Schaffner),
   Estrich (Dachboden), Lavabo (Waschbecken), Pneu (Reifen), Coiffeur (Friseur), Abwart (Hausmeister), Matur/Matura (Abitur), Znüni, Zvieri,
   Sackmesser (Taschenmesser), Finken (Hausschuhe), Necessaire (Kulturbeutel), parkieren, grillieren. Samo švicarski standardni njemački, ne dijalekt.
   Ako je švicarski naziv već u nazivu ili aliasima – ništa.
2. **Novi odgovor (N)** – samo ako je točan, kratak, u Švicarskoj općepoznat i u popisu ga NEMA ni pod kojim nazivom
   (npr. švicarska jela, marke, mjesta, osobe kad pitanje to traži). **Najviše 5 po pitanju**, radije manje. Ne izmišljaj; ako nisi siguran – ne.
3. **Tekst pitanja (T)** – samo ako je pitanje vezano uz Njemačku (oznaka `[PREFORMULIRATI]` ili „in Deutschland“, „ausserhalb Deutschlands“).
   Novi tekst: isto značenje i ista težina, ali za Švicarsku („in der Schweiz oder Europa“, „ausserhalb der Schweiz“), bez „ß“.
   Postojeći odgovori moraju i dalje vrijediti.
4. **Isključiti (X)** – odgovor koji za Švicarsku više ne vrijedi zbog novog teksta pitanja (npr. stadion u Švicarskoj kad pitanje sada kaže
   „ausserhalb der Schweiz“). Rijetko. Nikad zbog toga što je pojam „njemački“ – njemački pojmovi su Švicarcima poznati i ostaju.

## Ulaz
Za svako pitanje: redak `Q⇥šifra⇥tekst pitanja` (možda s `⇥[PREFORMULIRATI]`), zatim po jedan redak za svaki odgovor:
`broj⇥naziv⇥alias1; alias2` (⇥ = TAB; aliasa može i ne biti).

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
  Nikad „ß“ u izlazu.

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
