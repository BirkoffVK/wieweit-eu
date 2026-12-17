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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1705_01 – Noem een cadeau dat pasgetrouwden in Nederland, België of Luxemburg vaak van hun gasten krijgen.
Granice: Gaat om iets wat gasten aan het bruidspaar geven (spullen of geld). Geen gebruiken zoals rijst gooien of toespraken.
Odgovori: Servies; Geld; Bloemen; Kristalglas; Zilveren bestek; Wijnglazen; Fles champagne; Beddengoed; Handdoeken; Pannenset; Koffiezetapparaat; Bijdrage aan de huwelijksreis; Boom laten planten 🚀; Schilderij; Fruitschaal 🚀

### K1706_01 – Noem een kledingstuk of accessoire dat je in de Benelux vooral draagt bij koel, nat of herfstig weer.
Granice: Alleen kleding of accessoires die je bij koud of regenachtig weer draagt; geen schoenmerken, geen modemerken, geen zomerkleding.
Odgovori: regenjas; paraplu; sjaal; muts; handschoenen; laarzen; trui; vest; windjack; jas; trenchcoat; regenponcho; donsjas; hoodie; kous; oorwarmers 🚀; klompen 🚀

### K1801_01 – Name voetbalclubs die in het rood spelen.
Granice: Clubs uit elk land waarvan het hoofdshirt overwegend rood is. Rode bijkleuren, strepen of randen tellen niet mee.
Sumnjivo: malo odgovora (8)
Odgovori: Liverpool; Manchester United; Benfica; Bayern München; Standard Luik; Feyenoord; Olympiakos 🚀; 1. FC Kaiserslautern 🚀

### K1801_02 – Name voetbalclubs uit België, Luxemburg of Nederland die ooit in de Champions League hebben gespeeld.
Granice: Clubs uit BE, LU of NL die minstens één wedstrijd in de Champions League hebben gespeeld, ook in de voorronde. Europa League en Conference League tellen niet mee.
Sumnjivo: malo odgovora (6)
Odgovori: Ajax; PSV; Feyenoord; Anderlecht; Club Brugge 🚀; F91 Dudelange 🚀

### K1802_01 – Name een voetbalcompetitie of bekertoernooi waaraan clubs uit België, Luxemburg of Nederland deelnemen.
Granice: Telt: nationale competities en bekers van de drie landen, plus Europese clubtoernooien met Benelux-clubs. Telt niet: clubs, spelers, stadions of landenteams.
Odgovori: Eredivisie; KNVB Beker; Jupiler Pro League; Beker van België; Eerste Divisie; Tweede Divisie; BGL Ligue 🚀; Coupe de Luxembourg; Johan Cruijff Schaal 🚀; UEFA Champions League; UEFA Europa League; UEFA Conference League

### K1803_01 – Noem een ding dat je in of rond een voetbalstadion ziet, zoals een vast onderdeel of voorwerp.
Granice: Geen spelers, scheidsrechters of supporters, en geen wedstrijdsituaties. Alleen vaste voorwerpen, delen of voorzieningen van het stadion die je op het veld, op de tribunes of eromheen ziet.
Odgovori: Scorebord; Tribune; Doel; Hoekvlag; Doelnet; Lichtmast; Videoscherm; Reclamebord; Zitplaats; Wisselbank; Middenstip; Frituur 🚀; Grassproeier 🚀; Ereloge; Persruimte; Draaihek

### K1804_02 – Noem een doelman die voor Nederland, België of Luxemburg minstens 50 interlands heeft gespeeld.
Granice: Telt alle interlands voor het nationale elftal, ook vriendschappelijke. Alleen keepers, geen veldspelers.
Sumnjivo: malo odgovora (5)
Odgovori: Edwin van der Sar; Jean-Marie Pfaff; Thibaut Courtois; Hans van Breukelen 🚀; Michel Preud'homme 🚀

### K1805_01 – Name een voetbaltrainer of coach die je kent uit Nederland, België of Luxemburg.
Granice: Echte trainers of managers van clubs of nationale elftallen; geen spelers en geen sportdirecteuren.
Odgovori: Rinus Michels; Johan Cruyff; Guus Hiddink; Louis van Gaal; Dick Advocaat; Ronald Koeman; Raymond Goethals; Frank Rijkaard; Marc Wilmots; Georges Leekens; Hugo Broos; Leo Beenhakker 🚀; Roberto Martínez; Martin Jol; Luc Holtz 🚀

### K1805_02 – Name een verdediger of middenvelder die bij een club uit Nederland, België of Luxemburg speelde of voor het nationale elftal van een van die landen uitkwam.
Granice: Echte spelers die als verdediger of middenvelder spelen; geen aanvallers en geen keepers.
Sumnjivo: preklapanje 0.40
Odgovori: Johan Neeskens; Ruud Krol; Jan Ceulemans; Ronald Koeman; Frank de Boer; Edgar Davids; Jaap Stam; Kevin De Bruyne; Vincent Kompany; Jan Vertonghen; Toby Alderweireld; Axel Witsel; Marouane Fellaini; Eric Gerets; Wim Jansen; Enzo Scifo; Timmy Simons; Giovanni van Bronckhorst; Jeff Strasser 🚀; Mario Mutsch 🚀

### K1806_01 – Name een voetbaltruc of balbeweging waarmee een speler de bal langs of om een tegenstander brengt of met de bal jongleert.
Granice: Alleen trucs en bewegingen met de bal zelf (draaien, dribbelen, hakken, jongleren); geen gewone passes, schoten of spelregels.
Odgovori: Cruyff-draai; Tunneltje; Keepy-uppy; Ruleta; Stepover; Elastico; Hakje; Sombrero 🚀; Regenboogtrap 🚀; Flip-flap

### K1901_01 – Name een stad waar de Olympische Spelen (zomer of winter) zijn gehouden.
Granice: Elke stad die daadwerkelijk de Olympische Zomer- of Winterspelen heeft georganiseerd; geen land, geen kandidaatsteden die niet zijn gekozen.
Odgovori: Athene; Parijs; Sint-Louis 🚀; Londen; Stockholm; Antwerpen; Amsterdam; Los Angeles; Berlijn; Helsinki; Melbourne; Rome; Tokio; Mexico-Stad; München; Montreal; Moskou; Seoel; Barcelona; Atlanta; Sydney; Peking; Rio de Janeiro; Sint-Moritz; Lake Placid; Oslo; Garmisch-Partenkirchen; Cortina d'Ampezzo; Squaw Valley 🚀; Innsbruck; Grenoble; Sapporo; Calgary; Albertville; Lillehammer; Nagano; Salt Lake City; Turijn; Vancouver; Sotsji; Pyeongchang; Chamonix; Sarajevo

### K1901_02 – Name een land dat ooit een Olympische medaille heeft gewonnen.
Granice: Elk huidig land dat minstens één medaille (goud, zilver of brons) heeft gewonnen op de Olympische Zomer- of Winterspelen; geen historische staten zoals de Sovjet-Unie of de DDR.
Sumnjivo: preklapanje 0.47
Odgovori: Verenigde Staten; China; Duitsland; Groot-Brittannië; Frankrijk; Italië; Japan; Australië; Nederland; België; Luxemburg; Zuid-Korea; Rusland; Canada; Zweden; Hongarije; Spanje; Brazilië; Noorwegen; Cuba; Jamaica; Ethiopië; Kenia; Nieuw-Zeeland; Zwitserland; Oostenrijk; Polen; Tsjechië; Roemenië; Bulgarije; Griekenland; Turkije; Iran; Mexico; Argentinië; Zuid-Afrika; Denemarken; Finland; Ierland; Portugal; Israël; Kroatië; Servië; Slovenië; Oekraïne; Wit-Rusland; Litouwen; Letland; Estland; Georgië; Azerbeidzjan; Kazachstan; India; Indonesië; Thailand; Filipijnen; Taiwan; Egypte; Marokko; Tunesië; Algerije; Nigeria; Ghana; Colombia; Ecuador; Noord-Korea; Fiji 🚀; Mongolië 🚀

### K1902_01 – Noem een winterse vrijetijdsactiviteit in sneeuw of kou die geen sport is.
Granice: Ontspannen bezigheid buiten in sneeuw of kou, zonder wedstrijd of sportregels. Geen wintersport zoals schaatsen of skiën.
Sumnjivo: malo odgovora (7)
Odgovori: Sleeën; Sneeuwpop maken; Sneeuwballen gooien; Sneeuwengel maken 🚀; Iglo bouwen; IJsbeelden maken; IJsvissen 🚀

### K1903_01 – Noem een sportmerk van kleding of sportuitrusting dat je in België, Luxemburg of Nederland gewoon in winkels of online kunt kopen.
Granice: Alleen merken van sportkleding of sportuitrusting tellen. Geen sportclubs, ploegen, sponsors, sportevenementen of gewone kledingmerken zonder sportlijn.
Odgovori: Nike; adidas; Puma; Asics; Under Armour; Reebok; New Balance; Umbro; Kappa; Hummel; Lotto; Fila; Champion; Mizuno; Wilson; Head; Yonex; Salomon; Brooks; Gymshark; Hi-Tec; Ellesse; Le Coq Sportif; Craft; Jako; Babolat; Erima; Hoka; On; Kipsta 🚀; Kalenji 🚀

### K1904_01 – Name een spul dat je gebruikt bij het zwembad of op het strand.
Granice: Losse voorwerpen die je gebruikt of meeneemt bij zwembad of strand. Geen kleding, geen gebouwen, geen eten.
Odgovori: zwembril; badmuts; zwemring; zonnebrandcrème; handdoek; badeend; parasol; luchtbed; strandstoel; zwembandjes; zwemvest; snorkel; zwemvliezen; oordopjes; badslippers; frisbee; strandbal; emmer en schepje; drijfplank 🚀; duikbril; strandkorf 🚀

### K1904_02 – Name een bekende hardloper of sprinter uit België of Nederland.
Granice: Echte atleten die als hardloper of sprinter bekend zijn. Geen springers, werpers of meerkampers.
Odgovori: Fanny Blankers-Koen; Dafne Schippers; Sifan Hassan; Abdi Nageeye; Kim Gevaert; Jacques Borlée; Kevin Borlée; Dylan Borlée; Ellen van Langen; Bashir Abdi; Ivo Van Damme; Gaston Roelants 🚀; Nelli Cooman 🚀

### K1905_01 – Name een bekende basketbalspeler.
Granice: Elke echte basketbalspeler, uit welke competitie of welk land ook (NBA, WNBA, Euroleague, nationale ploeg); geen clubs, teams of coaches.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Shaquille O'Neal; Magic Johnson; Stephen Curry; Larry Bird; Dirk Nowitzki; Wilt Chamberlain; Giannis Antetokounmpo; Tim Duncan; Kevin Durant; Allen Iverson; Scottie Pippen; Charles Barkley; Yao Ming; Kareem Abdul-Jabbar; Nikola Jokić; Luka Dončić; Hakeem Olajuwon; Pau Gasol; Manu Ginóbili; Dennis Rodman; Tony Parker; Kevin Garnett; Diana Taurasi; Sue Bird; Muggsy Bogues 🚀; Spud Webb 🚀

### K2001_01 – Name een klein wild zoogdier dat je in tuinen en parken in België, Luxemburg of Nederland kunt zien.
Granice: Alleen kleine wilde zoogdieren; geen vogels, geen huisdieren en geen vleermuizen.
Odgovori: Eekhoorn; Egel; Europese mol; Wild konijn; Bruine rat; Huismuis; Bosmuis; Veldmuis; Gewone bosspitsmuis; Gewone dwergspitsmuis 🚀; Hermelijn 🚀

### K2001_02 – Name een vissoort die in rivieren, meren of de zee van België, Luxemburg of Nederland wild leeft.
Granice: Alleen vissoorten die vrij in de natuur leven; aquariumvissen tellen niet.
Odgovori: Snoek; Baars; Paling; Atlantische haring; Karper; Brasem; Blankvoorn; Zeelt; Kabeljauw; Tong; Schol; Makreel; Atlantische zalm; Beekforel; Snoekbaars; Stekelbaars 🚀; Riviergrondel 🚀

### K2003_01 – Noem een vogel die op meren of rivieren in België, Nederland of Luxemburg leeft.
Granice: Vogels die op zoet water leven of daar regelmatig zwemmen, vissen of foerageren, zoals eenden, zwanen, ganzen en reigers. Roofvogels en zeevogels tellen niet; zoo- en kooivogels tellen niet.
Odgovori: Knobbelzwaan; Wilde eend; Meerkoet; Blauwe reiger; Aalscholver; Fuut; Grauwe gans; Wilde zwaan; Kuifeend; Kokmeeuw; Smient; Krakeend; Tafeleend; Kolgans; Canadese gans; Zwarte zwaan; Waterhoen; Grote zilverreiger; Slobeend; Purperreiger; Brilduiker; Dodaars 🚀; Nijlgans 🚀