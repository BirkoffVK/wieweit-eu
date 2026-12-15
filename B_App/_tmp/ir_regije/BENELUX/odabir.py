# BENELUX: pregled 14. 12. 2026 – VAN: jezično vezana pitanja (leesteken, spreekwoord), samo Luksemburg (rivier, duplikat 163) i preklapanja (99, 76); dopuna kratkih lista iz NL, Flandrije, Valonije i Luksemburga.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [164, 177, 178, 99, 76]
FRAGE = {}
GRENZEN = {}
IZBACI = {}


def D(*items):
    return [(n, [], b) for n, b in items]


DOPUNA = {
    1: D(('Middelburg', 4), ('Doesburg', 3), ('Culemborg', 3)),
    2: D(('Spaarndam', 2), ('Spanbroek', 1), ('Spaubeek', 1), ('Spakenburg', 3)),
    3: D(('Hageland', 2), ('Maasvallei', 2), ('Luxemburgse Moezelstreek', 2)),
    10: D(('Kerkrade', 3), ('Venlo', 3), ('Arlon', 2), ('Wasserbillig', 3), ('Remich', 3), ('Rodange', 2), ('Esch-sur-Alzette', 3), ('Baarle-Nassau', 4), ('Baarle-Hertog', 4), ('Sluis', 2), ('Hulst', 2), ('Maaseik', 2), ('Eupen', 2), ('Dudelange', 2), ('Pétange', 2)),
    11: D(('Luchthaven Luik', 3), ('Maastricht Aachen Airport', 3), ('Luchthaven Oostende-Brugge', 3), ('Luchthaven Antwerpen', 3), ('Groningen Airport Eelde', 2), ('Lelystad Airport', 1)),
    12: D(('MOBIB', 3)),
    14: D(('Pont Adolphe', 3), ('Pont des Arches', 2), ('Willemsbrug', 3), ('Pont Grande-Duchesse Charlotte', 3), ('Pont Rouge', 2)),
    15: D(('Veluwemeer', 2), ('Kralingse Plas', 2)),
    16: D(('Lac de Bronrome', 2), ('Lac de Coo', 2), ('Lac de Lultzhausen', 3), ("Lac d'Esch-sur-Sûre", 3), ("Lac d'Eupen", 2)),
    18: D(('Vlaamse Ardennen', 3), ('Utrechtse Heuvelrug', 3), ('Hondsrug', 2), ('Gutland', 2), ('Mullerthal', 3), ('Kempen', 2), ('Sint-Pietersberg', 2)),
    25: D(('Kasteel Doorwerth', 2), ('Kasteel Heeswijk', 1), ('Kasteel Hoensbroek', 2), ('Kasteel Twickel', 1), ('Slot Zuylen', 2), ('Kasteel van Beersel', 2), ('Kasteel van Larochette', 2)),
    26: D(('Rolmaat', 3), ('Schuifmaat', 3), ('Winkelhaak', 2), ('Gradenboog', 2), ('Afstandsmeter', 2), ('Rolmeter', 3)),
    27: D(('Accuboormachine', 3), ('Bit', 2), ('Slagschroevendraaier', 2), ('Ratelsleutel', 1), ('Schroefmachine', 2), ('Boormachine', 2)),
    40: D(('Rijksregister', 2), ('Guichet.lu', 2), ('Caisse nationale de santé', 2), ('VDAB', 3), ('OCMW', 3), ('Gemeentehuis', 4), ('Dienst Toeslagen', 2)),
    47: D(('Beter Bed', 3), ('Swiss Sense', 2), ('Casa', 3), ('Conforama', 3), ('Fly', 2), ('Dreamland', 2), ('Pronto Wonen', 3)),
    48: D(('Mop', 3), ('Zwabber', 3), ('Robotstofzuiger', 4), ('Swiffer', 3), ('Plumeau', 2), ('Kruimeldief', 3), ('Vloertrekker', 2), ('Veegborstel', 2)),
    73: D(('Arnica', 3), ('Duizendblad', 2), ('Valeriaan', 2), ('Smeerwortel', 2), ('Moerasspirea', 1), ('Vlier', 2), ('Meidoorn', 2)),
    79: D(('Collier', 3), ('Hanger', 4), ('Parelsnoer', 3), ('Halssnoer', 2), ('Amulet', 2), ('Halsketting', 4), ('Hangertje', 3)),
    82: D(('Georges Simenon', 5), ('Appie Baantjer', 5), ('Esther Verhoef', 3), ('Tomas Ross', 3), ('Jef Geeraerts', 2), ('Toni Coppers', 2), ('Robert van Gulik', 2), ('Charles den Tex', 2)),
    85: D(('Blokken', 4), ('Per Seconde Wijzer', 3), ('Wie van de Drie', 3), ('Weekend Miljonairs', 3), ('Een tegen 100', 3), ('De Jongens tegen de Meisjes', 2)),
    87: D(('F.C. De Kampioenen', 5), ('Thuis', 4), ('Wittekerke', 3), ('Witse', 4), ('Aspe', 3), ('De Familie Backeljau', 3), ('Flodder', 4), ('Oppassen!!!', 3), ("Zeg 'ns Aaa", 4), ('Het Huis Anubis', 3), ('Penoza', 3), ('Undercover', 3), ('Tabula Rasa', 2), ('Beau Séjour', 2), ('Dok 12', 2), ('Langs de Kade', 2), ('Zuidflank', 2)),
    89: D(('Beiaard', 3), ('Hommel', 2), ('Hakkebord', 2), ('Draaiorgel', 4), ('Mondharmonica', 2)),
    93: D(('Dour Festival', 3), ('Les Ardentes', 3), ('Couleur Café', 2), ('Best Kept Secret', 3), ('Defqon.1', 3), ('Mysteryland', 3), ('Paaspop', 2), ('Zwarte Cross', 2), ('Suikerrock', 2), ('Rock-A-Field', 2), ('Reggae Geel', 2), ('Down the Rabbit Hole', 2), ('Parkpop', 2), ('Sensation', 2)),
    94: D(('Rockhal', 4), ('Philharmonie Luxembourg', 3), ('Ancienne Belgique', 4), ('Vorst Nationaal', 3), ('Sportpaleis', 4), ('Forest National', 3), ('Koningin Elisabethzaal', 2), ('Bozar', 3), ('Paradiso', 4), ('Melkweg', 4), ('TivoliVredenburg', 3), ('De Doelen', 3), ('Lotto Arena', 3), ('Rotterdam Ahoy', 3), ('GelreDome', 2), ("Muziekgebouw aan 't IJ", 2)),
    95: D(('Guillaume Lekeu', 2), ('Henri Vieuxtemps', 2), ('Jacob Obrecht', 2), ('Johannes Ockeghem', 3), ('Guillaume Dufay', 3), ('Adrian Willaert', 2), ('André Grétry', 2), ('Willem Pijper', 2), ('Hendrik Andriessen', 2), ('Alphons Diepenbrock', 2), ('Josquin des Prez', 4), ('Wim Mertens', 3)),
    106: D(('Altijd is Kortjakje ziek', 4), ('Berend Botje', 3), ('Hoofd, schouders, knie en teen', 4), ('Klein, klein kleutertje', 4), ('Wie is er jarig hoera', 3), ('Ik zag twee beren', 3), ('Slaap kindje slaap', 3), ('Frère Jacques', 3)),
    117: D(('Bergen op Zoom', 3), ('Roermond', 3), ('Tilburg', 3), ('Halle', 2), ('Eupen', 3), ('Malmedy', 3), ('Stavelot', 3), ('Diekirch', 2), ('Heerlen', 2), ('Sittard', 2), ('Weert', 2), ('Oostende', 2)),
    118: D(('Pinkstermaandag', 4), ('Pinksterzondag', 3), ('Eerste Kerstdag', 4), ('Paaszondag', 4), ('Maria-Hemelvaart', 3), ('Allerheiligen', 3), ('Tweede Pinksterdag', 3), ('Eerste Paasdag', 3), ('Eerste Pinksterdag', 3)),
    119: D(('Appelflappen', 3), ('Appelbeignets', 3), ('Nieuwjaarsbrief', 2), ('Aftellen', 3), ('Middernachtkus', 3), ('Gourmetten', 3), ('Fondue', 2), ('Carbidschieten', 2), ('Vuurwerkshow', 2)),
    123: D(('Ghelamco Arena', 3), ('Mac3Park', 2), ('Kras Stadion', 2), ('Yanmar Stadion', 2), ('Euroborg', 2), ('Stade de Luxembourg', 2), ('Jan Breydelstadion', 3), ('Johan Cruijff ArenA', 4)),
    136: D(('Kelderspin', 2), ('Tuinkruisspin', 3), ('Wolfspin', 2), ('Krabspin', 2), ('Watersspin', 2), ('Trilspin', 3)),
    140: D(('Arnica', 3), ('Zonnedauw', 3), ('Veenpluis', 2), ('Beenbreek', 2), ('Blauwe knoop', 2), ('Orchis', 2)),
    141: D(('Morielje', 3), ('Judasoor', 2), ('Kastanjeboleet', 2), ('Weidechampignon', 3), ('Reuzenbovist', 3), ('Boterboleet', 2), ('Zwarte trompet', 2), ('Eekhoorntjesbrood', 4)),
    142: D(('Fuchsia', 4), ('Viooltje', 3), ('Lobelia', 3), ('Verbena', 3), ('Surfinia', 3), ('Kapucijn', 3), ('Aardbei', 3), ('Munt', 3), ('Rozemarijn', 3), ('Peterselie', 3), ('Bieslook', 3), ('Margriet', 3)),
    143: D(('Fuchsia', 3), ('Agapanthus', 3), ('Hibiscus', 3), ('Engelentrompet', 3), ('Passiebloem', 3)),
    152: D(('Mijl', 4), ('Vadem', 3), ('Bunder', 3), ('Morgen', 3), ('Mud', 3), ('Mengel', 3), ('Stoop', 3), ('Lood', 2), ('Aam', 2), ('Kan', 2), ('Palm', 2), ('Last', 2)),
    153: D(('Bakeliet', 3), ('Telescoop', 3), ('Microscoop', 3), ('Bluetooth', 4), ('Wifi', 4), ('Videorecorder', 2), ('Cassettebandje', 4), ('Cd-speler', 3)),
    155: D(('Paul-Henri Spaak', 4), ('Théo Lefèvre', 2), ('Pierre Harmel', 2), ('Paul Vanden Boeynants', 3), ('Hubert Pierlot', 2), ('Sophie Wilmès', 4), ('Charles de Broqueville', 2), ('Jan de Quay', 3), ('Louis Beel', 3), ('Victor Marijnen', 2), ('Charles Ruijs de Beerenbrouck', 3), ('Dirk Jan de Geer', 2), ('Émile Reuter', 2), ('Pierre Prüm', 2), ('Paul Eyschen', 2), ('Pierre Frieden', 2), ('Edmond Leburton', 1), ('Willem Schermerhorn', 3)),
    158: D(('Marie-Adélaïde', 2), ('Charlotte', 3), ('Hadewijch', 2), ('Margaretha van Oostenrijk', 3), ('Maria van Hongarije', 2), ('Margaretha van Parma', 2), ('Kenau Simonsdochter Hasselaer', 2), ('Betje Wolff', 2), ('Aagje Deken', 2), ('Maria van Bourgondië', 3), ('Gabrielle Petit', 3)),
    161: D(('Breda', 3), ('Verviers', 3), ('Brussel-Zuid', 4), ('Amsterdam Centraal', 4), ('Antwerpen-Centraal', 4), ('Luik-Guillemins', 3), ('Rotterdam Centraal', 4)),
    162: D(('Flixbus', 3), ('Eurostar', 3), ('Thalys', 3), ('Blauwnet', 2), ('EBS', 2), ('MIVB', 3)),
    163: D(('Moezel', 4), ('Sûre', 3), ('Clerve', 2), ('Eisch', 2), ('Attert', 2), ('Mamer', 2), ('Ernz Blanche', 2), ('Syr', 2), ('Pétrusse', 3), ('Gete', 2), ('Rupel', 3), ('Durme', 2), ('Roer', 3), ('Geul', 3), ('Jeker', 2), ('Amblève', 3), ('Hunze', 2), ('Linge', 2)),
    165: D(('Woudagemaal', 3), ('Droogmakerij De Beemster', 3), ('Van Nellefabriek', 3), ('Nederlandse Waterlinies', 3), ('Koloniën van Weldadigheid', 2), ('Stoclethuis', 3), ('Mijnsites van Wallonië', 3), ('Grand-Hornu', 2), ('Bootliften op het Canal du Centre', 3)),
    166: D(('Stoemp', 3), ('Mosselen met friet', 5), ('Stoofvlees', 5), ('Gaufre de Liège', 4), ('Boerenkool met worst', 4), ('Hutspot', 4), ('Zuurkool met spek', 3), ('Rookworst', 3), ('Hagelslag', 4), ('Filet américain', 3), ('Gromperekichelcher', 3), ('Träipen', 2), ('Paling in het groen', 3), ('Boulets à la liégeoise', 3), ('Limburgse vlaai', 4), ('Broodje haring', 4), ('Kapsalon', 3), ('Snert', 3)),
    167: D(('Brugge', 4), ('Antwerpen', 4), ('Gent', 3), ('Brussel', 3), ('Oostende', 2), ('Den Haag', 3), ('Utrecht', 2), ('Hasselt', 2)),
    168: D(('Commissaris Van In', 4), ('Rechter Dee', 3), ('Witse', 3), ('Dupond en Dupondt', 4)),
    169: D(('Jaco Van Dormael', 3), ('Jean-Pierre Dardenne', 3), ('Luc Dardenne', 3), ('Felix Van Groeningen', 3), ('Erik Van Looy', 3), ('Stijn Coninx', 3), ('Fien Troch', 2), ('Lukas Dhont', 4), ('Michaël R. Roskam', 3), ('Bouli Lanners', 2), ('Chantal Akerman', 3), ('André Delvaux', 2), ('Harry Kümel', 2), ('Mike van Diem', 3), ('Jos Stelling', 3), ('Martin Koolhoven', 3), ('Theo van Gogh', 4), ('Mijke de Jong', 2), ('Bas Devos', 2), ('Joachim Lafosse', 2)),
    170: D(('Ronde van Drenthe', 2), ('Ronde van Nederland', 3), ('BinckBank Tour', 3), ('Veenendaal-Veenendaal Classic', 2), ('Ronde van Wallonië', 2), ('Ronde van België', 3), ('Driedaagse De Panne', 3), ('Waalse Pijl', 4), ('E3 Saxo Classic', 3), ('Brussels Cycling Classic', 2), ('Nokere Koerse', 3), ('Parijs-Brussel', 2), ('Ronde van Luxemburg', 3), ('Le Samyn', 2), ('Hel van het Mergelland', 2)),
    171: D(('Nyck de Vries', 3), ('Eric van de Poele', 3), ('Olivier Gendebien', 2), ('Paul Frère', 2), ('Willy Mairesse', 2), ("Jérôme d'Ambrosio", 3), ('Philippe Adams', 2), ('Gijs van Lennep', 3)),
    172: D(('Malinois', 4), ('Bouvier des Flandres', 3), ('Vlaamse koehond', 3), ('Markiesje', 3), ('Friese waterhond', 2), ('Nederlandse schapendoes', 3), ('Sint-Hubertushond', 2), ('Bloedhond', 2), ('Brabantse griffon', 3)),
    175: D(('Dijkstra-algoritme', 4), ('De Bruijn-rij', 2), ('Van der Waerden-stelling', 2), ('Ludolfiaans getal', 2), ('Plateauprobleem', 2), ('Dandelin-bollen', 2)),
    176: D(('FOD Financiën', 3), ('FOD Binnenlandse Zaken', 3), ('FOD Buitenlandse Zaken', 3), ('FOD Justitie', 3), ('FOD Mobiliteit en Vervoer', 2), ('FOD Volksgezondheid', 2), ('FOD Economie', 2), ('FOD Werkgelegenheid', 2), ('FOD Sociale Zekerheid', 2), ('Ministerie van Landsverdediging', 3), ('Ministerie van Staat (Luxemburg)', 2), ('Ministerie van Buitenlandse en Europese Zaken (Luxemburg)', 2), ('Ministerie van Financiën (Luxemburg)', 2), ('Ministerie van Justitie (Luxemburg)', 2), ('Ministerie van Onderwijs, Kinderen en Jeugd (Luxemburg)', 2), ('Ministerie van Gezondheid (Luxemburg)', 2), ('Ministerie van Mobiliteit en Openbare Werken (Luxemburg)', 2), ('Ministerie van Binnenlandse Zaken (Luxemburg)', 2), ('Ministerie van Cultuur (Luxemburg)', 2), ('Ministerie van Leefmilieu (Luxemburg)', 2)),
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
