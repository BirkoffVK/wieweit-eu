# Kamera i svjetlo

## Kamera

- Okomito 9:16 (1080×1920), 24 sl./s, **jedan miran kadar, bez rezova**. Pomiče se samo ako radnja ne stane.
- `EA.kamera("EPNN", [likovi, predmeti], KRAJ, smjer=…, nagib=…, lens=35)` izračuna udaljenost iz cijelog filma s rubom 5 %. Smjer = zakret pogleda od +y u
  stupnjevima: 0 gleda prema +y (kamera na −y), 180 gleda prema −y.
- Kresimir je zadao pogled (slika iz Blendera): `EA.kamera_fiksna(...)`. Objektiv 50 mm u prikazu odgovara kameri od 28 mm.
- U popis za kadar ide sve što nosi priču, i predmet na zidu ili stropu. Što nije u popisu, može ispasti iz kadra.
- Kamera ide što bliže. Puno praznog poda ili zida znači da je popis preširok ili su predmeti predaleko.
- **Kameru napravi prije pogleda i emocija**, da likovi gledaju baš u nju.
- Odaberi stranu s koje se vide lica svih likova u ključnom trenutku, i predmet s kojim nešto rade.
- Ako u oglasu gore ide tekst: gornjih oko 35 % kadra ostaje mirno i prazno (`shift_y`, vidi `ep24_promo.py`).

## Svjetlo

- Bijela scena lako pregori: bijela lica i pod izgube oblik. Polazne vrijednosti iz EP30 koje rade: svijet (Background) 0,55, sunce 1,2, dva stropna svjetla po 14 W,
  svjetlo sprijeda 22 W, svjetlo lampe 45 W.
- Vrijednosti za svijet moraju biti ključane ako ne želiš 1,0, jer čista scena postavi boju i jačinu.
- **Mrak je taman, ne siv:** svijet oko 0,012, sva obična svjetla na 0. Glavno svjetlo je ono iz priče (zaslon, mjesečina), a na lika koji glumi pada slab plavi odsjaj
  (EP30: 16 W, veličina 1 m, oko 2 m od lika). Radnja u mraku mora se vidjeti.
- **Izvor svjetla mora se vidjeti:** kad se lampa ugasi, gledatelj mora vidjeti žarulju koja je potamnjela, ne samo tamniju scenu.
- Prijelaz upaljeno - ugašeno je u jednoj sličici: ključ prije (`prije=k - 1`) i ključ na `k`.
- U običnom prikazu (Solid) svjetla se ne vide; Kresimiru reci da uključi Rendered ako gleda u Blenderu.
- **Skečevi (EP13-EP29 i novi): svi ista rasvjeta** iz `kompleti/skec_svjetlo.py`: okolno svjetlo 0,60 i jedno sunce 1,6 (52° visoko, 35° lijevo od kamere). Novi skeč upisati u `SKECEVI`, osim ako mu je svjetlo dio priče (EP30, EP51 imaju svoje).
