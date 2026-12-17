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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0606_01 – Name a type of lamp or light fitting used in a home.
Granice: Lamps and light fittings used inside homes, such as ceiling, wall, table, floor and bedside lights; not light bulbs, brands or outdoor lighting.
Odgovori: Chandelier; Ceiling light; Floor lamp; Table lamp; Pendant light; Wall light; Spotlight; Fairy lights; Bedside lamp; Desk lamp; Downlight; Strip light; LED strip light; Night light; Lantern; Lava lamp 🚀; Anglepoise lamp; Bulkhead light; Uplighter; Track light; Paraffin lamp; Rush light 🚀

### K0606_02 – Name a type of wall finish or wall decoration used in a home.
Granice: Wallpapers, plaster types, wall coverings and wall art such as paintings, prints or murals, used inside homes; not paint colours or brands.
Odgovori: Wallpaper; Wall tiles; Plaster; Painting; Print; Wood panelling; Mural; Mirror; Lining paper; Textured coating; Render; Tapestry; Mosaic; Exposed brick; Woodchip wallpaper 🚀; Flock wallpaper; Anaglypta; Vinyl wallpaper; Stucco; Limewash 🚀; Cork wall tiles; Stencil; Wallpaper border; Shiplap; Hessian wall covering; Venetian plaster

### K0701_01 – Name a tradesperson who comes to your home to repair or install something.
Granice: Only trades that visit homes to repair or fit something there; no shop staff, no architects, no jobs done only on building sites or in factories.
Odgovori: plumber; electrician; carpenter; joiner; painter and decorator; gas engineer; heating engineer; locksmith; glazier; plasterer; tiler; roofer; bricklayer; handyman; chimney sweep; carpet fitter; kitchen fitter; TV aerial installer; appliance repair technician; drainage engineer; thatcher 🚀; dry liner 🚀; damp proofer

### K0702_01 – Name a type of doctor who specialises in one field of medicine.
Granice: Only medical doctors named by their field of specialisation; no nurses, no non-medical professions such as optician or psychologist, no hospital wards.
Odgovori: cardiologist; psychiatrist; dermatologist; paediatrician; gynaecologist; obstetrician; neurologist; oncologist; orthopaedic surgeon; ophthalmologist; ENT specialist; urologist; endocrinologist; gastroenterologist; rheumatologist; haematologist; nephrologist; radiologist; anaesthetist; pathologist; geriatrician; general practitioner; surgeon; neurosurgeon; plastic surgeon; proctologist 🚀; phlebologist 🚀

### K0702_02 – Name an everyday illness or ailment that people commonly get.
Granice: Common illnesses and everyday ailments that most people have had or know; no rare conditions or syndromes known only to experts, no injuries.
Odgovori: flu; common cold; cough; sore throat; headache; migraine; asthma; diabetes; high blood pressure; bronchitis; pneumonia; chickenpox; measles; mumps; tonsillitis; sinusitis; stomach bug; food poisoning; hay fever; eczema; psoriasis; arthritis; back pain; depression; anxiety; heart attack; stroke; urinary tract infection; conjunctivitis; earache; toothache; athlete's foot; shingles; glandular fever; thrush; heartburn; indigestion; constipation; diarrhoea; cancer; gout; bunion; hiccups 🚀; verruca 🚀

### K0703_01 – Name an old profession that has disappeared or become rare.
Granice: Jobs that were common in the past but are rare or gone today; no current trades that are still widespread.
Odgovori: Lamplighter; Town crier; Knocker-up 🚀; Ostler; Tallyman; Bellman; Link boy; Costermonger; Leech gatherer; Knife grinder; Patten maker; Milkmaid 🚀; Crossing sweeper; Pedlar; Scullion; Page boy; Ice cutter; Wheelwright; Chairman; Night watchman

### K0703_02 – Name a craft trade that makes or mends cloth, clothes, hats or carpets.
Granice: Crafts that make or mend textiles, clothing, headwear, carpets and rugs; not shoes, leather goods or upholstery work.
Odgovori: Weaver; Tailor; Dressmaker; Seamstress; Milliner; Hatter; Dyer; Spinner; Knitter; Embroiderer 🚀; Lacemaker; Carpet weaver; Rug maker; Quilter; Sailmaker; Furrier; Hosier; Shirtmaker; Tweed weaver; Linen weaver; Glover; Corsetmaker; Clothes mender; Tapestry weaver; Fuller 🚀; Cloth dresser; Calico printer; Bleacher

### K0705_01 – Name a way to pay for things or a money service you use in daily life.
Granice: Not a loan, investment or savings product.
Odgovori: Cash; Debit card; Credit card; Contactless payment; Bank transfer; Direct debit; Standing order; Cheque; PayPal; Apple Pay; Google Pay; Revolut 🚀; Monzo; Starling; Postal order 🚀; Faster Payments; BACS; Cash card

### K0705_02 – Name a business document or form used by firms, staff or customers.
Granice: Not court papers, personal ID or private letters.
Odgovori: Invoice; Receipt; Contract; Quote; Purchase order; Credit note; Delivery note; Timesheet; Expense claim form; Payslip; P60; P45 🚀; Fit note; Statement of account; Balance sheet; Profit and loss account; Business plan; Non-disclosure agreement; Terms and conditions; Memorandum of Association 🚀; Annual return; Self Assessment tax return; VAT return; Letter of intent

### K0706_01 – Name a creative or art job in design, art, music or photography.
Granice: Job titles in design, art, music or photography (any country of the region). Not IT jobs, not writing jobs, not hobbies.
Odgovori: Graphic designer; Photographer; Painter; Musician; Illustrator; Sculptor; Songwriter; Composer; Interior designer; Fashion designer; Animator; Art director; Cartoonist; Photojournalist; Potter; Jeweller; Tattoo artist 🚀; Busker 🚀; Set designer; Luthier

### K0706_02 – Name a computer file type (a file ending or kind of file).
Granice: Common file formats or file endings used on computers and phones. Not programming languages, not software programs, not folder names.
Odgovori: PDF; JPG; PNG; GIF; MP3; MP4; ZIP; TXT; DOCX; XLSX; PPTX; EXE; HTML; CSV; WAV; MKV; RAR; SVG; EPUB; ISO 🚀; FLAC 🚀

### K0801_01 – Name a household appliance brand sold across the British Isles.
Granice: Only brand names of household appliances; not shops, not product models or types of appliance.
Odgovori: Dyson; Russell Hobbs; Morphy Richards; Kenwood; Breville; Swan 🚀; Tefal; Bosch; Siemens; Hotpoint; Beko; Zanussi; Indesit; Miele; Smeg; Electrolux; Hoover; Vax; De'Longhi; Philips; Sage; Ninja; KitchenAid; Black+Decker; Panasonic; Samsung; LG; Whirlpool; AEG; Candy; Neff; Stoves; Belling; Servis; Salter; Dualit 🚀

### K0801_02 – Name a food or drink you can heat or cook in a microwave.
Granice: Only foods and drinks; not containers, appliances or cooking methods.
Odgovori: Popcorn; Jacket potato; Soup; Porridge; Milk; Hot chocolate; Ready meal; Leftovers; Scrambled eggs; Steamed vegetables; Frozen peas 🚀; Fish fillet; Pasta; Rice; Melted chocolate; Butter; Bacon; Sausages; Mashed potato; Baked beans; Mug cake; Pizza; Nachos; Cheese; Christmas pudding 🚀; Water; Coffee; Gravy; Pasta sauce; Fudge

### K0802_01 – Name a food you cook in a frying pan.
Granice: Only the food itself (e.g. egg, bacon), not whole dishes or recipes; must be commonly fried in Great Britain or Ireland.
Odgovori: Egg; Bacon; Sausage; Mushroom; Onion; Potato; Tomato; Black pudding; Chicken; Steak; Pancake; Courgette 🚀; Garlic; Haddock; Lamb chop; Liver; Mince; Prawn; Spinach; Tofu; White pudding; Potato farl; Scallop; Halloumi; Spam 🚀

### K0802_02 – Name a food that is cooked in boiling water.
Granice: Only foods that are boiled or simmered in water or stock, not whole dishes or recipes; foods that are only fried, roasted or baked do not count.
Odgovori: Potato; Egg; Pasta; Rice; Carrot; Cabbage; Broccoli; Cauliflower; Brussels sprouts; Peas; Green beans; Ham; Spaghetti; Macaroni; Parsnip; Swede; Turnip; Leek; Beetroot; Lentils; Corned beef; Lobster; Crab; Mussels; Noodles; Kale; Oats; Couscous; Pearl barley; Tripe 🚀; Pig's trotter 🚀

### K0803_01 – Name an insect or small animal that lives in or visits a garden.
Granice: Only insects, spiders, worms, snails, slugs, amphibians and small mammals seen in gardens; no birds, pets or farm animals.
Odgovori: Ladybird; Earthworm; Garden snail; Slug; Hedgehog; Honeybee; Bumblebee; Garden spider; Common frog; Toad; Red admiral; Peacock butterfly; Cabbage white; Ant; Woodlouse; Earwig 🚀; Glow-worm 🚀; Hoverfly; Dragonfly; Damselfly; Mole; Wood mouse; Common shrew; Smooth newt; Centipede; Millipede; Grasshopper; Wasp; Daddy longlegs; Stag beetle

### K0803_02 – Name a plant grown in a pot, container, on a windowsill or on a balcony.
Granice: Only plants grown in pots, containers, indoors or on balconies; no plants in open garden soil, no trees or hedges, no vegetables grown in fields.
Sumnjivo: preklapanje 0.43
Odgovori: Spider plant; Peace lily; Snake plant 🚀; Cactus; Aloe vera; Geranium; Fuchsia; Busy Lizzie; Petunia; Begonia; African violet; Moth orchid; Rubber plant; Monstera; Fiddle-leaf fig; Jade plant; Pothos; Kentia palm; Christmas cactus; Poinsettia; Cyclamen; Hyacinth; Amaryllis; Lavender; Rosemary; Basil; Mint; Pansy; Marigold; Lobelia; Verbena; Ivy; Boston fern; Maidenhair fern; Calathea; Philodendron; Dracaena; Yucca; ZZ plant; Venus flytrap 🚀; Bonsai; Succulent

### K0804_01 – Name a piece of furniture or bedding that is found in a bedroom.
Granice: Only items normally kept in a bedroom (furniture or bedding). Not clothes, toys, bathroom or kitchen items.
Odgovori: Bed; Wardrobe; Chest of drawers; Duvet; Pillow; Mattress; Bedside table; Sheet; Blanket; Quilt; Headboard; Duvet cover; Pillowcase; Bunk bed; Cot; Divan; Dressing table; Four-poster bed; Futon; Eiderdown 🚀; Tallboy 🚀; Bolster; Canopy; Blanket box; Valance

### K0804_02 – Name a decorative object or picture that people hang on a wall or display in their home.
Granice: Only decorative items for display (pictures, ornaments, wall hangings). Not furniture, lamps, clocks, curtains or cushions.
Odgovori: Painting; Picture; Poster; Mirror; Vase; Ornament; Photo frame; Wreath; Sculpture; Figurine; Tapestry; Candle holder; Snow globe; Plate; Artificial plant; Sampler; Toby jug 🚀; Staffordshire figure 🚀; Bust

### K0805_01 – Name a household chore that people do regularly at home
Granice: Only recurring chores done at home (e.g. cleaning, laundry, tidying); not one-off repairs, gardening jobs or cleaning products and tools
Odgovori: Washing up; Hoovering; Laundry; Ironing; Dusting; Mopping; Sweeping; Cleaning the bathroom; Making the beds; Taking out the bins; Tidying up; Hanging out the washing 🚀; Folding the laundry; Wiping the kitchen surfaces; Defrosting the freezer 🚀