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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0903_01 – Name en tillagad fisk- eller skaldjursrätt från Norden eller Baltikum.
Granice: Rätten ska vara tillagad (kokt, stekt, ugnsbakad eller gratinerad). Rå, rökt, gravad eller syrad fisk räknas inte, inte heller sill, soppor eller bara namnet på en fisk eller ett skaldjur.
Odgovori: Kräftor; Fiskbullar; Lutfisk; Fiskpinnar; Räksmörgås; Hummer; Skagenröra; Fiskkakor; Fiskgratäng; Stekt rödspätta; Fiskgryta; Plokkfiskur 🚀; Kalakukko 🚀

### K0904_01 – Nämn en frukt som säljs i matvarubutiker i Norden och Baltikum.
Granice: Bara hela, färska frukter som säljs som de är; ingen juice, sylt, torkad frukt eller konserv. Grönsaker som gurka, paprika och tomat räknas inte.
Odgovori: Banan; Äpple; Apelsin; Päron; Citron; Lime; Mandarin; Clementin; Grapefrukt; Pomelo; Kiwi; Mango; Ananas; Vattenmelon; Honungsmelon; Druvor; Jordgubbar; Hallon; Blåbär; Lingon; Björnbär; Körsbär; Plommon; Persika; Nektarin; Aprikos; Fikon; Dadlar; Granatäpple; Passionsfrukt 🚀; Tranbär 🚀; Avokado; Kokosnöt; Papaya; Kvitten

### K0905_01 – Nämn ett märke av mineralvatten eller flaskvatten från Norden eller Baltikum.
Granice: Endast märkesnamn, inte vattentyp (t.ex. bubbelvatten) eller kranvatten; märket ska komma från regionen.
Sumnjivo: malo odgovora (6)
Odgovori: Ramlösa; Voss; Icelandic Glacial 🚀; Farris; Aqua d'Or; Birštonas 🚀

### K0906_01 – Name ett salt snacks, till exempel chips eller nötter, som säljs i flera länder i regionen.
Granice: Chips, nötter, popcorn, kringlor och liknande salta snacks. Inte söta godis och inte choklad.
Odgovori: Potatischips; Salta nötter; Pringles; Lay's; Doritos; Cheetos; Tortillachips; Popcorn; Cashewnötter; Pistagenötter; Mandlar; Ruffles 🚀; Saltkringlor 🚀

### K0906_02 – Name ett godis som inte är choklad, till exempel tuggummi, lakrits eller karameller, som säljs i flera länder i regionen.
Granice: Tuggummi, karameller, lakrits, gelégodis, klubbor och hårda godisar. Ingen choklad och inga bakverk.
Odgovori: Tuggummi; Gummibjörnar; Lakrits; Vingummi; Karameller; Skittles; Chupa Chups; Klubbor; Mentos; Kola; Polkagris 🚀; Salmiakki 🚀

### K1001_01 – Name ett tillbehör som man kan köpa i butik och montera eller lägga in i bilens kupé.
Granice: Saker för bilens inredning och bekvämlighet; inga reservdelar till motorn, inga däck och inga saker som sitter utanför bilen.
Odgovori: Solskydd; Mattor; Doftgran; Mobilhållare; Nackkudde; Sätesskydd; Barnstol; Billaddare; Ryggkudde; Rattskydd; Kylbox; Bagagematta; Bilstereo; Navigator; Dashcam; Solgardin; Bagagenät; Kopphållare; Armstöd; Sitsvärmare; Massagekudde; Ljudisoleringsmatta; Kaffebryggare för 12 volt 🚀; Dammsugare för 12 volt 🚀

### K1001_02 – Name ett fysiskt föremål som många brukar ha i handskfacket i bilen.
Granice: Fysiska saker, inga dokument (papper med juridiska uppgifter); bara sådant som ofta ligger i handskfacket.
Odgovori: Solglasögon; Servetter; Pennor; Tuggummi; Godis; Vinterhandskar; Läppbalsam; Näsdukar; Mynt; Laddkabel; Ficklampa; Parkeringsskiva; Vägkarta; Isskrapa; Reservnyckel; Handsprit; Plåster; Hårsnoddar; Snus 🚀; Pennkniv 🚀

### K1002_02 – Nämn en liten stadsbil (småbil) som säljs i Norden eller Baltikum.
Granice: Endast namnet på en kompakt småbil eller stadsbil, en modell per svar; inga märken ensamma, inga motortyper eller utrustningsnivåer.
Odgovori: Toyota Aygo; Peugeot 108; Citroën C1; Kia Picanto; Hyundai i10; Volkswagen up!; Škoda Citigo; Fiat Panda; Fiat 500; Renault Twingo; Smart ForTwo 🚀; Ford Ka; Opel Corsa; Seat Mii; Dacia Spring; Mitsubishi Space Star 🚀; Toyota Yaris; Suzuki Swift; Nissan Micra; Renault Clio; Hyundai i20; Suzuki Alto

### K1003_01 – Nämn en bildel som slits ut och måste bytas.
Granice: Delar med begränsad livslängd som byts vid slitage eller efter viss tid; inga vätskor; inga däck.
Odgovori: Bromsklossar; Tändstift; Torkarblad; Glödlampa; Batteri; Bromsskiva; Stötdämpare; Luftfilter; Oljefilter; Bränslefilter; Kopplingslamell; Tandrem; Drivrem; Drivaxel; Lambdasond; Tändspole; Glödstift; Kulled; Motorfäste 🚀; Gasvajer 🚀

### K1003_02 – Nämn ett märke av motorolja eller bensin som säljs på bensinstationer.
Granice: Varumärken för motorolja eller bränsle (bensin, diesel); inga bilmärken; bensinstationskedjor räknas när de säljer eget bränsle.
Odgovori: Shell; Castrol; Total; Esso; Neste; Circle K; Statoil; OKQ8; Mobil; Preem; St1; Texaco; Valvoline; Motul; Q8 🚀; Teboil; Repsol; Liqui Moly; Elf; Bardahl 🚀

### K1004_01 – Name något man brukar ha i bagageutrymmet på bilen.
Granice: Föremål som folk brukar ha i bagageutrymmet. Inte bilens delar och inte nödutrustning för punktering, haveri eller att fastna.
Odgovori: Inköpskassar; Filt; Vattenflaska; Paraply; Hundbur; Barnvagn; Isskrapa; Handduk; Kylväska; Golfbag; Fotboll; Soppåse; Campingstol; Parasoll; Returflaskor 🚀; Julgran 🚀

### K1005_01 – Name ett hushållsapparat eller föremål som man sätter i ett eluttag i ett hushåll i Norden och Baltikum
Granice: Apparater och enheter som drivs av nätström (230 V) via uttag. Inte batteridrivna, inte USB-laddade och inte inbyggda installationer som elcentral eller golvvärme.
Sumnjivo: preklapanje 0.44
Odgovori: Kylskåp; Tvättmaskin; Diskmaskin; Dammsugare; Mikrovågsugn; Elkokare; Brödrost; Spis; Kaffebryggare; Strykjärn; Hårtork; Frys; Fläkt; Kylbox 🚀; Julgransbelysning 🚀; Tv

### K1005_02 – Name en enhet i ett hushåll i Norden och Baltikum som laddas eller drivs via USB
Granice: Enheter som laddas eller drivs via USB-kabel eller USB-port. Inte själva kablarna, inte nätdrivna apparater och inte enheter som bara använder ett vanligt eluttag.
Odgovori: Mobiltelefon; Surfplatta; Trådlösa hörlurar; Powerbank; Smartklocka; Bärbar dator; E-läsare; Bärbar högtalare; Fitnessarmband; Elektrisk tandborste 🚀; Trådlös datormus; Handkontroll; Actionkamera; Lysdiodlampa; USB-kylskåp 🚀

### K1006_01 – Nämn ett märke av TV, ljudutrustning eller hushållsapparater.
Granice: Tillverkarens märke för TV, hifi/ljud eller vitvaror som säljs i regionen. Inte butikskedjor (t.ex. Elgiganten), inte datorer eller mobiltelefoner.
Odgovori: Electrolux; Bang & Olufsen; Samsung; LG; Sony; Philips; Panasonic; Bosch; Siemens; Miele; AEG; Whirlpool; Sharp; Bose; JBL; Yamaha; Sonos; Hisense; TCL; Toshiba; Grundig; Pioneer; Technics; Hitachi; Kenwood; Sennheiser; Harman Kardon; Asko 🚀; Gorenje; Indesit; Zanussi; Hotpoint; Vestel; Denon; Marantz; Loewe; Blaupunkt; Vestfrost 🚀

### K1006_02 – Nämn en elektrisk apparat eller lampa som normalt står i ett vardagsrum.
Granice: Apparat eller lampa som hör hemma i vardagsrummet. Inte möbler, inte apparater för kök, badrum eller personlig vård.
Odgovori: TV; Spelkonsol; Golvlampa; Högtalare; Blu-ray-spelare; Radio; Router; Soundbar; Streamingbox; Digitalbox; Smarthögtalare; Förstärkare; Projektor; Elektrisk eldstad 🚀; Luftrenare 🚀

### K1101_02 – Name ett välkänt läkemedel i form av tablett eller kräm som säljs i flera länder i Norden och Baltikum.
Granice: Endast varumärken (inga generiska ämnesnamn) för tabletter eller krämer/salvor. Inga sprayer, droppar, sirap eller pulver.
Odgovori: Nurofen; Imodium; Alvedon; Panodil; Ipren; Voltaren; Bepanthen; Canesten; Zyrtec; Claritin; Fenistil 🚀; Alka-Seltzer 🚀

### K1103_01 – Nämn en medicinsk behandling eller terapi som används i Norden eller Baltikum.
Granice: Metoder som ges till patienter, t.ex. behandlingar och terapier. Inte läkemedel, sjukdomar, läkare eller kirurgiska ingrepp.
Odgovori: Akupunktur; Kognitiv beteendeterapi; Strålbehandling; Kemoterapi; Fysioterapi; Massage; Dialys; Psykoterapi; Osteopati; Ergoterapi; IVF; Kiropraktik; Homeopati; Logopedi; Kryoterapi; Ljusterapi; Rotbehandling; Gyttjebehandling 🚀; Reflexologi; Hirudoterapi 🚀

### K1104_01 – Nämn en mat som man i Norden eller Baltikum anser vara hälsosam.
Granice: Endast livsmedel som äts som mat – inga kosttillskott, tabletter, medicin eller örtteer.
Sumnjivo: preklapanje 0.36
Odgovori: Lax; Blåbär; Havregryn; Rågbröd; Sill; Lingon; Morot; Äpple; Kål; Surkål; Kefir; Rödbeta; Hjortron 🚀; Havtorn 🚀

### K1105_01 – Nämn en skyddsutrustning som används vid idrott.
Granice: Namngiven utrustning som skyddar kroppen vid idrott eller träning. Inte vanliga kläder eller skor, och inte skador eller kroppsdelar.
Odgovori: Cykelhjälm; Ishockeyhjälm; Benskydd; Knäskydd; Armbågsskydd; Bröstskydd; Tandskydd; Skyddsglasögon; Ryggskydd 🚀; Ridskyddsväst 🚀; Handledsskydd; Axelskydd

### K1105_02 – Nämn en namngiven stretching- eller konditionsövning.
Granice: Namngiven övning för stretching eller kondition. Inte allmänna ord som stretcha eller träna, inte sporter som löpning eller simning, och inte redskap.
Odgovori: Armhävning; Knäböj; Utfall; Plankan; Situp; Burpee; Hopp-jack; Bergsklättrare; Dips; Marklyft; Höftlyft; Kobra 🚀; Nedåtvänd hund 🚀; Barnposition; Katt-ko; Hamstringsstretch; Quadstretch; Vadsträckning; Bröststräckning; Solhälsning; Framåtböj; Tåhävning