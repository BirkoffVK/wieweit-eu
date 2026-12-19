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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30102_01 – Nämn en stad i Europa eller Asien med mer än en miljon invånare.
Granice: Räknas är städer i Europa eller Asien med över en miljon invånare, även storstadsregioner; städer med en miljon eller färre räknas inte.
Sumnjivo: preklapanje 0.47
Odgovori: Moskva; London; Paris; Berlin; Madrid; Rom; Istanbul 🚀; Wien; Peking; Shanghai; Tokyo; Mumbai; Delhi; Seoul; Bangkok; Jakarta; Manila; Singapore; Hongkong; Sankt Petersburg; Barcelona; Hamburg; München; Milano; Neapel; Budapest; Warszawa; Bukarest; Kiev; Minsk; Lissabon; Aten; Belgrad; Prag; Köln; Amsterdam; Bryssel; Dublin; Ankara; Teheran; Bagdad; Riad; Dubai; Kairo; Kabul; Dhaka; Karachi; Lahore; Kalkutta; Chennai; Bengaluru; Hyderabad; Hanoi; Ho Chi Minh-staden; Kuala Lumpur; Taipei; Pyongyang; Guangzhou; Shenzhen; Chongqing 🚀; Tianjin; Chengdu; Xi'an; Hangzhou; Wuhan; Nanjing; Osaka; Yokohama; Nagoya; Sapporo; Busan; Taschkent; Almaty; Astana; Ulan Bator; Baku; Tbilisi; Jerevan; Charkiv; Odessa; Sofia; Novosibirsk; Jekaterinburg; Kazan; Nizjnij Novgorod; Samara; Ufa; Perm; Volgograd; Voronezj; Rostov vid Don; Tjeljabinsk; Omsk; Krasnojarsk; Lyon; Marseille; Toulouse; Lille; Manchester; Birmingham; Rotterdam; Antwerpen; Valencia; Sevilla; Turin; Stockholm; Köpenhamn; Helsingfors

### D30205_01 – Nämn en av Asiens längsta floder.
Granice: Floden ska helt eller delvis rinna genom Asien; floder som delas med Europa räknas, men Volga räknas inte eftersom den ligger helt i Europa.
Odgovori: Yangtze; Ganges; Huang He; Mekong; Indus; Brahmaputra; Tigris; Eufrat; Amur; Lena; Jenisej; Ob; Irtysh 🚀; Amu Darja; Syr Darja; Ural 🚀

### D30401_01 – Nämn en bergssjö i Norden eller Baltikum som man når till fots.
Granice: Sjöar högt uppe i fjäll eller berg som man når genom att vandra. Sjöar på låglandet, i städer och sjöar som bara nås med båt, bil eller flyg räknas inte.
Sumnjivo: malo odgovora (9)
Odgovori: Gjende; Bessvatnet; Sitojaure 🚀; Tjaktjajaure; Alesjaure; Álftavatn; Langisjór; Veiðivötn 🚀; Ljótipollur

### D30403_01 – Nämn en ö i ett hav som många semesterfirare från Norden eller Baltikum reser till.
Granice: Ön ska ligga i ett hav eller en havsdel, t.ex. Östersjön, Nordsjön, Medelhavet eller Atlanten, och vara ett känt resmål; öar i sjöar och älvar räknas inte.
Odgovori: Mallorca; Kreta; Rhodos; Korfu; Malta; Gotland; Bornholm; Öland; Teneriffa; Gran Canaria; Ibiza; Sicilien; Sardinien; Cypern; Santorini; Mykonos; Åland; Lanzarote; Fuerteventura; Madeira 🚀; Menorca; Kos; Kefalonia; Zakynthos; Capri; Saaremaa; Gozo; Krk; Hvar; Formentera 🚀; Samos; Lesbos; Djerba; Hiiumaa

### D30406_01 – Nämn en kanal i Norden eller Baltikum.
Granice: Räknas: konstgjorda vattenvägar med eget namn i ett land i regionen. Räknas inte: floder, sjöar, vikar och kanaler utanför regionen (t.ex. Kielkanalen).
Odgovori: Göta kanal; Trollhätte kanal 🚀; Saimaa kanal; Telemarkskanalen; Södertälje kanal; Strömsholmskanalen; Dalslands kanal; Christianshavns Kanal 🚀; Kinda kanal; Hjälmare kanal

### D30803_01 – Nämn ett djur som man ofta hittar i en trädgård i Norden eller Baltikum.
Granice: Insekter, spindlar, maskar, snäckor, groddjur, ödlor, fåglar och däggdjur som lever i eller regelbundet besöker en vanlig trädgård; inte tamdjur som hålls som husdjur och inte stora djur som älg eller björn.
Odgovori: Mask; Snigel; Nyckelpiga; Humla; Honungsbi; Fjäril; Kålfjäril; Myra; Spindel; Mullvad; Igelkott; Groda; Padda; Gräshoppa; Syrsa; Blodlus; Blomfluga; Trollslända 🚀; Kopparorm 🚀; Ödla; Fladdermus; Ekorre; Sparv; Rödhake; Koltrast; Talgoxe; Blåmes; Stare; Skata; Kråka; Mus; Myggor

### D30804_01 – Nämn ett dekorationsföremål som man hänger på väggen eller ställer fram som prydnad i hemmet.
Granice: Räknas: dekorativa föremål för hemmet. Räknas inte: möbler, textilier som mattor, gardiner och sängkläder, och vanlig belysning.
Odgovori: Tavla; Spegel; Vas; Ljusstake; Väggklocka; Fotoram; Affisch; Dala-häst 🚀; Rosemålad tallrik 🚀; Porslinsfigur; Glasskulptur; Makramé-vägghänge

### D31002_02 – Nämn en familjebil, kombi eller minibil (MPV) som är vanlig i Norden eller Baltikum.
Granice: Modellnamn med tillverkare (till exempel "Volvo V90") av kombi, familjebil eller minibil (MPV) som säljs i regionen; småbilar, SUV:ar och djurnamn räknas inte.
Odgovori: Volkswagen Passat; Skoda Octavia; Volvo V90; Ford Mondeo; Toyota Avensis 🚀; Renault Scénic; Opel Zafira; Ford Galaxy; Volkswagen Touran; Renault Espace 🚀; Seat Alhambra; Volkswagen Sharan; Dacia Logan MCV; Mercedes-Benz E-klass Kombi; Audi A4 Avant; BMW 5-serien Touring; Peugeot 308 SW; Kia Ceed Sportswagon

### D31006_01 – Nämn en butikskedja eller välkänd butik för elektronik och vitvaror i något land i Norden eller Baltikum.
Granice: Räknas: butikskedjor och kända butiker för elektronik och vitvaror, även nätbutiker, i vilket land som helst i regionen. Räknas inte: märken på produkterna och allmänna varuhus.
Odgovori: Elgiganten; Elkjøp; Gigantti 🚀; Clas Ohlson; Power; Expert; Kjell & Company; Komplett; Webhallen 🚀; Pigu

### D31303_01 – Nämn en tv-programledare från något land i Norden eller Baltikum.
Granice: Räknas personer som leder tv-program, nyhetssändningar eller quiz i tv i ett land i regionen; skådespelare, musiker och programnamn räknas inte.
Sumnjivo: malo odgovora (6)
Odgovori: Fredrik Skavlan; Harald Eia 🚀; Carina Bergfeldt 🚀; Robert Aschberg; Logi Bergmann; Marko Reikop

### D31405_01 – Nämn en opera av en tonsättare från Norden eller Baltikum.
Granice: Tonsättaren ska vara född i Norden eller Baltikum; man ska ange operans titel, inte tonsättarens namn, och musikaler och operetter räknas inte.
Sumnjivo: malo odgovora (9)
Odgovori: Maskarade; Drot og Marsk; Saul og David; Birutė; Uguns un nakts; Kronbruden; Juha; Estrella de Soria 🚀; Barbara von Tisenhusen 🚀

### D31406_01 – Nämn ett världskänt studioalbum av en internationell artist eller grupp.
Granice: Endast albumets titel räknas, inte artisten; singlar, EP-skivor och samlingsalbum räknas inte.
Odgovori: Thriller; Abbey Road; The Dark Side of the Moon; Nevermind; Back in Black; Rumours; Sgt. Pepper's Lonely Hearts Club Band; Let It Be; Purple Rain; Led Zeppelin IV; Born in the U.S.A.; Hotel California; The Wall; Appetite for Destruction; Bad; Off the Wall; Back to Black; 21; Brothers in Arms; Achtung Baby; OK Computer; Lemonade; Random Access Memories; Pet Sounds; Graceland; Born to Run; What's Going On; Exile on Main St.; Songs in the Key of Life; Meteora; Parachutes; Kind of Blue 🚀; Arrival 🚀

### D31506_01 – Nämn en tecknad figur från barnprogram som visades i minst två av regionens länder under 1970- till 2000-talet.
Granice: Gäller animerade figurer från barn-tv eller tecknade barnserier; figurer från filmer för vuxna, leksaker och tecknade serier utan tv-visning räknas inte.
Odgovori: Kalle Anka; Mickey Mouse; Tom; Jerry; Smurfarna; Mumintrollen; Bamse; Nalle Puh; Chip och Chap; Fred Flintstone; Ninja Turtles; Pikachu; Vovk 🚀; Tintin 🚀

### D31604_01 – Nämn ett internet- eller teknikföretag som grundades efter 1975 och är känt för tjänster, appar, spel eller teknik.
Granice: Företaget ska ha grundats efter 1975. Äldre bolag och rena hårdvarutillverkare räknas inte.
Odgovori: Google; Amazon; Netflix; Facebook; Spotify; Klarna; Skype; Rovio; Bolt; Uber; Airbnb; Booking.com; Zalando; Wolt; Supercell; Vinted; Truecaller; Opera 🚀; Mojang 🚀

### D31604_02 – Nämn ett programmeringsspråk.
Granice: Ett språk man skriver program i. Ramverk, bibliotek, programvara och märkspråk som HTML och CSS räknas inte.
Odgovori: Python; Java; JavaScript; C; C++; C#; PHP; Ruby; Swift; Kotlin; Go; Rust; TypeScript; Perl; R; Scala; Visual Basic; Dart; BASIC; Haskell; Lua; Pascal; COBOL; Fortran; Erlang; Elixir; Lisp; Prolog; Objective-C; Julia; Groovy; F#; Ada; Smalltalk; Clojure; Brainfuck 🚀; Whitespace 🚀

### D31904_01 – Nämn en friidrottsgren, till exempel löpning, hopp eller kast.
Granice: Räknas alla grenar i friidrott: banlöpning, hoppgrenar, kastgrenar, mångkamp och landsvägslöpning. Inte simning eller andra sporter.
Odgovori: 100 meter; 200 meter; 400 meter; 800 meter; 1500 meter; 5000 meter; 10 000 meter; Maraton; Halvmaraton; Häcklöpning; Hinderlöpning; Stafettlöpning; Längdhopp; Höjdhopp; Stavhopp; Tresteg 🚀; Kulstötning; Diskuskastning; Släggkastning 🚀; Spjutkastning; Tiokamp; Sjukamp; Gång; Terränglöpning; Landsvägslöpning

### D32005_01 – Nämn ett litet kryp som inte är insekt eller spindel men som lever under stenar, i lövhögar eller i gräset.
Granice: Räknas: fästingar, kvalster, mångfotingar, gråsuggor och liknande småkryp; insekter och spindlar räknas inte.
Sumnjivo: malo odgovora (6)
Odgovori: Gråsugga; Fästing; Tusenfoting 🚀; Stenkrypare; Kvalster; Pseudoskorpion 🚀

### D32103_01 – Nämn en giftig svamp som ofta förväxlas med en ätlig svamp.
Granice: Svampen ska vara giftig för människor och det ska finnas en vanlig ätlig svamp som den lätt kan förväxlas med; ätliga svampar och svampar som bara är oangenäma att äta räknas inte.
Sumnjivo: malo odgovora (5)
Odgovori: Grön flugsvamp; Vit flugsvamp; Falsk kantarell 🚀; Galenskivling 🚀; Svavelticka

### D32203_01 – Nämn ett mätinstrument eller en mätapparat som används för att mäta något, till exempel längd, temperatur, tid eller vikt.
Granice: Ett redskap eller en apparat som mäter en storhet. Själva måttenheterna (meter, grad, kilo) räknas inte, och inte heller mätningen eller storheten.
Odgovori: Termometer; Barometer; Våg; Linjal; Måttband; Kompass; Stoppur; Hastighetsmätare; Vägmätare; Blodtrycksmätare; Mätglas; Alkometer; Pulsmätare; Stegräknare; Voltmeter; Amperemeter; Multimeter; Skjutmått; Regnmätare; Elmätare; Vattenmätare; Gasmätare; Ekolod; Seismograf; Geigerräknare 🚀; Hygrometer; Mikrometer; Oscilloskop; Anemometer; Manometer; pH-mätare; Decibelmätare; Sextant 🚀; Lod; Teodolit; Hydrometer; Luxmeter

### D32401_01 – Nämn kända filosofer och essäister
Granice: Filosofer och essäister från alla tider och länder räknas; rena romanförfattare och poeter räknas bara om de är kända för filosofiska eller essäistiska verk.
Odgovori: Sokrates; Platon; Aristoteles; Epikuros; Seneca; Marcus Aurelius; Augustinus; Thomas av Aquino; Machiavelli; Montaigne; Erasmus av Rotterdam; Francis Bacon; Descartes; Pascal; Spinoza; Locke; Hobbes; Hume; Berkeley; Leibniz; Voltaire; Rousseau; Diderot; Montesquieu; Adam Smith; Kant; Hegel; Schopenhauer; Kierkegaard; Marx; John Stuart Mill; Nietzsche; Tocqueville; Emerson; Thoreau; Husserl; Heidegger; Wittgenstein; Sartre; Simone de Beauvoir; Camus; Hannah Arendt; Adorno; Habermas; Foucault; Deleuze; Popper; Bertrand Russell; Konfucius; Laozi; Swedenborg; Holberg; Arne Næss; Georg Henrik von Wright; Emmanuel Levinas 🚀; Isaiah Berlin 🚀