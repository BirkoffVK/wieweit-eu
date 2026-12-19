# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Benelux" (countries: BE, LU, NL). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Nederlands.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31004_01 – Noem een pechhulpdienst, autoclub of autoverhuurbedrijf dat actief is in België, Luxemburg of Nederland.
Granice: Namen van pechhulpdiensten, autoclubs en autoverhuurbedrijven die in België, Luxemburg of Nederland werken; geen automerken.
Odgovori: ANWB; Touring; VAB; Hertz; Europcar; Sixt; Avis; Enterprise; Budget; ACL 🚀; ADA 🚀

### D31101_01 – Noem vitamines en mineralen die het lichaam nodig heeft.
Granice: Alleen vitamines en mineralen zelf, dus geen medicijnen, supplementen of voedingsmiddelen; vitamines mag je met letter of naam noemen, mineralen met hun gewone naam.
Sumnjivo: preklapanje 0.44
Odgovori: Vitamine C; Vitamine D; Vitamine A; Vitamine B12; Vitamine B1; Vitamine B2; Vitamine B3; Vitamine B5; Vitamine B6; Vitamine B7 🚀; Vitamine B9; Vitamine E; Vitamine K; Calcium; IJzer; Magnesium; Zink; Kalium; Natrium; Fosfor; Jodium; Selenium; Fluor; Koper; Mangaan; Chroom; Molybdeen 🚀

### D31202_01 – Noem een kledingstuk dat je onder je kleding draagt of om in bed te dragen.
Granice: Ondergoed of nachtkleding, dus iets wat onder de kleding gedragen wordt of om te slapen; geen zwemkleding en geen sportkleding.
Odgovori: Onderbroek; Beha; Boxershort; Pyjama; Nachthemd; String; Singlet; Slaapshirt; Pyjamabroek; Korset; Panty; Thermoshirt; Jarretelle 🚀; Slaapmuts 🚀

### D31204_01 – Noem een textiel voor in huis, zoals een handdoek of laken.
Granice: Telt elk stuk textiel dat in huis wordt gebruikt, zoals beddengoed, handdoeken, gordijnen en tafellinnen; geen kleding en geen losse stoffen zoals katoen of wol.
Sumnjivo: preklapanje 0.33
Odgovori: Handdoek; Laken; Hoeslaken; Dekbed; Dekbedovertrek; Kussensloop; Deken; Plaid; Gordijn; Vitrage 🚀; Tafelkleed; Servet; Theedoek; Washandje; Vaatdoek; Dweil 🚀; Tapijt; Vloerkleed; Badlaken

### D31205_01 – Noem een edelsteen.
Granice: Telt voor echte edelstenen en halfedelstenen die in sieraden worden gebruikt of verzameld; geen parels, geen kunststof, geen metalen en geen synthetische stenen.
Odgovori: diamant; saffier; robijn; smaragd; amethist; topaas; turkoois; barnsteen 🚀; opaal; granaat; jade; aquamarijn; onyx 🚀; agaat; bergkristal; kwarts; jaspis; lapis lazuli; citrien; toermalijn; malachiet; olivijn; morganiet; labradoriet; tanzaniet

### D31303_01 – Noem een soap of telenovela die in Nederland, België of Luxemburg op televisie te zien is (geweest).
Granice: Een langlopende dagelijkse of wekelijkse dramaserie met doorlopende verhaallijnen die in Nederland, België of Luxemburg op televisie is of was; losse films en miniseries tellen niet.
Sumnjivo: malo odgovora (8)
Odgovori: Goede Tijden, Slechte Tijden; Thuis; Familie; Onderweg naar Morgen; Wittekerke 🚀; Dallas; Dynastie 🚀; Ugly Betty

### D31306_01 – Noem een kinderserie of tekenfilmserie uit je jeugd die in België, Luxemburg of Nederland op televisie te zien was.
Granice: Telt: reeksen die speciaal voor kinderen zijn gemaakt, uit elk decennium en elk land, mits ze in een van de drie landen zijn uitgezonden. Telt niet: films, losse tekenfilms en series voor volwassenen.
Sumnjivo: preklapanje 0.42
Odgovori: Sesamstraat; De Smurfen; Pokémon; Tom en Jerry; Nijntje; Heidi; Sailor Moon; Kabouter Plop; Bassie en Adriaan; Het Huis Anubis; Alfred J. Kwak 🚀; Kuifje 🚀

### D31401_01 – Noem een zangeres die als solo-artiest bekend is in de Benelux.
Granice: Alleen vrouwelijke zangeres die als solo-artiest optreedt, uit eender welk land; geen bands of groepen en geen mannelijke artiesten.
Odgovori: Madonna; Beyoncé; Adele; Rihanna; Shakira; Lady Gaga; Taylor Swift; Céline Dion; Whitney Houston; Mariah Carey; Kylie Minogue; Britney Spears; Amy Winehouse; Tina Turner; Jennifer Lopez; Christina Aguilera; Lana Del Rey; Dua Lipa; Billie Eilish; Ariana Grande; Katy Perry; Pink; Alicia Keys; Miley Cyrus; Sia; Dolly Parton; Edith Piaf; Anouk; Ilse DeLange; Ellen ten Damme; Nena; Angèle; Lara Fabian; Loreen; Helene Fischer; Sarah Connor; Vanessa Paradis; Nina Simone; Kim Wilde; Sandra Kim 🚀; Lio 🚀

### D31402_01 – Noem een slaginstrument dat je bespeelt door te slaan, te schudden of te schrapen.
Granice: Telt elk slagwerkinstrument uit een orkest of band, ook onderdelen van een drumstel; instrumenten die je bespeelt door te tokkelen, strijken of blazen tellen niet.
Odgovori: Trommel; Grote trom; Bekken; Tamboerijn; Triangel; Xylofoon; Marimba; Vibrafoon; Gong; Pauk; Maracas; Castagnetten; Conga; Bongo; Klokkenspel; Cajón; Koebel 🚀; Wasbord 🚀

### D31501_01 – Noem een muziekinstrument dat leerlingen in de muzieklessen op school in Nederland, België of Luxemburg leren bespelen.
Granice: Telt elk instrument dat op school in de muzieklessen bespeeld wordt; zang telt niet.
Odgovori: piano; gitaar; viool; blokfluit; dwarsfluit; trompet; saxofoon; klarinet; cello; contrabas; altviool; trombone; tuba; hoorn; drumstel; xylofoon; marimba; accordeon; mondharmonica; keyboard; harp; hobo; fagot 🚀; triangel 🚀; tamboerijn; ukelele

### D31502_01 – Noem een merk van schooltassen, rugzakken of sporttassen dat je in België, Luxemburg of Nederland kunt kopen.
Granice: Alleen echte merknamen van tassen of rugzakken die in de Benelux te koop zijn; geen winkelketens, geen modelnamen en geen generieke termen zoals "schooltas".
Odgovori: Eastpak; Nike; Adidas; Kipling; Samsonite; The North Face; Jack Wolfskin; Vans; Puma; Reebok; Under Armour; Jansport; Herlitz; Scout; Deuter; Fjällräven; Quechua; Herschel; Fila; Osprey; Vaude; Totto; Dakine; Tann's; Lässig; Affenzahn 🚀; Ergobag 🚀

### D31504_01 – Noem een speelgoedvoertuig dat kinderen vroeger in België, Luxemburg of Nederland speelden.
Granice: Auto's, treinen, vliegtuigen, vrachtwagens en andere voertuigen als speelgoed of modelletje, ongeacht het merk; geen echte voertuigen en geen trapauto's.
Odgovori: Matchbox; Hot Wheels; Dinky Toys; Corgi; Majorette; Tonka; Märklin; Siku 🚀; Lima 🚀; Bruder; Modeltrein; Modelauto; Blikken auto; Modelvliegtuig; Roco; Fleischmann

### D31505_01 – Noem een fruit of groente die kinderen vaak als tussendoortje meenemen naar school.
Granice: Telt: elk fruit of elke groente die een kind als snack kan meenemen, heel of in stukjes. Telt niet: gerechten, sappen en broodbeleg.
Sumnjivo: preklapanje 0.32
Odgovori: Appel; Banaan; Peer; Druif; Mandarijn; Sinaasappel; Clementine; Aardbei; Framboos; Bosbes; Kers; Kiwi; Ananas; Meloen; Perzik; Nectarine; Abrikoos; Pruim; Vijg 🚀; Wortel; Komkommer; Paprika; Tomaat; Cherrytomaat; Radijs; Courgette; Maïs; Snoeperwt 🚀

### D31506_01 – Noem een tekenfilmfiguur uit een animatieserie of tekenfilm voor kinderen (jaren 70 tot 2000) die in minstens twee van de drie landen Nederland, België en Luxemburg op televisie te zien was.
Granice: Telt: een personage uit een getekende of geanimeerde kinderserie of -film; telt niet: acteurs, poppenfiguren, live-actionpersonages en alleen de titel van een serie.
Sumnjivo: preklapanje 0.37
Odgovori: Smurfen; Tom en Jerry; Donald Duck; Mickey Mouse; Pikachu; Kuifje; Heidi; Wickie; Calimero; Bugs Bunny; Lucky Luke; Asterix; Scooby-Doo; Garfield; Flintstones; Woody Woodpecker; Pink Panther; Maya de Bij 🚀; Paulus de boskabouter 🚀

### D31506_02 – Noem een activiteit die kinderen in de zomervakantie (jaren 70 tot 2000) deden en die in minstens twee van de drie landen Nederland, België en Luxemburg gebruikelijk was.
Granice: Telt: bezigheden van kinderen tijdens de zomervakantie, binnen of buiten; telt niet: vakantiebestemmingen, reizen met de ouders en activiteiten die alleen volwassenen doen.
Sumnjivo: preklapanje 0.31
Odgovori: Zwemmen; Fietsen; Voetballen; Zandkastelen bouwen; Knikkeren; Verstoppertje spelen; IJsjes eten; Hinkelen; Touwtjespringen; Vliegeren; Op kamp gaan; Hutten bouwen; Stoepkrijten; Vissen; Kikkers vangen in de sloot 🚀; Bij de boer helpen 🚀

### D31604_01 – Noem een programmeertaal die je bij naam kent.
Granice: Telt alleen de naam van een programmeertaal zelf. Geen frameworks, bibliotheken, programma's of software zoals Excel, en opmaaktalen zoals HTML en CSS tellen niet.
Odgovori: Python; Java; JavaScript; C; C++; C#; PHP; SQL; Ruby; Go; Swift; Kotlin; Rust; TypeScript; Basic; Visual Basic; Pascal; Fortran; COBOL; Perl; Scala; R; Dart; Lua; Haskell; Lisp; Prolog; Delphi; Assembler; MATLAB; Objective-C; Ada 🚀; Brainfuck 🚀; Logo; Scratch

### D31701_01 – Noem een versiering die je aan of rond een kerstboom hangt of zet.
Granice: Alleen voorwerpen die aan of rond de kerstboom hangen of liggen, zoals versiering, verlichting en cadeaus; niet de boom zelf, niet de kerststal en niet de merknaam van lampjes.
Odgovori: Kerstbal; Piek; Lichtjes; Engel; Slinger; Cadeautjes; Klatergoud; Strik; Klokjes; Dennenappels; Kaarsen; Chocoladeversiering 🚀; Wattenbolletjes 🚀

### D31702_01 – Noem een spel, wedstrijd of kraampje dat je vaak op een dorpskermis of volksfeest in België, Nederland of Luxemburg vindt.
Granice: Telt: typische spellen, wedstrijden en kraampjes op lokale kermissen en fêtes. Telt niet: grote pretparken, vaste attracties in steden en carnavalsoptochten.
Odgovori: Draaimolen; Suikerspin; Frietkraam; Tombola; Ringen gooien; Flessen gooien; Schieten op ballonnen; Eendjes vissen; Sjoelen; Touwtrekken; Zaklopen; Poffertjeskraam; Autoscooter; Jeu de boules; Eierlopen; Wafelkraam; Balletjes gooien; Tractortrekken 🚀; Vogelschieten 🚀

### D31801_01 – Noem een club uit de Duitse 1. Bundesliga waar een bekende speler uit België, Nederland of Luxemburg heeft gespeeld.
Granice: Alleen clubs die in de Duitse 1. Bundesliga spelen of hebben gespeeld; de speler moet uit BE, NL of LU komen. Clubs uit de 2. Bundesliga of andere landen tellen niet.
Odgovori: FC Bayern München; Borussia Dortmund; FC Schalke 04; Bayer 04 Leverkusen; Borussia Mönchengladbach; SV Werder Bremen; Hamburger SV; VfB Stuttgart; Eintracht Frankfurt; 1. FC Köln; Hertha BSC; VfL Wolfsburg; VfL Bochum 🚀; Hannover 96 🚀; 1. FSV Mainz 05; SC Freiburg; RB Leipzig; TSG 1899 Hoffenheim

### D31803_01 – Noem een voorwerp dat voetbalsupporters aan het lijf dragen, in de hand houden of mee naar de wedstrijd nemen om hun club te steunen.
Granice: Alleen voorwerpen die de supporter bij zich heeft (kleding, accessoires, instrumenten, vlaggen, spandoeken); geen vaste onderdelen of inrichting van het stadion en geen eten of drinken.
Odgovori: Sjaal; Shirt; Vlag; Muts; Trui; Ratel; Trommel; Vuvuzela 🚀; Pruik 🚀; Pet; Spandoek; Gezichtsschmink; Speldje; Armband