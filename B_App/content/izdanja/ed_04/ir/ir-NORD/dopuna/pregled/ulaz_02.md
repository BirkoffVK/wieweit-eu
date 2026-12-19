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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0504_01 – Nämn ett känt torn i Norden eller Baltikum.
Granice: Namngivna torn av valfri typ, till exempel kyrktorn, tv-torn, utsiktstorn eller stadstorn; hela slott eller borgar räknas inte.
Odgovori: Turning Torso; Kaknästornet; Rundetaarn; Tallinnas teletorn; Stadshustornet; Hallgrímskirkja; Gediminas torn; Vilnius tv-torn; Pikk Hermann; Kiek in de Kök 🚀; Riga Sankt Peters kyrka torn; Paks Margareeta 🚀; Riga radio- och tv-torn; Helsingfors Olympiastadions torn; Vilnius domkyrkas klocktorn

### D0505_01 – Nämn en vattensport som man kan göra på semestern vid havet.
Granice: Aktiviteter i eller på vattnet vid havet eller kusten; räknas inte: vanlig badning, bassängsim och fiske.
Odgovori: Surfing; Snorkling; Dykning; Kajakpaddling; Segling; Vindsurfing; Paddleboarding; Vattenskidor; Vattenskoter; Kitesurfing; Wakeboard; Parasegling; Bananbåt 🚀; Rodd; Bodyboard; Fridykning; Flygbräda 🚀

### D0506_01 – Nämn en stor flygplats i Europa som resenärer från Norden och Baltikum ofta använder.
Granice: Flygplatsen ska ligga i Europa och vara stor och välkänd. Namn på flygplatsen eller på staden räcker. Små regionala flygplatser och nedlagda flygplatser (t.ex. Tegel) räknas inte.
Sumnjivo: preklapanje 0.33
Odgovori: London Heathrow; Köpenhamn Kastrup; Stockholm Arlanda; Oslo Gardermoen; Helsingfors-Vanda; Reykjavik Keflavík; Riga; Vilnius; Tallinn; Amsterdam Schiphol; Paris Charles de Gaulle; Paris Orly; Frankfurt; München; Berlin Brandenburg; Zürich; Wien Schwechat; Genève; London Gatwick; London Stansted; Bryssel Zaventem; Bryssel Charleroi 🚀; Bergamo Orio al Serio 🚀; Milano Malpensa; Rom Fiumicino; Venedig Marco Polo; Barcelona El Prat; Madrid Barajas; Palma de Mallorca; Málaga; Lissabon Portela; Prag Václav Havel; Budapest Ferenc Liszt; Warszawa Chopin; Dublin; Athen Eleftherios Venizelos; Istanbul Airport; Hamburg; Düsseldorf; Nice Côte d'Azur

### D0603_01 – Nämn ett material som används för att täcka tak eller yttervägg på hus i Norden eller Baltikum.
Granice: Materialet ska täcka själva taket eller fasaden. Isolering under taket, färg, lim och rena träprodukter räknas inte.
Odgovori: Plåt; Tegelpannor; Takpapp; Betongpannor; Fibercement; Fasadputs 🚀; Skiffer; Fasadtegel; Vinylpanel; Torv; Zinkplåt; Gummiduk; Sedumtak 🚀

### D0605_01 – Nämn en byggnadsdel i ett hus, till exempel ett tak eller en vägg.
Granice: Räknas: delar som ingår i husets konstruktion, klädsel eller öppningar. Räknas inte: rum (kök, badrum), möbler, installationer som rör eller ledningar och hela byggnadstyper.
Odgovori: Tak; Vägg; Golv; Grund; Fönster; Dörr; Trappa; Fasad; Balk; Pelare; Bjälklag; Skorsten; Balkong; Takränna; Stuprör; Takpanna; Räcke; Gavel 🚀; Nock 🚀; Syll; Takstol; Vindskiva

### D0606_01 – Nämn ett textilt föremål som används för att inreda ett rum i bostaden.
Granice: Textilier för inredning av bostadsrum, till exempel fönsterdekor, mattor och kuddar. Inte kläder och inte fast golvbeläggning som heltäckningsmatta eller parkett.
Odgovori: Gardin; Matta; Kudde; Filt; Överkast; Löpare; Duk; Rullgardin; Ryamatta 🚀; Bonad 🚀; Kelimmatta; Gobelän

### D0702_01 – Nämn ett medicinskt instrument eller en utrustning som läkare eller sjuksköterskor använder.
Granice: Räknas: apparater, instrument och utrustning som används i vården av läkare eller sjuksköterskor. Räknas inte: undersökningar, avdelningar och sjukdomar.
Odgovori: Stetoskop; Termometer; Blodtrycksmätare; Pulsoximeter; Hjärtstartare 🚀; Spruta; Kanyl; Infusionspump; Kirurgisk sax; Pincett; Skalpell; Ventilator; Urinkateter; Inhalator; Blodsockermätare; Operationslampa; Otoskop 🚀; Sjukhussäng; Dropphållare; Handskar

### D0803_01 – Nämn en blomma som man ofta odlar i en trädgård i Norden eller Baltikum.
Granice: Endast blommor som odlas i rabatter, krukor eller trädgårdsland, inga träd, buskar, grönsaker eller örter.
Odgovori: Ros; Tulpan; Narciss; Pion; Dahlia; Krokus; Liljekonvalj 🚀; Solros; Hyacint; Nejlika; Penséer; Pelargon; Petunia; Ringblomma; Akleja; Lupin; Riddarsporre; Stormhatt; Klematis; Blåklocka; Julros 🚀; Vallmo; Kungsljus; Iris; Gladiol; Flox; Sammetsblomma; Anemon; Kosmos; Lilja

### D0804_01 – Nämn ett möbel eller sängtextil som typiskt finns i ett sovrum.
Granice: Det måste höra till sovrummet i ett vanligt hem; inga köksmöbler, badrumsartiklar eller märkesnamn.
Odgovori: Säng; Madrass; Täcke; Kudde; Lakan; Garderob; Nattduksbord; Kommod; Överkast; Påslakan; Örngott; Sänggavel; Sängram; Sänglampa; Ribbotten 🚀; Sminkbord 🚀

### D0805_01 – Nämn ett föremål som man slänger i hushållssoporna eller lämnar till återvinning i Norden eller Baltikum.
Granice: Endast fysiska föremål som man kastar bort eller återvinner hemma eller på återvinningsstation; inte ämnen, matrester, tjänster eller städmedel.
Odgovori: Tidning; Glasflaska; Aluminiumburk; Plastflaska; Pappkartong; Mjölkkartong; Batteri; Glödlampa; Lysrör 🚀; Julgran 🚀; Kylskåp; Tvättmaskin; Bildäck; Soffa; Plastpåse; Frigolit; Konservburk; Mobiltelefon; Tidskrift; Kläder; Skor; Leksak

### D0806_01 – Nämn en råvara som behövs för att baka en sockerkaka eller tårta.
Granice: Räknas: råvaror som ingår i kakan, fyllningen eller grädden; räknas inte: redskap som form eller visp och färdiga produkter som kakmix.
Odgovori: Vetemjöl; Socker; Ägg; Smör; Mjölk; Vispgrädde; Bakpulver; Salt; Kakao; Honung; Sirap; Kvarg 🚀; Potatismjöl 🚀

### D0901_01 – Nämn en frukostmat eller frukostdryck som man äter eller dricker på morgonen i Norden eller Baltikum.
Granice: Räknas: mat och drycker som är vanliga på frukosten i minst ett land i regionen. Bröd och bakverk räknas inte.
Sumnjivo: preklapanje 0.38
Odgovori: Gröt; Yoghurt; Müsli; Kaffe; Te; Mjölk; Ägg; Filmjölk; Ost; Cornflakes; Lingonsylt; Leverpastej 🚀; Sill 🚀; Kefir; Kakao; Apelsinjuice

### D0903_01 – Nämn en mat som säljs på gatan eller som take away i Norden eller Baltikum.
Granice: Maträtter som säljs i kiosker, gatukök, pizzeriior, kebabställen eller take away-lokaler i länderna. Inte rätter som serveras vid bord på restaurang eller hemlagad husmanskost.
Odgovori: Korv med bröd; Pommes frites; Hamburgare; Pizza; Kebab; Gyros; Sushi; Falafel; Tacos; Grillimakkara; Munkki; Lahmacun; Lihapiirakka; Karjalanpiirakka; Pirukas; Pīrāgi; Pølse i lompe 🚀; Pylsa 🚀

### D0905_01 – Nämn ett alkoholfritt läskmärke som säljs i Norden eller Baltikum.
Granice: Endast märkesnamn på alkoholfria läskedrycker (kolsyrade, sötade eller fruktdrycker); inte vatten, öl, kaffe eller generiska ord som "läsk" eller "cola".
Sumnjivo: preklapanje 0.33
Odgovori: Coca-Cola; Pepsi; Fanta; Sprite; 7 Up; Schweppes; Pommac; Loka; Vitamin Well; Faxe Kondi; Egils Appelsín 🚀; Solo 🚀

### D1001_01 – Nämn ett märke som tillverkar bilradio, högtalare eller förstärkare till bilar.
Granice: Räknas bara märken som säljer billjud (radio, högtalare eller förstärkare för bil); bilmärken, hemmastereo och hörlurar räknas inte.
Odgovori: Pioneer; Sony; JVC; Kenwood; Alpine; Clarion; Blaupunkt; Becker 🚀; Panasonic; Philips; Bose; Harman Kardon; JBL; Focal; Hertz; Infinity; Rockford Fosgate 🚀; Kicker; Crunch; Helix; Morel; Audison; Mac Audio; Denon

### D1002_01 – Nämn ett bilmärke som grundades i ett av länderna i Norden eller Baltikum.
Granice: Märket måste ha grundats i ett land i regionen (DK, EE, FI, FO, IS, LT, LV, NO, SE); märken som grundades utanför regionen räknas inte, även om de tillverkar i ett land där.
Sumnjivo: malo odgovora (7)
Odgovori: Volvo; Saab; Koenigsegg; Polestar 🚀; Scania; Sisu; Christiania 🚀

### D1003_01 – Nämn en del som sitter i eller direkt på motorn.
Granice: Delen ska sitta inuti motorn eller fästas direkt på motorblocket; karossdelar, däck och delar i växellåda, chassi eller bromsar räknas inte.
Odgovori: Kolv; Cylinder; Tändstift; Oljefilter; Turbo; Vevaxel; Topplock; Ventil; Motorblock; Kamaxel; Insprutare; Generator; Startmotor; Kamrem; Vattenpump; Insugsrör; Tändspole; Oljesump; Bränslepump; Termostat 🚀; Svänghjul 🚀; Vevstake; Kolvring; Grenrör; Ventilkåpa; Oljepump

### D1004_01 – Nämn ett företag eller en klubb som erbjuder vägassistans eller biluthyrning i Norden eller Baltikum.
Granice: Namn på bilhjälpsföretag, bilklubbar eller biluthyrningsföretag; bilmärken räknas inte.
Odgovori: Falck; Hertz; Avis; Sixt; Europcar; Budget; NAF; FDM; Enterprise; Assistancekåren; Lava Car Rental 🚀; FÍB 🚀

### D1006_01 – Nämn ett varumärke av hörlurar eller högtalare som säljs i Norden eller Baltikum.
Granice: Endast varumärkets namn räknas, inte modellnamn, butiker eller allmänna ord som "hörlurar" eller "högtalare".
Sumnjivo: preklapanje 0.38
Odgovori: Sennheiser; Bose; Sony; JBL; Jabra; Bang & Olufsen; Marshall; Beats; Apple; Logitech; Philips; Samsung; Harman Kardon; Audio-Technica; Skullcandy; Anker; Panasonic; Yamaha; Pioneer; Denon; Klipsch; Sonos; Tannoy; Dali; Genelec 🚀; Ortofon 🚀; Teufel; Focal; Libratone

### D1101_01 – Nämn ett verktyg eller en apparat som används på en läkarmottagning.
Granice: Endast verktyg och apparater; läkemedel, sjukdomar och undersökningar räknas inte.
Sumnjivo: preklapanje 0.45
Odgovori: Stetoskop; Blodtrycksmätare; Termometer; Spruta; Våg; Pulsoximeter; Sax; Pincett; Spatel 🚀; Reflexhammare 🚀; Otoskop; Oftalmoskop; Ögontavla; Lancett; Glukosmätare; EKG-apparat; Defibrillator; Ultraljudsapparat; Undersökningsbrits; Kanyl; Skalpell; Måttband; Hörselmätare; Peakflowmätare; Röntgenapparat