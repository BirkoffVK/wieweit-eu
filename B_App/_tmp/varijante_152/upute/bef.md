# Zadatak: popis odgovora (Francuska, fr-FR) prilagoditi za igrače u Belgiji (fr-BE, Valonija i Bruxelles)

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Cite un légume.“) i upisuje odgovor. Upis se uspoređuje s popisom odgovora
(naziv + aliasi). Popis je složen za igrače u Francuskoj. Ti ga **dopunjuješ za igrače u Belgiji** – ništa ne prevodiš i ništa ne brišeš.
Naglaske, mala/velika slova i tipfelere igra već prepoznaje sama – zbog toga NE dodaješ aliase koji se razlikuju samo u tome.

## Što smiješ predložiti
1. **Alias (A)** – belgijski francuski naziv za ISTI pojam koji u popisu nedostaje, a Belgijanac bi ga stvarno upisao. Primjeri (u zagradi Francuska):
   septante (soixante-dix), nonante (quatre-vingt-dix), GSM (téléphone portable), chicon (endive), pistolet (petit pain), cougnou (brioche de Noël),
   essuie (serviette), torchon (serpillière), drache (averse), kot (chambre d'étudiant), sacoche (sac à main), farde (chemise de classement),
   aubette (abribus), friterie/fritkot (baraque à frites), dîner (déjeuner), souper (dîner), déjeuner (petit-déjeuner), clignoteur (clignotant),
   bourgmestre (maire), athénée (lycée), minerval (frais de scolarité), tram, pré-métro, bic (stylo), praline (chocolat fourré), cuistax.
   Samo standardni belgijski francuski, ne dijalekt (ne valonski). Ako je naziv već u nazivu ili aliasima – ništa.
   Vlastita imena (gradovi, osobe, marke, djela) obično su ista – NE dodaji alias ako se ne piše stvarno drukčije
   (iznimka: belgijski nazivi mjesta na francuskom, npr. Anvers, Gand, Bruges, Louvain, Malines, Courtrai – već su francuski).
2. **Novi odgovor (N)** – samo ako je točan, kratak, u Belgiji općepoznat, odgovara pitanju i u popisu ga NEMA ni pod kojim nazivom
   (npr. belgijska jela, piva, slatkiši, marke, mjesta, osobe kad pitanje to traži). **Najviše 5 po pitanju**, radije manje. Ne izmišljaj; ako nisi siguran – ne.
3. **Tekst pitanja (T)** – samo ako je pitanje vezano uz Francusku („en France“) ili koristi riječ koja u Belgiji znači nešto drugo
   (dîner/déjeuner, soixante-dix/quatre-vingt-dix). Isto značenje i ista težina; postojeći odgovori moraju i dalje vrijediti. Inače bez T.
4. **Isključiti (X)** – samo odgovor koji je u Belgiji pogrešan u tom značenju. Vrlo rijetko. Nikad zato što je pojam „francuski“ – ostaje.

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
