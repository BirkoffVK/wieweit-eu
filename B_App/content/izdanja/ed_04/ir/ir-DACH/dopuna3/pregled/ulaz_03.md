# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "DACH" (countries: AT, CH, DE, LI). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Deutsch.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\dopuna3\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D32002_01 – Nenne eine Hunderasse, die als Herdenschutzhund Schafe oder Ziegen vor Raubtieren bewacht.
Granice: Gilt nur für Rassen, die Herden bewachen und verteidigen; reine Hütehunde, die Tiere nur treiben, zählen nicht.
Odgovori: Pyrenäenberghund; Maremmano-Abruzzese; Kangal; Komondor 🚀; Kuvasz; Akbash; Estrela-Berghund; Tatra-Hirtenhund; Sarplaninac; Slowakischer Čuvač 🚀

### D32004_01 – Nenne ein Wildtier, das in Asien heimisch ist und in einem Zoo gezeigt wird.
Granice: Gezählt werden nur wild lebende Tierarten, deren natürliches Verbreitungsgebiet in Asien liegt (einschließlich asiatischer Inseln wie Sumatra oder Borneo); Haustiere wie Kamele oder Yaks und Tiere, die nur in Europa vorkommen, zählen nicht.
Odgovori: Tiger; Asiatischer Elefant; Großer Panda; Kleiner Panda; Orang-Utan; Japanmakake; Gibbon; Indisches Panzernashorn; Blauer Pfau; Schneeleopard; Mandarinente; Komodowaran 🚀; Sikahirsch; Gaur; Lippenbär; Kragenbär; Przewalski-Pferd; Manul 🚀

### D32103_01 – Nenne einen Pilz, der im Wald wächst und giftig oder tödlich giftig ist.
Granice: Zählt jeder Waldpilz, der für Menschen giftig oder tödlich giftig ist; Speisepilze und nur ungenießbare Pilze ohne Giftwirkung zählen nicht.
Odgovori: Grüner Knollenblätterpilz; Fliegenpilz; Weißer Knollenblätterpilz; Pantherpilz; Satanspilz; Kahler Krempling 🚀; Giftlorchel 🚀; Frühjahrs-Knollenblätterpilz; Gifthäubling; Ziegelroter Risspilz; Rosablättriger Rötling

### D32105_01 – Nenne ein Gemüse, das man im eigenen Garten oder Schrebergarten anbauen kann.
Granice: Zählt jedes Gemüse, das in Hausgärten oder Kleingärten in Deutschland, Österreich, der Schweiz oder Liechtenstein üblicherweise angebaut wird; Kräuter, Obst und Getreide zählen nicht.
Sumnjivo: preklapanje 0.37
Odgovori: Tomate; Gurke; Karotte; Kartoffel; Zwiebel; Kopfsalat; Zucchini; Radieschen; Paprika; Buschbohne; Erbse; Knoblauch; Lauch; Kohlrabi; Rote Bete; Spinat; Mangold; Kürbis; Sellerie; Weißkohl; Rotkohl; Wirsing; Grünkohl; Blumenkohl; Brokkoli; Rosenkohl; Chinakohl; Fenchel; Aubergine; Pastinake; Petersilienwurzel; Schwarzwurzel; Feldsalat; Pflücksalat; Mais; Rhabarber 🚀; Topinambur 🚀

### D32106_01 – Nenne eine Frucht, die an einem wild wachsenden Strauch oder Baum in Deutschland, Österreich, der Schweiz oder Liechtenstein reift.
Granice: Gezählt werden Beeren, Steinfrüchte und Hagebutten von Wildpflanzen; Nüsse und Obst aus Gärten oder Plantagen zählen nicht.
Sumnjivo: preklapanje 0.33
Odgovori: Hagebutte; Holunderbeere; Brombeere; Heidelbeere; Himbeere; Schlehe; Sanddorn; Eberesche; Preiselbeere; Kornelkirsche; Wildkirsche; Wildapfel; Wacholderbeere 🚀; Wildbirne; Weißdornbeere; Schneeball; Berberitze 🚀; Speierling

### D32203_01 – Nenne einen Physiker oder Chemiker aus dem DACH-Raum.
Granice: Gezählt wird, wer in Deutschland, Österreich, der Schweiz oder Liechtenstein geboren wurde oder dort geforscht hat; Forscher, die nur im Ausland gewirkt haben, zählen nicht.
Odgovori: Albert Einstein; Max Planck; Werner Heisenberg; Wilhelm Conrad Röntgen; Erwin Schrödinger; Otto Hahn; Lise Meitner; Wolfgang Pauli; Ludwig Boltzmann; Christian Doppler; Justus von Liebig; Robert Bunsen; Heinrich Hertz; Hermann von Helmholtz; Max von Laue; Fritz Haber; Walther Nernst; Max Born; Gustav Kirchhoff; Joseph von Fraunhofer; Auguste Piccard; Anton Zeilinger; Hans Geiger 🚀; Victor Franz Hess 🚀; Josef Stefan; Friedrich Wöhler; Ernst Abbe; Carl Auer von Welsbach; Otto Frisch; Paul Scherrer; Heinrich Rohrer; Gerd Binnig; Richard Ernst

### D32306_01 – Nenne eine Pop- oder Rockband bzw. einen Pop- oder Rockmusiker, die seit den 1960er-Jahren bis heute in mindestens zwei der Länder Deutschland, Österreich, Schweiz oder Liechtenstein bekannt sind.
Granice: Zählt Bands und Solokünstler aus Pop und Rock (auch Crossover wie Rap oder Schlagerpop, wenn Rock/Pop klar im Vordergrund steht); reine Schlagersänger, Volksmusik und Klassik zählen nicht, und Künstler, die nur in einem einzigen Land bekannt sind, zählen nicht.
Sumnjivo: preklapanje 0.43
Odgovori: Scorpions; Rammstein; Die Toten Hosen; Die Ärzte; Kraftwerk; Herbert Grönemeyer; Nena; Falco; Udo Lindenberg; Die Fantastischen Vier; Böhse Onkelz; Tokio Hotel; Alphaville; Modern Talking; Scooter; Sarah Connor; Christina Stürmer; Opus; Peter Maffay; Die Sportfreunde Stiller; Pur; Trio; DJ Bobo; Andreas Gabalier; EAV; Gotthard; Krokus; Yello 🚀; Polo Hofer; Stephan Eicher; Stefanie Heinzmann; Florian Ast; Seiler und Speer; Wolfgang Ambros; Rainhard Fendrich; Hubert von Goisern; Die Prinzen; Silbermond; Juli; Unheilig; Nina Hagen; Lacrimosa; Can 🚀