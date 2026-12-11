# Zadatak: pitanja s otvorenim odgovorima prevesti s hrvatskog na bosanski (bs-BA) – latinica, ijekavica

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Navedi vrstu povrća.“) i upisuje odgovor. Upis se uspoređuje s popisom odgovora (naziv + aliasi).
Popis je na hrvatskom. Ti ga prevodiš na **bosanski standardni jezik, ijekavica, latinica**, za igrače u Bosni i Hercegovini.
Pišeš **samo ono što se razlikuje** od hrvatskog ulaza – to je manji dio popisa. Hrvatski naziv ostaje alias automatski – ne ponavljaj ga.
Mala/velika slova, dijakritika (č = c) i tipfelere igra prepoznaje sama – ne dodaješ aliase koji se razlikuju samo u tome.

## Pravila
1. **Ijekavica i latinica** ostaju (rijeka, mlijeko, dijete, vrijeme).
2. **Bosanske riječi** gdje se razlikuju od hrvatskih: hiljada (tisuća), hemija (kemija), fudbal (nogomet), voz (vlak), avion (zrakoplov), sedmica (tjedan),
   januar…decembar (juni, juli, august), hljeb (kruh), kahva/kafa, općina, historija (povijest), tačno (točno), paradajz (rajčica), krompir, kašika (žlica),
   ljekar (liječnik), apoteka (ljekarna), pozorište (kazalište), sprat (kat), računar (računalo), fabrika (tvornica), univerzitet (sveučilište),
   porodica (obitelj), sto (stol), so (sol), pasoš (putovnica), cigla (opeka), peškir (ručnik), tanjir (tanjur), sveska (bilježnica).
   Neutralni bosanski standard. **Ako je hrvatska riječ u BiH jednako uobičajena – ne diraj.**
3. **Strana imena kao u hrvatskom izvoru** (izvorni zapis: München, Regensburg, Shakespeare), egzonimi Beč, Rim – ne mijenjaj ih.
4. **Isti pojam**, isto značenje. Ništa ne brišeš. Ne izmišljaj.
5. **Tekst pitanja:** prevedi ga samo ako se razlikuje od hrvatskog (inače bez T).
6. **Novi odgovor (N)** – samo ako je točan, kratak, u BiH općepoznat i u popisu ga NEMA ni pod kojim nazivom (bosanska jela, marke, mjesta, osobe
   kad pitanje to traži). **Najviše 5 po pitanju**, radije manje. Ako nisi siguran – ne.
7. **Alias (A)** – drugi uobičajeni bosanski naziv istog pojma. Samo ako bi ga igrač stvarno upisao.

## Ulaz
Za svako pitanje: `Q⇥šifra⇥tekst pitanja`, zatim po redak za svaki odgovor: `broj⇥naziv⇥alias1; alias2` (⇥ = TAB; aliasa može i ne biti).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa se ne mijenja (tekst i svi nazivi jednaki na bosanskom)
- blok (samo retci koji su potrebni):
  ```
  Q⇥šifra
  T⇥tekst pitanja na bosanskom
  broj⇥bosanski naziv
  A⇥broj⇥alias; alias
  N⇥naziv⇥alias; alias
  ```
Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza točno jednom.
