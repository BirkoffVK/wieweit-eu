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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1502_01 – Name materijal ili pribor koji se koristi na satu likovne kulture.
Granice: Samo materijali i pribor za slikanje, crtanje i izradu radova; ne olovke ni bojice iz pernice, ne alati za tehniku.
Odgovori: Tempere; Kist; Plastelin; Akvarel boje; Papir za crtanje; Ljepilo; Paleta; Kolaž papir 🚀; Glina; Pastelne boje; Platno; Gips; Ugljen; Štafelaj; Žica za kiparstvo 🚀

### K1502_02 – Name predmet koji đaci nose u školskoj torbi, osim pribora za pisanje.
Granice: Svi predmeti iz školske torbe koji nisu pribor za pisanje (olovke, bilježnice, mape, gumice, ravnala); ne stvari iz pernice.
Odgovori: Marenda; Boca za vodu; Tenisice; Mobitel; Kišobran; Rukavice; Kapa; Maramica; Igračka; Kartice; Lopta 🚀; Vrećica za tjelesni; Ručnik; Termos 🚀

### K1503_01 – Navedi društvenu igru koja se igra na ploči.
Granice: Samo igre koje se igraju na ploči (s figuricama, kockicama ili kamenčićima); ne računaju se kartaške i video igre.
Sumnjivo: malo odgovora (8)
Odgovori: Šah; Dame; Čovječe ne ljuti se; Monopoly; Tavla; Scrabble 🚀; Mlin; Go 🚀

### K1503_02 – Navedi klasičnu videoigru ili konzolu koju su djeca igrala u bivšoj Jugoslaviji.
Granice: Samo poznate videoigre i konzole iz 80-ih i 90-ih; ne računaju se mobilne igre i novije generacije.
Sumnjivo: preklapanje 0.30
Odgovori: Tetris; Super Mario Bros.; Sonic; Pac-Man; Nintendo (NES); Sega Mega Drive; Game Boy; Commodore 64; ZX Spectrum 🚀; Galaksija 🚀

### K1504_01 – Navedi vrstu igračkog vozila kojim su se djeca u bivšoj Jugoslaviji igrala.
Granice: Navodi se vrsta vozila (kopneno, zračno, vodeno), a ne marka, konkretan model ni pravo vozilo.
Odgovori: autić; kamion; vlak; avion; helikopter; autobus; bager; traktor; brod; čamac; tramvaj; motocikl; bicikl; romobil; kombi; kamion za smeće; vatrogasni auto; policijski auto; tenk 🚀; podmornica 🚀; dizalica; tegljač

### K1505_01 – Navedi voće ili povrće koje dijete može ponijeti u školu za užinu.
Granice: Bilo koje voće ili povrće koje dijete može ponijeti u školu za užinu; ne jela, ne namazi, ne sokovi ni pekarski proizvodi.
Sumnjivo: preklapanje 0.45
Odgovori: jabuka; banana; mandarina; naranča; kruška; grožđe; šljiva; breskva; kivi; marelica; trešnja; jagoda; smokva 🚀; nektarina; rajčica; paprika; krastavac; mrkva; kukuruz 🚀; tikvica; celer; lubenica

### K1506_01 – Navedi sličice ili kartice sa sportskim motivom koje su djeca od 70-ih do 2000-ih skupljala i mijenjala na prostoru bivše Jugoslavije.
Granice: Samo sličice ili kartice sa sportskim motivom (sportaši, klubovi, natjecanja); ne slatkiši, igračke ni opće kartice (npr. Pokémon); mora biti poznato na više od jedne države regije.
Sumnjivo: malo odgovora (5)
Odgovori: Panini sličice; Nogometne sličice; Košarkaške kartice; NBA kartice 🚀; Formula 1 sličice 🚀

### K1601_01 – Name proizvođače mobitela i pametnih telefona koji su se prodavali u regiji bivše Jugoslavije, sadašnje ili nekadašnje
Granice: Ubrajaju se tvrtke i brendovi koji proizvode ili su proizvodili mobitele; ne ubrajaju se nazivi pojedinih modela, mobilni operateri ni trgovci.
Sumnjivo: preklapanje 0.40
Odgovori: Samsung; Apple; Huawei; Xiaomi; Nokia; Sony; Sony Ericsson; LG; Motorola; Google; Oppo; OnePlus; Vivo; Honor; HTC; Lenovo; ZTE; Alcatel; BlackBerry; Asus; Realme; Ericsson; Siemens 🚀; Microsoft 🚀; Sagem

### K1603_02 – Navedi naslov videoigre koju poznaje velik broj igrača u više zemalja bivše Jugoslavije.
Granice: Samo nazivi videoigara iz bilo kojeg doba; ne računaju se likovi, studiji ni serije koje nisu igre.
Odgovori: Minecraft; Tetris; FIFA; Grand Theft Auto; Super Mario Bros.; Angry Birds; Candy Crush; Counter-Strike; Need for Speed; Call of Duty; Fortnite; World of Warcraft; Pong; Doom; Mortal Kombat; The Sims; Among Us; Clash of Clans; The Witcher; Half-Life; Diablo; Age of Empires; Heroes of Might and Magic; Pro Evolution Soccer; PUBG; Prince of Persia; Plants vs. Zombies; Serious Sam 🚀; Lemmings 🚀

### K1604_01 – Navedi računalni program ili aplikaciju koju su gotovo svi u bivšoj Jugoslaviji koristili.
Granice: Nazivi programa i aplikacija, uključujući igre; ne broje se operacijski sustavi, web-stranice ni pojedine verzije.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Paint; Bilježnica; Windows Media Player; Winamp; WinRAR; 7-Zip; Nero; Total Commander; Internet Explorer; Mozilla Firefox; Google Chrome; Opera; Skype; Viber; WhatsApp; Adobe Photoshop; Adobe Acrobat Reader; Adobe Flash Player; VLC media player; ICQ; MSN Messenger; Kalkulator; Minolovac 🚀; mIRC 🚀; Pasijans

### K1605_02 – Navedi TV kanal ili televizijsku kuću koja emitira u zemljama bivše Jugoslavije.
Granice: Samo nazivi televizijskih kanala ili televizijskih kuća (ne radio, ne pojedinačne emisije, ne internetske platforme).
Odgovori: HRT; RTS; RTL; Nova TV; Pink; RTV SLO; POP TV; B92; MRT; BHT 1; FTV; RTRS; RTCG; RTK; Prva; Kanal 5; Sitel; Alfa; Telma; Kanal A; Planet TV; TVCG; TV Vijesti; TV Atlas 🚀; Nova M; Hayat; ATV; OBN; KTV; Klan Kosova; TV Dukagjini 🚀

### K1606_01 – Name vrstu internetske prevare ili kibernetičkog napada koja je česta u regiji.
Granice: Samo nazivi vrsta prevare ili napada (npr. phishing), ne pojedinačni virusi, poruke, nazivi firmi ili banaka.
Odgovori: phishing; virus; ransomware; trojanac; crv; spyware; keylogger 🚀; DDoS napad; nigerijska prevara 🚀; lažna nagradna igra; lažni web-shop; lažna tehnička podrška; romantična prevara; investicijska prevara; lažna dostava paketa; smishing; vishing; SIM swap; krađa identiteta

### K1701_01 – Navedi ukras koji se vješa na božićno drvce ili stavlja oko njega na prostoru bivše Jugoslavije.
Granice: Predmeti za ukrašavanje drvca, koji se vješaju na njega ili stavljaju pod njega; ne vrijede vrste drveća, sam čin kićenja ni hrana.
Odgovori: Kugla; Zvijezda; Lampice; Lameta; Anđeo 🚀; Pahuljice; Bombončići; Lanci od papira; Kišica; Perle; Ptičice; Licitarsko srce; Pozlaćeni orasi 🚀

### K1702_01 – Name kostim, lik ili masku koju ljudi nose na karnevalu ili maškarama na prostoru bivše Jugoslavije.
Granice: Samo nazivi kostima, likova ili maski; ne mjesta, ne običaji i ne sama proslava.
Odgovori: Klaun; Princeza; Gusar; Superheroj; Vrag; Vampir; Kauboj; Zorro; Vještica; Mačak; Medvjed; Indijanac; Zec; Kurent 🚀; Zvončar 🚀; Pust; Dimnjačar

### K1703_01 – Navedi mlade životinje koje se u proljeće rađaju ili se u proljeće vide na farmi ili u prirodi.
Granice: Samo mladunci domaćih i divljih životinja; ne odrasle životinje i ne jaja.
Sumnjivo: preklapanje 0.31
Odgovori: Janje; Prase; Tele; Pile; Mače; Štene; Jare; Ždrebe; Patić; Guščić; Srnče; Medvjedić 🚀; Ježić 🚀

### K1703_02 – Navedi poslove u vrtu, na voćnjaku ili na polju koje ljudi obavljaju u proljeće.
Granice: Radnje u vrtu, na voćnjaku ili na polju koje se u proljeće obavljaju; ne berba i ne zimski radovi.
Odgovori: Sadnja; Sjetva; Oranje; Zalijevanje; Košnja; Okopavanje; Plijevljenje; Orezivanje; Gnojenje; Presađivanje; Grabljanje; Cijepljenje 🚀; Malčiranje; Prorjeđivanje; Bijeljenje 🚀

### K1704_01 – Navedi vrstu ustanove ili trgovine koja na državne praznike u barem dvjema zemljama bivše Jugoslavije obično ne radi.
Granice: Broje se vrste poslovnica i ustanova (npr. banke, pošte), a ne pojedinačni nazivi firmi, državni praznici sami i ustanove koje na praznike rade (npr. ljekarne na dežurstvu, bolnice).
Odgovori: Banke; Pošte; Škole; Trgovine; Državne uprave; Vrtići; Muzeji; Knjižnice; Sudovi; Porezne uprave; Burze 🚀; Javni bilježnici 🚀

### K1705_01 – Navedi neki novogodišnji plan ili obećanje koji ljudi u zemljama bivše Jugoslavije najčešće daju sebi za sljedeću godinu.
Granice: Cilj ili obećanje za sljedeću godinu (zdravlje, novac, posao, obitelj, navike). Običaji, jela, mjesta i osobe se ne računaju.
Odgovori: Više vježbati; Smršavjeti; Prestati pušiti; Zdravije jesti; Manje piti alkohol; Štedjeti novac; Naći bolji posao; Naučiti strani jezik; Više putovati; Više vremena s obitelji; Otići u inozemstvo; Ranije ustajati; Više čitati; Manje vremena na mobitelu; Položiti vozački ispit; Završiti fakultet; Kupiti stan; Otplatiti dugove; Otvoriti vlastiti posao; Volontirati; Više izlaziti s prijateljima; Naći partnera; Dobiti dijete; Naučiti svirati instrument; Renovirati stan; Više spavati; Manje se svađati sa svekrvom 🚀; Prestati odgađati sve za sutra 🚀

### K1801_01 – Name nogometne klubove koji igraju u crvenim dresovima.
Granice: Glavni dres kluba mora biti pretežno crven. Ne računaju se rezervni dresovi ni klubovi koji crvenu nose samo kao sporednu boju. Klubovi mogu biti iz bilo koje zemlje.
Sumnjivo: malo odgovora (8)
Odgovori: Liverpool FC; Manchester United; Bayern München; Arsenal; SL Benfica; Olympiacos; Borac Banja Luka 🚀; FK Rabotnički 🚀

### K1801_02 – Name nogometne klubove poznate po prugastim dresovima.
Granice: Glavni dres kluba mora biti pretežno prugast, s vertikalnim ili horizontalnim prugama. Ne računaju se klubovi koji imaju pruge samo na rukavima, sporednim dresovima ili detaljima. Klubovi mogu biti iz bilo koje zemlje.
Odgovori: Crvena zvezda; Partizan; Juventus; AC Milan; Newcastle United; Athletic Bilbao; Celtic; Sporting CP; Sunderland; Southampton; Bologna 🚀; Cagliari 🚀