# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Simplon" (countries: AT, BE, DE, FR, NL, TR). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Türkçe.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2102_01 – Tarlalarda, yol kenarlarında veya bahçelerde kendiliğinden biten bir yabani bitki söyle.
Granice: Ekilen ürünler, sebzeler ve süs bitkileri sayılmaz. Çayır ve dağ çiçekleri de sayılmaz; yalnızca tarla, yol kenarı veya bahçede kendiliğinden yetişen yabani bitkiler geçerli.
Sumnjivo: malo odgovora (9)
Odgovori: Karahindiba; Isırgan otu; Ebegümeci; Ayrık otu; Eşek dikeni; Yabani hardal; Pıtrak 🚀; Çobanpüskülü 🚀; Yabani turp

### K2104_01 – Name bir kaktüs ya da sukulent (su depolayan, etli yapraklı ya da gövdeli) bitki türü.
Granice: Cins adı ya da yaygın Türkçe adı geçerli; tek başına „kaktüs“ veya „sukulent“ sözcüğü sayılmaz.
Odgovori: Aloe vera; Opuntia; Jade bitkisi; Haworthia; Echeveria; Sansevieria; Kalanchoe; Agave; Altın fıçı kaktüsü; Mammillaria; Sedum; Sütleğen; Lithops 🚀; Senecio rowleyanus 🚀

### K2106_02 – Bahçede çit olarak ya da süs bitkisi olarak dikilen bir çalının adını söyle.
Granice: Sayılır: çit oluşturan ya da bahçe ve balkonda süs olarak dikilen çalılar. Sayılmaz: gövdesi tek ve belirgin olan ağaçlar, yenen meyveler veren bitkiler ve otsu bitkiler.
Sumnjivo: preklapanje 0.40
Odgovori: Gül; Şimşir; Leylak; Ortanca; Lavanta; Yasemin; Forsitya; Alıç; Kartopu 🚀; Ateş dikeni 🚀

### K2202_01 – Name bir gök bilimciyi veya uzay yolcusunu.
Granice: Kişi, Simplon ülkelerinden (AT, BE, DE, FR, NL, TR) birinde doğmuş olmalı ya da orada uzun süre çalışmış olmalı; kurgusal karakterler ve diğer bölgelerde ünlü olup bu ülkelerde çalışmamış kişiler sayılmaz.
Odgovori: Johannes Kepler; Christiaan Huygens; Wernher von Braun; Sigmund Jähn; Alexander Gerst; Frank De Winne; Wubbo Ockels 🚀; Jean-Loup Chrétien; Urbain Le Verrier; Charles Messier; Jan Oort; Gerard Kuiper; Franz Viehböck; Hermann Oberth 🚀; Tuva Atasever; Alper Gezeravcı; Ali Kuşçu; Takiyüddin

### K2203_01 – Okul fiziğinde öğretilen, adı verilmiş bir yasa, ilke ya da etkiyi söyle.
Granice: Fizik dersinde geçen adlı yasa, ilke veya olgu sayılır. Birim adları, tek başına genel kavramlar (kuvvet, enerji, hız) ve kimya ya da biyoloji yasaları sayılmaz.
Odgovori: Ohm yasası; Arşimet ilkesi; Newton'un hareket yasaları; Einstein'ın kütle-enerji denkliği; Doppler etkisi; Hooke yasası; Pascal ilkesi; Snell yasası; Coulomb yasası; Faraday yasası; Lenz yasası 🚀; Boyle yasası; Gay-Lussac yasası; Dalton yasası; Bernoulli ilkesi; Venturi etkisi; Kirchhoff yasaları; Heisenberg belirsizlik ilkesi; Fotoelektrik etki; Compton etkisi; Hall etkisi; Lorentz kuvveti; Ampère yasası; Kepler yasaları; Brown hareketi; Coriolis etkisi; Magnus etkisi 🚀; Stefan-Boltzmann yasası; Wien yer değiştirme yasası; Joule etkisi; Seebeck etkisi; Peltier etkisi; Zeeman etkisi; Tyndall etkisi; Galileo'nun görelilik ilkesi; Foucault sarkacı; Pauli dışlama ilkesi

### K2204_01 – Name bir Nobel ödülü sahibini (ad soyad).
Granice: Sadece ödül almış kişi sayılır (ödül kategorisi, ülke, kurum veya ödülün kendisi sayılmaz); soyadı tek başına yeterli değildir, ama bilinen kısa ad (ör. Einstein) kabul edilir.
Odgovori: Albert Einstein; Marie Curie; Wilhelm Röntgen; Orhan Pamuk; Ernest Hemingway; Pierre Curie; Max Planck; Werner Heisenberg; Erwin Schrödinger; Robert Koch; Thomas Mann; Hermann Hesse; Albert Camus; Günter Grass; Willy Brandt; Henry Kissinger; Guglielmo Marconi; Aziz Sancar; Henri Becquerel; Wolfgang Pauli; Elfriede Jelinek; Peter Handke; Heinrich Böll; Hendrik Lorentz; Heike Kamerlingh Onnes; Maurice Maeterlinck; Karl Landsteiner; Otto Hahn; Paul Ehrlich; Henry Dunant; Bertha von Suttner; Enrico Fermi; Willem Einthoven 🚀; Ludwig Quidde 🚀; Louis de Broglie; Frédéric Joliot-Curie; Carl von Ossietzky; Gerhard Domagk; Konrad Lorenz; Karl von Frisch; Ilya Prigogine; Hans Fischer; Stefan Hell; Harald zur Hausen; Bert Sakmann; Erwin Neher; Eric Kandel; Gerhard Ertl

### K2205_01 – Bölgede akıllarda kalmış bir doğal afeti söyleyin.
Granice: Adlandırılmış bir olay (ör. 1999 Marmara depremi) ya da bir afet türü (ör. deprem) sayılır. Fırtınalar ve rüzgârlar sayılmaz; yalnızca bölge ülkelerindeki olaylar geçerlidir.
Odgovori: Deprem; Sel; 2023 Kahramanmaraş depremi; 1999 Marmara depremi; Çığ; Orman yangını; Heyelan; Kuraklık; 2002 Elbe seli; 1953 Hollanda sel felaketi; Sıcak hava dalgası; 1939 Erzincan depremi; 2021 Ahr seli 🚀; 2003 Avrupa sıcak dalgası 🚀

### K2205_02 – Simplon bölgesinde adı bilinen bir rüzgâr ya da fırtınayı söyleyin.
Granice: Bölgesel rüzgâr adları ya da bölgede bilinen adlandırılmış fırtınalar (ör. Föhn, Lothar) sayılır. Bölge dışındaki rüzgârlar (ör. Bora) sayılmaz.
Odgovori: Föhn; Mistral; Kyrill; Bise; Lodos; Scirocco; Lothar; Xynthia; Tramontane; Poyraz; Xaver; Ciara; Karayel 🚀; Friederike 🚀

### K2206_01 – Düz bir yüzeyde çizilebilen bir geometrik şekil adı söyle.
Granice: Sadece iki boyutlu şekiller (düz çizimler); küp, küre gibi üç boyutlu cisimler ve diğer matematik kavramları sayılmaz.
Odgovori: Daire; Kare; Üçgen; Dikdörtgen; Yıldız; Oval; Dörtgen; Kalp 🚀; Altıgen; Beşgen; Sekizgen; Eşkenar dörtgen; Paralelkenar; Yamuk; Uçurtma; Hilal 🚀; Eşkenar üçgen; Çokgen; Yedigen; Dokuzgen

### K2301_01 – Söyle bir kraliyet rütbesi ya da soylu unvanı (hükümdar aile veya asalet sınıfından).
Granice: Sayılır: Avusturya, Belçika, Almanya, Fransa ve Hollanda'da kullanılan kraliyet ya da soylu unvanları, dilden bağımsız. Sayılmaz: kişi adları, hanedan adları, ülke adları ve devlet görevleri (ör. başbakan).
Odgovori: Kral; Kraliçe; Prens; Prenses; Kont; Dük; Düşes; Baron; Markiz; Vikont 🚀; Arşidük 🚀

### K2302_01 – Name bir ev veya iş aleti olarak kullanılan, birkaç yüzyıl önceki ve bugün bölgedeki müzelerde sergilenen bir nesneyi.
Granice: Ev ve iş yerinde kullanılan günlük eşyalar ve aletler, en az yaklaşık 100 yıl önce üretilmiş olmalı; sanat eserleri, silahlar, paralar ve giysiler sayılmaz.
Odgovori: Kömürlü ütü; Çamaşır tahtası; Yayık 🚀; El değirmeni; Havan; Kum saati; Leğen; Testi; Şamdan; Gaz lambası; Çıkrık; Dokuma tezgâhı; Kıyma makinesi; Ayakkabı kalıbı 🚀; Çeyiz sandığı; Tarak (yün tarama aleti)

### K2303_01 – Name eine Art von Amt oder Dienststelle, bei der Bürger persönlich ihre Angelegenheiten erledigen.
Granice: Gemeint sind Ämter und Behörden, die Anliegen von Bürgern bearbeiten (z. B. Meldewesen, Steuern, Pass, Arbeit). Nicht gemeint sind Ministerien selbst, Banken und private Firmen.
Sumnjivo: malo odgovora (8)
Odgovori: Belediye; Vergi Dairesi; Nüfus Dairesi; Polis Karakolu; İş Kurumu; Pasaport Dairesi; Evlendirme Dairesi 🚀; Noter 🚀

### K2304_01 – Name tarihte gerçekten yaşamış, bölgenin en az iki ülkesinde (Avusturya, Belçika, Almanya, Fransa, Hollanda, Türkiye) tanınan bir aziz, dinî reformcu ya da dinî önder. Sayılmaz: efsanevi veya kurgusal figürler, yaşayan din adamları ve yalnızca tek bir ülkede bilinen isimler.
Granice: 
Odgovori: Aziz Nikolaos; Aziz Pavlus; Aziz Petrus; Martin Luther; Jean Calvin; Assisili Aziz Fransuva; Aziz Augustinus; Aziz Martin; Jeanne d'Arc; Aziz Benedikt; Aziz İgnatius; Dietrich Bonhoeffer; Mevlana Celaleddin Rumi; II. Yuhanna Pavlus; Aziz Antonius; Bingenli Hildegard; Philipp Melanchthon; Aziz Bonifatius; Aziz Willibrord 🚀; Menno Simons 🚀; Aziz Hubertus; Thomas Müntzer; Aziz Leopold; Aziz Johannes Nepomuk

### K2305_01 – Söyleyin antik mitolojilerden bir tanrı veya tanrıça adı.
Granice: Antik Yunan, Roma, Nors, Mısır veya başka bir antik kültürün tanrısı ya da tanrıçası. Kahramanlar, yarı tanrılar, modern figürler ve sadece edebiyatta geçen yaratıklar sayılmaz.
Odgovori: Zeus; Hera; Athena; Apollon; Artemis; Afrodit; Ares; Hermes; Poseidon; Hades; Demeter; Dionysos; Hefaistos; Hestia; Persephone; Gaia; Kronos; Eros; Nike; Jüpiter; Juno; Minerva; Venüs; Mars; Merkür; Neptün; Pluto; Diana; Vesta; Ceres; Bakkus; Vulkan; Saturn; Janus 🚀; Odin; Thor; Loki; Freya; Frigg; Baldr; Tyr; Freyr; Heimdall; Hel; Njörd; İdun; Ra; Osiris; İsis; Horus; Set; Anubis; Ptah; Thot; Hathor; Bastet; Amon; Sobek; Nut; Geb; Maat; Aton; Enlil; Marduk; İştar; Anu; Ahura Mazda; Mitra; Kibele 🚀; Teşub; Baal

### K2305_02 – Söyleyin arkeolojik kazılarda bulunan bir buluntu.
Granice: Kazılarda çıkarılmış taşınabilir eşya (seramik, sikke, alet, takı, yazılı tablet vb.). Binalar, kentler, tapınaklar, mezar odaları ve yer altı yapıları sayılmaz.
Odgovori: Sikke; Çömlek; Amfora; Heykelcik; Mühür 🚀; Çivi yazılı tablet; Papirüs; Mozaik parçası; Bronz alet; Taş balta; Obsidyen bıçak; Ok ucu; Mızrak ucu; Kılıç; Takı; Altın maske; Bronz ayna; Yağ lambası; Cam kap; Kemik flüt 🚀; Oyun taşı; Kemik iğne; Bronz heykel; Taş kandil; Kadeh

### K2306_01 – Name ein Spielzeug, Spiel oder einen Kindertrend, der seit 1960 in mehreren Ländern dieser Region bei Kindern beliebt war.
Granice: Spielzeug, Spiele und Kindermoden seit 1960; muss in mehreren Ländern der Region bekannt gewesen sein; keine Erwachsenen-Hobbys, Filme und Zeichentrickserien.
Odgovori: Lego; Barbie; Rubik Küp; Tamagotchi 🚀; Pokémon-Karten; Hula-Hoop; Playmobil; Uno; Panini-Sammelbilder; Game Boy; Furby; Kettcar 🚀; Yo-Yo; Fidget Spinner; Loom-Bänder; Silly Bandz; Schleich-Tiere

### K2401_01 – Name bir filozof veya düşünür.
Granice: Herhangi bir dönemden ve ülkeden filozof, deneme yazarı ya da düşünür. Sadece roman, şiir veya oyun yazarları sayılmaz.
Odgovori: Platon; Aristoteles; Sokrates; Konfüçyüs; Seneca; Epikür; Descartes; Pascal; Montaigne; Hobbes; Locke; Hume; Spinoza; Leibniz; Voltaire; Rousseau; Montesquieu; Diderot; Kant; Hegel; Schopenhauer; Kierkegaard; Marx; Nietzsche; Bergson; Heidegger; Husserl; Sartre; Simone de Beauvoir; Camus; Wittgenstein; Adorno; Habermas; Arendt; Foucault; Derrida; Russell; Popper; Mill; Bacon; Lessing; Erasmus 🚀; Ziya Gökalp 🚀; Farabi; İbn Sina; Gazali; İbn Rüşd

### K2401_02 – Name bir şair.
Granice: Herhangi bir ülkeden ve dönemden, şiir yazmış kişi. Sadece romancı, oyun yazarı veya deneme yazarı olanlar sayılmaz.
Odgovori: Goethe; Schiller; Heine; Rilke; Hölderlin; Novalis; Eichendorff; Mörike; Trakl; Celan; Bachmann; Vondel; Marsman; Gezelle 🚀; Verhaeren; Claus; Baudelaire; Rimbaud; Verlaine; Mallarmé; Hugo; Lamartine; Apollinaire; Éluard; Prévert; Shakespeare; Dante; Petrarca; Homeros; Sapfo; Ovidius; Neruda; Lorca; Pessoa; Mevlana; Yunus Emre; Nazım Hikmet; Orhan Veli; Attila İlhan; Ahmet Haşim; Tevfik Fikret; Mehmet Akif Ersoy; Necip Fazıl Kısakürek; Cahit Sıtkı Tarancı; Ahmet Hamdi Tanpınar; Fazıl Hüsnü Dağlarca; Fuzuli; Karacaoğlan 🚀

### K2402_01 – Say, bölgedeki şehir veya bölgeler için yaygın bilinen gayriresmi lakapları.
Granice: Yalnızca yaygın bilinen gayriresmi lakaplar; resmi adlar, kısaltmalar ve spor kulübü lakapları sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Işıklar Şehri; Mainhattan 🚀; Spree-Atina; Kohlenpott; Kölle; Mokum 🚀; Walzerstadt; Cité Ardente; Belle Endormie

### K2402_02 – Say, Simplon bölgesinde konuşulan yerel lehçeleri veya azınlık dillerini.
Granice: Yalnızca bölgede konuşulan, adı verilen yerel lehçeler veya azınlık dilleri; ulusal standart diller (Almanca, Fransızca, Hollandaca, Türkçe) sayılmaz.
Odgovori: Bavyera lehçesi; Alemanca; Plattdeutsch; Kölsch 🚀; Wienerisch; Frizce; Limburgca; Valonca; Pikardça; Alzasça; Kürtçe; Romanca; Sorbca 🚀; Danca (Südschleswig); Bretonca