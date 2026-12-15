# BRIT: pregled 14. 12. 2026 - van: jezik (179, 180), duplikati (7, 16, 81, 98, 104), jedna zemlja (39); dopune kratkih lista cijelom regijom.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [7, 16, 39, 81, 98, 104, 179, 180]
FRAGE = {121: 'Name a football club from the British Isles.'}
GRENZEN = {121: 'Any club from England, Scotland, Wales, Northern Ireland or the Republic of Ireland that plays or has played in a national league counts.'}
IZBACI = {}


def _d(s, b=3):
    return [(n.strip(), [], b) for n in s.split(';') if n.strip()]


DOPUNA = {
    1: _d("Middlesbrough;Loughborough;Musselburgh;Jedburgh;Roxburgh;Hillsborough;Aldeburgh;Attleborough;Desborough;Maryborough;Bamburgh;Knaresborough;Market Harborough;Flamborough;Newborough", 2),
    2: _d("Woodhall Spa;Boston Spa;Tenbury Wells;Llanwrtyd Wells;Droitwich Spa;Cheltenham Spa;Strathpeffer Spa;Hotwells", 2),
    3: _d("Essex;Devon;Cornwall;Dorset;Norfolk;Suffolk;Wiltshire;Gloucestershire;Berkshire;Oxfordshire;Cambridgeshire;Herefordshire;Worcestershire;Monmouthshire;Vale of Glamorgan;Isle of Wight;Wexford;Cork;Hertfordshire;Lincolnshire", 2),
    9: _d("Coldstream;Gretna;Knighton;Pettigo;Belcoo;Clones;Monmouth;Hay-on-Wye;Carrickmacross;Newry;Jonesborough;Middletown;Aughnacloy;Lifford;Longtown;Kielder", 2),
    11: _d("Railcard;Day ticket;Day pass;Return ticket;Single ticket;Bus pass;Rover ticket;Freedom Pass;Zone 1-2 ticket;Rail pass;Rambler ticket;Contactless card;Student Leap Card;Young Person Railcard;Senior Railcard", 2),
    14: _d("Ullswater;Derwentwater;Coniston Water;Loch Ness;Lough Erne;Llyn Padarn;Lake Vyrnwy;Grasmere;Rydal Water;Wast Water;Buttermere;Llyn Tegid;Lough Corrib;Lough Ree;Loch Morlich;Loch Awe", 2),
    15: _d("Ullswater;Haweswater;Derwentwater;Loch Ness;Llyn Padarn;Llyn Gwynant;Llyn Cwellyn;Lough Leane;Upper Lake Glendalough;Loch Maree;Loch Awe;Crummock Water;Ennerdale Water;Thirlmere;Coniston Water;Loch Katrine;Lough Bray;Lough Dan;Llyn Peris;Llyn Crafnant;Loch Morlich;Loch Leven", 2),
    20: _d("Waterproof jacket;Anorak;Cagoule;Rain hat;Sou'wester;Galoshes;Mac;Mackintosh;Trench coat;Waterproofs;Parka;Rain boots;Wellington boots;Raincoat;Rain poncho;Waterproof cover;Golf umbrella;Pac-a-mac", 3),
    26: _d("Hex key;Allen key;Torx driver;Ratchet screwdriver;Pozidriv screwdriver;Impact wrench;Screw gun;Power drill;Drill driver;Nut driver;Socket wrench;Combi drill;Cordless screwdriver;Offset screwdriver;Stubby screwdriver;Torx key", 2),
    46: _d("Sofology;ScS;Bensons for Beds;Dreams;Habitat;Heal's;Made.com;Loaf;Multiyork;Barker and Stonehouse;Harvey Norman;Argos;Next Home;John Lewis;Wren Kitchens;Magnet;Homebase;Wayfair;Arighi Bianchi;Willow and Hall", 2),
    47: _d("Hoover;Dyson;Carpet sweeper;Dustbuster;Hand brush;Dustpan;Brush;Cloth;Robot vacuum;Handheld vacuum;Steam mop;Besom;Lint roller;Sponge;Floor brush;Carpet cleaner;Sweeper;Microfibre cloth", 2),
    50: _d("Star anise;Mace;Cardamom;Ground cloves;Pudding spice;Gingerbread spice;Ground cinnamon;Ground ginger;Cassia;Orange peel;Pumpkin spice;Caraway;Aniseed;Vanilla", 2),
    56: _d("Caprese salad;Nicoise salad;Cobb salad;Russian salad;Tabbouleh;Coronation chicken salad;Fattoush;Couscous salad;Rice salad;Egg salad;Chicken salad;Three bean salad;Beetroot salad;Green salad;Side salad;Garden salad;Panzanella;Cucumber salad;Tuna salad;Tomato salad;Fruit salad;Prawn salad;Ploughman's salad;Rocket salad", 3),
    66: _d("Hair curler;Epilator;Hair crimper;Trimmer;Nose trimmer;Electric toothbrush;Hot brush;Heated rollers;Hair styler;Lady shaver;Hair tongs;Multistyler;Hair wand;Hair waver;IPL hair remover;Facial cleansing brush;Electric razor;Hair straightener", 2),
    72: _d("Bog myrtle;Meadowsweet;Yarrow;Sundew;Bearberry;Wood sorrel;Eyebright;Devil's-bit scabious;Heartsease;St John's wort;Marsh marigold;Bog asphodel;Butterwort;Lady's bedstraw;Roseroot;Cowberry;Mountain pansy;Wild thyme;Coltsfoot;Self-heal;Cranberry;Valerian", 2),
    79: _d("Tote bag;Satchel;Shoulder bag;Messenger bag;Weekend bag;Gladstone bag;Doctor's bag;Evening bag;Bowling bag;Bucket bag;Hobo bag;Shopper;Bag for life;Wash bag;Sports bag;Gym bag;Overnight bag;Lunch bag;Portfolio;Document case;Weekender;Suitcase;Attache case;Laptop bag", 3),
    87: [("Julie Fowlis", [], 2), ("Capercaillie", [], 2), ("Karen Matheson", [], 2), ("Runrig", [], 3), ("Manran", ["Mànran"], 2), ("Daimh", [], 1), ("Gruff Rhys", [], 3), ("Super Furry Animals", [], 3), ("Meic Stevens", [], 2), ("Yws Gwynedd", [], 2), ("Sŵnami", ["Swnami"], 1), ("Bryn Fôn", ["Bryn Fon"], 2), ("Edward H Dafis", [], 1), ("Y Cyrff", [], 1), ("Datblygu", [], 1), ("Gwilym Bowen Rhys", [], 1), ("Elin Fflur", [], 2), ("Geraint Lovgreen", [], 1), ("Cerys Matthews", [], 3), ("Catatonia", [], 3), ("Gorky's Zygotic Mynci", [], 2), ("Clannad", [], 4), ("Altan", [], 3), ("Enya", [], 4), ("Moya Brennan", [], 3), ("Kneecap", [], 4), ("Seo Linn", [], 1), ("Mairéad Ní Mhaonaigh", ["Mairead Ni Mhaonaigh"], 2), ("Seán Ó Sé", ["Sean O Se"], 2), ("Dougie MacLean", [], 2), ("Skipinnish", [], 2), ("Calan", [], 1), ("Plethyn", [], 1), ("Brigyn", [], 1)],
    99: _d("Nap;Napoleon;Pinochle;Skat;Belote;Oh Hell;Solo Whist;Contract Bridge;Piquet;Tarot;Tarock;Knockout Whist;Pitch;Bid Whist;Ninety-Nine;Wizard;Auction Bridge;Rubber Bridge;Ombre;Jass;Sheepshead;Spoil Five", 2),
    100: _d("Jigsaw puzzle;Wooden train set;Dolls' house;Noah's Ark;Marionette;Jack-in-the-box;Pull-along toy;Hoop and stick;Cup and ball;Abacus;Wooden puzzle;Yo-yo;Wooden sword;Wooden horse;Wooden fort;Wooden train;Wooden doll;Wooden blocks;Whirligig;Wooden car;Wooden boat", 2),
    116: _d("Bristol;Leicester;Cardiff;Lerwick;Derry;Dublin;Hastings;Lewes;Notting Hill;Belfast;Edinburgh;Glasgow;Aberdeen;Kilkenny;Galway;Cork;Birmingham;Nottingham", 2),
    117: _d("Early May bank holiday;May Day;Spring bank holiday;Late May bank holiday;Summer bank holiday;August bank holiday;St Stephen's Day;June bank holiday;Whit Monday;Easter Sunday;October bank holiday;First Monday in August", 3),
    118: _d("Hogmanay;Big Ben chimes;Resolutions;New Year's resolutions;Countdown;Jools Holland Hootenanny;Sparklers;Black bun;Lucky coal;Street party;Torchlight procession;Loony Dook;London Eye fireworks;Steak pie;Dipping in the sea;Whisky;Shortbread;Big Ben;Midnight bells;Handshakes at midnight", 3),
    122: _d("Emirates Stadium;Etihad Stadium;Amex Stadium;American Express Stadium;John Smith's Stadium;DW Stadium;Madejski Stadium;KC Stadium;Kassam Stadium;Reebok Stadium;Britannia Stadium;Keepmoat Stadium;Vitality Stadium;Utilita Energy Stadium;MKM Stadium;Toughsheet Community Stadium;Galpharm Stadium;Hive Stadium;Cherry Red Records Stadium;SMH Group Stadium", 2),
    125: _d("Luge;Skeleton;Short track speed skating;Synchronised skating;Bandy;Broomball;Pair skating;Ice sailing;Ice yachting;Ringette;Ice stock sport;Ice speedway;Ice racing", 2),
    126: _d("Telemark;Ski cross;Moguls;Slalom;Giant slalom;Downhill;Super-G;Ski flying;Aerials;Slopestyle;Ski mountaineering;Ski orienteering;Skijoring;Alpine combined;Ski touring;Para alpine skiing", 2),
    130: _d("Bearded Collie;Rough Collie;Smooth Collie;Welsh Sheepdog;Australian Shepherd;Belgian Shepherd;Kelpie;Briard;Bouvier des Flandres;Australian Cattle Dog;Cardigan Welsh Corgi;Pembroke Welsh Corgi;Beauceron;Puli;Lancashire Heeler;Welsh Corgi;Malinois;Groenendael;Tervuren;Corgi;Bergamasco;Kuvasz", 2),
    134: _d("Bluebottle;Fruit fly;Hornet;Hoverfly;Gnat;Midge;Horsefly;Cranefly;Mayfly;Daddy-long-legs;Dragonfly;Cockroach;Butterfly;Greenfly;Lacewing;Ant;Flea;Cricket;Fly;Honeybee;Blowfly;Cluster fly;Sawfly;Ladybird", 3),
    135: _d("Zebra spider;Wolf spider;Cross spider;Orb-web spider;Daddy-long-legs spider;False widow;Raft spider;Jumping spider;Lace-weaver;Tube web spider;Woodlouse spider;Wasp spider;Cardinal spider;Walnut orb weaver;Four-spot orb weaver;Common house spider;Funnel web spider;Crab spider;Tarantula;Black widow;Redback spider;Huntsman spider", 2),
    137: _d("Larch;Hornbeam;Elm;Lime;Hazel;Cherry;Wych elm;Rowan;Poplar;Willow;Alder;Whitebeam;Walnut;Horse chestnut;Sweet chestnut;Oak;Maple;Ginkgo;Wild cherry;Norway maple", 3),
    140: _d("Hedgehog mushroom;Hen of the woods;Chicken of the woods;Beefsteak fungus;Oyster mushroom;Girolle;Blewit;Wood blewit;Giant puffball;Shaggy ink cap;Trumpet chanterelle;Blushing wood mushroom;Amethyst deceiver;St George's mushroom;Truffle;Jelly ear;Velvet shank;Cauliflower fungus;Bay bolete;Honey fungus;Field mushroom;Horse mushroom", 2),
    143: _d("Rye;Millet;Buckwheat;Quinoa;Sorghum;Emmer;Einkorn;Teff;Amaranth;Triticale;Kamut;Durum wheat;Wild rice;Corn;Barley;Oats", 3),
    147: _d("Palladium;Rhodium;Zinc;Aluminium;Titanium;Iron;Lead;Iridium;Osmium", 2),
    173: _d("Tour Series;Tour of Ireland;Rutland-Melton CiCLE Classic;Tour of Wessex;Tour de France Grand Depart;Tour of the Mournes;Ras Mumhan;Nissan Classic;Tour of Scotland;Tour of Wales;Premier Calendar;Lincoln Grand Prix;Tour of the Reservoir;Tour of Cambridgeshire;Ras na mBan;Tour of Lancashire;Tour of Anglesey", 2),
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
