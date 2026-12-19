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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31801_01 – Navedi nogometne klubove izvan domovine u kojima su igrali poznati igrači iz bivše Jugoslavije.
Granice: Računaju se klubovi u drugoj zemlji od igračeve domovine (npr. hrvatski igrač u Španjolskoj ili srpski igrač u Italiji). Reprezentacije i domaći klubovi se ne računaju.
Odgovori: Real Madrid; AC Milan; Juventus; FC Barcelona; Inter Milano; Bayern München; Arsenal; Olympique Marseille; Sevilla FC; SS Lazio; Chelsea; Schalke 04 🚀; Sampdoria 🚀

### D31901_01 – Navedi olimpijske medaljaše iz zemalja bivše Jugoslavije, bez obzira na sport i razdoblje.
Granice: Računa se svaki sportaš koji je s olimpijskom medaljom (zlato, srebro ili bronca) nastupao za Jugoslaviju ili jednu od njezinih nasljednica (BA, HR, ME, MK, RS, SI, XK); dovoljna je jedna medalja, a članovi osvojenih ekipa se također računaju.
Sumnjivo: malo odgovora (8)
Odgovori: Janica Kostelić; Dražen Petrović; Vlade Divac; Blanka Vlašić; Sandra Perković; Tina Maze 🚀; Iztok Čop; Luka Špik 🚀

### D31904_01 – Navedi vrstu mjesta na kojem ljudi plivaju ili se kupaju
Granice: Samo vrste mjesta (npr. more, jezero), ne imena pojedinih kupališta, bazena ili plaža; ne predmeti i ne aktivnosti.
Odgovori: more; jezero; bazen; plaža; rijeka; kupalište; ribnjak; zaljev; laguna; akumulacija; potok; šljunčara 🚀; kamenolom 🚀

### D32101_01 – Navedi drvo ili grm koji je u proljeće poznat po svom cvjetanju.
Granice: Ubrajaju se drveće i grmlje čiji je proljetni cvijet upadljiv i poznat; ne ubrajaju se cvjetnice (zeljasto bilje) i cvjetanje koje nije u proljeće.
Sumnjivo: preklapanje 0.47
Odgovori: Trešnja; Jabuka; Breskva; Kruška; Šljiva; Badem; Magnolija; Forsizija; Jorgovan; Marelica; Višnja; Glog; Lijeska; Bagrem; Vrba; Dren 🚀; Crni trn 🚀

### D32103_01 – Navedi otrovnu gljivu koju ljudi u šumi često zamijene s jestivom.
Granice: Odgovor mora biti gljiva koja raste divlje u šumama država regije i koja je otrovna za čovjeka; jestive gljive i gljive koje su otrovne samo za životinje ne računaju se.
Sumnjivo: malo odgovora (7)
Odgovori: Zelena pupavka; Bijela pupavka; Lažna smrčka 🚀; Crvena muhara; Pantersna muhara; Sumporna trudnjača; Lažna lisičarka 🚀

### D32306_01 – Navedi kućni uređaj ili tehnologiju koja je od 1945. promijenila svakodnevni život u domovima u bivšoj Jugoslaviji.
Granice: Dozvoljeni su uređaji i tehnologije koji su se nakon 1945. raširili u domaćinstvima bivše Jugoslavije; ne računaju se igračke, namještaj, hrana, automobili i strojevi za tvornice.
Sumnjivo: preklapanje 0.43
Odgovori: Hladnjak; Perilica rublja; Televizor; Mobitel; Usisavač; Mikrovalna pećnica; Fen; Ručni mikser; Električni tostер; Video-rekorder; Računalo; Tranzistorski radio; Kasetofon 🚀; Električni brijač 🚀

### D32401_01 – Navedi pisca znanstvene fantastike ili fantasy književnosti čija se djela čitaju u bivšoj Jugoslaviji.
Granice: Svaki pisac romana ili kratkih priča znanstvene fantastike ili fantasyja, bez obzira na zemlju i jezik, čija su djela objavljena ili prevedena u bivšoj Jugoslaviji; ne računaju se filmski redatelji ni autori samo stripova.
Odgovori: Stanisław Lem; Isaac Asimov; J. R. R. Tolkien; H. G. Wells; Jules Verne; Arthur C. Clarke; Ray Bradbury; Frank Herbert; George R. R. Martin; Terry Pratchett; Andrzej Sapkowski; Ursula K. Le Guin; Philip K. Dick; Robert A. Heinlein; Arkadij i Boris Strugacki; Douglas Adams 🚀; Michael Ende; C. S. Lewis; Mary Shelley; George Orwell; Aldous Huxley; Zoran Živković 🚀

### D32402_01 – Navedi geste rukama i tijelom koje se u svakodnevnoj komunikaciji koriste na području bivše Jugoslavije.
Granice: Traže se geste rukama, prstima ili tijelom s jasnim značenjem; ne računaju se izrazi lica, riječi, zvukovi ni geste koje su iste u cijelom svijetu (npr. kimanje glavom).
Odgovori: Palac gore; Palac dolje; Vrtjenje prsta uz sljepoočnicu; Kucanje prstom po čelu; Prst preko usana; Trljanje palca o kažiprst; Pokazivanje na zapešće; Mahanje dlanom; Slijeganje ramenima; Figa (palac između kažiprsta i srednjeg prsta); Povlačenje donjeg kapka prstom 🚀; Podignut lakat sa stisnutom šakom 🚀; Dlan spušten i pomicanje prema dolje; Prelazak dlanom preko vrata

### D32405_01 – Navedi strani jezik koji su učenici u školama bivše Jugoslavije učili kao drugi jezik.
Granice: Računaju se jezici koje su učenici u osnovnoj ili srednjoj školi na području bivše Jugoslavije učili kao strani jezik; ne računaju se materinski jezici, jezici koje su učili kod kuće ili jezici koje su učili samo na tečajevima izvan škole.
Sumnjivo: malo odgovora (7)
Odgovori: engleski; njemački; ruski; francuski; talijanski; španjolski 🚀; latinski 🚀

### D30201_01 – Navedi državu regije koja ima izlaz na Jadransko more.
Granice: Traži se država regije (BA, HR, ME, MK, RS, SI, XK) s morskom obalom na Jadranu; države izvan regije (npr. Albanija, Italija) i zemlje bez mora ne vrijede.
Sumnjivo: kratak popis (4) – dugi rep ga dopunjuje
Odgovori: Hrvatska; Crna Gora; Slovenija 🚀; Bosna i Hercegovina 🚀

### D30202_01 – Navedi jezero koje leži na granici između dviju država, a jedna od njih pripada prostoru bivše Jugoslavije.
Granice: Vrijedi samo jezero koje se stvarno nalazi na granici dviju država i čiji je jedan dio u nekoj državi s prostora bivše Jugoslavije; jezera unutar jedne države ne vrijede.
Sumnjivo: kratak popis (4), preklapanje 0.75 sa 04.01.70 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Ohridsko jezero; Skadarsko jezero 🚀; Prespansko jezero; Dojransko jezero 🚀

### D30401_01 – Navedi slano jezero u bivšoj Jugoslaviji.
Granice: Vrijedi svako imenovano jezero sa slanom ili mineraliziranom vodom, prirodno ili nastalo rudarenjem soli; ne računaju se termalni izvori bez jezera i morske uvale.
Sumnjivo: kratak popis (3) – dugi rep ga dopunjuje
Odgovori: Slano Kopovo; Rusanda 🚀; Tuzlanska slana jezera 🚀

### D31204_01 – Navedi odjevnu marku ili proizvođača odjeće nastalog ili poznatog u bivšoj Jugoslaviji.
Granice: Ubrajaju se tvrtke i robne marke odjeće iz bivše Jugoslavije (bez obuće i tekstila za kuću); svjetske marke koje su samo prodavane u regiji se ne računaju.
Sumnjivo: kratak popis (4) – dugi rep ga dopunjuje
Odgovori: Varteks; Kamensko 🚀; Jumko 🚀; Mura

### D31303_01 – Navedi TV voditelje ili voditeljice koji su bili poznati na području cijele bivše Jugoslavije.
Granice: Računaju se osobe koje su vodile emisije, vijesti ili kvizove na televiziji i bile poznate u više zemalja regije. Ne računaju se glumci koji su samo gostovali i lokalni voditelji poznati samo u jednoj zemlji.
Sumnjivo: kratak popis (3) – dugi rep ga dopunjuje
Odgovori: Nikola Kojo; Oto Pestner 🚀; Lado Leskovar 🚀

### D32106_01 – Navedi bobicu koja raste divlje u šumama, na livadama ili u planinama.
Granice: Samo bobice koje rastu divlje u prirodi; ne ubrajaju se bobice iz vrta, plantaže ili trgovine.
Sumnjivo: kratak popis (9), preklapanje 0.56 sa K0803_02 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Borovnica; Malina; Kupina; Jagoda; Šipak; Brusnica; Crni trn 🚀; Drijen 🚀; Gloginja