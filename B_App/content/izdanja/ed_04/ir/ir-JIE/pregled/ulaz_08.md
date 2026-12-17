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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2004_02 – Numește o maimuță sau o maimuță antropoidă care poate fi văzută într-o grădină zoologică din regiune.
Granice: Orice specie de maimuță sau de antropoid dintr-o grădină zoologică este corectă; lemurii nu contează.
Odgovori: cimpanzeu; gorilă; orangutan; babuin; gibon; macacul rhesus; mandril; capucin; bonobo 🚀; siamang 🚀; uistiță; colobus; langur; mangabei; macacul magot

### K2005_01 – Numește un fluture sau o molie care trăiește în natură în această regiune.
Granice: Specie sau tip cunoscut de fluture ori molie, care trăiește în natură în cel puțin una dintre țările regiunii (AL, BG, GR, MD, RO). Nu se acceptă nume de genuri sau familii, nici insecte din colecții sau din case.
Odgovori: Fluturele-de-varză; Fluturele-pav; Fluturele-rândunică; Fluturele-lămâiță; Molia-de-mătase; Fluturele-amiral; Fluturele-urzicii; Fluturele-albastru; Fluturele-Apollo; Capul-de-mort 🚀; Fluturele-doliu 🚀

### K2006_01 – Name o rasă de cal sau de ponei.
Granice: Orice rasă de cal sau ponei, inclusiv cele cunoscute din alte țări ale regiunii; nu contează măgari, catâri, hibrizi sau termeni generali precum „cal de tracțiune”.
Odgovori: Arab; Pur-sânge englez; Shetland; Lipițan; Lipizzaner; Andaluz; Percheron; Haflinger; Welsh; Frizian; Huțul; Quarter Horse; Pindos 🚀; Skyros 🚀

### K2101_01 – Numește un pom fructifer care crește în Europa de Sud-Est.
Granice: Pomi care dau fructe comestibile; arbuști cu fructe (mur, zmeur, coacăz) și pomi cu nuci sau alune nu contează.
Sumnjivo: preklapanje 0.31
Odgovori: Măr; Păr; Cireș; Prun; Vișin; Cais; Piersic; Gutui; Smochin; Măslin; Lămâi; Portocal; Dud; Corn 🚀; Zarzăr; Nespola 🚀

### K2102_01 – Numește o plantă care crește de la sine pe câmpuri, pe marginea drumurilor sau în grădini.
Granice: Plante sălbatice care apar nesemănate pe câmpuri, pe marginea drumurilor sau în grădini; nu flori cultivate și nu flori de pajiște.
Sumnjivo: preklapanje 0.38
Odgovori: Păpădie; Urzică; Măcriș; Lobodă; Pălămidă; Pătlagină; Ciulin; Mac; Volbură; Pir târâtor; Coada-calului 🚀; Brușturele 🚀; Mușețel; Traista-ciobanului; Știr; Coada-șoricelului

### K2104_01 – Numește un cactus sau o plantă suculentă ținută ca plantă de casă.
Granice: Plantă cu frunze sau tulpini groase care stochează apă, cultivată în casă, pe pervaz sau în ghiveci; plantele de grădină și tufele sălbatice nu contează.
Odgovori: Aloe vera; Crassula ovata; Opuntia; Schlumbergera; Echeveria 🚀; Kalanchoe; Agave; Echinocactus grusonii; Haworthia; Mammillaria; Echinopsis; Lithops 🚀; Euphorbia milii

### K2106_01 – Numește o boabă moale, comestibilă, care se mănâncă proaspătă sau se folosește la dulceață.
Granice: Fructe mici și moi, nu nuci sau semințe cu coajă tare; nu se pun în categoria fructelor de arbore cu coajă tare.
Sumnjivo: malo odgovora (9)
Odgovori: Căpșună; Zmeură; Mură; Afină; Coacăz; Agrișă; Strugure; Cătină 🚀; Merișor 🚀

### K2106_02 – Numește un arbust folosit în Europa de Sud-Est pentru garduri vii sau ca plantă ornamentală în grădini.
Granice: Arbuști, nu arbori; trebuie să fie plantat în garduri sau ca decorativ în grădini, nu doar crescut în pădure.
Odgovori: Liliac; Trandafir; Cimișir; Ligustru; Forsițiu; Hortensie; Lavandă; Oleandru; Camelie 🚀; Păducel; Porumbar 🚀; Lemn câinesc

### K2202_01 – Numește un astronom sau un explorator al spațiului care s-a născut sau a lucrat în Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Persoană reală, născută sau activă în cel puțin una dintre aceste țări. Nu sunt admise personaje fictive, instituții sau astronomi și cosmonauți care nu au legătură cu regiunea.
Sumnjivo: malo odgovora (6)
Odgovori: Hermann Oberth; Dumitru Prunariu; Aristarh din Samos 🚀; Aleksandar Aleksandrov 🚀; Georgi Ivanov; Meton din Atena

### K2203_01 – Numește un fizician sau un chimist din această regiune.
Granice: Persoană născută sau care a activat în principal în Albania, Bulgaria, Grecia, Republica Moldova sau România; doar fizicieni și chimiști, nu matematicieni, medici sau ingineri.
Odgovori: Costin Nenițescu; Horia Hulubei; Ștefan Procopiu; Ilie Murgulescu; Ivan Stranski; Gheorghi Nadjakov; Dimitrie Hurmuzescu; Asen Zlatarov 🚀; Eugen Bădărău; Nicolae Vasilescu-Karpen 🚀

### K2204_01 – Numește un laureat al Premiului Nobel, cunoscut în Europa de Sud-Est.
Granice: Orice categorie și orice naționalitate; trebuie să fie o persoană (nu o instituție) care a primit efectiv Premiul Nobel.
Odgovori: Maica Tereza; Albert Einstein; Marie Curie; Ivo Andrić; Elie Wiesel; Herta Müller; Odysseas Elytis; Giorgos Seferis; Elias Canetti 🚀; George Emil Palade 🚀; Ilia Mecikov

### K2205_01 – Name un dezastru natural care a lovit sud-estul Europei (cutremur, inundație, erupție, secetă, alunecare de teren sau un eveniment cu nume).
Granice: Doar dezastre naturale din țările ligii (AL, BG, GR, MD, RO), fie tipuri de dezastre, fie evenimente concrete; nu accidente tehnice sau război.
Odgovori: Cutremur; Inundație; Secetă; Incendiu de pădure; Alunecare de teren; Avalanșă; Grindină; Erupție vulcanică; Erupția Santorini 🚀; Cutremurul de la Vrancea; Cutremurul din 1977; Cutremurul din 1940; Cutremurul din Durrës 2019; Cutremurul de la Kefalonia 1953 🚀; Cutremurul de la Salonic 1978

### K2205_02 – Name un vânt sau o furtună cu nume din sud-estul Europei (vânt regional, vânt local sau furtună cu nume propriu).
Granice: Doar vânturi regionale sau locale cu nume cunoscut și furtuni cu nume propriu din țările ligii; nu vânturi generice fără nume local.
Odgovori: Meltemi; Etesii; Crivăț; Košava; Sirocco; Bora; Boreas; Vardar 🚀; Ianos 🚀; Zorbas; Daniel

### K2206_01 – Numește o figură geometrică plană (2D), pe care o știi din școală sau din viața de zi cu zi.
Granice: Doar figuri plane, desenate pe hârtie sau pe ecran; nu corpuri 3D precum cub, sferă sau cilindru; nu litere, cifre sau semne de circulație.
Odgovori: cerc; pătrat; triunghi; dreptunghi; romb; trapez; oval; stea; inimă; paralelogram; hexagon; octogon; pentagon; elipsă; semicerc; sector; semilună 🚀; deltoid 🚀

### K2302_01 – Numește o revoltă, o revoluție sau o mișcare de independență din istoria Europei de Sud-Est.
Granice: Doar revolte, revoluții și mișcări de independență cu nume; războaie fără nume proprii și evenimente din afara regiunii nu contează.
Odgovori: Revoluția din 1848; Revoluția din 1821 (Eterie); Revoluția din 1989; Răscoala lui Tudor Vladimirescu; Răscoala lui Horea, Cloșca și Crișan; Răscoala din 1907; Răscoala din aprilie 1876; Răscoala de la Ilinden; Revolta lui Skanderbeg; Revolta lui Ali Pașa; Revolta din Creta (1866–1869) 🚀; Răscoala de la Kresna-Razlog 🚀; Revolta din 1997 (Albania)

### K2303_01 – Numește un grad militar sau o unitate a forțelor armate.
Granice: Vale: grad de soldat până la general sau de ofițer și subofițer din orice armă, ori unitate militară (de la pluton la divizie sau escadrilă). Nu valabile: arme, ministere, persoane concrete, ranguri civile sau polițienești.
Odgovori: general; colonel; maior; căpitan; locotenent; sublocotenent; sergent; caporal; soldat; plutonier; mareșal 🚀; amiral 🚀; brigadă; regiment; batalion; divizie; companie; pluton; corp de armată; escadrilă

### K2305_01 – Name un erou sau un monstru din mitologia antică (greacă sau tracică).
Granice: Doar personaje din mituri (eroi, monștri, creaturi); nu zei, nu oameni istorici, nu animale obișnuite.
Odgovori: Hercule; Ahile; Odiseu; Perseu; Theseu; Minotaurul; Medusa; Cerber; Sirenele; Pegas; Orfeu; Icar; Polifem; Hidra din Lerna; Chiron 🚀; Harpiile 🚀; Jason; Prometeu

### K2305_02 – Name o invenție sau o construcție din Antichitate.
Granice: Lucruri create până în anul 476 d.Hr.; nu descoperiri moderne, nu persoane, nu orașe.
Odgovori: Piramidele din Giza; Colosseum; Moneda metalică; Apeductul; Via Egnatia; Via Appia; Teatrul antic 🚀; Partenonul; Biblioteca din Alexandria; Scrierea cuneiformă; Papirusul; Calendarul egiptean; Șurubul lui Arhimede; Clepsidra; Mecanismul din Antikythera 🚀; Hipocaustul; Betonul roman

### K2306_01 – Name trupe sau artiști de muzică pop sau rock care au devenit populari din 1960 încoace în cel puțin trei dintre țările Albania, Bulgaria, Grecia, Moldova și România.
Granice: Trupe și artiști internaționali sau regionali, cunoscuți în cel puțin trei dintre aceste țări; nu se contează formații care au fost populare doar într-o singură țară.
Sumnjivo: preklapanje 0.36
Odgovori: The Beatles; Queen; ABBA; Rolling Stones; Led Zeppelin; Pink Floyd; Michael Jackson; Madonna; Elvis Presley; Bee Gees; Yanni; Nana Mouskouri 🚀; Holograf; Zdob și Zdub 🚀

### K2306_02 – Name jucării, jocuri sau modele care au fost populare în copilărie din 1960 încoace în cel puțin trei dintre țările Albania, Bulgaria, Grecia, Moldova și România.
Granice: Jucării, jocuri, mode și fenomene de copilărie, cunoscute în cel puțin trei dintre aceste țări; nu se contează jucării care au fost populare doar într-o singură țară.
Odgovori: Lego; Păpușa Barbie; Cubul lui Rubik; Hula-hoop; Monopoly; Domino; Hot Wheels; Tamagotchi 🚀; Yo-yo; Game Boy; Șotron; Furby; Slinky 🚀