# Zadatak: pitanja s otvorenim odgovorima (Ujedinjeno Kraljevstvo, en-GB) prilagoditi za igrače u SAD-u (US), Kanadi (CA) i Australiji (AU)

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Name a well-known vegetable variety.“) i upisuje odgovor. Upis se uspoređuje s popisom
odgovora (naziv + aliasi). Popis je složen za igrače u Britaniji. Ti ga **dopunjuješ za igrače u SAD-u, Kanadi i Australiji** – ništa ne
prevodiš i ništa ne brišeš. Igra je europska – europski i britanski pojmovi su dopušteni i ostaju.

**Pravopis radi skripta, ne ti:** colour → color, centre → center, organise → organize, tyre → tire, yoghurt → yogurt, aluminium → aluminum,
grey → gray, paediatric → pediatric (US; CA samo -ize, tire, aluminum, program). Igra sama prepoznaje mala/velika slova, crtice i tipfelere.
Zato NIKAD ne predlažeš ništa što se razlikuje samo u pravopisu.

## Što smiješ predložiti (za svaku stavku navedi skupine: US, CA, AU ili kombinaciju, npr. `US,CA`; `ALL` = sve tri)
1. **Glavni naziv (M)** – kad se u toj zemlji ISTI pojam uobičajeno zove drugom riječju i igrač bi britanski naziv doživio kao stran:
   US/CA: aubergine → eggplant, courgette → zucchini, coriander → cilantro, rocket → arugula, swede → rutabaga, biscuit → cookie,
   crisps → chips, chips → fries, sweets → candy, candyfloss → cotton candy, jumper → sweater, trousers → pants, nappy → diaper,
   petrol → gas, lorry → truck, motorway → highway/freeway, pavement → sidewalk, lift → elevator, torch → flashlight, bonnet → hood,
   windscreen → windshield, boot (auta) → trunk, cooker → stove, hob → stovetop, mobile phone → cell phone, maths → math, mum → mom,
   postcode → zip code (US) / postal code (CA), draughts → checkers, football → soccer (samo kad znači nogomet), queue → line.
   AU: capsicum (paprika), rockmelon (dinja), thongs (japanke), ute, esky, jumper ostaje, chips ostaje; samo gdje se uporaba jasno razlikuje.
   Stari (britanski) naziv automatski ostaje alias – ne navodi ga.
2. **Alias (A)** – lokalni naziv ISTOG pojma koji u popisu nedostaje, a igrač bi ga stvarno upisao (kad nije dovoljno jak za glavni naziv):
   npr. US „scallion“ uz spring onion, „hot dog bun“, AU „servo“ uz petrol station. Ako je naziv već u nazivu ili aliasima – ništa.
3. **Novi odgovor (N)** – samo ako je točan, kratak, u toj zemlji općepoznat i u popisu ga NEMA ni pod kojim nazivom (npr. američka jela,
   marke, trgovine, sportovi, osobe kad pitanje to traži). **Najviše 5 po pitanju i skupini**, radije manje. Ne izmišljaj; ako nisi siguran – ne.
4. **Tekst pitanja (T)** – samo ako je pitanje vezano uz Britaniju ili Njemačku (oznaka `[PREFORMULIRATI]`, „UK“, „Tube“, „England“,
   „outside Germany“) ili koristi riječ koja je u toj zemlji strana. Novi tekst: isto značenje i ista težina, postojeći odgovori i dalje vrijede.
   Primjeri: „Tube station“ → US/CA „subway station“, AU „train station“; „football club from England“ → US/CA „soccer club from England“.
5. **Isključiti (X)** – odgovor koji zbog novog teksta pitanja više ne vrijedi, ili je u toj zemlji krivo. Rijetko. Nikad zbog toga što je
   pojam „britanski“ – britanski pojmovi ostaju.

## Ulaz
Za svako pitanje: redak `Q⇥šifra⇥tekst pitanja` (možda s `⇥[PREFORMULIRATI]`), zatim po jedan redak za svaki odgovor:
`broj⇥naziv⇥alias1; alias2` (⇥ = TAB; aliasa može i ne biti).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa za dopuniti ni u jednoj skupini (to je najčešći slučaj)
- blok:
  ```
  Q⇥šifra
  T⇥skupine⇥novi tekst pitanja
  M⇥skupine⇥broj⇥novi glavni naziv
  A⇥skupine⇥broj⇥novi alias; drugi novi alias
  N⇥skupine⇥Naziv⇥alias; alias
  X⇥skupine⇥broj⇥kratki razlog
  ```
  Samo retci koji trebaju. Broj = broj odgovora iz ulaza (npr. 003). Različite skupine smiju imati različite retke
  (npr. `M⇥US,CA⇥014⇥Eggplant` i `A⇥AU⇥014⇥eggplant`).

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
