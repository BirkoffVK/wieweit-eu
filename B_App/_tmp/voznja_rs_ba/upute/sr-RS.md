# Zadatak: pitanja s otvorenim odgovorima prevesti s hrvatskog na srpski (sr-RS) – LATINICA, ekavica

Igra „WieWeit? – Quiz“: igrač dobije pitanje („Navedi vrstu povrća.“) i upisuje odgovor. Upis se uspoređuje s popisom odgovora (naziv + aliasi).
Popis je na hrvatskom. Ti ga prevodiš na **srpski standardni jezik, ekavica, latinica (č ć đ š ž dž lj nj)**, za igrače u Srbiji.
Pišeš **samo ono što se razlikuje** od hrvatskog ulaza. Hrvatski naziv ostaje alias automatski – ne ponavljaj ga.
Mala/velika slova, dijakritika (č = c) i tipfelere igra prepoznaje sama – ne dodaješ aliase koji se razlikuju samo u tome.

## Pravila
1. **Samo latinica**, nikad ćirilica. **Ekavica:** reka, mleko, dete, vreme, mesto, hleb, belo, cvet, lek (nikad rijeka, mlijeko…).
2. **Srpske riječi** gdje se razlikuju: hleb (kruh), voz (vlak), hiljada (tisuća), hemija (kemija), fudbal (nogomet), avion (zrakoplov), nedelja (tjedan),
   januar…decembar, šta (što), tačno (točno), Evropa (Europa), istorija (povijest), opština, kafa, sto (stol), so (sol), pasulj (grah), paradajz (rajčica),
   krompir, šargarepa (mrkva), kašika (žlica), pirinač (riža), računar (računalo), fabrika (tvornica), lekar (liječnik), apoteka (ljekarna),
   pozorište (kazalište), sprat (kat), mašina (stroj), univerzitet (sveučilište), porodica (obitelj), vazduh (zrak), saobraćaj (promet),
   bezbednost (sigurnost), sportista (sportaš), muzika (glazba), autoput (autocesta), peškir (ručnik), tanjir (tanjur), sveska (bilježnica),
   pasoš (putovnica), cigla (opeka), stolar/tesar kao u Srbiji. Ako je hrvatska riječ u Srbiji jednako uobičajena – ne diraj.
3. **Strana imena fonetski po srpskom pravopisu** (i u latinici): Minhen, Keln, Nirnberg, Regenzburg, Šekspir, Njujork, Majkl Džekson.
   Izvorni zapis tada ide u alias automatski (to je hrvatski naziv). Marke i nazivi koji se u Srbiji redovno pišu izvorno ostaju (iPhone, Volkswagen,
   Netflix, Coca-Cola). Imena iz bivše Jugoslavije i susjednih latiničnih zemalja kako ih Srbi pišu (Beč, Budimpešta, Ljubljana, Temišvar).
4. **Isti pojam**, isto značenje. Ništa ne brišeš. Ne izmišljaj.
5. **Tekst pitanja:** prevedi ga samo ako se razlikuje od hrvatskog („Navedi grad na Dunavu.“ ostaje isto → bez T).
6. **Novi odgovor (N)** – samo ako je točan, kratak, u Srbiji općepoznat i u popisu ga NEMA ni pod kojim nazivom (srpska jela, marke, mesta, osobe
   kad pitanje to traži). **Najviše 5 po pitanju**, radije manje. Ako nisi siguran – ne.
7. **Alias (A)** – drugi uobičajeni srpski naziv istog pojma (npr. uz „šargarepa“ i „mrkva“). Samo ako bi ga igrač stvarno upisao.

## Ulaz
Za svako pitanje: `Q⇥šifra⇥tekst pitanja`, zatim po redak za svaki odgovor: `broj⇥naziv⇥alias1; alias2` (⇥ = TAB; aliasa može i ne biti).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa se ne mijenja (tekst i svi nazivi jednaki na srpskom)
- blok (samo retci koji su potrebni):
  ```
  Q⇥šifra
  T⇥tekst pitanja na srpskom
  broj⇥srpski naziv
  A⇥broj⇥alias; alias
  N⇥naziv⇥alias; alias
  ```
Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza točno jednom.
