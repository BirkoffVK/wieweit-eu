# TR: pregled 14. 12. 2026 – VAN: pitanja samo o DACH/Fr/NL/B (nisu turska), vezana uz turski jezik, male zatvorene skupove i duplikate; dopune kratkih listi; njemački tekstovi granica prevedeni na turski.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [1, 2, 6, 18, 82, 91, 106, 115, 116, 117, 118, 127, 161, 162, 163, 173, 175, 177, 179, 180, 181]
FRAGE = {
    164: "İstanbul'da bir metro, tramvay, Marmaray veya füniküler durağının adını söyle.",
    165: "Türkiye'deki bir nehrin adını söyle.",
}
GRENZEN = {
    164: "Yalnızca İstanbul'daki metro, tramvay, Marmaray veya füniküler durakları sayılır; otobüs durakları ve vapur iskeleleri sayılmaz.",
    165: "Tek bir nehir; Türkiye'de doğan veya Türkiye'den geçen bir nehir olmalı.",
    170: "Tek bir dizi adı; Türkiye'de çekilmiş veya yayınlanmış bir polis ya da suç dizisi olmalı.",
    172: "Tek bir kişi; Türk kökenli olmalı ve Almanya, Fransa, Hollanda, Avusturya veya Belçika'da film, dizi ya da tiyatroda tanınmış olmalı.",
}
IZBACI = {}
DOPUNA = {
    85: [('Riziko', [], 4), ('Var mısın Yok musun?', ['Var mısın Yok musun'], 4), ('Kim 500 Bin İster?', ['Kim 500 Bin İster'], 3)],
    87: [('Süper Baba', [], 4), ('Avrupa Yakası', [], 5), ('Muhteşem Yüzyıl', [], 5), ('Yaprak Dökümü', [], 4),
         ('Leyla ile Mecnun', [], 4), ('Çocuklar Duymasın', [], 4), ('Ezel', [], 4), ('Hanımın Çiftliği', [], 3),
         ('Gümüş', [], 4), ('Aşk-ı Memnu', [], 4), ('Kızılcık Şerbeti', [], 4), ('Mahallenin Muhtarları', [], 3)],
    95: [('Hasan Ferit Alnar', [], 2), ('Nevit Kodallı', [], 2), ('İlhan Usmanbaş', [], 2), ('İlhan Mimaroğlu', [], 2),
         ('Ferit Tüzün', [], 2), ('Mithat Fenmen', [], 1), ('Muammer Sun', [], 2)],
    100: [('Whist', [], 2), ('Doppelkopf', [], 2), ('Schafkopf', [], 2)],
    120: [('çeyiz', ['çeyiz hazırlama'], 4), ('söz kesme', ['söz'], 4), ('gelin hamamı', [], 3), ('para takma', ['altın takma'], 4),
          ('davul zurna', [], 3), ('bindallı', [], 2), ('damat traşı', ['damat tıraşı'], 3), ('gelin çıkarma', [], 2)],
    124: [('Hasan Şaş', [], 4), ('İlhan Mansız', [], 4), ('Emre Aşık', [], 3), ('Ergün Penbe', [], 3), ('Okan Buruk', [], 3),
          ('Ümit Davala', [], 3), ('Yıldıray Baştürk', [], 3), ('Arif Erdem', [], 3), ('Bülent Korkmaz', [], 3),
          ('Hakan Ünsal', [], 3), ('Manuel Neuer', [], 4), ('Thomas Müller', [], 4), ('Zinedine Zidane', [], 5),
          ('Kylian Mbappé', [], 5), ('Johan Cruyff', [], 4), ('Franz Beckenbauer', [], 4), ('Lothar Matthäus', [], 4),
          ('Eden Hazard', [], 4), ('Robin van Persie', [], 4), ('Arjen Robben', [], 4), ('Dennis Bergkamp', [], 4),
          ('İlkay Gündoğan', ['Gündoğan'], 4)],
    131: [('Kangal', ['Kangal köpeği'], 5), ('Anadolu Çoban Köpeği', [], 5), ('Akbaş', [], 4), ('Briard', [], 2),
          ('Beauceron', [], 2), ('Bouvier des Flandres', [], 2), ('Groenendael', [], 1), ('Tervuren', [], 1)],
    133: [('Doğan', [], 3), ('Çaylak', [], 3), ('Kara akbaba', [], 3), ('Sakallı akbaba', [], 3), ('Balaban', [], 2),
          ('Yılan kartalı', [], 2), ('Gökdoğan', [], 2), ('Ak kuyruklu kartal', [], 2), ('Kızıl şahin', [], 2),
          ('Küçük kerkenez', [], 2), ('Şahin', [], 4)],
    141: [('Porçini', ['Porcini', 'Cep mantarı'], 3), ('Parasol mantarı', [], 2), ('Trüf mantarı', ['Trüf'], 3)],
    170: [('Poyraz Karayel', [], 4), ('Deli Yürek', [], 4), ('Eşkıya Dünyaya Hükümdar Olmaz', [], 4), ('Hakan: Muhafız', [], 3)],
    172: [('Birol Ünel', [], 3), ('Mehmet Kurtuluş', [], 3), ('Idil Üner', [], 3), ('Nursel Köse', [], 2), ('Hilmi Sözer', [], 2)],
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
