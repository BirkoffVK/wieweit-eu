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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1703_02 – Name unga djur som syns på våren på gårdar eller i naturen i Norden eller Baltikum.
Granice: Ungdjur av husdjur eller vilda djur som föds eller syns på våren. Inte vuxna djur, och inte katt- eller hundvalpar.
Odgovori: Lamm; Kalv; Kyckling; Ankunge; Gåsunge; Killing; Föl; Smågris; Älgkalv; Rävvalp; Hjortkalv; Kaninunge; Svanunge; Kalkonunge; Renkalv 🚀; Sälvalp 🚀

### K1704_01 – Nämn en mat som ofta äts eller tas med ut vid picknick eller grillfest i Norden eller Baltikum.
Granice: Mat som äts eller tas med ut vid picknick eller grillfest; drycker och restaurangrätter räknas inte.
Sumnjivo: preklapanje 0.40
Odgovori: Grillkorv; Hamburgare; Potatissallad; Grillspett; Grillad majs; Grillad kyckling; Kebab; Räkmacka; Renkött 🚀; Grillad älg 🚀

### K1704_02 – Nämn en religiös helgdag eller högtid som firas i flera länder i Norden eller Baltikum.
Granice: Namngiven religiös helgdag eller högtid (kristen, judisk, muslimsk m.fl.) som firas i flera länder i regionen; rent nationella dagar utan religiös bakgrund räknas inte.
Odgovori: Jul; Påsk; Pingst; Kristi himmelfärd; Alla helgons dag; Trettondedag jul; Eid al-Fitr; Fastelavn 🚀; Hanukka; Yom Kippur; Kyndelmisse 🚀

### K1705_01 – Nämn en present som brukar ges till brudparet vid bröllop i Norden eller Baltikum.
Granice: Ett konkret föremål eller pengar som ges som gåva till brudparet. Inte själva festen, mat, sedvänjor eller upplevelser.
Odgovori: Porslin; Penningkuvert; Silverbestick; Kristallglas; Vinglas; Ljusstakar; Sängkläder; Handdukar; Täcke; Kastrull; Tavla; Dunsäng 🚀; Ryijy 🚀

### K1706_01 – Name ett klädesplagg eller tillbehör som man använder när det är kallt eller regnigt ute i Norden eller Baltikum.
Granice: Kläder och tillbehör som bärs i kyla eller regn, t.ex. ytterkläder, huvudbonader och skor. Inte mat, inte sommarkläder, inte rena badkläder.
Sumnjivo: preklapanje 0.35
Odgovori: Regnjacka; Gummistövlar; Stövlar; Vantar; Mössa; Halsduk; Paraply; Stickad tröja; Kofta; Vindjacka; Täckjacka; Regnbyxor; Sjal; Ullstrumpor; Huvtröja; Galoscher 🚀; Sydväst 🚀

### K1801_01 – Name fotbollsklubbar från Norden eller Baltikum som har rött som huvudfärg på sina vanliga hemmatröjor.
Granice: Klubben ska ligga i ett land i regionen och ha rött som huvudfärg på hemmatröjan; tillfälliga alternativtröjor och klubbar från andra länder räknas inte.
Sumnjivo: malo odgovora (5)
Odgovori: Brann; Valur 🚀; Helsingborgs IF; Molde FK; Víkingur Reykjavík 🚀

### K1802_01 – Nämn en nationell fotbollstävling (liga eller cup) i ett land i Norden eller Baltikum.
Granice: Gäller bara tävlingar på nationell nivå i ett av de nio länderna; inte klubbar, landslag eller europeiska turneringar som Champions League.
Odgovori: Allsvenskan; Eliteserien; Superligaen; Veikkausliiga; Svenska cupen; Damallsvenskan; Suomen Cup; Meistriliiga; Virslīga; A Lyga; Norgesmesterskapet; DBU Pokalen; Mjólkurbikarinn 🚀; Meistaradeildin 🚀

### K1803_01 – Nämn något du kan se på en fotbollsarena i Norden eller Baltikum under en match – ett fysiskt föremål eller en del av anläggningen.
Granice: Fysiska delar eller föremål på planen, läktarna eller runt planen under matchen. Inte personer, lag, sponsorer eller mat och dryck.
Odgovori: Läktare; Målnät; Ljusmaster; Resultattavla; Videotavla; Flaggor; Hörnflagga; Avbytarbänk; Ståplats; Sittplatser; Reklamplank; Spelartunnel; VIP-loge; Matkiosk; Gräs; Trumma 🚀; Megafon 🚀

### K1803_02 – Nämn en mat eller dryck som publiken köper eller äter under en fotbollsmatch på arenan i Norden eller Baltikum.
Granice: Mat och dryck som säljs eller förtärs av publiken på arenan under matchen. Inte restauranger utanför arenan, inte matlag eller sponsorer.
Sumnjivo: preklapanje 0.46
Odgovori: Korv; Hamburgare; Hot dog; Popcorn; Öl; Läsk; Kaffe; Glass; Chips; Jordnötter; Nachos; Pylsa 🚀; Pølse i lompe 🚀

### K1804_01 – Nämn en anfallare som har gjort mål för sitt landslag i fotboll för herrar.
Granice: Spelaren ska ha spelat som anfallare (spets eller ytterforward) och ha gjort minst ett mål för ett landslag, från valfri nation. Klubbmål och mål för U-landslag räknas inte.
Odgovori: Zlatan Ibrahimović; Cristiano Ronaldo; Lionel Messi; Erling Haaland; Kylian Mbappé; Pelé; Ronaldo Nazário; Henrik Larsson; Harry Kane; Robert Lewandowski; Mohamed Salah; Thierry Henry; Didier Drogba; Miroslav Klose; Gerd Müller; Marco van Basten; Ole Gunnar Solskjær 🚀; Romelu Lukaku; Sadio Mané; Samuel Eto'o; Gabriel Batistuta; Ruud van Nistelrooy; Alan Shearer; Wayne Rooney; Jari Litmanen 🚀; Teemu Pukki; Alfreð Finnbogason; Kolbeinn Sigþórsson; Alexander Sørloth; Kasper Dolberg; Edgaras Jankauskas; Maris Verpakovskis

### K1804_02 – Nämn ett land som har spelat minst en match i ett fotbolls-VM för herrar.
Granice: Valfri världsdel. Lagets matcher i VM-slutspelet ska ha spelats, kvalspel räcker inte. VM för damer, klubblag och landskamp utan VM-deltagande räknas inte.
Sumnjivo: preklapanje 0.47
Odgovori: Brasilien; Tyskland; Argentina; Frankrike; England; Italien; Spanien; Nederländerna; Portugal; USA; Sverige; Norge; Danmark; Island; Belgien; Kroatien; Mexiko; Japan; Sydkorea; Iran; Polen; Schweiz; Ryssland; Grekland; Uruguay; Colombia; Skottland; Marocko; Österrike; Ungern; Tjeckien; Serbien; Rumänien; Bulgarien; Turkiet; Ukraina; Wales; Irland; Senegal; Ghana; Kamerun; Nigeria; Egypten; Algeriet; Tunisien; Elfenbenskusten; Sydafrika; Australien; Saudiarabien; Nordkorea; Kanada; Costa Rica; Chile; Ecuador; Peru; Paraguay; Jamaica; Panama; Nya Zeeland; Irak; Qatar; Nordirland; Slovakien; Slovenien; Bosnien och Hercegovina; Honduras; El Salvador; Trinidad och Tobago; Bolivia; Togo; Kuwait; DR Kongo; Haiti 🚀; Kuba 🚀

### K1805_01 – Name en tysk fotbollstränare som har lett en klubb eller ett landslag.
Granice: Tränare eller manager, inte spelare. Gäller tyska tränare, även om de bara tränat klubbar utomlands. Assistenttränare och sportchefer räknas inte.
Odgovori: Jürgen Klopp; Joachim Löw; Franz Beckenbauer; Thomas Tuchel; Otto Rehhagel; Jupp Heynckes; Ottmar Hitzfeld; Hansi Flick; Julian Nagelsmann; Berti Vogts; Helmut Schön; Sepp Herberger; Christian Streich; Ralf Rangnick; Felix Magath; Udo Lattek; Christoph Daum; Rudi Völler; Jupp Derwall; Thomas Schaaf; Dieter Hecking; Armin Veh; Roger Schmidt; Hennes Weisweiler; Erich Ribbeck; Dettmar Cramer 🚀; Berti Vogts (Schottland) 🚀

### K1805_02 – Name en tysk försvarare eller mittfältare som har spelat i Tysklands A-landslag.
Granice: Spelare som huvudsakligen spelar som försvarare eller mittfältare, inte anfallare eller målvakter. Endast spelare som har spelat minst en A-landskamp för Tyskland räknas.
Odgovori: Franz Beckenbauer; Lothar Matthäus; Philipp Lahm; Bastian Schweinsteiger; Toni Kroos; Michael Ballack; Joshua Kimmich; Paul Breitner; Andreas Brehme; Matthias Sammer; Mats Hummels; Jérôme Boateng; Per Mertesacker; Antonio Rüdiger; Ilkay Gündoğan; Stefan Effenberg; Sami Khedira; Thomas Hässler; Jürgen Kohler; Hans-Peter Briegel; Christian Ziege; Guido Buchwald; Thomas Helmer; Dietmar Hamann; Jens Nowotny 🚀; Christoph Metzelder 🚀

### K1806_01 – Name en fotbollsfint eller ett tekniskt trick där spelaren för bollen med fötterna eller kroppen för att lura en motståndare.
Granice: Räknas: namngivna finter och tricks med bollen. Räknas inte: skott, passningar, straffsparkar, taktiska rörelser utan boll och spelarnas namn ensamma.
Odgovori: Cruyff-vändning; Step-over; Nutmeg; Marseille-sväng; Zidane-vändning; Jonglering; Rabona; Rainbow flick; Elastico; Sombrero 🚀; Ronaldo-chop; Hälflick; Drag-back; Lambretta 🚀

### K1901_02 – Nämn en olympisk medaljvinnare från Norden eller Baltikum.
Granice: Riktiga idrottare från regionen som vunnit minst en olympisk medalj, sommar eller vinter. Tränare, lag och andra personer räknas inte.
Sumnjivo: malo odgovora (7)
Odgovori: Paavo Nurmi; Lasse Virén; Marit Bjørgen; Ole Einar Bjørndalen; Peter Forsberg; Erki Nool 🚀; Virgilijus Alekna 🚀

### K1902_01 – Nämn en känd vinteridrottare från Norden eller Baltikum (aktiv eller tidigare, i snö- eller isidrott). Inte tränare, domare eller fiktiva personer.
Granice: 
Sumnjivo: preklapanje 0.43
Odgovori: Johannes Høsflot Klæbo; Marit Bjørgen; Therese Johaug; Ole Einar Bjørndalen; Björn Dæhlie; Kjetil André Aamodt; Aksel Lund Svindal; Aleksander Aamodt Kilde; Simen Hegstad Krüger; Maren Lundby; Daniel-André Tande; Anders Fannemel; Janne Ahonen; Matti Nykänen 🚀; Vegard Ulvang; Ingemar Stenmark; Anja Pärson; Frida Hansdotter; Magdalena Forsberg; Charlotte Kalla; Stina Nilsson; Ebba Andersson; Marcus Hellner; Emil Hegle Svendsen; Kaisa Mäkäräinen; Aino-Kaisa Saarinen; Mika Myllylä; Eero Mäntyranta; Harri Kirvesniemi; Kalle Palander; Teemu Selänne; Jari Kurri; Saku Koivu; Peter Forsberg; Nicklas Lidström; Henrik Lundqvist; Henrik Sedin; Daniel Sedin; Mats Zuccarello; Kristina Šmigun-Vähi; Martins Dukurs 🚀; Tomass Dukurs

### K1904_01 – Name ett föremål som används vid en simbassäng eller på stranden.
Granice: Saker för bad, simning eller solbad; kläder, mat och dryck räknas inte.
Sumnjivo: preklapanje 0.36
Odgovori: Simglasögon; Badmössa; Flytväst; Luftmadrass; Badboll; Solkräm; Handduk; Badlakan; Badtofflor; Simfenor; Kickboard; Pullboj; Badring; Armpuffar; Vattenpistol; Parasoll; Solstol; Simbälte 🚀; Vattenvingar 🚀

### K1904_02 – Name en löpare eller sprinter från ett land i Norden eller Baltikum.
Granice: Friidrottare som tävlar i sprint eller löpning på medel- eller långdistans; hinderlöpare räknas inte.
Odgovori: Paavo Nurmi; Lasse Virén; Grete Waitz; Gunder Hägg; Jakob Ingebrigtsen; Arne Andersson 🚀; Ingrid Kristiansen; Henrik Ingebrigtsen; Filip Ingebrigtsen; Hannes Kolehmainen 🚀

### K1905_01 – Name en organiserad lagsport som inte spelas med boll, puck, klubba, stick eller racket. Sporter där lagen tävlar mot varandra eller mot tiden i Norden eller Baltikum räknas. Individuella sporter och bollsporter räknas inte.
Granice: 
Sumnjivo: malo odgovora (9)
Odgovori: Curling; Rodd; Kanotpaddling; Drakbåtspaddling 🚀; Bob; Segling i besättning; Stafettlöpning; Cheerleading; Ultimate frisbee 🚀

### K1906_01 – Name en cyklist från Norden eller Baltikum som har startat i Tour de France.
Granice: Cyklisten måste ha startat minst ett Tour de France; cyklister som bara kört andra lopp räknas inte.
Odgovori: Bjarne Riis; Thor Hushovd; Michael Rasmussen; Alexander Kristoff; Edvald Boasson Hagen; Jakob Fuglsang; Michael Morkøv; Jesper Skibby; Kurt Asle Arvesen; Magnus Backstedt 🚀; Gustav Larsson; Rein Taaramäe 🚀; Rolf Sørensen