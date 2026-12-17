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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_03 – Name natural waterfalls known across the British Isles
Granice: Natural waterfalls in Great Britain or Ireland only; dams, weirs, fountains and man-made cascades do not count.
Odgovori: Powerscourt Waterfall; Torc Waterfall; Pistyll Rhaeadr; High Force; Aira Force; Falls of Clyde; Glencar Waterfall; Henrhyd Falls; Hardraw Force; Steall Falls; Kinder Downfall; Stock Ghyll Force; Lodore Falls; Thornton Force; Bracklinn Falls; Eas a' Chual Aluinn 🚀; Sgwd yr Eira 🚀; Cauldron Snout

### K0103_01 – Name a town, village or place in the British Isles with a word for mountain, hill or peak in its name.
Granice: Towns, villages, islands or districts in GB or Ireland; the name must contain 'mount', 'hill', 'bryn', 'moel', 'knock' or 'ben' in English, Welsh, Gaelic or Irish; a mountain or hill named only as a landmark does not count.
Sumnjivo: malo odgovora (9)
Odgovori: Mountain Ash; Mountsorrel; Hillsborough; Hilltown; Knock; Brynmawr; Brynamman; Moelfre 🚀; Benbecula 🚀

### K0103_02 – Name a town, village or district in the British Isles with 'bridge' or a word for bridge in its name.
Granice: Towns, villages or districts in GB or Ireland; English 'bridge', Welsh 'pont' and Irish 'droichead' in the name count; bridges themselves and bridges as landmarks do not count.
Odgovori: Cambridge; Bridgend; Drogheda; Pontypridd; Bridgwater; Bridgnorth; Stalybridge; Newbridge; Bridport; Pontypool; Bridge of Allan 🚀; Bridge of Weir 🚀; Pontardawe

### K0103_03 – Name a town in the British Isles with 'new' in its name.
Granice: Towns, cities or villages in GB or Ireland whose English name contains 'new' as a word or part of a word (Newcastle, Newport, Newton); the Welsh word 'newydd' in a name counts too; the name must be the usual one, not a street or district.
Odgovori: Newcastle upon Tyne; Newport; Newry; Newquay; Newmarket; Newbury; Newtown; Newhaven; Newark-on-Trent; Newtownabbey; Newtownards; Newton Abbot; Newtonmore 🚀; Newton Stewart; Newburgh; Newbiggin-by-the-Sea; Newton-le-Willows; Newcastle Emlyn 🚀

### K0104_01 – Name a mountain in the British Isles that is a single named peak.
Granice: One named peak only, no mountain ranges or hill groups; famous or high peaks in Great Britain or Ireland.
Odgovori: Ben Nevis; Snowdon; Carrauntoohil; Scafell Pike; Croagh Patrick; Cairn Gorm; Pen y Fan; Ben Lomond; Helvellyn; Lugnaquilla; Slieve Donard; Cadair Idris; Mount Errigal 🚀; Ben Macdui 🚀; Skiddaw; Ben Lawers; Brandon Mountain

### K0104_03 – Name a historic region or province in the British Isles.
Granice: Traditional named region, kingdom or province within Great Britain or Ireland; not a whole country and not a modern council area.
Odgovori: Ulster; Munster; Connacht; Leinster; East Anglia; Wessex; Mercia; Yorkshire; Northumbria; Galloway; Lothian; Highlands; Gwynedd; Powys; Gwent; Argyll; Dyfed; Strathclyde 🚀; Dalriada 🚀; Mide

### K0105_01 – Name a ski or snow sports centre in the British Isles.
Granice: Places with ski lifts or snow slopes, including indoor and dry-slope centres; not mountains or towns without snow sports facilities.
Sumnjivo: malo odgovora (7)
Odgovori: Cairngorm Mountain; Glenshee; Nevis Range; Glencoe Mountain; The Lecht; Hillend 🚀; Chill Factore 🚀

### K0105_02 – Name a seaside town or beach resort in the British Isles.
Granice: Coastal places visited mainly for beaches and summer holidays; not island resorts and not large cities visited for other reasons.
Odgovori: Blackpool; Brighton; Bournemouth; Scarborough; Newquay; Torquay; Llandudno; Tenby; Weston-super-Mare; Bray; Bundoran 🚀; Tramore 🚀; Salthill

### K0105_03 – Name a famous beach or bay in the British Isles.
Granice: Named beaches, bays or strands that are well known to visitors; not whole towns or cities.
Sumnjivo: malo odgovora (8)
Odgovori: Rhossili Bay; Camber Sands; Woolacombe Bay; Inch Strand; Holkham Beach; Luskentyre; Sandwood Bay 🚀; Barafundle Bay 🚀

### K0105_04 – Name a small fishing town or harbour village on the coast of the British Isles.
Granice: Small harbour or fishing towns and villages on the coast; not big cities and not large commercial ports.
Odgovori: Robin Hood's Bay; Mousehole; Staithes; Port Isaac; Clovelly; Polperro; Dingle; Anstruther; Pittenweem; Solva; Aberaeron; Kilmore Quay; Ballycotton; Crovie 🚀; Porthgain 🚀

### K0201_03 – Name a county, current or historic, in England, Scotland, Wales, Northern Ireland or the Republic of Ireland.
Granice: Only counties count; countries, provinces, cities, metropolitan areas and regions such as Leinster or the Highlands do not count.
Sumnjivo: preklapanje 0.43
Odgovori: Kent; Cornwall; Yorkshire; Devon; Cork; Kerry; Galway; Donegal; Dublin; Antrim; Down; Londonderry; Tyrone; Fermanagh; Armagh; Argyll; Fife; Lanarkshire; Aberdeenshire; Orkney; Shetland; Anglesey; Pembrokeshire; Carmarthenshire; Glamorgan; Monmouthshire; Rutland 🚀; Bute 🚀; Middlesex; Westmorland; Cumberland; Northumberland; Lincolnshire; Suffolk; Essex; Surrey; Dorset; Wiltshire; Worcestershire; Hampshire; Berkshire; Hertfordshire; Oxfordshire; Norfolk; Cumbria; Bedfordshire; Buckinghamshire; Cambridgeshire; Derbyshire; Leicestershire; Nottinghamshire; Northamptonshire; Warwickshire; Shropshire; Staffordshire; Somerset; Gloucestershire; Herefordshire; Lancashire; Merseyside; Durham; Caithness; Ayrshire; Renfrewshire; Stirlingshire; Midlothian; Angus; Moray; Dumfriesshire; Wigtownshire; Wexford; Waterford; Limerick; Tipperary; Mayo; Sligo; Meath; Kildare; Wicklow; Clare; Louth; Kilkenny; Roscommon; Westmeath; Offaly; Laois; Carlow; Cavan; Monaghan; Longford; Leitrim

### K0202_01 – Name a village in the mountains of Britain or Ireland that tourists like to visit.
Granice: Small villages in upland or mountain areas of Great Britain or Ireland; not towns or cities, not single peaks, not passes.
Odgovori: Grasmere; Glencoe; Betws-y-Coed; Castleton; Glendalough; Beddgelert 🚀; Llanberis; Hawes; Malham; Braemar; Capel Curig 🚀; Laragh; Tyndrum; Kinlochleven; Carrbridge; Buckden

### K0202_02 – Name a mountain pass in Britain or Ireland.
Granice: Named passes or gaps through mountains or hills that roads or paths cross; not mountains, peaks, hills or towns.
Odgovori: Hardknott Pass 🚀; Wrynose Pass; Kirkstone Pass; Snake Pass; Llanberis Pass; Conor Pass; Gap of Dunloe; Healy Pass; Moll's Gap; Sally Gap; Bealach na Bà; Rest and Be Thankful; Drumochter Pass; Pass of Killiecrankie; Cairnwell Pass; Devil's Elbow 🚀; Bwlch y Groes; Barnesmore Gap

### K0202_03 – Name a county town, the administrative seat of a county in Britain or Ireland.
Granice: Only the main administrative town of a county (seat of the county council or county government); not national capitals, not other towns of a county, not cities that are not county seats.
Odgovori: Exeter; Cork; Limerick; Galway; Sligo; Dorchester; Taunton; Lewes; Chelmsford; Hertford; Maidstone; Warwick; Ennis; Tralee; Wexford; Kilkenny; Dundalk; Mullingar; Letterkenny; Carmarthen; Oakham 🚀; Carrick-on-Shannon 🚀; Mold; Caernarfon; Llandrindod Wells; Dumfries; Naas; Clonmel; Dungarvan

### K0203_01 – Name a capital city of a country outside Europe.
Granice: Capital of a sovereign country in Asia, Africa, the Americas or Oceania; European capitals, state or provincial capitals and former capitals do not count.
Odgovori: Washington, D.C.; Tokyo; Beijing; Ottawa; Mexico City; Buenos Aires; Cairo; New Delhi; Seoul; Singapore; Bangkok; Kabul; Brasília; Canberra; Wellington; Kathmandu; Abu Dhabi; Doha; Riyadh; Tehran; Hanoi; Jakarta; Manila; Kuala Lumpur; Nairobi; Lima; Santiago; Bogotá; Havana; Pyongyang; Baghdad; Damascus; Beirut; Amman; Pretoria; Abuja; Addis Ababa; Kingston; Harare; Accra; Islamabad; Dhaka; Colombo; Ulaanbaatar; Algiers; Rabat; Tunis; Dakar; Thimphu 🚀; Funafuti 🚀

### K0301_01 – Name a thing or place you meet on a long motorway trip in the British Isles – physical features, roadside places or situations on or beside the motorway; not vehicles, place names or traffic rules
Granice: 
Odgovori: Service station; Rest area; Lay-by; Toll booth; Hard shoulder; Slip road; Roundabout; Junction; Gantry; Speed camera; Average speed camera; Roadworks; Contraflow; Central reservation; Crash barrier; Cat's eyes 🚀; Rumble strip; Emergency refuge area 🚀; Overbridge; Emergency roadside telephone; Traffic jam; Accident

### K0301_02 – Name a road tunnel in the British Isles that cars can drive through – named road tunnels in Great Britain or Ireland, including underwater and mountain tunnels; not railway tunnels, pedestrian tunnels or the Channel Tunnel
Granice: 
Odgovori: Mersey Tunnels; Blackwall Tunnel; Dartford Tunnel; Clyde Tunnel; Tyne Tunnel; Rotherhithe Tunnel 🚀; Hindhead Tunnel 🚀; Conwy Tunnel; Limerick Tunnel; Dublin Port Tunnel

### K0302_01 – Name a job that people do at a railway station or on a train in the British Isles.
Granice: Staff roles at stations or on trains only; not company owners, passengers, or trackside, signal-box and engineering roles.
Odgovori: Train driver; Station manager; Guard; Ticket inspector; Conductor; Ticket office clerk; Porter; Train manager; Customer service assistant; Platform assistant; Ticket collector; Train cleaner; Buffet attendant; Dining car chef 🚀; Fireman 🚀

### K0302_02 – Name a scenic or mountain railway in Great Britain or Ireland – a named line famous for its views or for its tourist or heritage trains, including rack and cog railways.
Granice: Named lines, tramways and funiculars in GB or Ireland mainly known for scenery or as tourist or heritage services; not city metro or everyday commuter lines.
Odgovori: Snowdon Mountain Railway; West Highland Line; Jacobite steam train; Settle–Carlisle Line; Ffestiniog Railway; Welsh Highland Railway; Talyllyn Railway; North Yorkshire Moors Railway; Keighley and Worth Valley Railway; Severn Valley Railway; Bluebell Railway; Vale of Rheidol Railway; Ravenglass and Eskdale Railway; Great Orme Tramway; Giant's Causeway Tramway; Brecon Mountain Railway; Lynton and Lynmouth Cliff Railway 🚀; Heights of Abraham cable car 🚀

### K0303_01 – Name a part of a car
Granice: Any component of a car, inside or outside; not car brands, models or fuels
Odgovori: Engine; Wheel; Tyre; Steering wheel; Brake; Brake pedal; Brake pad; Brake disc; Accelerator; Clutch; Gearbox; Gear stick; Handbrake; Windscreen; Windscreen wiper; Windscreen washer; Headlight; Tail light; Indicator; Brake light; Fog light; Bumper; Bonnet; Boot; Wing; Door; Window; Wing mirror; Rear-view mirror; Roof; Sunroof; Roof rack; Seatbelt; Airbag; Seat; Headrest; Dashboard; Speedometer; Radio; Horn; Glovebox; Sun visor 🚀; Hubcap 🚀; Battery; Alternator; Starter motor; Spark plug; Radiator; Exhaust; Silencer; Catalytic converter; Fuel tank; Fuel cap; Oil filter; Air filter; Dipstick; Sump; Suspension; Shock absorber; Axle; Drive shaft; Chassis; Number plate; Grille; Spoiler; Tow bar; Fan belt; Timing belt; Camshaft; Piston; Cylinder; Turbocharger; Carburettor; Cruise control; Fuse box; Wheel nut; Jack; Spare wheel; Sill; Pillar; Sun roof