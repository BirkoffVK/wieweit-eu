# Prompt: oglas EP41 na svim jezicima sučelja

Radi u `C:\B_U_26\wieweit-eu`, u postojećoj mapi. Metoda, pravila, jezici i izrazi iz aplikacije isti su kao za EP46: `PROMPT-EP46-svi-jezici.md` i odlomak „Metoda: oglas na svim jezicima“ u `.claude/skills/video-scena-reklama/aplikacija.md`. Ovdje je samo ono što je za EP41 drugačije.

## Cilj

43 videa 1080×1920: `EP41-Oglas_<kod>_1080.mp4` u novoj mapi `A_Doku/AB_Art/Video-MPEG-proba/E41-Oglas-41/`. Hrvatski uzor je `Video-MPEG-proba/EP41-Oglas_hr.mp4` (Kresimir ga je pregledao).

## Prvo pročitaj

`V-41-Dijaspora-dva-jezika.md`, `kompleti/build_ep41.py` (vlastiti raspored s dvije kartice), `kompleti/slozi_ep46_svi.py` (uzor skripte za slaganje).

## Kartice

- **Gornja (Wie):** jezik oglasa. Pitanje „Navedi nešto što ide u kofer.“, odgovor „Čarape“, autobus, `+49 km`. Čarape se prevode izravno.
- **Donja (Weit):** drugi jezik. U svim oglasima je to njemački („Nenne etwas, das in den Koffer kommt.“, vozilo „Rakete“, `+134 km`). U oglasima `de` i `de-CH` drugi jezik je engleski („Name something that goes in a suitcase.“, „rocket“).
- **Vrijedi od 29. 12. 2026. (Kresimir):** obje su kartice na jeziku oglasa, donja je „Termofor“ na tom jeziku (`RAKETA` u `build_ep41.py`). Stavke niže o njemačkoj i engleskoj donjoj kartici više ne vrijede.
- **Promijenjeno 22. 12. 2026. (Kresimir, nakon Geminijeva pregleda):** odgovor na donjoj kartici uvijek je na jeziku te kartice: njemački „Wärmflasche“, a u oglasima `de` i `de-CH` engleski „Hot-water bottle“. Sljedeća stavka i tablica niže više ne vrijede.
- *(ne vrijedi)* **Rijedak odgovor na donjoj kartici nije prijevod.** Mora imati smisla u kulturi jezika oglasa (Kresimir 22. 12. 2026.): stvar koju ljudi iz te zemlje nose od kuće i odmah je prepoznaju. Uzmi ga iz tablice i napiši jezikom i pismom oglasa, i kad je kartica njemačka: gledatelj ga mora prepoznati u sekundi.
- **Završna ploča:** „Igrajte zajedno na 39 jezika“ / „3 besplatne vožnje svaki dan“ / wieweit.com.

## Rijedak odgovor po jeziku

| Kod | Odgovor | Što je to |
|---|---|---|
| az | Narşərab | umak od šipka |
| bg | Лютеница | namaz od paprike i rajčice |
| bs | Sudžuka | suha kobasica |
| ca | Fuet | tanka suha kobasica |
| cs | Lázeňské oplatky | toplički vafli |
| da | Lakrids | slatki korijen |
| de | Schwarzbrot | crni kruh |
| de-CH | Cervelat | nacionalna kobasica |
| el | Ρίγανη | origano |
| en | Teabags | vrećice čaja |
| es | Jamón | pršut |
| es-AR | Dulce de leche | karamel-krema |
| et | Kama | mješavina prženog brašna |
| fi | Salmiakki | slani slatki korijen |
| fr | Camembert | sir |
| ga | Arán sóide | irski kruh sa sodom |
| hr | Ajvar | - |
| hu | Pirospaprika | mljevena paprika |
| hy | Բաստուրմա | sušena govedina |
| is | Harðfiskur | sušena riba |
| it | Parmigiano | parmezan |
| ka | ჩურჩხელა | orasi u zgusnutom moštu |
| la | Garum | rimski riblji umak (šala) |
| lb | Kachkéis | kuhani sir |
| lt | Juoda duona | crni kruh |
| lv | Rupjmaize | raženi kruh |
| mk | Ајвар | - |
| mt | Galletti | slani krekeri |
| nb | Brunost | smeđi sir |
| nl | Hagelslag | čokoladne mrvice za kruh |
| pl | Kabanosy | tanke suhe kobasice |
| pt-BR | Paçoca | slatkiš od kikirikija |
| pt-PT | Bacalhau | sušeni bakalar |
| ro | Zacuscă | namaz od povrća |
| ru | Гречка | heljda |
| sk | Bryndza | ovčji sir |
| sl | Potica | orehnjača |
| sq | Çaj mali | planinski čaj |
| sr | Ajvar | pismo kao u aplikaciji |
| sr-ME | Pršut | - |
| sv | Knäckebröd | hrskavi kruh |
| tr | Salça | koncentrat rajčice |
| uk | Сало | slanina |

Sonnet agent uz prijevode provjeri i ovu tablicu: poznaje li to ondje svatko, je li pravopis točan, ima li boljeg primjera. Bez robnih marki. Prijedlog zamjene napiši Kresimiru, ne mijenjaj sam.

## Koraci

1. Kopija scene `Video -2 krug/EP41_Aerodrom_Dijaspora_clean.blend` → `EP41_Aerodrom_Dijaspora_1080_clean.blend`, render na 100 %, `filepath = "//..\\Video-MPEG-proba\\EP41-Aerodrom_1080_"`. Render pokreće Kresimir.
2. `build_ep41.py`: `KARTICE` sada vrijedi samo za hr. Tekst kartica prebaci u `TEKST` po jeziku; hrvatski mora izgledati isto kao sada. Prije toga kopija u `kompleti/Arhiva/`.
3. Provjera prijevoda, pregledne slike, jedan krug ispravaka.
4. `slozi_ep41_svi.py` po uzoru na EP46, isprobaj na jednom jeziku i daj Kresimiru jednu naredbu za PowerShell.
5. Kad javi da je gotovo: 43 datoteke, po jedna sličica iz svake, stanje u `V-41`.
