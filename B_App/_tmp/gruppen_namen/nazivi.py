# Nazivi 24 grupe + 144 podgrupe za skupine de-AT, de-CH, en-US, en-CA, en-AU, sr-RS, bs-BA (Claude, 11. 12. 2026).
# Osnova: de-DE (AT, CH), en-GB (US, CA, AU), hr-HR (RS, BA) iz baze (izvor/gruppen_namen.json) + prilagodba zemlji skupine
# i pravopisu (CH ß→ss, US pravopis, sr ekavica latinica, bs ijekavica). Grupa 01 prati lokalna pitanja skupine.
#   py -X utf8 nazivi.py   → final/gruppen_namen.json + ../../supabase/migrations/20261211110000_gruppen_namen_7_skupina.sql
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
izvor = json.loads((D / 'izvor' / 'gruppen_namen.json').read_text(encoding='utf-8'))
BAZA = {}
for r in izvor:
    BAZA.setdefault(r['zielgruppe'], {})[r['kod']] = r['name']
KODOVI = sorted(BAZA['de-DE'])
assert len(KODOVI) == 168 and all(sorted(BAZA[g]) == KODOVI for g in ('hr-HR', 'en-GB'))

# ---------------- de-AT ----------------
AT = {
    '01': 'Österreichische Städte & Regionen',
    '01.02': 'Städte & Bundesländer',
    '01.03': 'Landeshauptstädte & besondere Ortsnamen',
    '01.05': 'Wintersport- & Tourismusorte',
    '01.06': 'Stadtregionen & Ballungsräume',
    '02': 'Nachbarn & Europa',
    '02.01': 'Österreich: Städte & Bundesländer',
    '03.01': 'Autobahnen, Pässe & Strecken',
    '03.02': 'Bahn, ÖBB & Bahnhöfe',
    '03.03': 'Kfz-Kennzeichen',
    '04.01': 'Seen in Österreich',
    '04.03': 'Meer, Küsten & Inseln',
    '04.06': 'Flüsse in Mitteleuropa',
    '09.03': 'Österreichische & Deutsche Küche',
    '13.01': 'Tatort, Kommissare & Krimis',
    '13.03': 'Österreichische TV-Shows & Quiz',
    '14.01': 'Austropop & deutschsprachige Stars',
    '17.04': 'Gesetzliche Feiertage in Österreich',
    '18.01': 'Vereine der Bundesliga',
    '18.02': '2. Liga & internationale Vereine',
    '18.03': 'Fußballstadien',
    '18.05': 'Fußballlegenden',
    '23.01': 'Bundeskanzler, Bundespräsidenten & Staatsformen',
    '23.03': 'Ministerien, Ämter & Organisationen',
    '23.06': 'Österreichische Geschichte nach 1945',
    '24.01': 'Deutschsprachige & internationale Schriftsteller',
    '24.02': 'Österreichische Dialekte & Regionen',
}

# ---------------- de-CH (danach ß → ss) ----------------
CH = {
    '01': 'Schweizer Städte & Regionen',
    '01.02': 'Städte & Kantone',
    '01.03': 'Kantonshauptorte & besondere Ortsnamen',
    '01.05': 'Wintersportorte, Seen & Tourismusziele',
    '01.06': 'Agglomerationen & Stadtregionen',
    '02': 'Nachbarn & Europa',
    '02.02': 'Schweiz: Kantone & Wahrzeichen',
    '03.01': 'Autobahnen, Pässe & Strecken',
    '03.02': 'Bahn, SBB & Bahnhöfe',
    '03.03': 'Autonummern & Kennzeichen',
    '04.01': 'Seen im Alpenraum',
    '04.03': 'Meer, Küsten & Inseln',
    '04.06': 'Flüsse in Mitteleuropa',
    '09.03': 'Schweizer & Deutsche Küche',
    '13.01': 'Krimis & Kommissare',
    '13.03': 'Schweizer TV-Shows & Quiz',
    '14.01': 'Schweizer & deutschsprachige Stars',
    '17.04': 'Feiertage in der Schweiz',
    '18': 'Fussball & Super League',
    '18.01': 'Vereine der Super League',
    '18.02': 'Challenge League & internationale Vereine',
    '18.03': 'Fussballstadien',
    '18.05': 'Fussballlegenden',
    '23.01': 'Bundesrat & Staatsformen',
    '23.03': 'Departemente, Ämter & Organisationen',
    '23.06': 'Schweizer Geschichte nach 1945',
    '24.01': 'Deutschsprachige & internationale Schriftsteller',
    '24.02': 'Schweizer Dialekte & Regionen',
}

# ---------------- en-US ----------------
US = {
    '01': 'American Cities & Regions',
    '01.01': 'Cities on Rivers',
    '01.02': 'Cities & States',
    '01.03': 'State Capitals & Place Names',
    '01.05': 'Beach Towns & Vacation Spots',
    '02': 'Europe & the World',
    '02.06': 'Neighboring Countries & Border Regions',
    '03': 'Transportation, Rail & Highways',
    '03.01': 'Highways & Major Roads',
    '03.03': 'License Plates & Driving',
    '03.05': 'Buses, Streetcars & the Subway',
    '04.01': 'Lakes in the United States',
    '04.03': 'Coasts, Islands & Tides',
    '04.04': 'Hills, Forests & Wetlands',
    '04.06': 'Rivers in the United States',
    '05': 'Travel & Vacations',
    '05.02': 'Popular Vacation Destinations',
    '05.05': 'Beach, Ocean & Swimming Pool',
    '06': 'DIY, Tools & Construction Sites',
    '06.04': 'Screws, Wall Anchors & Small Parts',
    '06.05': 'Construction Sites & Building',
    '06.06': 'Home Improvement, Paint & Flooring',
    '08.06': 'Spices & the Pantry',
    '09': 'Food, Drink & the Grocery Store',
    '09.02': 'Cheese, Cold Cuts & Deli',
    '09.03': 'American Cooking & Desserts',
    '09.04': 'Fruit, Vegetables & Salad',
    '09.05': 'Drinks, Coffee & Bars',
    '09.06': 'Candy, Cookies & Snacks',
    '10.01': 'Interior & Dashboard',
    '10.03': 'Engine, Suspension & Tires',
    '10.04': 'Trunk, Garage & Breakdowns',
    '10.05': 'Cables, Plugs & Outlets',
    '11': 'Health, Body & the Pharmacy',
    '11.01': 'Medicine Cabinet & First Aid',
    '12.05': 'Jewelry, Bags & Accessories',
    '13': 'TV, Series & Movies',
    '13.03': 'American TV Shows & Game Shows',
    '13.04': 'Movie Genres & the Movies',
    '14.01': 'American Bands & Stars',
    '15.02': 'Backpack & Pencil Case',
    '15.05': 'School Lunch & Recess',
    '17.02': 'Fairs, Parades & Carnival',
    '17.04': 'Federal Holidays',
    '17.06': 'Fall, Thanksgiving & Traditions',
    '18': 'Soccer & Pro Leagues',
    '18.01': 'Top Soccer Clubs',
    '18.02': 'Famous Clubs Around the World',
    '18.03': 'Soccer Stadiums',
    '18.04': 'World Cup Winners & National Teams',
    '18.05': 'Soccer Legends',
    '18.06': 'Soccer Rules & Tactics',
    '19.03': 'Sports Equipment & Gear',
    '19.04': 'Track & Field & Swimming',
    '20.01': 'American Wildlife',
    '20.03': 'North American Birds',
    '21.01': 'Trees in the Forest',
    '22.06': 'Math & Geometry',
    '23.01': 'Presidents & Forms of Government',
    '23.03': 'Government Agencies & Organizations',
    '23.05': 'Ancient Civilizations',
    '23.06': 'American History since 1945',
    '24.01': 'American & World-Famous Writers',
    '24.02': 'American Accents & Dialects',
}

# ---------------- en-CA ----------------
CA = {
    '05': 'Travel & Vacations',
    '05.02': 'Popular Vacation Destinations',
    '17.02': 'Fairs, Festivals & Carnival',
    '01': 'Canadian Cities & Regions',
    '01.01': 'Cities on Rivers',
    '01.02': 'Cities & Provinces',
    '01.03': 'Provincial Capitals & Place Names',
    '01.05': 'Resort Towns & Holiday Spots',
    '02': 'Europe & the World',
    '03': 'Transportation, Rail & Highways',
    '03.01': 'Highways & Major Roads',
    '03.03': 'Licence Plates & Driving',
    '03.05': 'Buses, Streetcars & the Subway',
    '04.01': 'Lakes in Canada',
    '04.03': 'Coasts, Islands & Tides',
    '04.04': 'Hills, Forests & Wetlands',
    '04.06': 'Rivers in Canada',
    '06': 'DIY, Tools & Construction Sites',
    '06.04': 'Screws, Wall Anchors & Small Parts',
    '06.05': 'Construction Sites & Building',
    '06.06': 'Renovation, Paint & Flooring',
    '08.06': 'Spices & the Pantry',
    '09': 'Food, Drink & the Grocery Store',
    '09.02': 'Cheese, Cold Cuts & Deli',
    '09.03': 'Canadian Cooking & Desserts',
    '09.04': 'Fruit, Vegetables & Salad',
    '09.05': 'Drinks, Coffee & the Pub',
    '09.06': 'Candy, Cookies & Snacks',
    '10.03': 'Engine, Suspension & Tires',
    '10.04': 'Trunk, Garage & Breakdowns',
    '10.05': 'Cables, Plugs & Outlets',
    '11': 'Health, Body & the Pharmacy',
    '13': 'TV, Series & Movies',
    '13.03': 'Canadian TV Shows & Game Shows',
    '13.04': 'Movie Genres & the Movies',
    '14.01': 'Canadian Bands & Stars',
    '15.02': 'Backpack & Pencil Case',
    '15.05': 'School Lunch & Recess',
    '17.04': 'Statutory Holidays',
    '17.06': 'Fall, Thanksgiving & Traditions',
    '18': 'Soccer & Pro Leagues',
    '18.01': 'Top Soccer Clubs',
    '18.02': 'Famous Clubs Around the World',
    '18.03': 'Soccer Stadiums',
    '18.04': 'World Cup Winners & National Teams',
    '18.05': 'Soccer Legends',
    '18.06': 'Soccer Rules & Tactics',
    '19.03': 'Sports Equipment & Gear',
    '19.04': 'Track & Field & Swimming',
    '20.01': 'Canadian Wildlife',
    '20.03': 'Canadian Birds',
    '21.01': 'Trees in the Forest',
    '22.06': 'Math & Geometry',
    '23.01': 'Prime Ministers & Forms of Government',
    '23.03': 'Government Departments & Organizations',
    '23.05': 'Ancient Civilizations',
    '23.06': 'Canadian History since 1945',
    '24.01': 'Canadian & World-Famous Writers',
    '24.02': 'Canadian Accents & Dialects',
}

# ---------------- en-AU ----------------
AU = {
    '03': 'Transport, Rail & Freeways',
    '03.01': 'Freeways & Highways',
    '01': 'Australian Towns & Regions',
    '01.02': 'Cities & States',
    '01.03': 'State Capitals & Place Names',
    '02': 'Europe & the World',
    '03.03': 'Number Plates & Driving',
    '03.05': 'Buses, Trams & Trains',
    '04.01': 'Lakes in Australia',
    '04.03': 'Coasts, Islands & Tides',
    '04.04': 'Ranges, Bush & Forests',
    '04.06': 'Rivers in Australia',
    '06.04': 'Screws, Wall Plugs & Small Parts',
    '06.06': 'Renovating, Paint & Flooring',
    '08.06': 'Spices & the Pantry',
    '09.03': 'Australian Cooking & Desserts',
    '09.05': 'Drinks, Coffee & the Pub',
    '09.06': 'Lollies, Biscuits & Snacks',
    '13.03': 'Australian TV Shows & Quizzes',
    '14.01': 'Australian Bands & Stars',
    '17.04': 'Public Holidays',
    '18': 'Football & Top Leagues',
    '18.01': 'Top Football Clubs',
    '18.02': 'Famous Clubs Around the World',
    '18.03': 'Football Stadiums',
    '18.05': 'Football Legends',
    '20.01': 'Australian Wildlife',
    '20.03': 'Australian Birds',
    '23.01': 'Prime Ministers & Forms of Government',
    '23.03': 'Government Departments & Organisations',
    '23.06': 'Australian History since 1945',
    '24.01': 'Australian & World-Famous Writers',
    '24.02': 'Australian Accents & Slang',
}

# ---------------- sr-RS (ekavica, latinica) – puni popis ----------------
SR = {
    '01': 'Gradovi i regioni Srbije', '01.01': 'Gradovi na rekama', '01.02': 'Gradovi, okruzi i Vojvodina',
    '01.03': 'Gradovi sa posebnim imenima', '01.04': 'Regioni i predeli', '01.05': 'Banje, planine i turistička mesta',
    '01.06': 'Gradska područja i aglomeracije',
    '02': 'Susedi i Evropa', '02.01': 'Austrija: gradovi i savezne pokrajine', '02.02': 'Švajcarska: kantoni i gradovi',
    '02.03': 'Evropske prestonice', '02.04': 'Mediteran i ostrva za odmor', '02.05': 'Reke i planine Evrope',
    '02.06': 'Susedne zemlje i pogranični regioni',
    '03': 'Saobraćaj, železnica i autoputevi', '03.01': 'Autoputevi i deonice', '03.02': 'Železnica i stanice',
    '03.03': 'Registarske oznake vozila', '03.04': 'Aerodromi i vazduhoplovstvo', '03.05': 'Javni gradski prevoz',
    '03.06': 'Brodovi, luke i mostovi',
    '04': 'Priroda, planine i vode', '04.01': 'Jezera', '04.02': 'Planinski vrhovi i Alpi', '04.03': 'More, obale i ostrva',
    '04.04': 'Planine i šume', '04.05': 'Nacionalni parkovi i zaštićena područja', '04.06': 'Reke i kanali',
    '05': 'Putovanja i odmor', '05.01': 'Kofer i spisak za pakovanje', '05.02': 'Omiljene zemlje za odmor',
    '05.03': 'Kampovanje i boravak u prirodi', '05.04': 'Znamenitosti Evrope', '05.05': 'Plaža, more i bazen',
    '05.06': 'Hotel, smeštaj i let',
    '06': 'Majstori, alat i gradilište', '06.01': 'Ručni alat u kutiji', '06.02': 'Električni alat i mašine',
    '06.03': 'Građevinski materijal i sirovine', '06.04': 'Šrafovi, tiplovi i sitni delovi', '06.05': 'Gradilište i grubi radovi',
    '06.06': 'Renoviranje, boja i podovi',
    '07': 'Zanimanja i svet rada', '07.01': 'Zanimanja na gradilištu', '07.02': 'Medicina, nega i bolnica',
    '07.03': 'Tradicionalni zanati', '07.04': 'Uniforme i javna služba', '07.05': 'Kancelarija, finansije i upravljanje',
    '07.06': 'IT, mediji i kreativna zanimanja',
    '08': 'Domaćinstvo, kuhinja i bašta', '08.01': 'Električni kuhinjski aparati', '08.02': 'Posuđe i kuhinjska pomagala',
    '08.03': 'Baštenski alat i rad u bašti', '08.04': 'Nameštaj i uređenje doma', '08.05': 'Čišćenje, pranje i red',
    '08.06': 'Začini i ostava',
    '09': 'Hrana, piće i supermarket', '09.01': 'Pekara i vrste hleba', '09.02': 'Sir, suhomesnato i delikatesi',
    '09.03': 'Srpska kuhinja i slatkiši', '09.04': 'Voće, povrće i salata', '09.05': 'Pića, kafa i kafana',
    '09.06': 'Slatkiši, kolači i grickalice',
    '10': 'Automobil, tehnika i garaža', '10.01': 'Unutrašnjost i instrument tabla', '10.02': 'Automobilske marke i modeli',
    '10.03': 'Motor, trap i gume', '10.04': 'Prtljažnik, garaža i kvar', '10.05': 'Kablovi, utikači i priključci',
    '10.06': 'Kućna elektronika i uređaji',
    '11': 'Zdravlje, telo i apoteka', '11.01': 'Kućna apoteka i prva pomoć', '11.02': 'Organi i anatomija',
    '11.03': 'Lekari specijalisti i medicina', '11.04': 'Lekovito bilje i kućni lekovi', '11.05': 'Sportske povrede i simptomi',
    '11.06': 'Higijena i nega tela',
    '12': 'Odeća, moda i modni dodaci', '12.01': 'Zimska odeća i zaštita od hladnoće', '12.02': 'Letnja odeća i slobodno vreme',
    '12.03': 'Vrste cipela i čizme', '12.04': 'Tkanine i materijali', '12.05': 'Nakit, torbe i modni dodaci',
    '12.06': 'Kape, šeširi i radna odeća',
    '13': 'Televizija, serije i bioskop', '13.01': 'Detektivi i krimi serije', '13.02': 'Bajke i dečji klasici',
    '13.03': 'Domaće TV emisije i kvizovi', '13.04': 'Filmski žanrovi i bioskop', '13.05': 'Slavni reditelji i zvezde',
    '13.06': 'Serije i kultni formati',
    '14': 'Muzika i festivali', '14.01': 'Domaći bendovi i zvezde', '14.02': 'Orkestarski instrumenti i instrumenti benda',
    '14.03': 'Muzički pravci i žanrovi', '14.04': 'Festivali i koncerti', '14.05': 'Klasični kompozitori',
    '14.06': 'Svetske muzičke legende',
    '15': 'Detinjstvo, škola i igre', '15.01': 'Školski predmeti i nastava', '15.02': 'Školska torba i pernica',
    '15.03': 'Društvene igre i igre kartama', '15.04': 'Klasične igračke', '15.05': 'Užina i školsko dvorište',
    '15.06': 'Uspomene iz detinjstva (70-e – 2000-e)',
    '16': 'Digitalno, internet i igre', '16.01': 'Aplikacije i alati za mobilni', '16.02': 'Društvene mreže i aplikacije za poruke',
    '16.03': 'Video-igre i konzole', '16.04': 'Računari, hardver i veb', '16.05': 'Striming servisi i platforme',
    '16.06': 'Bezbednost na internetu i tehnika u svakodnevici',
    '17': 'Tradicije, praznici i godišnja doba', '17.01': 'Božić i zimski običaji', '17.02': 'Narodna slavlja i karneval',
    '17.03': 'Uskrs i prolećni običaji', '17.04': 'Državni i verski praznici', '17.05': 'Doček Nove godine, venčanje i rođendan',
    '17.06': 'Jesen, berba i običaji',
    '18': 'Fudbal i Superliga', '18.01': 'Klubovi Superlige', '18.02': 'Poznati klubovi Evrope', '18.03': 'Fudbalski stadioni',
    '18.04': 'Svetski prvaci i reprezentacije', '18.05': 'Fudbalske legende', '18.06': 'Fudbalska pravila i taktika',
    '19': 'Sportovi i Olimpijske igre', '19.01': 'Letnji olimpijski sportovi', '19.02': 'Klasični zimski sportovi',
    '19.03': 'Sportski rekviziti i oprema', '19.04': 'Atletika i plivanje', '19.05': 'Sportovi sa loptom u svetu',
    '19.06': 'Moto-sport, biciklizam i tenis',
    '20': 'Životinje i kućni ljubimci', '20.01': 'Domaće divlje životinje', '20.02': 'Omiljene rase pasa',
    '20.03': 'Domaće vrste ptica', '20.04': 'Životinje iz zoološkog vrta i egzotične životinje', '20.05': 'Insekti, bube i pauci',
    '20.06': 'Kućni ljubimci i domaće životinje',
    '21': 'Biljke, drveće i šuma', '21.01': 'Vrste drveća u šumi', '21.02': 'Baštensko i livadsko cveće', '21.03': 'Pečurke u šumi',
    '21.04': 'Sobne biljke i balkon', '21.05': 'Žitarice i začinsko bilje', '21.06': 'Bobičasto voće, orašasti plodovi i žbunje',
    '22': 'Nauka, hemija i svemir', '22.01': 'Hemijski elementi', '22.02': 'Planete i svemir', '22.03': 'Merne jedinice i fizika',
    '22.04': 'Izumi i istorija tehnike', '22.05': 'Vreme i prirodne pojave', '22.06': 'Matematika i geometrija',
    '23': 'Istorija i politika', '23.01': 'Predsednici i oblici vlasti', '23.02': 'Istorijska razdoblja',
    '23.03': 'Ministarstva, ustanove i organizacije', '23.04': 'Istorijske ličnosti', '23.05': 'Antičke civilizacije',
    '23.06': 'Istorija Srbije posle 1945.',
    '24': 'Jezik, izreke i knjige', '24.01': 'Domaći i svetski pisci', '24.02': 'Dijalekti i govori Srbije',
    '24.03': 'Književni rodovi i knjige', '24.04': 'Gramatika i interpunkcija', '24.05': 'Jezici Evrope',
    '24.06': 'Izreke i poslovice',
}

# ---------------- bs-BA (ijekavica) – razlike prema sr-RS ----------------
BS_ZAM = [('reka', 'rijeka'), ('Reka', 'Rijeka'), ('rekama', 'rijekama'), ('Evrope', 'Evrope'), ('mesta', 'mjesta'),
          ('svet', 'svijet'), ('Reke', 'Rijeke'), ('reke', 'rijeke'), ('prestonice', 'prijestolnice'), ('Prestonice', 'Prijestolnice'),
          ('ostrva', 'otoci'), ('železnic', 'željeznic'), ('smeštaj', 'smještaj'), ('delovi', 'dijelovi'), ('nega', 'njega'),
          ('nameštaj', 'namještaj'), ('hleba', 'hljeba'), ('telo', 'tijelo'), ('Lekari', 'Ljekari'), ('Lekovito', 'Ljekovito'),
          ('lekovi', 'lijekovi'), ('Odeća', 'Odjeća'), ('odeća', 'odjeća'), ('Letnja', 'Ljetna'), ('Letnji', 'Ljetni'),
          ('vreme', 'vrijeme'), ('Vreme', 'Vrijeme'), ('reditelji', 'reditelji'), ('zvezde', 'zvijezde'), ('Detinjstvo', 'Djetinjstvo'),
          ('detinjstva', 'djetinjstva'), ('dečji', 'dječiji'), ('Bezbednost', 'Sigurnost'), ('veb', 'web'), ('prolećni', 'proljetni'),
          ('venčanje', 'vjenčanje'), ('verski', 'vjerski'), ('cveće', 'cvijeće'), ('Merne', 'Mjerne'), ('Predsednici', 'Predsjednici'),
          ('posle', 'poslije'), ('Pečurke', 'Gljive'), ('Planete', 'Planete'), ('Susedi', 'Susjedi'), ('Susedne', 'Susjedne'),
          ('Šrafovi', 'Šarafi'), ('Kancelarija', 'Ured'), ('Baštenski', 'Baštenski'), ('Računari', 'Računari')]
BS = {k: v for k, v in SR.items()}
for k, v in BS.items():
    for a, b in BS_ZAM:
        v = v.replace(a, b)
    BS[k] = v
BS.update({
    '01': 'Gradovi i regije Bosne i Hercegovine', '01.01': 'Gradovi na rijekama', '01.02': 'Gradovi, kantoni i Hercegovina',
    '01.04': 'Regije i krajevi', '01.05': 'Banje, planine, rijeke i jezera', '02.01': 'Austrija: gradovi i savezne zemlje',
    '02.02': 'Švicarska: kantoni i gradovi', '02.04': 'Mediteran i otoci za odmor', '02.06': 'Susjedne zemlje i pogranične regije',
    '03.02': 'Željeznica i stanice', '04.03': 'More, obale i otoci', '04.02': 'Planinski vrhovi i Alpe',
    '05.01': 'Kofer i spisak za pakovanje', '05.06': 'Hotel, smještaj i let', '06.03': 'Građevinski materijal i sirovine',
    '07': 'Zanimanja i svijet rada', '09.03': 'Bosanska kuhinja i slatkiši', '09.05': 'Pića, kahva i kafana',
    '12.01': 'Zimska odjeća i zaštita od hladnoće', '13.02': 'Bajke i dječiji klasici', '14.06': 'Svjetske muzičke legende',
    '15.06': 'Uspomene iz djetinjstva (70-e – 2000-e)', '16.02': 'Društvene mreže i aplikacije za poruke',
    '17.01': 'Novogodišnji i zimski običaji', '17.04': 'Državni i vjerski praznici', '17.06': 'Jesen, berba i običaji',
    '18': 'Fudbal i Premijer liga BiH', '18.01': 'Klubovi Premijer lige BiH', '18.04': 'Svjetski prvaci i reprezentacije',
    '19.05': 'Sportovi s loptom u svijetu', '21.02': 'Baštensko i livadsko cvijeće',
    '23.06': 'Historija Bosne i Hercegovine nakon 1945.', '23': 'Historija i politika', '23.02': 'Historijska razdoblja',
    '23.04': 'Historijske ličnosti', '22.04': 'Izumi i historija tehnike', '24.01': 'Domaći i svjetski pisci',
    '24.02': 'Dijalekti i govori Bosne i Hercegovine', '06.04': 'Šarafi, tiple i sitni dijelovi', '07.05': 'Ured, finansije i upravljanje',
    '11.03': 'Ljekari specijalisti i medicina', '11.04': 'Ljekovito bilje i kućni lijekovi',
    '24': 'Jezik, izreke i knjige', '24.06': 'Izreke i poslovice', '03.01': 'Autoputevi i dionice',
    '08.04': 'Namještaj i uređenje doma', '11.06': 'Higijena i njega tijela',
})


def us_pravopis(s):
    for a, b in (('Neighbours', 'Neighbors'), ('Colour', 'Color'), ('colour', 'color'), ('Favourite', 'Favorite'),
                 ('Civilisations', 'Civilizations'), ('Organisations', 'Organizations'), ('Jewellery', 'Jewelry')):
        s = s.replace(a, b)
    return s


SKUPINE = {
    'de-AT': ('de-DE', AT, None),
    'de-CH': ('de-DE', CH, lambda s: s.replace('ß', 'ss')),
    'en-US': ('en-GB', US, us_pravopis),
    'en-CA': ('en-GB', CA, None),
    'en-AU': ('en-GB', AU, None),
    'sr-RS': (None, SR, None),
    'bs-BA': (None, BS, None),
}
out = []
for g, (osnova, prilagodba, fn) in SKUPINE.items():
    assert set(prilagodba) <= set(KODOVI), (g, set(prilagodba) - set(KODOVI))
    for k in KODOVI:
        name = prilagodba.get(k) if osnova is None else prilagodba.get(k, BAZA[osnova][k])
        assert name, (g, k)
        if fn:
            name = fn(name)
        out.append({'zielgruppe': g, 'kod': k, 'name': name, 'qa': 'ki'})
for g in SKUPINE:
    n = [r['name'] for r in out if r['zielgruppe'] == g]
    assert len(n) == 168
(D / 'final').mkdir(exist_ok=True)
(D / 'final' / 'gruppen_namen.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
j = json.dumps(out, ensure_ascii=False)
assert '$j$' not in j
sql = ('-- Nazivi 24 grupe + 144 podgrupe za de-AT, de-CH, en-US, en-CA, en-AU, sr-RS, bs-BA (Claude 11. 12. 2026; prilagođeno zemlji skupine).\n'
       '-- Generira B_App/_tmp/gruppen_namen/nazivi.py – ne uređivati ručno. qa = ki (uređuje se u adminu Editor › Grupe).\n'
       'begin;\ninsert into public.gruppen_namen (zielgruppe, kod, name, qa)\n'
       f'select zielgruppe, kod, name, qa from jsonb_populate_recordset(null::public.gruppen_namen, $j${j}$j$::jsonb)\n'
       'on conflict (zielgruppe, kod) do update set name = excluded.name, qa = excluded.qa, geaendert = now();\ncommit;\n')
p = D.parents[1] / 'supabase' / 'migrations' / '20261211110000_gruppen_namen_7_skupina.sql'
p.write_text(sql, encoding='utf-8')
print(len(out), 'naziva →', p.name, p.stat().st_size // 1024, 'kB')
