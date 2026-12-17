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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0303_02 – Name a traffic offence that can get a driver fined or stopped
Granice: Offences by the driver while driving or parking a car on roads in Great Britain or Ireland; not the car's own paperwork alone
Odgovori: Speeding; Drink driving; Using a mobile phone while driving; Not wearing a seatbelt; Running a red light; Parking on double yellow lines; Driving without insurance; Driving without a valid MOT; Driving without a valid NCT 🚀; Driving untaxed; Driving without a licence; Driving while disqualified; Careless driving; Dangerous driving; Driving with bald tyres; Driving with a faulty light; Driving with a cracked windscreen 🚀; Driving with a child not in a car seat; Using a bus lane; Driving the wrong way; Failing to give way; Ignoring a stop sign; Going through a no-entry sign; Overtaking on a double white line; Making an illegal U-turn; Using a hand-held phone at the traffic lights; Parking on the pavement; Dangerous overtaking; Driving through a restricted zone; Failing to stop after an accident; Driving with a broken rear-view mirror

### K0304_01 – Name an airline that flies to or within the British Isles, including low-cost carriers.
Granice: Airlines with scheduled or regular flights to or within Great Britain or Ireland, including the Channel Islands and Isle of Man. Airports, airline groups and defunct airlines do not count.
Odgovori: British Airways; Ryanair; easyJet; Aer Lingus; Lufthansa; KLM; Air France; Jet2; Wizz Air; Vueling; Emirates; Qatar Airways; Turkish Airlines; Icelandair; Norwegian; Loganair; Aurigny 🚀; Blue Islands; Hebridean Air Services 🚀; TAP Air Portugal; Iberia; Delta Air Lines; United Airlines; American Airlines; Air Canada

### K0304_02 – Name an aircraft type or aircraft manufacturer whose passenger planes fly over the British Isles.
Granice: Passenger aircraft models or manufacturers of such aircraft that are in regular service in the region or were common there. Individual aircraft, registrations, military jets and vintage planes no longer in service do not count.
Odgovori: Boeing 737; Airbus A320; Airbus; Boeing; Boeing 787 Dreamliner; Boeing 777; Boeing 747; Airbus A380; Airbus A350 🚀; Airbus A321; Embraer; ATR 72; Bombardier; De Havilland Canada Dash 8; BAe 146 🚀; Fokker 100; Saab 340; Boeing 757; Airbus A330

### K0305_01 – Name a city or town in Britain or Ireland that has a funicular or cable car open to the public.
Granice: Only towns or cities with a public funicular, cliff lift or cable car in service; not rack railways like Snowdon, not amusement-park rides, not cable cars used only by private or closed lines.
Sumnjivo: preklapanje 0.33
Odgovori: Bristol; Scarborough; Blackpool; Llandudno 🚀; Matlock Bath 🚀; Hastings; Bridgnorth; Lynton; Aberystwyth; Bournemouth; Saltburn-by-the-Sea; Folkestone

### K0306_01 – Name an island that has a regular ferry connection from Great Britain or Ireland.
Granice: Islands with a regular passenger or vehicle ferry service from the mainland or another island of GB or Ireland. Not islands reached only by bridge, causeway or plane; not Channel Islands; not one-off boat trips.
Sumnjivo: preklapanje 0.40
Odgovori: Isle of Wight; Isle of Man; Arran; Mull; Islay; Isles of Scilly; Shetland; Iona; Lewis; Bute; Aran Islands; Inishmore; Lundy 🚀; Brownsea Island 🚀; Jura; Barra; Uist; Great Cumbrae; Tiree; Gigha; Colonsay; Eigg; Rum; Raasay; Rathlin Island; Tory Island; Clare Island; Inishbofin; Coll; Lismore; Canna; Muck; Arranmore; Bere Island; Cape Clear; Sherkin

### K0401_01 – Name a man-made reservoir or dammed lake in Great Britain or Ireland
Granice: Only artificial lakes created by a dam; natural lakes, even if a dam raises their level, do not count
Odgovori: Rutland Water; Kielder Water; Lake Vyrnwy; Ladybower Reservoir 🚀; Elan Valley Reservoirs; Grafham Water; Carsington Water; Chew Valley Lake; Draycote Water; Llyn Celyn 🚀; Burrator Reservoir; Silent Valley Reservoir; Poulaphouca Reservoir; Queen Elizabeth II Reservoir; Llyn Brianne; Llyn Clywedog; Cow Green Reservoir; Scar House Reservoir; Inniscarra Reservoir; Carrigadrohid Reservoir

### K0402_02 – Name gorges, canyons and caves visited by tourists in the British Isles
Granice: Named natural gorges, canyons, ravines and caves that tourists can visit; man-made tunnels, mines and quarries do not count.
Odgovori: Cheddar Gorge; Fingal's Cave; Avon Gorge; Wookey Hole 🚀; Kents Cavern; Dan yr Ogof; Peak Cavern; Gordale Scar; Dunloe Gap; Marble Arch Caves; Dunmore Cave; Aillwee Cave; Mitchelstown Cave; Blue John Cavern; Gaping Gill 🚀; Smoo Cave; Corrieshalloch Gorge; Fairy Glen; Glenariff Glen; Ogof Ffynnon Ddu; Doolin Cave

### K0403_02 – Name a peninsula or cape in the British Isles
Granice: Named peninsulas, capes and headlands only; islands do not count
Odgovori: Land's End; Beachy Head; Cornwall; The Lizard; Cape Wrath; Gower Peninsula; Wirral Peninsula; Dungeness; Kintyre; Mull of Kintyre; Dingle Peninsula; Malin Head; Mizen Head; Inishowen Peninsula; Lleyn Peninsula; Flamborough Head; Spurn Head; Ardnamurchan Point; Duncansby Head; Hook Head; Loop Head; Dunnet Head 🚀; Ness Point 🚀; Hartland Point; Start Point; Strumble Head; St David's Head; Mull of Galloway

### K0404_01 – Name a valley in Britain or Ireland.
Granice: Named valleys and glens only; whole regions, vales and mountain ranges do not count
Odgovori: Glencoe; Glendalough; Wye Valley; Great Glen; Glen Nevis; Glen Shiel; Wensleydale; Swaledale; Nidderdale; Boyne Valley; Glen of Aherlow; Glen Affric; Glen Lyon; Ribble Valley; Glenmalure; Hell's Glen 🚀; Valley of the Rocks 🚀

### K0404_02 – Name a large forest or woodland area in Britain or Ireland.
Granice: Named forests, woods or forest regions only; single trees and parks do not count
Odgovori: New Forest; Forest of Dean; Sherwood Forest; Kielder Forest; Epping Forest; Ashdown Forest; Wyre Forest; Savernake Forest; Thetford Forest; Hatfield Forest; Forest of Bowland; Caledonian Forest; Rothiemurchus Forest; Black Wood of Rannoch; Killarney Oakwoods; Ettrick Forest 🚀; Wistman's Wood 🚀

### K0405_01 – Name a wild animal that is endangered or legally protected in Britain or Ireland.
Granice: Wild animals only, known as endangered or protected by law or a threatened-species list; no pets, farm animals or plants.
Sumnjivo: preklapanje 0.32
Odgovori: Red squirrel; Otter; Golden eagle; Pine marten; Red kite; Hedgehog; Bottlenose dolphin; Corncrake; Water vole; Hen harrier; Cornish chough; European eel; White-tailed eagle; Harbour porpoise; Great crested newt; Sand lizard; Large blue; Freshwater pearl mussel 🚀; Kerry slug 🚀

### K0405_02 – Name a named nature reserve, nature park or biosphere reserve in Britain or Ireland that is not a national park.
Granice: Named protected areas such as national nature reserves, areas of outstanding natural beauty (AONB), biosphere reserves, nature parks or marine reserves; no national parks, no unnamed sites, no cities or general heritage sites.
Odgovori: Cotswolds; Burren; Dorset; Malvern Hills; Mourne Mountains; Dungeness; Wicken Fen; Skomer; Lundy 🚀; Isles of Scilly; Braunton Burrows; Dyfi; Galloway and Southern Ayrshire; Kerry; Fair Isle 🚀

### K0502_01 – Name a city in Europe outside Great Britain and Ireland that many people from Britain and Ireland visit for a short city break.
Granice: Only cities, not countries or regions; cities in Great Britain and Ireland do not count.
Odgovori: Paris; Amsterdam; Barcelona; Rome; Prague; Berlin; Venice; Florence; Madrid; Lisbon; Vienna; Budapest; Krakow; Copenhagen; Stockholm; Brussels; Munich; Porto; Seville; Malaga; Palma; Milan; Naples; Athens; Reykjavik; Oslo; Bruges 🚀; Dubrovnik; Split; Riga; Tallinn; Vilnius; Warsaw; Hamburg; Zurich; Geneva; Nice; Marseille; Lyon; Bordeaux; Valencia; Ljubljana 🚀

### K0601_01 – Name a hand tool used in a garden or on a field
Granice: Hand tools only, used by hand in a garden, field or hedge; no motor tools such as mowers, strimmers or chainsaws.
Odgovori: Spade; Fork; Rake; Hoe; Dutch hoe; Trowel; Shovel; Secateurs; Shears; Loppers; Pruning saw; Scythe; Sickle; Pickaxe; Mattock; Pitchfork; Dibber; Edging iron; Half-moon edger; Hand weeder; Billhook 🚀; Daisy grubber 🚀; Garden knife; Grafting knife; Bulb planter

### K0602_01 – Name a machine used on a farm.
Granice: Vehicles and machines used on a farm; no hand tools.
Odgovori: Tractor; Combine harvester; Plough; Baler 🚀; Seed drill; Muck spreader 🚀; Milking machine; Rotavator; Quad bike; Telehandler; Harrow; Sprayer; Forage harvester; Hay rake; Trailer

### K0603_01 – Name an adhesive, filler or sealant used in building or repairs
Granice: Products or substances used to glue, fill gaps or seal; not paints, not wood products, not tools
Odgovori: Silicone sealant; Mortar; Grout; Filler; Caulk 🚀; PVA glue; Contact adhesive; Epoxy resin; Expanding foam; Mastic asphalt; Bitumen; Putty; Tile adhesive; Acrylic sealant; Polysulphide sealant; Pitch 🚀

### K0603_02 – Name a metal or alloy used in building, pipes, roofs or repairs
Granice: Metals or alloys used for building structures, pipes, roofs, cladding, fittings or tools; not coins, not jewellery, not electronics
Sumnjivo: preklapanje 0.46
Odgovori: Steel; Stainless steel; Iron; Cast iron; Copper; Lead; Zinc; Aluminium; Brass; Bronze; Solder 🚀; Gunmetal 🚀; Titanium

### K0604_01 – Name a fitting or small part of a door or window.
Granice: Only parts that are fitted to a door or window (hardware, locks, handles, stays, seals). Not the door or window itself, not glass, wood or frame, and not items that are simply screwed to a wall.
Odgovori: Hinge; Lock; Handle; Door knob; Letterbox; Latch; Deadbolt; Barrel bolt; Door chain; Door stop; Door closer; Peephole; Knocker; Window catch; Weatherstrip; Escutcheon; Cylinder; Window stay; Espagnolette 🚀; Sash cord 🚀

### K0605_01 – Name a kind of building, by its use or its form.
Granice: Name a type of building such as house, church or factory. Not a single named building, and not a building part like a roof or door.
Odgovori: house; church; castle; factory; school; hospital; farmhouse; cottage; bungalow; flat; terraced house; semi-detached house; detached house; barn; lighthouse; cathedral; mosque; synagogue; temple; warehouse; office block; shop; pub; hotel; theatre; museum; library; prison; stadium; railway station; bank; garage; cinema; tenement; round tower 🚀; crannog 🚀

### K0605_02 – Name a type of large road or infrastructure structure.
Granice: Name a kind of structure such as bridge, tunnel or dam. Not a single named structure, and not a small item like a road sign or kerb.
Odgovori: bridge; tunnel; dam; motorway; viaduct; suspension bridge; flyover; underpass; causeway; embankment; sea wall; breakwater; pier; canal lock; cable-stayed bridge; arch bridge; drawbridge; ring road; bypass; flood barrier; footbridge; aqueduct; weir; barrage; cantilever bridge; sluice 🚀; culvert 🚀