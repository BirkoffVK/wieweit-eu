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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1002_01 – Name a car body type.
Granice: Only body shapes or vehicle categories such as hatchback; no brand names and no specific model names.
Odgovori: Hatchback; Sedan; Estate; SUV; Convertible; Coupé; Pickup; Minivan; Crossover; Van; Roadster; Shooting brake 🚀; Targa 🚀; Fastback; Liftback; Limousine; Microcar; Supermini; Off-roader; Hardtop

### K1002_02 – Name a sports car or supercar brand.
Granice: Only brands known for sports or luxury performance cars; no individual car models and no mainstream brands that are not known for performance.
Odgovori: Ferrari; Lamborghini; Porsche; Aston Martin; McLaren; Bugatti; Maserati; Lotus; Alfa Romeo; Jaguar; Bentley; Koenigsegg; Pagani; Alpine; Lancia; Abarth 🚀; Morgan 🚀; Caterham; TVR; Rimac; Saleen; Noble; Ariel; Donkervoort; Zenvo; Ginetta; Lister; Hennessey; Spyker; Ascari; Venturi; Marussia; Ultima; Gumpert; Radical

### K1003_01 – Name a car part that wears out and needs regular replacement.
Granice: Only parts that a normal car needs to have replaced regularly during use, such as brake pads or wiper blades. Not fluids, not whole assemblies like the engine or gearbox, and not parts that normally last the whole life of the car.
Odgovori: Brake pads; Tyres; Wiper blades; Spark plugs; Oil filter; Air filter; Brake discs; Battery; Timing belt; Drive belt; Clutch; Headlight bulbs; Shock absorbers; Cabin air filter 🚀; Glow plugs 🚀; Fuel filter; Exhaust gaskets

### K1003_02 – Name a tyre brand.
Granice: Only companies whose brand makes tyres (car, van, truck, motorcycle or bicycle tyres). Not tyre sizes, tyre types, tyre shops or car brands that do not make their own tyres.
Odgovori: Michelin; Bridgestone; Goodyear; Continental; Pirelli; Dunlop; Yokohama; Hankook; Firestone; Kumho; Nokian; Falken; Toyo; Cooper; BFGoodrich; Maxxis; Uniroyal; Kenda; Vredestein; Nexen; Sailun; Westlake; Fulda; Semperit; Gislaved; Apollo; Linglong; Avon 🚀; Metzeler 🚀; Kleber; Riken; Mitas; Giti; Sumitomo; Cheng Shin

### K1004_01 – Name a tool used for repairs in a garage or workshop
Granice: Only hand or power tools used for repairs; not lifts, measuring or diagnostic devices, parts or consumables
Odgovori: Wrench; Screwdriver; Hammer; Pliers; Adjustable wrench 🚀; Socket wrench; Ratchet; Torque wrench; Allen key; Impact wrench; Drill; Angle grinder; Hacksaw; File; Chisel; Crowbar; Mallet; Tyre iron 🚀; Soldering iron; Pipe wrench; Jigsaw; Welder; Sander; Clamp; Grease gun; Rivet gun; Breaker bar; Tap and die

### K1005_01 – Name a type of cable used at home or in technology
Granice: Only named cable types used at home or in technology, e.g. HDMI; not plugs, sockets, connectors or unnamed wires
Odgovori: Ethernet cable; HDMI cable; USB cable; Power cord; Coaxial cable 🚀; Extension cord; Lightning cable; Audio cable; Optical fibre cable; DisplayPort cable; VGA cable; Thunderbolt cable; Speaker cable; Phone cord; RCA cable 🚀; Jumper cable; Scart cable; Patch cable; Ribbon cable; Crossover cable; SATA cable; Serial cable; Parallel cable; FireWire cable

### K1005_02 – Name a connector or port type on electronic devices
Granice: Only named connectors or ports on devices, e.g. HDMI; not cable types, not wall sockets, not generic words like "socket" or "port"
Odgovori: HDMI; USB-C; USB-A; Micro-USB; 3.5 mm jack; Lightning port; RJ45; SD card slot; microSD slot; VGA port; DisplayPort; DVI port; RCA jack; Mini-USB port; USB-B port; Thunderbolt port; TOSLINK port 🚀; Barrel jack; XLR connector; SIM card slot; PS/2 port; F-connector 🚀; Mini DisplayPort; Micro HDMI; DB9 serial port; DB25 parallel port; ExpressCard slot; FireWire port

### K1006_01 – Name a device that plays, records or amplifies sound
Granice: Any electrical or electronic device for playing, recording or amplifying sound, such as a speaker, microphone or radio; not music, songs or recordings themselves, and not video-only devices
Odgovori: speaker; headphones; microphone; radio; amplifier; record player; CD player; cassette player; Walkman; MP3 player; soundbar; subwoofer; earbuds; boombox; megaphone; hearing aid; dictaphone; tape recorder; mixing desk; guitar amplifier; karaoke machine; gramophone; walkie-talkie; jukebox; hi-fi system; public address system; stethoscope 🚀; ear trumpet 🚀

### K1006_02 – Name a household electrical appliance
Granice: Any electrical appliance used in a home for cooking, cleaning, laundry, cooling, heating or personal care; not smart home devices, not audio equipment, not lamps, phones or computers
Odgovori: washing machine; dishwasher; refrigerator; freezer; oven; microwave; toaster; kettle; electric hob; vacuum cleaner; tumble dryer; iron; hair dryer; coffee maker; food processor; blender; juicer; air conditioner; electric fan; electric heater; rice cooker; slow cooker; pressure cooker; deep fryer; sewing machine; extractor hood; bread maker; espresso machine; toaster oven; stand mixer; electric razor; electric toothbrush; hair straightener; humidifier; dehumidifier; waffle maker; sandwich maker; ice cream maker 🚀; garbage disposal 🚀

### K1101_01 – Name an emergency that calls for first aid.
Granice: A sudden injury or illness that needs immediate help before a doctor arrives; not the first-aid treatment itself and not a long-term disease.
Odgovori: Choking; Burn; Heart attack; Stroke; Drowning; Broken bone; Poisoning; Allergic reaction; Fainting; Seizure; Cardiac arrest; Heatstroke; Hypothermia; Frostbite; Electric shock; Snake bite; Asthma attack; Severe bleeding; Nosebleed; Sprain; Head injury; Low blood sugar; Dehydration; Lightning strike 🚀; Jellyfish sting 🚀

### K1102_01 – Name an internal organ of the human body.
Granice: Any organ inside the body (in the head, chest or abdomen); not bones, muscles, blood vessels, skin, eyes or other visible body parts.
Odgovori: Heart; Brain; Liver; Lungs; Stomach; Kidney; Intestines; Small intestine; Large intestine; Colon; Bladder; Gallbladder; Pancreas; Spleen 🚀; Thymus 🚀; Appendix; Esophagus; Larynx; Uterus; Ovary; Prostate; Thyroid; Adrenal gland; Pituitary gland; Duodenum

### K1103_01 – Name a disease or illness
Granice: Any named illness or disease; not symptoms (like fever or pain), injuries or bad habits.
Odgovori: Measles; Mumps; Rubella; Chickenpox; Shingles; Influenza; COVID-19; Pneumonia; Tuberculosis; Malaria; Cholera; Typhoid fever; Hepatitis; Diabetes; Asthma; Bronchitis; Tonsillitis; Appendicitis; Meningitis; Polio; Smallpox; Rabies; Tetanus; Whooping cough; Diphtheria; Scarlet fever; Yellow fever; Dengue fever; Ebola; HIV/AIDS; Syphilis; Gonorrhoea; Chlamydia; Leprosy; Plague; Anthrax; Cancer; Leukaemia; Melanoma; Alzheimer's disease; Dementia; Parkinson's disease; Multiple sclerosis; Epilepsy; Migraine; Depression; Schizophrenia; Bipolar disorder; Anorexia nervosa; Autism; Gout; Arthritis; Osteoporosis; Rickets; Scurvy; Anaemia; Haemophilia; Cystic fibrosis; Sickle cell disease; Down syndrome; Coeliac disease; Crohn's disease; Psoriasis; Eczema; Acne; Glaucoma; Cataract; Conjunctivitis; Hay fever; Lupus; Sepsis; Kidney stones; Sweating sickness 🚀; Kuru 🚀

### K1103_02 – Name a hospital department or room
Granice: Any ward, department or room found in a hospital; not medicines, staff jobs or equipment.
Odgovori: Emergency room; Intensive care unit; Operating theatre; Maternity ward; Labour ward; Paediatrics ward; Neonatal intensive care unit 🚀; Radiology; X-ray room; Laboratory; Pharmacy; Outpatient clinic; Waiting room; Reception; Recovery room; Psychiatric ward; Cardiology; Oncology; Neurology; Orthopaedics; Dialysis unit; Burns unit; Physiotherapy department; Morgue; Isolation room; Day surgery unit; Triage area; Plaster room; Blood bank; Endoscopy suite; MRI room; CT scan room; Dermatology; Ophthalmology; Gynaecology; Geriatrics ward; Trauma ward; Hospital cafeteria; Chapel; Hospital nursery; Urology; Nephrology; Gastroenterology; Haematology; Pathology; Quarantine ward; Hospital shop 🚀

### K1104_01 – Name a food that people consider healthy.
Granice: Any single food or ingredient that people commonly call good for health; not dishes, diets, supplements or brand names
Odgovori: Spinach; Broccoli; Kale; Carrots; Tomatoes; Blueberries; Apples; Bananas; Oranges; Avocado; Salmon; Sardines; Mackerel; Oats; Quinoa; Brown rice; Lentils; Chickpeas; Beans; Tofu; Almonds; Walnuts; Chia seeds; Flaxseed; Eggs; Yogurt; Kefir; Olive oil; Garlic; Sweet potato; Pumpkin; Beetroot; Cabbage; Cauliflower; Peas; Cucumber; Mushrooms; Pomegranate; Kiwi; Sauerkraut 🚀; Dark chocolate 🚀

### K1105_01 – Name a symptom of illness
Granice: A sign that a person is ill, which can be seen or felt in the body; not a disease name and not a type of pain
Odgovori: Fever; Cough; Vomiting; Diarrhoea; Nausea; Runny nose; Sneezing; Fatigue; Chills; Rash; Dizziness; Shortness of breath; Constipation; Loss of appetite; Sweating; Blurred vision; Swollen glands; Weight loss; Itching; Bloating; Night sweats; Coughing up blood; Jaundice 🚀; Hoarseness 🚀

### K1106_01 – Name a hairstyle or haircut.
Granice: Named hairstyles and haircuts (e.g. bob, mohawk, ponytail). Not styling products or tools, not facial hair alone, not general hair descriptions like "long" or "curly".
Odgovori: Bob; Ponytail; Mohawk; Bun; Braid; Afro; Buzz cut; Pixie cut; Mullet; Crew cut; Undercut; Dreadlocks; Fade; French braid; Bangs; Perm; Pompadour; Quiff; Bowl cut; Man bun; Cornrows; Topknot; Chignon; Lob; Crop; Box braids; Beehive 🚀; Mushroom cut 🚀; Bouffant; Flattop; Victory roll; Pageboy; Ducktail; Caesar; Shag; Rat tail; Bantu knots; Twists; Frosted tips; Wolf cut; Feathered hair; Wedge; Hi-top fade; Jheri curl; Marcel wave; Finger wave; Shingle bob; Eton crop; Flapper bob

### K1201_01 – Name a type of coat or jacket
Granice: Outer garments for cool or cold weather, such as coats, jackets and parkas; not underwear, hats, gloves, scarves or shoes
Odgovori: Parka; Anorak; Duffle coat; Trench coat; Bomber jacket; Puffer jacket; Down jacket; Overcoat; Raincoat; Denim jacket; Leather jacket; Windbreaker; Fleece jacket; Pea coat; Waxed jacket; Cagoule 🚀; Ski jacket; Softshell jacket; Hardshell jacket; Poncho; Chesterfield coat; Teddy coat; Shearling coat; Sheepskin coat; Trucker jacket; Varsity jacket; Quilted jacket; Gilet; Rain jacket; Field jacket; Donkey jacket 🚀; Harrington jacket; Pilot jacket; Ulster coat; Covert coat; Mackinaw coat

### K1202_01 – Name a type of sportswear or gym clothing.
Granice: Clothing worn for exercise or sport; not shoes, not accessories, not leggings or sweatpants (those count as trousers).
Sumnjivo: preklapanje 0.30
Odgovori: T-shirt; Tracksuit; Sports bra; Shorts; Hoodie; Sweatshirt; Tank top; Sports jersey; Polo shirt; Leotard; Swimsuit; Wetsuit; Windbreaker; Compression shorts; Cycling jersey; Boxing trunks; Ski suit; Rugby shirt; Judo gi 🚀; Rash guard 🚀

### K1203_01 – Name a type of shoe.
Granice: Any kind of shoe except boots (sneakers, sandals, heels and slippers all count); boots do not count.
Odgovori: Sneaker; Sandal; Loafer; Oxford; Derby; Brogue; Flip-flop; Slipper; Clog; Mule; Espadrille; Moccasin; Pump; Stiletto; High heel; Ballet flat; Wedge; Platform; Sling-back; Mary Jane; Monk strap; Penny loafer; Kitten heel; Boat shoe; Huarache; Geta; Plimsoll; Ballet shoe; Cleat; Winklepicker 🚀; Brothel creeper 🚀

### K1203_02 – Name a sneaker or sportswear brand.
Granice: Brands known mainly for sports shoes or sportswear; general fashion labels and sports clubs do not count.
Odgovori: Nike; Adidas; Puma; Converse; Reebok; New Balance; Vans; Asics; Under Armour; Skechers; Fila; Lululemon; The North Face; Umbro; Champion; Hoka; On; Salomon; Mizuno; Diadora; Kappa; Hummel; Le Coq Sportif; Lotto; Gymshark; Columbia; Patagonia; Yonex; Li-Ning; Saucony; Brooks; Ellesse; Sergio Tacchini; Joma; Kelme; Anta; Peak; Xtep; 361 Degrees; K-Swiss; Pony; Gola; Karhu 🚀; Hi-Tec 🚀