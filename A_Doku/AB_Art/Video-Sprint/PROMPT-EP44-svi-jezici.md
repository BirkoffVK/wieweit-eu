# Prompt: oglas EP44 (tko poznaje susjede) na svim jezicima sučelja

Radi u `C:\B_U_26\wieweit-eu`, u postojećoj mapi. Na redu je **iza EP24**. Metoda i pravila isti su kao za EP43 i EP24 (`PROMPT-EP43-svi-jezici.md`, `PROMPT-EP24-svi-jezici.md`, `.claude/skills/video-scena-reklama/aplikacija.md`). Ovdje je samo ono što je za EP44 drugačije.

## Uvjeti prije početka

1. **Hrvatski tekst: odobren** (Kresimir 22. 12. 2026.).
2. **Tablica jela po jeziku: odobrena** (Kresimir 22. 12. 2026.).
3. **Render 1080×1920 bez natpisa: gotov** (22. 12. 2026., 408 sličica), `Video-MPEG-proba/EP44-Karta_v1_0001-0408.mp4`.

## Cilj

43 videa 1080×1920: `EP44-Oglas_<kod>_1080.mp4` u `A_Doku/AB_Art/Video-MPEG-proba/E44-Oglas-44/`, prvo hrvatski na pregled.

## Što se događa u videu (17 s, 408 sličica)

Tri lika za pultom, ispred njih karta Europe bez napisa. Svaki pritisne dugme: autobus se jedva makne, auto dođe do trećine, raketa preleti cijelu kartu. Natpisi su semafor s tri reda u bojama dugmadi (`kompleti/build_ep44.py`, gotov za hr): odgovor se pokaže na pritisak, ocjena kad vozilo stane, poziv od sličice 308. Vremena i raspored se ne mijenjaju.

## Tekst

| Ključ | hr | Napomena |
|---|---|---|
| pitanje | Navedi jelo iz susjedne zemlje. | novi prijevod, jedan red |
| odgovori | Ćevapi, Gulaš, Potica | po jeziku, tablica niže |
| ocjene | Često, Rijetko, Super rijetko! | već prevedeno: `oznake` u `build_ep24.py` |
| naslov | Koliko poznaješ svoje susjede? | novi prijevod; „susjedi“ su susjedne zemlje, ne ljudi iz zgrade, ako jezik to razlikuje |
| podnaslov | 3 besplatne vožnje svaki dan | već prevedeno u `build_ep24.py` |

## Jela po jeziku (čest / rijedak / super rijedak odgovor)

**Prijevod ovisi o jeziku na koji se prevodi** (Kresimir 22. 12. 2026.): jela su iz zemalja koje graniče sa zemljom tog jezika (za otoke: najbliže zemlje preko mora), a ne prijevod hrvatskih.

| Kod | Autobus | Auto | Raketa | Odakle |
|---|---|---|---|---|
| hr | Ćevapi | Gulaš | Potica | BA, HU, SI |
| az | Dönər | Xaçapuri | Qormə səbzi | TR, GE, IR |
| bg | Дюнер | Сувлаки | Папанаши | TR, GR, RO |
| bs | Pašticada | Mućkalica | Jagnjetina u mlijeku | HR, RS, ME |
| ca | Quiche | Francesinha | Caçolet | FR, PT, FR |
| cs | Brynzové halušky | Žurek | Tafelspitz | SK, PL, AT |
| da | Currywurst | Köttbullar | Fårikål | DE, SE, NO |
| de | Wiener Schnitzel | Raclette | Smørrebrød | AT, CH, DK |
| de-CH | Pizza | Flammkuchen | Käsknöpfle | IT, FR, LI |
| el | Ντονέρ | Σόπσκα σαλάτα | Ταβέ κόσι | TR, BG, AL |
| en | Crêpes | Irish stew | Moules-frites | FR, IE, BE |
| es | Crepes | Cuscús | Francesinha | FR, MA, PT |
| es-AR | Feijoada | Chivito uruguayo | Silpancho | BR, UY, BO |
| et | Karjala pirukas | Köttbullar | Sklandrausis | FI, SE, LV |
| fi | Janssoninkiusaus | Surströmming | Fårikål | SE, SE, NO |
| fr | Pizza | Paella | Waterzooi | IT, ES, BE |
| ga | Maróg Yorkshire | Haggis | Cawl | Engleska, Škotska, Wales |
| hu | Bécsi szelet | Csevapcsicsa | Gibanica | AT, RS, SI |
| hy | Խաչապուրի | Խինկալի | Ղորմե սաբզի | GE, GE, IR |
| is | Smurbrauð | Haggis | Skerpikjöt | DK, Škotska, FO |
| it | Crêpes | Wiener Schnitzel | Potica | FR, AT, SI |
| ka | დონერი | ქუთაბი | ღაფამა | TR, AZ, AM |
| la | Crispae | Caseus liquatus | Potica | FR, CH, SI |
| lb | Currywurscht | Quiche Lorraine | Waterzooi | DE, FR, BE |
| lt | Bigosas | Žurekas | Sklandrausis | PL, PL, LV |
| lv | Cepelīni | Šakotis | Mulgi putra | LT, LT, EE |
| mk | Гирос | Муќкалица | Таве коси | GR, RS, AL |
| mt | Pizza | Kuskus | Brik | IT, TN, TN |
| nb | Köttbullar | Smørrebrød | Karelsk pirog | SE, DK, FI |
| nl | Currywurst | Stoofvlees | Waterzooi | DE, BE, BE |
| pl | Knedliki | Cepeliny | Banusz | CZ, LT, UA |
| pt-BR | Ceviche | Arepa | Chivito | PE, VE, UY |
| pt-PT | Paella | Tortilha | Salmorejo | ES |
| ro | Gulaș | Pljeskavica | Kavarma | HU, RS, BG |
| ru | Хачапури | Драники | Калакукко | GE, BY, FI |
| sk | Sviečková | Žurek | Banoš | CZ, PL, UA |
| sl | Pica | Golaž | Pašticada | IT, HU, HR |
| sq | Giros | Tavçe gravçe | Priganica | GR, MK, ME |
| sr | Gulaš | Tavče gravče | Papanaši | HU, MK, RO |
| sr-ME | Ćevapi | Soparnik | Tave kosi | BA, HR, AL |
| sv | Smørrebrød | Karelska piroger | Fårikål | DK, FI, NO |
| tr | Haçapuri | Şopska salatası | Fesencan | GE, BG, IR |
| uk | Гуляш | Журек | Плацинда | HU, PL, MD |

Srpski u pismu kao u aplikaciji. Tablicu je Claude napisao iz znanja, bez izvora. Sonnet agent uz prijevode provjeri: pravopis, potječe li jelo stvarno iz te susjedne zemlje (i da ga domaći ne smatraju svojim), ide li redoslijed od poznatog prema rijetkom i je li išta politički osjetljivo. Zato ondje gdje je osjetljivo namjerno nema jela nekih susjeda (hy, az, uk, ru, sq); to ne dopunjavati. Prijedlog zamjene napiši Kresimiru, ne mijenjaj sam.

## Koraci

1. Dopuni `TEKST` u `kompleti/build_ep44.py`. Provjera, pregledne slike, jedan krug ispravaka.
2. `slozi_ep44_svi.py` po uzoru na `slozi_ep24_svi.py`, hrvatski na pregled, zatim jedna naredba za Kresimira.
3. Kad javi da je gotovo: 43 datoteke, po jedna sličica iz svake, stanje u `V-44-Tko-poznaje-susjede.md`.

`ep44_susjedi.py` i scenu ne diraj.
