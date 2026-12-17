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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1706_01 – Ormanda veya çayırda toplanan bir mantar ya da yabani meyve türünü söyle.
Granice: Doğal olarak ormanda veya çayırda toplanan, yenilebilir ve iyi bilinen mantar ya da yabani meyve türleri sayılır. Bahçe meyveleri, kültür mantarları ve zehirli türler sayılmaz.
Sumnjivo: preklapanje 0.45
Odgovori: Horoz mantarı; Porcini; Kuzugöbeği 🚀; İstiridye mantarı; Büyük şemsiye mantarı; Çayır mantarı; Yaban mersini; Ahududu; Böğürtlen; Yabani çilek; Mürver 🚀

### K1801_01 – Say, ana iç saha forması ağırlıklı olarak kırmızı olan futbol kulüplerini.
Granice: Sadece AT, BE, DE, FR, NL veya TR ülkelerindeki kulüpler sayılır. Ana forma kırmızı olmalı; yalnızca ikinci forması kırmızı olanlar, milli takımlar ve ülke dışı kulüpler sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Bayern Münih; RB Leipzig; Bayer Leverkusen; Red Bull Salzburg; PSV; Feyenoord; Olympique Lyon; Standard Liège 🚀; Stade Rennais 🚀

### K1801_02 – Say, Simplon ülkelerinden bir oyuncunun oynadığı, o oyuncunun kendi ülkesi dışındaki yabancı futbol kulüplerini.
Granice: Oyuncu AT, BE, DE, FR, NL veya TR vatandaşı olmalı ve kulüp, oyuncunun vatandaş olduğu ülke dışında bir ülkede bulunmalı. Oyuncunun aynı ülkedeki kulübü sayılmaz.
Odgovori: Real Madrid; Arsenal; Bayern Münih; Barselona; Chelsea; Manchester City; Manchester United; AC Milan; Inter Milano; Juventus; Tottenham Hotspur; Werder Bremen; Fenerbahçe 🚀; Hamburger SV 🚀; VfL Wolfsburg

### K1802_01 – Söyle, Simplon bölgesindeki ülkelerden (Türkiye, Almanya, Avusturya, Belçika, Hollanda, Fransa) birinin ulusal kulüp ligi veya ulusal kulüp kupasının adını.
Granice: Yalnızca bu altı ülkenin ulusal kulüp ligleri ve ulusal kulüp kupaları ile ulusal süper kupalar sayılır; Avrupa kupaları, milli takım turnuvaları ve bölgesel ligler sayılmaz.
Odgovori: Süper Lig; Türkiye Kupası; Bundesliga; DFB-Pokal; 2. Bundesliga; ÖFB-Cup; Jupiler Pro League; KNVB Beker; Eredivisie; Ligue 1; Coupe de France; Ligue 2; Johan Cruijff Schaal 🚀; Trophée des Champions 🚀; Eerste Divisie; Challenger Pro League

### K1803_01 – Futbol taraftarlarının maçta giydiği, taşıdığı veya stada getirdiği destek eşyalarını söyle.
Granice: Sadece takımı desteklemek için kullanılan eşyalar sayılır. Genel giysiler (ör. kot pantolon, ayakkabı) ve maç bileti sayılmaz.
Odgovori: Atkı; Forma; Bayrak; Şapka; Davul; Megafon; Pankart; Yüz boyası; Rozet; Çıkartma; Sallama bayrağı; Anahtarlık; Trompet 🚀; Tuvalet kağıdı 🚀

### K1805_01 – Say bir futbol teknik direktörü veya antrenörü: Simplon ülkelerinde tanınan, bir kulüp veya milli takımı çalıştırmış gerçek bir kişi.
Granice: Yalnızca kulüp veya milli takım teknik direktörü/antrenörü olmuş kişiler sayılır; sadece oyuncu olarak tanınanlar sayılmaz.
Odgovori: Rinus Michels; Johan Cruyff; Franz Beckenbauer; Joachim Löw; Jürgen Klopp; Otto Rehhagel; Jupp Heynckes; Sepp Herberger; Helmut Schön; Udo Lattek; Berti Vogts; Erich Ribbeck; Rudi Völler; Louis van Gaal; Guus Hiddink; Dick Advocaat; Ruud Gullit; Frank Rijkaard; Arsène Wenger; Didier Deschamps; Aimé Jacquet; Raymond Domenech; Marc Wilmots 🚀; Fatih Terim; Şenol Güneş; Josef Hickersberger 🚀; Ernst Happel

### K1805_02 – Say bir defans oyuncusu veya orta saha oyuncusu: Simplon ülkelerinde tanınan, forvet veya kaleci olmayan gerçek bir futbolcu.
Granice: Yalnızca defans veya orta saha oyuncusu olarak oynamış gerçek futbolcular sayılır; forvetler ve kalecilər sayılmaz.
Odgovori: Franz Beckenbauer; Lothar Matthäus; Zinedine Zidane; Lilian Thuram; Marcel Desailly; Laurent Blanc; Michel Platini; Patrick Vieira; Claude Makélélé; Bixente Lizarazu 🚀; Didier Deschamps; Philipp Lahm; Bastian Schweinsteiger; Toni Kroos; Andreas Brehme; Matthias Sammer; Paul Breitner; Berti Vogts; Ronald Koeman; Frank Rijkaard; Johan Neeskens; Giovanni van Bronckhorst; Jaap Stam 🚀; Edgar Davids; Jan Ceulemans; Enzo Scifo; Vincent Kompany; Jan Vertonghen; Herbert Prohaska; Andreas Herzog; Emre Belözoğlu; Arda Turan; Hamit Altıntop; Tugay Kerimoğlu

### K1806_01 – Söyle bir futbolcunun topla yaptığı çalım ya da numara hareketini.
Granice: Top sürerken rakibi atlatmak için yapılan teknik hareket (çalım, dönüş, numara) zählt; şut, pas, kural, taktik ve oyuncu pozisyonları sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Makas; Marsilya dönüşü; Cruyff dönüşü; Bacak arası; Elastico; Gökkuşağı 🚀; Sombrero 🚀; Okocha dönüşü

### K1901_01 – Olimpiyat Oyunlarına ev sahipliği yapmış bir şehir söyle.
Granice: Sadece Olimpiyat Oyunlarına gerçekten ev sahipliği yapmış şehirler sayılır; ülkeler, bölgeler ve aday şehirler sayılmaz; yaz ve kış oyunları birlikte geçerlidir.
Odgovori: Paris; Berlin; Münih; Atina; Londra; Amsterdam; Los Angeles; Roma; Barselona; Tokyo; Sidney; Moskova; Pekin; Seul; Innsbruck; Garmisch-Partenkirchen; St. Moritz; Oslo; Sapporo; Vancouver; Soçi; Torino; Antwerp 🚀; Chamonix 🚀; Grenoble; Albertville

### K1903_01 – Name spor yaparken sakatlanmayı önlemek için vücuda takılan bir koruyucu ekipmanı.
Granice: Vücuda takılıp darbe, düşme veya sürtünmeye karşı koruyan ekipman; spor aleti, forma ya da ayakkabı sayılmaz.
Sumnjivo: preklapanje 0.46
Odgovori: Kask; Diz koruyucu; Dirsek koruyucu; Koruyucu eldiven; Göğüs koruyucu; Ağız koruyucu; Tibia pedi; Koruyucu gözlük; Yüz maskesi; Omuzluk; Boyun koruyucu; Kalça koruyucu; Bilek koruyucu; Boks kaskı; Sırt koruyucu; Kasık koruyucu 🚀; Kayak kaskı 🚀

### K1904_02 – Say bir yüzme yeri türü.
Granice: Yüzülebilen yer türleri (ör. deniz, göl); belirli adları olan tek tek havuzlar ve yüzme tesisleri sayılmaz.
Odgovori: Deniz; Göl; Nehir; Plaj; Havuz; Kapalı havuz; Açık havuz; Su parkı; Körfez 🚀; Koy; Gölet; Baraj gölü; Lagün; Kaplıca 🚀; Kanal

### K1905_01 – Kumda veya plajda oynanan bir top sporunun adını söyle.
Granice: Oyun topla oynanmalı ve kumda ya da plajda oynanabilmeli; raketle oynanan sporlar (ör. plaj tenisi) sayılmaz.
Sumnjivo: malo odgovora (6)
Odgovori: Plaj voleybolu; Plaj futbolu; Plaj hentbolu; Plaj ragbisi; Futvoli 🚀; Plaj kriketi 🚀

### K1906_02 – Söyle bir motosiklet yarışçısı (yol veya pist yarışlarında, örneğin MotoGP, Superbike ve Moto2/Moto3 gibi)
Granice: Gerçek motosiklet yarış sürücüleri sayılır; bisiklet, araba ve motokros sürücüleri sayılmaz.
Odgovori: Valentino Rossi; Marc Márquez; Giacomo Agostini; Jorge Lorenzo; Fabio Quartararo; Ángel Nieto; Casey Stoner; Mick Doohan; Barry Sheene; Mike Hailwood; Kenny Roberts; Nicky Hayden; Toprak Razgatlıoğlu; Kenan Sofuoğlu; Dani Pedrosa; Max Biaggi; Marco Simoncelli; Johann Zarco; Wayne Rainey; Freddie Spencer; Eddie Lawson; Loris Capirossi; Andrea Dovizioso; Sylvain Guintoli; Stefan Bradl; Jonas Folger; Sandro Cortese 🚀; Ernst Degner 🚀

### K2001_01 – Nehirlerde, göllerde ve denizlerde yaşayan bir yabani balık türünün adını söyle.
Granice: Sadece doğada yaşayan balık türleri sayılır; akvaryum balıkları sayılmaz.
Odgovori: Alabalık; Sazan; Levrek; Hamsi; Yılan balığı 🚀; Yayın balığı 🚀; Morina; Uskumru; Somon; Turna balığı; Sudak; Sardalya; Çipura; Mersin balığı

### K2003_01 – Göl, gölet veya nehirlerde yaşayan bir su kuşu adını söyle.
Granice: Tatlı suda yaşayan ya da tatlı suda beslenen su kuşları sayılır; yalnızca deniz kıyısına özgü kuşlar ve kafeste tutulan kuşlar sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Ördek; Kuğu; Kaz; Balıkçıl; Karabatak; Turna; Batağan; Sakarmeke 🚀; Dalmaçya pelikanı 🚀

### K2003_02 – Doğada yaşayan, parlak renkleri olan bir kuş adını söyle.
Granice: Vahşi doğada yaşayan kuşlar sayılır; kafeste, evde veya hayvanat bahçesinde tutulan kuşlar sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Yalıçapkını; İbibik; Saka; Mavi baştankara; İspinoz; Arıkuşu 🚀; Sarıasma 🚀; Yeşil ağaçkakan

### K2004_01 – Name bir hayvanat bahçesinde görülebilen bir maymun veya insansı maymun türünü.
Granice: Tür adı sayılır (ör. şempanze, goril, makak), cins veya ailenin genel adı değil. Lemurlar ve soyu tükenmiş türler sayılmaz.
Odgovori: Şempanze; Goril; Orangutan; Bonobo; Gibbon; Makak; Japon makağı 🚀; Berber makağı 🚀; Kapuçin maymunu; Babun; Mandril; Hanuman langur; Örümcek maymun; Sincap maymunu; Tamarin; Marmoset; Ulumaymun; Mangabey; Colobus; Gelada; Mona maymunu

### K2005_01 – Avrupa'da yaygın bir kelebek veya güve türünü söyle.
Granice: Sadece belirli bir kelebek veya güve türünün adı sayılır; genel "kelebek" veya "güve" sözcükleri ve böcek grupları sayılmaz.
Sumnjivo: malo odgovora (7)
Odgovori: Lahana Kelebeği; Atkuyruklu Kelebek; Amiral Kelebeği; Tavus Kelebeği; Limon Kelebeği 🚀; Ölüm Kafası Güvesi 🚀; İpek Böceği

### K2006_01 – Bölgede bilinen bir at veya midilli ırkını söyle.
Granice: Herhangi bir at veya midilli ırkı, bölgedeki ülkelerden biri olabilir. At rengi, tek bir atın adı ve binicilik türü sayılmaz.
Odgovori: Lipizzaner; Friesian; İngiliz safkan; Arap atı; Haflinger; Hannoveraner; Percheron; Noriker; Holsteiner; Trakehner; Oldenburger; Selle Français; Brabant; Ardennes atı; Camargue atı 🚀; Dülmen midillisi 🚀; Westfalen; Gelderlander; Hollanda sıcakkanlı atı; Anglo-Arap; Yılkı atı

### K2101_01 – Simplon bölgesinde meyve veren bir ağaç türünü söyle.
Granice: Sadece yenilebilir meyve veren ağaçlar sayılır. Çalılar (ahududu, böğürtlen) ve kuruyemiş ağaçları (ceviz, fındık, kestane) sayılmaz.
Sumnjivo: preklapanje 0.47
Odgovori: Elma; Armut; Kiraz; Erik; Şeftali; Kayısı; Vişne; İncir; Ayva; Dut; Trabzon hurması 🚀; Muşmula 🚀; Mirabelle; Portakal; Limon