# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "British Isles" (countries: GB, IE). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: English.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30103_01 – Name a town or village in the British Isles that is named after a river.
Granice: Only places whose name comes from a river, such as the river's name or a river name plus '-mouth' (river mouth). Cities count. Rivers themselves and places that are only crossed by a river do not count.
Odgovori: Exeter; Plymouth; Inverness; Shannon; Ayr; Weymouth; Exmouth; Dartmouth; Falmouth; Bournemouth; Monmouth 🚀; Yarmouth; Tynemouth; Sidmouth; Irvine; Teignmouth; Cockermouth 🚀; Bandon; Inveraray; Kendal

### D30202_01 – Name an island off the coast of Britain or Ireland.
Granice: Islands in the sea around Great Britain or Ireland, including the Isle of Man and islands of Scotland, Wales, England and Ireland; not Great Britain or Ireland themselves; not the Channel Islands.
Sumnjivo: preklapanje 0.47
Odgovori: Isle of Wight; Isle of Man; Isle of Skye; Anglesey; Arran; Mull; Islay; Lewis; Iona; Lindisfarne; Isles of Scilly; Achill Island; Aran Islands; Jura; Bute; Harris; Lundy; Rathlin Island; Tory Island; Isle of Sheppey; Hayling Island 🚀; Walney Island 🚀; Caldey; Bardsey; Skomer; Hoy; Valentia Island; Canvey Island; Mersea Island; Clare Island; Ramsey Island; Foulness; Sherkin Island; Lambay

### D30203_01 – Name a capital city of an Asian country.
Granice: Only national capitals of sovereign countries in Asia (including transcontinental ones like Turkey, Russia, Cyprus, Georgia, Azerbaijan); not regional or former capitals, not commercial centres such as Hong Kong or Mumbai, and not capitals of non-sovereign territories.
Odgovori: Tokyo; Beijing; New Delhi; Seoul; Bangkok; Jakarta; Manila; Hanoi; Ankara; Riyadh; Tehran; Baghdad; Kabul; Dhaka; Kathmandu; Islamabad; Singapore; Kuala Lumpur; Ulaanbaatar; Pyongyang; Taipei; Jerusalem; Amman; Beirut; Damascus; Doha; Abu Dhabi; Kuwait City; Phnom Penh; Tashkent; Astana; Moscow; Baku; Nicosia; Muscat; Manama; Bandar Seri Begawan; Vientiane; Thimphu 🚀; Naypyidaw 🚀; Malé; Sri Jayawardenepura Kotte; Dili; Ashgabat; Bishkek; Dushanbe; Yerevan; Tbilisi; Sanaa; Ramallah

### D30203_02 – Name a European capital city that lies on the coast.
Granice: Only capitals of sovereign European countries whose city directly borders the sea, a gulf, a fjord or a sea-connected bay; capitals located only near the coast without sea access, port cities that are not capitals, and capitals of non-sovereign regions do not count.
Sumnjivo: preklapanje 0.42
Odgovori: Lisbon; Dublin; Copenhagen; Stockholm; Oslo; Helsinki; Tallinn; Riga; Athens; Reykjavík; Valletta 🚀; Monaco 🚀

### D30204_01 – Name a sea, gulf, bay or strait of Europe or Asia.
Granice: Any named sea, gulf, bay or strait lying in Europe or Asia (including those between the two continents); oceans, lakes, rivers and water bodies on other continents do not count.
Odgovori: North Sea; Baltic Sea; Black Sea; Mediterranean Sea; Irish Sea; English Channel; Bay of Biscay; Strait of Gibraltar; Strait of Dover; Bosphorus; Dardanelles; Adriatic Sea; Aegean Sea; Red Sea; Persian Gulf; Bay of Bengal; Sea of Japan; Yellow Sea; Gulf of Finland; Gulf of Bothnia; Kattegat; Skagerrak; Ionian Sea; Tyrrhenian Sea; Sea of Azov 🚀; Bristol Channel; The Minch 🚀; Pentland Firth; St George's Channel; North Channel; Norwegian Sea; Barents Sea; Øresund; Strait of Messina; Gulf of Corinth; Strait of Hormuz; Gulf of Aden; Sea of Marmara; Gulf of Riga; Ligurian Sea; Balearic Sea; Gulf of Lion; Sea of Okhotsk

### D30205_01 – Name a long river in Asia.
Granice: Any named river that flows mainly in Asia, including rivers shared with Europe such as the Ural; rivers that lie only in Europe do not count.
Odgovori: Yangtze; Ganges; Tigris; Euphrates; Yellow River; Mekong; Indus; Brahmaputra; Ob; Lena; Amur; Irrawaddy; Pearl River; Ural 🚀; Yenisei; Salween; Irtysh; Amu Darya; Syr Darya; Tarim 🚀; Yalu; Red River; Jordan; Kolyma; Songhua; Ili; Kura

### D30206_01 – Name a country of the Middle East.
Granice: Any sovereign or widely recognised state that is usually counted as part of the Middle East, wherever it lies in the world; regions, cities and historical names do not count.
Odgovori: Saudi Arabia; Iran; Iraq; Israel; Egypt; Turkey; Syria; Jordan; Lebanon; Yemen; Oman 🚀; United Arab Emirates; Qatar; Kuwait; Bahrain 🚀; Palestine

### D30303_01 – List a type of motor vehicle you can see on the roads of the British Isles
Granice: Motor vehicles that drive on public roads (types, not brands or models); not trains, trams, ships, aircraft or bicycles
Odgovori: Car; Lorry; Bus; Van; Motorcycle; Taxi; Ambulance; Police car; Double-decker bus; Coach; Fire engine; Tractor; Articulated lorry; Ice cream van; Camper van; Pickup truck; Moped; Motor scooter; Tanker; Refuse lorry; Minicab; Recovery truck; Hearse; Milk float 🚀; Street sweeper 🚀; Concrete mixer; Horsebox

### D30402_01 – Name glaciers in Europe
Granice: Named glaciers or ice caps in any European country (including Iceland, Svalbard and Norway); glaciers outside Europe such as Greenland or the Himalayas do not count; general terms like "the Alps glaciers" do not count.
Odgovori: Aletsch Glacier; Mer de Glace; Vatnajökull; Jostedalsbreen; Eyjafjallajökull; Snæfellsjökull 🚀; Sólheimajökull; Pasterze Glacier 🚀; Langjökull; Mýrdalsjökull; Svartisen; Folgefonna; Morteratsch Glacier; Rhône Glacier; Gornergletscher; Argentière Glacier; Bossons Glacier; Marmolada; Stubai Glacier; Briksdalsbreen; Hofsjökull; Hintereisferner; Forni Glacier; Miage Glacier; Kaunertal Glacier; Dachstein Glacier; Zugspitze Glacier; Höllentalferner; Maladeta Glacier; Storglaciären; Austfonna; Nigardsbreen; Engabreen; Glacier Blanc; Bezingi Glacier; Skaftafellsjökull; Drangajökull; Breiðamerkurjökull; Öræfajökull; Glacier de Talèfre; Rabot Glacier; Okstindbreen; Kverkfjöll

### D30405_01 – Name a bird that breeds on the mountains or high upland tops of Britain or Ireland.
Granice: Only birds that nest on mountains or high moorland in Britain or Ireland count; seabirds on sea cliffs, birds that only fly over or winter there, and birds of lowland farmland or woods do not count.
Sumnjivo: malo odgovora (9)
Odgovori: Golden eagle; Raven; Peregrine falcon; Ptarmigan 🚀; Merlin; Wheatear 🚀; Ring ouzel; Dotterel; Snow bunting

### D30406_01 – Name a river that flows through a capital city of Great Britain or Ireland
Granice: Only rivers running through London, Edinburgh, Cardiff, Belfast or Dublin count; rivers that only pass other towns do not.
Odgovori: Thames; Liffey; Taff 🚀; Lagan; Water of Leith; Dodder; Tolka; Poddle 🚀; Blackstaff; Farset; Braid Burn

### D30504_01 – Name a famous palace or fortress in Europe or Asia.
Granice: Any named palace, castle, citadel or fortress in Europe or Asia counts, including those in Great Britain or Ireland; give the building's name, not a city or country, and ordinary towns do not count.
Sumnjivo: preklapanje 0.37
Odgovori: Versailles; Buckingham Palace; Windsor Castle; Tower of London; Kremlin; Alhambra; Topkapi Palace; Edinburgh Castle; Forbidden City; Neuschwanstein Castle; Prague Castle; Hampton Court Palace; Himeji Castle; Eilean Donan Castle; Schönbrunn Palace; Hofburg; Potala Palace; Winter Palace; Sanssouci; Château de Chambord; Dublin Castle; Caernarfon Castle; Warwick Castle; Stirling Castle; Blenheim Palace; Holyrood Palace; Wartburg; Osaka Castle; Bran Castle 🚀; Kalemegdan 🚀; Peterhof Palace; Blarney Castle; Kilkenny Castle; Bunratty Castle; Château de Chillon; Malbork Castle; Burg Eltz; Hohenzollern Castle; Citadel of Cairo; Aleppo Citadel; São Jorge Castle; Lindisfarne Castle; Conwy Castle; Alcázar of Segovia

### D30801_01 – Name a dish that is baked or roasted in an oven and is known across Britain and Ireland.
Granice: Only complete dishes count, such as a roast or a bake. Single ingredients (e.g. potatoes, flour, cheese) do not count. Dishes cooked only on a hob, grill or in a pan do not count.
Odgovori: Roast chicken; Roast beef; Roast lamb; Roast pork; Shepherd's pie; Cottage pie; Lasagne; Macaroni cheese; Fish pie; Yorkshire pudding; Toad in the hole 🚀; Apple crumble; Bread and butter pudding; Bakewell tart 🚀; Steak and kidney pie; Chicken pie; Beef Wellington; Quiche; Pizza; Moussaka; Lancashire hotpot; Cornish pasty; Sausage roll; Sticky toffee pudding

### D30803_01 – Name a tree or shrub that is commonly planted in gardens and parks in Britain and Ireland.
Granice: Only woody trees and shrubs that people would recognise as trees or bushes; not climbers (ivy, clematis, wisteria), herbaceous plants, bulbs, grasses or bamboo.
Sumnjivo: preklapanje 0.40
Odgovori: Oak; Silver birch; Beech; Copper beech; Ash; Rowan; Horse chestnut; Sycamore; Field maple; Japanese maple; Apple tree; Cherry tree; Plum tree; Pear tree; Hawthorn; Hazel; Elder; Willow; Holly; Yew; Scots pine; Spruce; Larch; Cedar; Cypress; Monkey puzzle 🚀; Ginkgo 🚀; Magnolia; London plane; Lime; Poplar; Walnut; Eucalyptus; Rhododendron; Azalea; Hydrangea; Lilac; Buddleja; Forsythia; Camellia; Privet; Cherry laurel; Portugal laurel; Box; Rose; Fuchsia; Hebe; Viburnum; Mock orange; Weigela; Cotoneaster; Firethorn; Barberry; Spiraea; Potentilla; Pieris; Mahonia; Skimmia; Choisya; Ceanothus; Escallonia; Dogwood; Juniper; Heather; Gorse; Broom; Lavender; Hibiscus; Olearia

### D30806_01 – Name an ingredient you need for baking a cake.
Granice: Only food ingredients that go into a cake recipe in Britain or Ireland. Not baking tools, not ready-made cakes, not brand names.
Odgovori: Flour; Sugar; Butter; Eggs; Baking powder; Milk; Vanilla extract; Icing sugar; Brown sugar; Demerara sugar; Salt; Margarine; Vegetable oil; Cocoa powder; Dark chocolate; Bicarbonate of soda; Golden syrup; Treacle; Lemon zest; Orange zest; Sultanas; Ground almonds; Almonds; Walnuts; Double cream; Natural yoghurt; Buttermilk; Cornflour; Jam; Honey; Glacé cherries; Mixed peel; Desiccated coconut; Condensed milk; Bananas; Carrots; Lemon juice; Strong black tea 🚀; Stout 🚀

### D30901_01 – Name a pizza topping that is popular in Britain or Ireland.
Granice: Only toppings, meaning ingredients put on a pizza; not pizza names (such as Margherita), not sauces, bases, crusts, or side dishes.
Odgovori: Pepperoni; Ham; Mushrooms; Pineapple; Chicken; Sweetcorn; Onion; Green pepper; Olives; Bacon; Sausage; Tomatoes; Extra cheese; Salami; Chorizo; Anchovies; Jalapeños; Spinach; Rocket; Garlic; Tuna; Beef; Chilli; Prawns; Chicken tikka 🚀; Doner kebab meat 🚀

### D31002_01 – Name a classic car model of the past that is no longer produced.
Granice: Only model names (make plus model, or the model alone) of cars that are no longer built and are widely remembered; make names alone do not count, and current models and animal-named models do not count.
Odgovori: Morris Minor; Ford Cortina; Ford Capri; Ford Escort; Austin Seven; MGB; Triumph Spitfire; Ford Anglia; Austin Allegro 🚀; Hillman Imp 🚀; Triumph TR7; Ford Sierra; Austin Maxi; Morris Marina; Vauxhall Chevette; Rover SD1; Reliant Scimitar; Lotus Elan; Triumph Herald; MG Midget; Ford Granada; Vauxhall Viva; Jensen Interceptor

### D31006_01 – Name an electronics or appliance store chain in Britain or Ireland.
Granice: Any shop chain or well-known store whose main range is electrical goods or household appliances, current or former, in Great Britain or Ireland; department stores, supermarkets and online-only sellers do not count.
Sumnjivo: malo odgovora (8)
Odgovori: Currys; PC World; Carphone Warehouse; Comet; Dixons; Harvey Norman; Richer Sounds 🚀; Maplin 🚀

### D31101_01 – Name a medical instrument or device used in a doctor's surgery
Granice: Only tools and devices used to examine or treat patients; no medicines, furniture, rooms or body parts.
Odgovori: Stethoscope; Thermometer; Syringe; Sphygmomanometer; Weighing scales; Otoscope; Pulse oximeter; ECG machine; Tongue depressor; Scalpel; Ultrasound scanner; Defibrillator; Blood glucose meter; Ophthalmoscope; Speculum; Forceps; Nebuliser; Spirometer; Reflex hammer 🚀; Tuning fork 🚀

### D31103_01 – Name a job in health care.
Granice: Any profession that works in medical care, such as nurse or pharmacist. Specialist doctor types (e.g. cardiologist) do not count, nor do body parts.
Odgovori: Doctor; Nurse; Midwife; Paramedic; Pharmacist; Dentist; Physiotherapist; Radiographer; Optician; Dietitian; Occupational therapist; Speech therapist; Care assistant; Hospital porter; Podiatrist; Phlebotomist 🚀; Orthoptist 🚀; Health visitor; Pharmacy technician; Receptionist; Paramedic technician