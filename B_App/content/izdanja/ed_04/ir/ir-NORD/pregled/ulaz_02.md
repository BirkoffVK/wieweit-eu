# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Nordics and Baltics" (countries: DK, EE, FI, FO, IS, LT, LV, NO, SE). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Svenska.

Pregledaj svako pitanje i odluči. Izbaci pitanje ako:
- nije u opsegu igre (KO: vezano uz jednu zemlju ili jezik; IR: samo jedna zemlja regije ili vezano uz jezik; nac: ne pripada toj zemlji ili bi
  Nijemac / Francuz / Amerikanac dao iste odgovore);
- je mali zatvoreni skup (manje od ~15 mogućih odgovora) a nije dobra kratka lista;
- je isto pitanje kao postojeće ili kao drugo u paketu (redak „Sumnjivo“) – dvojbeno se izbacuje, rezerva to pokriva;
- granice nisu jasne ili je pitanje stručno / zbunjujuće.

Za zadržana pitanja:
- **odgovori_van**: netočni odgovori, izmišljeni nazivi, odgovori izvan pitanja ili izvan opsega, duplikati pod drugim imenom.
  Ne izbacuj pojmove samo zato što su iz drugog dijela svijeta (odgovori vrijede za Europu i obje Amerike) – mjerilo je pogled igrača.
- **rakete**: točno 2 odgovora (točni, poznati, ali neočekivani ili duhoviti) – samo ako trenutne (🚀) nisu dobre.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0304_01 – Nämn något man gör eller hittar i en flygplatsterminal i Norden eller Baltikum.
Granice: Steg på resan eller platser och saker inne i terminalen. Inte flygplatsnamn, flygbolag eller städer.
Odgovori: Incheckning; Säkerhetskontroll; Gate; Boardingkort; Passkontroll; Bagageband; Tullfri butik; Avgångstavla; Toalett; Restaurang; Tull; Ankomsthall; Bankomat; Självincheckningsautomat; Hittegods 🚀; Lounge; Bagagevagn; Rulltrappa; Hiss; Taxihållplats; Biluthyrning; Skötrum 🚀; Flygbuss; Bagageförvaring; Apotek

### K0304_02 – Nämn ett flygplansmärke eller en flygplansmodell som används för passagerartrafik över Norden eller Baltikum.
Granice: Civila passagerarflygplan och deras tillverkare. Inte militära flygplan, flygbolag eller historiska veteranflygplan.
Odgovori: Boeing 737; Airbus A320; Boeing 787; Airbus A321; Boeing 777; Airbus A350; Airbus A330 🚀; Airbus A319; Airbus A220; Boeing 757; Boeing 767; Boeing 747; Embraer E190; ATR 72; De Havilland Dash 8; McDonnell Douglas MD-80; Saab 340 🚀

### K0305_01 – Name något man brukar göra medan man åker buss, spårvagn eller tunnelbana.
Granice: Vardagliga aktiviteter som resenärer gör under själva resan; inte biljetter, bolag, hållplatser eller regler.
Odgovori: Läsa; Titta i mobilen; Lyssna på musik; Sova; Titta ut genom fönstret; Prata i telefon; Sms:a; Spela spel i mobilen; Ta en selfie; Ge plats åt äldre; Hålla i stången; Äta; Dricka kaffe; Plugga; Jobba på laptop; Lösa korsord; Lyssna på podcast; Titta på folk; Läsa gratistidning; Kolla linjekartan; Sticka 🚀; Meditera 🚀

### K0306_01 – Nämn en del av ett fartyg.
Granice: Valfri del av ett fartyg, inuti eller utanför. Inte hela båttyper, fartygsnamn eller utrustning som inte sitter på fartyget.
Odgovori: Roder; Propeller; Köl; Bog; Akter; Däck; Mast; Ankare; Ankarkedja; Relingen; Skrov; Skorsten; Kajuta; Bryggan; Lucka; Segel; Vinsch; Pollare; Lastrum; Roderkult; Bilgen 🚀; Galjonsbild 🚀

### K0401_02 – Nämn en konstgjord sjö eller reservoar i regionen som skapats genom en damm.
Granice: Endast sjöar som bildats genom en damm (reservoarer, uppdämda sjöar); naturliga sjöar räknas inte.
Odgovori: Kaunas-reservoaren 🚀; Tange Sø 🚀; Narva-reservoaren; Lokka-reservoaren; Porttipahta; Blåsjø; Hálslón; Rigas reservoar; Pļaviņas-reservoaren; Kruonis-reservoaren; Suorva-reservoaren

### K0402_02 – Name kanjoner, klyftor och grottor i Norden och Baltikum som besöks av turister.
Granice: Namngivna naturliga klyftor, kanjoner och grottor; konstgjorda tunnlar och gruvor räknas inte.
Odgovori: Ásbyrgi; Fjaðrárgljúfur; Stuðlagil; Gudbrandsjuvet; Raufarhólshellir; Þríhnúkagígur 🚀; Gūtmaņa ala 🚀; Piusa koopad; Vatnshellir; Víðgelmir; Surtshellir; Velna ala; Oulangan kanjoni; Kolugljúfur; Lofthellir; Gauja-dalen

### K0403_02 – Name en halvö, udde eller kap i Norden eller Baltikum.
Granice: Endast namngivna halvöar, uddar och kap; öar och hela länder räknas inte.
Odgovori: Nordkapp; Jylland; Skagen 🚀; Reykjanes; Hanko; Snæfellsnes; Kolkasrags 🚀; Varangerhalvøya; Nordkinn; Lista; Stadlandet; Sõrve; Falsterbonäset; Bjärehalvön; Porkkala; Noarootsi; Tahkuna

### K0404_01 – Nämn en stor skog eller ett större skogsområde i Norden eller Baltikum.
Granice: Namngivna skogar, skogsområden eller skogsregioner i de nio länderna. Enskilda träd, parker och nationalparker räknas inte.
Sumnjivo: malo odgovora (9)
Odgovori: Tiveden; Finnskogen 🚀; Nordmarka; Østmarka; Gribskov; Rold Skov; Dainava; Rudninkai 🚀; Alutaguse

### K0404_02 – Nämn en namngiven dal eller dalgång i Norden eller Baltikum.
Granice: Namngivna dalar och dalgångar i de nio länderna. Hela landskap, bergskedjor och sjöområden räknas inte.
Odgovori: Gudbrandsdalen; Østerdalen; Hallingdal; Setesdal; Valdres; Romsdal; Ådalen; Klarälvdalen; Þórsmörk 🚀; Gauja 🚀

### K0405_02 – Name ett naturreservat, en naturpark eller ett biosfärområde i regionen.
Granice: Namngivna skyddade områden som inte är nationalparker; inga nationalparker; inga allmänna begrepp utan namn.
Sumnjivo: malo odgovora (7)
Odgovori: Blekinge skärgård 🚀; Vänerns skärgård och Kinnekulle; Kvarken; Åland skärgård; Hornborgasjön; Ottenby; Žuvintas 🚀

### K0406_02 – Name en känd bro över en flod eller älv i Norden eller Baltikum.
Granice: Bron ska gå över en flod eller älv, inte över hav, havsvik, sund eller kanal; bron kan ligga var som helst i regionen.
Sumnjivo: malo odgovora (5)
Odgovori: Älvsborgsbron 🚀; Gamla Bybro 🚀; Akmens tilts; Vanšu tilts; Vytautas Bridge

### K0502_01 – Name en stad i Europa utanför Norden och Baltikum dit folk från regionen gärna reser på en weekend- eller storstadsresa.
Granice: Endast städer, inga länder. Städer i Norden och Baltikum räknas inte. Städer utanför Europa räknas inte.
Odgovori: Berlin; London; Paris; Amsterdam; Prag; Barcelona; Rom; Wien; Budapest; Venedig; Florens; Lissabon; Madrid; Dublin; Edinburgh; Hamburg; Bryssel; Krakow; Warszawa; Athen; Milano; München; Köln; Brygge; Salzburg; Porto; Dubrovnik; Palma; Neapel; Sevilla; Valencia; Málaga; Strasbourg; Lyon; Bratislava 🚀; Gdańsk 🚀; Ljubljana

### K0601_01 – Nämn ett handverktyg som man använder i trädgården eller på åkern utan motor.
Granice: Handdrivna verktyg för trädgård, odling eller slåtter. Inga motordrivna maskiner (t.ex. gräsklippare, motorsåg, jordfräs).
Odgovori: Spade; Kratta; Hacka; Vattenkanna; Sekatör; Grensåg; Kvast; Grepgaffel; Planteringsspade; Ogräsjärn; Häcksax; Skära; Lie 🚀; Plantdibbel 🚀; Handspruta

### K0602_02 – Nämn en maskin eller ett fordon som används på en gård.
Granice: Traktorer, redskap och maskiner för jordbruk och djurhållning, t.ex. traktor eller skördetröska; inga handverktyg.
Odgovori: Traktor; Skördetröska; Plog; Harv; Gödselspridare; Slåttermaskin; Balpress; Såmaskin; Spruta; Frontlastare; Foderblandare 🚀; Mjölkningsrobot 🚀

### K0603_01 – Nämn ett isolerings- eller tätningsmaterial som används i hus i Norden eller Baltikum.
Granice: Material i byggnader som håller ute kyla, värme, ljud eller fukt; inte hela konstruktioner, verktyg eller varumärken.
Odgovori: Mineralull; Cellplast; Plastfolie; Cellulosaisolering 🚀; Extruderad cellplast; Polyuretanskum; Lecakulor; Bitumen; Korkisolering; Träfiberskiva; Hampaisolering; Fårull 🚀; EPDM-duk; Akustikskiva; Halmballar; Cellglas; Perlit; Vermikulit

### K0603_02 – Nämn ett lim, spackel eller fogmassa som används vid bygge och renovering i Norden eller Baltikum.
Granice: Produkt eller ämne som används för att limma, fylla igen springor eller täta i bygg och renovering; inte verktyg eller färg.
Odgovori: Spackel; Silikon; Fogmassa; Murbruk; Cement; Vitlim; Byggfix; Montageskum 🚀; Kakellim; Fönsterkitt; Akrylfog; Gips; Kompriband; Epoxilim; PU-lim; Tjära 🚀; Lerbruk

### K0604_01 – Name en del av en dörr eller ett fönster, t.ex. ett beslag eller en karm.
Granice: Delar som sitter på eller i dörrar och fönster, t.ex. beslag, handtag och lås. Inte hela dörrar eller fönster och inte sådant som bara står bredvid dem.
Odgovori: gångjärn; handtag; lås; tröskel; fönsterbräda; dörrknopp; låscylinder; dörrstängare; dörrkedja; fönsterhandtag; karm; slutbleck; spärr; spion 🚀; brevinkast 🚀

### K0605_01 – Nämn ett stort konstbygge eller en anläggning för väg- eller järnvägstrafik, till exempel en bro, tunnel eller damm.
Granice: Enskilda hus, fordon och maskiner räknas inte. Bara större anläggningar som ingår i vägnät eller transportsystem.
Odgovori: Bro; Tunnel; Väg; Damm; Motorväg; Kanal; Viadukt; Hängbro; Rondell; Sluss; Järnvägsbro; Pontonbro 🚀; Isväg 🚀

### K0605_02 – Nämn en typ av byggnad efter användning eller form, till exempel hus, kyrka eller fabrik.
Granice: Byggnadstyp som beskriver vad huset används till eller hur det ser ut. Inte ett enskilt namngivet hus och inte ett byggnadsmaterial.
Odgovori: Kyrka; Hus; Fabrik; Skola; Sjukhus; Slott; Kontorshus; Bibliotek; Hotell; Garage; Stuga; Bastu 🚀; Ladugård; Lagerhall; Fyr; Moské; Stavkyrka 🚀

### K0606_01 – Name en färg som man ofta målar väggar med i bostäder.
Granice: Vanliga färgnamn eller nyanser för väggfärg i hem. Inga märkesnamn, inga glans- eller typbeteckningar (matt, blank) och inga färger som bara gäller konst eller bilar.
Odgovori: Vit; Grå; Beige; Gul; Blå; Grön; Ljusgrön 🚀; Krämvit; Kalkvit; Ockra; Terrakotta; Rosa; Lila; Svart; Salvia 🚀