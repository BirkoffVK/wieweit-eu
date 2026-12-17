# Pregled kandidata (Sonnet agent) – korak 5

Igra: the WHOLE continent game "Europe and the Americas": questions must work for players from every European and American country in every language – never about one country, region or language. Answers come from all of Europe and both Americas.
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0506_01 – Name an airline company based in Europe or the Americas.
Granice: Any airline company based in Europe or the Americas, current or former; not airports, alliances, or airplane makers.
Odgovori: Lufthansa; British Airways; Air France; KLM; Ryanair; easyJet; Iberia; ITA Airways; Swiss; Austrian Airlines; SAS; Finnair; Aer Lingus; TAP Air Portugal; Wizz Air; Virgin Atlantic; Aeroflot; Icelandair; LOT Polish Airlines; Norwegian; Brussels Airlines; Vueling; Eurowings; Condor; Jet2; TUI fly; Transavia; Air Baltic; Aegean Airlines; Pan Am 🚀; Cubana 🚀; American Airlines; Delta Air Lines; United Airlines; Southwest Airlines; Air Canada; JetBlue; Alaska Airlines; WestJet; Aeromexico; LATAM; Avianca; Aerolineas Argentinas; Copa Airlines; GOL; Azul; Air Transat; Spirit Airlines; Frontier Airlines; Hawaiian Airlines; TWA; Allegiant Air; Porter Airlines; Volaris; Viva Aerobus

### K0506_02 – Name a type of accommodation for travellers.
Granice: Places to stay overnight while travelling; not named hotels or hotel brands, and not places to eat or places to sleep at home.
Odgovori: Hotel; Hostel; Motel; Bed and breakfast; Campsite; Guesthouse; Resort; Inn; Apartment; Cabin; Lodge; Youth hostel; Villa; Bungalow; Cottage; Boarding house; Holiday rental; Chalet; Caravan; Motorhome; Tent; Hut; Farmhouse; Houseboat; Dormitory; Treehouse 🚀; Yurt 🚀; Parador; Gîte; Agriturismo; Pousada; Albergue

### K0601_01 – Name a hand tool used to measure, check level, or mark lines.
Granice: Hand tools for measuring, checking level or square, or marking lines (e.g. rulers, levels, squares, marking tools); not saws or hammers; not power tools
Odgovori: Tape measure; Ruler; Spirit level; Pencil; Try square; Carpenter's square; Combination square; Protractor; Calipers; Chalk line; Plumb bob 🚀; Micrometer; Straightedge; Dividers; Folding ruler; Yardstick; Marking gauge; Scriber 🚀; Bevel gauge

### K0602_01 – Name a machine used for garden work.
Granice: Motor-driven or electric machines for garden work only; not hand tools such as rakes, spades or secateurs.
Odgovori: Lawn mower; Hedge trimmer; Chainsaw; Leaf blower; Strimmer; Pressure washer; Ride-on mower; Robotic lawn mower; Rotary tiller; Wood chipper; Pole saw; Lawn aerator; Scarifier; Garden pump; Post hole digger 🚀; Stump grinder 🚀

### K0602_02 – Name a tool or machine that runs on a rechargeable battery pack.
Granice: Cordless tools and machines for work, garden or home only; not phones, laptops, toys or devices with mains cables.
Odgovori: Cordless drill; Cordless vacuum cleaner; Impact driver; Cordless circular saw; Cordless jigsaw; Angle grinder; Cordless hammer drill; Cordless leaf blower; Cordless lawn mower; Cordless screwdriver; Reciprocating saw; Cordless hedge trimmer; Cordless nail gun; Cordless sander; Multi-tool; Cordless glue gun 🚀; Cordless chainsaw; Cordless planer; Heat gun; Staple gun; Cordless wet vacuum; Cordless pressure washer; Cordless tyre inflator; Cordless sewing machine 🚀

### K0603_01 – Name a mineral, ore or fuel that is mined, drilled or pumped out of the ground
Granice: Only raw materials extracted from the earth (minerals, metal ores, fossil fuels and similar). Not building materials, sand or gravel, and not finished products made from raw materials.
Sumnjivo: preklapanje 0.42
Odgovori: coal; crude oil; natural gas; iron ore; copper; gold; silver; diamond; salt; bauxite; lithium; uranium; nickel; zinc; lead; tin; platinum; graphite; gypsum; peat 🚀; potash 🚀; manganese; cobalt; sulphur; tungsten; lignite

### K0603_02 – Name a glue, sealant, mastic, mortar, putty or filler used to stick, seal or fill materials
Granice: Only products that stick, seal or fill materials (glues, sealants, mastics, mortars, putties, fillers and similar). Not paints, varnishes, or the base materials themselves.
Odgovori: mortar; silicone sealant; caulk; super glue; PVA glue; epoxy; grout; filler; glue stick; hot glue; mastic; putty; tile adhesive; contact adhesive; expanding foam; wallpaper paste; joint compound; polyurethane adhesive; rubber cement; flooring adhesive; lime putty 🚀; casein glue 🚀

### K0604_01 – Name a thing used to tie, bind or hang something up.
Granice: Rope, string, chain, tape, strap, cord or similar; not screws, nails, fixings or knots.
Odgovori: Rope; String; Chain; Tape; Elastic band; Cable tie; Strap; Bungee cord; Wire; Ribbon; Washing line; Duct tape; Shoelace; Velcro; Masking tape; Twine; Lanyard; Yarn; Gaffer tape 🚀; Paracord 🚀

### K0604_02 – Name a small electrical part or fitting, such as a plug or a fuse.
Granice: Plugs, switches, fuses, cables and similar small parts or fittings; not whole appliances or electronic devices.
Odgovori: Plug; Socket; Switch; Fuse; Cable; Wire; Extension cord; Adapter; Circuit breaker; Dimmer; Junction box; Resistor; Capacitor; Connector; Jumper cable; Terminal block; Lampholder; Relay; Diode; Transistor; Wall plate; Residual current device; Chocolate block 🚀; Cable gland 🚀

### K0605_01 – Name a vehicle or machine used on a building site.
Granice: Construction vehicles and machines used on a building site, e.g. diggers and cranes; not road cars, private vehicles or hand tools.
Odgovori: Excavator; Crane; Tower crane; Bulldozer; Dump truck; Cement mixer; Concrete pump; Backhoe loader; Wheel loader; Forklift; Telehandler; Road roller; Motor grader; Asphalt paver; Pile driver 🚀; Trencher; Jackhammer; Plate compactor 🚀; Cherry picker; Scissor lift; Mini digger; Generator; Air compressor; Skid steer loader

### K0605_02 – Name a part of a building's structure.
Granice: Structural or architectural parts of a house or building, e.g. walls, roof, foundation; not rooms, furniture, appliances or building materials.
Odgovori: Wall; Roof; Foundation; Floor; Ceiling; Door; Window; Column; Beam; Staircase; Chimney; Balcony; Facade; Gable; Eaves; Gutter; Arch; Dome; Truss; Parapet 🚀; Lintel 🚀; Joist; Rafter; Vault; Threshold; Window sill

### K0606_01 – Name a type of flooring.
Granice: A material or surface used to cover a floor; not a room, a tool or a cleaning product.
Odgovori: Carpet; Hardwood; Tile; Vinyl; Laminate; Linoleum; Parquet; Marble; Granite; Slate; Stone; Concrete; Brick; Cork; Bamboo; Ceramic tile; Porcelain tile; Terrazzo; Engineered wood; Rubber 🚀; Seagrass 🚀; Mosaic; Limestone; Travertine; Sisal; Epoxy resin; Terracotta

### K0606_02 – Name a decorative item for the home.
Granice: An object hung or placed in a home only to decorate it; not furniture, not lamps or lighting, not plants.
Odgovori: Painting; Picture frame; Mirror; Vase; Candle; Figurine; Wall clock; Cushion; Poster; Print; Canvas; Tapestry; Wreath; Garland; Sculpture; Snow globe; Candlestick; Bowl; Wall sticker; Dreamcatcher 🚀; Macramé wall hanging; Bookends; Terrarium; Globe; Kokeshi doll 🚀; Wind chime

### K0702_01 – Name a type of medical doctor or specialist.
Granice: Medical doctors by specialisation, such as heart or skin doctors; not nurses, therapists, dentists or other health workers.
Odgovori: cardiologist; dermatologist; surgeon; pediatrician; psychiatrist; general practitioner; gynecologist; neurologist; oncologist; radiologist; anesthesiologist; orthopedic surgeon; neurosurgeon; ophthalmologist; otolaryngologist; urologist; endocrinologist; gastroenterologist; pathologist; proctologist 🚀; andrologist 🚀; pulmonologist; nephrologist; rheumatologist; hematologist; immunologist

### K0702_02 – Name a medical instrument or device used by doctors or nurses.
Granice: A tool or machine used in medical care or examinations; not medicines, drugs, hospital beds or furniture.
Odgovori: stethoscope; thermometer; syringe; X-ray machine; scalpel; defibrillator; ultrasound machine; MRI scanner; CT scanner; ECG machine; pulse oximeter; ventilator; otoscope; catheter; forceps; glucose meter; blood pressure monitor; ophthalmoscope; reflex hammer; nebulizer; infusion pump; speculum; tongue depressor 🚀; bedpan 🚀

### K0703_01 – Name a traditional craft trade.
Granice: Manual trades learned by apprenticeship, such as carpenter, blacksmith or cooper. Food trades such as baker or butcher do not count; a craft done only as a hobby at home does not count.
Odgovori: Carpenter; Blacksmith; Tailor; Potter; Mason; Bricklayer; Weaver; Cobbler; Shoemaker; Locksmith; Goldsmith; Cooper; Wheelwright; Thatcher; Saddler; Glazier; Farrier; Bookbinder; Joiner; Tanner; Plasterer; Turner; Cutler; Dyer; Wainwright; Ropemaker; Chandler 🚀; Fuller 🚀

### K0703_02 – Name a hobby craft made by hand at home.
Granice: Handmade crafts done at home for pleasure, such as knitting, pottery or woodcarving. Paid professional trades such as carpenter or blacksmith do not count.
Odgovori: Knitting; Crochet; Embroidery; Sewing; Pottery; Woodcarving; Quilting; Cross-stitch; Weaving; Origami; Papier-mâché; Needlepoint; Papercraft; Candle making; Soap making; Jewellery making; Beadwork; Macramé; Felting; Whittling; Basket weaving; Scrapbooking; Leatherwork; Lacemaking; Bookbinding; Decoupage; Stained glass making; Rag rugging 🚀; Quilling 🚀

### K0704_01 – Name a military or police rank.
Granice: Rank titles in the army, navy, air force or police, e.g. sergeant or admiral; not job names like soldier or guard.
Odgovori: Private; Corporal; Lance corporal; Sergeant; Staff sergeant; Sergeant major; Warrant officer; Petty officer; Seaman; Midshipman 🚀; Ensign; Lieutenant; Second lieutenant; Captain; Commander; Commodore 🚀; Major; Colonel; Brigadier; General; Field marshal; Admiral; Constable; Inspector; Chief inspector; Superintendent; Commissioner

### K0705_01 – Name a form or paper you fill in for an office, government, bank or business
Granice: Official or business forms and papers you complete or sign; not single words, letters or spelling
Odgovori: Tax return; Job application; Passport application; Visa application; Loan application; Invoice; Purchase order; Expense report; Timesheet; Insurance claim form; Customs declaration; Census form; Registration form; Mortgage application; Driving licence application; Medical questionnaire; Survey questionnaire; Lottery ticket 🚀; Ballot paper 🚀; Employment contract

### K0705_02 – Name a department or division of a company
Granice: Areas or functions inside a business, such as teams or divisions; not job titles, company names or products
Odgovori: Human Resources; Finance; Accounting; Marketing; Sales; Purchasing; Research and Development; Information Technology; Legal; Customer Service; Production; Logistics; Quality Assurance; Administration; Facilities 🚀; Engineering; Public Relations; Internal Audit; Payroll; Warehouse; Security; Training; Mailroom 🚀