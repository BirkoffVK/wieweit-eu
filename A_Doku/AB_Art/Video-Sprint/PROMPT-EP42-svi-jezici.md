# Prompt: oglas EP42 na svim jezicima sučelja

Radi u `C:\B_U_26\wieweit-eu`, u postojećoj mapi. Metoda i pravila isti su kao za EP46 i EP41 (`PROMPT-EP46-svi-jezici.md`, `PROMPT-EP41-svi-jezici.md`, `.claude/skills/video-scena-reklama/aplikacija.md`). Ovdje je samo ono što je za EP42 drugačije.

## Cilj

43 videa 1080×1920: `EP42-Oglas_<kod>_1080.mp4` u novoj mapi `A_Doku/AB_Art/Video-MPEG-proba/E42-Oglas-42/`. Uključuje i hrvatski: spojeni hrvatski video još ne postoji, pa njega složi prvog i daj Kresimiru putanju.
Render bez teksta: `Video-MPEG-proba/EP42-Dnevni_v1_….mp4` (Kresimir ga je renderirao u velikoj rezoluciji, novi render ne treba).

## Prvo pročitaj

`V-42-Obiteljska-piramida.md` (odlomak „Izvedeno“) i `kompleti/build_ep42.py` (`TEKST` je već po jeziku, vlastiti raspored 2 x 2 kartice).

## Tekst (hrvatski je Kresimir odobrio 22. 12. 2026.)

| Ključ | hr | Napomena |
|---|---|---|
| racuni | 4 zasebna računa | kratko, stoji desno od loga |
| pitanje | Navedi životinju s farme. | jedan red |
| tko | Tata, Mama, Baka, Mali | topli kućni izrazi, kako se kaže u obitelji; „Mali“ = najmlađi dječak u kući, najviše oko 9 znakova |
| odgovori | Krava, Koza, Puran, Alpaka | prevode se izravno |
| vozila | autobus, auto, vlak, raketa | nazivi iz aplikacije (`ui_texte`, ključevi `fahrzeug.*`) |
| naslov | Jedna obitelj, 4 zasebna računa | završna ploča |
| podnaslov | Probaj besplatno | Kresimir 22. 12. 2026.: znači „isprobaj bez plaćanja“, ne „igra je besplatna“ (de „Kostenlos ausprobieren“, en „Try it for free“). Cijenu, pretplatu i Family ne spominjati |

Kilometri se ne mijenjaju: +49, +58, +67, +134 km.

## Kultura jezika

Odgovori moraju imati smisla ondje gdje se oglas gleda. Prva tri su obične domaće životinje, četvrta je rijetka, ali je svatko prepozna.
- `es-AR`: alpaka je ondje obična, pa je rijedak odgovor **Avestruz** (noj).
- Za ostale jezike provjeri isto (npr. je li puran ondje poznat s farme). Prijedlog zamjene napiši Kresimiru, ne mijenjaj sam.

## Koraci

1. Prijevodi u `TEKST` u `build_ep42.py` (kopija prije toga u `kompleti/Arhiva/`), provjera jednim Sonnet agentom, pregledne slike, jedan krug ispravaka.
   Sličice za pregled: `A_Doku/AB_Art/Video -2 krug/_rad/slicice/EP42_2026-12-22_121510`.
2. `slozi_ep42_svi.py` po uzoru na `slozi_ep41_svi.py`, isprobaj na hrvatskom i daj Kresimiru jednu naredbu za PowerShell. Slaganje pokreće on.
3. Kad javi da je gotovo: 43 datoteke, po jedna sličica iz svake, stanje u `V-42`.

`ep42_obitelj.py` i izvornu scenu ne diraj. `oglas_natpisi.py` samo dodaci.
