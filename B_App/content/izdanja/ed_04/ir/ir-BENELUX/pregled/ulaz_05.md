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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1202_02 – Name een kledingstuk voor het bovenlijf, zoals een shirt, top of trui.
Granice: Kledingstuk dat je op je bovenlijf draagt (shirts, tops, blouses, truien, vesten); geen jassen, geen broeken, geen rokken en geen jurken.
Odgovori: T-shirt; Overhemd; Blouse; Trui; Vest; Polo; Top; Hoodie; Sweatshirt; Coltrui; Tuniek 🚀; Corsage 🚀

### K1203_01 – Name een schoenmerk dat men in Nederland, België en Luxemburg kent.
Granice: Merk of fabrikant van schoenen (ook sportschoenen); geen winkelketen en geen naam van een specifiek schoenmodel.
Odgovori: Nike; Adidas; Puma; Converse; Clarks; Dr. Martens; Ecco; Geox; Bata 🚀; Timberland; Hush Puppies; Rieker; Gabor; Tamaris; Birkenstock; Floris van Bommel 🚀

### K1204_01 – Noem een kledingmerk of kledinglabel dat in heel de Benelux bekend is.
Granice: Merken of labels van kleding (inclusief modeontwerpers), die in België, Luxemburg en Nederland bekend zijn of verkocht worden; geen schoenen, tassen of sieraden alleen.
Odgovori: C&A; H&M; Zara; Levi's; Nike; Adidas; Hema; Tommy Hilfiger; Ralph Lauren; Esprit; Mexx; Scotch & Soda; G-Star RAW; Hunkemöller; Suitsupply; JBC; Sissy-Boy; Essentiel Antwerp; Dries Van Noten 🚀; Ann Demeulemeester 🚀

### K1204_02 – Noem een patroon dat op stof of kleding voorkomt, zoals strepen of ruiten.
Granice: Patronen op stof en kleding (strepen, ruiten, stippen, bloemen, dierenprints, camouflage); geen kleuren, geen stoffen zelf en geen merknamen.
Odgovori: Strepen; Ruiten; Stippen; Bloemenprint; Luipaardprint; Schotse ruit; Camouflage; Zebraprint; Paisley; Slangenprint; Vichyruit; Visgraat 🚀; Hanenpoot 🚀; Chevron

### K1205_01 – Name een koffer, tas of ander bagagestuk dat men op reis meeneemt.
Granice: Telt zijn bagagestukken en reistassen voor op reis, zoals koffers en rugzakken. Geen handtassen, portemonnees of schooltassen.
Sumnjivo: preklapanje 0.40
Odgovori: Koffer; Rugzak; Trolley; Reistas; Weekendtas; Toilettas; Kledingtas; Duffeltas; Kledinghoes 🚀; Hoedendoos 🚀

### K1301_01 – Noem een voorwerp of aanwijzing die een detective in een Nederlands, Belgisch of Luxemburgs boek, film of tv-serie vindt, gebruikt of volgt op een misdaadlocatie.
Granice: Alleen spullen of sporen uit verhalen van Benelux-makers; geen echte politiemethoden, echte zaken of woordspelingen.
Sumnjivo: malo odgovora (7)
Odgovori: pijp 🚀; Krab met de gouden scharen 🚀; vingerafdruk; bloedspoor; handschoen; sleutel; anonieme brief

### K1302_01 – Noem een magisch wezen of fabelwezen uit een sprookje of sage die in België, Luxemburg of Nederland wordt verteld – een soort wezen (bv. heks, reus), geen naam van een specifiek verhaalpersonage; hoorspelen en kinderboeken tellen niet mee.
Granice: 
Odgovori: Heks; Fee; Reus; Dwerg; Kabouter; Draak; Tovenaar; Trol; Weerwolf; Elf; Duivel; Geest; Witte Dame 🚀; Zeemeermin 🚀

### K1303_01 – Noem een kook-, bak- of verbouwprogramma op televisie in Nederland, België of Luxemburg (geweest), of de naam van de presentator ervan.
Granice: Telt: titels van kook-, bak- en verbouwprogramma's en presentatoren daarvan. Telt niet: quiz- of spelprogramma's, nieuwsrubrieken en programma's over andere onderwerpen.
Sumnjivo: malo odgovora (5)
Odgovori: MasterChef; Heel Holland Bakt; Dagelijkse Kost 🚀; Bake Off Vlaanderen; Eigen Huis & Tuin 🚀

### K1303_02 – Noem een sitcom of komische serie die in Nederland, België of Luxemburg op televisie te zien is (geweest).
Granice: Telt: komische series met vaste personages en afleveringen, ook buitenlandse series die in de Benelux zijn uitgezonden. Telt niet: drama, nieuws, quizzen en sketchprogramma's.
Odgovori: Friends; The Big Bang Theory; Mr. Bean; Seinfeld; 'Allo 'Allo! 🚀; How I Met Your Mother; Modern Family; The Office; Fawlty Towers; Ja, zuster, nee zuster 🚀

### K1304_01 – Name een filmreeks met minstens drie delen.
Granice: Alleen filmreeksen of vervolgen met minstens drie films; losse films, tv-series en stripreeksen tellen niet.
Odgovori: Star Wars; Harry Potter; James Bond; De Heer der Ringen; Indiana Jones; Terug naar de toekomst; Jurassic Park; Toy Story; Shrek; Pirates of the Caribbean; Fast & Furious; Mission: Impossible; Die Hard; Rocky; De Terminator; The Matrix; Alien; De Pate; Star Trek; Ice Age; Ik, Ik en Ik; Kung Fu Panda; Home Alone; Men in Black; De Hongerspelen; Twilight; Transformers; Mad Max; Madagascar; Planet of the Apes; Austin Powers 🚀; Final Destination 🚀

### K1304_02 – Name een monster of schurk uit een horrorfilm.
Granice: Figuren uit horrorfilms (monsters, moordenaars, spoken, demonen); figuren uit andere films, boeken of games tellen niet.
Odgovori: Dracula; Frankenstein's monster; Pennywise; Freddy Krueger; Nosferatu; De Mummie; De weerwolf; Jason Voorhees; Michael Myers; Chucky; Leatherface; Xenomorph; Norman Bates; Ghostface; Pinhead; Candyman; Gremlins; Jack Torrance; Pazuzu; Babadook 🚀; Sadako 🚀

### K1305_01 – Noem een supermodel of modeicoon die wereldwijd bekend is.
Granice: Telt: (super)modellen en stijlicoons die wereldwijd bekend zijn, ook overleden. Geen modeontwerpers, geen merken, geen actrices zonder modellenwerk.
Odgovori: Kate Moss; Naomi Campbell; Cindy Crawford; Claudia Schiffer; Linda Evangelista; Christy Turlington; Tyra Banks; Gisele Bündchen; Heidi Klum; Twiggy; Iman; Doutzen Kroes; Carla Bruni; Jerry Hall 🚀; Veruschka 🚀

### K1305_02 – Noem een liedje dat wereldwijd bekend is geworden door een film.
Granice: Telt: liedjes die door een film beroemd zijn geworden, doordat ze speciaal voor de film zijn geschreven of erin gebruikt worden. Geen albums, geen artiesten, geen filmtitels.
Odgovori: Unchained Melody; My Heart Will Go On; Eye of the Tiger; Stayin' Alive; Take My Breath Away; Footloose; What a Feeling; Let It Go; Somewhere Over the Rainbow; Singin' in the Rain; Mrs. Robinson; Gonna Fly Now; Shallow; Skyfall; Hakuna Matata; Under the Sea; Ghostbusters; Hallelujah 🚀; Bohemian Rhapsody 🚀

### K1306_01 – Noem een internationale serie of docu-serie van na 2010 die via een streamingdienst zoals Netflix, Disney+, Prime Video, Apple TV+ of HBO Max te zien is.
Granice: Telt: series van buiten de Benelux, uitgebracht sinds 2010, beschikbaar op een streamingdienst. Telt niet: films, Nederlandse, Vlaamse of Luxemburgse producties, en oudere series die alleen op lineaire tv zijn uitgezonden.
Odgovori: Stranger Things; Squid Game; Game of Thrones; The Crown; Money Heist; Peaky Blinders; The Witcher; Bridgerton; Black Mirror; Ted Lasso; The Last of Us; Wednesday; Sex Education; The Boys; Succession; Euphoria; Lupin; Ozark; Narcos; Better Call Saul; Fleabag; Chernobyl; Tiger King 🚀; Dark 🚀; Mindhunter

### K1401_01 – Name een rockband (geen solo-artiest) uit eender welk land ter wereld die in de Benelux bekend is.
Granice: Elke rockgroep uit de hele wereld telt mee, ook Benelux-bands; solo-artiesten en bands zonder rockstijl tellen niet mee.
Odgovori: Queen; Rolling Stones; The Beatles; Led Zeppelin; Pink Floyd; AC/DC; Metallica; Guns N' Roses; Nirvana; Red Hot Chili Peppers; U2; Deep Purple; Scorpions; Rammstein; Kiss; The Who; Foo Fighters; Linkin Park; Green Day; Iron Maiden; Black Sabbath; Radiohead; Oasis; The Doors; Eagles; Dire Straits; Bon Jovi; Aerosmith; Muse; Golden Earring; Pearl Jam; Arctic Monkeys; Motörhead; The Clash; Status Quo 🚀; The Darkness 🚀

### K1402_01 – Noem een wereldberoemde instrumentalist (viool, piano, gitaar, saxofoon of een ander instrument) die in België, Nederland of Luxemburg is geboren.
Granice: Alleen instrumentalisten tellen, geen zangers of dirigenten. De speler moet in België, Nederland of Luxemburg geboren zijn; het land waar de musicus later werkte telt niet.
Sumnjivo: malo odgovora (9)
Odgovori: André Rieu; Django Reinhardt; Toots Thielemans 🚀; Janine Jansen; Candy Dulfer; Eugène Ysaÿe; Arthur Grumiaux; Jan Akkerman; Gustav Leonhardt 🚀

### K1403_01 – Noem een danssoort die in België, Luxemburg of Nederland bekend is.
Granice: Telt elke dans die op bals, in clubs, op feesten of op het podium wordt gedanst, inclusief volks- en gezelschapsdansen. Telt niet: sportonderdelen zonder dansstijl, losse danspassen of dansbewegingen en dansen die maar in één land bekend zijn.
Odgovori: Walsen; Tango; Salsa; Ballet; Hiphop; Samba; Rumba; Cha-cha-cha; Polka; Charleston 🚀; Breakdance; Twist; Flamenco; Swing; Jive; Foxtrot; Bachata; Tapdans; Boogie-woogie; Discofox; Jazzdans; Menuet; Quickstep; Merengue; Kizomba 🚀; Lambada; Mazurka; Quadrille; Line dance

### K1404_01 – Noem iets wat je meeneemt naar een festival in België, Nederland of Luxemburg om te kamperen of om je tegen weer en wind te beschermen.
Granice: Alleen spullen die je zelf meeneemt voor kamperen, kleding of buitenuitrusting; geen eten, drank, tickets of muziekapparatuur.
Odgovori: Tent; Slaapzak; Slaapmat; Luchtbed; Kampeerstoel; Regenjas; Regenponcho; Rubberlaarzen; Zonnebril; Pet; Zonnehoed; Zonnecrème; Oordopjes; Powerbank; Hoofdlamp; Rugzak; Drinkfles; Paraplu; Handdoek; Haringen; Zeil; Kampeerkooktoestel; Opblaasbare eenhoorn 🚀; Kaartspel 🚀

### K1405_01 – Noem een operazanger of operazangeres die bekend is van de opera, uit welke periode of welk land ook.
Granice: Telt elke zanger of zangeres die bekend is geworden met operarollen, uit elke periode; niet mee tellen: popartiesten of musicalzangers zonder operacarrière, en koren.
Odgovori: Maria Callas; Luciano Pavarotti; Plácido Domingo; Enrico Caruso; José Carreras; Andrea Bocelli; Cecilia Bartoli; Renée Fleming; Anna Netrebko; Jonas Kaufmann; Joan Sutherland; Montserrat Caballé; Kiri Te Kanawa; Elisabeth Schwarzkopf; José van Dam; Juan Diego Flórez; Rolando Villazón; Dietrich Fischer-Dieskau; Fjodor Sjaljapin; Jard van Nes 🚀; Nellie Melba 🚀

### K1406_01 – Noem een wereldberoemd album van een internationale artiest dat ook in België, Luxemburg en Nederland bekend is.
Granice: Alleen de albumtitel telt, niet de artiest of een single. Studioalbums van internationale artiesten; geen compilaties, geen losse nummers.
Odgovori: Thriller; Abbey Road; Sgt. Pepper's Lonely Hearts Club Band; The Dark Side of the Moon; Nevermind; Hotel California; Let It Be; Revolver; Back in Black; Rumours; Appetite for Destruction; Purple Rain; Born to Run; The Joshua Tree; Led Zeppelin IV 🚀; Brothers in Arms; Kind of Blue; OK Computer; Pet Sounds; Random Access Memories; Lemonade; The Velvet Underground & Nico 🚀; Whats Going On