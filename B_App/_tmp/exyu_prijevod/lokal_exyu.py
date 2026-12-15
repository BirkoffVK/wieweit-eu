# Claudeova lokalna pitanja sl-SI / mk-MK / sq-XK (12. 12. 2026) – zamjenjuju hrvatsku geografiju iz hr-HR (iste šifre, kao lokal_frit.py).
# Šifre: 01.02.12 (Dalmacija), 01.02.13 (Istra/Kvarner), 01.03.18 (sjedište županije), 01.04.13 (Slavonija), 01.05.19 (hrvatska obala);
# za mk/sq i 01.01.14 (Sava/Drava) – Slovenija ga zadržava (prijevod).
# Odgovor: 'naziv|alias;alias|razina' (razina 1 = svi to kažu … 5 = rijetko; '*' = jackpot, 2 po pitanju). Samo jezik skupine (pravilo 12).

LOKAL = {
 'sl-SI': [
  {'code': '01.02.12', 'frage': 'Navedi mesto v Sloveniji.', 'odg': [
   'Ljubljana||1', 'Maribor||1', 'Celje||1', 'Kranj||1', 'Koper||1', 'Velenje||1', 'Novo mesto||1', 'Ptuj||1', 'Nova Gorica||2',
   'Murska Sobota||2', 'Kamnik||2', 'Jesenice||2', 'Škofja Loka||2', 'Domžale||2', 'Izola||2', 'Piran||1', 'Postojna||2', 'Trbovlje||2',
   'Slovenj Gradec||2', 'Brežice||2', 'Krško||2', 'Ajdovščina||3', 'Bled||2', 'Kočevje||3', 'Vrhnika||3', 'Litija||3', 'Zagorje ob Savi|Zagorje|3',
   'Ravne na Koroškem|Ravne|3', 'Idrija||3', 'Sežana||3', 'Tolmin||3', 'Radovljica||3', 'Črnomelj||3', 'Metlika||3', 'Ormož||3', 'Ljutomer||3',
   'Lendava||3', 'Žalec||3', 'Laško||3', 'Logatec||3', 'Grosuplje||3', 'Ribnica||3', 'Trebnje||3', 'Sevnica||3', 'Hrastnik||3',
   'Slovenska Bistrica||3', 'Slovenske Konjice|Konjice|3', 'Rogaška Slatina||3', 'Šentjur||4', 'Tržič||3', 'Medvode||3', 'Kobarid||3',
   'Bovec||3', 'Portorož||2', 'Ankaran||4', 'Lenart||4', 'Gornja Radgona|Radgona|4', 'Dravograd||4', 'Radlje ob Dravi||4', 'Kostanjevica na Krki|Kostanjevica|5*',
   'Višnja Gora||5*', 'Cerknica||3', 'Ilirska Bistrica||3', 'Mozirje||4', 'Šoštanj||4', 'Prevalje||4', 'Mežica||4', 'Žiri||4', 'Železniki||4',
  ]},
  {'code': '01.02.13', 'frage': 'Navedi reko v Sloveniji.', 'odg': [
   'Sava||1', 'Drava||1', 'Mura||1', 'Soča||1', 'Krka||1', 'Kolpa||1', 'Savinja||1', 'Ljubljanica||1', 'Sora||2', 'Vipava||2', 'Idrijca||2',
   'Reka||3', 'Pivka||3', 'Unica||3', 'Dravinja||3', 'Pesnica||3', 'Sotla||3', 'Meža||3', 'Paka||3', 'Ledava||4', 'Kamniška Bistrica||3',
   'Tržiška Bistrica||4', 'Rižana||4', 'Dragonja||3', 'Nadiža||4', 'Koritnica||4', 'Mirna||4', 'Temenica||4*', 'Rinža||4', 'Lahinja||4',
   'Polskava||4', 'Gradaščica||3', 'Iška||4', 'Bača||4', 'Tolminka||4', 'Hubelj||4', 'Selška Sora||4', 'Poljanska Sora||4', 'Mislinja||4',
   'Voglajna||4', 'Savica||3', 'Radovna||4', 'Lijak||5', 'Rak||5*', 'Kokra||4', 'Ščavnica||4', 'Krupa||4', 'Učja||5',
  ]},
  {'code': '01.03.18', 'frage': 'Navedi zdravilišče ali terme v Sloveniji.', 'odg': [
   'Rogaška Slatina|Rogaška|1', 'Radenci||1', 'Moravske Toplice|Terme 3000|1', 'Terme Čatež|Čatež;Čateške toplice|1', 'Dolenjske Toplice||2',
   'Šmarješke Toplice||2', 'Laško|Thermana Laško|2', 'Terme Olimia|Podčetrtek;Olimia|2', 'Terme Zreče|Zreče|2', 'Rimske Toplice||3',
   'Topolšica|Terme Topolšica|3', 'Dobrna|Terme Dobrna|3', 'Strunjan|Talaso Strunjan|3', 'Terme Ptuj|Ptuj|3', 'Terme Lendava|Lendava|3',
   'Terme Banovci|Banovci|4', 'Terme Snovik|Snovik|4*', 'Terme Portorož|Portorož|3', 'Terme Dobrovnik|Dobrovnik|4', 
   'Atomske Toplice||3*', 'Terme Vivat|Vivat|4',
  ]},
  {'code': '01.04.13', 'frage': 'Navedi jezero v Sloveniji.', 'odg': [
   'Blejsko jezero|Bled;Bleško jezero|1', 'Bohinjsko jezero|Bohinj|1', 'Cerkniško jezero|Cerknica|1', 'Jezero Jasna|Jasna|2',
   'Velenjsko jezero||2', 'Šmartinsko jezero||2', 'Divje jezero||3*', 'Ptujsko jezero||3', 'Zbiljsko jezero||3', 'Krnsko jezero||3',
   'Črno jezero||3', 'Dvojno jezero||4', 'Gajševsko jezero||4', 'Perniško jezero||4', 'Slivniško jezero||4', 'Ledavsko jezero||4',
   'Podpeško jezero||4', 'Jezero v Ledvicah||4', 'Zelenci||3*', 'Planšarsko jezero||4', 'Koseški bajer|Koseze|4',
   'Družmirsko jezero||4', 'Triglavska jezera|Dolina Triglavskih jezer|2',
  ]},
  {'code': '01.05.19', 'frage': 'Navedi goro ali hrib v Sloveniji.', 'odg': [
   'Triglav||1', 'Stol||2', 'Grintovec||2', 'Storžič||2', 'Snežnik||2', 'Nanos||2', 'Pohorje||1', 'Krvavec||1', 'Velika planina||1',
   'Mangart||2', 'Kanin||2', 'Jalovec||2', 'Škrlatica||3', 'Prisojnik||3', 'Uršlja gora||3', 'Šmarna gora||1', 'Golica||3', 'Boč||3',
   'Donačka gora||3', 'Slavnik||3', 'Porezen||3', 'Blegoš||3', 'Kum||3', 'Lisca||3', 'Ojstrica||3', 'Raduha||3', 'Peca||3', 'Krn||2',
   'Vogel||2', 'Črna prst||3', 'Rodica||4', 'Košuta||3', 'Javornik||4', 'Trdinov vrh||4', 'Sveta Gora||3', 'Rogla||2', 'Kamniško sedlo||4',
   'Rašica||4', 'Grmada||4', 'Lubnik||4', 'Ratitovec||4', 'Krim||3', 'Kucelj||5*', 'Slivnica||4', 'Polhograjska Grmada||4',
   'Sabotin||4', 'Golte||3', 'Smrekovec||4', 'Matajur||4', 'Razor||4', 'Kredarica||3*', 'Begunjščica||4',
  ]},
 ],
 'mk-MK': [
  {'code': '01.01.14', 'frage': 'Наведи река во Македонија.', 'odg': [
   'Вардар||1', 'Црн Дрим||1', 'Брегалница||1', 'Црна Река||1', 'Треска||1', 'Пчиња||2', 'Лепенец||2', 'Струмица||2', 'Радика||2',
   'Крива Река||2', 'Бабуна||3', 'Пена||3', 'Маркова Река||3*', 'Сатеска||3', 'Тополка||3', 'Злетовица||3', 'Кадина Река||3', 'Дошница||4',
   'Шемница||4', 'Анска Река||4', 'Лакавица||4', 'Кочанска Река||4', 'Серава||4*', 'Луда Мара||4', 'Коселска Река||5', 
   'Кумановска Река||4', 'Бошава||4',
  ]},
  {'code': '01.02.12', 'frage': 'Наведи град во Македонија.', 'odg': [
   'Скопје||1', 'Битола||1', 'Куманово||1', 'Прилеп||1', 'Тетово||1', 'Велес||1', 'Охрид||1', 'Штип||1', 'Гостивар||1', 'Струмица||1',
   'Кавадарци||2', 'Кочани||2', 'Кичево||2', 'Струга||1', 'Радовиш||2', 'Гевгелија||2', 'Дебар||2', 'Крива Паланка||2', 'Свети Николе||2',
   'Неготино||2', 'Делчево||3', 'Виница||3', 'Ресен||2', 'Пробиштип||3', 'Берово||3', 'Кратово||3', 'Крушево||2', 'Македонски Брод||3',
   'Валандово||3', 'Демир Хисар||3', 'Богданци||4', 'Дојран||3', 'Македонска Каменица||4', 'Демир Капија||3*', 'Пехчево||4*',
  ]},
  {'code': '01.02.13', 'frage': 'Наведи село во Македонија.', 'odg': [
   'Вевчани||1', 'Галичник||1', 'Јанче||2', 'Лазарополе||2', 'Маврово||1', 'Требиште||3', 'Велгошти||3', 'Пештани||2', 'Трпејца||2',
   'Љубаништа||3', 'Елшани||3', 'Брајчино||2', 'Љубојно||3', 'Нижеполе||3', 'Маловиште||3', 'Магарево||3', 'Трново||3', 'Стење||3',
   'Курбиново||4', 'Дихово||3', 'Злетово||3', 'Лесново||3', 'Смилево||3', 'Отешево||3', 'Сопиште||3', 'Катланово||2', 'Нерези||3',
   'Бардовци||3', 'Арачиново||3', 'Петровец||3', 'Вратница||3', 'Лешок||3', 'Теарце||3', 'Желино||3', 'Боговиње||3', 'Вруток||3*',
   'Росоман||3', 'Плетвар||4', 'Радожда||2', 'Октиси||4*', 'Коњско||4',
  ]},
  {'code': '01.03.18', 'frage': 'Наведи манастир или позната црква во Македонија.', 'odg': [
   'Свети Наум|Манастир Свети Наум|1', 'Свети Јован Канео|Канео|1', 'Бигорски манастир|Свети Јован Бигорски;Бигорски|1',
   'Лесновски манастир|Лесново|2', 'Трескавец|Манастир Трескавец|3', 'Осоговски манастир|Свети Јоаким Осоговски|2',
   'Марков манастир||2', 'Свети Пантелејмон|Нерези|2', 'Свети Андреја|Матка|3', 'Света Софија|Црква Света Софија|2',
   'Свети Климент|Света Богородица Перивлепта|2', 'Плаошник||2', 'Слепче|Манастир Слепче|4', 'Зрзе|Манастир Зрзе|3*',
   'Свети Ѓорѓи|Курбиново|4', 'Свети Спас|Црква Свети Спас|3', 'Ветерско|Ветерски манастир|4*', 'Матејче|Манастир Матејче|4',
   'Света Богородица Елеуса|Велјуса|3', 'Водоча||3', 
  ]},
  {'code': '01.04.13', 'frage': 'Наведи езеро во Македонија.', 'odg': [
   'Охридско Езеро|Охридско|1', 'Преспанско Езеро|Преспа|1', 'Дојранско Езеро|Дојран|1', 'Матка|Езеро Матка|1', 'Мавровско Езеро|Маврово|1',
   'Козјак||2', 'Тиквешко Езеро|Тиквеш|2', 'Дебарско Езеро||2', 'Шпиленско Езеро|Шпилје|3', 'Калиманци|Калиманско Езеро|3',
   'Стрежево||3', 'Глажња||4*', 'Младост|Езеро Младост|3', 'Пелистерски Очи|Големо Езеро;Мало Езеро|3*', 'Липково|Липковско Езеро|3',
   'Ратевско Езеро|Ратево|4',
  ]},
  {'code': '01.05.19', 'frage': 'Наведи планина или врв во Македонија.', 'odg': [
   'Шар Планина|Шара|1', 'Кораб||1', 'Пелистер||1', 'Јакупица|Мокра|2', 'Водно||1', 'Кожуф||2', 'Осогово||2', 'Беласица||2',
   'Галичица||2', 'Бистра||2', 'Стогово||3', 'Плачковица||3', 'Јабланица||3', 'Скопска Црна Гора|Црна Гора|3', 'Караџица||3',
   'Ниџе|Кајмакчалан|3', 'Солунска Глава||3*', 'Сува Гора||4', 'Даутица||4', 'Илинска Планина||4', 'Голешница||4', 'Попова Шапка||2',
   'Титов Врв||2', 'Руен||3*', 'Малешевски Планини||4', 'Огражден||4', 'Козјак||4', 'Бабуна||4', 'Бусева Планина||4',
  ]},
 ],
 'sq-XK': [
  {'code': '01.01.14', 'frage': 'Përmend një lumë në Kosovë.', 'odg': [
   'Drini i Bardhë||1', 'Ibri|Ibër|1', 'Sitnica|Sitnicë|1', 'Lumbardhi i Prizrenit|Lumbardhi|1', 'Lumbardhi i Pejës|Bistrica e Pejës|2',
   'Lumbardhi i Deçanit||2', 'Ereniku||2', 'Lepenci|Lepenc|2', 'Morava e Binçës|Morava|2', 'Llapi||2', 'Klina||3', 'Mirusha||2*',
   'Toplluha||3', 'Drenica||2', 'Prishtevka||4*', 'Nerodimja||3', 'Lumi i Istogut|Burimi i Istogut|4',
   'Krena||4',
  ]},
  {'code': '01.02.12', 'frage': 'Përmend një qytet në Kosovë.', 'odg': [
   'Prishtinë|Prishtina|1', 'Prizren|Prizreni|1', 'Pejë|Peja|1', 'Gjakovë|Gjakova|1', 'Mitrovicë|Mitrovica|1', 'Ferizaj|Ferizaji|1',
   'Gjilan|Gjilani|1', 'Podujevë|Podujeva|2', 'Vushtrri|Vushtrria|2', 'Suharekë|Suhareka|2', 'Rahovec|Rahoveci|2', 'Drenas|Gllogoc|2',
   'Lipjan|Lipjani|2', 'Malishevë|Malisheva|2', 'Kamenicë|Kamenica|3', 'Viti|Vitia|3', 'Deçan|Deçani|2', 'Istog|Istogu|3', 'Klinë|Klina|3',
   'Skenderaj|Skënderaj|2', 'Dragash|Dragashi|3', 'Fushë Kosovë|Fushë-Kosova|2', 'Kaçanik|Kaçaniku|3', 'Shtime|Shtimja|3', 'Obiliq|Obiliqi|3',
   'Novobërdë|Novobërda|4', 'Shtërpcë|Shtërpca|4', 'Junik|Juniku|4', 'Hani i Elezit||4', 'Mamushë|Mamusha|4*', 'Graçanicë|Graçanica|4',
   'Zveçan|Zveçani|4', 'Leposaviq||4', 'Zubin Potok||4', 'Ranillug||5', 'Kllokot||5', 'Partesh||5*', 'Brezovicë|Brezovica|4',
  ]},
  {'code': '01.02.13', 'frage': 'Përmend një qytet në Shqipëri.', 'odg': [
   'Tiranë|Tirana|1', 'Durrës|Durrësi|1', 'Vlorë|Vlora|1', 'Shkodër|Shkodra|1', 'Elbasan|Elbasani|1', 'Korçë|Korça|1', 'Fier|Fieri|2',
   'Berat|Berati|1', 'Lushnjë|Lushnja|2', 'Pogradec|Pogradeci|2', 'Kavajë|Kavaja|2', 'Gjirokastër|Gjirokastra|1', 'Sarandë|Saranda|1',
   'Lezhë|Lezha|2', 'Kukës|Kukësi|1', 'Krujë|Kruja|1', 'Kuçovë|Kuçova|3', 'Burrel|Burreli|3', 'Peshkopi|Peshkopia|2', 'Përmet|Përmeti|3',
   'Tepelenë|Tepelena|3', 'Librazhd|Librazhdi|3', 'Gramsh|Gramshi|3', 'Delvinë|Delvina|4', 'Himarë|Himara|2', 'Ksamil|Ksamili|2',
   'Shëngjin|Shëngjini|2', 'Divjakë|Divjaka|3', 'Laç|Laçi|3', 'Rrëshen|Rrësheni|4', 'Bajram Curri||3', 'Ersekë|Erseka|4', 'Bilisht|Bilishti|4',
   'Fushë-Krujë|Fushë Kruja|4', 'Patos|Patosi|4', 'Ballsh|Ballshi|4', 'Memaliaj||5*', 'Konispol|Konispoli|5*', 'Orikum|Oriku|3', 'Krumë|Kruma|4',
  ]},
  {'code': '01.03.18', 'frage': 'Përmend një vend turistik ose natyror në Kosovë.', 'odg': [
   'Gryka e Rugovës|Rugova|1', 'Ujëvarat e Mirushës|Mirusha|1', 'Shpella e Gadimes|Gadime|1', 'Brezovica||1', 'Germia|Parku i Gërmisë|1',
   'Bjeshkët e Nemuna|Alpet Shqiptare|2', 'Ujëvara e Drinit të Bardhë|Burimi i Drinit;Radavci|2', 'Liqeni i Batllavës|Batllava|2',
   'Prevalla||2', 'Kalaja e Prizrenit|Kalaja|1', 'Ura e Gurit|Ura e Gurit në Prizren|2', 'Çarshia e Gjakovës|Çarshia e Madhe|2',
   'Kalaja e Novobërdës|Novobërda|3', 'Ulpiana||3*', 'Hamami i Madh|Hamami i Prishtinës|3', 'Lidhja e Prizrenit|Kompleksi i Lidhjes|2',
   'Newborn|Monumenti Newborn|1', 'Biblioteka Kombëtare|Biblioteka|2', 'Sheshi Nënë Tereza|Bulevardi Nënë Tereza|2', 'Ura e Terzive||3*',
   'Kulla e Sahatit|Sahatkulla|3', 'Liqeni i Ujmanit|Ujmani;Gazivoda|3', 'Maja e Gjeravicës|Gjeravica|3', 'Parku Kombëtar Sharri|Sharri|3',
   'Xhamia e Sinan Pashës|Sinan Pasha|3',
  ]},
  {'code': '01.04.13', 'frage': 'Përmend një vend bregdetar ose plazh në Shqipëri.', 'odg': [
   'Durrës|Durrësi|1', 'Sarandë|Saranda|1', 'Ksamil|Ksamili|1', 'Vlorë|Vlora|1', 'Shëngjin|Shëngjini|1', 'Dhërmi|Dhërmiu|1', 'Himarë|Himara|1',
   'Golem|Golemi|2', 'Velipojë|Velipoja|2', 'Jalë|Jala|2', 'Borsh|Borshi|2', 'Orikum|Oriku|2', 'Radhimë|Radhima|2', 'Zvërnec|Zvërneci|3',
   'Palasë|Palasa|3', 'Gjipe|Plazhi i Gjipesë|2', 'Drymades|Drimadhes|2', 'Qeparo|Qeparoi|3', 'Lukovë|Lukova|3', 'Divjakë|Divjaka|3',
   'Spille|Spilleja|3', 'Kepi i Rodonit|Rodoni|3', 'Karaburun|Gadishulli i Karaburunit|3', 'Sazan|Ishulli i Sazanit|3*', 'Llamani|Plazhi i Llamanit|3',
   'Pulëbardha|Plazhi i Pulëbardhës|4', 'Plazhi i Hamatit|Hamati|4', 'Porto Palermo||3*', 'Plazhi i Gjirit të Lalzit|Gjiri i Lalzit;Lalzi|2',
   'Mali i Robit||3', 'Shkëmbi i Kavajës||3', 'Plazhi i Kakomesë|Kakome|4', 'Plazhi i Gramës|Grama|4', 'Kepi i Stillos|Stillo|5',
  ]},
  {'code': '01.05.19', 'frage': 'Përmend një mal ose majë në Kosovë ose Shqipëri.', 'odg': [
   'Gjeravica|Maja e Gjeravicës|1', 'Bjeshkët e Nemuna|Alpet Shqiptare|1', 'Malet e Sharrit|Sharri|1', 'Pashtriku||1', 'Korabi|Maja e Korabit|1',
   'Tomori|Mali i Tomorrit|1', 'Dajti|Mali i Dajtit|1', 'Hajla||2', 'Luboteni|Maja e Lubotenit|2', 'Koproniku||3', 'Golesh||3',
   'Çiçavica||3', 'Zhleba|Mali i Zhlebit|3', 'Mokna||4*', 'Jezerca|Maja e Jezercës|2', 'Radohima|Maja e Radohimës|3', 'Shkëlzeni|Maja e Shkëlzenit|3',
   'Llogara|Qafa e Llogarasë|2', 'Thethi|Malet e Thethit|2', 'Valbona|Bjeshkët e Valbonës|2', 'Kopaoniku||3', 'Gramozi||4',
   'Mali i Gjerë||3', 'Çika|Maja e Çikës|3', 'Shebeniku||4*', 'Morava|Mali i Moravës|4', 'Rudoka||5', 'Gjallica||3',
  ]},
 ],
}
