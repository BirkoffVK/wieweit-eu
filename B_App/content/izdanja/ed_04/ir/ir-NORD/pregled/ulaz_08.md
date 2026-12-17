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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2001_01 – Name ett vilt fisk som lever fritt i floder, sjöar eller havet i Norden eller Baltikum. Akvariefiskar och odlad fisk räknas inte.
Granice: 
Odgovori: Abborre; Gädda; Lax; Torsk; Öring; Strömming; Makrill; Flundra; Ål; Mört; Kolja; Braxen; Gös; Harr; Sik; Röding; Sej; Sutare 🚀; Nors 🚀

### K2001_02 – Name ett litet vilt däggdjur som man kan se i trädgårdar eller parker i Norden eller Baltikum. Endast små vilda däggdjur räknas. Fåglar, husdjur och stora vilda djur räknas inte.
Granice: 
Odgovori: Igelkott; Ekorre; Mullvad; Husmus; Skogsmus; Åkersork; Sork; Vessla; Hermelin; Brunråtta; Svartråtta; Iller; Fladdermus 🚀; Bisamråtta 🚀

### K2003_01 – Nämn en fågel som lever på sjöar eller floder i Norden eller Baltikum.
Granice: Änder, svanar, gäss, hägrar, doppingar och andra vilda fåglar som lever av sötvatten; havsfåglar och rovfåglar räknas inte.
Odgovori: Gräsand; Grågås; Gråhäger; Sångsvan; Skäggdopping; Vigg; Sothöna; Knipa; Krickand; Bläsand; Skedand; Sädgås; Rörhöna; Storlom 🚀; Smålom; Svarthakedopping; Årta; Småsvan; Bergand; Snatterand; Rördrom 🚀

### K2003_02 – Nämn en vild fågel i Norden eller Baltikum som är känd för starka färger.
Granice: Vilda fåglar i Norden eller Baltikum som är kända för starka färger; tama fåglar, burfåglar och zoofåglar räknas inte.
Odgovori: Blåmes; Rödhake; Dompap; Steglits; Kungsfiskare; Blåhake 🚀; Sidensvans; Rödstjärt; Grönsiska; Gulsparv; Pirol 🚀; Bergfink; Gulärla; Härfågel

### K2005_01 – Name en skalbagge som finns i Norden eller Baltikum.
Granice: Alla skalbaggsarter och grupper räknas, även vanliga trädgårdsbaggar. Inte insekter i allmänhet och inte larver.
Odgovori: Nyckelpiga; Majbagge; Granbarkborre; Hjortbagge; Coloradobagge; Jordlöpare; Snytbagge; Kortvinge; Mjölbagge 🚀; Dykarbagge 🚀; Ekbock

### K2006_01 – Name en hästras eller ponnyras.
Granice: Alla hästraser och ponnyraser räknas, både inhemska och utländska, om de är kända i Norden eller Baltikum. Enskilda hästar, kön, färger och allmänna ord som "ridhäst" eller "varmblod" räknas inte.
Odgovori: Islandshäst; Fjordhäst; Gotlandsponny; Shetlandsponny; Welsh ponny; Haflinger; Arabiskt fullblod; Engelskt fullblod; Lipizzaner; Frisisk häst; Knabstrupper 🚀; Frederiksborghäst; Dansk varmblod; Svenskt varmblod; Svensk kallblodstravare; Nordsvensk brukshäst; Jämtlandshäst; Lappländsk ponny 🚀; Finsk häst; Estnisk häst; Lettisk häst; Žemaitukas; Dølahäst; Clydesdale; Shire; Percheron; Quarter horse; Appaloosa; Mustang; Connemara; Andalusier; Hannoveraner; Trakehner; Holsteiner; Lusitano; Paint horse; Exmoor; Dartmoor; Irish cob; Akhal-Teke

### K2102_01 – Nämn en växt som växer av sig själv på åkrar, vägkanter eller i trädgårdar.
Granice: Växter som sprider sig på egen hand på åkrar, vägkanter och i trädgårdar i Norden och Baltikum. Inga odlade växter och inga äng- eller fjällblommor.
Odgovori: Maskros; Brännässla; Åkertistel; Kardborre; Vit målla; Våtarv; Åkerfräken; Åkervallmo; Johannesört; Groblad; Rölleka 🚀; Vägmalva; Kanadensiskt gullris; Gråbo; Trampört 🚀

### K2104_01 – Nämn en kaktus eller suckulent som man odlar som krukväxt inomhus.
Granice: Växten ska vara en kaktus eller en suckulent (växt med köttiga, vattenlagrande blad eller stammar) som odlas inomhus i kruka. Utomhusväxter som bara planteras i trädgården räknas inte.
Odgovori: Julkaktus; Påskkaktus; Aloe vera; Jadeträd; Svärmors tunga; Agave; Echeveria; Kalanchoe; Törnkrona; Fikonkaktus; Haworthia; Vårtkaktus; Guldtunna; Gymnocalycium; Levande sten 🚀; Pärlsnöre 🚀

### K2106_01 – Nämn ett mjukt bär som äts färskt i Norden eller Baltikum.
Granice: Bär som äts råa eller i sylt, saft eller marmelad. Inga trädnötter.
Sumnjivo: preklapanje 0.42
Odgovori: Blåbär; Lingon; Jordgubbe; Smultron; Hallon; Svarta vinbär; Röda vinbär; Krusbär; Björnbär; Kranbär; Hjortron 🚀; Aronia 🚀

### K2106_02 – Nämn en buske som planteras som häck eller prydnadsbuske i trädgårdar i Norden eller Baltikum.
Granice: Buskar som planteras som häck eller prydnadsbuskar. Inga träd och inga bärbuskar.
Odgovori: Syren; Ros; Hortensia; Forsythia; Idegran; Tuja; Liguster; Buxbom 🚀; Berberis; Rhododendron; Kaprifol; Hagtorn; Brakved; Spirea; Schersmin; Kornell; Snöbär 🚀

### K2202_01 – Nämn en känd astronom eller rymdfarare från Norden eller Baltikum.
Granice: Personen ska vara född eller ha verkat i ett av länderna i regionen. Räknas: astronomer, astrofysiker och astronauter. Ej: fiktiva personer, rena matematiker, fysiker eller kemister utan astronomisk forskning, och utländska astronomer utan anknytning till regionen.
Odgovori: Tycho Brahe; Ole Rømer; Anders Celsius 🚀; Ejnar Hertzsprung; Kristian Birkeland; Hannes Alfvén; Christer Fuglesang; Andreas Mogensen; Bertil Lindblad; Knut Lundmark; Pehr Wargentin; Yrjö Väisälä; Ernst Öpik 🚀; Liisi Oja; Bengt Strömgren; Carl Størmer; Gustaf Strömberg

### K2203_01 – Name ett namngivet fysikaliskt fenomen, en effekt, en lag eller en princip som lärs ut i skolfysiken
Granice: Lagar, principer, effekter och modeller med eget namn. Inte måttenheter, inte fysikaliska konstanter, inte kemi och inte en formel utan eget namn.
Odgovori: Newtons rörelselagar; Arkimedes princip; Ohms lag; Dopplereffekten; Relativitetsteorin; Gravitationslagen; Trögheitsprincipen; Pascals princip; Bernoullis princip; Snells lag; Boyles lag; Hookes lag; Faradays induktionslag; Coulombs lag; Heisenbergs osäkerhetsprincip; Fotoelektriska effekten; Bohrs atommodell; Rutherfords atommodell; Magnuseffekten 🚀; Leidenfrosteffekten 🚀

### K2204_01 – Name en Nobelpristagare som är känd i Norden och Baltikum.
Granice: Personen ska ha fått ett Nobelpris i fysik, kemi, medicin, litteratur, fred eller ekonomi; efternamn räcker.
Odgovori: Selma Lagerlöf; Knut Hamsun; Sigrid Undset; Bjørnstjerne Bjørnson; Henrik Pontoppidan; Karl Gjellerup; Verner von Heidenstam; Pär Lagerkvist; Harry Martinson; Eyvind Johnson; Halldór Laxness; Tomas Tranströmer; Frans Eemil Sillanpää 🚀; Fridtjof Nansen; Christian Lange; Nathan Söderblom; Hjalmar Branting; Dag Hammarskjöld; Martti Ahtisaari; Niels Bohr; Aage Bohr; Manne Siegbahn; Kai Siegbahn; Hannes Alfvén; Svante Arrhenius; The Svedberg; Arne Tiselius; Hugo Theorell; Ulf von Euler; Bengt Samuelsson; Ragnar Granit; Artturi Virtanen; August Krogh; Henrik Dam; Johannes Fibiger; Niels Ryberg Finsen 🚀; Jens Skou; Edvard Moser; Ragnar Frisch; Gunnar Myrdal; Bertil Ohlin; Trygve Haavelmo; Finn Kydland; Albert Einstein; Marie Curie; Thomas Mann; Hermann Hesse; Winston Churchill; Nelly Sachs; Barack Obama; Nelson Mandela; Martin Luther King; Mohandas Gandhi; Mother Teresa; Michail Gorbatjov; Kofi Annan

### K2205_01 – Name en naturkatastrof som har drabbat Norden eller Baltikum.
Granice: Namngivna händelser eller typer av naturkatastrofer som drabbat länderna i regionen. Stormar och vindar ingår inte (de finns i nästa fråga). Olyckor utan naturorsak och katastrofer utanför regionen räknas inte.
Odgovori: Lakieldarna (Laki-utbrottet 1783) 🚀; Eyjafjallajökull-utbrottet 2010; Vulkanutbrott; Tuve-raset 1956 🚀; Lavinen i Longyearbyen 2015; Översvämning; Jordskred; Stormflod; Skogsbrand; Lavin; Isgång; Jordbävning; Torka

### K2206_01 – Name en platt geometrisk form (tvådimensionell figur).
Granice: Plana figurer i två dimensioner, även vardagliga formnamn som hjärta eller stjärna. Inte kroppar i tre dimensioner som kub, klot eller cylinder och inte begrepp som linje eller punkt.
Odgovori: triangel; kvadrat; cirkel; rektangel; oval; ellips; romb; parallellogram; trapets; femhörning; sexhörning; åttahörning; halvcirkel; drake 🚀; hjärta 🚀

### K2301_01 – Nämn en adels- eller kunglig titel som används i Norden eller Baltikum.
Granice: Titlar för kungligheter och adel på vilket språk som helst (t.ex. greve, baron, prins). Inte personnamn, inte ämbetstitlar som president eller statsminister och inte riddarordnar.
Odgovori: greve; friherre; baron; prins; prinsessa; kung; drottning; kronprins; kronprinsessa; hertig; storhertig; furste; markis; grevinna; lensgreve 🚀; markgreve; storfurste; vapaaherra 🚀; kreivi; kunigaikštis; grafas; barons; grāfs; krahv; parun

### K2302_01 – Nämn ett krig eller slag som utkämpades i eller påverkade Norden eller Baltikum.
Granice: Räknas: namngivna krig och slag med koppling till regionen. Räknas inte: enskilda överfall, namnlösa uppror eller krig utan koppling till regionen.
Odgovori: Vinterkriget; Fortsättningskriget; Andra världskriget; Första världskriget; Stora nordiska kriget; Nordiska sjuårskriget; Kalmarkriget; Skånska kriget; Livländska kriget; Trettioåriga kriget; Finska kriget; Napoleonkrigen; Krimkriget 🚀; Gustav III:s ryska krig; Finska inbördeskriget; Estniska frihetskriget; Lettiska frihetskriget; Litauiska frihetskriget; Lapplandskriget 🚀; Treårskriget; Andra schleswigska kriget; Slaget vid Narva; Slaget vid Lund; Slaget vid Køge Bugt; Slaget vid Svensksund; Slaget vid Dybbøl; Slaget vid Grunwald; Slaget vid Stiklestad; Slaget om Narvik

### K2303_01 – Name en roll eller del i en rättegång i domstol.
Granice: Personer i domstol och rättsväsende samt steg i en rättegång (t.ex. åtal, dom). Inga lagar, domstolsnamn eller brottstyper.
Odgovori: domare; åklagare; advokat; försvarare; målsägande; vittne; åtalad; nämndeman 🚀; åtal; dom; förundersökning; huvudförhandling; bevisning; överklagande; häktning 🚀; plädering

### K2304_01 – Nämn ett historiskt helgon, en reformator eller en annan religiös ledare som hedras i Norden eller Baltikum.
Granice: Historisk person (ingen bibelfigur och ingen nu levande) som är helgon, reformator eller religiös ledare och särskilt hedrad i minst ett land i regionen.
Odgovori: Olav den helige; Birgitta; Martin Luther; Ansgar; Knut den helige; Erik den helige; Henrik av Uppsala; Kasimir; Mikael Agricola; Olaus Petri; Laurentius Petri; Hans Tausen; Hans Nielsen Hauge; Lars Levi Laestadius; Absalon 🚀; Þorlákur helgi 🚀; Jón Arason; Eskil; Olaus Magnus; Meinhard; Paavo Ruotsalainen

### K2305_01 – Name en gud, hjälte eller mytisk varelse ur de gamla nordiska, finska eller baltiska myterna.
Granice: Gestalter ur de gamla myterna i Norden och Baltikum, även finska och baltiska; inte moderna sagofigurer, platser eller föremål.
Odgovori: Oden; Tor; Loke; Freja; Frigg; Baldur; Heimdal; Hel; Fenrir; Midgårdsormen; Sleipner 🚀; Ratatosk 🚀; Surtr; Skadi; Mimer; Väinämöinen; Ilmarinen; Lemminkäinen; Louhi; Tuoni; Ukko; Tapio; Kalevipoeg; Perkūnas; Laima; Taara; Māra; Vanemuine