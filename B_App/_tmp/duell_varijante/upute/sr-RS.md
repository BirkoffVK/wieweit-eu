# Zadatak: duel-pitanja s hrvatskog (hr-HR) prevesti na srpski za igrače u Srbiji (sr-RS) – LATINICA, ekavica

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan, 3 distraktora). Pitanja su napisana na hrvatskom za igrače u Hrvatskoj.
Ti ih prevodiš na **srpski standardni jezik, ekavica, latinica (gajica: č ć đ š ž dž lj nj)**, za **igrače u Srbiji**. Igra je iz Njemačke –
njemačke teme (gradovi, marke, pojmovi) su dopuštene i ostaju.

## Pravila
1. **Pismo: samo latinica.** Nikad ćirilica.
2. **Ekavica:** reka, mleko, dete, lepo, vreme, mesto, hleb, belo, srednjovekovni, uvek, delo, cev (nikad ijekavica: rijeka, mlijeko, dijete…).
3. **Srpske riječi** gdje se razlikuju od hrvatskih: hleb (kruh), voz (vlak), hiljada (tisuća), hemija (kemija), fudbal (nogomet), avion (zrakoplov),
   nedelja (tjedan), januar/februar/mart/april/maj/jun/jul/avgust/septembar/oktobar/novembar/decembar (mjeseci), šta (što), tačno (točno),
   istovremeno (istodobno), Evropa (Europa), istorija (povijest), opština, kafa, sto (stol), so (sol), pasulj (grah), paradajz (rajčica), krompir,
   šargarepa (mrkva), kašika (žlica), pirinač (riža), računar (računalo), fabrika (tvornica), lekar (liječnik), apoteka (ljekarna), pozorište (kazalište),
   sprat (kat), umetnost (umjetnost), mašina (stroj), univerzitet (sveučilište), porodica (obitelj), vazduh (zrak), uslov (uvjet), saobraćaj (promet),
   bezbednost (sigurnost), tim (momčad), igrač, sportista (sportaš), muzika (glazba), autoput (autocesta), rečnik (rječnik), hokej, policajac,
   ćebe (deka), peškir (ručnik), čaršav (plahta), tanjir (tanjur), sveska (bilježnica), olovka, lopta… Infinitiv i „da + prezent“ oboje dopušteni.
4. **Strana imena fonetski po srpskom pravopisu**, i u latinici: Minhen, Beč, Keln, Nirnberg, Šekspir, Njujork, Majkl Džekson, Vroclav.
   Izuzetak: marke i nazivi koji se u Srbiji redovno pišu izvorno (iPhone, Volkswagen, Netflix, WhatsApp, YouTube) – oni ostaju izvorni.
   Kemijski simboli (Fe, H₂O), mjerne jedinice (km, kg) i kratice ostaju.
5. **Točan odgovor ostaje isti pojam**, preveden na srpski. Isto značenje, ista težina, isti broj odgovora. Ništa ne dodaješ.
6. **Sadržaj vezan uz Hrvatsku** (HNL, HRT, Konzum, hrvatski praznici, županije, „u Hrvatskoj“): ako postoji prirodan srpski ekvivalent i točan odgovor
   ostaje isti → prilagodi (Superliga, RTS, opština/okrug, „u Srbiji“). Ako se ne može, a igraču u Srbiji je nepoznato ili netočno → `X`.
7. Prevedi i distraktore i objašnjenja (obj). Distraktori i dalje moraju biti netočni. Ne smiješ otkriti odgovor u pitanju.
8. Pazi na rod i padež (ostrvo je srednjeg roda: „grčko ostrvo“, „najveće ostrvo“).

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
- `X šifra razlog` – ne može se koristiti za Srbiju (kratko, zašto)

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.
