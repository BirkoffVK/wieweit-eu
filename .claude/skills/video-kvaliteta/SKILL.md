---
name: video-kvaliteta
description: Kvaliteta i predaja videa u projektu Wie weit? - jedan pogled na sličice prije predaje, popis onoga što mora biti dobro, poznate greške iz ranijih epizoda, MP4 postavke, obrada Geminijevih i Kresimirovih primjedbi, zapis nakon predaje. Koristi prije nego što Kresimiru predaš .blend epizodu ili oglas i kad stignu primjedbe.
---

# Kvaliteta i predaja

Cilj je da Kresimir ne nalazi greške koje se vide na prvi pogled. Nije cilj savršenstvo ni mjerenje: **jedan pogled, jedan krug ispravaka, predaja.**

## Pogled prije predaje

`krug2.sh` zadnjim parametrom napravi sličice. Odaberi 6-8 kadrova: prva sekunda, svaki preokret (sličica prije i poslije), najjača emocija, zadnja sekunda.
Otvori `sve.png` i odgovori na ovo:

1. Vidi li se u prvoj sličici o čemu se radi?
2. Vide li se **lica** svih likova koji nešto izražavaju?
3. Vidi li se predmet koji nosi priču, i odvaja li se od podloge?
4. Vidi li se svaki preokret kao razlika između dvije sličice (svjetlo, položaj, izraz)?
5. Je li išta pregorjelo u bijelo, presivo ili pretamno?
6. Prolazi li tko kroz stol, stolicu, zid ili drugog lika? Lebdi li što?
7. Je li glava, šešir ili rekvizit odrezan rubom kadra? Ima li previše praznog?
8. Je li izraz na kraju onaj koji priča traži?

Nađeš grešku: ispravi je i pogledaj ponovno samo taj dio. Nakon jednog kruga predaj, a što nije riješeno napiši u poruci. Usporedba s ranijim greškama: [poznate-greske.md](poznate-greske.md).

**Što se ovdje ne radi:** mjerenje razmaka, usporedbe prije/poslije, puni render, provjera drugih epizoda. To samo na izričit Kresimirov zahtjev. MP4 renderira Kresimir.

## Izlaz

- `mp4_proba.py -- spremi v2`: 540×960, H.264, 24 sl./s, bez zvuka, u `A_Doku/AB_Art/Video-MPEG-proba/EPNN-<Mjesto>_v2_…mp4`. `krug2.sh` to već radi.
- Nakon ispravaka na već renderiranom videu povećaj oznaku (`v3`), da se stari i novi ne pomiješaju.
- Konačna veličina (1080×1920) tek kad Kresimir odobri probu.
- Zvuk na gotov video (efekti i crkutanje likova, mapa `A_Video_Zvuk`): [zvuk.md](zvuk.md).

## Primjedbe (Kresimir ili Gemini)

1. Svaku stavku označi: vrijedi, već riješeno ili protivi se Kresimirovoj odluci. Gemini često traži nešto što je Kresimir izbacio; to se ne vraća bez pitanja.
2. Prije nego što napišeš „već riješeno“, pogledaj baš taj trenutak na sličici.
3. Ispravi samo ono što je navedeno.
4. Ako se greška može ponoviti, dopiši je u `poznate-greske.md`; tako skill svaki put postaje bolji. Primjedbu upiši u `Video-Sprint/Primjedbe-pregled-scena.md`.

## Predaja

Kratka poruka na hrvatskom: putanja datoteke, trajanje, što je novo, što je pogledano na sličicama, a što nije, i poznate mane. Podsjetnik ako treba: otvorenu datoteku
ponovno učitati (File > Revert). Najviše jedno pitanje, na kraju.
Zatim isti dan: `V-NN-<Naziv>.md` (stanje), fond priča ako se priča promijenila, katalozi, bilješka `project_video_krug2`.
- **Poveznice za objavu:** uz predaju napiši gotove poveznice s oznakom (`?von=tiktok-ep25-hr`) po [poveznice.md](poveznice.md) i zapiši ih u datoteku epizode.
