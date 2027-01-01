# Zvuk na gotov video (Krešimir 29. 12. 2026., EP20 odobren)

Efekti i crkutanje likova: **bez glazbe i bez riječi.** Jedan zvuk po videu vrijedi za sve jezike. Izvornik u `Video-MPEG-proba` se ne dira;
video sa zvukom ide u `A_Doku/AB_Art/A_Video_Zvuk/<ime>_zvuk.mp4`. Video po video, sljedeći tek na Krešimirovu riječ.

1. Uzor je `kompleti/zvuk_ep25.py`, zvukovi su u `kompleti/zvuk_alati.py` (nastaju iz formula, bez tuđih snimaka i licenci). Novi zvuk dodaj u alate; odobrene ne mijenjaj.
2. Trenutke uzmi iz ključeva u `_clean.blend` (udar, pad, dodir, korak) i pogledaj ih na sličicama gotovog videa. Skripta epizode nije dovoljna: u EP25 traži dva tapšanja, a u videu je jedno.
3. Zvuk dobiva ono što gledatelj vidi: dodir, pad, let, namig, uši. Bliže kameri = glasnije i dublje. Najjači zvuk čuvaj za obrat, a ispred njega ostavi tišinu.
4. Pokreni: `blender -b --factory-startup --python-exit-code 1 --python zvuk_epNN.py -- <radna mapa>`. Skripta ispiše glasnoću svakog efekta; ispod oko -30 dB na mobitelu se teško čuje (u redu samo za namjerno stišavanje).
5. Claude zvuk ne može čuti: to reci pri predaji, sud donosi Krešimir.

## Crkutanje: glas likova (Krešimir 29. 12.: „kao govor, super“)

- `Z.crkut(lik, sto)`: lik je `mali` (107, visok i brz), `cura` (127, srednji) ili `srednji` (100, dubok i spor). Glas je uvijek isti u svim videima.
- Što kaže: pitanje, cudjenje, tuga, veselje, smijeh, da, ljutnja, napor, zalet, uzbuna. Biraj prema licu na sličici, ne prema skripti.
- Samo kad lik nešto izražava ili se obraća drugome; najviše jedan glas odjednom, drugi odgovori kad prvi završi. Između ostavi tišinu.
- **Malo priče:** oko 4 glasa na 18 s, najviše 5, samo na prekretnicama priče (Krešimir 29. 12.: EP27 s 13 glasova bilo je previše, s 5 „dobra mjera, čak može još 10 % manje“). Skok, naprezanje i hod nose efekti, ne glas. Druga verzija: `Z.zavrsi(…, "_ver2")`, prva ostaje.
- Uzor: `zvuk_ep28.py` i `zvuk_ep27_v2.py` (količina), `zvuk_ep26.py` (razgovor). EP13, 14, 20 i 25 dobili su glasove naknadno (`zvuk_epNN_v2.py`, na Krešimirov zahtjev).

## Oglasi (Krešimir 29. 12.)

- Svaki oglas ide u svoju mapu s jezičnom oznakom u nazivu, kao izvornik: `A_Video_Zvuk/E24-Oglas-24/EP24-Oglas_hr_1080_zvuk.mp4`. `Z.zavrsi` to radi sam kad izvor leži u mapi `ENN-Oglas-NN`.
- Zvuk je isti za sve jezike: `zvuk_ep24.py -- <radna mapa> <jezik>`. Najprije samo hr na slušanje. Kad je odobren, ostale jezike spaja Krešimir sam: `spoji_zvuk.py 24` (PowerShell, oko 1 s po oglasu; slika se ne kodira ponovno, samo se prepiše).
