# Prompt: oglas EP43 na svim jezicima sučelja

Radi u `C:\B_U_26\wieweit-eu`, u postojećoj mapi. Metoda i pravila isti su kao za EP42 (`PROMPT-EP42-svi-jezici.md`, `.claude/skills/video-scena-reklama/aplikacija.md`). Ovdje je samo ono što je za EP43 drugačije.

## Cilj

43 videa 1080×1920: `EP43-Oglas_<kod>_1080.mp4` u novoj mapi `A_Doku/AB_Art/Video-MPEG-proba/E43-Oglas-43/`, uključujući hrvatski (spojeni hrvatski još ne postoji, složi ga prvog).
Render bez teksta: `Video-MPEG-proba/EP43-Kafic_v1_0001-0408.mp4`. Prvo provjeri veličinu; ako nije 1080×1920, stani i javi Kresimiru.

## Prvo pročitaj

`V-43-Dvoboj-za-muffin.md` (odlomak „Izvedeno“) i `kompleti/build_ep43.py` (`TEKST` je po jeziku, za sada samo hr; vlastiti raspored s dvije trake).

## Tekst (hrvatski je Kresimir odobrio 22. 12. 2026.)

| Ključ | hr | Napomena |
|---|---|---|
| oznaka | Duel 1 na 1 | naziv duela kao u aplikaciji na tom jeziku; kratko, desno od loga |
| pitanje | Koji je najveći grčki otok? | jedan red |
| odgovori | Rodos, Kreta | redom Wie (netočno), Weit (točno); uobičajeni naziv na tom jeziku |
| ocjena | netočno, točno | kratko, najbolje riječi iz aplikacije |
| naslov | Izazovi prijatelja 1 na 1 | završna ploča |
| podnaslov | Odvozi vožnje, osvoji karte za duele | izrazi za vožnju i karte kao u aplikaciji |

- **Pitanje je iz baze** (`HR-02.04.02-001`): gdje u bazi postoji na tom jeziku, uzmi pitanje i odgovore odande (samo čitanje). Ostalo prevedi.
- **Odgovori se ne prilagođavaju zemlji:** točan je svugdje Kreta.
- Imena Wie i Weit ostaju ista na svim jezicima.
- Cijenu i pretplatu ne spominji. Podnaslov ne smije obećati da su dueli neograničeno besplatni.

## Koraci

1. Prijevodi u `TEKST` u `build_ep43.py` (kopija prije toga u `kompleti/Arhiva/`), provjera jednim Sonnet agentom, pregledne slike, jedan krug ispravaka.
   Sličice za pregled: `A_Doku/AB_Art/Video -2 krug/_rad/slicice/EP43_2026-12-22_122952`. Na 152. sličici traka se upravo puni, to je namjerno.
2. `slozi_ep43_svi.py` po uzoru na `slozi_ep42_svi.py`, isprobaj na hrvatskom i daj Kresimiru putanju hrvatskog videa i jednu naredbu za PowerShell. Ostala 42 jezika pokreće on.
3. Kad javi da je gotovo: 43 datoteke, po jedna sličica iz svake, stanje u `V-43`.

`ep43_dvoboj.py` i izvornu scenu ne diraj. `oglas_natpisi.py` samo dodaci.
