# V4: pregled 14. 12. 2026 - van duplikati (ljekovita mjesta), mali zatvoreni skupovi (zimski sportovi, praznici, interpunkcija, elementi), jezicno vezana pitanja (poslovice, pjesmice, rijeci); njemacka pitanja 161/162 prevedena na poljski.
# Dopune za CZ/SK/HU tamo gdje je lista bila pretezno poljska (zeljeznica, trolejbusi, emisije, serije, jela, rally, psi, kanali, rijeke, klubovi, stadioni i dr.); izbaceni krivi odgovori (trolejbusi, ksero, smece u 22).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [1, 2, 5, 8, 105, 106, 117, 118, 126, 127, 148, 160, 179, 180]

FRAGE = {
    161: 'Wymień przewoźnika kolejowego, który obsługuje pociągi pasażerskie w Polsce, Czechach, na Słowacji lub na Węgrzech.',
    162: 'Wymień serię (typ) taboru kolejowego, który jeździ w ruchu pasażerskim w Polsce, Czechach, na Słowacji lub na Węgrzech.',
}
GRENZEN = {
    161: 'Liczą się tylko przedsiębiorstwa kolejowe z ruchem pasażerskim w co najmniej jednym z czterech krajów; zarządcy infrastruktury, przewoźnicy towarowi i firmy autobusowe się nie liczą.',
    162: 'Liczą się tylko zespoły trakcyjne, wagony pasażerskie i lokomotywy w ruchu pasażerskim; wyłącznie towarowe serie i tramwaje się nie liczą.',
}
IZBACI = {
    22: ['Chorwacja już wymieniona, sprawdź: Chorwacja jest już wpisana powyżej.'],
    153: ['ksero'],
    163: ['Warszawa', 'Kraków', 'Gdańsk', 'Miszkolc', 'Eger'],
}


def D(n, al=(), b=3):
    return (n, list(al), b)


DOPUNA = {
    3: [D('Zielona Góra', [], 3), D('Sopron', [], 3), D('Csopak', [], 2), D('Kunság', [], 2), D('Mór', [], 2), D('Hajós-Baja', [], 2), D('Tolna', [], 2), D('Velké Pavlovice', [], 2), D('Podluží', [], 2)],
    16: [D('Czarny Staw Gąsienicowy', [], 3), D('Śnieżne Stawy', [], 3), D('Czarny Staw Polski', [], 3), D('Hińczowy Staw', ['Veľké Hincovo pleso'], 3), D('Czarne Jezioro', ['Černé jezero'], 3), D('Jezioro Czarcie', ['Čertovo jezero'], 3), D('Zielony Staw Kieżmarski', ['Zelené pleso'], 3), D('Skalnaté pleso', [], 2), D('Czerwone Jezioro', ['Červené jezero'], 2)],
    26: [D('Taśma miernicza', [], 4), D('Mikrometr', ['Śruba mikrometryczna'], 3), D('Kątownik', [], 4), D('Poziomica', [], 4), D('Dalmierz laserowy', [], 3), D('Metr', ['Metrówka'], 4), D('Szczelinomierz', [], 2), D('Teodolit', [], 2)],
    27: [D('Wkrętak', [], 4), D('Wkrętarka akumulatorowa', [], 4), D('Klucz oczkowy', [], 3), D('Klucz dynamometryczny', [], 2), D('Grzechotka', ['Klucz z grzechotką'], 3), D('Klucz torx', [], 2), D('Śrubokręt krzyżakowy', ['Phillips'], 4), D('Śrubokręt płaski', [], 4), D('Zakrętarka udarowa', ['Klucz udarowy'], 2), D('šroubovák', [], 2), D('csavarhúzó', [], 2)],
    38: [D('Szkutnik', [], 3), D('Drwal', [], 4), D('Parkieciarz', [], 3), D('Stelmach', [], 2), D('Koszykarz', [], 2), D('Stolarz meblowy', [], 3), D('Tartacznik', [], 2), D('Rzeźbiarz', [], 2)],
    39: [D('Frezer', [], 3), D('Szlifierz', [], 3), D('Odlewnik', [], 3), D('Jubiler', [], 3), D('Mechanik', [], 3), D('Hutnik', [], 3), D('Rusznikarz', [], 2), D('Kotlarz', [], 2), D('Kowal artystyczny', [], 3)],
    47: [D('Black Red White', ['BRW'], 4), D('Kika', [], 3), D('Möbelix', ['Moebelix'], 3), D('Sconto', ['Sconto Nábytek'], 2), D('Bonami', [], 2), D('Westwing', [], 2), D('Home&You', ['Home & You'], 2), D('Vivre', [], 2), D('OBI', [], 4), D('Castorama', [], 4), D('Bauhaus', [], 3), D('Hornbach', [], 3)],
    48: [D('odkurzacz automatyczny', ['robot sprzątający'], 4), D('zmiotka', [], 3), D('mop parowy', [], 3), D('szczotka do podłogi', [], 3), D('miotełka do kurzu', [], 3), D('ścierka', [], 4), D('mop płaski', [], 3), D('odkurzacz ręczny', [], 3), D('mop obrotowy', [], 3), D('smeták', [], 2), D('vysavač', [], 3), D('porszívó', [], 3), D('seprű', [], 2)],
    51: [D('anyż', ['anyż gwiazdkowy'], 3), D('ziele angielskie', [], 3), D('mak', [], 3), D('kminek', [], 2), D('skórka pomarańczowa', [], 2), D('przyprawa piernikowa', [], 4), D('kakao', [], 2), D('kolendra', [], 2)],
    54: [D('korniszony', ['pikle'], 4), D('papryka konserwowa', [], 3), D('buraczki', ['ćwikła'], 4), D('cebulka marynowana', [], 3), D('pomidory w zalewie', [], 3), D('papryka marynowana', [], 3), D('kapusta czerwona', [], 3), D('chrzan', [], 3), D('dynia w occie', [], 3), D('okurky', [], 3), D('savanyú uborka', [], 3), D('csemegeuborka', [], 3), D('kovászos uborka', [], 3), D('zelí kysané', [], 3), D('čalamáda', [], 2)],
    56: [D('Jonatán', ['Jonathan'], 3), D('Idared', [], 4), D('Jonagold', [], 3), D('Champion', ['Šampion', 'Szampion'], 4), D('Gloster', [], 3), D('Lobo', [], 3), D('Melba', [], 3), D('Boskoop', ['Boskop'], 3), D('Starking', [], 3), D('Cox', ['Cox Orange'], 3), D('Fuji', [], 3), D('Braeburn', [], 3), D('Granny Smith', [], 4), D('Reneta', ['Szara reneta'], 3), D('Pinova', [], 2), D('Rubin', [], 2), D('Elstar', [], 2), D('Mutsu', [], 2), D('Red Delicious', [], 3), D('Topaz', [], 3), D('Rubinola', [], 2)],
    57: [D('Coleslaw', [], 3), D('Sałatka Caprese', ['Caprese'], 3), D('Sałatka z tuńczykiem', [], 4), D('Sałatka owocowa', [], 3), D('Surówka z marchewki', [], 4), D('Surówka z buraków', [], 4), D('Sałatka z kurczakiem', [], 3), D('Sałatka makaronowa', [], 4), D('Sałatka z pomidorów', [], 4), D('Sałatka z kapusty pekińskiej', [], 3), D('Sałatka ryżowa', [], 3), D('Sałatka brokułowa', [], 3), D('Sałatka śledziowa', [], 3), D('Sałatka z fetą', [], 3), D('Bramborový salát', [], 4), D('Šopský salát', [], 3), D('Okurkový salát', [], 3), D('Zemiakový šalát', [], 4), D('Paradicsomsaláta', [], 3), D('Uborkasaláta', [], 3), D('Burgonyasaláta', [], 3), D('Francia saláta', [], 3), D('Káposztasaláta', [], 4)],
    58: [D('Ristretto', [], 3), D('Lungo', [], 3), D('Cortado', [], 3), D('Macchiato', [], 3), D('Latte', [], 4), D('Frappé', [], 3), D('Kawa mrożona', [], 3), D('Kawa z mlekiem', [], 3), D('Cold brew', [], 3), D('Doppio', [], 2), D('Török kávé', ['Turecká káva'], 3)],
    59: [D('Harnaś', [], 3), D('Tatra', [], 3), D('Kasztelan', [], 3), D('Zwierzyniec', [], 2), D('Łomża', [], 2), D('Velkopopovický Kozel', [], 3), D('Holba', [], 2), D('Zlatopramen', [], 2), D('Heineken', [], 3), D('Carlsberg', [], 3), D('Tuborg', [], 2)],
    73: [D('macierzanka', [], 3), D('podbiał', [], 3), D('dziurawiec', [], 4), D('borówka brusznica', [], 3), D('kozłek lekarski', [], 3), D('dziewanna', [], 3), D('pierwiosnek lekarski', [], 3), D('mech islandzki', [], 3), D('rosiczka', [], 2), D('szarotka alpejska', [], 3), D('arnika', [], 4)],
    80: [D('kabelka', [], 3), D('kézitáska', [], 3), D('táska', [], 3), D('taška', [], 3), D('kufr', [], 3), D('bőrönd', [], 3), D('aktovka', [], 3), D('aktatáska', [], 3)],
    82: [D('Dominik Dán', [], 4), D('Jiří Marek', [], 3), D('Kondor Vilmos', [], 3), D('Szilvási Lajos', [], 3), D('Marcin Wroński', [], 3), D('Mariusz Czubaj', [], 3), D('Robert Małecki', [], 3), D('Max Czornyj', [], 3), D('Marta Guzowska', [], 2)],
    85: [D('Jeden z dziesięciu', [], 4), D('Postaw na milion', [], 3), D('Awantura o kasę', [], 3), D('Va banque', [], 3), D('Wielka Gra', [], 3), D('Idź na całość', [], 4), D('AZ-kvíz', [], 4), D('Riskuj!', [], 4), D('Kufr', [], 3), D('Pyramida', [], 3), D('Milionár', [], 4), D('Kolo štěstí', [], 3), D('Koleso šťastia', [], 3), D('Kvízió', [], 2), D('Tele Turniej', [], 3), D('Gra w ciemno', [], 2)],
    87: [D('Wojna domowa', [], 4), D('07 zgłoś się', [], 4), D('Janosik', [], 4), D('Zmiennicy', [], 3), D('Dom', [], 3), D('Czas honoru', [], 4), D('Klan', [], 3), D('Chalupáři', [], 3), D('Nemocnice na kraji města', [], 4), D('Návštěvníci', [], 3), D('Pat a Mat', [], 4), D('Szomszédok', [], 4), D('Família Kft.', [], 3), D('Barátok közt', [], 4), D('Linda', [], 3), D('Mézga család', [], 4), D('Búrlivé víno', [], 4), D('Inženýrská odysea', [], 3), D('Krtek', [], 4), D('Bolek i Lolek', [], 4), D('Tři oříšky pro Popelku', [], 3)],
    89: [D('Gajdy', [], 3), D('Cimbál', ['Cimbalom'], 3), D('Koncovka', [], 2), D('Trombita', [], 3), D('Tilinkó', [], 2), D('Duda', [], 3), D('Basy', [], 3), D('Suka biłgorajska', [], 2), D('Złóbcoki', [], 2), D('Piszczałka', [], 3), D('Lira korbowa', [], 3)],
    90: [D('Lutnia', [], 3), D('Cytra', [], 3), D('Bałałajka', [], 3), D('Sitar', [], 3), D('Bouzouki', [], 2), D('Gitara elektryczna', [], 4), D('Gitara akustyczna', [], 4), D('Klawesyn', [], 3), D('Oud', [], 2), D('Samisen', [], 2), D('Koto', [], 2), D('Mandola', [], 2)],
    100: [D('Preferans', [], 3), D('Skat', [], 3), D('Kierki', [], 4), D('Tarok', ['Taroky', 'Tarock'], 3), D('Piquet', [], 2), D('Zsírozás', [], 2), D('Sedma', [], 3), D('Bela', [], 2)],
    101: [D('Pajacyk na sznurku', [], 3), D('Drewniane puzzle', [], 3), D('Drewniane autko', [], 3), D('Miecz drewniany', [], 3), D('Domino', [], 3), D('Drewniany koń', [], 3), D('Szczudła', [], 3), D('Matrioszka', [], 2), D('Drewniana lalka', [], 3), D('Drewniane warcaby', [], 2)],
    116: [D('Mikuláš', [], 3), D('Télapó', [], 3), D('Anděl', [], 3), D('Krampusz', [], 3), D('Rózga', [], 3), D('Skarpeta', ['But'], 3), D('Wieniec adwentowy', [], 4), D('Kalendarz adwentowy', [], 4), D('Diabeł', [], 3), D('Anioł', [], 3), D('Szent Miklós', [], 3), D('Świeca adwentowa', [], 3)],
    119: [D('Kolacja sylwestrowa', [], 3), D('Bal sylwestrowy', [], 4), D('Koncert sylwestrowy', [], 3), D('Przemówienie prezydenta', [], 3), D('Lampka szampana', [], 3), D('Lencse', [], 2), D('Sałatka jarzynowa', [], 3), D('Malacsült', [], 2), D('Pezsgő', [], 3), D('Wróżby', [], 2)],
    122: [D('Arka Gdynia', [], 3), D('Widzew Łódź', [], 3), D('ŁKS Łódź', [], 3), D('Stal Mielec', [], 3), D('GKS Katowice', [], 3), D('Hutnik Kraków', [], 3), D('Olimpia Elbląg', [], 2), D('Resovia', [], 3), D('Sandecja Nowy Sącz', [], 3), D('Garbarnia Kraków', [], 2), D('FC Zbrojovka Brno', [], 3), D('FC Vítkovice', [], 2), D('Békéscsaba 1912 Előre', [], 3), D('Kaposvári Rákóczi', [], 3), D('Tatran Prešov', [], 3), D('Inter Bratislava', [], 3), D('Spartak Myjava', [], 3)],
    123: [D('Tarczyński Arena Wrocław', [], 3), D('Suzuki Arena Kielce', [], 2), D('Fortuna Arena', ['Eden Aréna'], 3), D('Doosan Arena', [], 3), D('Sinobo Stadium', [], 2), D('MOL Aréna Sóstó', [], 3), D('MOL Aréna Dunajská Streda', [], 3), D('ETO Park', [], 3), D('PGE Narodowy', ['Stadion Narodowy'], 4), D('Enea Stadion', [], 3), D('Energa Stadion', [], 2)],
    129: [D('Badminton', [], 4), D('Hokej na trawie', [], 3), D('Padel', [], 3), D('Krykiet', [], 3), D('Softball', [], 3), D('Lacrosse', [], 2), D('Polo', [], 3), D('Krokiet', [], 3), D('Racquetball', [], 2)],
    136: [D('tygrzyk paskowany', [], 3), D('omatnik', [], 2), D('krzyżak ogrodowy', [], 3), D('pająk domowy', [], 4), D('pająk łowczy', [], 2), D('pająk skoczek', [], 2)],
    161: [D('Polregio', [], 4), D('Koleje Wielkopolskie', [], 3), D('Łódzka Kolej Aglomeracyjna', ['ŁKA'], 3), D('SKM Trójmiasto', [], 3), D('Warszawska Kolej Dojazdowa', ['WKD'], 3), D('Szybka Kolej Miejska', [], 3), D('České dráhy', [], 4), D('Slovakrail', [], 3), D('GW Train Regio', [], 2), D('Arriva Polska', [], 2)],
    162: [D('Regionova', [], 3), D('CityElefant', ['Elefant'], 3), D('Railjet', [], 3), D('Taurus', [], 3), D('KISS', ['Stadler KISS'], 3), D('Bzmot', [], 3), D('Pesa Link', [], 3), D('ED250', [], 3), D('EN71', [], 3), D('EN76', [], 3), D('Regiopanter', [], 3), D('RegioShark', [], 2)],
    163: [D('Brno', ['Brünn'], 4), D('Pilzno', ['Plzeň'], 4), D('Ostrawa', ['Ostrava'], 4), D('Czeskie Budziejowice', ['České Budějovice'], 3), D('Hradec Králové', [], 3), D('Igława', ['Jihlava'], 3), D('Pardubice', [], 3), D('Opawa', ['Opava'], 3), D('Ústí nad Labem', [], 3), D('Teplice', [], 3), D('Zlín', [], 3), D('Bratysława', ['Bratislava'], 4), D('Preszów', ['Prešov'], 3), D('Żylina', ['Žilina'], 3), D('Bańska Bystrzyca', ['Banská Bystrica'], 3), D('Nitra', [], 3), D('Trenczyn', ['Trenčín'], 3), D('Debreczyn', ['Debrecen'], 3), D('Mariańskie Łaźnie', ['Mariánské Lázně'], 2)],
    164: [D('Poprad', [], 3), D('Dunajec', [], 3), D('Orawa', ['Orava'], 3), D('Słana', ['Slaná', 'Sajó'], 2)],
    165: [D('Kanał Notecki', [], 2), D('Kanał Żerański', [], 3), D('Kanał Łączański', [], 2), D('Kanał Ślesiński', [], 2), D('Baťův kanál', [], 3)],
    168: [D('Kapusta z grochem', [], 3), D('Kapusta zasmażana', [], 3), D('Székelykáposzta', [], 3), D('Töltött káposzta', [], 4), D('Kapustové halušky', [], 3), D('Zelí s klobásou', [], 3), D('Káposztaleves', [], 3), D('Kapuśniak z żeberkami', [], 3), D('Sarma', [], 2)],
    169: [D('Houskový knedlík', ['Knedlík'], 4), D('Bramborový knedlík', [], 4), D('Karlovarský knedlík', [], 3), D('Švestkové knedlíky', [], 3), D('Ovocné knedlíky', [], 3), D('Strapačky', [], 3), D('Pirohy', [], 3), D('Zemiakové halušky', [], 4), D('Nokedli', ['Galuska'], 4), D('Túrógombóc', [], 3), D('Szilvásgombóc', [], 3), D('Pyzy', [], 3), D('Uszka', [], 3), D('Pierogi z mięsem', [], 4), D('Pierogi z jagodami', [], 4), D('Kartacze', [], 2), D('Kołduny', [], 2)],
    170: [D('Komisarz Alex', [], 4), D('Kryminalni', [], 4), D('Glina', [], 4), D('07 zgłoś się', [], 4), D('Případy 1. oddělení', [], 3), D('Policie Modrava', [], 3), D('30 případů majora Zemana', [], 4), D('Kapitan Sowa na tropie', [], 2)],
    173: [D('Rajd Barbórka', ['Barbórka'], 4), D('Rajd Dolnośląski', [], 3), D('Rajd Karkonoski', [], 3), D('Rajd Warszawski', [], 3), D('Rajd Rzeszowski', [], 3), D('Rajd Krakowski', [], 3), D('Rajd Śląska', [], 3), D('Valašská rally', [], 3), D('Rally Hustopeče', [], 3), D('Rally Příbram', [], 3), D('Rally Tatry', [], 3), D('Rallye Prešov', [], 2)],
    174: [D('Magyar agár', ['Węgierski chart'], 3), D('Erdélyi kopó', [], 2), D('Vizsla', ['Węgierski pointer'], 4), D('Chart polski', [], 3), D('Chodský pes', [], 2), D('Slovenský čuvač', [], 3), D('Slovenský kopov', [], 2)],
    177: [D('Matematická olympiáda', [], 3), D('Matematický klokan', [], 3), D('Náboj', [], 3), D('Bolyai Matematika Csapatverseny', [], 3), D('Arany Dániel Matematikai Tanulóverseny', [], 3), D('Pangea', [], 2)],
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
