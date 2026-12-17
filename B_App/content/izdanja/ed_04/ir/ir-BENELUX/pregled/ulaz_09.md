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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2305_01 – Name een held, halfgod, monster of mythisch dier uit de Griekse of Romeinse mythologie.
Granice: Alleen personages uit de klassieke oudheid (Grieks of Romeins); geen figuren uit films, boeken van na de oudheid of de Bijbel.
Odgovori: Herakles; Odysseus; Achilles; Perseus; Theseus; Jason; Medusa; Minotaurus; Cerberus; Sfinx; Pegasus; Centaur; Cycloop; Sirenen; Hydra; Charon; Chimaera 🚀; Argos 🚀

### K2305_02 – Name een losse vondst uit een archeologische opgraving in België, Luxemburg of Nederland.
Granice: Alleen losse voorwerpen uit de oudheid of prehistorie (aardewerk, munten, gereedschap, sieraden, lampen); geen gebouwen, sites, skeletten of voorwerpen uit musea buiten de Benelux.
Odgovori: Romeinse munt; Amfoor; Urne; Vuistbijl; Vuurstenen pijlpunt; Olielampje; Fibula; Terra sigillata; Klokbeker 🚀; Romeinse glazen beker 🚀

### K2306_01 – Name een popgroep of artiest die sinds 1960 in België, Luxemburg en Nederland bekend is.
Granice: Telt alleen bands of artiesten die in minstens twee van de drie landen populair zijn of waren; geen losse hits of lokale artiesten zonder bredere bekendheid.
Odgovori: The Beatles; The Rolling Stones; Queen; ABBA; Pink Floyd; Bee Gees; Jacques Brel; Golden Earring; Herman Brood; Anouk; Tiësto; Armin van Buuren; Stromae; Shocking Blue; Focus; Doe Maar; Within Temptation; BLØF; De Dijk; Clouseau; Vaya Con Dios; Technotronic; Plastic Bertrand 🚀; Mouth & MacNeal 🚀

### K2306_02 – Name een sociale beweging, hervorming of culturele verandering uit de periode sinds 1945 die in de Benelux een grote rol speelde.
Granice: Telt alleen benoemde bewegingen, wetten of trends met een eigen naam; geen losse personen, gebeurtenissen of huidige politieke partijen.
Odgovori: Provo 🚀; Kabouterbeweging 🚀; Studentenopstand 1968; Hippiecultuur; Tweede feministische golf; Ontzuiling; Milieubeweging; Anti-kernenergiebeweging; Kraakbeweging; Vlaamse Beweging; Abortuswetgeving; Homohuwelijk; Euthanasiewet; Seksuele revolutie; Punk; Vredesbeweging

### K2401_01 – Name een filosoof of denker.
Granice: Filosofen en essayisten uit elke tijd en elk land; alleen de persoon, geen dichters en geen romanschrijvers.
Odgovori: Sokrates; Plato; Aristoteles; René Descartes; Immanuel Kant; Baruch Spinoza; Friedrich Nietzsche; Karl Marx; Confucius; Michel de Montaigne; Voltaire; Jean-Jacques Rousseau; Thomas Hobbes; John Locke; Jean-Paul Sartre; Simone de Beauvoir; Albert Camus; Niccolò Machiavelli; Desiderius Erasmus; Pythagoras; Blaise Pascal; Søren Kierkegaard; Hannah Arendt; Ludwig Wittgenstein; Martin Heidegger; Georg Wilhelm Friedrich Hegel; Gottfried Wilhelm Leibniz; David Hume; Francis Bacon; Montesquieu; Friedrich Engels; Max Weber; Michel Foucault; Bertrand Russell; Epicurus; Seneca; Marcus Aurelius; Thomas van Aquino; Augustinus; Lao Tzu; Adam Smith; Diogenes 🚀; Hugo de Groot 🚀; Edmund Husserl; Jürgen Habermas; Jacques Derrida; Gilles Deleuze; Roland Barthes; Noam Chomsky; Heraclitus

### K2401_02 – Name een beroemde dichter.
Granice: Dichters uit elke tijd en elk land die in de Benelux gelezen of op school behandeld worden; geen tekstschrijvers van liedjes.
Odgovori: William Shakespeare; Homerus; Johann Wolfgang von Goethe; Dante Alighieri; Joost van den Vondel; Vergilius; Ovidius; Petrarca; Pablo Neruda; Federico García Lorca; Rainer Maria Rilke; Heinrich Heine; Friedrich Schiller; Bertolt Brecht; Friedrich Hölderlin; Paul Celan; Erich Kästner; Charles Baudelaire; Arthur Rimbaud; Paul Verlaine; Victor Hugo; Walt Whitman; Emily Dickinson; Edgar Allan Poe; Lord Byron; John Keats; William Wordsworth; Robert Burns; T.S. Eliot; Sylvia Plath; Alexander Pushkin; Anna Achmatova; Wisława Szymborska; Gezelle; Gerrit Achterberg; Hendrik Marsman; Lucebert; Hugo Claus; Paul van Ostaijen; Hafiz; Rumi; Omar Khayyam; Kahlil Gibran 🚀; Matsuo Bashō 🚀; Luís de Camões; Giacomo Leopardi; Novalis; Eichendorff

### K2402_01 – Name bekende bijnamen van steden of regio's in de Benelux.
Granice: Alleen informele bijnamen (volksnamen of spotnamen) van een stad of regio in België, Luxemburg of Nederland; geen officiële namen en geen gewone afkortingen.
Sumnjivo: malo odgovora (7)
Odgovori: Mokum; Manhattan aan de Maas; Venetië van het Noorden; Hofstad; Rotjeknor 🚀; Lichtstad 🚀; Grachtenstad

### K2402_02 – Name dialecten of minderheidstalen die in de Benelux gesproken worden.
Granice: Alleen benoemde streekdialecten, streektalen en minderheidstalen in België, Luxemburg of Nederland; de standaardtalen Nederlands, Frans en Duits als zodanig tellen niet mee.
Odgovori: Fries; Lëtzebuergesch; Limburgs; Gronings; Waals; Brabants; Zeeuws; Twents; Antwerps; Kempens; Stellingwerfs 🚀; Picardisch 🚀

### K2403_01 – Name een soort boek of gedrukte publicatie.
Granice: Alleen soorten en categorieën, geen concrete titels. Tijdschriften en kranten tellen mee.
Odgovori: Atlas; Kookboek; Encyclopedie; Woordenboek; Stripboek; Roman; Krant; Tijdschrift; Dagboek; Reisgids; Telefoongids 🚀; Prentenboek; Biografie; Kinderboek; Schoolboek; Handboek; Almanak; Catalogus; Zaadcatalogus 🚀; Dichtbundel; Liedboek; Sprookjesboek; Bijbel; Agenda

### K2403_02 – Name een boek (roman, verhaal of stripverhaal) waarvan een bekende film is gemaakt.
Granice: Alleen de titel van het boek, niet van de film. De verfilming moet in de Benelux bekend zijn.
Odgovori: Dagboek van Anne Frank; Ciske de Rat; Max Havelaar; Turks Fruit 🚀; Het Meisje met de Parel; Pietje Bell; Het Diner; De Da Vinci Code; De Heer der Ringen; De Hongerspelen; Dracula; Frankenstein; De Heer der Vliegen; Jurassic Park; Oorlogswinter; De Avonden 🚀

### K2404_01 – Name een schrijf- of tekenmiddel dat in België, Luxemburg of Nederland gebruikt wordt.
Granice: Voorwerpen waarmee je op papier schrijft of tekent. Geen apparaten zoals computer of tablet, en geen losse stoffen zoals papier of inkt.
Odgovori: potlood; balpen; vulpen; viltstift; krijt; kleurpotlood; stift; markeerstift; gelpen; houtskool; inktpen; pastelkrijt; fineliner; kroontjespen 🚀; ganzenveer 🚀

### K2404_02 – Name een toets, teken of symbool op een toetsenbord.
Granice: Toetsen, tekens en symbolen die op een gewoon toetsenbord staan. Geen losse letters of cijfers.
Odgovori: +; Enter; Spatiebalk; haakjes; Shift; Backspace; Tab; Caps Lock; Delete; Ctrl; Alt; Windows-toets; Pijltjestoets; #; _; Esc; Home; End; Print Screen; Alt Gr; Insert; Scroll Lock 🚀; Pauze 🚀

### K2406_01 – Name een bijgeloof of geluksbrenger die in de Benelux bekend is
Granice: Voorwerp, gebaar of gebeurtenis die volgens het volksgeloof geluk of pech brengt; geen spreekwoorden, geen religieuze rituelen
Odgovori: Hoefijzer; Vierbladige klaver; Zwarte kat; Onder een ladder doorlopen; Hout afkloppen; Dertien; Spiegel breken; Zout morsen; Gekruiste vingers; Schoorsteenveger 🚀; Lieveheersbeestje 🚀

### K2406_02 – Name een god, halfgod of held uit een mythe die in de Benelux bekend is
Granice: Figuur uit de mythologie van welke cultuur ook (Grieks, Romeins, Noords, Egyptisch, Indisch e.a.); geen sprookjesfiguren, geen monsters, geen personages uit boeken of films
Odgovori: Zeus; Apollo; Herakles; Achilles; Icarus; Thor; Odin; Loki; Odysseus; Prometheus; Poseidon; Hades; Hermes; Aphrodite; Ares; Dionysos; Pan; Atlas; Anubis; Ra; Jupiter; Perseus; Jason; Sisyphus; Osiris; Isis; Gilgamesh; Freya; Ganesha 🚀; Vulcanus 🚀