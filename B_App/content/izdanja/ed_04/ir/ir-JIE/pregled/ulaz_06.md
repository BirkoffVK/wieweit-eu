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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1406_01 – Numește un album muzical celebru din toate timpurile, cunoscut și în Balcani.
Granice: Doar titlul albumului (nu piesă, nu artist); albume cunoscute la nivel internațional.
Odgovori: Thriller; Abbey Road; The Dark Side of the Moon; Back in Black; Nevermind; Hotel California; Rumours; Kind of Blue; Sgt. Pepper's Lonely Hearts Club Band; The Wall; Led Zeppelin IV; Purple Rain; Let It Be; Appetite for Destruction; Born to Run; Bat Out of Hell 🚀; Sticky Fingers 🚀; Like a Virgin; Pet Sounds; OK Computer; Back to Black; 21; Metallica; Born in the U.S.A.; The Joshua Tree; Achtung Baby; Revolver

### K1501_01 – Numește un pictor celebru studiat la ore de arte plastice.
Granice: Pictori reali, de orice epocă sau naționalitate; nu sculptori, nu arhitecți, nu fotografi.
Odgovori: Leonardo da Vinci; Pablo Picasso; Vincent van Gogh; Claude Monet; Rembrandt van Rijn; Michelangelo Buonarroti; Salvador Dalí; Frida Kahlo; Gustav Klimt; Edvard Munch; Johannes Vermeer; Rafael; Sandro Botticelli; Caravaggio; Francisco de Goya; Wassily Kandinsky; Henri Matisse; Paul Cézanne; Edgar Degas; Pieter Bruegel cel Bătrân; Hieronymus Bosch; Albrecht Dürer; Diego Velázquez; El Greco; Eugène Delacroix; Édouard Manet; Pierre-Auguste Renoir; Paul Gauguin; Georges Seurat; Piet Mondrian; Jackson Pollock; Andy Warhol; Marc Chagall; Joan Miró; René Magritte; Peter Paul Rubens; Katsushika Hokusai; Nicolae Grigorescu; Ștefan Luchian; Theodor Aman; Ion Andreescu; Ivan Aivazovski 🚀; Ilia Repin; Vladimir Dimitrov - Maistora; Nikolaos Gyzis; Kolë Idromeno 🚀

### K1502_01 – Name lucruri pe care elevul le duce în geanta de sport pentru ora de educație fizică.
Granice: Doar obiecte pe care elevul le ia de obicei la ora de sport; nu contează geanta în sine și nu contează echipamentul sportiv de performanță (ex. rachete, mingi).
Odgovori: Adidași; Tricou; Șort; Șosete; Pantaloni de trening; Hanorac; Prosop; Sticlă de apă; Deodorant 🚀; Sac pentru haine ude 🚀

### K1502_02 – Name mărci de ghiozdane sau rucsacuri cunoscute în Europa de Sud-Est.
Granice: Doar mărci reale care vând ghiozdane sau rucsacuri (școlare sau sportive); nu magazine, nu modele concrete și nu mărci care vând doar încălțăminte sau îmbrăcăminte.
Odgovori: Nike; Adidas; Puma; Eastpak; Herlitz; Kipling; Under Armour; Fila; Jansport; Coolpack; Totto 🚀; Herschel 🚀; Skechers; Hummel

### K1503_01 – Numește un joc video sau o consolă de jocuri clasică pe care copiii o jucau în Europa de Sud-Est.
Granice: Jocuri video, personaje sau console din anii 1980–2000; nu jocuri de cărți și nu jocuri de societate.
Odgovori: Super Mario; Tetris; Pac-Man; Sonic; PlayStation; Snake; Game Boy; Mortal Kombat; Need for Speed; Nintendo; Sega Mega Drive; Prince of Persia; Contra; Pong 🚀; Lemmings 🚀

### K1503_02 – Numește un joc de societate pe tablă cunoscut în toată Europa de Sud-Est.
Granice: Joc de societate care se joacă pe o tablă cu piese sau pioni; nu jocuri de cărți și nu jocuri video.
Odgovori: Șah; Table; Dame; Monopoly; Ludo; Șerpi și scări; Scrabble; Cluedo; Go 🚀; Moara 🚀

### K1504_01 – Numește un animal sau un personaj de pluș cu care copiii din regiune se jucau.
Granice: Doar jucării moi de pluș sau textile, cu chip de animal sau personaj; nu păpuși, nu jucării cu baterie sau electronice.
Odgovori: Ursuleț; Iepuraș; Pisicuță; Cățeluș; Elefant; Winnie de Pluș; Mickey Mouse; Pinguin; Maimuță; Broscuță; Snoopy; Hello Kitty; Ornitorinc 🚀; Lamă 🚀

### K1505_01 – Numește un fruct sau o legumă pe care un copil o poate duce la școală ca gustare.
Granice: Orice fruct sau legumă întreagă sau tăiată, care se mănâncă crud sau fiert, ca gustare. Nu contează: sucuri, dulciuri, produse conservate, feluri de mâncare gătite și alimente care se pun pe pâine.
Odgovori: Măr; Banană; Portocală; Mandarină; Pară; Struguri; Prună; Piersică; Caisă; Cireșe; Căpșuni; Kiwi; Pepene galben; Pepene verde; Morcov; Castravete; Ardei gras; Roșie cherry; Ridiche; Țelină; Afine; Zmeură; Smochină 🚀; Porumb fiert 🚀

### K1506_01 – Numește un personaj dintr-o carte pentru copii (anii '70–'00) cunoscut în cel puțin două țări ale regiunii.
Granice: Personajul trebuie să apară într-o carte pentru copii; nu contează dacă a fost și în film sau desen animat. Nu se cer titlurile cărților, doar personajele.
Odgovori: Pinocchio; Pipi Șosețica; Micul Prinț; Winnie Pooh; Peter Pan; Alice; Heidi; Winnetou; Harry Potter; Mowgli; Tom Sawyer; Robinson Crusoe; Gulliver; Cipollino 🚀; Karlson 🚀

### K1506_02 – Numește o activitate de vară practicată de copii (anii '70–'00) în cel puțin două țări ale regiunii.
Granice: Joc sau activitate în aer liber în vacanța de vară, făcută de copii în afara orelor de școală; nu contează locul (oraș, sat, mare, munte).
Odgovori: Fotbal pe stradă; Înot; Ciclism; Ascunselea; Șotron; Săritul coardei; Baba Oarba; Tabăra de vară; Pescuit; Patinaj cu rolele; Volei pe plajă; Săritul peste capră; Jocul cu bile 🚀; Prinsul broaștelor 🚀

### K1601_01 – Numește mărci de smartphone vândute în Europa de Sud-Est.
Granice: Producători de telefoane mobile inteligente, actuali sau dispăruți, vânduți în cel puțin una dintre țările regiunii. Nu sisteme de operare, nu operatori de telefonie, nu accesorii.
Sumnjivo: preklapanje 0.36
Odgovori: Samsung; Apple; Huawei; Xiaomi; Nokia; Motorola; Sony; Google; OPPO; vivo; Honor; OnePlus; Realme; ASUS; LG; HTC; BlackBerry; Lenovo; ZTE; Alcatel; Wiko 🚀; Sony Ericsson 🚀

### K1601_02 – Numește aplicații de plată mobilă sau aplicații bancare folosite în Europa de Sud-Est.
Granice: Aplicații pentru telefon ale băncilor sau ale serviciilor de plată, folosite în cel puțin una dintre țările regiunii. Nu site-uri web, nu cardurile fizice, nu portofelele.
Odgovori: Revolut; PayPal; Apple Pay; Google Pay; Samsung Pay; Wise; Skrill 🚀; Viva Wallet 🚀; BT Pay; George; maib mobile banking; ING Home'Bank; Payoneer

### K1603_01 – Numește un titlu de joc video (nu un personaj).
Granice: Orice epocă și orice platformă (PC, consolă, mobil); titlul jocului sau al seriei concrete. Nu personaje, nu console, nu companii.
Odgovori: Minecraft; Fortnite; FIFA; Grand Theft Auto; Call of Duty; Candy Crush; Angry Birds; Super Mario Bros.; Pokémon; The Sims; Counter-Strike; PUBG; The Witcher; Need for Speed; Mortal Kombat; Assassin's Creed; Resident Evil; Roblox; Pro Evolution Soccer; World of Warcraft; League of Legends; Half-Life; Among Us; Stardew Valley; Goat Simulator 🚀; Untitled Goose Game 🚀

### K1604_01 – Numește un program de calculator sau o aplicație pe care o folosesc aproape toți oamenii din regiune.
Granice: Programe și aplicații instalate pe calculator sau telefon; nu sisteme de operare (de ex. Windows), nu site-uri web, nu jocuri.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; WhatsApp; Viber; Skype; VLC Media Player; WinRAR; Adobe Acrobat Reader; Paint; Notepad; Microsoft Outlook; Microsoft Edge; Internet Explorer 🚀; Winamp 🚀; Adobe Photoshop; 7-Zip; Zoom; Thunderbird

### K1605_01 – Numește un serial TV cunoscut în mai multe țări din Europa de Sud-Est.
Granice: Titlul unui serial TV, nu al unui film; seria trebuie să fi fost difuzată sau să fie cunoscută în cel puțin două țări din regiune; contează și titlul original.
Sumnjivo: malo odgovora (9)
Odgovori: Prietenii; Urzeala tronurilor; Dinastia; Dallas; Muhteșem Yüzyıl 🚀; Valea lupilor 🚀; Casa de Papel; Mr. Bean; Evadarea

### K1605_02 – Numește un canal TV sau o televiziune din Europa de Sud-Est.
Granice: Numele unui canal sau al unui post de televiziune (nu al unui post de radio); contează și canalele internaționale care emit în regiune; nu contează programele.
Odgovori: Pro TV; Antena 1; TVR 1; Prima TV; Kanal D; bTV; Nova; BNT 1; Alpha; ANT1; Mega Channel; Star Channel 🚀; ERT; Skai; Top Channel 🚀; Klan TV; Euronews; Eurosport; Jurnal TV; Moldova 1

### K1606_01 – Name un tip de înșelătorie sau atac informatic online.
Granice: Tipuri generale cu nume (de ex. phishing), nu nume de viruși concreți, nu cazuri individuale și nu escrocherii ale unei singure firme.
Odgovori: phishing; malware; ransomware; spyware; troian; atac DDoS; schemă Ponzi 🚀; escrocherie sentimentală; fraudă cu plata în avans; pharming 🚀; smishing; vishing; cryptojacking; atac man-in-the-middle; skimming; keylogger; atac prin forță brută; rețea Wi-Fi falsă

### K1701_01 – Numește un cântec sau o colindă de Crăciun cunoscută în mai multe țări din această regiune.
Granice: Titlul unui cântec sau al unei colinde despre Crăciun, iarnă sau sărbători, cântat în cel puțin două țări ale regiunii; nu contează limba originală; nu sunt figuri, mâncăruri sau urări.
Sumnjivo: malo odgovora (9)
Odgovori: Jingle Bells 🚀; Noapte sfântă 🚀; We Wish You a Merry Christmas; Rudolph, renul cu nasul roșu; All I Want for Christmas Is You; Last Christmas; Feliz Navidad; O brad frumos; Florile dalbe

### K1702_01 – Numește un joc, un concurs sau un stand tipic pentru un târg sau hram din sat.
Granice: Jocuri, concursuri sau standuri tipice târgurilor și hramurilor din satele regiunii; nu parcuri de distracții din orașe și nu mâncare sau băuturi.
Odgovori: tombolă; tragere la țintă; carusel; vată de zahăr; roata norocului; cursa în sac; tragere în frânghie; aruncarea inelului; spargerea ulciorului 🚀; trântă 🚀

### K1703_01 – Numește o treabă de primăvară în grădină sau pe câmp, făcută în sud-estul Europei
Granice: Activități agricole sau de grădină specifice primăverii (semănat, plantat, arat, tăiat, udat etc.); nu recoltarea și nu lucrările de iarnă sau de vară
Odgovori: Arat; Semănat; Plantat cartofi; Săpat; Udat; Sădit pomi; Prășit; Tăiatul viei; Tăiatul pomilor; Stropit pomii; Îngrășat solul; Greblat; Altoit pomi 🚀; Repicat răsaduri 🚀