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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0805_01 – Nenne einen Gegenstand, den man im Haushalt in Mülleimer oder Recyclingtonne wirft.
Granice: Nur konkrete Gegenstände, die weggeworfen oder recycelt werden (Müll, Verpackungen, Papier, Glas, Metall); keine Stoffe, Batterien, Elektrogeräte oder Orte.
Odgovori: Zeitung; Plastikflasche; Getränkedose; Glasflasche; Joghurtbecher; Karton; Konservendose; Eierkarton; Alufolie; Bananenschale; Windel; Zigarettenkippe; Tetrapak; Kronkorken 🚀; Kassenbon 🚀

### K0806_01 – Nenne eine Zutat, die in fast jedem klassischen Kuchenteig in Deutschland, Österreich, der Schweiz oder Liechtenstein steckt.
Granice: Nur Lebensmittel, die in den Teig kommen (keine Backformen, Geräte, Fertigmischungen, Füllungen oder Glasuren); Gewürze, Kräuter und Salz zählen nicht.
Odgovori: Mehl; Zucker; Ei; Butter; Milch; Backpulver; Öl; Joghurt; Quark; Hefe; Sahne; Margarine; Honig; Schmand; Haferflocken; Kürbiskernöl 🚀; Bier 🚀

### K0901_01 – Nenne ein Lebensmittel oder Getränk, das man in mindestens zwei DACH-Ländern zum Frühstück isst oder trinkt.
Granice: Nur Frühstücksspeisen und -getränke. Keine Brotsorten, Semmeln, Gipfel oder andere Backwaren; keine Gerichte, die nur am Mittag oder Abend üblich sind.
Odgovori: Müsli; Birchermüesli 🚀; Joghurt; Rührei; Spiegelei; Gekochtes Ei; Marmelade; Honig; Butter; Käse; Aufschnitt; Kaffee; Milchkaffee; Melange 🚀; Tee; Kakao; Orangensaft; Milch; Gipfel; Haferbrei; Cornflakes; Obstsalat; Quark

### K0901_02 – Nenne ein Gericht, das man in mindestens zwei DACH-Ländern kocht oder zubereitet und bei dem Brot oder Semmeln die Hauptzutat sind.
Granice: Nur Gerichte, bei denen Brot die Hauptzutat ist. Keine Brotsorten; keine Brote oder Semmeln, die nur als Beilage zu einem Gericht dienen; keine Gerichte, bei denen Brot nur geröstet oder belegt wird.
Odgovori: Semmelknödel; Serviettenknödel; Brotsuppe; Arme Ritter; Scheiterhaufen; Brotauflauf; Brotpudding; Pofesen 🚀; Toast Hawaii 🚀; Brotsalat

### K0902_01 – Nenne ein Gericht, bei dem Ei die Hauptzutat ist und das man in mindestens zwei DACH-Ländern kennt.
Granice: Zählt nur, wenn Eier den Hauptbestandteil bilden; Gerichte mit Eiern nur als Bindemittel (Nudeln, Kuchen, Soßen, Mayonnaise) zählen nicht.
Odgovori: Rührei; Spiegelei; Omelett; Eiersalat; Eierspeis; Gefüllte Eier; Soufflé; Eier Benedict; Eiernockerl 🚀; Eier in Senfsauce 🚀; Eierstich; Shakshuka

### K0903_01 – Nenne ein gekochtes, gebratenes oder gebackenes Fischgericht aus Deutschland, Österreich, der Schweiz oder Liechtenstein.
Granice: Zählt sind zubereitete Fisch- oder Meeresfrucht-Gerichte; keine rohen, marinierten, gebeizten oder geräucherten Fische und keine bloßen Fischnamen.
Odgovori: Forelle blau; Backfisch; Fischstäbchen; Karpfen blau; Fischbrötchen; Krabbenbrötchen; Seezunge Müllerin-Art; Eglifilets; Fischsuppe; Gebackener Karpfen; Hamburger Aalsuppe 🚀; Pannfisch 🚀

### K0904_01 – Nenne eine tropische oder exotische Frucht, die in Supermärkten in Deutschland, Österreich, der Schweiz oder Liechtenstein verkauft wird.
Granice: Gemeint sind Früchte, die importiert werden oder aus warmen Klimazonen stammen. Äpfel, Birnen, Beeren und andere heimische Obstsorten zählen nicht.
Odgovori: Banane; Ananas; Mango; Avocado; Kiwi; Orange; Kokosnuss; Papaya; Granatapfel; Maracuja; Litschi; Drachenfrucht; Guave; Physalis; Kaki; Feige; Sternfrucht 🚀; Jackfruit 🚀

### K0905_01 – Nenne eine Marke eines alkoholfreien Softdrinks (Cola, Limonade, Eistee, Energydrink), der im DACH-Raum verkauft wird. Nur der Markenname zählt, keine Sorte oder Geschmacksrichtung; Mineralwasser und Säfte zählen nicht.
Granice: 
Odgovori: Coca-Cola; Fanta; Sprite; Pepsi; Red Bull; Capri-Sun; Almdudler; Rivella; Sinalco; Schweppes; Mezzo Mix; Spezi; Lipton Ice Tea; Club-Mate; Oasis; Orangina; Vivi Kola 🚀; Bionade 🚀

### K0906_01 – Nenne eine Süßigkeit ohne Schokolade, die man in mindestens zwei DACH-Ländern kaufen kann.
Granice: Gilt für Kaugummi, Lutscher, Bonbons, Gummi-, Lakritz- und Karamellsüßigkeiten; keine Schokolade, kein Gebäck, keine Schokoriegel, kein Eis.
Odgovori: Gummibärchen; Kaugummi; Lutscher; Bonbon; Karamell; Lakritz; Fruchtgummi; Brausebonbon; Pfefferminzbonbon; Marshmallow; Toffee; Maoam; Ricola 🚀; Salmiakpastille 🚀

### K1001_01 – Nenne einen Gegenstand, den man häufig im Handschuhfach eines Autos aufbewahrt.
Granice: Nur greifbare Gegenstände, die dort oft liegen; keine Dokumente mit ihrem Inhalt, keine Werkzeuge oder Ersatzteile aus dem Motorraum oder Kofferraum.
Odgovori: Sonnenbrille; Taschentücher; Kugelschreiber; Taschenlampe; Parkscheibe; Warnweste; Fahrzeugschein; Ladekabel; Feuchttücher; Pflaster; Kaugummi; Tankkarte; Eiskratzer 🚀; Ersatzschlüssel 🚀

### K1001_02 – Nenne ein Zubehörteil für den Innenraum eines Autos, das man im Handel kaufen und selbst anbringen oder hinzufügen kann.
Granice: Nur Zubehör für den Innenraum, das man ohne Werkstatt nachrüsten kann; keine Motor-, Brems- oder anderen Verschleißteile.
Odgovori: Fußmatten; Handyhalterung; Duftbaum; Sitzbezüge; Lenkradbezug; Sonnenschutz; Autoladegerät; Dashcam; Nackenkissen; Gepäcknetz; Sitzauflage; Lordosenstütze 🚀; Sitzheizungsauflage 🚀

### K1002_02 – Nenne ein Kleinwagen-Modell, das in Deutschland, Österreich oder der Schweiz verkauft wird.
Granice: Nur Modellnamen kleiner Stadtautos und Kleinwagen; jedes Modell nur einmal; keine Marken und keine Modelle mit Tiernamen.
Odgovori: VW up!; Smart fortwo; Fiat 500; Toyota Aygo; Hyundai i10; Kia Picanto; Renault Twingo; Ford Ka; Opel Corsa; Renault Clio; Peugeot 108; Citroën C1; Seat Mii; Škoda Citigo; Dacia Spring; Opel Karl 🚀; Toyota iQ 🚀; Suzuki Ignis; Opel Adam; Nissan Micra; Honda Jazz; Mitsubishi Space Star; Hyundai Atos

### K1003_01 – Nenne eine Motoröl- oder Kraftstoffmarke, die an Tankstellen in DACH verkauft wird.
Granice: Zählt: Marken für Motoröl oder Benzin/Diesel, wie sie an Tankstellen oder im Handel verkauft werden. Zählt nicht: Automarken (z. B. VW, BMW), Ladenketten ohne Treibstoff, Reifenmarken.
Odgovori: Shell; Aral; BP; Total; OMV; Castrol; Esso; Mobil; Avia; Jet; Liqui Moly; Agip; Eni; Q8 🚀; Motul; Elf; Hoyer 🚀

### K1003_02 – Nenne ein Autoteil, das sich abnutzt und regelmäßig ersetzt werden muss.
Granice: Zählt: Verschleißteile mit begrenzter Lebensdauer, die man im Auto austauscht. Zählt nicht: Flüssigkeiten (Öl, Kühlmittel, Bremsflüssigkeit), Reifen, Karosserieteile ohne Verschleiß.
Odgovori: Bremsbeläge; Bremsscheibe; Zündkerze; Scheibenwischer; Batterie; Glühlampe; Keilriemen; Zahnriemen; Stoßdämpfer; Kupplung; Luftfilter; Auspuff; Radlager; Glühkerze; Querlenker; Pollenfilter 🚀; Turbolader 🚀

### K1004_01 – Nenne etwas, das man häufig im Kofferraum dabeihat.
Granice: Gegenstände für Alltag, Einkauf, Freizeit oder Winter; keine Pannenausrüstung (z. B. Warndreieck, Verbandskasten, Wagenheber) und keine Fahrzeugteile.
Sumnjivo: preklapanje 0.33
Odgovori: Einkaufstasche; Regenschirm; Decke; Koffer; Rucksack; Eiskratzer; Schneeschaufel; Besen; Gummistiefel; Wasserflasche; Getränkekiste; Sonnenschirm; Klappstuhl; Hundedecke; Hundebox; Kinderwagen; Gepäcknetz; Kofferraumtasche; Müllbeutel; Feuchttücher; Putzlappen; Taschentücher; Regenjacke; Sporttasche; Kühlbox; Gartenschlauch; Fußball; Wechselschuhe; Flaschenöffner 🚀; Tennisschläger 🚀

### K1004_02 – Nenne ein Werkzeug, das man in einer Heimwerkerwerkstatt oder Garage findet.
Granice: Hand- und Elektrowerkzeuge für Holz, Metall oder Reparaturen im Haus; keine Autoteile, keine Gartengeräte und keine Maschinen aus Fabriken.
Sumnjivo: preklapanje 0.33
Odgovori: Hammer; Schraubenzieher; Zange; Kneifzange; Säge; Fuchsschwanz 🚀; Akkuschrauber; Bohrmaschine; Schlagbohrmaschine; Stichsäge; Kreissäge; Winkelschleifer; Schraubstock; Schraubzwinge; Feile; Meißel; Hobel; Wasserwaage; Maßband; Zollstock; Schraubenschlüssel; Inbusschlüssel; Bügelsäge; Bolzenschneider; Tacker; Nagelpistole; Schleifmaschine; Lötkolben; Heißluftpistole; Multimeter; Knarre 🚀

### K1005_01 – Name ein elektrisches Gerät, das in einem DACH-Haushalt über die Steckdose Netzstrom bekommt.
Granice: Gemeint sind Geräte, die dauerhaft oder zum Betrieb am Stromnetz (230 V) hängen. Nicht gemeint sind Geräte, die nur mit Batterien oder Akku laufen, sowie Kabel und Stecker selbst.
Sumnjivo: preklapanje 0.45
Odgovori: Kühlschrank; Waschmaschine; Wasserkocher; Toaster; Staubsauger; Fernseher; Föhn; Kaffeemaschine; Elektroherd; Backofen; Mikrowelle; Bügeleisen; Geschirrspüler; Gefrierschrank; Wäschetrockner; Radio; Stehlampe; Standmixer; Heizlüfter; Router; Dunstabzugshaube 🚀; Heizdecke 🚀

### K1005_02 – Name ein Gerät, das im Alltag per USB geladen wird oder seinen Strom über USB bekommt (USB-A oder USB-C).
Granice: Gemeint sind Geräte, die über ein USB-Kabel oder einen USB-Anschluss geladen oder betrieben werden. Nicht gemeint sind Geräte, die nur über ein klassisches Netzteil mit Rundstecker laufen, und reine Batteriegeräte ohne USB-Anschluss.
Odgovori: Smartphone; Laptop; Tablet; Powerbank; Kopfhörer; E-Reader; Smartwatch; Nintendo Switch; Bluetooth-Lautsprecher; Computermaus; Controller; Taschenlampe; Fitnessarmband; Elektrische Zahnbürste; Rasierer; Digitalkamera; Stirnlampe; Action-Cam; Tassenwärmer 🚀; Mini-Kühlbox 🚀

### K1006_01 – Nenne eine Marke für Fernseher, Audiogeräte oder Haushaltselektronik, die man im DACH-Raum kennt.
Granice: Marke von TV-, Audio- oder Haushaltsgeräten; keine Händler wie MediaMarkt oder Saturn, keine Modellnamen.
Odgovori: Samsung; LG; Sony; Philips; Panasonic; Grundig; Telefunken; Blaupunkt; Loewe; Metz; Nordmende 🚀; Thomson 🚀; Bang & Olufsen; Bose; Sennheiser; Braun; Bosch; Siemens; Miele; AEG; Liebherr; Electrolux; Whirlpool; Dyson; Sharp; Toshiba; Hisense; TCL

### K1006_02 – Nenne ein elektrisches Gerät, das typischerweise in einem Wohnzimmer steht oder dort genutzt wird.
Granice: Gerät im Wohnzimmer; keine Küchen- oder Badgeräte; Lampen zählen.
Odgovori: Fernseher; Lautsprecher; Soundbar; Stereoanlage; Spielkonsole; Stehlampe; Deckenleuchte; Blu-ray-Player; DVD-Player; Plattenspieler; Subwoofer; Beamer; Receiver; Sprachassistenz-Lautsprecher; WLAN-Router; Ventilator; Heizlüfter; Luftreiniger; Klimagerät; Lavalampe 🚀; Zimmerspringbrunnen 🚀