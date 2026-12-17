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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Name een bekend kanaal in de Benelux.
Granice: Telt: een kunstmatig kanaal of een gekanaliseerde waterweg in België, Luxemburg of Nederland. Geen natuurlijke rivieren, ook als die bevaarbaar zijn.
Odgovori: Noordzeekanaal; Albertkanaal; Amsterdam-Rijnkanaal; Nieuwe Waterweg; Kanaal Gent-Terneuzen; Zuid-Willemsvaart; Wilhelminakanaal; Julianakanaal; Kanaal Brussel-Charleroi; Merwedekanaal; Canal du Centre 🚀; Kanaal Bocholt-Herentals 🚀

### K0103_01 – Noem een plaats in Benelux waarvan de naam het woord „Sint“, „Saint“ of „Sankt“ bevat.
Granice: Telt: dorpen, gemeenten en steden met Sint-, Saint- of Sankt- in de naam, in welke taal ook. Telt niet: plaatsen met een heilige in de naam zonder dat woord.
Odgovori: Sint-Niklaas; Sint-Truiden; Sint-Gillis-Waas; Sint-Katelijne-Waver; Sint-Michielsgestel; Sint-Oedenrode; Sint-Maartensdijk; Sint-Genesius-Rode; Sint-Martens-Latem; Saint-Hubert; Saint-Vith; Sint-Odiliënberg; Sint-Annaland 🚀; Sint-Pancras 🚀

### K0103_02 – Noem een stad, gemeente of dorp in Benelux waarvan de naam het woord „nieuw“ of een vertaling daarvan bevat.
Granice: Telt: plaatsnamen waarin Nieuw-, Nieuwe-, Neu-, Neuf- of Neuve- voorkomt (Nederlands, Duits, Frans). Telt niet: plaatsen zonder dat woord in de naam, ook als ze nieuw zijn gesticht.
Odgovori: Nieuwegein; Nieuwpoort; Nieuwkoop; Nieuw-Amsterdam 🚀; Neufchâteau; Nieuwerkerk aan den IJssel; Nieuw-Vennep; Nieuw-Lekkerland 🚀; Nieuw-Loosdrecht; Nieuweschans; Nieuwolda; Neupré

### K0103_03 – Noem een plaats in Benelux waarvan de naam een woord voor berg, heuvel of top bevat.
Granice: Telt: plaatsnamen met een woord voor berg, heuvel of top in een lokale taal (Berg, Bergen, Heuvel, Mont, Montagne, Mons). Telt niet: plaatsen die alleen in de buurt van een berg liggen zonder het woord in de naam.
Sumnjivo: malo odgovora (8)
Odgovori: Bergen op Zoom; Berg en Dal; Bergen; Heuvelland; Berg aan de Maas; Mont-Saint-Guibert; Colmar-Berg 🚀; Mont-de-l'Enclus 🚀

### K0104_01 – Name een bekende berg of top in Benelux.
Granice: Alleen namen van afzonderlijke bergen of toppen (heuvels mogen als ze bekend zijn); geen gebergten, plateaus, steden of wegen.
Sumnjivo: malo odgovora (5)
Odgovori: Vaalserberg; Signal de Botrange 🚀; Baraque Michel 🚀; Buurgplaatz; Kneiff

### K0104_02 – Name een nationaal park in Benelux.
Granice: Alleen officieel aangewezen nationale parken in Nederland of België; geen natuurparken, natuurreservaten of landschappen die geen nationaal park zijn.
Sumnjivo: malo odgovora (6)
Odgovori: De Hoge Veluwe; Biesbosch; Zuid-Kennemerland; Veluwezoom; Schiermonnikoog 🚀; Hoge Kempen 🚀

### K0104_03 – Name een historische streek of provincie in Benelux.
Granice: Alleen traditionele, historische streeknamen of (historische) provincies in België, Nederland of Luxemburg; geen hele landen en geen moderne gemeenten.
Sumnjivo: preklapanje 0.35
Odgovori: Limburg; Brabant; Friesland; Veluwe; Kempen; Ardennen; Twente 🚀; Achterhoek; Zeeuws-Vlaanderen; Betuwe 🚀; Haspengouw; Westhoek; Gooi; Waasland; Pajottenland; Condroz; Hesbaye

### K0105_01 – Noem een badplaats of strandplaats aan de kust van België of Nederland.
Granice: Plaats aan de Noordzee met strand als belangrijkste toeristische functie. Geen grote steden zoals Amsterdam, Rotterdam of Antwerpen en geen eilanden.
Odgovori: Scheveningen; Oostende; Knokke-Heist; Blankenberge; Zandvoort; Noordwijk; De Panne 🚀; Nieuwpoort; Koksijde; Egmond aan Zee; Bergen aan Zee; Domburg; Hoek van Holland; Katwijk aan Zee; Callantsoog; Renesse; Bredene; Wenduine; Westende; Cadzand-Bad; Zoutelande 🚀

### K0105_03 – Noem een klein vissersdorp of havenplaatsje aan de kust van België of Nederland.
Granice: Kleine kust- of havenplaats met een vissershaven of vissersvloot. Geen grote steden zoals Oostende, Den Helder of Scheveningen.
Sumnjivo: malo odgovora (9)
Odgovori: Urk 🚀; Oostduinkerke 🚀; Nieuwpoort; Harlingen; Breskens; Yerseke; Stellendam; Lauwersoog; Zoutkamp

### K0106_01 – Noem een industriestad in de Benelux waar zware industrie (staal, chemie, scheepsbouw) of kolenmijnbouw de economie lange tijd bepaalde.
Granice: Telt: stad (of gemeente) die bekend is om staalindustrie, chemie, zware productie of vroegere/huidige kolenmijnen. Telt niet: alleen havens zonder duidelijke zware industrie, en gewone handelssteden.
Sumnjivo: preklapanje 0.41
Odgovori: Charleroi; Luik; Heerlen; IJmuiden; Genk; Mons; Esch-sur-Alzette; Antwerpen; Rotterdam; Seraing; La Louvière; Kerkrade; Geleen; Terneuzen; Gent; Beringen 🚀; Differdange 🚀

### K0201_02 – Noem een provincie van Nederland of België.
Granice: Telt: provincies van Nederland en België. Niet Luxemburg als land, niet gemeenten, niet Brussel.
Odgovori: Antwerpen; Oost-Vlaanderen; West-Vlaanderen; Vlaams-Brabant; Waals-Brabant 🚀; Henegouwen; Luik; Namen; Luxemburg; Limburg; Drenthe; Flevoland 🚀; Friesland; Gelderland; Groningen; Noord-Brabant; Noord-Holland; Overijssel; Utrecht; Zeeland; Zuid-Holland

### K0202_01 – Name een bergpas in de Alpen die Benelux-reizigers kennen.
Granice: Benoemde weg over een bergpas in de Alpen (CH, IT, AT, FR); geen tunnel, geen berg, geen dorp.
Odgovori: Gotthardpas; Brennerpas; Simplonpas; Stelviopas; Grote Sint-Bernhardpas; Furkapas; Grimselpas; Galibierpas; Julierpas; Berninapas; San Bernardinopas; Klausenpas; Splügenpas; Albulapas; Mont-Cenispas; Iseranpas 🚀; Umbrailpas 🚀

### K0202_02 – Name een bergdorp in de Alpen dat bij Benelux-toeristen bekend is.
Granice: Een dorp (geen grote stad) in de Alpen, bekend als skioord of wandelplaats; het mag in elk land van de Alpen liggen.
Odgovori: Zermatt; St. Moritz; Grindelwald; Gstaad; Verbier; Wengen; Mürren 🚀; Lauterbrunnen; Adelboden; Arosa; Sölden; Ischgl; Klosters; Saas-Fee; Engelberg; Andermatt; Pontresina; Leysin; Les Diablerets; Obergurgl 🚀

### K0203_01 – Name een hoofdstad van een land buiten Europa.
Granice: Telt: de hoofdstad (of officiële hoofdstad) van een onafhankelijk land dat geheel buiten Europa ligt. Telt niet: steden die geen hoofdstad zijn, en landen die deels in Europa liggen (zoals Turkije, Rusland, Georgië, Armenië, Azerbeidzjan en Cyprus).
Odgovori: Washington D.C.; Peking; Tokio; Ottawa; Canberra; Mexico-Stad; Buenos Aires; Brasília; Caïro; Nairobi; Kaapstad; Pretoria; New Delhi; Seoel; Bangkok; Jakarta; Manilla; Riyad; Teheran; Bagdad; Kaboel; Islamabad; Dhaka; Kathmandu; Lima; Bogotá; Santiago; Caracas; Havana; Rabat; Algiers; Tunis; Addis Abeba; Lagos; Abuja; Accra; Dakar; Kinshasa; Luanda; Hanoi; Taipei; Pyongyang; Singapore; Kuala Lumpur; Doha; Abu Dhabi; Honolulu; Wellington; Nuku'alofa 🚀; Thimphu 🚀; Ouagadougou; Bandar Seri Begawan; Kingston; Panama-Stad; Santo Domingo; Montevideo; Asunción; Quito; La Paz; Ulaanbaatar; Astana; Tasjkent; Colombo; Male; Nassau; Port Moresby; Naypyidaw; Phnom Penh; Vientiane; Amman; Damascus; Beiroet; Koeweit; Manama; Muscat; Sanaa; Kigali; Lusaka; Harare; Maputo; Windhoek; Kampala; Niamey; Dodoma; Yamoussoukro; Conakry; Bamako; Tripoli; Khartoem

### K0301_01 – Name tankstationmerken die je langs wegen in België, Nederland of Luxemburg tegenkomt.
Granice: Alleen merknamen van benzinestations langs wegen in de Benelux; geen supermarktketens, geen autowasstraten en geen merken die alleen buiten de regio bestaan.
Sumnjivo: malo odgovora (7)
Odgovori: Shell; BP; Esso; TotalEnergies; Texaco; Q8 🚀; Fina 🚀

### K0301_02 – Name bekende wegtunnels voor auto's in België, Nederland of Luxemburg.
Granice: Alleen benoemde tunnels voor wegverkeer in de Benelux; geen spoor-, metro- of voetgangerstunnels en geen tunnels buiten de regio.
Odgovori: Kennedytunnel; IJtunnel; Maastunnel; Westerscheldetunnel; Leopold II-tunnel; Liefkenshoektunnel; Waaltunnel; Coentunnel; Velsertunnel; Drechttunnel; Heinenoordtunnel 🚀; Beneluxtunnel 🚀

### K0302_01 – Name een onderdeel van een trein dat je in Nederland, België of Luxemburg tegenkomt, binnen of buiten het rijtuig of de locomotief.
Granice: Telt elk onderdeel van een rijtuig of locomotief, binnen of buiten. Telt niet: spoor, perron, station of signalen langs de lijn.
Odgovori: pantograaf 🚀; wagondeur; raam; stoel; koplamp; bogie; koppeling; buffer; bagagerek; toilet; armleuning; hoofdsteun; voorruit; remschijf; instaptrede 🚀; dakpantograaf

### K0303_01 – Name een automerk dat je in de Benelux veel tegenkomt.
Granice: Merken van personenauto's die in Europa verkocht of gebouwd worden; geen vrachtwagen-, motorfiets- of onderdelenmerken en geen modelnamen.
Odgovori: Volkswagen; Opel; Ford; Renault; Peugeot; Citroën; Toyota; Mercedes-Benz; BMW; Audi; Škoda; Seat; Fiat; Volvo; Kia; Hyundai; Tesla; Porsche; Dacia; Mazda; Honda; Nissan; Suzuki; Mini; Alfa Romeo; Smart; Jeep; Land Rover; Mitsubishi; DAF; Lancia; Subaru; Lexus; Cupra; MG; BYD; Spyker 🚀; Trabant 🚀

### K0303_02 – Name een soort voertuig dat over de weg rijdt.
Granice: Soorten voertuigen die op de weg rijden, ook fiets en brommer; geen trein, tram, metro of schip en geen merknamen of concrete modellen.
Odgovori: auto; fiets; bus; vrachtwagen; motorfiets; bromfiets; bestelwagen; taxi; ambulance; brandweerwagen; politiewagen; vuilniswagen; camper; caravan; aanhanger; tractor; bakfiets; step; driewieler; quad; oplegger; tankwagen; motorcaravan; SUV; limousine; tuk-tuk 🚀; stoomwals 🚀

### K0304_01 – Noem een luchtvaartmaatschappij die passagiersvluchten van, naar of binnen België, Luxemburg of Nederland uitvoert.
Granice: Lijn- of chartervluchten met passagiers; ook lowcostmaatschappijen tellen mee. Vrachtmaatschappijen zonder passagiers tellen niet mee.
Odgovori: KLM; Brussels Airlines; Ryanair; easyJet; Transavia; TUI fly; Wizz Air; Lufthansa; Air France; British Airways; Eurowings; Vueling; Turkish Airlines; Emirates; Qatar Airways; Etihad; SAS; Swiss; Austrian; Delta; United; Iberia; TAP; Aer Lingus; LOT; Finnair; ITA Airways; Norwegian; Condor; Luxair 🚀; Corendon Dutch Airlines 🚀