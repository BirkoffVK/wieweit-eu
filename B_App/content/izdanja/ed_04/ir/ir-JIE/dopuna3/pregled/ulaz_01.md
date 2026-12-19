# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Southeast Europe" (countries: AL, BG, GR, MD, RO). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Română.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30102_01 – Numește un oraș din Europa sau Asia cu peste un milion de locuitori.
Granice: Se acceptă doar orașul propriu-zis cu peste un milion de locuitori, nu doar aglomerarea urbană din jur; orașele mai mici de un milion nu contează.
Sumnjivo: preklapanje 0.40
Odgovori: Londra; Paris; Moscova; Istanbul; Berlin; Madrid; Roma; Bucureşti; Sofia; Barcelona; Milano; Viena; Budapesta; Varşovia; Praga; Hamburg; München; Köln; Kiev; Harkov; Minsk; Kazan; Samara; Ekaterinburg; Novosibirsk; Ufa 🚀; Ulan Bator 🚀; Tokyo; Osaka; Yokohama; Beijing; Shanghai; Guangzhou; Shenzhen; Chongqing; Tianjin; Wuhan; Chengdu; Xi'an; Hangzhou; Nanjing; Harbin; Seul; Busan; Delhi; Mumbai; Kolkata; Chennai; Bangalore; Hyderabad; Karachi; Lahore; Dhaka; Bangkok; Jakarta; Manila; Hanoi; Ho Chi Minh; Singapore; Kuala Lumpur; Taipei; Hong Kong; Teheran; Bagdad; Riad; Dubai; Abu Dhabi; Tașkent; Baku; Tbilisi; Erevan; Almatî; Bişkek; Kabul; Damasc; Amman; Phnom Penh; Yangon

### D30103_01 – Numește o localitate din regiune al cărei nume conține cuvântul pentru „alb” sau „negru”.
Granice: Contează localitățile din AL, BG, GR, MD și RO al căror nume conține cuvântul din limba locală pentru alb sau negru (ex. Alba Iulia, Byala, Negru Vodă). Nu contează orașele din afara regiunii, precum Belgrad sau Blackpool.
Odgovori: Alba Iulia; Lefkada; Belogradchik 🚀; Byala; Byala Slatina; Byala Cherkva; Chernomorets; Aspropyrgos; Aspra Spitia; Negru Vodă 🚀; Negrești; Albești

### D30106_01 – Numește o capitală a unei foste republici sovietice.
Granice: Capitala oficială a uneia dintre cele 15 foste republici sovietice (inclusiv Rusia); alte orașe mari nu contează.
Odgovori: Moscova; Kiev; Minsk; Chișinău; Tbilisi; Riga; Tallinn; Vilnius; Baku; Erevan; Taşkent; Astana; Biskek; Duşanbe 🚀; Așgabat 🚀

### D30201_01 – Numește o țară prin care treceau rutele istorice ale Drumului Mătăsii între China și Europa.
Granice: Se acceptă țările pe al căror teritoriu au trecut efectiv rute comerciale ale Drumului Mătăsii; nu contează orașele, regiunile sau țările care au avut doar comerț ocazional cu China.
Odgovori: China; Iran; Afganistan; Uzbekistan; Turcia; Kazahstan; Turkmenistan; Kârgâzstan; Tadjikistan; Siria; Irak; Pakistan; India; Georgia 🚀; Armenia; Azerbaidjan; Mongolia 🚀

### D30204_01 – Numește o mare, un golf sau o strâmtoare din Europa sau Asia.
Granice: Corect este orice mare, golf, baie sau strâmtoare cu nume din Europa sau Asia, inclusiv Marea Mediterană; râuri, lacuri, insule și orașe nu contează.
Odgovori: Marea Neagră; Marea Egee; Marea Adriatică; Marea Mediterană; Bosfor; Dardanele; Marea Ionică; Marea Marmara; Marea Caspică; Marea Baltică; Marea Roșie; Golful Persic; Golful Corint; Strâmtoarea Gibraltar; Marea Nordului; Golful Bengal; Golful Oman; Golful Biscaya; Golful Finlandei; Golful Saronic; Golful Vlorë; Golful Taranto; Strâmtoarea Kerci; Strâmtoarea Messina; Strâmtoarea Ormuz; Strâmtoarea Malacca; Strâmtoarea Dover; Strâmtoarea Bering; Marea Azov 🚀; Strâmtoarea Bonifacio 🚀; Marea Tireniană; Marea Ligurică; Marea Creței; Marea Barents; Marea Japoniei; Marea Arabă; Marea Ochotsk; Golful Botnic; Golful Burgas; Strâmtoarea Otranto; Marea Kara

### D30205_01 – Numește un vârf din Alpi.
Granice: Doar vârfuri individuale cu nume din Alpi, din orice țară; nu lanțuri montane, masive, pasuri sau munți din alte regiuni.
Odgovori: Mont Blanc; Matterhorn; Eiger; Jungfrau; Zugspitze; Grossglockner; Triglav; Monte Rosa; Ortler; Dachstein; Piz Bernina; Großvenediger; Finsteraarhorn; Gran Paradiso 🚀; Dufourspitze 🚀

### D30206_01 – Numește o țară din Orientul Mijlociu.
Granice: Se acceptă țările care sunt de obicei considerate parte din Orientul Mijlociu (Asia de Vest, Peninsula Arabică, Levantul, Iran, Irak, Turcia); nu se acceptă Egiptul, țările din Maghreb, Caucazul sau Asia Centrală.
Odgovori: Arabia Saudită; Iran; Irak; Siria; Liban; Iordania; Israel; Palestina; Turcia; Emiratele Arabe Unite; Qatar; Kuweit; Yemen; Bahrein 🚀; Oman 🚀

### D30301_01 – Numește semne rutiere sau marcaje de pe drum pe care le vezi în toată regiunea
Granice: Corect este orice semn rutier sau marcaj de pe drum, numit după sensul lui sau denumirea uzuală; semafoarele, vehiculele și tipurile de drumuri nu contează.
Odgovori: Stop; Trecere de pietoni; Limită de viteză; Cedează trecerea; Sens interzis; Drum cu prioritate; Linie continuă; Linie discontinuă; Depășire interzisă; Sens giratoriu; Curbă periculoasă; Pantă periculoasă; Trecere la nivel cu calea ferată; Lucrări pe drum; Parcare; Staționare interzisă; Drum fără ieșire; Sens unic; Direcție obligatorie; Animale sălbatice; Carosabil alunecos; Denivelare; Drum îngust; Interzis accesul vehiculelor cu tonaj mare; Interzis accesul bicicletelor 🚀; Interzis accesul motocicletelor 🚀; Stație de autobuz; Zonă pietonală; Săgeți de direcție pe carosabil; Bandă rezervată; Copii în trafic

### D30303_01 – Numește o piesă sau un accesoriu al unei mașini, din interior sau din exterior.
Granice: Orice componentă sau accesoriu al unei mașini, din interior sau din exterior, cu nume general (fără marcă, model sau denumire de firmă); nu contează detaliile tehnice foarte specifice.
Odgovori: volan; roată; anvelopă; frână; disc de frână; far; oglindă; ștergător; motor; portbagaj; scaun; centură de siguranță; claxon; cutie de viteze; ambreiaj; eșapament; radiator; baterie; alternator; amortizor; parbriz; geam; capotă; ușă; bară de protecție; pedală; bujie; chiulasă; tetieră; scrumieră 🚀; brichetă 🚀; airbag; tablou de bord; caroserie; roată de rezervă; cric; jantă; semnalizator

### D30305_01 – Numește un obiect pe care pasagerii îl duc cu ei în autobuz sau tramvai în această regiune.
Granice: Obiecte pe care călătorii le poartă sau le duc cu ei în vehicul (bagaje, cumpărături, echipament); nu sunt activități, animale sau vehicule.
Odgovori: Rucsac; Geantă; Ziar; Valiză; Sac de cumpărături; Cărucior; Ghiozdan; Cască; Umbrelă; Sticlă de apă 🚀; Laptop; Coș de piață; Buchet de flori; Colet; Chitară 🚀

### D30306_01 – Numește o parte a unei nave, din interior sau din exterior.
Granice: Orice parte a unui vas sau a unei bărci, din interior sau din exterior, este corectă; nu se acceptă tipuri de nave, persoane sau echipamente care nu sunt parte a corpului sau a dotării fixe.
Odgovori: Prova; Pupa; Punte; Cârmă; Elice; Catarg; Ancoră; Carenă; Coș; Motor; Cabină; Bucătărie; Salon; Scară; Bordaj; Babord; Tribord; Cală; Hublou; Balustradă; Pasarelă; Velă; Ventilator; Lanț; Chilă; Timonă; Cabestan; Bită; Rezervor; Coastă; Vergă; Bompres 🚀; Dunetă 🚀

### D30403_01 – Numește o insulă pe care turiștii din Europa de Sud-Est o cunosc ca destinație de vacanță
Granice: Orice insulă din Marea Mediterană, Marea Neagră, Marea Adriatică sau din Oceanul Atlantic unde turiștii din regiune merg în vacanță; nu contează dacă se ajunge pe pod sau nu; peninsulele nu contează.
Sumnjivo: preklapanje 0.43
Odgovori: Creta; Mallorca; Corfu; Santorini; Rodos; Mykonos; Cipru; Malta; Sicilia; Sardinia; Ibiza; Zakynthos; Kos; Hvar; Brač; Krk; Lefkada; Kefalonia; Paros; Naxos; Corsica; Capri; Gozo 🚀; Lanzarote; Tenerife; Madeira; Menorca; Formentera; Skiathos; Ischia; Burano 🚀; Milos; Ithaka; Samos; Korčula; Lesbos; Chios; Aegina; Thassos; Pag; Vis; Mljet; Lošinj; Cres; Rab; Elba; Paxos

### D30405_01 – Numește o pasăre de pradă care trăiește în munții din regiune.
Granice: Se acceptă păsările care vânează alte animale (ziua sau noaptea) și au populații în munții din regiune; nu se acceptă mamiferele și nici păsările care nu sunt de pradă.
Sumnjivo: malo odgovora (5)
Odgovori: Vultur auriu 🚀; Șoimul pelerin; Bufnița mare; Vultur negru; Gipetul 🚀

### D30503_01 – Numește un munte sau un lanț montan din regiune, unde se fac drumeții.
Granice: Se acceptă munți și lanțuri montane din Albania, Bulgaria, Grecia, Moldova sau România; nu se acceptă dealuri, văi, orașe sau stațiuni fără munte.
Sumnjivo: preklapanje 0.41
Odgovori: Carpați; Olimp; Făgăraș; Bucegi; Balcani; Apuseni; Rila; Pirin; Rodopi; Retezat; Piatra Craiului; Ceahlău; Vitoșa; Pind; Parnas; Pelion; Prokletije; Rodna; Maja e Jezercës 🚀; Musala 🚀; Tomorr; Parnitha

### D30504_01 – Numește o moschee celebră din regiune.
Granice: Se acceptă doar moschei dintr-una dintre țările Albania, Bulgaria, Grecia, Moldova sau România, care sunt cunoscute ca obiective turistice. Nu se acceptă moschei din Turcia, Kosovo, Serbia sau Bosnia.
Sumnjivo: malo odgovora (7)
Odgovori: Moscheea Carol I; Moscheea Banya Bașî 🚀; Moscheea Dzhumaya; Moscheea Et'hem Bey; Moscheea Tombul 🚀; Moscheea Fethiye; Moscheea Alaca Imaret

### D30605_01 – Numește o parte a unei case sau a unei clădiri (structură sau element de construcție, de exemplu acoperiș, perete sau grindă)
Granice: Se acceptă elemente de construcție ale clădirii, interioare sau exterioare, ca acoperiș, perete, grindă, fundație. Nu se acceptă încăperi (bucătărie, cameră), mobilă, materiale (cărămidă, beton) sau unelte.
Odgovori: acoperiș; perete; fundație; grindă; stâlp; tavan; podea; fereastră; ușă; scară; balcon; terasă; coș de fum; subsol; fațadă; mansardă; balustradă; prag; șarpantă; pervaz; cornișă; fronton; streașină 🚀; soclu 🚀

### D30801_01 – Numește alimente sau băuturi pe care le poți încălzi sau găti în cuptorul cu microunde, cunoscute în mai multe țări din Europa de Sud-Est.
Granice: Doar alimente și băuturi, nu vase sau aparate; trebuie să fie obișnuit să fie preparate sau reîncălzite la microunde în mai multe țări ale regiunii.
Odgovori: Popcorn; Pizza; Supă; Lapte; Cafea; Ceai; Orez; Cartofi; Ciorbă; Cârnați; Sarmale; Mămăligă; Fasole; Pui; Omletă; Pâine; Ciocolată; Terci de ovăz; Vin fiert 🚀; Brânză topită 🚀

### D30804_01 – Numește un obiect de mobilier sau de lenjerie care se găsește de obicei în dormitor
Granice: Doar lucruri specifice dormitorului, pentru dormit sau odihnă (mobilier și lenjerie de pat); nu bucătărie, baie, decor sau obiecte care sunt și în alte camere.
Odgovori: Pat; Saltea; Dulap; Noptieră; Comodă; Pernă; Față de pernă; Cearșaf; Pătură; Plapumă; Cuvertură; Pătuț; Perdea; Măsuță de toaletă; Somieră 🚀; Cufăr 🚀

### D30906_01 – Numește o gustare sărată (chipsuri, nuci, semințe sau similar) vândută în cel puțin două țări ale regiunii.
Granice: Acceptat este orice tip sau marcă de gustare sărată (chipsuri, nuci, semințe, floricele, biscuiți sărați) vândută în cel puțin două țări ale regiunii; dulciuri, ciocolată și prăjituri nu contează.
Odgovori: Lay's; Pringles; Doritos; Cheetos; Chio; Floricele de porumb; Alune sărate; Fistic; Semințe de floarea-soarelui; Pufuleți 🚀; Nachos; Tuc 🚀; Covrigi sărați; Semințe de dovleac

### D31202_01 – Numește o piesă de îmbrăcăminte sau încălțăminte purtată la sport sau la sala de fitness.
Granice: Se acceptă doar articole concepute pentru antrenament, alergare sau sport, nu articole de plajă și nu tricouri, cămăși sau bluze generale.
Sumnjivo: malo odgovora (9)
Odgovori: Pantaloni de trening; Adidași; Șort sportiv; Helanci; Costum de trening; Șosete sport; Mănuși de fitness 🚀; Bandană 🚀; Geacă de trening