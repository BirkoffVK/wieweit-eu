# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Former Yugoslavia" (countries: BA, HR, ME, MK, RS, SI, XK). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Hrvatski.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1802_01 – Navedi nogometno natjecanje (ligu ili kup) s prostora bivše Jugoslavije.
Granice: Računaju se nacionalne lige i kupovi država bivše Jugoslavije te regionalna klupska natjecanja s prostora bivše Jugoslavije; ne računaju se klubovi, pojedine utakmice ni međunarodna natjecanja poput Lige prvaka ili Lige Europe.
Odgovori: Prva HNL; Kup Hrvatske; 2. HNL; 3. HNL; Superliga Srbije; Kup Srbije; Prva liga Srbije i Crne Gore; Premijer liga BiH; Kup BiH; PrvaLiga Slovenija; Pokal Slovenije; Prva CFL; Kup Crne Gore; Prva makedonska liga; Kup Makedonije; Superliga Kosova; Kupa e Kosovës; Prva savezna liga; Druga savezna liga; Kup maršala Tita 🚀; Balkanski kup 🚀

### K1803_01 – Navedi nešto što se može vidjeti na nogometnom stadionu na prostoru bivše Jugoslavije.
Granice: Navedi fizički dio ili predmet na terenu ili u okolini stadiona (npr. tribina, ograda, semafor); ne navodi se igrače, navijače ili događaje.
Odgovori: tribina; travnjak; gol; semafor; reflektori; ograda; zastava; mreža; svlačionica; tunel; klupa; atletska staza; kućica za tisak 🚀; kafić 🚀

### K1804_01 – Navedi napadača koji je igrao za nogometnu reprezentaciju neke zemlje bivše Jugoslavije.
Granice: Računaju se samo napadači (centarfori i krilni napadači) s barem jednim nastupom za A-reprezentaciju; ne računaju se vezni igrači i igrači koji su nastupali samo za klubove.
Odgovori: Davor Šuker; Edin Džeko; Dragan Džajić; Predrag Mijatović; Mateja Kežman; Mario Mandžukić; Vedad Ibišević; Eduardo; Ivica Olić; Stjepan Bobek; Nikica Jelavić; Andrej Kramarić; Nikola Kalinić; Ivan Klasnić; Rajko Mitić 🚀; Mirko Vučinić 🚀

### K1804_02 – Navedi vratara koji je branio za nogometnu reprezentaciju neke zemlje bivše Jugoslavije.
Granice: Računaju se samo vratari s barem jednim nastupom za A-reprezentaciju; ne računaju se drugi igrači ni treneri.
Sumnjivo: malo odgovora (8)
Odgovori: Samir Handanović; Jan Oblak; Stipe Pletikosa; Danijel Subašić; Ivan Turina; Dražen Ladić 🚀; Vladimir Beara; Ivo Grbić 🚀

### K1805_01 – Navedi trenere ili izbornike klubova ili reprezentacija koje je poznavala cijela bivša Jugoslavija
Granice: Samo stvarni glavni treneri ili izbornici (ne igrači, ne pomoćni treneri); bilo koji klub ili reprezentacija iz regije ili inozemstva
Sumnjivo: malo odgovora (7)
Odgovori: Ivica Osim; Miroslav Blažević; Vujadin Boškov; Zlatko Dalić; Srečko Katanec; Bora Milutinović 🚀; Vahid Halilhodžić 🚀

### K1805_02 – Navedi branioce ili vezne igrače koje je poznavala cijela bivša Jugoslavija
Granice: Samo igrači na poziciji braniča, bočnog braniča ili veznog igrača; ne napadači i ne golmani; bilo koji klub ili reprezentacija
Odgovori: Zvonimir Boban; Luka Modrić; Ivan Rakitić; Nemanja Vidić; Dejan Savićević; Robert Prosinečki; Dejan Stanković; Siniša Mihajlović; Darijo Srna; Dejan Lovren; Miralem Pjanić; Nemanja Matić; Mateo Kovačić; Sergej Milinković-Savić; Dušan Tadić; Marcelo Brozović; Igor Štimac; Vedran Ćorluka; Josip Šimunić; Sead Kolašinac; Mladen Krstajić; Zvjezdan Misimović 🚀; Ezgjan Alioski 🚀

### K1806_01 – Name nogometne tehnike i finte s loptom, koje igrači izvode na terenu.
Granice: Računaju se driblinzi, finte, okreti, kontrola lopte i posebni udarci s loptom (npr. makaze). Ne računaju se taktike, formacije, golovi kao takvi niti vratarske radnje.
Odgovori: Elastico; Rabona; Makaze; Panenka; Cruyffov okret; Marseille okret; Zidanov okret; Prestupanje; Škorpion; Ronaldov rez; Žongliranje; Šešir; Trivela 🚀; Drag-back 🚀

### K1901_01 – Navedi olimpijske gradove koji su bili domaćini ljetnih ili zimskih Olimpijskih igara.
Granice: Samo gradovi koji su bili domaćini Olimpijskih igara; ne države, ne pojedini sportski objekti i ne mjesta koja su samo održala natjecanje.
Sumnjivo: preklapanje 0.35
Odgovori: Atena; Pariz; London; Los Angeles; Berlin; Rim; Tokio; Moskva; Seul; Barcelona; Atlanta; Sydney; Peking; Rio de Janeiro; München; Meksiko; Montreal; Helsinki; Melbourne; Stockholm; Amsterdam; Antwerpen; Saint Louis; Sarajevo; Chamonix 🚀; Sankt Moritz; Lake Placid 🚀; Oslo; Garmisch-Partenkirchen; Innsbruck; Grenoble; Sapporo; Calgary; Albertville; Lillehammer; Nagano; Salt Lake City; Torino; Vancouver; Soči; PyeongChang; Cortina d'Ampezzo

### K1902_01 – Navedi zimskog sportaša ili sportašicu iz zemalja bivše Jugoslavije koji se natječu u zimskim sportovima na snijegu ili ledu.
Granice: Samo stvarni natjecatelji (skijanje, skijaško skakanje, biatlon, skijaško trčanje, alpsko skijanje, klizanje); ne treneri, suci ni funkcionari; samo sportaši iz zemalja regije.
Odgovori: Janica Kostelić; Tina Maze; Ivica Kostelić; Peter Prevc; Petra Majdič; Jakov Fak; Ilka Štuhec; Žan Kranjec; Domen Prevc; Robert Kranjec; Teja Gregorin; Bojan Križaj; Vesna Fabjan 🚀; Klemen Bauer 🚀; Mateja Svet; Anže Lanišek; Primož Peterka

### K1903_01 – Name sportske marke odjeće, obuće ili opreme koje su poznate i kupuju se u cijeloj regiji bivše Jugoslavije.
Granice: Samo nazivi marki sportske odjeće, obuće ili opreme; ne trgovine, trgovački lanci ni sportski klubovi.
Odgovori: Adidas; Nike; Puma; Reebok; Kappa; Fila; Converse; Umbro; Lotto; Hummel; Diadora; Asics; New Balance; Under Armour; Champion; Jordan; Mizuno; Joma; Macron; Erima 🚀; Kelme 🚀

### K1904_01 – Name predmet koji se koristi na bazenu ili plaži za plivanje ili sunčanje
Granice: Oprema, pomagala i zaštita za bazen ili plažu; ne odjeća, ne hrana, ne sportski objekti
Odgovori: plivačke naočale; plivačka kapa; čepići za uši 🚀; daska za plivanje; rukavići za plivanje; ležaljka; suncobran; krema za sunčanje; ručnik; peraje; kolut za plivanje; madrac na napuhavanje 🚀; lopta; sunčane naočale

### K1905_01 – Navedi košarkaša koji je poznat u svim zemljama bivše Jugoslavije.
Granice: Bilo koji košarkaš, bilo koje lige ili nacionalnosti, koji je poznat u cijeloj regiji; ne klubovi, ne treneri.
Odgovori: Dražen Petrović; Vlade Divac; Toni Kukoč; Peja Stojaković; Nikola Jokić; Luka Dončić; Dino Rađa; Dejan Bodiroga; Aleksandar Đorđević; Predrag Danilović; Žarko Paspalj; Krešimir Ćosić; Goran Dragić; Miloš Teodosić; Bogdan Bogdanović; Nikola Vučević; Radivoj Korać; Dražen Dalipagić; Mirza Delibašić; Stojan Vranković; Radoslav Nesterović; Beno Udrih; Ivica Zubac; Mario Hezonja; Dario Šarić; Vasilije Micić; Nemanja Bjelica; Zoran Planinić; Ante Tomić; Nikola Mirotić; Dalibor Bagarić; Nenad Krstić; Zoran Slavnić; Mirza Teletović 🚀; Ratko Varda 🚀

### K2001_01 – Navedi divlju ribu koja živi u rijekama, jezerima ili Jadranu na području bivše Jugoslavije.
Granice: Samo ribe koje žive divlje u slatkim vodama ili moru; akvarijske, uzgojene i kućne ribe ne vrijede.
Odgovori: Šaran; Smuđ; Štuka; Pastrva; Orada; Brancin; Sardina; Inćun; Skuša; Tuna; Som; Jegulja; Klen; Mrena; Linjak; Bodorka 🚀; Uklija 🚀

### K2001_02 – Navedi malog divljeg sisavca koji se vidi u vrtovima i parkovima na području bivše Jugoslavije.
Granice: Samo mali divlji sisavci; ptice, kukci i kućni ljubimci ne vrijede.
Sumnjivo: malo odgovora (9)
Odgovori: Jež; Vjeverica; Miš; Krtica; Štakor; Kuna bjelica; Lasica; Rovka 🚀; Voluharica 🚀

### K2003_01 – Navedi vodenu pticu koja živi na jezerima ili rijekama bivše Jugoslavije.
Granice: Ptice koje žive na slatkoj vodi (patke, labudi, guske, čaplje, gnjurci i slični); morske ptice i ptice iz zoološkoga vrta ne računaju se.
Odgovori: Labud; Divlja patka; Siva čaplja; Crna liska; Veliki vranac; Divlja guska; Velika bijela čaplja; Veliki gnjurac; Pelikan 🚀; Zelenonoga tukalica; Čaplja danguba; Gak 🚀; Riječna čigra; Crvenoglava patka; Mali gnjurac

### K2003_02 – Navedi šarenu divlju pticu koja živi na prostoru bivše Jugoslavije.
Granice: Divlje ptice poznate po jarkim bojama u prirodi; ptice iz zoološkoga vrta i kućni ljubimci (kanarinci, papige) ne računaju se.
Sumnjivo: preklapanje 0.33
Odgovori: Vodomar; Zlatovrana; Modra sjenica; Štiglic; Velika sjenica; Fazan; Svračak 🚀; Pčelarica 🚀; Zelena žuna; Crvendać; Zeba; Žuta strnadica

### K2004_01 – Navedi divlju mačku koju možete vidjeti u zoološkom vrtu.
Granice: Bilo koja divlja vrsta mačke (velika ili mala) koja se drži u zoološkom vrtu; ne domaće mačke i ne hibridi (npr. ligar, tigon).
Sumnjivo: preklapanje 0.36
Odgovori: lav; tigar; leopard; gepard; puma; jaguar; ris; snježni leopard; divlja mačka; oblačni leopard; ocelot; serval; karakal 🚀; manul 🚀

### K2005_01 – Navedi kornjaša (bubu) koji živi u prirodi ili u vrtu.
Granice: Svaka vrsta kornjaša (tvrdokrilca), uobičajena ili rijetka; ne ubrajaju se ličinke ni drugi kukci.
Sumnjivo: malo odgovora (6)
Odgovori: Sedmotočkasta bubamara; Zlatica 🚀; Jelenak; Majski kukuljac; Strižibuba; Brašnar 🚀

### K2006_01 – Name pasminu konja ili ponija.
Granice: Bilo koja pasmina konja ili ponija, npr. domaća ili međunarodna; ne ubrajaju se križanci, opći pojmovi kao „konj“ ili „poni“ te pasmine goveda ili drugih životinja.
Odgovori: Lipicanac; Arapski konj; Shetlandski poni; Engleski punokrvnjak; Frizijski konj; Andaluzijski konj; Welsh poni; Posavac; Hrvatski hladnokrvni konj; Bosanski brdski konj; Slovenski hladnokrvni konj; Haflinger; Quarter horse; Appaloosa; Hanoverska pasmina; Camargue; Mustang; Akhal-Teke 🚀; Islandski konj 🚀

### K2102_01 – Navedi korov ili divlju biljku koja sama od sebe raste na njivama, uz ceste ili u vrtovima.
Granice: Samo nezasađene biljke koje rastu same od sebe; ne drveće, grmlje ni kultivirano povrće ili cvijeće.
Odgovori: Kopriva; Maslačak; Divlji mak; Čičak; Ambrozija; Štir; Pirika; Loboda; Poljska gorušica; Kukolj; Mišjak 🚀; Pastirska torbica 🚀; Ptičji dvornik