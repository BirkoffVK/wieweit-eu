# Kasne izmjene izvora i nalazi slijepe provjere (duel), jedan jezik `<j>`

Mapa: `C:/B_U_26/wieweit-eu/B_App/content/izdanja/ed_04/duel/ko/prijevod/`. Radiš sam, bez agenata i weba.
1. Pročitaj `kasne_izmjene.txt` (paket⇥šifra⇥što je promijenjeno). Za **svaku** šifru uzmi sadašnji engleski blok iz `izvor/NNN.txt` i sadašnji prijevod (ispis: `py -X utf8 tools/izdanje/duel_blok.py 04 ko <j> <šifre>` iz `C:/B_U_26/wieweit-eu/B_App`) i dovedi prijevod u sklad s izvorom.
2. Pročitaj `<j>/slijepo_nalaz.txt`, ako postoji. „KRIVO“: ako je kriv agent koji je pogađao, ništa. Ako su odgovori pomaknuti, pitanje dvosmisleno ili drugi odgovor u tom jeziku stvarno točan: ispravi pitanje ili zamijeni **netočan** odgovor (s novim kratkim objašnjenjem). „!“: isto. Točan odgovor i njegov položaj ne mijenjaš.
3. Zapiši sve promijenjene blokove u `<j>/pregled/zzzz_zadnje.txt` (čita se zadnja i nadjačava sve ostale; ako već postoji, zamijeni ili dopiši blokove, ne briši ostale): `Q⇥šifra⇥pitanje`, zatim `1-4⇥*|-⇥odgovor⇥objašnjenje`, pravi TAB, prazan red između blokova, oznaka i redoslijed kao u izvoru.
4. `py -X utf8 tools/izdanje/duel_prijevod.py 04 ko spoji <j>` i `py -X utf8 tools/izdanje/duel_pomak.py 04 ko <j> de hr`. Mora biti 8497 / 8497, bez „KRIVA OZNAKA“.

Pravila jezika: `<j>/uputa.md`. Prirodan jezik, pitanje ne smije sadržavati odgovor, odgovori su četiri različita pojma.
Završna poruka na hrvatskom, najviše 8 redaka: broj izmijenjenih, što je bilo stvarno krivo, greške engleskog izvora ako ih vidiš.

## Strojne sumnje (obavezno u zadnjem krugu)

Nakon kasnih izmjena prođi i cijeli `<j>/sumnje.txt` (šifra, vrsta, EN pitanje, prijevod, odgovori). Oko desetine ih je stvarnih. Ispravi samo stvarne: pitanje sadrži odgovor ili njegov korijen i time **odaje** točan odgovor (ne ako istu riječ imaju i netočni odgovori), ostatak engleskog koji nije vlastito ime, krivi oblik ili krivi broj. Ostale ostavi. U izvještaju javi koliko ih je bilo stvarnih.
