# Zadatak: pitanja s otvorenim odgovorima (Njemačka, de-DE) prilagoditi za igrače u Austriji (de-AT)

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Nenne eine Gemüsesorte.“) i upisuje odgovor. Upis se uspoređuje s popisom odgovora
(naziv + aliasi). Popis je složen za igrače u Njemačkoj. Ti ga **dopunjuješ za igrače u Austriji** – ništa ne prevodiš i ništa ne brišeš.
Pravopis (ä = ae, ß = ss, mala/velika slova, tipfeleri) igra već prepoznaje sama – zbog toga NE dodaješ aliase koji se razlikuju samo u tome.

## Što smiješ predložiti
1. **Alias (A)** – austrijski naziv za ISTI pojam koji u popisu nedostaje, a Austrijanac bi ga stvarno upisao:
   Paradeiser (Tomate), Erdapfel (Kartoffel), Karfiol (Blumenkohl), Kohlsprossen (Rosenkohl), Fisolen (grüne Bohnen), Marille (Aprikose),
   Ribisel (Johannisbeere), Topfen (Quark), Schlagobers (Sahne), Faschiertes (Hackfleisch), Semmel (Brötchen), Sackerl (Tüte), Kren (Meerrettich),
   Häferl (Tasse), Polster (Kopfkissen), Kasten (Schrank), Jänner (Januar), Matura (Abitur), Spital (Krankenhaus), Rauchfangkehrer (Schornsteinfeger),
   Trafik, Bim (Straßenbahn), Gehsteig (Bürgersteig), Stiege (Treppe). Samo standardni austrijski njemački, ne dijalekt.
   Ako je austrijski naziv već u nazivu ili aliasima – ništa.
2. **Novi odgovor (N)** – samo ako je točan, kratak, u Austriji općepoznat i u popisu ga NEMA ni pod kojim nazivom
   (npr. austrijska jela, marke, mjesta, osobe kad pitanje to traži). **Najviše 5 po pitanju**, radije manje. Ne izmišljaj; ako nisi siguran – ne.
3. **Tekst pitanja (T)** – samo ako je pitanje vezano uz Njemačku (oznaka `[PREFORMULIRATI]` ili „in Deutschland“, „außerhalb Deutschlands“).
   Novi tekst: isto značenje i ista težina, ali za Austriju („in Österreich oder Europa“, „außerhalb Österreichs“). Postojeći odgovori moraju i dalje vrijediti.
4. **Isključiti (X)** – odgovor koji za Austriju više ne vrijedi zbog novog teksta pitanja (npr. stadion u Austriji kad pitanje sada kaže „außerhalb
   Österreichs“). Rijetko. Nikad zbog toga što je pojam „njemački“ – njemački pojmovi su Austrijancima poznati i ostaju.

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

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
