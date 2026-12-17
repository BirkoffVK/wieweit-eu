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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Say bölgede bilinen bir yapay kanalı veya kanallaştırılmış suyolunu.
Granice: Yalnızca yapay kanallar ve kanallaştırılmış, gemi trafiğine açık suyollar; doğal nehirler sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Canal du Midi; Kiel Kanalı; Ren-Ana-Tuna Kanalı 🚀; Albert Kanalı; Amsterdam-Ren Kanalı; Mittellandkanal; Dortmund-Ems Kanalı; Canal Saint-Martin 🚀

### K0101_03 – Say bölgede bilinen bir doğal şelaleyi.
Granice: Yalnızca doğal şelaleler; baraj, savak, havuz veya süs çeşmeleri sayılmaz.
Sumnjivo: malo odgovora (6)
Odgovori: Düden Şelalesi 🚀; Manavgat Şelalesi 🚀; Krimml Şelalesi; Triberg Şelalesi; Gollinger Şelalesi; Lichtenhainer Şelalesi

### K0102_01 – Bölgede tarihi eski şehir merkezi (Altstadt) ünlü bir turistik çekim olan bir şehri söyle.
Granice: Sadece şehirler, köyler değil. Eski şehir merkezi bilinen bir turistik çekim olmalı.
Sumnjivo: preklapanje 0.33
Odgovori: Amsterdam; İstanbul; Salzburg; Brügge; Strazburg; Lübeck; Heidelberg; Lyon; Trier; Gent; Maastricht; Nürnberg; Avignon; Bamberg 🚀; Mardin 🚀

### K0102_03 – Bölgede ünlü bir üniversitesi olan bir şehri söyle.
Granice: Sadece şehirler. Üniversitesi ülke sınırlarının ötesinde de bilinen bir şehir olmalı.
Sumnjivo: preklapanje 0.40
Odgovori: Paris; Viyana; Heidelberg; Münih; İstanbul; Ankara; Berlin; Leiden; Leuven; Göttingen 🚀; Tübingen; Freiburg; Utrecht; Innsbruck; Graz; Strazburg; Gent; Grenoble; Montpellier; Wageningen 🚀

### K0103_01 – Say Simplon ülkelerinde adı "yeni" anlamına gelen bir sözcükle başlayan yerleşim yerleri (ör. Neu-, Nieuw-, Neuf-, Yeni-, Ville-neuve).
Granice: Adı "yeni" anlamına gelen Neu-, Nieuw-, Neuf-, Yeni- veya Ville-neuve önekiyle başlayan yerleşimler sayılır; "neun" (dokuz) gibi benzer görünen adlar ve kişi adları sayılmaz.
Odgovori: Neustadt an der Weinstraße; Neu-Ulm; Neumarkt in der Oberpfalz; Neusiedl am See; Neumünster; Neuwied; Nieuwpoort 🚀; Nieuwegein; Villeneuve-d'Ascq; Villeneuve-Saint-Georges; Neufchâteau; Neuf-Brisach; Yenişehir 🚀; Yenimahalle

### K0103_02 – Say Simplon ülkelerinde adında bir azizin adı geçen (Saint-, Sankt-, Sint- gibi) yerleşim yerleri.
Granice: Adında "Saint", "Sankt" veya "Sint" gibi bir aziz önekiyle birlikte bir azizin adı bulunan kasaba ve köyler sayılır; kiliseler, caddeler ve bölgeler sayılmaz.
Odgovori: Saint-Malo; Saint-Etienne; Saint-Denis; Sankt Pölten; Sankt Anton am Arlberg; Sankt Augustin; Sankt Ingbert; Sankt Goar; Sankt Wolfgang im Salzkammergut 🚀; Sint-Niklaas 🚀; Sint-Truiden; Sint-Michielsgestel

### K0103_03 – Say Simplon ülkelerinde adında dağ veya tepe anlamına gelen bir sözcük geçen yerleşim yerleri.
Granice: Adında Mont-, Berg-, Bühl, Dağ- veya Tepe gibi bir dağ ya da tepe sözcüğü bulunan yerleşim yerleri sayılır; dağların ve zirvelerin kendi adları (ör. Mont Blanc) sayılmaz.
Odgovori: Montmartre; Montpellier; Montmorency; Montauban; Montélimar; Montluçon; Montbéliard; Bergen op Zoom 🚀; Bergisch Gladbach; Bergheim; Bühl; Tepebaşı 🚀; Heuvelland

### K0103_04 – Say Simplon ülkelerinde adında "köprü" anlamına gelen bir sözcük geçen yerleşim yerleri.
Granice: Adında Brug-, Brück-, Brügge-, Pont- veya Köprü gibi köprü anlamına gelen bir sözcük bulunan yerleşim yerleri sayılır; köprülerin, nehirlerin ve yapıların adları sayılmaz.
Odgovori: Brugge; Bruck an der Mur 🚀; Bruck an der Leitha; Bad Brückenau; Brüggen; Brückl; Pont-à-Mousson 🚀; Pontarlier; Pont-Saint-Esprit; Köprüköy

### K0104_01 – Bir yüksek dağ zirvesi söyle.
Granice: Tek bir adı olan dağ zirvesi, Avusturya, Almanya, Fransa veya Türkiye'de olmalı; dağ sıraları ve dağ grupları sayılmaz.
Odgovori: Mont Blanc; Zugspitze; Großglockner; Ağrı Dağı; Watzmann; Wildspitze; Großvenediger; Dachstein; Erciyes Dağı 🚀; Vignemale 🚀; Kaçkar Dağı; Barre des Écrins; Süphan Dağı

### K0104_02 – Bir tarihi bölge veya eyalet söyle.
Granice: Geleneksel, tarihten gelen ve adı olan bir bölge ya da eyalet olmalı; bütün bir ülke, şehir veya günümüzde yeni çizilmiş idari birim sayılmaz.
Odgovori: Bavyera; Alzas; Şampanya; Burgonya; Bretanya; Normandiya; Provence; Lorraine; Flandre; Tirol; Anadolu; Trakya 🚀; Frizya; Brabant; Karintiya; Stiriya; Frankonya; Svabya; Saksonya; Limburg; Ardenler; Westfalya 🚀

### K0104_03 – Bir milli park söyle.
Granice: Resmî olarak korunan ve milli park olarak ilan edilmiş bir park olmalı; doğa koruma alanı, orman veya diğer koruma statüleri sayılmaz.
Odgovori: Hohe Tauern Milli Parkı; Berchtesgaden Milli Parkı; Bayerischer Wald Milli Parkı; Wattenmeer Milli Parkı; Mercantour Milli Parkı; Pireneler Milli Parkı; Vanoise Milli Parkı 🚀; Cévennes Milli Parkı; De Hoge Veluwe Milli Parkı; Donau-Auen Milli Parkı; Gesäuse Milli Parkı 🚀; Hoge Kempen Milli Parkı; Göreme Milli Parkı; Kaçkar Dağları Milli Parkı; Gelibolu Yarımadası Tarihi Milli Parkı

### K0105_01 – Bir kış sporları ve kayak merkezinin adını söyle.
Granice: AT, BE, DE, FR, NL veya TR'de kayak ve kar sporları için bilinen bir yer; sadece kayak pisti olan büyük şehirler ve bu bölgeye ait olmayan ülkeler sayılmaz.
Odgovori: Chamonix; Kitzbühel; Garmisch-Partenkirchen; Uludağ; St. Anton am Arlberg; Ischgl; Sölden; Zell am See; Courchevel; Val d'Isère; Alpe d'Huez; Saalbach-Hinterglemm; Megève; Tignes; Val Thorens; Méribel; Les Arcs; La Plagne; Serre Chevalier; Palandöken; Erciyes; Oberstdorf; Winterberg 🚀; Kartalkaya 🚀

### K0105_02 – Denize kıyısı olan, plajları ve yaz tatili için ziyaret edilen bir sahil kasabasının veya tatil yerinin adını söyle.
Granice: Denize kıyısı olan yerleşim, ada değil; göl kıyısı ve kaplıca kasabaları sayılmaz.
Odgovori: Nice; Cannes; Antalya; Saint-Tropez; Bodrum; Alanya; Marmaris; Biarritz; Kuşadası; Çeşme; Ostende; Zandvoort; Binz; Warnemünde; Deauville; Arcachon; Scheveningen; Side; Kemer; Ölüdeniz 🚀; Le Touquet 🚀; Timmendorfer Strand; Heiligendamm; Knokke-Heist; Hossegor; La Baule

### K0105_03 – Denize kıyısı olan küçük bir liman veya balıkçılık yapılan sahil kasabasının veya köyünün adını söyle.
Granice: Denize kıyısı olan küçük yerleşim, limanı veya balıkçı teknesi olan; büyük şehirler, adalar ve göl kıyısı yerleşimler sayılmaz.
Odgovori: Honfleur; Étretat; Collioure; Kaş; Şile; Foça; Sinop; Amasra; Oostduinkerke 🚀; Greetsiel 🚀; Büsum; Egmond aan Zee; Katwijk aan Zee; Nieuwpoort; Neuharlingersiel

### K0106_01 – Ağır sanayisi (çelik, kömür, maden) ile bilinen bir şehrin adını söyle.
Granice: Yerleşim, kent ya da kentin bir bölümü; bugün ya da tarihte ağır sanayi veya madencilik ekonominin belirleyici parçası olmalı. Büyük başkentler (ör. Paris, Berlin, Viyana) ve yalnızca turizm veya hafif sanayiyle öne çıkan kentler sayılmaz.
Odgovori: Essen; Duisburg; Dortmund; Gelsenkirchen; Bochum; Salzgitter 🚀; Linz; Leoben; Charleroi; Liège; Genk; Saint-Étienne; Le Creusot; Dunkerque; Valenciennes; Lens; Heerlen 🚀; Zonguldak; Karabük; İskenderun; Ereğli

### K0201_01 – Name bir ülke ki bölgedeki en az bir ülkeyle kara sınırı olsun, ama kendisi bölgeye dahil olmasın.
Granice: Sadece bölge dışındaki ülkeler; AT, BE, DE, FR, NL ve TR sayılmaz. Komşuluk kara sınırı üzerinden olmalı.
Odgovori: İsviçre; İtalya; Yunanistan; İran; Irak; Suriye; İspanya; Çekya; Macaristan; Lüksemburg; Polonya; Bulgaristan; Gürcistan; Slovenya; Slovakya; Danimarka; Ermenistan; Monako; Liechtenstein 🚀; Andorra 🚀

### K0201_03 – Name bölge ülkelerinden birinin birinci düzey idari birimini (eyalet, bölge, il).
Granice: Sadece birinci düzey birimler. İlçe, Landkreis, belediye ve ikinci düzey birimler (ör. Belçika illeri) sayılmaz.
Sumnjivo: preklapanje 0.30
Odgovori: İstanbul; Ankara; İzmir; Bavyera; Kuzey Ren-Vestfalya; Viyana; Baden-Württemberg; Antalya; Bölge Île-de-France; Brüksel-Başkent Bölgesi; Valonya; Flaman Bölgesi; Güney Holanda; Kuzey Holanda; Bursa; Konya; Gaziantep; Van; Yukarı Avusturya; Tirol; Steiermark; Hessen; Niedersachsen; Sachsen; Brandenburg; Hamburg; Berlin; Bremen; Schleswig-Holstein; Thüringen; Saarland; Rheinland-Pfalz; Sachsen-Anhalt; Mecklenburg-Vorpommern; Kärnten; Salzburg; Niederösterreich; Vorarlberg; Burgenland; Grand Est; Hauts-de-France; Normandiya; Bretanya; Provence-Alpes-Côte d'Azur; Oksitanya; Auvergne-Rhône-Alpes; Yeni Akitanya; Loire Ülkesi; Bourgogne-Franche-Comté; Centre-Val de Loire; Frizya 🚀; Gelderland; Utrecht; Limburg (Hollanda); Zeeland; Groningen; Drenthe; Overijssel; Flevoland; Kuzey Brabant; Korsika 🚀

### K0202_01 – Name bir dağ geçidinin adını.
Granice: Sadece dağ geçitlerinin adları; dağ, zirve, tünel veya yol adları sayılmaz.
Odgovori: Brenner; Gotthard; Simplon; Arlberg; Furka 🚀; Semmering 🚀; Galibier; Tourmalet; Grimsel; San Bernardino; Splügen; Timmelsjoch; Zigana; Kop

### K0202_02 – Name bir eyalet, bölge, il veya bu yerlerin merkez kentini.
Granice: Yalnızca eyalet, bölge veya il merkezleri; ülke başkentleri sayılmaz.
Sumnjivo: preklapanje 0.38
Odgovori: München; Salzburg; Marseille; İzmir; Bursa; Hannover; Stuttgart; Düsseldorf; Lyon; Strasbourg; Lille; Bordeaux; Utrecht; Antwerpen; Innsbruck; Graz; Linz; Gent; Trabzon; Eisenstadt 🚀; Leeuwarden 🚀

### K0202_03 – Name dağlık bölgede bulunan, turistlerce bilinen bir köyü.
Granice: Dağlarda yer alan küçük köyler; büyük kentler ve kasabalar sayılmaz.
Sumnjivo: preklapanje 0.36
Odgovori: Zermatt; Grindelwald; St. Anton am Arlberg; Sölden; Ischgl; Val d'Isère; Courchevel; Obergurgl; Wengen; Lauterbrunnen; Mürren 🚀; Avoriaz 🚀; Uzungöl; Ayder