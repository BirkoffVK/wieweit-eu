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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1301_01 – Simplon bölgesinde bilinen bir casus filminin ya da casus dizisinin adını söyle.
Granice: Film veya dizi adı; yalnızca karakter adları (ör. James Bond) sayılmaz.
Odgovori: Casino Royale; Skyfall; Dr. No; Goldfinger; Görevimiz Tehlike; Bourne Kimliği; Kingsman: Gizli Servis; Salt; Köprüdeki Casus; MI-5; Tinker Tailor Soldier Spy; Deutschland 83 🚀; Le Bureau des Légendes 🚀

### K1301_02 – Simplon bölgesinde bilinen bir dedektif romanında ya da dedektif filminde, dedektifin olay yerinde bulduğu, kullandığı veya takip ettiği bir nesneyi ya da izi söyle.
Granice: Kitap ve filmlerde geçen nesne veya iz; gerçek polis işleri, görevleri veya kurumları (ör. otopsi, soruşturma) sayılmaz.
Odgovori: Büyüteç; Parmak izi; Ayak izi; Kan lekesi; Kurşun; Eldiven; Gizemli mektup; Anahtar; Sigara külü; Kırık saat 🚀; Cüzdan; Kopmuş düğme 🚀

### K1302_01 – Masallarda ve efsanelerde geçen büyülü bir yaratık söyle.
Granice: Belirli bir karakterin adı değil (ör. Hansel, Rapunzel), yaratık türü. Türkiye, Almanya, Fransa, Hollanda, Avusturya veya Belçika'nın masallarında ya da efsanelerinde geçen, gerçek olmayan sihirli veya efsanevi varlıklar.
Odgovori: Cadı; Cüce; Dev; Peri; Ejderha; Kurtadam; Trol; Elf; Deniz kızı; Vampir; Cin; Ogre; Kobold; Wichtel; Krampus 🚀; Nix; Lindwurm; Kabouter; Heinzelmännchen 🚀

### K1303_01 – Almanca, Fransızca, Flamanca, Hollandaca veya Türkçe yayınlanan, yıllardır sürmüş bir günlük ya da haftalık dizi veya telenovela adını söyle.
Granice: Yalnızca AT, BE, DE, FR, NL veya TR'de yayınlanmış ve birçok sezon süren diziler sayılır; tek sezonluk mini diziler ve sinema filmleri sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Gute Zeiten, schlechte Zeiten; Lindenstraße; Sturm der Liebe; Rote Rosen; Plus belle la vie; Goede tijden, slechte tijden; Kızılcık Şerbeti; Thuis 🚀; Familie 🚀

### K1303_02 – Yemek, pişirme, fırıncılık veya ev yenileme ve dekorasyon konulu, AT, BE, DE, FR, NL veya TR'de yayınlanmış bir TV programının adını ya da bu programın sunucusunu/şefini söyle.
Granice: Sadece program adları ve sunucular/şefler sayılır; tarif kitapları, internet videoları ve reklamlar sayılmaz.
Odgovori: MasterChef; Das Perfekte Dinner 🚀; Kitchen Impossible; Lafer! Lichter! Lecker!; Heel Holland Bakt 🚀; Le Meilleur Pâtissier; Cyril Lignac; Julie Andrieu; Dagelijkse Kost; Yemekteyiz; Gelinim Mutfakta

### K1304_01 – Name bir film serisi; en az üç filmi olan ve Simplon ülkelerinde bilinen seriler sayılır.
Granice: Tek film, dizi, kısa film ve yalnızca iki filmi olan seriler sayılmaz. Serinin farklı ülkelerdeki Türkçe adı da kabul edilir.
Odgovori: Harry Potter; Yüzüklerin Efendisi; Yıldız Savaşları; James Bond; Hızlı ve Öfkeli; Karayip Korsanları; Jurassic Park; Görevimiz Tehlike; Matrix; Indiana Jones; Terminatör; Rocky; Buz Devri; Zor Ölüm; Kung Fu Panda; Taxi 🚀; Fack ju Göhte 🚀

### K1304_02 – Name bir korku filminin canavarı veya kötü karakteri; Simplon ülkelerinde bilinen karakterler sayılır.
Granice: Korku dışı filmlerdeki kötü karakterler, gerçek insanlar ve yalnızca kitapta geçen karakterler sayılmaz.
Odgovori: Freddy Krueger; Jason Voorhees; Drakula; Frankenstein canavarı; Michael Myers; Chucky; Pennywise; Mumya; Kurtadam; Leatherface; Ghostface; Nosferatu Orlok 🚀; Pinhead 🚀; Candyman; Valak; Sadako

### K1305_01 – Simplon bölgesinde tanınan bir komedyen veya mizahçının adını söyle.
Granice: Komedi, kabare veya mizah yaparak sahnede, televizyonda ya da sinemada tanınmış kişiler sayılır. Sadece tek bir ülkede bilinen yerel isimler ve kurgusal karakterler sayılmaz.
Odgovori: Louis de Funès; Charlie Chaplin; Rowan Atkinson; Otto Waalkes; Jacques Tati; Hape Kerkeling; Heinz Erhardt; Cem Yılmaz; Kemal Sunal; Hans Moser 🚀; Dieter Hallervorden; Loriot; Mario Barth; Şener Şen; Yılmaz Erdoğan; Kaya Yanar 🚀; Gad Elmaleh; Coluche; Fernandel; Josef Hader

### K1306_01 – Son 15 yılda (2010'dan sonra) bir streaming platformunda yayınlanmış uluslararası bir dizinin adını söyle.
Granice: Yalnızca 2010 sonrası başlamış diziler sayılır, eski kült diziler ve filmler sayılmaz. Platformda ilk yayın veya dağıtım yeterlidir; Türkiye'de yayınlanıp yayınlanmadığı önemli değildir.
Odgovori: Stranger Things; Squid Game; La Casa de Papel; Dark; Narcos; The Crown; Bridgerton; The Witcher; Lupin; Peaky Blinders; Black Mirror; Wednesday; Ozark; Emily in Paris; Sex Education; Mindhunter; Ted Lasso; The Mandalorian; Succession; The Last of Us; House of the Dragon; The Bear; Elite 🚀; Shtisel 🚀

### K1401_01 – Name uluslararası ünlü bir rock grubu.
Granice: Dünyanın her yerinden rock grupları sayılır; solo sanatçılar, pop ve elektronik gruplar sayılmaz.
Odgovori: Queen; The Beatles; The Rolling Stones; Led Zeppelin; Pink Floyd; AC/DC; Scorpions; Metallica; U2; Rammstein; Nirvana; Guns N' Roses; Red Hot Chili Peppers; Deep Purple; Iron Maiden; Black Sabbath; Bon Jovi; Dire Straits; Radiohead; Oasis; Linkin Park; Aerosmith; The Doors; Maneskin; Golden Earring 🚀; Jethro Tull 🚀

### K1402_01 – Bir ünlü enstrümancıyı (keman, piyano, gitar, flüt vb. çalan) söyle.
Granice: Bölgede, yani birden çok ülkede tanınan, enstrümanını profesyonel olarak çalan bir müzisyen; besteci ya da orkestra şefi sayılmaz.
Odgovori: Anne-Sophie Mutter; Django Reinhardt; Daniel Barenboim; Fazıl Say; Yo-Yo Ma; Toots Thielemans 🚀; Stéphane Grappelli; Herman Brood 🚀; Eugène Ysaÿe; Sabine Meyer; Arthur Grumiaux; Gülsin Onay

### K1403_01 – Name bir dans türünü (balo, halk, kulüp veya sahne dansı).
Granice: Bir dans türünün adı; tek bir koreografi, şarkı, dans okulu veya etkinlik değil, Simplon ülkelerinin çoğunda bilinen bir dans türü olmalı.
Odgovori: Vals; Tango; Salsa; Samba; Rumba; Cha-cha-cha; Foxtrot; Polka; Ländler; Schuhplattler 🚀; Halay; Horon; Zeybek; Hip-hop; Breakdance; Twist; Disko; Can-can; Bale; Modern dans; Bachata; Merengue; Flamenko; Charleston; Macarena 🚀; Gavot; Bourrée; Mazurka; Kadril; Jive; Boogie-woogie; Lindy hop; Rock'n'roll (dans)

### K1404_01 – Name Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya ve Belçika'da bir açık hava festivaline yanında götürülen tipik bir eşyayı.
Granice: Kamp ekipmanı, kıyafet ve açık hava için kullanılan eşyalar sayılır; yiyecek, içecek, bilet ve belge sayılmaz.
Sumnjivo: preklapanje 0.42
Odgovori: Çadır; Uyku tulumu; Yağmurluk; Güneş kremi; Sırt çantası; Su şişesi; Şapka; Güneş gözlüğü; El feneri; Kulak tıkacı; Powerbank; Yağmur botu; Ponço; Battaniye; Katlanır sandalye; Kamp ocağı; Şişme yastık; Matlık; Tuvalet kağıdı 🚀; İlk yardım çantası; Kulaklık; Çakı; Havlu; Şemsiye; Hamak 🚀; Çöp torbası

### K1405_01 – Simplon bölgesinde bilinen bir opera adını söyle.
Granice: Sadece opera eserinin adı. Operet, müzikal, bale ve besteci adı sayılmaz.
Odgovori: Carmen; Aida; Die Zauberflöte; La Traviata; Tosca; Madama Butterfly; Don Giovanni; Rigoletto; Hänsel und Gretel; Lohengrin; Fidelio; Faust; Die Entführung aus dem Serail 🚀; Lakmé 🚀

### K1406_01 – Yirmili veya otuzlu yaşlarında hayatını kaybetmiş ünlü bir müzisyenin adını söyle.
Granice: Yaşarken dünyaca ünlü olmuş bir müzisyen olmalı ve 20 ile 39 yaş arasında ölmüş olmalı. 40 yaş ve üzeri ölenler ile hâlâ yaşayan sanatçılar sayılmaz.
Odgovori: Wolfgang Amadeus Mozart; Jimi Hendrix; Janis Joplin; Jim Morrison; Kurt Cobain; Amy Winehouse; Bob Marley; Tupac Shakur; Frédéric Chopin; Avicii; Franz Schubert; Georges Bizet; Jeff Buckley; Ian Curtis; Buddy Holly; Sid Vicious; Brian Jones 🚀; Mike Brant 🚀; Nick Drake; Otis Redding; Daniel Balavoine; Claude François

### K1501_01 – Tarih derslerinde öğretilen adı verilmiş bir savaşın ya da muharebenin adını söyle.
Granice: Adı verilmiş belirli bir savaş veya muharebe sayılır (ör. Waterloo). Genel dönemler (ör. Orta Çağ), ülkeler veya kişiler sayılmaz.
Odgovori: Kurtuluş Savaşı; Birinci Dünya Savaşı; İkinci Dünya Savaşı; Waterloo Muharebesi; Normandiya Çıkarması; Stalingrad Muharebesi; Viyana Kuşatması; Çanakkale Savaşı; Verdun Muharebesi; Malazgirt Muharebesi; Napolyon Savaşları; Yüz Yıl Savaşı; Kırım Savaşı; Lepanto Muharebesi; Austerlitz Muharebesi; Sakarya Muharebesi; Otuz Yıl Savaşı; Mohaç Muharebesi; Kosova Muharebesi; Sedan Muharebesi; Marne Muharebesi; Somme Muharebesi; Ypres Muharebeleri; Fransız-Prusya Savaşı; Seksen Yıl Savaşı; Yedi Yıl Savaşı; Leipzig Muharebesi; Market Garden Harekâtı; Ardenler Taarruzu; Dumlupınar Muharebesi; Patates Savaşı 🚀; Jenkins'in Kulağı Savaşı 🚀

### K1502_01 – Resim dersinde kullanılan bir malzeme veya aletin adını söyle.
Granice: Okul resim dersinde kullanılan boya, alet ve malzemeler sayılır; sanat eserleri, markalar ve teknikler sayılmaz; kalem, silgi ve cetvel gibi kalem kutusu eşyaları sayılmaz.
Odgovori: Suluboya; Guaş boyası; Yağlı boya; Akrilik boya; Pastel boya; Mum boya; Fırça; Palet; Tuval; Resim kağıdı; Modelaj kili; Yapıştırıcı; Sünger 🚀; Önlük 🚀

### K1502_02 – Okul çantasında kırtasiye dışında taşınan günlük bir eşyanın adını söyle.
Granice: Öğrencilerin her gün okula getirdiği eşyalar sayılır; kalem, silgi, cetvel, defter ve kalem kutusu gibi kırtasiye eşyaları sayılmaz.
Odgovori: Beslenme kutusu; Matara; Cep telefonu; Anahtar; Kulaklık; Cüzdan; Kağıt mendil; Spor ayakkabısı; Ders kitabı; Şemsiye; Kaşık çatal; Yedek kıyafet; Tarak; Yedek çorap 🚀; Oyun konsolu 🚀

### K1503_01 – Name bir masa oyunu (tahta üzerinde oynanan oyun).
Granice: Yalnızca tahta veya oyun tablası üzerinde oynanan oyunlar sayılır; kart oyunları ve video oyunları sayılmaz.
Odgovori: Satranç; Tavla; Monopoly; Dama; Scrabble; Ludo; Cluedo; Othello; Risk; Stratego; Go; Mühle 🚀; Kalaha 🚀

### K1503_02 – Name bir klasik video oyunu, oyun karakteri veya oyun konsolu.
Granice: Çocukların Simplon ülkelerinde 1980–2000'lerde oynadığı bilinen oyun adları, karakterler ve konsollar sayılır; masa ve kart oyunları sayılmaz.
Odgovori: Süper Mario; Pac-Man; Tetris; Pokémon; Sonic; Donkey Kong; The Legend of Zelda; Game Boy; PlayStation; Atari; Nintendo Entertainment System; Sega Mega Drive; Lara Croft 🚀; Commodore 64 🚀; Super Nintendo