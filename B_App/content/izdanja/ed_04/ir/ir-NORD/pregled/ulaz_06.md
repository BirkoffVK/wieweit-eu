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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1403_01 – Nämn en dansstil som är känd i Norden eller Baltikum.
Granice: Gäller dansstilar (sällskapsdans, folkdans, klubb- eller scendans) som dansas i flera länder i regionen; inga musikgenrer och inga enskilda koreografier.
Odgovori: Vals; Tango; Foxtrott; Polka; Rumba; Cha-cha-cha; Samba; Salsa; Schottis; Hambo; Polska; Gammeldans; Jive; Hiphop-dans; Breakdance; Masurka; Kadrilj; Suktinis 🚀; Reinlender 🚀

### K1404_01 – Nämn en sak som många tar med sig till en utomhusfestival i Norden eller Baltikum, till exempel till campingen eller i väskan.
Granice: Föremål för camping, kläder eller utrustning för utomhusevent. Inte mat, dryck, biljetter eller produktmärken.
Sumnjivo: preklapanje 0.39
Odgovori: tält; sovsäck; liggunderlag; regnjacka; gummistövlar; solkräm; solglasögon; hatt; ryggsäck; vattenflaska; powerbank; pannlampa; myggspray; toalettpapper; fleecetröja; flip-flops; hängmatta 🚀; öronproppar 🚀

### K1405_01 – Nämn en operasångare från Norden eller Baltikum.
Granice: Sångare som har gjort en större karriär på operascener, från valfri tid. Inte pop-, musikal- eller körsångare.
Odgovori: Jussi Björling; Birgit Nilsson; Jenny Lind; Kirsten Flagstad; Karita Mattila; Elīna Garanča; Anne Sofie von Otter; Lauritz Melchior 🚀; Christina Nilsson; Elisabeth Söderström; Nicolai Gedda; Martti Talvela; Violeta Urmana; Kristján Jóhannsson; Garðar Thór Cortes; Kim Borg 🚀; Virgilijus Noreika; Georg Ots; Monica Groop; Jorma Hynninen; Inga Nielsen; Ain Anger; Aulikki Rautawaara; Aage Haugland

### K1406_01 – Nämn en musiker som dog i 20- eller 30-årsåldern och som är känd i hela Norden och Baltikum.
Granice: Personen ska ha dött mellan 20 och 39 års ålder. Artisten ska vara allmänt känd i regionen, inte bara i ett land. Dödsorsak och år spelar ingen roll.
Odgovori: Kurt Cobain; Jimi Hendrix; Jim Morrison; Janis Joplin; Amy Winehouse; Bob Marley; Tupac Shakur; Sid Vicious; Avicii; Ian Curtis; Notorious B.I.G.; Layne Staley; Brian Jones; Jeff Buckley; Karen Carpenter; Otis Redding; Mac Miller; Nick Drake 🚀; Gram Parsons 🚀

### K1501_01 – Nämn en känd vetenskapsman eller uppfinnare som tas upp på lektionerna i skolan.
Granice: Verkliga personer av valfri nationalitet som nämns i undervisningen i regionen; inga fiktiva personer, inga företag, inga platser.
Odgovori: Albert Einstein; Isaac Newton; Marie Curie; Charles Darwin; Galileo Galilei; Leonardo da Vinci; Thomas Edison; Nikola Tesla; Alfred Nobel; Louis Pasteur; Gregor Mendel; Dmitrij Mendelejev; Nicolaus Copernicus; Anders Celsius; Carl von Linné; Niels Bohr; Hans Christian Ørsted; Ole Rømer 🚀; Michael Faraday; Alessandro Volta; Wilhelm Conrad Röntgen; Pythagoras; Arkimedes; Johannes Gutenberg; Ada Lovelace; Lise Meitner 🚀; Blaise Pascal; Alexander Graham Bell; Rudolf Diesel; Mikhail Lomonosov; Svante Arrhenius

### K1502_01 – Nämn något som en elev brukar ha i gympapåsen till idrottslektionen.
Granice: Gäller saker som används eller behövs på skolans idrottslektion, t.ex. kläder, skor och hygienartiklar. Vanliga vardagskläder utanför lektionen räknas inte.
Odgovori: Gympaskor; T-shirt; Shorts; Handduk; Strumpor; Deodorant; Vattenflaska; Hårsnodd; Träningsbyxor 🚀; Sportbh; Kam; Schampo; Luvtröja; Plåster 🚀

### K1502_02 – Nämn något annat än skrivdon som barn brukar ha med sig i skolväskan.
Granice: Gäller vardagliga saker som mat, dryck, telefon eller nycklar. Pennor, pennalhus, suddgummin, linjaler och andra skrivredskap räknas inte.
Sumnjivo: preklapanje 0.33
Odgovori: Matlåda; Frukt; Smörgås; Vattenflaska; Mobiltelefon; Nycklar; Plånbok; Hörlurar; Läsbok; Mössa; Vantar; Paraply; Surfplatta; Pokémonkort 🚀; Rubiks kub 🚀

### K1503_01 – Nämn ett klassiskt tv-spel, en spelkonsol eller en spelfigur som barn i Norden och Baltikum spelade med på 1980- och 1990-talet.
Granice: Tv- eller datorspel och spelkonsoler som var populära bland barn på 1980- och 1990-talet; inte kort- eller brädspel och inte nyare spel från efter 2005.
Odgovori: Super Mario; Tetris; Pac-Man; Donkey Kong; Sonic; Pokémon; Game Boy; Nintendo 64; Super Nintendo; Sega Mega Drive; PlayStation; Commodore 64; ZX Spectrum; Atari 2600; Nintendo Entertainment System; Mario Kart; The Legend of Zelda; Crash Bandicoot; Space Invaders; Lemmings; Doom; Mortal Kombat; The Sims; Street Fighter II; Frogger; Snake (på Nokia-telefoner) 🚀; Alex Kidd 🚀

### K1503_02 – Nämn ett brädspel som spelas på en spelplan med brickor eller pjäser och som man känner till i Norden och Baltikum.
Granice: Spel på en spelplan med brickor eller pjäser; inte kortspel, datorspel eller spel som bara använder tärningar.
Odgovori: Schack; Monopol; Ludo; Damspel; Backgammon; Trivial Pursuit; Cluedo; Risk; Stratego; Othello; Carcassonne; Catan; Ticket to Ride; Labyrint 🚀; Scotland Yard 🚀

### K1504_01 – Nämn ett gosedjur eller en mjukisfigur (djur eller känd figur som finns som stoppad leksak) som barn i Norden eller Baltikum ofta hade.
Granice: Räknas: djur eller figurer av tyg eller stoppat material, även som gosedjur av känd figur. Räknas inte: leksaker i trä, utomhusleksaker, dockor utan djurform, märkesnamn på leksaksföretag.
Sumnjivo: preklapanje 0.31
Odgovori: Nalle; Kanin; Katt; Hund; Elefant; Mumin; Uggla; Pingvin; Älg; Ren; Igelkott; Tomte 🚀; Lemen 🚀

### K1506_01 – Nämn ett klistermärkesalbum eller ett kortspel med sportmotiv som barn i minst två av regionens länder samlade och bytte under 1970- till 2000-talet.
Granice: Räknas: samlarbilder eller kort med sportmotiv (t.ex. fotboll, ishockey) som såldes i minst två av regionens länder. Räknas inte: vanliga sportleksaker, sportspel utan samlarinslag och kort utan sportmotiv.
Sumnjivo: malo odgovora (5)
Odgovori: Panini; Topps; Upper Deck; Semic 🚀; Pro Set 🚀

### K1601_01 – Name smartphone-tillverkare som säljs i Norden och Baltikum.
Granice: Tillverkare av mobiltelefoner, nuvarande eller tidigare; inte enskilda modellnamn och inte teleoperatörer.
Sumnjivo: preklapanje 0.37
Odgovori: Apple; Samsung; Nokia; Sony; Huawei; Xiaomi; Motorola; Google; OnePlus 🚀; Oppo; Asus; Lenovo; LG; BlackBerry; Sony Ericsson; Ericsson; HTC; Vivo; Realme; Honor; Nothing; Microsoft; Alcatel; Doro; Gigaset; ZTE; TCL; Siemens 🚀; Palm; Wiko; Blackview; Ulefone; Sharp

### K1603_02 – Nämn ett datorspel eller tv-spel som släpptes 2001 eller senare.
Granice: Titel på ett spel släppt 2001 eller senare; inga spelfigurer.
Odgovori: Minecraft; Fortnite; FIFA; Call of Duty; Grand Theft Auto V; Candy Crush; Angry Birds 🚀; World of Warcraft; League of Legends; Clash of Clans; Roblox; Among Us; Valheim 🚀

### K1604_01 – Nämn ett datorprogram som många i Norden och Baltikum har använt.
Granice: Program som installeras på datorn; webbsidor, mobilappar, spel och operativsystem räknas inte.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Microsoft Outlook; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Opera; Safari; Adobe Acrobat Reader; Adobe Photoshop; Skype; Microsoft Teams; Zoom; VLC media player; Anteckningsblock 🚀; Microsoft Paint 🚀; LibreOffice; Apache OpenOffice; Thunderbird; 7-Zip; Avast; Norton; Winamp; Utforskaren

### K1605_02 – Nämn en tv-kanal eller ett tv-bolag från Norden eller Baltikum.
Granice: Namn på tv-kanaler eller tv-bolag från länderna i regionen; inga radiokanaler, inga streamingtjänster och inga enskilda program.
Odgovori: SVT; NRK; DR; Yle; TV4; TV2; ERR; LRT; LTV; RÚV 🚀; MTV3; TV3; Kanal 5; Viasat; Nelonen 🚀

### K1606_01 – Nämn en typ av nätbedrägeri eller cyberattack som är vanlig i Norden och Baltikum.
Granice: Namngiven metod för bedrägeri eller attack; inte enskilda företag, varumärken, personer eller konkreta händelser.
Odgovori: nätfiske; utpressningsvirus; skadlig kod; trojan; DDoS-attack; skräppost; identitetsstöld; romansbedrägeri; investeringsbedrägeri; förskottsbedrägeri 🚀; fakturabedrägeri; supportbedrägeri; smishing; vishing; spionprogram; botnät 🚀; kreditkortsbedrägeri; SIM-kortsbyte; man-in-the-middle; lösenordsgissning; nyckelloggare; skimming; pharming

### K1701_01 – Nämn en vara som inte är mat eller dryck och som säljs på julmarknader i Norden eller Baltikum.
Granice: Hantverk, present eller julpynt, t.ex. ljusstakar, vantar eller smycken; ingen mat eller dryck; inga figurer eller symboler (tomtar, julbockar, stjärnor som symbol).
Odgovori: Julkulor; Ljusstakar; Ljus; Vantar; Adventskransar; Keramik; Smycken; Träleksaker; Yllesockor; Julkort; Papperstjärnor; Tavlor; Bärnstenssmycken 🚀; Duodji 🚀

### K1702_01 – Nämn en utklädnad eller figur som man kan klä ut sig till på karneval eller maskerad i Norden eller Baltikum.
Granice: Gäller själva dräkten eller karaktären, inte festen i sig, vanliga kläder eller bara masker.
Odgovori: Clown; Pirat; Häxa; Spöke; Cowboy; Superhjälte; Prinsessa; Vampyr; Skelett; Zombie; Harlekin; Pierrot; Colombina; Zorro; Viking; Troll; Ninja; Pippi Långstrump; Mumin 🚀; Tomte 🚀

### K1702_02 – Nämn en lek, tävling eller ett stånd som brukar finnas på en byfest eller lokal marknad i Norden eller Baltikum.
Granice: Gäller lekar, tävlingar och stånd på en lokal fest, inte själva festen och inte ren mat eller dryck.
Odgovori: Lotteri; Tombola; Dragkamp; Sackloppning; Ringkastning; Karusell; Ponnyridning; Ansiktsmålning; Pilkastning; Skjutbana; Bingo; Skattjakt; Fiskdamm; Pinata; Kubb 🚀; Hästskokastning 🚀

### K1703_01 – Name söta saker och bakverk som görs särskilt till påsk i Norden eller Baltikum.
Granice: Godis, bakverk och efterrätter som tillverkas speciellt till påsk. Inte vanlig påskmat som lamm, ägg och sill, och inte påskris eller dekorationer.
Sumnjivo: malo odgovora (8)
Odgovori: Chokladägg; Chokladkanin; Påskkyckling; Marsipanlamm 🚀; Mämmi 🚀; Pashka; Kulich; Paasikas