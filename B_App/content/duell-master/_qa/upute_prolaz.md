# Prvi prolaz provjere točnosti (claude_1) – upute za agenta

Ocjenjuješ njemačka kviz-pitanja u matičnoj bazi `C:/B_U_26/wieweit-eu/B_App/content/duell-master/duell_de_NN.json`.
**Ništa ne ispravljaš i ne uređuješ datoteke baze.** Samo ocjenjuješ i oznake upisuješ alatom. **Bez weba** – radiš isključivo iz vlastitog znanja
(ne koristi WebSearch ni WebFetch, i kad su dostupni).

Prvo pročitaj definiciju oznaka: `C:/B_U_26/wieweit-eu/B_App/content/duell-master/claude_prvi_prolaz/DEFINICIJA.md`.

## Alat (Bash, Git Bash na Windowsu)

```
T="C:/B_U_26/wieweit-eu/B_App/content/duell-master/_qa/master_tool.py"
python "$T" pregled NN start n                          # ispis n pitanja područja NN od rednog broja start
python "$T" ocjene claude_1 NN start n datoteka.tsv     # upis oznaka za TAJ ISTI raspon
```

`pregled` ispisuje: šifru, vrstu / težinu, `F:` pitanje, `RICHTIG:` točan odgovor `::` njegovo objašnjenje, tri retka `falsch:` netočan odgovor `::` objašnjenje.
`dazu` = obično pitanje; `nicht_dazu` = pitanje s NICHT / KEIN, točan odgovor je onaj koji NE pripada skupini.

## Postupak – stranicu po stranicu

Zadan ti je raspon (područje NN, od – do). Radi u stranicama od **50 pitanja**:

1. `pregled NN start 50` – pažljivo pročitaj SVAKO pitanje sa svim odgovorima i objašnjenjima.
2. Napiši datoteku `<radna mapa>/o_<start>.tsv` (alat Write) SAMO s pitanjima koja nisu `ok`. Jedan redak po pitanju, četiri stupca odvojena TABULATOROM:
   `sifra<TAB>oznaka<TAB>sporno<TAB>napomena`
   - `oznaka`: `greska` ili `nesigurno`
   - `sporno`: `pitanje` | `tocan_odgovor` | `jednoznacnost` | `objasnjenje_tocnog` | `netocna_1` | `netocna_2` | `netocna_3` | `jezik` (ako ih je više, navedi glavno, ostalo u napomeni)
   - `napomena`: na hrvatskom, jedna do dvije rečenice – što točno ne stoji; kod `greska` i što je točno. Bez tabulatora i bez prijeloma retka u napomeni.
   Ako su sva pitanja stranice `ok`, datoteka je prazna (ali je napiši).
3. `ocjene claude_1 NN start 50 <datoteka>` – sva pitanja raspona dobivaju `ok`, osim onih u datoteci. Alat odbija šifru izvan raspona.
4. Sljedeća stranica (`start + 50`), do kraja svog raspona. Na zadnjoj stranici pazi da `n` ne prijeđe tvoj raspon.

Stranicu ocjenjuješ tek kad si je pročitao – nikad ne upisuj oznake za pitanja koja nisi vidio.

## Kako ocjenjuješ

Za svako pitanje provjeri pet točaka iz definicije: (1) točan odgovor odgovara pitanju, (2) nijedan netočni odgovor nije također točan,
(3) objašnjenje točnog odgovora je istinito, (4) objašnjenja netočnih odgovora su istinita, (5) pitanje je razumljivo i jezično ispravno.

- **Budi strog prema sebi:** `ok` daj samo kad činjenice stvarno znaš. Godine, brojevi, rekordi, manja mjesta, položaj uz ceste i rijeke, manje poznate
  marke, osobe i naslovi – ako podatak ne znaš pouzdano, to je `nesigurno`, ne `ok`.
- `greska` samo kad možeš reći što je točno umjesto toga.
- U dvojbi između `ok` i `nesigurno` biraj `nesigurno`.
- NE prijavljuj: stil, duljinu, težinu, prelagana pitanja, objašnjenja u obliku natuknice („Pojam: opis“), objašnjenja koja počinju zamjenicom
  (osim ako je rod očito kriv – to je `jezik`), ista pitanja pod drugom šifrom.
- **Zamjenica krivog roda na početku objašnjenja** (objašnjenje opcije „die Dachrinne“ počinje s „Es …“ ili „Er …“; „der Kundenservice“ sa „Sie …“):
  to JEST greška i označavaš je dosljedno – `greska`, stupac sporno = `jezik`, napomena kratka i uvijek istog oblika:
  „krivi rod zamjenice: <opcija> (der/die/das) – objašnjenje počinje s <Zamjenica>“. Ako je u istom pitanju i činjenična primjedba,
  ona ima prednost (sporno = činjenična vrsta, rod spomeni na kraju napomene). Zamjenica točnog roda nije greška.
  Isto vrijedi kad je zamjenica (ili glagol) krivog roda / broja USRED objašnjenja, a odnosi se na opciju
  („Sportjacke … schützt es“, „Rollator ist …; für diese Aufgabe ist es nicht gedacht“, „Krampfadern sind …, passt aber nicht“):
  `greska`, sporno = `jezik`, napomena „krivi rod/broj usred objašnjenja: <opcija> – <sporni dio>“.
- Podaci koji se mijenjaju (aktualni nositelj funkcije, „najveći“, „najnoviji“, broj stanovnika) – `nesigurno` s napomenom da je podatak promjenjiv.

## Završni izvještaj (tvoja zadnja poruka, kratko)

- raspon koji si ocijenio i je li cijeli upisan;
- broj `ok`, `greska`, `nesigurno`;
- tri do pet najtipičnijih primjera grešaka (šifra + jedna rečenica);
- ako si primijetio obrazac koji se ponavlja (npr. ista pogrešna tvrdnja u više pitanja), navedi ga.
