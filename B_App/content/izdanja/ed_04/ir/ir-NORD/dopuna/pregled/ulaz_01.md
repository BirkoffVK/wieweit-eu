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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0101_01 – Nämn floder som rinner genom minst två länder i Norden och Baltikum.
Granice: Floden måste passera minst en nationsgräns mellan två av regionens länder; floder som bara ligger i ett regionland eller bara rinner till Ryssland eller Vitryssland räknas inte.
Sumnjivo: malo odgovora (7)
Odgovori: Torneälven; Muonioälven; Tana älv; Klarälven 🚀; Näätämöjoki; Venta; Gauja 🚀

### D0103_01 – Nämn en ort i regionen vars namn innehåller ett ord för vatten, sjö, brunn eller källa på något av språken i regionen.
Granice: Räknas: städer, samhällen och byar. Ej sjöar, floder, berg eller länsnamn som bara är ett utvidgat namn för en sjö.
Odgovori: Järvenpää 🚀; Vesilahti; Søby; Søndersø; Sjöbo; Vattholma; Vandel; Vatne; Ezere 🚀; Vandžiogala; Järvakandi; Ežerėlis

### D0106_01 – Nämn en stad vars historiska centrum eller gamla stad står på UNESCO:s världsarvslista.
Granice: Svaret ska vara en stad i Norden eller Baltikum (DK, EE, FI, FO, IS, LT, LV, NO, SE) där det historiska centrumet är världsarv. Hela staden behöver inte vara världsarv, men det historiska centrumet måste vara det. Världsarv som bara är ett fort, en kyrka, en gruva eller ett landskap utan stadskärna räknas inte.
Sumnjivo: malo odgovora (9)
Odgovori: Tallinn; Riga; Visby; Vilnius; Bergen; Røros 🚀; Rauma; Karlskrona 🚀; Christiansfeld

### D0201_01 – Nämn en ö som tillhör ett land i regionen.
Granice: Namngiven ö av valfri storlek i hav, sjö eller älv. Själva länderna räknas inte, inte Grönland och inte öar utanför regionen.
Sumnjivo: preklapanje 0.47
Odgovori: Gotland; Öland; Bornholm; Själland; Fyn; Åland; Saaremaa; Hiiumaa; Lolland; Falster; Møn; Ærø; Samsø; Fanø; Muhu; Ruhnu; Spetsbergen; Jan Mayen 🚀; Senja; Hinnøya; Andøya; Kemiönsaari; Hailuoto; Ruissalo; Kökar; Heimaey; Grímsey; Viðey; Flatey; Streymoy; Eysturoy; Vágar; Suðuroy; Kalsoy; Mykines 🚀

### D0202_01 – Nämn en sjö i Europa som ligger på gränsen mellan två eller flera länder.
Granice: Sjön ska delas av minst två länder; sjöar som bara ligger inom ett land räknas inte, och floder eller sjöar utanför Europa godkänns inte.
Odgovori: Bodensjön; Genèvesjön; Lago Maggiore; Luganosjön; Ohridsjön; Prespasjön 🚀; Neusiedlersjön; Skutarisjön; Peipsisjön 🚀; Doiransjön; Drūkšiai

### D0203_01 – Nämn en huvudstad i Europa som ligger direkt vid en flod.
Granice: Ett europeiskt land med en nationell huvudstad som ligger vid en flod (t.ex. Donau, Seine, Themsen, Spree). Huvudstäder vid hav, sjö eller kanal räknas inte.
Sumnjivo: preklapanje 0.42
Odgovori: Wien; Budapest; Paris; London; Berlin; Prag; Rom; Belgrad; Bratislava; Warszawa; Moskva; Kiev; Riga; Dublin; Lissabon; Vilnius; Madrid; Bukarest; Bern 🚀; Luxemburg 🚀; Zagreb; Ljubljana; Sarajevo; Minsk; Skopje; Chișinău

### D0204_01 – Nämn en grekisk ö som turister från Norden och Baltikum brukar resa till.
Granice: Alla grekiska öar som turister besöker räknas, stora som små; fastlandet och öar utanför Grekland räknas inte.
Odgovori: Kreta; Rhodos; Korfu; Santorini; Mykonos; Kos; Zakynthos; Lefkas; Kefalonia; Ithaka; Naxos; Paros; Samos; Lesbos; Chios; Skiathos; Skopelos 🚀; Hydra 🚀; Aegina; Milos; Ios; Thassos; Evia; Paxos; Symi; Patmos; Karpathos; Kalymnos; Syros; Antiparos; Folegandros; Sifnos; Serifos; Alonissos; Kythira; Leros; Poros; Spetses

### D0205_01 – Nämn en av Europas längsta floder.
Granice: Namngivna floder som rinner i Europa, även om de bara delvis ligger där. Sjöar, kanaler och bäckar räknas inte.
Odgovori: Volga; Donau; Ural; Dnepr; Don; Pechora 🚀; Kama 🚀; Oka; Dnjestr; Rhen; Elbe; Visla; Oder; Loire; Tajo; Rhône; Ebro; Theiss

### D0206_01 – Nämn ett självstyrt eller beroende område i Norden eller Baltikum som tillhör ett annat land i regionen.
Granice: Räknas är områden med självstyre eller särskild ställning under Danmark, Finland eller Norge. Självständiga länder och vanliga regioner utan särskild ställning räknas inte.
Sumnjivo: malo odgovora (8)
Odgovori: Grönland; Färöarna; Åland; Svalbard; Jan Mayen 🚀; Bouvetön 🚀; Drottning Maud Land; Peter I:s ö

### D0301_01 – Nämn ett vägmärke eller en vägmarkering som förare ser på vägarna i Norden eller Baltikum
Granice: Räknas: trafikmärken och vägmarkeringar, med betydelse eller vanligt namn. Räknas inte: vägnummer, ortnamnsskyltar och fordon.
Odgovori: Stopp; Väjningsplikt; Förbud mot infart; Övergångsställe; Cykelbana; Gångfartsområde; Varning för vilt; Vägarbete; Hastighetsbegränsning; Parkering förbjuden; Heldragen linje; Omkörningsförbud; Motorväg; Företrädesväg; Cirkulationsplats; Enkelriktad väg; Varning för halka; Renvarning 🚀; Vägbula 🚀

### D0302_01 – Nämn ett yrke som någon har på tåg eller på en järnvägsstation.
Granice: Yrken som arbetar direkt med tåg, stationer eller spåren; inte chefer på huvudkontor och inte företagsnamn.
Odgovori: Lokförare; Tågvärd; Trafikledare; Biljettförsäljare; Banarbetare; Biljettkontrollant; Stationsvärd; Signalmontör; Tågledare; Rangerare 🚀; Vagnstädare 🚀

### D0303_01 – Nämn en del till bilen, inuti eller utanför.
Granice: Vilken som helst del eller tillbehör till en personbil räknas, inne eller ute; bilmärken, modellnamn och förbrukningsvaror som bensin räknas inte.
Odgovori: Däck; Ratt; Motor; Broms; Backspegel; Sidospegel; Vindruta; Bakruta; Dörr; Säte; Säkerhetsbälte; Krockkudde; Strålkastare; Bakljus; Blinkers; Torkarblad; Växellåda; Växelspak; Gaspedal; Bromspedal; Handbroms; Koppling; Motorhuv; Bagagelucka; Dragkrok; Takräcke; Takbox; Avgasrör; Ljuddämpare; Katalysator; Fälg; Stötdämpare; Batteri; Radio; Tändstift; Kylare; Generator; Startmotor; Dörrhandtag; Dimljus; Stoppljus; Registreringsskylt; Soltak; Choke 🚀; Askkopp 🚀

### D0402_01 – Nämn bergspass i Norden och Baltikum som korsas av väg eller järnväg.
Granice: Namngivna bergspass (t.ex. fjällpass, heder, vägpass) i Norden eller Baltikum där väg eller järnväg går över. Inte hela bergskedjor (som Kölen) och inte enskilda toppar.
Odgovori: Storlien 🚀; Dovrefjell 🚀; Haukeli; Filefjell; Sognefjellet; Valdresflye; Finse; Hellisheiði; Holtavörðuheiði; Öxnadalsheiði; Kjölur

### D0402_02 – Nämn namngivna glaciärer i Europa.
Granice: Namngivna glaciärer (isfält, iskupoler, utflöden) i valfritt europeiskt land, även Island, Norge, Svalbard, Schweiz, Österrike, Frankrike eller Italien. Inte bara isberg, inte fjäll och inte enbart glaciärsjöar.
Odgovori: Vatnajökull; Langjökull; Mýrdalsjökull 🚀; Hofsjökull; Aletschgletscher; Mer de Glace; Rhônegletscher; Pasterze; Jostedalsbreen; Folgefonna; Svartisen; Nigardsbreen; Austfonna; Breiðamerkurjökull 🚀

### D0403_01 – Nämn en ö i en sjö eller älv i Norden eller Baltikum.
Granice: Namngivna öar i sötvatten (sjöar eller floder); öar i havet, fjordar och kustöar räknas inte.
Odgovori: Visingsö; Ekerö; Frösön 🚀; Kållandsö; Hammarö; Adelsö; Björkö; Torsö; Färingsö; Selaön; Munsö; Piirissaar 🚀; Linnansaari

### D0404_01 – Nämn en känd kulle, klippa eller utsiktspunkt nära en stad i Norden eller Baltikum.
Granice: Namngiven kulle, klippa eller utsiktsplats som ligger i eller nära en stad; långa bergskedjor och skogsområden räknas inte.
Odgovori: Holmenkollen; Fløyen; Ulriken; Esja; Toompea; Gediminas-kullen; Öskjuhlíð; Ekeberg; Storsteinen; Toomemägi; Puijo; Žaliakalnis; Pyynikki 🚀; Salpausselkä 🚀

### D0405_01 – Nämn ett namngivet våtmarksområde, mosse, kärr eller flodmynningsdelta i regionen.
Granice: Ett konkret, namngivet område i ett av de nio länderna; inte bara allmänna ord som "våtmark", "mosse" eller "delta", och inte sjöar utan våtmarksdel.
Odgovori: Store Mosse; Hornborgasjön 🚀; Tåkern; Vejlerne; Vadehavet; Tipperne; Liminganlahti; Patvinsuo; Soomaa 🚀; Matsalu; Viru raba; Žuvintas; Čepkeliai; Nemunas delta; Teiči; Ķemeri; Lubāns; Þjórsárver; Sølendet; Torneälvens delta

### D0406_01 – Nämn ett hav, en vik eller en bukt i Norden eller Baltikum.
Granice: Namngivna hav, vikar och bukter i regionen; sjöar, floder och fjordar räknas inte.
Odgovori: Östersjön; Nordsjön; Kattegatt; Skagerrak; Finska viken; Bottniska viken; Rigabukten; Bottenhavet; Norska havet; Barentshavet; Ålands hav; Pärnubukten; Hanöbukten 🚀; Faxaflói 🚀; Väinameri

### D0501_01 – Nämn något man brukar packa i resväskan inför en strandsemester.
Granice: Föremål och kläder som man tar med sig för att bada eller ligga på stranden; mat och dryck räknas inte.
Odgovori: Badkläder; Bikini; Solkräm; Solglasögon; Handduk; Flip-flops; Solhatt; Shorts; T-shirt; Sandaler; Myggmedel; After sun; Solbrillor; Laddare; Kamera; Hörlurar; Vattenflaska; Sommarklänning; Pareo; Strandväska; Simglasögon; Kortlek 🚀; Plastpåse för blöta kläder 🚀

### D0502_01 – Nämn ett land utanför Europa dit många från Norden och Baltikum reser på semester.
Granice: Ett helt land utanför Europa. Europeiska länder och europeiska öar, till exempel Turkiet, Cypern och Kanarieöarna, räknas inte. Regioner och delstater räknas inte.
Sumnjivo: preklapanje 0.43
Odgovori: Thailand; Egypten; Spanien; Marocko; Förenade arabemiraten; Mexiko; Indonesien; USA; Dominikanska republiken; Kanada; Tunisien; Kenya; Sri Lanka; Vietnam; Japan; Kuba; Maldiverna; Tanzania; Australien; Indien; Jordanien; Kap Verde 🚀; Gambia 🚀; Sydafrika; Nya Zeeland; Brasilien; Peru; Oman; Costa Rica; Filippinerna; Israel; Nepal