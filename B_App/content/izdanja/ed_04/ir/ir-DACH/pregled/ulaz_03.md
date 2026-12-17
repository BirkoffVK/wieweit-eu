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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0604_01 – Nenne ein Beschlagteil an Tür oder Fenster.
Granice: Teile, die an Türen oder Fenstern montiert sind und Öffnen, Schließen oder Sichern ermöglichen (z. B. Scharnier, Schloss, Griff); keine ganzen Türen oder Fenster, keine Befestigungsmittel wie Schrauben oder Dübel.
Odgovori: Scharnier; Schloss; Türklinke; Türgriff; Knauf; Riegel; Fenstergriff; Türspion; Schließzylinder; Türdrücker; Türschließer; Türkette; Türstopper; Einsteckschloss; Schließblech; Rosette; Falle; Fensterdichtung; Panikschloss 🚀; Fenstergetriebe 🚀

### K0605_01 – Name ein Bauteil eines Hauses, zum Beispiel Dach, Wand oder Balken.
Granice: Gemeint sind konstruktive Bauteile und sichtbare Elemente eines Gebäudes; keine Räume, keine Möbel und keine Gebäudetypen.
Odgovori: Dach; Wand; Decke; Fundament; Keller; Balken; Träger; Stütze; Säule; Fenster; Tür; Treppe; Giebel; Schornstein; Dachstuhl; Sparren; Fassade; Dachrinne; Traufe; Sturz; Bodenplatte; Attika 🚀; Gaube 🚀

### K0605_02 – Name ein großes Bauwerk wie eine Brücke, einen Tunnel, einen Staudamm oder eine Straße.
Granice: Gemeint sind große Verkehrs-, Wasser- und Schutzbauwerke der Infrastruktur; keine Wohngebäude, keine Baumaschinen und keine einzelnen Gebäudeteile.
Odgovori: Brücke; Tunnel; Autobahn; Staudamm; Staumauer; Talsperre; Viadukt; Damm; Deich; Kanal; Unterführung; Überführung; Schleuse; Wehr; Gotthard-Basistunnel; Lawinengalerie 🚀; Wildbrücke 🚀

### K0606_01 – Nenne ein textiles Dekorationsstück für Fenster oder Wohnräume.
Granice: Gemeint sind Stoffe zur Raumdekoration wie Vorhänge, Gardinen, Kissen und Wandbehänge. Keine Teppiche oder Läufer (Bodenbeläge) und keine Bettwäsche.
Odgovori: Vorhang; Gardine; Store; Kissen; Tagesdecke; Tischdecke; Plaid; Wandteppich; Gobelin 🚀; Raffrollo; Tischläufer; Lambrequin 🚀

### K0606_02 – Nenne eine Wandgestaltung oder Wanddekoration für Innenräume.
Granice: Gemeint sind Tapeten, Putze, Wandfarben, Wandverkleidungen und Wanddekorationen. Keine Bodenbeläge und keine Fliesen.
Odgovori: Tapete; Raufaser; Vliestapete; Glasfasertapete 🚀; Korktapete 🚀; Wandfarbe; Putz; Kalkputz; Lehmputz; Strukturputz; Sgraffito; Stuck; Fresko; Wandbild; Wandtattoo; Wandpaneel; Spiegel; Bild

### K0701_01 – Name einen Handwerksberuf, dessen Fachleute zur Reparatur oder Installation in die Wohnung oder ins Haus kommen.
Granice: Gemeint sind Handwerksberufe, die Arbeiten direkt beim Kunden zu Hause erledigen. Nicht gemeint sind Tätigkeiten auf der Baustelle (z. B. Polier), Reinigungs- und Umzugsdienste sowie Berufe ohne Handwerksbezug (z. B. Makler).
Odgovori: Elektriker; Installateur; Heizungsbauer; Klempner; Maler; Schreiner; Schlosser; Dachdecker; Schornsteinfeger; Glaser; Fliesenleger; Parkettleger; Maurer; Gipser; Trockenbauer; Zimmermann; Rolladenbauer; Storenmonteur 🚀; Hafner 🚀; Klimatechniker; Hausgerätemechaniker; Glasfasertechniker; Satellitenmonteur

### K0702_01 – Nenne eine alltägliche Krankheit oder ein Leiden, das viele Menschen im Laufe des Lebens haben.
Granice: Nur häufige, bekannte Krankheiten und Beschwerden; keine seltenen Syndrome, keine Verletzungen, keine Fachbegriffe aus der Forschung.
Odgovori: Erkältung; Grippe; Schnupfen; Husten; Bronchitis; Lungenentzündung; Halsentzündung; Mittelohrentzündung; Magen-Darm-Infekt; Durchfall; Sodbrennen; Kopfschmerzen; Migräne; Rückenschmerzen; Hexenschuss 🚀; Gürtelrose 🚀; Heuschnupfen; Asthma; Neurodermitis; Bluthochdruck; Diabetes; Karies; Blasenentzündung; Akne; Fußpilz; Arthrose; Osteoporose; Depression; Angststörung; Schlaganfall; Krebs; Windpocken; Masern; Sonnenbrand

### K0703_01 – Nenne einen Beruf, der früher sehr verbreitet war und heute selten oder gar nicht mehr ausgeübt wird.
Granice: Nur Berufe, die heute kaum noch existieren; keine Berufe, die noch in großer Zahl ausgeübt werden; keine Holz- oder Metallberufe.
Odgovori: Nachtwächter; Telefonist; Milchmann; Leierkastenmann; Pferdeknecht; Hausierer; Kohlenmann; Bader; Lampenanzünder 🚀; Kesselflicker 🚀; Lumpensammler; Scherenschleifer

### K0703_02 – Nenne einen Handwerksberuf, der Stoffe, Kleidung oder Teppiche herstellt oder ausbessert.
Granice: Handwerksberufe rund um Stoffe, Kleidung und Teppiche; keine Fabrikberufe und keine reinen Händler; Leder- und Holzberufe zählen nicht.
Odgovori: Schneider; Weber; Färber; Strickerin; Kürschner; Sticker; Hutmacher; Weißnäher; Teppichknüpfer; Filzer; Modist; Klöppler 🚀; Posamentierer 🚀

### K0705_01 – Nenne eine Möglichkeit, im Alltag zu bezahlen oder Geld zu verwalten.
Granice: Zahlungsmittel oder Geldservice, der in mindestens zwei Ländern von Deutschland, Österreich und der Schweiz verbreitet ist; keine einzelne Bank, kein einzelner Shop und keine Kryptowährung.
Odgovori: Bargeld; Kreditkarte; EC-Karte; Bankomatkarte; Maestro; PostFinance-Card; Twint; PayPal; Apple Pay; Google Pay; Überweisung; Lastschrift; Dauerauftrag; Rechnungskauf; Klarna; Girokonto; Sparbuch; Scheck; Revolut; Paysafecard 🚀; Wise 🚀

### K0705_02 – Nenne eine Abteilung oder Funktion, die in vielen größeren Firmen vorkommt.
Granice: Abteilung oder Berufsbezeichnung innerhalb eines Unternehmens, die in mindestens zwei Ländern von Deutschland, Österreich und der Schweiz üblich ist; keine Firmennamen, keine Branchen und keine Einzelpersonen.
Odgovori: Personalabteilung; Buchhaltung; Marketing; Vertrieb; Einkauf; Kundenservice; IT-Abteilung; Geschäftsführung; Vorstand; Controlling; Rechtsabteilung; Compliance; Forschung und Entwicklung; Produktion; Logistik; Qualitätssicherung; Lager; Empfang; Teamleitung; Prokurist 🚀; Innenrevision 🚀

### K0706_02 – Nenne eine gängige Dateiendung (Dateityp) für Dokumente, Bilder, Videos, Musik oder Archive.
Granice: Nur Dateiendungen bzw. Dateiformate, die man im Alltag am Computer oder Handy oft sieht; keine Programmnamen, keine Ordner, keine Befehle.
Odgovori: PDF; JPG; PNG; GIF; DOCX; XLSX; PPTX; TXT; HTML; CSV; MP3; MP4; MOV; WAV; MKV; ZIP; RAR; ISO; DMG 🚀; HEIC; SVG; EXE; BAT 🚀; APK

### K0801_01 – Name etwas, das man in der Mikrowelle erwärmen oder garen kann.
Granice: Nur Speisen oder Getränke, keine Geräte oder Geschirr; Zutaten zählen nur, wenn sie als Gericht oder Getränk in der Mikrowelle zubereitet werden.
Odgovori: Popcorn; Wasser; Milch; Suppe; Reis; Kartoffel; Nudeln; Gemüse; Brötchen; Butter; Pizza; Kaffee; Pudding; Rührei; Haferbrei; Lasagne; Babybrei; Schokolade; Käse; Fischfilet; Maiskolben; Kürbis 🚀; Glühwein 🚀

### K0801_02 – Nenne ein fertiges Gericht, das im Ofen gebacken oder gebraten wird und im ganzen DACH-Raum bekannt ist.
Granice: Nur ganze Gerichte, die im Ofen gebacken, überbacken oder gebraten werden; keine einzelnen Zutaten, keine Gerichte, die nur in einem einzigen Land bekannt sind.
Odgovori: Lasagne; Pizza; Schweinsbraten; Apfelstrudel; Auflauf; Kartoffelgratin; Ofenkartoffel; Flammkuchen; Quiche Lorraine; Hähnchen; Rinderbraten; Gänsebraten; Hackbraten 🚀; Moussaka; Gefüllte Paprika 🚀; Ofengemüse; Lammkeule; Schweinshaxe

### K0802_01 – Nenne ein Lebensmittel, das man typischerweise in der Pfanne brät.
Granice: Nur Lebensmittel oder fertige Speisen als Zutat, keine ganzen Rezepte und keine Küchengeräte.
Odgovori: Spiegelei; Schnitzel; Rösti; Steak; Bratkartoffeln; Speck; Zwiebel; Champignon; Pfannkuchen; Frikadelle; Lachs; Garnele; Hähnchenbrust; Bratwurst; Tofu; Ananas 🚀; Blutwurst 🚀

### K0802_02 – Nenne ein Lebensmittel, das man in siedendem Wasser oder Brühe gart.
Granice: Nur einzelne Lebensmittel, die man typischerweise kochen oder ziehen lässt; keine fertigen Suppen, keine ganzen Rezepte.
Odgovori: Ei; Kartoffel; Nudel; Reis; Knödel; Spätzle; Würstchen; Gnocchi; Spargel; Karotte; Blumenkohl; Brokkoli; Rote Bete; Grüne Bohnen; Tafelspitz 🚀; Kutteln 🚀

### K0803_01 – Nenne ein Tier, das man typischerweise in einem Garten im DACH-Raum antrifft.
Granice: Wildlebende Insekten, Spinnen, Schnecken, Würmer und andere Kleintiere, die im Garten leben oder regelmäßig dort auftauchen. Keine Haustiere (z. B. Hund, Katze, Kaninchen) und keine Nutztiere vom Bauernhof.
Odgovori: Marienkäfer; Ohrwurm; Regenwurm; Igel; Schnecke; Nacktschnecke; Weinbergschnecke; Spinne; Biene; Hummel; Ameise; Wespe; Hornisse 🚀; Schmetterling; Libelle; Erdkröte; Grasfrosch; Blindschleiche; Zauneidechse; Maulwurf; Feldmaus; Wühlmaus; Florfliege; Tausendfüßer; Kellerassel; Ameisenlöwe 🚀

### K0803_02 – Nenne einen Obstbaum oder Beerenstrauch, der im DACH-Raum im Garten angebaut wird.
Granice: Nur Pflanzen, die essbare Früchte tragen (Obstbäume, Obststräucher, Beerenpflanzen). Keine Gemüsepflanzen (z. B. Tomate, Gurke), keine Kräuter und keine Pilze.
Odgovori: Apfel; Birne; Kirsche; Zwetschge; Mirabelle; Reneklode; Aprikose; Pfirsich; Walnuss; Haselnuss; Himbeere; Brombeere; Johannisbeere; Stachelbeere; Erdbeere; Heidelbeere; Holunder; Quitte; Mispel 🚀; Sanddorn; Aronia 🚀; Felsenbirne; Kiwi; Feige; Maulbeere; Hagebutte

### K0804_01 – Nenne ein Möbelstück oder festes Einbauteil aus einer Küche oder einem Esszimmer.
Granice: Nur Möbel und feste Einbauteile (z. B. Schrank, Spüle, Arbeitsplatte, Sitzbank); keine Haushaltsgeräte wie Herd, Kühlschrank oder Geschirrspüler und keine Dekoration.
Odgovori: Esstisch; Küchenschrank; Unterschrank; Arbeitsplatte; Spüle; Stuhl; Eckbank; Anrichte; Vitrine; Geschirrschrank 🚀; Küchenzeile; Kücheninsel 🚀; Speisekammer; Hochschrank; Küchenhocker; Buffet

### K0804_02 – Nenne eine Art von Lampe oder Leuchte, die man in Wohnungen oder Häusern findet.
Granice: Nur Lampen und Leuchten (z. B. Deckenleuchte, Stehlampe); keine einzelnen Leuchtmittel wie Glühbirnen oder LEDs, keine Taschenlampen und keine Lichterketten.
Odgovori: Deckenleuchte; Stehlampe; Tischlampe; Kronleuchter; Wandleuchte; Pendelleuchte; Leselampe; Nachttischlampe; Spot; Einbaustrahler; Lüster; Außenleuchte; Laterne; Bodenleuchte; Deckenfluter 🚀; Lampion 🚀