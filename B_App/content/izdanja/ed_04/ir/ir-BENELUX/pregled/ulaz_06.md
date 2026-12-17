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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1501_01 – Noem een rivier die in de les aardrijkskunde op school in Nederland, België of Luxemburg aan bod komt.
Granice: Rivieren van Europa of de wereld die leerlingen op school leren kennen; geen kanalen, beken of beeklopen.
Odgovori: Rijn; Maas; Schelde; Donau; Nijl; Amazone; Mississippi; Congo; Seine; Rhône; Loire; Wolga; Ganges; Elbe; Po; Niger; Eufraat; Tigris; Yangtze; Moezel; Weser; Oder; Ebro; Ural; Mekong; Indus; Zambezi; Murray 🚀; Ob 🚀; Tajo; Dnjepr; Don; Orinoco; Lena; Jenissej; Huang He

### K1502_01 – Name een materiaal of gereedschap dat je in de tekenles of knutselles op school gebruikt.
Granice: Alleen spullen voor tekenen, schilderen, knutselen of boetseren. Geen schooltassen, boeken of schriften. Pennen en potloden tellen alleen als ze voor kunst gebruikt worden.
Odgovori: Kwast; Waterverf; Kleurpotlood; Schaar; Lijm; Gom; Tekenblok; Viltstift; Wascrijt; Vingerverf; Klei; Karton; Bouwpapier; Liniaal; Acrylverf; Palet; Pastelkrijt; Tempera; Waterbakje; Houtskool 🚀; Passer 🚀; Gouache; Oliepastel; Aquarelpapier

### K1502_02 – Name iets anders dan schoolspullen dat kinderen dagelijks in hun schooltas meenemen.
Granice: Dagelijkse spullen die kinderen in de schooltas stoppen. Geen pennen, potloden, etuis, boeken of schriften. Gymkleding telt wel.
Odgovori: Brooddoos; Drinkfles; Telefoon; Sleutels; Gymtas; Gymschoenen; Portemonnee; Zakdoekje; Snoep; Koek; Blokfluit; Regenjas; Paraplu; Knuffel; Stickers; Koptelefoon; Pet; Zonnebril; Horloge; Pleister; Lader; Knikkers 🚀; Lipbalsem 🚀

### K1503_01 – Noem een bordspel dat je op een speelbord speelt met pionnen, stenen of andere speelstukken. Geen kaartspellen en geen videogames.
Granice: 
Odgovori: Monopoly; Ganzenbord; Stratego; Schaken; Dammen; Mens-erger-je-niet; Scrabble; Risico; Trivial Pursuit; Cluedo; Vier op een rij; Backgammon; Kolonisten van Catan; Halma 🚀; Go 🚀

### K1503_02 – Noem een klassieke videogame, spelcomputer of bekend personage uit de videogamewereld die populair was in je jeugd. Geen moderne games na ongeveer 2005.
Granice: 
Sumnjivo: preklapanje 0.36
Odgovori: Super Mario Bros.; Pac-Man; Tetris; Game Boy; PlayStation; Nintendo Entertainment System; Donkey Kong; Sonic the Hedgehog; Sega Mega Drive; Commodore 64; Space Invaders; Lara Croft; Atari 2600 🚀; Frogger 🚀

### K1504_01 – Noem een elektronisch speelgoed of handheld gadget uit je jeugd dat op batterijen of elektronica werkte.
Granice: Telt: speelgoed of handheld gadget met batterijen of elektronica uit de kindertijd. Telt niet: smartphone, tablet, computer of speelgoed zonder stroom.
Odgovori: Game Boy; Tamagotchi; Furby; Walkman; Discman; Simon; Operation; RC-auto; Nintendo DS; Game & Watch; Digivice; Game Boy Advance; Speelgoedtelefoon; Speak & Spell 🚀; Tiger Electronics handheld 🚀

### K1505_01 – Noem een niet-alcoholische drank die kinderen meenemen of kopen op school.
Granice: Alleen niet-alcoholische dranken die kinderen op school drinken of meenemen, ook als drinkpakje of flesje; geen alcohol, geen warme dranken zoals koffie of thee, en geen algemene containers zoals bidon of thermosfles.
Sumnjivo: preklapanje 0.33
Odgovori: Melk; Chocomel; Water; Capri-Sun; Appelsap; Sinaasappelsap; Drinkyoghurt; Fristi; Yakult; Ice Tea; Fanta; Limonade; Cola; Sprite; Smoothie; Druivensap; Oasis; Spa; Chaudfontaine; Karnemelk 🚀; AA-drink 🚀

### K1506_01 – Noem een sport-verzamelplaatjes- of ruilkaartenserie uit je kindertijd (jaren 70 tot 2000) die in minstens twee van de drie landen Nederland, België en Luxemburg verkocht en geruild werd.
Granice: Telt alleen sportplaatjes of sportkaarten met spelers, teams of clubs; geen snoepfiguurtjes, stripkaarten of speelgoedverzamelingen.
Sumnjivo: malo odgovora (5)
Odgovori: Panini WK-album; Panini EK-album; Panini voetbalplaatjes; Panini Italia '90 🚀; Topps Match Attax 🚀

### K1601_01 – Name een smartphonemerk dat in België, Luxemburg of Nederland verkocht wordt of werd.
Granice: Telefoonfabrikanten, huidig of vroeger; geen modelnamen, geen tabletmerken.
Sumnjivo: preklapanje 0.33
Odgovori: Apple; Samsung; Huawei; Xiaomi; Sony; Nokia; Motorola; Google; Microsoft; BlackBerry; HTC; LG; OnePlus; Oppo; Asus; Fairphone 🚀; Nothing 🚀; Honor; Vivo; Realme; Alcatel

### K1601_02 – Name een app voor mobiel betalen of mobiel bankieren die in België, Luxemburg of Nederland gebruikt wordt.
Granice: App van een bank of betaaldienst; geen bankinstellingen zelf en geen betaalpassen.
Odgovori: Tikkie; PayPal; Bancontact; Apple Pay; Google Pay; ING Mobile; ABN AMRO app; Rabobank app; KBC Mobile; Belfius Mobile; Payconiq; Wero; Revolut; bunq; Argenta; Knab 🚀; Triodos 🚀

### K1603_02 – Noem een videogametitel die in de Benelux bekend is.
Granice: Elk tijdperk telt. Geen personages, geen consoles en geen bedrijven.
Sumnjivo: preklapanje 0.43
Odgovori: Super Mario Bros.; Tetris; Pac-Man; Minecraft; Fortnite; Pokémon Rood en Blauw; Candy Crush Saga; Angry Birds; FIFA; The Legend of Zelda; Grand Theft Auto; Call of Duty; Donkey Kong; Space Invaders; Pong; Super Mario Kart; Sonic the Hedgehog; Roblox; Wii Sports; Halo; Skyrim; Among Us; Untitled Goose Game 🚀; Goat Simulator 🚀

### K1604_01 – Noem een computerprogramma dat bijna iedereen in België, Luxemburg of Nederland wel eens heeft gebruikt.
Granice: Alleen programma's die op een computer of laptop draaien; geen websites, geen apps voor telefoon, geen computermerken.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Microsoft Outlook; Windows; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Paint; Kladblok; Windows Verkenner; Mijnenveger 🚀; Patience 🚀; Adobe Acrobat Reader; VLC media player; Windows Media Player; Adobe Photoshop; Skype; Zoom; Microsoft Teams; Spotify; Apple Safari; Mozilla Thunderbird; Opera

### K1605_01 – Noem een tv-serie die in België, Luxemburg en Nederland bekend is.
Granice: Alleen titels van televisieseries, geen films; de serie moet in alle drie landen bekend zijn.
Odgovori: Friends; Game of Thrones; Stranger Things; Breaking Bad; The Office; Grey's Anatomy; La Casa de Papel; Baantjer; Flikken Maastricht; Thuis; Flikken Gent; Wittekerke 🚀; Sesamstraat 🚀

### K1605_02 – Noem een televisiezender of omroep uit België, Luxemburg of Nederland.
Granice: Alleen namen van televisiezenders of omroepen; geen radiozenders en geen streamingdiensten.
Odgovori: NPO 1; NPO 2; NPO 3; RTL 4; RTL 5; SBS6; Net5; Één; Canvas; Ketnet; VTM; Vier; Vijf; La Une; La Deux; RTL Télé Lëtzebuerg 🚀; Omroep Max 🚀

### K1606_01 – Noem een bekende vorm van online oplichting of cyberaanval die in België, Luxemburg of Nederland voorkomt.
Granice: Alleen benoemde vormen van oplichting of aanvallen (bv. phishing, ransomware), geen algemene termen als 'hacken', 'virus' of 'internetcriminaliteit' zonder specificatie; geen namen van individuele oplichters of bedrijven.
Odgovori: Phishing; Malware; Ransomware; Trojan; Identiteitsfraude; Romancescam; Nep-politiebelfraude; Beleggingsfraude; Skimming; Nepwebshop; Voorschotfraude; Smishing; Vishing; CEO-fraude; Sextortion; DDoS-aanval; Spyware; Typosquatting 🚀; Botnet; Keylogger; Man-in-the-middle; Prinsenfraude 🚀

### K1701_01 – Name een winteractiviteit buiten die mensen in België, Nederland of Luxemburg graag doen.
Granice: Activiteiten buiten bij koud weer, vorst of sneeuw, zoals sport of vrije tijd; geen binnenactiviteiten zoals zwemmen in een overdekt bad of winkelen.
Sumnjivo: malo odgovora (8)
Odgovori: Schaatsen; Sleeën; Sneeuwballen gooien; Langlaufen; Skiën; Wandelen in de sneeuw; Ijszeilen 🚀; Sneeuwschoenlopen 🚀

### K1702_01 – Name een verkleedkostuum of figuur die mensen dragen tijdens carnaval of een verkleedfeest in België, Nederland of Luxemburg.
Granice: Kostuums, figuren en personages (ook uit strips of film); geen plaatsnamen, geen carnavalsgroepen, geen prinsentitels en geen gewone kleding zonder verkleedidee.
Odgovori: Clown; Heks; Piraat; Cowboy; Superheld; Indiaan; Matroos; Harlekijn; Pierrot; Zorro; Dracula; Smurf; Kuifje 🚀; Gilles 🚀

### K1703_01 – Name een klus die je in het voorjaar in de tuin of op het land doet.
Granice: Werkzaamheden in tuin of op land tussen maart en juni (zaaien, planten, snoeien, wieden, bemesten, maaien); geen gereedschappen, geen plaatsen, geen klussen die alleen in de herfst of winter horen.
Odgovori: zaaien; planten; snoeien; gazon maaien; onkruid wieden; bemesten; harken; compost uitstrooien; grond omspitten; schoffelen; mulchen; ploegen; heggen knippen; eggen; kalken; mest uitrijden; bieten zaaien; dahlia's planten; vertikuteren; vijver schoonmaken; schapen scheren 🚀; uien zetten 🚀

### K1703_02 – Name een zoet gebak of snoepje dat typisch met Pasen gegeten of gegeven wordt.
Granice: Zoete gebakken of snoep die traditioneel of typisch bij Pasen horen in België, Luxemburg of Nederland; geen gewone koekjes of taarten zonder paasrelatie, geen merknamen.
Sumnjivo: malo odgovora (7)
Odgovori: chocolade paasei; chocolade paashaas; paasbrood; marsepeinen paashaas; paaseitjes; marshmallow kuikentjes 🚀; marsepeinen paaseieren 🚀

### K1704_01 – Name een typische manier om een wettelijke feestdag in Nederland, België of Luxemburg door te brengen met vrije-tijdsactiviteiten.
Granice: Alleen ontspannings- of vrijetijdsactiviteiten die mensen op een vrije feestdag doen; geen werk, geen feestdagen zelf en geen vakantiereizen.
Odgovori: uitslapen; wandelen; fietsen; familiebezoek; barbecue; op het terras zitten; koffie drinken met vrienden; uit eten gaan; winkelen; kermis bezoeken; naar het strand gaan; museum bezoeken; picknicken; zwemmen; film kijken; spelletjes spelen; naar een voetbalwedstrijd kijken; sporten; naar een festival gaan; klaverjassen; tuinieren; vlooienmarkt bezoeken; bierfestival bezoeken; stadswandeling maken; ballonvaart maken 🚀; kanovaren 🚀