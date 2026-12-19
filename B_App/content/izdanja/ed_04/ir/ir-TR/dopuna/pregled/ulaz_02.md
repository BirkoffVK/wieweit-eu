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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0902_01 – Simplon bölgesinde (Türkiye, Avusturya, Belçika, Almanya, Fransa, Hollanda) sığır, domuz veya tavuk etinin adı verilmiş bir kesim parçasını söyle.
Granice: Sadece adı verilmiş et kesim parçaları sayılır (ör. bonfile); sakatat, işlenmiş ürünler (sucuk, sosis, pastırma) ve genel terimler (et, kıyma, biftek) sayılmaz.
Odgovori: Bonfile; Antrikot; Pirzola; Kaburga; Kontrafile; Göğüs; Omuz; Baldır; Tavuk budu; Kanat; Domuz göbeği; Boyun; Rosto; Dana kuyruğu 🚀; Tomahawk 🚀

### D1202_01 – Vücudun üst kısmına giyilen bir tişört, gömlek, bluz ya da benzeri bir üst giyim parçası söyle.
Granice: Yalnızca üst beden giysileri sayılır; pantolon, etek, ayakkabı, ceket ve mont sayılmaz.
Sumnjivo: preklapanje 0.31
Odgovori: Tişört; Gömlek; Bluz; Polo tişört; Atlet; Kazak; Pulover; Sweatshirt; Kapüşonlu sweatshirt; Hırka; Kırpık tişört; Tunik 🚀; Bodi 🚀

### D1205_01 – Takılarda kullanılan ya da koleksiyon için toplanan bir değerli taş türünü söyle.
Granice: Sadece taş türünün adı sayılır; takının türü (yüzük, kolye vb.), metal veya işleme yöntemi sayılmaz.
Odgovori: Elmas; Zümrüt; Safir; Yakut; İnci; Ametist; Opal; Granat; Topaz; Akuamarin; Turkuaz; Yeşim; Mercan; Oniks; Akik; Kuvars; Lapis lazuli; Peridot; Tanzanit; Kehribar 🚀; Gagat 🚀

### D1301_01 – Simplon bölgesinde bilinen gerçek bir gangster ya da kanun kaçağının adını söyle.
Granice: Gerçekte yaşamış suçlular ve halk efsanesi kanun kaçakları sayılır; film, dizi ve kitaplardaki kurgusal karakterler sayılmaz.
Odgovori: Al Capone; Clyde Barrow; Bonnie Parker; Jesse James; Billy the Kid; John Dillinger; Dick Turpin; Robin Hood; Pablo Escobar; Joaquín Guzmán; Ned Kelly; Rob Roy; Jacques Mesrine; Cartouche; Vidocq 🚀; Çakırcalı Mehmet Efe 🚀

### D1303_01 – Adını söyle: Türkiye, Almanya, Fransa, Hollanda, Avusturya veya Belçika'da birçok izleyicinin bildiği bir komedi (sitcom) dizisi.
Granice: Durum ve mizah üzerine kurulu diziler sayılır; dram, haber, belgesel, film ve yalnızca tek bir ülkede bilinen diziler sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Simpsonlar; Arkadaşlar; Büyük Patlama Teorisi; Seinfeld; Mr. Bean 🚀; Frasier; The Office; Modern Family; Ein Herz und eine Seele 🚀

### D1305_01 – Bir film müziğinden (film teması) ünlü olmuş bir şarkının adını söyle.
Granice: Şarkı, film sayesinde bilinen hâle gelmiş olmalı; sadece filmin adı, oyuncu veya yönetmen adı sayılmaz.
Odgovori: My Heart Will Go On; Hakuna Matata; Let It Go; Somewhere Over the Rainbow; Staying Alive; Eye of the Tiger; Skyfall; Moon River; Singin' in the Rain; Take My Breath Away; What a Feeling; Ghostbusters 🚀; Gonna Fly Now 🚀

### D1306_01 – Çocuklar için yapılmış bir dizinin veya çizgi dizinin adını söyle.
Granice: Yalnızca çocuklar için yapılmış ve birden çok bölümü olan dizi ya da çizgi dizi sayılır; tek filmler, yetişkinlere yönelik diziler ve yalnızca kitap olarak kalmış eserler sayılmaz.
Sumnjivo: preklapanje 0.42
Odgovori: Şirinler; Tom ve Jerry; Heidi; Arı Maya; Sesam Sokağı; Pokémon; Pippi Uzunçorap; Teletubbies; Oggy ve Hamamböcekleri; Tabaluga; Kabouter Plop 🚀; Ulysses 31 🚀

### D1401_01 – Simplon ülkelerinde tanınan bir kadın solo şarkıcı söyle.
Granice: Solo sanatçı olarak çalışan kadın şarkıcılar sayılır, hangi ülkeden olursa olsun; grup üyeleri, erkek sanatçılar ve oyuncu olup şarkı söylemeyenler sayılmaz.
Odgovori: Helene Fischer; Nena; Édith Piaf; Céline Dion; Madonna; Beyoncé; Adele; Lady Gaga; Shakira; Sezen Aksu; Vanessa Paradis; Marlene Dietrich; Lena Meyer-Landrut; Sarah Connor; Anouk; Nicole; Mireille Mathieu; Dalida; Carla Bruni; Sandra; Ajda Pekkan; Lara Fabian; Mylène Farmer; Françoise Hardy; Zaz; Angèle; Ina Müller; Juliette Gréco; Hildegard Knef; Lale Andersen; Gitte Haenning; Ilse DeLange; Trijntje Oosterhuis; Alizée; Jane Birkin 🚀; Vicky Leandros 🚀

### D1402_01 – Orkestra veya bandoda kullanılan, vurularak, sallanarak ya da kazınarak çalınan bir vurmalı enstrüman söyle.
Granice: Sadece vurularak, sallanarak veya kazınarak çalınan vurmalı çalgılar ve davul takımının parçaları sayılır; telli ve üflemeli çalgılar sayılmaz.
Odgovori: Davul; Zil; Tef; Büyük davul; Trampet; Tom-tom; Timpani; Üçgen; Ksilofon; Marimba; Vibrafon; Glokenşpil; Gong; Maraka; Kastanyet 🚀; Çıngırak; Yağmur sopası 🚀; Gıcırtı; Tahta blok; Çan; Bongo; Konga; Hi-hat

### D1502_01 – Spor dersine yanında getirdiği bir eşyanın adını söyle.
Granice: Öğrencinin spor veya beden eğitimi dersi için spor çantasında taşıdığı giysi ya da malzeme; kırtasiye ve günlük okul eşyaları sayılmaz.
Sumnjivo: preklapanje 0.31
Odgovori: Eşofman; Tişört; Şort; Spor ayakkabısı; Çorap; Havlu; Eşcinsel; Mayo; Şampuan; Deodorant; Terlik; Sweatshirt; Tarak 🚀; Saç tokası; Yüzme gözlüğü; Yüzme bonesi 🚀

### D1506_01 – Çocukken 70'lerden 2000'lere kadar çizgi film dizilerinde izlediğin bir karakteri söyle.
Granice: Sadece animasyon (çizgi film) dizi veya filmlerindeki karakterler sayılır; 1970–2000'li yıllarda çocuk programlarında bölgedeki en az iki ülkede yayınlanmış olmalı; canlı oyuncular, reklam maskotları ve sadece tek bir ülkede bilinen karakterler sayılmaz.
Sumnjivo: preklapanje 0.35
Odgovori: Mickey Mouse; Donald Ördek; Tom ve Jerry; Şirinler; Bugs Bunny; Popeye; Scooby-Doo; Winnie the Pooh; Pikachu; Heidi; Asterix; Goku; Tenten; Kaptan Tsubasa 🚀; Pumuckl 🚀; Yogi Ayı; Tweety; Doraemon; Ninja Kaplumbağalar; Lucky Luke; Arı Maya; Wickie; Sailor Moon

### D1701_01 – Noel ağacına asılan veya etrafına konan süsleri söyle.
Granice: Ağaca asılan ya da ağacın etrafına yerleştirilen süsler sayılır; ağacın kendisi ve altına konan hediyeler sayılmaz.
Odgovori: Yıldız; Melek; Cam top; Işık zinciri; Simli saçak; Şeker kamışı; Kar tanesi; Kurdele; Çam kozalağı; Noel Baba figürü; Çan; Cam kuş; Zencefilli kurabiye 🚀; Elma 🚀

### D1703_01 – Baharda doğan bir çiftlik veya yaban hayvanı yavrusunu söyle.
Granice: Sayılır: çiftlik ve yaban hayvanlarının özellikle ilkbaharda doğan yavruları. Sayılmaz: yetişkin hayvanlar, hayvan grupları, sesler ve bitkiler.
Sumnjivo: preklapanje 0.33
Odgovori: kuzu; civciv; buzağı; oğlak; tay; tavşan yavrusu; ördek yavrusu; kaz yavrusu; domuz yavrusu; geyik yavrusu; tilki yavrusu; kurt yavrusu; kirpi yavrusu 🚀; leylek yavrusu 🚀; sincap yavrusu

### D1706_01 – Sonbaharda ve yağmurlu ya da serin havalarda insanların giydiği bir giysi veya aksesuar söyle.
Granice: Kıyafet ya da aksesuar sayılır (ayakkabı, şapka, eldiven dahil); yiyecekler, yazlık giysiler ve sadece spor ekipmanları sayılmaz.
Odgovori: Mont; Kaban; Yağmurluk; Trençkot; Atkı; Bere; Eldiven; Şapka; Kasket; Kazak; Hırka; Süveter; Polar; Rüzgarlık; Kapüşonlu; Fular; Bot; Çizme; Galoş 🚀; Panço 🚀

### D1801_01 – Söyle: Çizgili forma ile bilinen futbol kulüpleri hangileri?
Granice: Her ülkeden kulüp sayılır, ana forması çizgili olmalı (yatay ya da dikey); geçici, sadece özel maçlar için giyilen çizgili formalar sayılmaz.
Odgovori: Beşiktaş; Galatasaray; Ajax; Juventus; Athletic Bilbao; Atlético Madrid; Celtic; Newcastle United; Werder Bremen; Hertha BSC; Club Brugge; Sturm Graz; RC Strasbourg; Willem II; Sparta Rotterdam 🚀; Cercle Brugge 🚀

### D1803_01 – Bir futbol stadyumunda görülebilen fiziksel yapıları veya eşyaları söyle.
Granice: Sadece stadyumun yapısı ve sahadaki/sahanın çevresindeki nesneler sayılır (ör. tribün, koltuk, skor tabelası); taraftarların getirdiği eşyalar ve stadyum isimleri sayılmaz.
Odgovori: Tribün; Koltuk; Skor tabelası; Çim saha; Kale; Atletizm pisti; Projektör direği; Çatı; Loca; Dev ekran; Basın tribünü; Ayakta tribün; Açılır kapanır çatı 🚀; Çim ısıtma sistemi 🚀

### D1804_01 – Dünya Kupası finallerinde en az bir maç yapmış bir milli takımın adını söyle.
Granice: Yalnızca erkek A milli takımları sayılır; yalnızca elemelere katılmak, kadın takımları veya kulüp takımları sayılmaz. Tarihî ülkeler (ör. Sovyetler Birliği, Yugoslavya) sayılır, ancak en az bir Dünya Kupası maçı oynamış olmaları gerekir.
Sumnjivo: preklapanje 0.30
Odgovori: Brezilya; Arjantin; Almanya; İtalya; Fransa; İspanya; İngiltere; Hollanda; Portekiz; Belçika; Uruguay; Meksika; Türkiye; Avusturya; İsviçre; İsveç; Hırvatistan; Danimarka; Polonya; Japonya; Güney Kore; Kuzey Kore; Suudi Arabistan; İran; Avustralya; Katar; ABD; Kanada; Kosta Rika; Honduras; El Salvador; Panama; Haiti 🚀; Trinidad ve Tobago; Kolombiya; Şili; Peru; Paraguay; Ekvador; Bolivya; Kamerun; Nijerya; Gana; Senegal; Fas; Tunus; Cezayir; Mısır; Fildişi Sahili; Güney Afrika; Togo; Kongo Demokratik Cumhuriyeti; Yeni Zelanda; Kuveyt 🚀; Irak; İsrail; Rusya; Ukrayna; Sırbistan; Çekya; Macaristan; Romanya; Bulgaristan; Yunanistan; Norveç; İskoçya; Galler; Kuzey İrlanda; İrlanda; Slovakya; Slovenya; Bosna-Hersek; İzlanda; Sovyetler Birliği; Çekoslovakya; Yugoslavya

### D1903_01 – Avusturya, Belçika, Almanya, Fransa, Hollanda ve Türkiye'de tanınan bir spor giyim ya da spor ekipmanı markasının adını söyle.
Granice: Sadece markanın adı sayılır (spor giyim veya spor ekipmanı üreten marka); mağaza zincirleri, takımlar, sporcular ve tek bir ürün modeli sayılmaz.
Sumnjivo: preklapanje 0.32
Odgovori: Adidas; Nike; Puma; Asics; Reebok; Under Armour; Umbro; Kappa; Lotto; Fila; Hummel; Le Coq Sportif 🚀; Salomon; Head 🚀; Fischer; Atomic; Rossignol; Jack Wolfskin; Vaude; Mammut; The North Face; Wilson; Babolat; Yonex; Kinetix

### D1904_01 – Simplon bölgesinde tanınan bir koşucu veya sprinter söyle.
Granice: Gerçek atletizm sporcuları, koşu ve sprint dallarında (100 m, 200 m, 400 m, orta ve uzun mesafe, maraton) bölge genelinde tanınmış olmalı; yüzücüler, diğer branşlar, takım sporcuları ve yalnızca tek bir ülkede bilinen isimler sayılmaz.
Odgovori: Usain Bolt; Mo Farah; Eliud Kipchoge; Carl Lewis; Fanny Blankers-Koen 🚀; Armin Hary 🚀; Dafne Schippers; Marie-José Pérec; Dieter Baumann; Sifan Hassan; Katrin Krabbe; Gina Lückenkemper; Christine Arron; Jimmy Vicaut; Kevin Borlée; Ramil Guliyev; Ellen van Langen

### D1905_01 – Takım halinde oynanan bir spor dalının adını söyle.
Granice: Düzenli yarışmaları olan, birden fazla kişiden oluşan takımlarla oynanan sporlar sayılır; raket, sopa veya benzer aletlerle oynanan sporlar (tenis, badminton, kriket, beyzbol vb.) ve tek kişilik sporlar sayılmaz.
Sumnjivo: preklapanje 0.36
Odgovori: Futbol; Basketbol; Voleybol; Hentbol; Rugby; Amerikan futbolu; Sutopu 🚀; Futsal; Plaj voleybolu; Ultimate frisbee; Yakan top; Kabaddi 🚀; Korfbol; Sepak takrav