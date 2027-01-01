# Animacije likova

## Što postoji

```bash
L=/c/B_U_26/LKU/A_Tools/blender/AK/gradnja   # izvor animacija od 1.1.2027; u kompleti/ su samo preusmjerenja
grep -nE "^def A[0-9]+" $L/animacije.py                                     # sve funkcije s parametrima
grep -oE '@sifra\("A[0-9]+' $L/animacije.py | sort -t A -k2 -n | tail -1      # zadnja zauzeta šifra
```

Opis što koja radi: `wie-weit-filmovi-popis-asseta-i-animacija.md`, poglavlje 2. **Iskoristi postojeću s drugim parametrima prije nego što praviš novu**
(brzina, jačina, ruka L/R, broj ponavljanja). Kombinacija postojećih nije nova šifra.

## Kako se slaže radnja

- Funkcija primi `korijen` lika i kadar, a vrati kadar na kojem je gotova: `k = AN.A02_hoda(L, [P, CILJ], k + 1, brzina=1.4)`.
- `import ep_alati as EA; from ep_alati import AN, lik3_lice, s`; `s(2.5)` = kadar na 2,5 s (24 sl./s).
- `EA.lik(uloga, mjesto, gleda)`: uloga 100, 104 ili 903 uvozi lika 100, 127 ili 107. Uloga nije broj lika.
- `EA.sjedni`, `EA.disi`, `EA.pogledi`, `EA.emocije`, `EA.zagladi`, `EA.kamera`, `EA.kamera_fiksna`, `EA.svjetlo_kljuc`, `EA.spremi`.
- Trajanja drži u rječniku `K = {}` (npr. `K["skace"] = k`) i na njih veži poglede, emocije i svjetlo. Tako promjena jednog pokreta pomakne sve.

## Nova animacija

1. Prva slobodna šifra na kraju, bez obzira na temu.
2. U `$L/animacije.py` (LKU, ne u `kompleti/`): `@sifra("A221")` + `def A221_<ime>(korijen, ..., kadar, trajanje=…, jacina=…)`; vraća završni kadar. Radi na sva tri lika jer mjere čita
   s lika, ne iz brojki. Pomoćno bez pokreta ide u `$L/alati.py`.
3. Isti dan: redak u `KATALOG_ANIMACIJA.md` (stanje izrade i popis), u popis asseta i u `V-00-Pregled.md` poglavlje 7.
4. `provjeri_katalog.py` → U REDU, zatim `izvoz_sifri.py` (isti ključ za Unity).

Životinje i predmeti koji se sami kreću (golub, lopta, kolica) nisu animacije lika i nemaju šifru A. Njihov pokret je u skripti epizode.

## Kako pokret izgleda dobro

- **Priprema - radnja - smirivanje.** Kratak zamah unatrag prije skoka, preklop i smirivanje nakon njega.
- Lik ide najkraćim putem. Pokret se prilagodi mjestu; ne dodaje se šetnja.
- Okret nikad u jednoj ili dvije sličice, na mjestu najviše oko 8° po sličici.
- Predmet u rukama je 3-4 cm ispred trbuha i okreće se s likom.
- Za stolom: prije ustajanja `A190` (odmakne se sa stolicom), nakon sjedanja `A191` (primakne se).
- Pri penjanju se stopalo prvo digne iznad ruba. Stopalo na plohi ne kliže.
- Savijanje leđa ide preko kostiju trbuh i prsa (`trup3.primijeni(korijen)` u skripti epizode).
- Bez prstiju: šaka je kuglica, predmet je vezan za kraj podlaktice.

## Zamke

- **Više izvora na istoj kosti** (pogled, emocija, disanje) daje trzaje glave. Na kraju uvijek `EA.zagladi([L1, L2], KRAJ, glavni=L1)`.
- **Animacija na kraju vraća lice u osnovno.** Izraz koji mora ostati do kraja drži lokalni `drzi_lice()` (vidi `ep28_kauc_krug2.py`); traži broj lika
  (100, 107, 127), ne ulogu.
- `clean_epizoda.py` zadržava sve `I_…` objekte koje nađe u bilo kojoj `epNN_*.py`, i u staroj. Što ne smije ostati, ukloni iz scene u novoj skripti.
- Novi svijet (World) mora imati čvor imena `Background`; čista scena mu postavi boju, ali animirane vrijednosti ostaju.
