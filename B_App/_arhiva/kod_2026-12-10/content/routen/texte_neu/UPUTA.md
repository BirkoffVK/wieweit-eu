# Tekstovi kolodvora – uputa za agente (Sprint 57-07, Kresimir 9. 12. 2026)

Za svaki kolodvor iz ulazne datoteke `<igra>_NN_ein.json` napiši JEDNU kratku rečenicu (ili dvije kratke) o mjestu, na tri jezika.

## Izvor
- Igra `hr`: izvornik je HRVATSKI, iz članka na hr.wikipedia. Igra `gb`: izvornik je ENGLESKI, iz članka na en.wikipedia.
- Članak čitaj ovako (polje `artikel` iz ulaza):
  `node C:/Users/novar/AppData/Local/Temp/claude/c--B-U-26-wieweit-eu/cd71cf0a-6666-4e56-91fb-7d9cf0330e7b/scratchpad/wiki_auszug.mjs <hr|en> "Naslov 1" "Naslov 2" …`
  (više naslova u jednom pozivu; ispiše prvih 3500 znakova svakog članka). Ako članak ne postoji ili je prazan, probaj očit drugi naslov.
- SAMO činjenice koje stoje u članku. Ništa iz sjećanja, ništa izmišljeno, bez nagađanja. Brojeve prepiši točno.

## Stil (kao postojeći njemački tekstovi igre)
- Jedna zanimljiva, po mogućnosti iznenađujuća ili duhovita činjenica – ono po čemu je mjesto poznato ili što igrač ne bi očekivao.
  NE suhi podaci tipa „grad u županiji X sa Y stanovnika“.
- Primjeri postojećih (njemački): „Drei im Weggla! Die Rostbratwürste sind angeblich so klein, damit man sie nachts durchs Schlüsselloch reichen konnte.“ /
  „In der Fuggerei, der ältesten bestehenden Sozialsiedlung der Welt, kostet die Jahresmiete seit Jahrhunderten 0,88 Euro – plus drei Gebete am Tag.“
- Primjeri pilota (hr): vidi `hr_00_aus.json` u istoj mapi.
- Rat, stradanja, tragedije: s poštovanjem, bez šala.
- Ne spominji naziv mjesta ako nije nužno (naziv je već u naslovu kartice).

## Duljina – OBAVEZNO
- Svaki jezik **najviše 150 znakova** (s razmacima), cilj 90–130. Prebroji. Prostor u sučelju je mali.

## Prijevodi
- Iz izvornika prevedi na druga dva jezika (hr igra → de + en; gb igra → de + hr). Isto značenje, isti elementi, ništa dodano ni izostavljeno.
- Prirodan jezik, ne doslovan. Njemački: „ß“, njemački navodnici „…“. Hrvatski: standardni hrvatski, navodnici „…“. Engleski: britanski pravopis.
- Vlastita imena (nazivi mjesta, građevina) ostaju izvorna osim ustaljenih egzonima (npr. de „Drau“ za Dravu, hr „Temza“ za Thames, en „Danube“).

## Izlaz
Zapiši `<igra>_NN_aus.json` u istu mapu (C:/B_U_26/wieweit-eu/B_App/content/routen/texte_neu/), UTF-8, JSON niz:
`[{"ort": "<id>", "artikel": "<pročitani naslov>", "izvor": "<rečenica ili dio iz članka na kojem se tekst temelji>", "hr": "…", "de": "…", "en": "…"}]`
Svi kolodvori iz ulaza, istim redom. Ako za neki nema članka ni zanimljive činjenice: napiši ipak kratak točan tekst i dodaj `"napomena": "…"`.
Ne mijenjaj nijednu drugu datoteku. Na kraju vrati: broj kolodvora, najdulji tekst po jeziku (znakova), popis napomena.
