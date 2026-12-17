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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0203_01 – Söyle: Avrupa dışındaki bağımsız bir ülkenin başkenti.
Granice: Yalnızca Avrupa dışındaki bağımsız ülkelerin başkentleri; eyalet merkezleri ve büyük şehirler (ör. New York, Istanbul) sayılmaz. Avrupa ülkelerinin başkentleri ve Türkiye'nin başkenti (Ankara) sayılmaz.
Odgovori: Washington; Tokyo; Pekin; Kahire; Yeni Delhi; Ottawa; Seul; Bangkok; Buenos Aires; Meksiko; Singapur; Cakarta; Tahran; Bağdat; Riyad; Hanoi; Manila; Lima; Santiago; Bogota; Havana; Rabat; Tunus; Cezayir; Nairobi; Kabil; Doha; Abu Dabi; Brasilia; Ulan Batur 🚀; Dodoma 🚀

### K0301_01 – Name bir trafik işareti veya yol çizgisi (anlamıyla ya da yaygın adıyla).
Granice: Sürücülerin yollarda gördüğü her trafik levhası veya yol çizgisi sayılır; sürücüye yönelik ışıklı sinyaller ve araç üzerindeki işaretler sayılmaz.
Odgovori: Dur levhası; Hız sınırı levhası; Yaya geçidi; Yol ver levhası; Tek yön levhası; Girilmez levhası; Kesik beyaz çizgi; Park yasağı levhası 🚀; Sürekli çizgi; Otoyol levhası; Dönel kavşak levhası; Dur çizgisi; Yol çalışması levhası; Bisiklet yolu levhası; Öncelikli yol levhası 🚀

### K0301_02 – Name bilinen bir karayolu tüneli.
Granice: Yalnızca otomobil ve kamyonların geçtiği karayolu tünelleri sayılır (dağ, deniz altı ve nehir altı tünelleri dahil); demiryolu tünelleri ve yaya tünelleri sayılmaz.
Odgovori: Manş Tüneli; Elbe Tüneli; Avrasya Tüneli; Mont Blanc Tüneli 🚀; Arlberg Tüneli; Bolu Tüneli; Fréjus Tüneli; Kennedy Tüneli; Tauern Tüneli; Karawanken Tüneli; Westerschelde Tüneli; IJ Tüneli 🚀

### K0302_01 – Söyleyin: Trenlerde veya istasyonlarda çalışan bir demiryolu görevinin adı.
Granice: Sadece demiryolu işletmesinde tren veya istasyonda çalışan görevler sayılır. Ofis, fabrika ve tren dışı şirket görevleri sayılmaz.
Odgovori: Makinist; Kondüktör; İstasyon şefi; Sinyalci 🚀; Vagon restoran garsonu 🚀; Peron görevlisi; Trafik dispeçeri; Yolcu bilgi görevlisi; Ray bakım işçisi; Vagon temizlikçisi

### K0302_02 – Söyleyin: Dağlarda veya manzaralı bölgelerde turistlerin sık bindiği, adı olan bir demiryolu hattı.
Granice: Sadece adı bilinen manzaralı, dişli veya tarihi hatlar sayılır (Avusturya, Almanya, Fransa). Sıradan şehir tramvayları ve metrolar sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Semmeringbahn; Zugspitzbahn; Schafbergbahn; Brockenbahn 🚀; Mariazellerbahn 🚀; Train Jaune; Montenvers Zahnradbahn; Zillertalbahn; Wendelsteinbahn

### K0303_01 – Name bir otomobil parçasını (araç içinde veya dışında).
Granice: Her araç parçası ve donanımı sayılır, iç ya da dış. Yakıt, yağ ve araca sonradan takılmayan eşyalar sayılmaz.
Odgovori: direksiyon; far; lastik; fren; silecek; ayna; kapı; cam; ön cam; arka cam; tampon; kaput; bagaj kapağı; egzoz; amortisör; jant; motor; şanzıman; debriyaj; koltuk; emniyet kemeri; gösterge paneli; klima; radyatör; akü; yakıt deposu; korna; sinyal lambası; stop lambası; kapı kolu; gaz pedalı; fren pedalı; vites kolu; fren diski; hava filtresi; güneşlik; torpido gözü 🚀; kül tablası 🚀; sigara çakmağı

### K0303_02 – Name bir trafik ihlalini veya sürüş hatasını, bunun yüzünden sürücü ceza alabilir ya da durdurulabilir.
Granice: Yalnızca sürücünün yaptığı ve cezaya ya da durdurulmaya yol açabilen ihlaller sayılır. Kaza sonucu oluşan zararlar ve araç arızaları sayılmaz.
Odgovori: hız sınırını aşmak; kırmızı ışıkta geçmek; emniyet kemeri takmamamak; sürüş sırasında telefon kullanmak; alkollü araç kullanmak; ehliyetsiz araç kullanmak; yasak yerde park etmek; sinyal vermeden dönmek; şerit ihlali; ters yönde sürmek; önündeki araca çok yakın sürmek; yaya geçidinde yayaya yol vermemek; geçiş üstünlüğü kuralını ihlal etmek; muayenesi geçmiş araçla sürmek; trafik sigortası olmadan araç kullanmak; motosiklette kask takmamak; çocuğu uygun koltukta taşımamak; kaldırım üzerinde park etmek 🚀; araç camına koyu film yapıştırmak 🚀

### K0304_01 – Simplon bölgesine ya da bölge içinde uçuş yapan bir havayolu şirketini söyle.
Granice: Şirket, AT, BE, DE, FR, NL veya TR'ye ya da bu ülkeler arasında düzenli uçuş yapmalı; havalimanı, ittifak veya kod paylaşımı adı sayılmaz.
Odgovori: Türk Hava Yolları; Pegasus; Lufthansa; Air France; KLM; Austrian Airlines; Brussels Airlines; Eurowings; Condor; easyJet; Ryanair; Qatar Airways; Emirates; Transavia; TUIfly; Wizz Air; AJet; SunExpress 🚀; Corendon Airlines 🚀

### K0305_01 – Halkın kullanabileceği bir füniküler veya teleferik hattı bulunan bir şehrin ya da kasabanın adını söyle.
Granice: Yalnızca şehir veya kasaba sayılır, durak veya hat adı sayılmaz. Hattın halka açık ve düzenli işletmede olması gerekir; müzeler, turistik tekil atraksiyonlar veya kapalı özel tesisler sayılmaz.
Sumnjivo: preklapanje 0.45
Odgovori: Innsbruck; Salzburg; Bregenz; Lyon; Grenoble; Stuttgart; Dresden; Koblenz 🚀; Rüdesheim am Rhein 🚀; Bursa; İstanbul

### K0306_01 – Name bir geminin bir parçasını.
Granice: Geminin içinde ya da dışında olan her parça sayılır (gövde, güverte, direk, dümen, baca vb.). Gemi türleri (feribot, yat), limanlar, köprüler ve bunların parçaları olmayan şeyler sayılmaz.
Odgovori: Pruva; Kıç; Güverte; Gövde; Dümen; Direk; Omurga; Çapa; Pervane; Baca; Yelken; Sancak; İskele; Borda 🚀; Kamara; Ambar; Makine dairesi; Vinç; Çapa zinciri; Bilge; Lumbuz 🚀

### K0401_01 – Söyle, baraj yapılarak oluşturulmuş yapay bir göl (baraj gölü) adını.
Granice: Yalnızca bir baraj ile yapay olarak oluşturulmuş göller sayılır; doğal göller sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Edersee; Atatürk Baraj Gölü; Möhnesee; Serre-Ponçon Gölü; Keban Baraj Gölü; Gepatsch-Stausee; Lac du Der 🚀; Bütgenbach Gölü 🚀

### K0402_02 – Name eine natürliche Schlucht, einen Canyon oder eine Höhle (Türkçe: doğal kanyon, vadi, boğaz veya mağara), die Touristen besuchen (Simplon ülkelerinden herhangi biri).
Granice: Nur natürlich entstandene, benannte Schluchten, Canyons und Höhlen zählen; Tunnel, Minen, Steinbrüche und künstliche Bauwerke zählen nicht.
Odgovori: Verdon Kanyonu; Köprülü Kanyon; Saklıkent Kanyonu; Han Mağaraları; Padirac Uçurumu; Eisriesenwelt 🚀; Höllentalklamm; Partnachklamm; Breitachklamm; Liechtensteinklamm; Ardèche Kanyonu; Tarn Kanyonu; Dim Mağarası; Remouchamps Mağarası; Hotton Mağarası; Hermannshöhle; Dachstein-Mamut Mağarası; Ihlara Vadisi 🚀; Damlataş Mağarası; Altınbeşik Mağarası; Armand Mağarası

### K0403_01 – Ege, Akdeniz, Atlantik, Kuzey Denizi, Baltık Denizi veya büyük bir gölde, tatil yeri olarak bilinen bir ada söyle.
Granice: Yalnızca AT, BE, DE, FR, NL veya TR'deki adalar sayılır. Tatil yeri olarak bilinmeyen adalar, yarımadalar ve küçük göl adaları sayılmaz.
Odgovori: Sylt; Rügen; Korsika; Usedom; Texel; Helgoland; Föhr; Norderney; Borkum; İle de Ré; Oléron; Bozcaada; Büyükada; Gökçeada 🚀; Juist; Terschelling; Ameland; Vlieland; Porquerolles; Reichenau; Mainau 🚀; Herreninsel

### K0403_02 – Adını bildiğin bir yarımada veya burun söyle.
Granice: Adı olan yarımadalar, burunlar ve kıyı çıkıntıları sayılır; yalnızca AT, BE, DE, FR, NL veya TR'deki yerler geçerlidir. Adalar sayılmaz.
Odgovori: Bretanya Yarımadası; Gelibolu Yarımadası; Bodrum Yarımadası; Datça Yarımadası; Cotentin Yarımadası; Quiberon Yarımadası; Gris-Nez Burnu 🚀; Cap Ferret; Pointe du Raz; Giens Yarımadası; Karaburun Yarımadası; Kapıdağ Yarımadası; Sinop Burnu; Anamur Burnu; Crozon Yarımadası; Blanc-Nez Burnu; La Hague Burnu; Cap Fréhel; Eiderstedt Yarımadası; Darß Yarımadası 🚀; Zingst Yarımadası; Mönchgut Yarımadası

### K0404_01 – Adı olan bir vadi veya nehir vadisi söyle.
Granice: Sadece adı olan vadiler ve nehir vadileri sayılır; bütün bölgeler ve dağ sıraları sayılmaz.
Odgovori: Ren Vadisi; Tuna Vadisi; Mosel Vadisi; Loire Vadisi; Rhône Vadisi; Meuse Vadisi; Ruhr Vadisi; Seine Vadisi; Ötztal; Zillertal; Inn Vadisi; Lahn Vadisi; Ahr Vadisi; Wachau 🚀; Ihlara Vadisi 🚀

### K0404_02 – Adı olan büyük bir orman, ormanlık alan veya orman bölgesi söyle.
Granice: Sadece adı olan büyük ormanlar, ormanlık alanlar ve orman bölgeleri sayılır; tek ağaçlar ve parklar sayılmaz.
Odgovori: Schwarzwald; Ardennen; Bayerischer Wald; Wienerwald; Fontainebleau Ormanı; Pfälzerwald; Teutoburger Wald; Thüringer Wald; Spessart; Schönbuch; Reichswald; Soignes Ormanı; Belgrad Ormanı 🚀; Tronçais Ormanı 🚀; Kottenforst

### K0405_01 – Bölgede nesli tehlike altında olan veya korunan yabani bir hayvanı adlandır.
Granice: Yalnızca yabani hayvanlar sayılır, evcil ve çiftlik hayvanları sayılmaz. Hayvanın bölgedeki bir ülkede nesli tehlikede olması veya yasal olarak korunması gerekir.
Sumnjivo: malo odgovora (8)
Odgovori: Kurt; Boz ayı; Avrupa vaşağı; Deniz kaplumbağası; Sakallı akbaba 🚀; Akdeniz foku 🚀; Avrupa bizonu; Alp dağ keçisi

### K0405_02 – Bölgede milli park olmayan, adıyla belirtilen bir doğa koruma alanını (doğa parkı veya biyosfer rezervi) adlandır.
Granice: Yalnızca adıyla belirtilen doğa parkları ve biyosfer rezervleri sayılır. Milli parklar ve genel olarak "koruma alanı" gibi adsız ifadeler sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Camargue; Schwäbische Alb; Lüneburger Heide; Vercors; Haut-Jura; Kaz Dağı; Pfälzerwald-Vosges du Nord 🚀; Schorfheide-Chorin 🚀

### K0406_01 – Nehir üzerinden geçen ünlü bir köprünün adını söyle.
Granice: Yalnızca bir nehrin üzerinden geçen, adı olan köprüler sayılır. Deniz boğazı, körfez veya yol üzerindeki köprüler sayılmaz.
Sumnjivo: preklapanje 0.33
Odgovori: Pont Neuf; Alte Brücke; Erasmusbrug; Hohenzollernbrücke; Oberbaumbrücke; Pont Alexandre III; Pont Mirabeau; Magere Brug 🚀; Steinerne Brücke; Augustusbrücke; Reichsbrücke; On Gözlü Köprü 🚀

### K0406_02 – Adı olan ünlü bir şelalenin adını söyle.
Granice: Yalnızca adı bilinen şelaleler sayılır. Çeşmeler, hızlı akıntılar (Stromschnellen) ve adsız şelaleler sayılmaz.
Sumnjivo: malo odgovora (7)
Odgovori: Krimmler Wasserfälle; Triberger Wasserfälle; Cascade de Gavarnie; Düden Şelalesi; Manavgat Şelalesi; Gollinger Wasserfall 🚀; Cascade du Hérisson 🚀