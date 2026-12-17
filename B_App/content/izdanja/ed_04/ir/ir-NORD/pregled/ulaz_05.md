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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1106_01 – Nämn ett kosmetiskt produkt som används i ansiktet.
Granice: Make-up och hudvård för ansiktet; inte för ögon, läppar, naglar eller kroppen.
Odgovori: Foundation; Puder; Ansiktskräm; Concealer; Rouge; Ansiktsmask; Ansiktstvätt; Bronzer 🚀; Primer; BB-kräm; Ansiktsserum; Ansiktstonic; Peeling; Highlighter; Konturpuder 🚀; CC-kräm; Ansiktsolja

### K1106_02 – Nämn ett parfymmärke som säljs i Norden och Baltikum.
Granice: Endast namn på parfymmärken (varumärken); inte enskilda dofter eller produktnamn.
Odgovori: Chanel; Dior; Giorgio Armani; Calvin Klein; Gucci; Yves Saint Laurent; Hugo Boss; Lancôme; Guerlain; Givenchy; Prada; Versace; Dolce & Gabbana; Burberry; Hermès; Tom Ford; Estée Lauder; Kenzo; Davidoff; Bvlgari; Valentino; Ralph Lauren; Jean Paul Gaultier; Paco Rabanne; Lacoste; Thierry Mugler; Elizabeth Arden; Diptyque; Jo Malone; Montblanc; Issey Miyake; Carolina Herrera; Marc Jacobs; Cartier; Michael Kors; Byredo 🚀; Le Labo 🚀; Azzaro; Nina Ricci; Rochas; Lalique; Creed

### K1201_01 – Nämn en typ av kappa eller jacka.
Granice: Typer av ytterplagg som kappa eller jacka. Inga material, skor, mössor eller tröjor.
Odgovori: Jacka; Kappa; Vinterjacka; Parka; Dunjacka; Regnjacka; Vindjacka; Fleecejacka; Blazer; Bomberjacka; Trenchcoat; Överrock; Mackintosh; Skaljacka; Softshelljacka; Pufferjacka; Skidjacka; Pälskappa; Anorak; Täckjacka; Pea coat; Vaxjacka; Toppatakki; Duffelcoat 🚀; Ulster 🚀

### K1202_01 – Name ett badplagg eller strandtillbehör.
Granice: Saker man har på sig eller tar med till stranden eller poolen; inga platser, inga simsätt.
Odgovori: Bikini; Baddräkt; Badbyxor; Handduk; Solglasögon; Solhatt; Flip-flops; Solkräm; Strandboll; Badmössa 🚀; Simglasögon; Badlakan; Badrock; Sarong 🚀

### K1202_02 – Name ett träningsplagg.
Granice: Kläder som man bär vid sport eller träning; inga skor, redskap eller bollar.
Odgovori: Träningsbyxor; T-tröja; Träningsshorts; Träningstights; Sportbh; Träningströja; Linne; Sweatshirt; Hoodie; Träningsoverall; Vindjacka 🚀; Fleecejacka; Kompressionstights; Keps; Kompressionsstrumpor 🚀

### K1203_01 – Nämn ett skomärke som är känt i flera länder i Norden eller Baltikum.
Granice: Varumärke eller tillverkare av skor. Inte butikskedjor, inte skotyper eller modellnamn och inte allmänna ord för skor.
Odgovori: Ecco; Nike; Adidas; Puma; Geox; Clarks; Dr. Martens; Converse; Birkenstock; Crocs; Timberland; Salomon; Bata 🚀; Tretorn; Vagabond; Kavat; Gabor; Rieker; Hummel; Nokian 🚀; Sanita; Viking; Aku; Sorel; Superga

### K1204_01 – Nämn ett textilt föremål för hemmet, till exempel handduk eller lakan.
Granice: Textilier i bostaden, till exempel sängkläder, handdukar, gardiner och dukar. Inte kläder och inte möbler.
Odgovori: handduk; lakan; täcke; örngott; påslakan; filt; gardin; bordsduk; servett; diskhandduk; överkast 🚀; vaxduk 🚀

### K1204_02 – Nämn ett mönster på tyg eller kläder, till exempel ränder eller rutor.
Granice: Mönster som upprepas på tyg eller plagg, till exempel ränder, rutor eller blommor. Inte färger, inte tygsorter och inte plagg.
Odgovori: ränder; rutor; prickar; blommönster; paisley; leopardmönster; kamouflagemönster; zebramönster; tartan; pepitarutor; ikat 🚀; hundtand 🚀

### K1205_01 – Name en väska eller ett fodral som man tar med på resan.
Granice: Resgods och reseväskor, t.ex. koffert, ryggsäck eller necessär; inga handväskor, axelväskor eller plånböcker.
Odgovori: Resväska; Koffert; Ryggsäck; Duffelväska; Weekendbag; Necessär 🚀; Kappsäck 🚀; Dagsryggsäck; Midjeväska; Passfodral; Packpåse; Skoväska; Sjöväska; Vattentät säck

### K1301_01 – Nämn en spionfilm eller spionserie som är känd i Norden eller Baltikum.
Granice: Räknas: titel på en spionfilm eller spionserie om agenter eller underrättelsetjänst. Räknas inte: enbart figurnamn som James Bond eller Jason Bourne, och inte andra typer av kriminalfilmer eller deckare.
Odgovori: Skyfall; Goldfinger; Casino Royale; Dr. No; Spectre; Mission: Impossible; Kingsman; The Bourne Identity; Homeland; Spooks; Killing Eve; The Americans; Tinker Tailor Soldier Spy; The Night Manager; Alias; Salt; Mata Hari; Slow Horses; Johnny English 🚀; Austin Powers 🚀

### K1302_01 – Nämn ett magiskt väsen från sagor, folksagor eller folktro i Norden eller Baltikum (t.ex. häxor, dvärgar, jättar, älvor, troll, varulvar).
Granice: Räknas: väsen från sagor, legender och folktro i regionen. Räknas inte: figurer från moderna barnböcker, serier eller filmer, gudar och vanliga människor.
Odgovori: troll; tomte; dvärg; alv; häxa; varulv; jätte; näcken; sjöjungfru; huldra; skogsrå; vätte; vittra; lindorm; huldufólk; mara; hiisi 🚀; haltija; lauma; kaukas; kratt 🚀; strömkarl

### K1303_01 – Name ett matlagnings-, bak- eller renoveringsprogram på TV som har visats i Norden eller Baltikum.
Granice: Titel eller programledare för matlagning, bakning eller renovering; inte allmänna quiz eller underhållningsprogram.
Sumnjivo: malo odgovora (5)
Odgovori: MasterChef; Gordon Ramsay; Jamie Oliver; Kitchen Nightmares 🚀; Hell's Kitchen 🚀

### K1303_02 – Name en komediserie i sitcomformat som har visats i Norden eller Baltikum.
Granice: Humoristisk serie med avsnitt i sitcomformat; inte drama, nyheter, sketchprogram eller kriminalserier.
Odgovori: Friends; The Big Bang Theory; Mr. Bean; The Simpsons; Seinfeld; How I Met Your Mother; The Office; Cheers; Frasier; Fawlty Towers 🚀; Blackadder 🚀

### K1304_01 – Nämn en skräckfilmsfigur eller skräckfilmsmonster – ett monster eller en skurk som huvudsakligen förekommer i skräckfilmer.
Granice: Endast varelser och skurkar från skräckfilmer (också monster från skräckkomedier). Inte skurkar från thrillers, deckare eller actionfilmer, inte rena filmtitlar och inte bara skådespelare.
Odgovori: Dracula; Frankensteins monster; Freddy Krueger; Mumien; Varulven; Jason Voorhees; Michael Myers; Chucky; Pennywise; Gremlins 🚀; Leatherface; Samara; Ghostface; Annabelle; Xenomorph; Nosferatu; Pinhead 🚀; Candyman; Pazuzu; Jigsaw

### K1304_02 – Nämn en filmserie med minst tre filmer – filmer som hör ihop i samma värld eller med samma figurer.
Granice: Endast filmserier med minst tre delar. Inte enskilda filmer, inte uppföljare med bara två delar och inte TV-serier.
Odgovori: Star Wars; Harry Potter; Sagan om ringen; James Bond; Jurassic Park; Indiana Jones; Tillbaka till framtiden; Mission: Impossible; Fast & Furious; Piratarna i Karibien; Terminator; Matrix; Toy Story; Shrek; Rocky; Avengers; Olsen-banden 🚀; Pippi Långstrump 🚀; Hungerspelen; Mad Max; Rambo; Die Hard; Alien; Predator; Scream; Halloween; Istiden

### K1305_01 – Nämn en känd komiker eller humorist från Norden eller Baltikum.
Granice: Personer som är kända för komik på scen, i TV eller film; inte bara för dramatiska roller.
Odgovori: Lasse Åberg; Dirch Passer; Tage Danielsson; Robert Gustafsson; Casper Christensen; Vesa-Matti Loiri; Harald Eia; Spede Pasanen; Jesper Klein; Victor Borge 🚀; Jón Gnarr 🚀

### K1306_01 – Name en internationell tv-serie från de senaste ca 15 åren som streamas på plattformar som Netflix, Disney+ eller HBO Max.
Granice: Serier från utlandet (inte nordiska eller baltiska produktioner) med premiär ungefär sedan 2010, som finns på streamingtjänster. Filmer, äldre serier och nordiska eller baltiska produktioner räknas inte.
Odgovori: Stranger Things; Squid Game; The Crown; Money Heist; Peaky Blinders; The Witcher; Bridgerton; Wednesday; The Last of Us; Black Mirror; Emily in Paris 🚀; Dark; Ted Lasso; The Bear; Succession; Euphoria; Lupin; Sex Education; The Mandalorian; House of the Dragon; Narcos; Shogun; Severance; Brooklyn Nine-Nine 🚀; The Umbrella Academy

### K1306_02 – Name en tv-serie eller tecknad serie för barn som många i regionen såg som liten.
Granice: Serier och tecknade serier som är gjorda för barn, från vilket årtionde och land i regionen som helst. Filmer, vuxenserier och enskilda avsnitt räknas inte.
Odgovori: Pippi Långstrump; Mumin; Bamse; Rasmus Klump; Pelle Svanslös; Ronja Rövardotter; Tatu och Patu 🚀; Pikku Kakkonen; Latibær 🚀; Bolibompa; Stundin okkar; Hakkebakkeskogen

### K1401_01 – Nämn en kvinnlig soloartist från Norden eller Baltikum.
Granice: Räknas: kvinnor som framträder som soloartister (inte i band eller duo), från vilket land som helst i regionen och på vilket språk som helst.
Odgovori: Björk; Robyn; Lykke Li; Loreen; Zara Larsson; Tove Lo; Sigrid; Aurora; Sissel Kyrkjebø; Carola; Veronica Maggio; Agnes Obel; Susanne Sundfør; Oh Land; Mø; Medina; Anne Linnet; Sanna Nielsen; Tove Styrke; Samanta Tīna; Kerli; Chisu; Eivør 🚀; Gitte Hænning 🚀; Emilíana Torrini; Kari Bremnes; Hanne Boel; Lisa Ekdahl; Hera Björk; Anna Abreu; Erika Vikman; Miriam Bryant

### K1402_01 – Name en världskänd instrumentalist från Norden eller de baltiska länderna.
Granice: Räknas: musiker som spelar ett instrument (klassisk, jazz, rock eller pop), född eller verksam i ett av de nio länderna och känd utanför hemlandet. Räknas inte: sångare, dirigenter, enbart kompositörer och DJ:ar.
Odgovori: Benny Andersson; Lars Ulrich; Victor Borge 🚀; Jan Garbarek; Esbjörn Svensson; Ole Bull 🚀; Niels-Henning Ørsted Pedersen; Svend Asmussen; Gidon Kremer; Truls Mørk; Nikolaj Znaider; Terje Rypdal; Nils Petter Molvær; Ulf Wakenius; Víkingur Ólafsson; Ólafur Arnalds; Pekka Kuusisto; Eivind Aarset; Lars Danielsson