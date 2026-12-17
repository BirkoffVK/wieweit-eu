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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1201_01 – Numește un tip de palton sau jachetă.
Granice: Doar tipuri de paltoane și jachete (de exemplu geacă, trench); nu materiale, mărci, culori sau alte haine (pantaloni, rochii, pulovere).
Odgovori: Palton; Geacă; Jachetă; Sacou; Pufoaie; Parka; Trench; Bomber; Anorac; Șubă; Cojoc; Geacă de blugi; Șinel; Ulster; Redingotă 🚀; Gunë 🚀

### K1202_01 – Name o piesă de îmbrăcăminte, un accesoriu sau un obiect pe care îl porți sau îl duci la plajă ori la piscină.
Granice: Haine de baie, încălțăminte, accesorii și obiecte de plajă sau piscină; nu locuri, nu activități, nu mâncare.
Odgovori: Costum de baie; Bikini; Slip de baie; Șorturi de baie; Prosop; Șlapi; Umbrelă de soare; Pălărie de soare; Ochelari de soare; Cremă de protecție solară; Șezlong; Saltea gonflabilă; Minge de plajă; Cort de plajă; Ochelari de înot; Cască de înot; Colac de salvare; Labe de înot 🚀; Pareu 🚀; Sticlă de apă; Geantă de plajă; Găleată; Lopățică; Mască de snorkeling; Snorkel

### K1202_02 – Name un tip de haină pentru partea de sus a corpului (cu sau fără mâneci), purtată ca tricou, cămașă sau bluză.
Granice: Haine de sus; nu pantaloni, nu fuste, nu încălțăminte, nu jachete, nu paltoane.
Odgovori: Tricou; Cămașă; Bluză; Maiou; Polo; Top; Hanorac; Pulover; Cardigan; Vestă; Tunică; Bustieră 🚀; Ie 🚀

### K1203_01 – Numește o marcă de încălțăminte cunoscută în România, Republica Moldova, Bulgaria, Grecia sau Albania.
Granice: Numele mărcii (producătorului) de încălțăminte, nu tipul de pantof, nu magazinul și nu modelul; marca trebuie să fie vândută sau cunoscută în cel puțin una dintre aceste țări.
Odgovori: Nike; Adidas; Puma; Reebok; New Balance; Converse; Vans; Skechers; Geox; Ecco; Clarks; Timberland; Dr. Martens; Birkenstock; Crocs; Asics; Salomon; Bata 🚀; Camper 🚀

### K1204_01 – Name o marcă sau un brand de îmbrăcăminte.
Granice: Firme care produc sau vând haine (nu doar încălțăminte, genți sau accesorii); fiecare firmă o singură dată.
Odgovori: Zara; H&M; Adidas; Nike; Levi's; Tommy Hilfiger; Calvin Klein; Lacoste; Puma; Benetton; Mango; Pull&Bear; Bershka; Guess; Diesel; Gucci; Reserved; LC Waikiki; Pepco 🚀; Kiabi 🚀

### K1204_02 – Name un desen sau un model de pe țesături sau haine.
Granice: Desene repetitive sau modele pe material (dungi, carouri, buline, flori, imprimeuri de animale); nu culori și nu materiale.
Odgovori: Dungi; Carouri; Buline; Flori; Leopard; Zebră; Tartan; Damasc; Paisley 🚀; Pied-de-poule 🚀

### K1205_01 – Numește o valiză sau o geantă de călătorie.
Granice: Bagaje și genți pentru călătorii (valize, trolere, rucsacuri de voiaj, genți de cabină); nu genți de mână sau de umăr folosite în oraș.
Odgovori: Valiză; Trolley; Rucsac; Geantă de voiaj; Rucsac de drumeție; Bagaj de cabină; Trusă de toaletă; Sac duffel; Cufăr 🚀; Sac de marinar 🚀

### K1301_01 – Numește un obiect sau un indiciu pe care detectivul îl găsește, îl folosește sau îl urmărește la locul unei crime într-un roman sau film polițist.
Granice: Obiecte și indicii din cărți sau filme polițiste, nu din munca reală a poliției; nu contează personaje, locuri, autori sau titluri.
Odgovori: Amprentă digitală; Glonț; Cartuș de armă; Cheie; Scrisoare anonimă; Pistol; Cuțit; Mucul de țigară; Pahar cu urme; Ceas oprit; Pată de sânge; Urmă de pantof; Ochelari uitați; Batistă cu monogramă 🚀; Bilet de tren; Lupă; Agendă; Telefon mobil; Fotografie; Fir de păr; Inel; Bon fiscal; Cutie de chibrituri 🚀; Urme de cauciuc

### K1302_01 – Numește o ființă magică sau o creatură din basmele sau legendele populare ale regiunii (de exemplu o zână, o vrăjitoare sau un pitic).
Granice: Contează ființele din basme și legende populare ale țărilor din regiune, nu personajele din cărțile moderne pentru copii și nu zeii sau sfinții din religie.
Odgovori: Zână; Vrăjitoare; Pitic; Uriaș; Zmeu; Vârcolac; Strigoi; Balaur; Iele; Muma Pădurii; Sânziene; Samodivă; Rusalcă; Sirenă; Lamie; Moroi; Căpcăun; Calicantzar 🚀; Dhampir 🚀

### K1303_01 – Numește o emisiune TV de gătit, de patiserie sau de renovare a locuinței, difuzată în regiune.
Granice: Titlul unei emisiuni sau numele prezentatorului/chef-ului; contează programele difuzate în cel puțin o țară a regiunii; nu rețete, nu canale, nu reclame.
Sumnjivo: malo odgovora (5)
Odgovori: MasterChef 🚀; Gordon Ramsay; Jamie Oliver; Chefi la cuțite; Nigella Lawson 🚀

### K1303_02 – Numește un sitcom (serial de comedie cu situații amuzante și episoade scurte), difuzat în regiune.
Granice: Titlul unui serial de comedie difuzat în cel puțin o țară a regiunii; nu drame, nu telenovele, nu știri, nu emisiuni de divertisment.
Odgovori: Prietenii; Teoria Big Bang; Cum l-am cunoscut pe mama; Seinfeld; Frasier; Mr. Bean; Doi bărbați și jumătate 🚀; Malcolm; Modern Family; Fawlty Towers 🚀

### K1304_01 – Numește o serie de filme cu cel puțin trei părți.
Granice: Doar francize de film cu cel puțin trei filme de cinema; nu seriale TV, nu filme singulare, nu personaje fără serie.
Odgovori: Războiul Stelelor; Harry Potter; Stăpânul inelelor; James Bond; Batman; Răzbunătorii; Shrek; Indiana Jones; Rapid și furios; Misiunea: Imposibilă; Pirații din Caraibe; Jurassic Park; Terminator; Matrix; Singur acasă; Toy Story; Transformers; Rambo; Greu de ucis; Epoca de gheață; Mad Max; Ocean's; Austin Powers 🚀; Scary Movie 🚀

### K1304_02 – Numește un monstru sau un răufăcător dintr-un film de groază.
Granice: Doar personaje sau creaturi din filme de groază (de cinema); nu din desene animate, nu actori, nu regizori.
Odgovori: Dracula; Frankenstein; Zombi; Mumia; Omul-lup; Freddy Krueger; Jason Voorhees; Michael Myers; Chucky; Pennywise; Nosferatu; Leatherface; Ghostface; Sadako; Xenomorph; Gremlinii; Candyman; Babadook 🚀; Krampus 🚀

### K1306_01 – Numește un serial TV sau un desen animat pentru copii pe care l-ai văzut în copilărie în această regiune.
Granice: Doar seriale sau desene animate făcute pentru copii și difuzate la televizor; nu filme de cinema, benzi desenate sau cărți.
Sumnjivo: preklapanje 0.31
Odgovori: Tom și Jerry; Scooby-Doo; Pokémon; Winnie de Pluș; Dragon Ball; Sailor Moon; Familia Flintstone; Looney Tunes; Popeye; Heidi; Masha și Ursul; Lassie 🚀; Doraemon 🚀

### K1401_01 – Name trupe rock internaționale cunoscute în Europa de Sud-Est
Granice: Trupe rock din orice țară a lumii; nu soliști solo și nu alte genuri, precum pop sau hip-hop.
Odgovori: Queen; The Beatles; Led Zeppelin; The Rolling Stones; Pink Floyd; AC/DC; Deep Purple; Metallica; Guns N' Roses; Bon Jovi; U2; Nirvana; Red Hot Chili Peppers; Iron Maiden; Black Sabbath; Scorpions; Rammstein; Linkin Park; Eagles; Aerosmith; The Doors; Creedence Clearwater Revival; Nazareth 🚀; Thin Lizzy 🚀

### K1401_02 – Name cântărețe solo cunoscute în Europa de Sud-Est
Granice: Femei care cântă ca artiste solo, din orice țară; nu trupe și nu cântărețe care sunt doar membre ale unei formații.
Odgovori: Madonna; Whitney Houston; Mariah Carey; Céline Dion; Shakira; Beyoncé; Rihanna; Lady Gaga; Britney Spears; Christina Aguilera; Adele; Taylor Swift; Dua Lipa; Anna Vissi; Nana Mouskouri; Elena Paparizou; Lepa Brena 🚀; Ceca; Elvana Gjata; Maria Tănase; Dalida 🚀

### K1402_01 – Numește un instrument de percuție folosit în Balcani, care se lovește, se scutură sau se zgârie.
Granice: Se acceptă orice instrument de percuție sau piesă de tobă folosită în cel puțin una dintre țările regiunii (AL, BG, GR, MD, RO); nu se acceptă instrumente cu coarde sau de suflat.
Odgovori: Darabuca; Tobă; Dobă; Daouli 🚀; Tupan 🚀; Tamburină; Chimval; Triunghi; Clopoțel; Xilofon; Gong; Timpan; Baterie

### K1403_01 – Numește un dans popular, de salon, de club sau de scenă, cunoscut în cel puțin una dintre țările Albania, Bulgaria, Grecia, Republica Moldova sau România
Granice: Se acceptă dansuri tradiționale, de petrecere, de salon, de club sau de scenă; nu se acceptă genuri muzicale
Odgovori: Hora; Syrtaki; Tango; Sârba; Valsul; Breakdance 🚀; Călușul; Ciocârlia; Hasapiko; Kalamatianos; Zeibekiko 🚀; Brâul; Bătuta; Sirtos; Tsamiko; Ratchenitsa; Valle; Paidushko

### K1404_01 – Numește un număr de circ sau un artist de stradă (de exemplu jongler, clovn sau mim) care poate fi văzut în această regiune.
Granice: Se acceptă doar numele actului sau al artistului, nu locuri, festivaluri sau țări; fiecare act se numără o singură dată.
Odgovori: jongler; clovn; acrobat; mim; înghițitor de foc; magician; echilibrist; trapezist; dresor de animale; mergător pe catalige; contorsionist; monociclist; statuie vie; ventriloc; omul-orchestră 🚀; mâncător de sticlă 🚀

### K1405_01 – Numește un cântăreț de operă celebru născut în această regiune (România, Moldova, Bulgaria, Grecia sau Albania).
Granice: Doar cântăreți de operă solo (nu cor, pop sau folclor); orice epocă; contează doar cei născuți în România, Moldova, Bulgaria, Grecia sau Albania.
Odgovori: Angela Gheorghiu; Boris Christoff; Ileana Cotrubaș; Nicola Ghiuselev; Raina Kabaivanska; Anna Tomova-Sintova; Maria Bieșu; Kostas Paskalis 🚀; Ermonela Jaho 🚀; Inva Mula