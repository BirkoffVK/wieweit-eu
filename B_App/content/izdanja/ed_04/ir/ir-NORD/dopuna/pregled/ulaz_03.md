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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1104_01 – Nämn en aktivitet som människor i Norden eller Baltikum gör för att koppla av och minska stressen.
Granice: Räknas är en vardaglig aktivitet för avkoppling eller lugn, till exempel något man gör ensam eller tillsammans på fritiden. Tävlingsidrott, mediciner och växter räknas inte.
Odgovori: Bastu; Läsa en bok; Friluftsliv; Hygge; Yoga; Meditation; Plocka svamp; Badning i sjön; Fiske; Lyssna på musik; Lägga pussel; Sjunga i kör 🚀; Paddla kanot; Stickning 🚀

### D1202_01 – Nämn ett plagg för överkroppen.
Granice: Tröjor, skjortor, t-shirts, blusar och toppar som man bär ovanpå kroppen, från halsen till midjan; inte jackor, byxor, kjolar eller underkläder.
Sumnjivo: preklapanje 0.30
Odgovori: T-shirt; Skjorta; Tröja; Blus; Linne; Sweatshirt; Pikétröja 🚀; Tunika 🚀; Top; Hoodie

### D1204_01 – Nämn ett klädmärke eller klädföretag med ursprung i ett av länderna i Norden eller Baltikum.
Granice: Räknas: märken eller tillverkare av kläder, även sport- och friluftskläder, med ursprung i ett av regionens länder. Räknas inte: skor, smycken, väskor och märkesfria butiker.
Odgovori: H&M; Fjällräven; Marimekko; Helly Hansen; Lindex; Gina Tricot; Jack & Jones; Vero Moda; Hummel; Bik Bok; Norrøna; 66°North; Reima; Peak Performance; Houdini; Nudie Jeans; Acne Studios; Filippa K; Bestseller; Dressmann; KappAhl; Ganni; Tiger of Sweden; Odd Molly; Weekday; Bergans; Haglöfs; Rains; Samsøe Samsøe; Wood Wood; Halti; Devold; Dale of Norway; Moods of Norway; Ulvang; Cubus; Cintamani; Geysir; Ivo Nikkolo; Cheap Monday; Røros Tweed 🚀; Audimas 🚀

### D1205_01 – Nämn en ädelsten som används i smycken.
Granice: Ädelstenar och halvädelstenar (även bärnsten) som används i smycken; inte metaller, inte pärlor och inte färgnamn utan sten.
Odgovori: diamant; rubin; safir; smaragd; ametist; topas; granat; opal; turkos; akvamarin; citrin; jade; lapis lazuli; onyx; agat; månsten; bergkristall; peridot; tanzanit 🚀; bärnsten 🚀; jaspis; aventurin; malakit

### D1303_01 – Nämn en tv-såpa eller telenovela som har visats i tv i Norden eller Baltikum.
Granice: Långlivade dagliga eller veckovisa dramaserier som har visats i minst ett land i regionen; inga quiz- eller underhållningsprogram och inga enstaka miniserier.
Sumnjivo: malo odgovora (5)
Odgovori: Dallas; Dynasty; Matador; Salatut elämät 🚀; Rederiet 🚀

### D1305_01 – Nämn en låt som blev känd genom en film.
Granice: Räknas: sånger som ingår i en film och blev stora tack vare den. Räknas inte: låtar som blev hits utan filmen, eller instrumental filmmusik utan sång.
Odgovori: Over the Rainbow; Let It Go; Hakuna Matata; My Heart Will Go On; Moon River; Stayin' Alive; Singin' in the Rain; I Will Always Love You; Can You Feel the Love Tonight; Eye of the Tiger 🚀; Ghostbusters 🚀; Mrs. Robinson; Take My Breath Away; Under the Sea; What a Feeling

### D1401_01 – Nämn ett rockband som är känt i Norden och Baltikum.
Granice: Endast grupper räknas, inga soloartister; band från vilket land som helst i världen räknas, även band från regionen.
Odgovori: Queen; The Beatles; Led Zeppelin; The Rolling Stones; AC/DC; Pink Floyd; U2; Metallica; Guns N' Roses; Nirvana; Deep Purple; Scorpions; Iron Maiden; Bon Jovi; Kiss; Rammstein; Red Hot Chili Peppers; Radiohead; Oasis; Green Day; Linkin Park; The Doors; Eagles; Dire Straits; Foo Fighters; Europe; Muse; Pearl Jam; Motörhead; Ramones; Sex Pistols; The Clash; The Cure; Blur; Arctic Monkeys; Status Quo 🚀; Mudhoney 🚀

### D1404_01 – Nämn en artist eller gatuartist som man kan se på cirkus eller på gatan i Norden eller Baltikum.
Granice: Artister och akter från cirkus eller gatuframträdanden. Musikgrupper, teaterpjäser och musikfestivaler räknas inte.
Odgovori: Jonglör; Clown; Eldslukare; Akrobat; Mim; Trapetsartist; Linjedansare; Magiker; Gatumusikant; Buktalare; Ballongkonstnär; Knivkastare; Stiltgångare; Djurtämjare; Kontorsionist; Enhjuling 🚀; Levande staty 🚀

### D1501_01 – Nämn en känd målare vars tavlor man lär sig om på bild- eller konstlektionerna i skolan.
Granice: Endast personer som målat tavlor (olja, akvarell, fresk o.liknande); inga skulptörer eller arkitekter; alla nationaliteter och epoker räknas.
Odgovori: Leonardo da Vinci; Vincent van Gogh; Pablo Picasso; Claude Monet; Rembrandt van Rijn; Edvard Munch; Salvador Dalí; Johannes Vermeer; Gustav Klimt; Frida Kahlo; Henri Matisse; Paul Cézanne; Pierre-Auguste Renoir; Edgar Degas; Carl Larsson; Akseli Gallen-Kallela; Anders Zorn; Vilhelm Hammershøi 🚀; Theodor Kittelsen 🚀; Mikalojus Čiurlionis; Helene Schjerfbeck; Albert Edelfelt; Hugo Simberg; Peder Severin Krøyer; Christen Købke; Bruno Liljefors; Ernst Josephson; Harald Sohlberg; Jóhannes Kjarval; Erró; Sámal Joensen-Mikines; Janis Rozentāls; Johann Köler; Konrad Mägi; Wassily Kandinsky; Kazimir Malevich; Piet Mondrian; Jackson Pollock; Andy Warhol; Francisco Goya; Diego Velázquez; El Greco; Leonardo's samtida Raffael; Sandro Botticelli; Caravaggio; Albrecht Dürer; J. M. W. Turner; John Constable; Ilja Repin; Ivan Aivazovsky

### D1502_01 – Nämn ett material eller verktyg som används på bildlektionen i skolan.
Granice: Vanliga saker från skolans bildundervisning; inte färdiga konstverk, ämnesnamn eller märkesnamn.
Odgovori: Akvarellfärg; Tempera; Akrylfärg; Oljefärg; Pastellkrita; Vaxkrita; Kol; Pensel; Palett; Färgpenna; Tuschpenna; Blyertspenna; Sudd; Lim; Sax; Papper; Kartong; Lera; Gips; Staffli; Linoleumplatta 🚀; Karvjärn 🚀

### D1502_02 – Nämn ett märke på skolväskor eller ryggsäckar.
Granice: Riktiga märken som säljs i Norden eller Baltikum; inte modellnamn, butiker eller vanliga ord som "ryggsäck" eller "skolväska".
Odgovori: Fjällräven; Eastpak; Nike; Adidas; Puma; JanSport; Herlitz; Kipling; Thule; Bergans 🚀; Ergobag; Deuter; Haglöfs; Samsonite; Jack Wolfskin; Vaude 🚀; Tatonka; Osprey

### D1504_01 – Nämn ett leksaksfordon som barn i Norden och Baltikum lekte med.
Granice: Räknas: leksaksbilar, leksakståg, leksakflygplan och liknande leksaksfordon, både som typ (t.ex. brandbil) och som märke (t.ex. Matchbox); inte riktiga fordon eller bilar från filmer.
Odgovori: Leksaksbil; Tåg; Lastbil; Brandbil; Polisbil; Ambulans; Traktor; Flygplan; Helikopter; Trehjuling; Pedalbil; Brio; Märklin; Matchbox; Hot Wheels; Corgi; Dinky Toys; Majorette; Siku 🚀; Tekno 🚀

### D1504_02 – Nämn en elektronisk leksak eller pryl från barndomen som många i Norden och Baltikum hade.
Granice: Räknas: batteridrivna eller elektroniska leksaker och handhållna prylar från barndomen; inte datorer, mobiltelefoner eller leksaker utan el.
Odgovori: Tamagotchi; Game Boy; Furby; Walkman; Discman; Game & Watch; Digitalklocka; Simon 🚀; Speak & Spell 🚀; Nintendo DS

### D1505_01 – Nämn ett salt mellanmål som barn äter på skolraster i Norden eller Baltikum.
Granice: Räknas: salta eller sprö snacks, nötter och grönsaker som äts som mellanmål; räknas inte: sötsaker, smörgåsar, bröd och frukt.
Sumnjivo: preklapanje 0.40
Odgovori: Chips; Popcorn; Jordnötter; Ostbågar; Nachos; Morotsstavar; Salta pinnar; Kräkor; Renskav 🚀; Torkad fisk 🚀

### D1505_02 – Nämn en alkoholfri dryck som barn tar med sig eller köper i skolan i Norden eller Baltikum.
Granice: Räknas: alkoholfria drycker som barn dricker i skolan eller har i matsäcken; räknas inte: kaffe, alkohol och drycker som bara används i matlagning.
Sumnjivo: preklapanje 0.40
Odgovori: Mjölk; Vatten; Juice; Läsk; Saft; Kakaomjölk; Ice tea; Smoothie; Kefir 🚀; Lingonsaft 🚀

### D1506_02 – Nämn något som barn brukar göra under sommarlovet.
Granice: Aktiviteter som barn ägnar sig åt under skolans sommarlov, utomhus eller hemma. Sommarjobb, vuxnas semesterresor och organiserade tävlingar på elitnivå räknas inte.
Odgovori: Bada; Simma; Cykla; Fiska; Bygga sandslott 🚀; Plocka bär; Plocka svamp; Bygga kojor; Spela fotboll; Tälta; Åka på sommarläger; Klättra i träd; Leka med vattenballonger 🚀; Rida; Vandra; Paddla kanot

### D1703_01 – Nämn sysslor i trädgården eller på gården som man gör på våren i Norden eller Baltikum.
Granice: Arbeten i trädgård, odling eller på åker och gård under våren; inte vinter- eller höstarbete och inte djur.
Odgovori: Så; Plantera potatis; Plöja; Harva; Gödsla; Beskära träd och buskar; Rensa ogräs; Kratta bort löv; Plantera ut plantor; Så morötter; Plantera sommarblommor; Vattna; Förodla tomater 🚀; Lufta växthuset; Täcka plantorna mot frost; Ta ut krukväxter; Sopa bort vintersmuts 🚀; Vårgödsla gräsmattan; Ympa frukträd; Dela perenner; Sätta sättlök; Köra ut stallgödsel; Lägga ut kompost; Dela rabarberrötter

### D1704_01 – Nämn en typisk fritidsaktivitet som folk i Norden eller Baltikum ägnar sig åt på en helgdag.
Granice: Gäller aktiviteter på fritiden som man gör när man är ledig; arbete, shopping och resor i arbetet räknas inte.
Sumnjivo: preklapanje 0.38
Odgovori: Grilla; Vandra; Bastu; Plocka svamp; Plocka bär; Fiska; Bada; Cykla; Picknick; Åka till sommarstugan; Umgås med familjen; Besöka släktingar; Sova ut; Åka skidor; Åka skridskor; Segla; Spela mölkky 🚀; Bada i isvak 🚀

### D1706_01 – Nämn en gröda som odlas på åkrar eller i frukthagar i Norden eller Baltikum och skördas på sommaren eller hösten.
Granice: Växter för människor eller foder som odlas på åker eller i frukthage och skördas sommar eller höst; inte färdiga rätter, konserver, vilda växter eller djur.
Odgovori: Potatis; Havre; Vete; Råg; Korn; Äpple; Päron; Plommon; Körsbär; Jordgubbar; Morötter; Rödbetor; Kålrot; Vitkål; Lök; Raps; Sockerbetor 🚀; Majs; Ärter; Timotej; Lin 🚀

### D1801_01 – Nämn utländska fotbollsklubbar där kända spelare från Norden eller Baltikum har spelat.
Granice: Klubben ska ligga i ett annat land än spelarens hemland. Klubbar i samma land som spelarens hemland räknas inte, även om de ligger utomlands för andra spelare.
Odgovori: Ajax; Barcelona; Real Madrid; Manchester United; Liverpool; Juventus; Inter; AC Milan; Paris Saint-Germain; Arsenal; Chelsea; Tottenham Hotspur; Manchester City; Borussia Dortmund; Celtic; Feyenoord; Everton; Aston Villa; Sporting CP; Parma; Bolton Wanderers; Norwich City; LA Galaxy 🚀; Swansea City 🚀