# Prompt: oglas EP24 (karta na stolu) na svim jezicima sučelja

Radi u `C:\B_U_26\wieweit-eu`, u postojećoj mapi. Na redu je **iza EP43**. Metoda i pravila isti su kao za EP42 i EP43 (`PROMPT-EP43-svi-jezici.md`, `.claude/skills/video-scena-reklama/aplikacija.md`). Ovdje je samo ono što je za EP24 drugačije.

## Dva uvjeta prije početka

1. **Tekst: odobren** (Kresimir 22. 12. 2026.), hrvatski tekst i tablica odgovora niže.
2. **Render 1080×1920 bez natpisa: gotov** (22. 12. 2026.), `Video-MPEG-proba/EP24-Promo_0001-0408.mp4`.
   `EP24-Promo_Final.mp4` se ne može upotrijebiti: 540×960 i njemački natpisi su već u slici.

## Cilj

43 videa 1080×1920: `EP24-Oglas_<kod>_1080.mp4` u novoj mapi `A_Doku/AB_Art/Video-MPEG-proba/E24-Oglas-24/`, prvo hrvatski na pregled.

## Što se događa u videu (17 s, 408 sličica)

Tri lika za stolom s kartom (DACH, bez napisanih gradova). Autobus krene malo, auto do pola, raketa preleti do cilja.

| Dio | Od - do (s) | Vozilo |
|---|---|---|
| pitanje | 0 - 14 | |
| 1. odgovor | 2,0 - 6,4 | autobus |
| 2. odgovor | 6,6 - 10,2 | auto |
| 3. odgovor | 10,4 - 14,0 | raketa |
| završna ploča | 14,0 - 17,0 | |

Vremena moraju ostati, jer su vezana uz vožnju u 3D-u. Natpisi stanu u gornjih 620 px.

## Tekst (Kresimir odobrio 22. 12. 2026.)

| Ključ | hr | Napomena |
|---|---|---|
| pitanje | Navedi narodni instrument. | jedan red |
| odgovori | Tamburica, Gusle, Lijerica | po zemlji, tablica niže |
| oznake | Često, Rijetko, Super rijetko! | nije još prevedeno; kratko, najbolje riječi iz aplikacije |
| vozila | autobus, auto, raketa | iz aplikacije (`ui_texte`) |
| naslov | Što rjeđi odgovor, to dalje! | osloni se na ključ `traka` u `build_ep46.py`, samo kraće |
| podnaslov | 3 besplatne vožnje svaki dan | već prevedeno u `build_ep46.py`; bez cijene i pretplate |

Kilometri se ne prikazuju.

## Odgovori po zemlji (čest / rijedak / super rijedak)

| Kod | Autobus | Auto | Raketa |
|---|---|---|---|
| hr | Tamburica | Gusle | Lijerica |
| az | Tar | Kamança | Tütək |
| bg | Гайда | Тъпан | Гъдулка |
| bs | Harmonika | Saz | Šargija |
| ca | Gralla | Flabiol | Sac de gemecs |
| cs | Harmonika | Cimbál | Niněra |
| da | Harmonika | Violin | Rummelpot |
| de | Akkordeon | Hackbrett | Maultrommel |
| de-CH | Alphorn | Handorgel | Trümpi |
| el | Μπουζούκι | Λύρα | Γκάιντα |
| en | Guitar | Banjo | Hurdy-gurdy |
| es | Guitarra | Gaita | Zanfona |
| es-AR | Guitarra | Charango | Erke |
| et | Kannel | Akordion | Torupill |
| fi | Kantele | Haitari | Jouhikko |
| fr | Accordéon | Cornemuse | Vielle à roue |
| ga | Fidil | Bodhrán | Píb uilleann |
| hu | Hegedű | Cimbalom | Tekerőlant |
| hy | Դուդուկ | Դհոլ | Քամանչա |
| is | Langspil | Harmonika | Íslensk fiðla |
| it | Fisarmonica | Zampogna | Launeddas |
| ka | ფანდური | დოლი | ჭიბონი |
| la | Tibia | Tympanum | Sistrum |
| lb | Akkordeon | Dudelsak | Dréileier |
| lt | Kanklės | Armonika | Skudučiai |
| lv | Kokle | Akordeons | Stabule |
| mk | Тапан | Гајда | Ќемане |
| mt | Kitarra | Tanbur | Żaqq |
| nb | Hardingfele | Trekkspill | Munnharpe |
| nl | Accordeon | Doedelzak | Draailier |
| pl | Akordeon | Cymbały | Lira korbowa |
| pt-BR | Sanfona | Berimbau | Rabeca |
| pt-PT | Concertina | Cavaquinho | Sanfona |
| ro | Vioară | Cobză | Drâmbă |
| ru | Балалайка | Гусли | Варган |
| sk | Fujara | Husle | Drumbľa |
| sl | Harmonika | Citre | Drumlica |
| sq | Çifteli | Lahutë | Gajde |
| sr | Harmonika | Gusle | Gajde |
| sr-ME | Gusle | Harmonika | Diple |
| sv | Nyckelharpa | Dragspel | Mungiga |
| tr | Bağlama | Kemençe | Sipsi |
| uk | Бандура | Цимбали | Дримба |

Srpski u pismu kao u aplikaciji. Tablicu je Claude napisao iz znanja, bez izvora: Sonnet agent uz prijevode provjeri pravopis, je li to ondje stvarno narodni instrument i ide li redoslijed od poznatog prema rijetkom. Prijedlog zamjene napiši Kresimiru, ne mijenjaj sam.

## Koraci

1. Nova `kompleti/build_ep24.py` na alatu `oglas_natpisi.py` (uzor `build_ep46.py`: pitanje i odgovori jedan za drugim), s vremenima iz tablice gore. `compose_ep24_promo.py` ostaje kakav jest.
2. Prijevodi, provjera, pregledne slike, jedan krug ispravaka.
3. `slozi_ep24_svi.py` po uzoru na `slozi_ep43_svi.py`, hrvatski na pregled, zatim jedna naredba za Kresimira.
4. Kad javi da je gotovo: 43 datoteke, po jedna sličica iz svake, stanje u `V-24-Karta-na-stolu.md`.

`ep24_promo.py` i scenu ne diraj.
