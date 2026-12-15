# JIE: pregled 14. 12. 2026 - VAN: -grad (jezik), bilete, lanac namjestaja (2 odgovora), dupli (otoci/feribot, pernica, redatelji), djecje pjesme, izreke; dopuna iz BG/GR/AL/MD; Cipru ostaje samo u pitanju o zemljama izvan regije.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni


def d(s, b=3):
    """'Naziv~alias1,alias2~b ; ...' -> [(naziv,[alias],b)]"""
    out = []
    for e in s.split(';'):
        e = e.strip()
        if not e:
            continue
        p = e.split('~')
        al = [a.strip() for a in p[1].split(',') if a.strip()] if len(p) > 1 else []
        if len(p) > 2:
            bb = int(p[2])
        elif len(p) == 2 and p[1].strip().isdigit():
            al, bb = [], int(p[1])
        else:
            bb = b
        out.append((p[0].strip(), al, bb))
    return out


VAN = [1, 9, 12, 47, 98, 105, 168, 178]
FRAGE = {}
GRENZEN = {}
IZBACI = {
    7: ['</br>'],
    68: ['Apendice'],  # dupli unos; vraca se jednom u DOPUNA
}
DOPUNA = {
    0: d('Sofia~София,Σόφια~4;Shkodër~Shkodra,Скадар~3;Elbasan~3;Bacău~3;Satu Mare~3;Pleven~Плевен~3;Stara Zagora~Стара Загора~3'),
    2: d('Băile Homorod~3;Sângeorz-Băi~3;Băile 1 Mai~2;Dolna Banya~Долна баня~3;Gorna Banya~Горна баня~3;Loutra Pozar~Λουτρά Πόζαρ~3;Loutra Aridaias~Λουτρά Αριδαίας~2;Loutra Ypatis~Λουτρά Υπάτης~3;Loutra Kyllinis~Λουτρά Κυλλήνης~3'),
    3: d('Miniș~3;Jidvei~3;Segarcea~3;Sâmburești~2;Nicorești~2;Sarica-Niculițel~2;Dealurile Zarandului~2;Sakar~Сакар~3;Sliven~Сливен~3;Sungurlare~Сунгурларе~2;Peloponez~Πελοπόννησος~3;Patras~Πάτρα~3;Limnos~Λήμνος~2;Attica~Αττική~3;Amyntaio~Αμύνταιο~3;Archanes~2;Peza~Πεζά~2;Paros~Πάρος~2;Kallmet~3;Lushnja~3'),
    4: d('Ithaca~Itaca,Ιθάκη~3;Simi~Σύμη~3;Alonissos~3;Skopelos~3;Andros~3;Tinos~3;Ios~3;Syros~3;Sifnos~3;Folegandros~2;Amorgos~3;Chios~Χίος~3;Limnos~Lemnos,Λήμνος~3;Samotracia~Samothraki,Σαμοθράκη~3;Kythira~Κύθηρα~3;Paxos~3;Karpathos~3;Leros~3;Patmos~Πάτμος~4;Kalymnos~3;Ikaria~3;Spetses~3;Poros~3;Salamina~3;Eubeea~Evia,Εύβοια~3;Sfântul Ivan~Sveti Ivan,Свети Иван~2'),
    5: d('Zimnicea~3;Corabia~3;Cernavodă~Cernavoda~3;Isaccea~2;Măcin~2;Moldova Nouă~3;Oryahovo~Оряхово~3;Tutrakan~Тутракан~3;Kozloduy~Козлодуй~3;Belene~Белене~3;Giurgiulești~3;Sulina~3;Baziaș~2'),
    6: d('Eforie Nord~3;Amara~3;Sângeorz-Băi~3;Sandanski~Сандански~3;Narechen~Наречен~3;Pavel Banya~Павел баня~3;Kamena Vourla~Καμένα Βούρλα~3;Methana~Μέθανα~3;Loutra Pozar~Λουτρά Πόζαρ~3'),
    7: d('Mamaia~4;Ovidiu~3;Lacu Roșu~3;Bicaz~3;Murighiol~2;Dospat~Доспат~2;Batak~Батак~3;Shkodër~Shkodra~3;Psarades~Ψαράδες~2'),
    8: d('Kimolos~Κίμωλος~3;Thirasia~Θηρασιά~3;Gyali~Γυαλί~2;Polyaigos~2;Aegina~Egina,Αίγινα~3'),
    10: d('Kakavia~Κακαβιά~3;Kapshtica~3;Evzonoi~Ευζωνοι~3;Promachonas~Προμαχώνας~3;Leușeni~3;Giurgiulești~3;Kapitan Andreevo~Капитан Андреево~3;Albița~3;Siret~3;Stamora Moravița~2;Lesovo~Лесово~3'),
    11: d('Băneasa~3;Craiova~3;Bacău~3;Târgu Mureș~3;Baia Mare~2;Satu Mare~3;Kefalonia~Κεφαλονιά~3;Skiathos~Σκιάθος~3;Kalamata~Καλαμάτα~3;Aktion~Preveza,Πρέβεζα~2;Alexandroupoli~Αλεξανδρούπολη~3;Samos~Σάμος~3;Naxos~Νάξος~3;Chios~Χίος~3;Limnos~Λήμνος~2;Karpathos~Κάρπαθος~2;Kukës~2'),
    14: d('Podul Giurgiu–Ruse~Podul Dunării Giurgiu-Ruse~3;Podul Cernavodă~Podul Regele Carol I~3;Podul Giurgeni–Vadu Oii~2'),
    15: d('Lacul Sfânta Ana~3;Lacul Mogoșoaia~2;Lacul Izvorul Muntelui~3;Lacul Iskar~Язовир Искър~3;Lacul Pancharevo~Панчарево~3;Lacul Dospat~Доспат~2;Lacul Kerkini~Κερκίνη~3;Lacul Pamvotida~Παμβώτιδα~3;Lacul Volvi~Βόλβη~2;Lacul Doirani~2;Lacul Vegoritida~Βεγορίτιδα~2;Lacul Kastoria~Καστοριά~3'),
    16: d('Lacul Capra~3;Lacul Gâlcescu~2;Lacul Zănoaga~2;Cele Șapte Lacuri din Rila~Седемте рилски езера~4;Lacul Popovo~Попово езеро~2;Lacul Okoto~Окото~2;Lacul Banderitsa~2;Drakolimni Tymfis~Δρακολίμνη Τύμφης~3;Drakolimni Smolikas~2'),
    18: d('Munții Strandzha~Странджа~3;Munții Osogovo~Осоговска планина~3;Munții Sredna Gora~Средна гора~3;Munții Belasitsa~Беласица~2;Munții Slavyanka~2;Munții Pelion~Πήλιο~3;Munții Ossa~Όσσα~2;Munții Vermio~Βέρμιο~3;Munții Tymfi~Τύμφη~2;Munții Smolikas~Σμόλικας~2;Munții Oiti~Οίτη~2;Munții Giona~Γκιώνα~2;Munții Menalo~Μαίναλο~2;Alpii Albanezi~Bjeshkët e Nemuna,Prokletije~4;Munții Shebenik~2;Munții Mali i Thatë~2;Munții Piatra Craiului~3;Munții Ceahlău~4;Munții Parâng~3;Munții Țarcu~2;Munții Semenic~2;Munții Vâlcan~2;Munții Bihor~3;Munții Maramureș~3;Munții Mehedinți~2'),
    19: d('Gorun~3;Tisă~2;Platan~Platanus~3;Chiparos~Κυπαρίσσι~3;Pin de Alep~Pin halepensis~3;Stejar pufos~2'),
    20: d('Șamoi~Capră neagră,Дива коза~3;Vulpe~3;Cerb lopătar~3;Cocoș de munte~3;Marmotă~2;Jder~3;Dihor~2;Pelican creț~3;Kri-kri~Agrimi,Κρι-κρι~3'),
    22: d('Elveția~3;Cehia~3;Polonia~3;SUA~Statele Unite~4;Portugalia~3;Slovenia~3;Malta~3;Marea Britanie~4;Maroc~3;Bosnia și Herțegovina~3;Olanda~3;Belgia~2;Dubai~2'),
    24: d('Șașlîc~Shashlik,Шашлик~4;Kavarma~Кавърма~3;Gyuvech~Güveç,Гювеч~3;Ciorbă de pește~3;Pește la grătar~3;Tochitură~2;Cartofi la jar~3;Mixed grill~Meshana skara~3;Kontosouvli~Κοντοσούβλι~3;Paidakia~Παϊδάκια~3;Kokoretsi~2'),
    25: d('Făgăraș~3;Deva~3;Alba Carolina~3;Cetatea Oradea~3;Bonțida~2;Tighina~Bender~3;Methoni~Μεθώνη~3;Koroni~Κορώνη~2;Heptapyrgion~Επταπύργιο~3;Cetatea Rodos~Palatul Marelui Maestru~4;Petrela~3;Shumen~Шуменска крепост~3;Cherven~Червен~3;Asenova~Асенова крепост~3'),
    40: d('Bashkia~Bashkia Tiranë~3;Δήμος~Dimos~3;Община~Obshtina~3;НАП~Национална агенция за приходите~3;ΔΟΥ~Δημόσια Οικονομική Υπηρεσία~4;Casa de Asigurări de Sănătate~CAS~3;Direcția Regim Permise și Înmatriculări~3;Notar~3;Служба по вписванията~2;Zyra e Taksave~2'),
    50: d('coriandru~3;ienibahar~3;turmeric~3;curry~3;chubrița~cimbrișor,чубрица~3;fenicul~3;paprică afumată~3'),
    52: d('Lagana~λαγάνα~3;Pitka~Питка~3;Mekitsa~Мекица~3;Petulla~3;Paximadi~παξιμάδι~3;Baghetă~3;Turtă~2'),
    53: d('Salam de Sibiu~4;Cârnați de Pleșcoi~3;Mortadella~3;Slănină~3;Bacon~3;Pastarma~пастърма,παστουρμάς~3;Kavarma~2'),
    54: d('Gogonele~3;Gogoșari murați~3;Turshi~Торши,τουρσί~3;Lyutenitsa~Лютеница~3;Dovlecei murați~2;Măsline Kalamata~3;Anghinare în ulei~2;Roșii uscate în ulei~3;Ciuperci murate~3;Usturoi murat~2'),
    55: d('Musaca de cartofi~Musaka,мусака~4;Patatnik~Пататник~3;Cartofi țărănești~3;Tocană de cartofi~3;Cartofi cu smântână~3;Cartofi natur~3;Patates yiahni~3;Cartofi copți~3'),
    56: d('Pinova~3;Elstar~3;Boskoop~3;Topaz~3;Cox Orange~2;Florina~3;Prima~3;Roșu de Cluj~2;Melba~2;Champion~2'),
    57: d('Tarator~Таратор~4;Salată de ardei copți~Печени чушки~3;Salată orientală~3;Salată de sfeclă~3;Salată de fasole~3;Lahanosalata~λαχανοσαλάτα~3;Marulosalata~μαρουλοσαλάτα~3;Salată de cartofi~3;Salată Caesar~3;Salată de crudități~3'),
    58: d('Cafea la ibric~3;Flat white~3;Cortado~3;Mocha~3;Doppio~3;Cafea cu gheață~3;Cafea filtru~3;Nes~Nescafé~3;Cafea elenă~Ελληνικός καφές~4;Cafea la nisip~3'),
    59: d('Pirinsko~Пиринско~4;Astika~Астика~3;Burgasko~Бургаско~3;Ariana~Ариана~3;Kaliakra~Калиакра~3;Ciuc~3;Noroc~3;Golden Brau~3;Stella Artois~3;Tuborg~3;Carlsberg~4;Amstel~3;Efes~3;Septem~3;Nissos~3;Birra Korça~Korça~3;Efes Vitanta~2;Stejar~2'),
    60: d('Galaktoboureko~Γαλακτομπούρεκο~3;Loukoumades~Λουκουμάδες~3;Revani~Ravani,Ραβανί~3;Mekitsa~Мекица~3;Tikvenik~Тиквеник~3;Ballokume~3;Sultjash~3;Cornulețe~3;Poale în brâu~3;Amandine~3;Alivenci~3;Savarină~3;Eclere~3;Karidopita~3;Koulourakia~3;Garash~Гараш~2'),
    61: d("Alpen Gold~3;Merci~3;Mon Chéri~3;M&M's~3;Galaxy~3;Cadbury~3;Heidi~3;Africana~3;Rom~3;Poiana~2"),
    63: d('Seat Leon~3;Suzuki Swift~3;Mitsubishi Colt~3;Hyundai Pony~2;Ford Bronco~3;Fiat Topolino~3;Plymouth Barracuda~3;Volkswagen Beetle~Käfer~4;Volkswagen Rabbit~2;Pontiac Firebird~2'),
    64: d('Vredestein~3;Nexen~3;Maxxis~3;Gislaved~3;Uniroyal~3;General Tire~3;Petlas~3;Lassa~3;Riken~3;Taurus~3;Dayton~2;Marangoni~2;Mabor~2;Hercules~2'),
    68: d('Apendice~Apendix~3'),
    73: d('Cimbrișor~3;Valeriană~3;Sânziene~3;Podbal~3;Obligeană~3;Coada-calului~3;Talpa-gâștei~3;Rodiola~2'),
    82: d('Rodica Ojog-Brașoveanu~3;Andrei Guliashki~Андрей Гуляшки~3;Yiannis Maris~Γιάννης Μαρής~3;Ismail Kadare~4'),
    83: d('Peppa Pig~4;Albă ca Zăpada~4;Cenușăreasa~4;Scufița Roșie~4;Mowgli~3;Peter Pan~4;Mașa și Ursul~Masha~4;Donald Duck~4;Asterix~3;Tintin~3;Bambi~4;Scooby-Doo~4'),
    84: d('Elin Pelin~Елин Пелин~3;Valeri Petrov~Валери Петров~3;Angel Karaliychev~Ангел Каралийчев~3;Eugene Trivizas~Ευγένιος Τριβιζάς~3;Alki Zei~Άλκη Ζέη~3;Spiridon Vangheli~3;Emil Gârleanu~3;Ana Blandiana~3;Cezar Petrescu~3;Dimiter Inkiow~Димитър Инкьов~2'),
    85: d("Cine știe câștigă?~3;Românii au talent~3;Chefi la cuțite~3;Survivor~3;Vocea României~3;MasterChef~3;X Factor~3;Big Brother~3;Slavi's Show~Шоуто на Слави~3;Gospodarite na efira~Господарите на ефира~3"),
    87: d('Toate pânzele sus~2;Aniela~3;Cu un pas înainte~2;Na vseki kilometar~На всеки километър~3;Stolichani v poveche~Столичани в повече~3;Oi Aparadektoi~Οι Απαράδεκτοι~3;Konstantinou kai Elenis~Κωνσταντίνου και Ελένης~3;Lola~Λόλα~2;Burlacul~2'),
    88: d('fluier~3;trișcă~3;bucium~3;tilincă~2;drâmbă~3;ocarină~3;daouli~νταούλι~3;laouto~λαούτο~3;baglamas~μπαγλαμάς~3;toumberleki~2;floghera~φλογέρα~3;dvoyanka~двойанка~2;tambura~тамбура~3;zurle~3;fyell~3'),
    89: d('baglamas~μπαγλαμάς~3;tzouras~τζουράς~3;laouto~λαούτο~3;tambură~тамбура~3;balalaică~3;banjo~3;ukulele~3;citeră~3;sitar~2'),
    90: d('rap~3;grunge~3;doo-wop~3;bebop~3;motown~3;dixieland~3;americana~2;southern rock~3;emo~3'),
    91: d('Dub~3;Eurodisco~3;Italo disco~3;Power pop~3;Post-punk~3;Industrial~3'),
    92: d('Spirit of Burgas~3;Kavarna Rock Fest~3;Release Athens~3;Kala Festival~3;Artmania Festival~3;Jazz in the Park~3;Afterhills~3;Sunwaves~3;Hills of Rock~2'),
    93: d('Sala Polivalentă București~3;BT Arena~Sala Polivalentă Cluj~3;Cluj Arena~3;Romexpo~3;Stadionul Național Vasil Levski~3;Sala Universiada~2;Bulgaria Zala~Зала България~3;Stadionul Karaiskakis~3;Stadionul Pace și Prietenie~SEF~3;Terra Vibe Park~2;Teatrul de pe Lycabettus~Λυκαβηττός~3;Arena Chișinău~2'),
    94: d('Dobri Hristov~Добри Христов~3;Lyubomir Pipkov~Любомир Пипков~3;Marin Goleminov~Марин Големинов~2;Veselin Stoyanov~2;Manolis Kalomiris~Μανώλης Καλομοίρης~3;Manos Hadjidakis~Μάνος Χατζιδάκις~4;Nikolaos Mantzaros~Νικόλαος Μάντζαρος~2;Sabin Drăgoi~3;Tiberiu Brediceanu~2;Constantin Silvestri~2;Anatol Vieru~2;Ștefan Niculescu~2;Eugen Doga~3;Prenkë Jakova~3;Çesk Zadeja~2;Tish Daija~2'),
    95: d('Beyoncé~4;Sia~3;Seal~3;Dido~3;Usher~3;Akon~3;Nelly~3;Vangelis~Βαγγέλης~4;Yanni~Γιάννης~3;Anastacia~3;Slash~3;Kesha~3;Lizzo~3;Pitbull~3;Rosalía~3;Zayn~3'),
    96: d('Limba bulgară~3;Limba greacă~3;Limba albaneză~3;Limba franceză~3;Limba germană~3;Filozofie~3;Sociologie~2;Psihologie~2;Literatură~3;Arte plastice~3;Educație civică~3;Educație tehnologică~2;Algebră~3;Geometrie~3;Științe ale naturii~3;Logică~2'),
    97: d('Penar~3;Acuarele~3;Pensulă~3;Creioane colorate~4;Plastilină~3;Agendă~3;Hârtie~3;Cretă~3;Echer~3'),
    99: d('Santase~Сантасе~4;Tarot~3;Hearts~3;Spades~3;Euchre~2;Tressette~2;Tarok~2;Piquet~2;Prefa~Преферанс~3'),
    100: d('Trenuleț de lemn~3;Puzzle de lemn~3;Tobă de lemn~3;Zornăitoare de lemn~3;Mașinuță de lemn~3;Bile de lemn~3'),
    101: d('Minge~4;Bicicletă~4;Frisbee~3;Săniuță~4;Role~3;Pistol cu apă~3'),
    102: d('Zacuscă~3;Lyutenitsa~Лютеница~3;Sirene~Сирене~3;Feta~Φέτα~3;Brânză proaspătă~3;Pateu~3;Margarină~3;Unt de arahide~3;Cremă de brânză~3;Parizer~3'),
    103: d('Mijlocașul~2;Nu te supăra frate~3;Șah~3'),
    104: d('Alpen Gold~3;Eugenia~3;Africana~3;Sugus~3;Kinder Pingui~3;Raffaello~3'),
    106: d('X~Twitter~4;Reddit~3;LinkedIn~3;Twitch~3;Threads~3;Dailymotion~2;Imgur~2;Likee~2;BeReal~2'),
    108: d('Luigi~3;Bowser~3;Yoshi~3;Samus Aran~3;Cloud Strife~3;Ezio Auditore~3;Nathan Drake~3;Ellie~3;Arthur Morgan~3;Spyro~3;Rayman~3;Sackboy~2'),
    109: d("Dig Dug~3;Pole Position~3;Q*bert~3;Zaxxon~3;Defender~3;Joust~3;Dragon's Lair~3;Paperboy~3;Bubble Bobble~3;Arkanoid~3;Gauntlet~3;Double Dragon~3;Out Run~3;Rampage~3;Kung-Fu Master~3;Boulder Dash~3;Manic Miner~3;Jet Set Willy~3;R-Type~3;Gradius~3;Mega Man~3;Duck Hunt~3;Excitebike~3;Punch-Out!!~3"),
    110: d('.ru~3;.es~3;.nl~3;.pl~3;.cz~3;.ch~3;.at~3;.tr~3;.us~3;.ca~3;.au~3;.jp~3;.cn~3;.in~3;.br~3;.mil~3;.xyz~3;.dev~3;.shop~3;.online~3'),
    111: d('Gigabyte~3;LG~3;Vaio~3;Alienware~3;Honor~3;Allview~2;Serioux~2;Prestigio~2;Chuwi~2'),
    112: d('Paramount+~3;Mubi~3;Twitch~3;Vivacom TV~2;A1 Xplore TV~2;Orange TV GO~2'),
    113: d('Ceas inteligent~3;Frigider inteligent~3;Cuptor inteligent~3;Încuietoare inteligentă~3;Sistem de alarmă~3;Jaluzele inteligente~3;Cântar inteligent~3;Cameră pentru copii~3;Router~3'),
    114: d('Kozunak~Козунак~4;Christopsomo~Χριστόψωμο~3;Magiritsa~Μαγειρίτσα~4;Piftie~Răcituri~4;Tobă~3;Salată de boeuf~4;Friptură de miel~3;Plăcinte~3;Ouă roșii~4;Lazarakia~2'),
    115: d('Moș Nicolae~3;Ieslea~3;Steaua de Crăciun~3;Calendarul de advent~3;Colindători~3;Karakondzhol~Каракончол~2'),
    116: d('Naoussa~Νάουσα~4;Skyros~Σκύρος~3;Razlog~Разлог~3;Galaxidi~Γαλαξίδι~3;Corfu~Κέρκυρα~3;Sighetu Marmației~3;Comănești~2'),
    117: d('Adormirea Maicii Domnului~3;Rusaliile~Αγίου Πνεύματος~3;Ziua Femeii~8 Martie~3'),
    118: d('Spargerea rodiei~3;Colindat~3;Capra~3;Urătura~3;Banitsa cu noroc~3'),
    119: d('Răscumpărarea miresei~3;Cununia religioasă~3;Cununia civilă~3;Hora miresei~3;Dansul cu bani~3;Colacul~3;Nașii~3;Lipirea banilor pe mireasă~3'),
    120: d('Gutui~3;Prune~3;Pere~3;Magiun~3;Lyutenitsa~Лютеница~3;Tikvenik~Тиквеник~3;Dovleac copt~3;Ardei copți~3;Turshi~3'),
    121: d('Rapid București~3;Politehnica Timișoara~3;Oțelul Galați~3;Ceahlăul Piatra Neamț~3;CSM Reșița~2;Panionios~3;Iraklis~3;Doxa Drama~3;Panachaiki~3;Spartak Pleven~3;Minyor Pernik~3;Botev Vratsa~3;Tomori Berat~3;Luftëtari~3;Apolonia~3'),
    122: d('OPAP Arena~3;Vivacom Arena~Georgi Asparuhov,Виваком Арена~3;Huvepharma Arena~3'),
    123: d('Dorinel Munteanu~3;Constantin Gâlcă~3;Tibor Selymes~3;Viorel Moldovan~3;Trifon Ivanov~Трифон Иванов~3;Iliyan Kiryakov~Илиан Киряков~3;Zlatko Yankov~Златко Янков~3;Daniel Borimirov~3;Dimitris Salpingidis~3;Giorgos Samaras~3;Kostas Mitroglou~Κώστας Μήτρογλου~3'),
    124: d('Volei pe plajă~3;Baschet 3x3~3;Rugby în 7~3'),
    125: d('Dans pe gheață~3;Patinaj în perechi~3;Bandy~2'),
    126: d('Slalom~3;Slalom uriaș~3;Coborâre~3;Super-G~3;Ski cross~3'),
    128: d('Beach tennis~3;Racquetball~3;Pickleball~3;Croquet~3;Biliard~3;Snooker~3;Hurling~2'),
    129: d('Vulpe~3;Cucuvea~3;Huhurez~3;Caprimulg~2;Pârș~3;Șacal auriu~3;Câine enot~2'),
    130: d('Ciobănesc Mioritic~3;Ciobănesc Carpatin~3;Komondor~3;Puli~3;Pastor belgian~3;Pastor australian~3;Pastor Maremma~3;Sarplaninac~3;Pastor de Anatolia~3;Pastor Briard~2;Shetland Sheepdog~3'),
    131: d('Cinteză~3;Scatiu~3;Botgros~3;Pițigoi albastru~3;Huhurez~3;Cucuvea~3'),
    132: d('Erete~3;Șoim călător~3;Gaie~3;Acvilă țipătoare~3;Vultur codalb~3;Gaie neagră~3'),
    134: d('Fluture de noapte~3;Muscă de carne~3;Streche~3;Musculiță~3'),
    135: d('Tarantulă~3;Păianjen-crab~3;Păianjen de pivniță~3;Păianjen pescar~3;Păianjen de grădină~3;Argiope~Păianjen zebră~2'),
    136: d('Cocoș~4;Vițel~4;Miel~4;Purcel~4;Iapă~3;Pui~3;Păun~3;Bibilică~3;Ied~3;Armăsar~3'),
    137: d('Salcâm~3;Ginkgo~3;Cireș~3;Păr~3'),
    138: d('Albăstrea~3;Sulfină~3;Gura-leului~3;Salvie de câmp~3;Nu-mă-uita~3'),
    139: d('Mac de Pirin~Пиринско маково~2;Primulă~3;Anemonă de munte~3;Sângele voinicului~2;Mac de munte~3'),
    140: d('Râșcov~3;Hrib de pin~3;Champignon sălbatic~3'),
    143: d('Spelta~3;Sorg~3;Quinoa~3;Triticale~2;Amarant~2'),
    144: d('Coriandru~3;Chubrița~чубрица~3;Maghiran~3;Isop~2;Cimbrișor~3;Rucola~3;Ceapă verde~3'),
    145: d('Alune de pădure~3;Pecan~3;Macadamia~3;Nucă braziliană~3;Pinoli~3;Castană comestibilă~3'),
    147: d('Aluminiu~3;Staniu~3;Iridiu~2'),
    148: d('Gemini~3;Skylab~3;Columbia~3;Discovery~3;Atlantis~3;Endeavour~3;Challenger~4;Curiosity~3;Perseverance~3;Voyager 2~3;Cassini~3;Telescopul James Webb~4;Rosetta~3;Explorer 1~3;Luna 2~3;Venera~3'),
    149: d('Boarul~3;Delfinul~3;Capricornul~3;Vărsătorul~3;Berbecul~3;Racul~3;Fecioara~3;Balanța~3;Peștii~3;Cefeu~3;Câinele Mare~3;Câinele Mic~3;Corbul~2;Ofiuchus~3;Coroana Boreală~3'),
    150: d('Curie~3;Röntgen~3;Maxwell~3;Oersted~2;Dalton~3;Rankine~2;Torr~3;Poise~2;Stokes~2'),
    151: d('Palmă~3;Pogon~3;Falce~3;Pic~Πήχης~3;Dunam~3;Desetină~3;Prăjină~3;Merță~2;Palmac~2;Cântar~2'),
    152: d('Stiloul cu rezervor de cerneală~Petrache Poenaru~3;Efectul Coandă~3;Pancreina~Nicolae Paulescu~3'),
    154: d('Petre Roman~3;Emil Constantinescu~3;Nicolae Văcăroiu~2;Victor Ponta~3;Dacian Cioloș~3;Viorica Dăncilă~3;Ludovic Orban~3;Nicolae Ciucă~3;Marcel Ciolacu~3;Adrian Năstase~3;Călin Popescu-Tăriceanu~3;Theodor Stolojan~3;Petru Groza~3;Gheorghe Gheorghiu-Dej~3;Petru Lucinschi~3;Mihai Ghimpu~2;Vlad Filat~3;Pavel Filip~3;Ion Chicu~2;Natalia Gavrilița~3;Zinaida Greceanîi~3;Petar Stoyanov~Петър Стоянов~3;Georgi Parvanov~Георги Първанов~3;Rosen Plevneliev~Росен Плевнелиев~3;Rumen Radev~Румен Радев~4;Ivan Kostov~Иван Костов~3;Sergey Stanishev~Сергей Станишев~3;Stefan Stambolov~Стефан Стамболов~3;Vasil Kolarov~2;Valko Chervenkov~Вълко Червенков~3;Kostas Simitis~Κώστας Σημίτης~4;Georgios Papandreou~Γιώργος Παπανδρέου~4;Antonis Samaras~Αντώνης Σαμαράς~4;Fatos Nano~3;Ilir Meta~3;Bamir Topi~2;Alfred Moisiu~2;Bujar Nishani~2;Mehmet Shehu~3;Rexhep Meidani~2'),
    156: d('Dragoș Vodă~3;Bogdan I~3;Basarab I~3;Vlad Dracul~3;Radu cel Mare~2;Neagoe Basarab~3;Alexandru Lăpușneanu~3;Ioan Vodă cel Cumplit~3;Constantin Mavrocordat~2;Petar I~Петър I~3;Kaloyan~Калоян~3;Ivan Asen I~2;Ivan Alexander~Иван Александър~3;Vasile al II-lea~3;Alexios I Komnenos~3;Heraclie~3'),
    157: d('Anna Komnene~3;Olimpiada~Olympias~3;Irina din Atena~3;Teodora~Theodora~4;Doamna Chiajna~3;Ana Ipătescu~3;Elena Rareș~Doamna Elena~3;Despina Doamna~2'),
    158: d('Burgas~Бургас~3;Patras~Patra,Πάτρα~4'),
    159: d('Arad~3;Deva~3;Teiuș~3;Simeria~3;Bacău~3;Pașcani~3;Roman~3;Sighișoara~3;Predeal~3;Mediaș~3;Fetești~3;Mangalia~3;Pleven~Плевен~3;Gorna Oryahovitsa~Горна Оряховица~3;Dimitrovgrad~Димитровград~3;Svilengrad~Свиленград~3;Karlovo~Карлово~3;Lamia~Λαμία~3;Livadeia~Λιβαδειά~3;Xanthi~Ξάνθη~3;Drama~Δράμα~3;Florina~Φλώρινα~3;Vlora~Vlorë~3'),
    160: d('Cluj-Napoca~3;Pitești~3;Ploiești~3;Târgu Mureș~3;Suceava~3;Atena~Athens,Αθήνα~4;Bălți~3;Burgas~Бургас~3;Pleven~Плевен~3;Gabrovo~Габрово~3;Stara Zagora~Стара Загора~3;Haskovo~Хасково~3;Tiraspol~3'),
    161: d('Vedea~3;Iskar~Искър~3;Osam~Осъм~3;Yantra~Янтра~3;Vit~Вит~3;Ogosta~Огоста~3;Rusenski Lom~Русенски Лом~3;Timok~Тимок~3;Cerna~3;Mostiștea~2;Desnățui~2;Caraș~2;Nera~2'),
    162: d('Canalul Sulina~3;Canalul Siret–Bărăgan~2;Canalul Potidea~Κανάλι Ποτίδαιας~3;Canalul lui Xerxes~3;Canalul Lefkada~2'),
    163: d('Tismana~3;Agapia~3;Văratec~3;Bistrița~3;Dealu~2;Snagov~2;Prislop~3;Nicula~3;Rohia~3;Rozhen~Роженски манастир~3;Zograf~Зограф~3;Etropole~2;Arkadi~Αρκάδι~3;Preveli~Πρέβελη~3;Nea Moni~Νέα Μονή~3;Patmos~Πάτμος~3;Varlaam~Βαρλαάμ~3;Vatopedi~Βατοπέδι~3;Hilandar~Χιλανδαρίου~3;Hozoviotissa~Χοζοβιώτισσα~3;Ardenica~3;Zvërnec~2;Mesopotam~2;Curchi~3;Hâncu~2;Țipova~3;Noul Neamț~3;Rudi~2'),
    164: d('Sarmi~Сарми~4;Lozovi sarmi~3;Lahanodolmades~λαχανοντολμάδες~3;Dolmadakia~ντολμαδάκια~3;Dollma~3;Sarma~3;Foi de viță umplute~3;Varză umplută~3'),
    165: d('Kolokithopita~κολοκυθόπιτα~3;Kreatopita~κρεατόπιτα~3;Plăcintă~Placinta~4;Vertuta~Vărzare~2;Pita~3'),
    166: d('Brașov~3;Sibiu~3;Timișoara~3;Plovdiv~Пловдив~3;Varna~Варна~3;Patras~3;Heraklion~3;Ioannina~3;Shkodër~3;Vlora~3;Gjirokastër~3;Berat~3;Burgas~3'),
    167: d('Maia Morgenstern~3;Florin Piersic~3;Ion Caramitru~3;Victor Rebengiuc~3;Corneliu Porumboiu~3;Anamaria Marinca~3;Michael Cacoyannis~3;Aliki Vougiouklaki~3;Kostas Voutsas~2;Stefan Danailov~3;Itzhak Fintzi~3;Nevena Kokanova~3;Kamen Kalev~2;Adina Pintilie~2;Călin Peter Netzer~3;Alexandros Avranas~2;Cătălin Mitulescu~2'),
    169: d('Raliul Sibiului~3;Raliul Bulgariei~3;Turul Greciei~3;Raliul Iașilor~2'),
    170: d('Sarplaninac~3;Ciobănesc bulgar~3;Ogar bulgar~2;Barac românesc~3'),
    172: d('Furet~3;Gerbil~3;Hamster sirian~3;Papagal Jako~3;Țestoasă de uscat~3;Țestoasă de apă~3;Tarantulă~3'),
    173: d('Spiru Haret~3;Traian Lalescu~3;Ion Barbu~Dan Barbilian~3;Gheorghe Vrănceanu~3;Simion Stoilow~3;Nicolae Teodorescu~2;Caius Iacob~2;Nikola Obreshkov~Никола Обрешков~3;Blagovest Sendov~Благовест Сендов~3;Lyubomir Chakalov~Любомир Чакалов~2'),
    174: d('Spiru Haret~3;Simion Stoilow~3;Gheorghe Vrănceanu~3;Lyubomir Chakalov~Любомир Чакалов~2;Ion Barbu~Dan Barbilian~3'),
    175: d('Ministerul Sănătății~3;Ministerul Transporturilor~3;Ministerul Culturii~3;Ministerul Energiei~3;Ministerul Dezvoltării~3;Ministerul Sportului~3;Ministerul Comunicațiilor~2;Министерство на здравеопазването~3;Υπουργείο Οικονομικών~3;Ministria e Brendshme~3'),
    176: d('AADE~Ανεξάρτητη Αρχή Δημοσίων Εσόδων~3;Autoritatea Vamală Română~3;Agenția Națională pentru Venituri~2;Direcția Generală a Taxelor~2'),
    177: d('linie de dialog~3;ghilimele duble~3;ghilimele simple~3;bară verticală~2;paranteze rotunde~3;paranteze unghiulare~2'),
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
