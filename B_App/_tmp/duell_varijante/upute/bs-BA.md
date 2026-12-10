# Zadatak: duel-pitanja s hrvatskog (hr-HR) prevesti na bosanski za igrače u Bosni i Hercegovini (bs-BA) – latinica, ijekavica

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan, 3 distraktora). Pitanja su napisana na hrvatskom za igrače u Hrvatskoj.
Ti ih prevodiš na **bosanski standardni jezik, ijekavica, latinica**, za **igrače u Bosni i Hercegovini**. Igra je iz Njemačke –
njemačke teme (gradovi, marke, pojmovi) su dopuštene i ostaju.

## Pravila
1. **Ijekavica i latinica** ostaju (rijeka, mlijeko, dijete, vrijeme).
2. **Bosanske riječi** gdje se razlikuju od hrvatskih: hiljada (tisuća), hemija (kemija), fudbal (nogomet), voz (vlak), avion (zrakoplov), sedmica (tjedan),
   januar/februar/mart/april/maj/juni/juli/august/septembar/oktobar/novembar/decembar (mjeseci), hljeb (kruh), kahva/kafa, općina, historija (povijest),
   tačno (točno), paradajz (rajčica), mrkva, krompir, kašika (žlica), riža, ljekar (liječnik), apoteka (ljekarna), pozorište (kazalište), sprat (kat),
   računar (računalo), fabrika (tvornica), univerzitet (sveučilište), porodica (obitelj), sto (stol), so (sol), grah, hiljadu. Infinitiv i „da + prezent“ oboje dopušteni.
   Glasovi h u riječima kahva, mehko nisu obavezni – piši neutralni bosanski standard. Ako je hrvatska riječ u BiH jednako uobičajena – ne diraj.
3. **Strana imena:** kao u hrvatskom izvoru (izvorni zapis: München, Shakespeare), egzonimi Beč, Rim.
4. **Točan odgovor ostaje isti pojam**, preveden na bosanski. Isto značenje, ista težina, isti broj odgovora. Ništa ne dodaješ.
5. **Sadržaj vezan uz Hrvatsku** (HNL, HRT, Konzum, hrvatski praznici, županije, „u Hrvatskoj“): ako postoji prirodan bosanski ekvivalent i točan
   odgovor ostaje isti → prilagodi (Premijer liga BiH, BHRT, kanton/općina, „u Bosni i Hercegovini“). Ako se ne može, a igraču u BiH je nepoznato ili
   netočno → `X`.
6. Prevedi i distraktore i objašnjenja (obj). Distraktori i dalje moraju biti netočni. Ne smiješ otkriti odgovor u pitanju.

## Ulaz
Za svako pitanje blok: `Q⇥šifra⇥typ⇥vrsta⇥težina⇥pitanje`, `R⇥točan⇥obj`, 3× `F⇥distraktor⇥obj` (⇥ = TAB).

## Izlaz – za SVAKO pitanje točno jedno od:
- puni blok s TAB-ovima:
  ```
  Q⇥šifra⇥STATUS⇥pitanje
  R⇥točan⇥obj
  F⇥distraktor⇥obj
  F⇥distraktor⇥obj
  F⇥distraktor⇥obj
  ```
  STATUS = `T` (prijevod) ili `P` (prijevod + prilagođen sadržaj). R uvijek prvi, zatim 3 F.
- `X šifra razlog` – ne može se koristiti za BiH (kratko, zašto)

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
