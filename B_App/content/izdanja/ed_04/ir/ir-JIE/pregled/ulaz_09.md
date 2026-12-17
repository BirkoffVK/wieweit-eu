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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2401_01 – Numește autori de science-fiction sau fantasy citiți în Europa de Sud-Est.
Granice: Autori de science-fiction sau fantasy, din orice țară. Nu contează scenariștii, regizorii sau autorii care au scris doar proză realistă.
Odgovori: Jules Verne; Isaac Asimov; Arthur C. Clarke 🚀; Ray Bradbury; Frank Herbert; J. R. R. Tolkien; J. K. Rowling; George R. R. Martin; Stanisław Lem 🚀; H. G. Wells; Philip K. Dick; Ursula K. Le Guin; Andrzej Sapkowski; Terry Pratchett; Neil Gaiman; Douglas Adams; Mary Shelley; Aldous Huxley

### K2401_02 – Numește poeți celebri citiți în Europa de Sud-Est.
Granice: Poeți din orice țară și din orice epocă. Nu contează scriitorii care au scris doar proză sau piese de teatru.
Odgovori: Homer; Dante Alighieri; Francesco Petrarca; Omar Khayyam; Rumi 🚀; Aleksandr Pușkin; Lord Byron; Walt Whitman; Emily Dickinson; Pablo Neruda; Rainer Maria Rilke; Hafez; Charles Baudelaire; Victor Hugo; Heinrich Heine; Ovidiu; Vergiliu; Horațiu; Mihai Eminescu; Tudor Arghezi; Lucian Blaga; George Coșbuc; Hristo Botev; Nazım Hikmet; Taras Șevcenko; Adam Mickiewicz; Sándor Petőfi; Konstantinos Kavafis; Matsuo Bashō 🚀; Johann Wolfgang von Goethe; Friedrich Schiller; Friedrich Hölderlin

### K2402_01 – Numește un supranume cunoscut al unui oraș sau al unei regiuni din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Supranumele folosit în vorbirea curentă, nu denumirea oficială. Nu contează numele în altă limbă și nici porecle de echipe sport.
Sumnjivo: malo odgovora (5)
Odgovori: Micul Paris; Mica Vienă; Orașul primelor 🚀; Capitala mării; Orașul celor șapte coline 🚀

### K2402_02 – Numește o limbă minoritară sau un dialect regional vorbit în Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Comunități sau variante regionale ale unei limbi, nu limba oficială a unui stat (română, bulgară, greacă, albaneză, moldovenească standard).
Odgovori: Aromână; Turcă; Romani; Maghiară; Săsească; Șvăbească bănățeană; Găgăuză; Pomakă; Arvanitică; Gheg; Tosc; Csángó; Lipovenească; Meglenoromână 🚀; Ladino 🚀

### K2403_01 – Name o carte (roman, nuvelă sau poveste) care a fost ecranizată
Granice: Titlul cărții, nu al filmului; cărți cu film realizat după ele; nu piese de teatru, nu seriile de filme fără carte-sursă
Odgovori: Dracula; Cartea junglei; Moby Dick; Ben-Hur; Zorba; Mary Poppins 🚀; Război și pace; Ion; Pădurea spânzuraților; Moara cu noroc 🚀

### K2403_02 – Name un tip de carte sau de publicație
Granice: Tip, formă sau fel de carte ori publicație, nu un titlu concret; nu gen literar de conținut (ca poezie sau thriller), nu limbi și nu formate digitale
Odgovori: atlas; carte de bucate; enciclopedie; dicționar; benzi desenate; manual școlar; ghid de călătorie; revistă; ziar; album foto; almanah; antologie; broșură; catalog; agendă; carte de telefon 🚀; fotoroman 🚀

### K2405_01 – Name un cuvânt internațional, pe care îl înțeleg oamenii în Europa de Sud-Est și în alte țări.
Granice: Cuvânt de origine internațională, identic sau foarte asemănător în mai multe limbi și cunoscut de majoritatea oamenilor. Nu expresii, nu cuvinte care există doar într-o singură țară.
Odgovori: taxi 🚀; pizza; hotel; restaurant; internet; computer; robot 🚀; radio; sport; telefon

### K2405_02 – Name o limbă străină, pe care elevii din școlile din Europa de Sud-Est o studiază ca a doua limbă.
Granice: Limbă străină, nu limba maternă a țării, predată ca materie obligatorie sau opțională în școală. Nu dialecte și nu limbi studiate doar la universitate.
Sumnjivo: malo odgovora (7)
Odgovori: engleză 🚀; franceză; germană; italiană; spaniolă; rusă; chineză 🚀

### K2406_01 – Name un talisman, un obicei sau o superstiție legată de noroc sau ghinion, cunoscută în cel puțin două țări ale regiunii Sud-Estul Europei
Granice: Obiect, gest sau credință populară legată de noroc sau ghinion; nu rugăciuni sau sărbători religioase întregi, nu superstiții care există doar într-o singură țară
Sumnjivo: malo odgovora (9)
Odgovori: Mărțișor; Ochiul albastru; Potcoava; Trifoiul cu patru foi; Usturoiul; Oglinda spartă; Pisica neagră; Cucuvaia 🚀; Scuipatul peste umăr 🚀

### K2406_02 – Name un animal care apare într-o fabulă cu morală, spusă în Sud-Estul Europei
Granice: Animal din fabule cu o învățătură morală, populare sau scrise (inclusiv fabulele lui Esop și ale lui La Fontaine adaptate în regiune); nu personaje umane și nu animale din basme fără morală
Odgovori: Vulpea; Lupul; Furnica; Corbul; Greierele; Leul; Broasca țestoasă; Iepurele; Măgarul 🚀; Ursul; Șoarecele; Broasca 🚀