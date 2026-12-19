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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1801_02 – Nämn fotbollsklubbar från Norden eller Baltikum som har spelat i Champions League.
Granice: Klubben ska ha spelat minst en match i Champions League, i gruppspel, slutspel eller kvalomgång. Europa League och andra turneringar räknas inte. Klubben ska ha sitt säte i Danmark, Estland, Finland, Island, Lettland, Litauen, Norge eller Sverige.
Sumnjivo: malo odgovora (7)
Odgovori: FC København; Rosenborg; Malmö FF; Brøndby IF; HJK Helsingfors; Flora Tallinn 🚀; Žalgiris Vilnius 🚀

### D1803_01 – Nämn något som fotbollssupportrar brukar bära, hålla i eller ta med sig till matcher i Norden eller Baltikum.
Granice: Fysiska föremål som supportrar bär på sig, håller i eller tar med sig till matchen. Inte arenan, delar av anläggningen eller biljetter.
Odgovori: Halsduk; Matchtröja; Flagga; Keps; Mössa; Trumma; Megafon; Banderoll; Vuvuzela 🚀; Skumfingrar 🚀

### D1804_01 – Nämn en målvakt som har spelat minst en landskamp för sitt lands herrlandslag i fotboll.
Granice: Målvakten måste ha spelat minst en landskamp för A-landslaget (herrar) för ett land i regionen; juniorlandslag och klubblag räknas inte.
Odgovori: Peter Schmeichel; Thomas Ravelli; Ronnie Hellström 🚀; Andreas Isaksson; Robin Olsen; Thomas Sørensen; Kasper Schmeichel; Erik Thorstvedt; Rune Jarstein; Ørjan Nyland; Jussi Jääskeläinen; Lukas Hradecký; Hannes Þór Halldórsson; Rúnar Alex Rúnarsson; Mart Poom; Andris Vaņins; Gunnar Nielsen 🚀

### D1901_01 – Nämn ett land som har vunnit minst en olympisk medalj i sommarspelen.
Granice: Landet ska ha vunnit minst en medalj i sommar-OS i någon tid; medaljer från vinterspelen räknas inte, och länder som inte längre finns (t.ex. Sovjetunionen, DDR) godkänns.
Sumnjivo: preklapanje 0.37
Odgovori: Sverige; Norge; Danmark; Finland; Estland; Lettland; Litauen; Förenta staterna; Storbritannien; Tyskland; Frankrike; Italien; Ungern; Japan; Kina; Ryssland; Sovjetunionen; Australien; Kanada; Brasilien; Jamaica 🚀; Etiopien 🚀; Nya Zeeland; Nederländerna; Polen; Spanien; Kenya; Sydkorea; Mexiko; Argentina; Kuba; Grekland; Rumänien; Ukraina; Belgien; Schweiz; Österrike; Turkiet; Indien; Filippinerna; Indonesien; Pakistan

### D1902_01 – Nämn en vinteraktivitet som inte är en sport, men som man gör i snö eller kyla.
Granice: Fritidsaktiviteter för nöjes skull i snö eller kyla; tävlingsgrenar som skidåkning, skridskoåkning och rodel räknas inte.
Odgovori: Pulkaåkning; Snöbollskrig; Bygga snögubbe; Isfiske; Snöängel; Renskjuts 🚀; Hundspann; Norrskensjakt; Avanto 🚀; Vinterbad

### D1903_01 – Nämn ett klädesplagg eller tillbehör som man bär när man tränar eller tävlar i sport.
Granice: Räknas kläder och tillbehör som bärs under träning eller tävling; skor, bollar, redskap och ryggsäckar räknas inte.
Sumnjivo: preklapanje 0.30
Odgovori: T-shirt; Shorts; Linne; Joggingbyxor; Träningstights; Sport-BH; Hoodie; Sportstrumpor 🚀; Pannband; Svettband; Handskar; Vindjacka; Termounderställ; Badmössa 🚀; Kompressionsstrumpor

### D1904_01 – Nämn en typ av plats där man kan simma.
Granice: Platstyper som strand, sjö eller simhall, inte namngivna bad eller bassänger.
Odgovori: Strand; Sjö; Hav; Simhall; Bassäng; Fjord; Älv; Badbrygga; Kustvik 🚀; Isvak 🚀

### D1904_02 – Nämn en känd tävlingssimmare från Norden eller Baltikum.
Granice: Verkliga tävlingssimmare från något av länderna i regionen, även aktiva eller pensionerade.
Sumnjivo: malo odgovora (6)
Odgovori: Sarah Sjöström; Therese Alshammar; Rūta Meilutytė 🚀; Louise Hansson; Pernille Blume; Anton McKee 🚀

### D1905_01 – Nämn en sport som man kan utöva på sand eller på stranden.
Granice: Sporten ska huvudsakligen utövas på sand, på stranden eller i sanddyner; vanlig simning, surfing och sporter som bara spelas inomhus räknas inte.
Sumnjivo: malo odgovora (6)
Odgovori: Beachvolleyboll; Beachfotboll; Beachhandboll; Beachrugby; Sandboardåkning 🚀; Strandbrottning 🚀

### D1905_02 – Nämn en basketspelare som är känd i Norden och Baltikum.
Granice: Riktiga basketspelare från valfri liga eller nation, aktiva eller pensionerade; lag, klubbar, tränare och domare räknas inte.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Shaquille O'Neal; Stephen Curry; Magic Johnson; Larry Bird; Dirk Nowitzki; Arvydas Sabonis; Šarūnas Marčiulionis; Kristaps Porziņģis; Lauri Markkanen; Jonas Jerebko 🚀; Hlynur Bæringsson 🚀

### D2001_01 – Nämn ett groddjur eller kräldjur som lever vilt i Norden eller Baltikum.
Granice: Räknas: grodor, paddor, salamandrar, ormar och ödlor som lever fritt i naturen. Djur i djurparker, terrarier och hem räknas inte.
Odgovori: Vanlig groda; Vanlig padda; Huggorm; Vanlig snok; Lövgroda; Vivipar ödla 🚀; Kopparorm 🚀; Åkergroda; Stor vattensalamander; Vanlig vattensalamander; Sandödla; Slät snok

### D2002_01 – Nämn en stor hundras.
Granice: Raser som allmänt räknas som stora eller jättestora (ungefär över 40 kg eller över 60 cm i mankhöjd); blandraser och små raser räknas inte.
Odgovori: Tysk dogg; Sankt bernhardshund; Engelsk mastiff; Newfoundlandshund; Irländsk varghund 🚀; Leonberger; Bullmastiff; Pyreneisk bergshund; Kuvasz; Kangal; Stor schweizisk sennenhund; Dogue de Bordeaux; Boerboel 🚀; I did not write the second question. Its topic (dog breeds from countries of Nordics and Baltics) is already covered by the existing question "Nämn en hundras som har sitt ursprung i Norden eller Balt

### D2003_01 – Nämn en fågel som flyttar söderut på hösten och återvänder till Norden eller Baltikum på våren.
Granice: Fågeln ska årligen lämna regionen på hösten och komma tillbaka på våren; standfåglar, rovfåglar och gäss, ankor och andra vattenfåglar räknas inte.
Odgovori: Ladusvala; Gök; Tupp-tranan; Vit stork; Tornseglare; Hussvala; Näktergal; Backsvala; Rödstjärt; Lövsångare; Svarthätta; Stenskvätta; Törnskata; Grå flugsnappare; Turturduva; Gransångare; Svartvit flugsnappare; Vaktel; Gylling; Nattskärra 🚀; Göktyta 🚀

### D2004_01 – Nämn ett havsdjur som visas i ett akvarium i Norden eller Baltikum.
Granice: Fisk och andra havslevande djur i offentliga akvarier i regionen; sjöfåglar, pingviner och däggdjur räknas inte.
Odgovori: Haj; Clownfisk; Sjöstjärna; Rocka; Bläckfisk; Sjöhäst 🚀; Manet 🚀; Torsk; Hummer; Krabba; Lax; Sjöborre; Havsanemon; Sjönål

### D2006_01 – Nämn en kattras.
Granice: Godkänt är vilken som helst erkänd kattras, även en som bara finns i ett enda land; vanliga katter utan rasnamn räknas inte.
Odgovori: Siamesisk; Persisk; Maine coon; Ragdoll; Brittisk korthår; Bengal; Sphynx 🚀; Skotsk veckoöra; Norsk skogskatt; Ryska blå; Birman; Manx 🚀; Burmesisk; Abessinier; Sibirisk katt; Devon rex; Cornish rex; Somalisk; Turkisk van; Turkisk angora; Chartreux; Bombay; Korat; Ocicat; Savannah; Havana brown

### D2102_01 – Nämn en vårblomma som blommar i trädgårdar eller på ängar i Norden eller Baltikum.
Granice: Blomman ska blomma på våren (ungefär mars till maj), antingen vild eller planterad; sommarblommor, buskar och träd räknas inte.
Sumnjivo: preklapanje 0.31
Odgovori: Snödroppe; Krokus; Tulpan; Påskilja; Blåsippa; Vitsippa; Gullviva; Hyacint; Liljekonvalj; Blåstjärna; Lungört 🚀; Marsviol; Druvhyacint 🚀

### D2103_01 – Nämn en giftig svamp som växer i skogen.
Granice: Svampar som är giftiga eller dödligt giftiga att äta; ätliga svampar och svampar utan känd giftverkan räknas inte.
Sumnjivo: malo odgovora (6)
Odgovori: Flugsvamp; Giftklubbsvamp; Vit flugsvamp; Pantersvamp 🚀; Giftspindling 🚀; Rödbladshatt

### D2105_01 – Nämn en baljväxt eller oljeväxt med frön som odlas för mat i Norden eller Baltikum.
Granice: Räknas: ärter, bönor och andra baljväxter samt frön från solros, raps, lin och hampa. Spannmål räknas inte.
Sumnjivo: malo odgovora (7)
Odgovori: Ärter; Solros; Raps; Åkerbönor 🚀; Sojabönor; Lin; Hampa 🚀

### D2203_01 – Nämn en fysiker eller kemist från Norden eller Baltikum.
Granice: Personen ska vara främst känd för fysik eller kemi och ha verkat i ett land i regionen, även om hen senare arbetade utomlands. Politiker, läkare och uppfinnare utan vetenskaplig insats räknas inte.
Odgovori: Niels Bohr; Hans Christian Ørsted; Svante Arrhenius; Hannes Alfvén; Jöns Jacob Berzelius; Carl Wilhelm Scheele; Kristian Birkeland; Manne Siegbahn; Lars Onsager; Artturi Ilmari Virtanen; Wilhelm Ostwald 🚀; Ludvig Lorenz; Vilhelm Bjerknes; Odd Hassel; Gustaf Komppa 🚀

### D2306_01 – Nämn en apparat eller teknik för hemmet som blev vanlig i Norden och Baltikum efter 1945.
Granice: Gäller apparater och teknik i bostäder som blev vanliga efter 1945 i minst några av länderna; ej bilar, byggnader, tjänster eller uppfinningar som aldrig nådde vanliga hushåll.
Sumnjivo: preklapanje 0.33
Odgovori: Kylskåp; Tvättmaskin; Diskmaskin; Dammsugare; Mikrovågsugn; Television; Mobiltelefon; Dator; Smarttelefon; Frys; Videobandspelare; Brödrost; Kaffebryggare; Fjärrkontroll; Surfplatta; Värmepump 🚀; Robotdammsugare 🚀; Espressomaskin; Elvisp; Cd-spelare; Dvd-spelare; LED-lampa; Induktionshäll; Router