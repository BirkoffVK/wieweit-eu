# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga IBER

Igra: Interrail liga IBER – igrači iz regije (ES, PT, AD, GI); odgovori na španjolskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na španjolskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30102_01 – Nombra una ciudad de Europa o Asia con más de un millón de habitantes.
Granice: Vale cualquier ciudad de Europa o Asia con más de un millón de habitantes dentro de sus límites municipales (no solo su área metropolitana); no valen regiones, provincias ni países.
Osnovni popis: Moscú; Londres; Madrid; París; Berlín; Roma; Estambul; Tokio; Pekín; Shanghái; Delhi; Bombay; Calcuta; Seúl; Bangkok; Yakarta; Manila; Dubái; Teherán; Bagdad; Riad; La Meca; Hamburgo; Múnich; Viena; Budapest; Varsovia; Praga; Barcelona; Milán; Kiev; Járkov; Minsk; Bucarest; Sofía; Belgrado; Colonia; Birmingham; San Petersburgo; Kazán; Samara; Ekaterimburgo; Nóvosibirsk; Cheliábinsk; Nizhni Nóvgorod; Ufá; Rostov del Don; Krasnoyarsk; Bakú; Tiflis; Ereván; Ankara; Esmirna; Bursa; Antalya; Adana; Konya; Gaziantep; Damasco; Alepo; Amán; Kabul; Karachi; Lahore; Daca; Chattogram; Hanói; Ciudad Ho Chi Minh; Kuala Lumpur; Singapur; Taipéi; Hong Kong; Osaka; Yokohama; Nagoya; Kioto; Busan; Yangón; Mandalay; Surabaya; Bandung; Medan; Chongqing; Cantón; Shenzhen; Tianjin; Wuhan; Chengdu; Taskent; Almatý; Ulán Bator; Omsk
Novi:
1. Odesa (Odessa)
2. Kayseri (Cesarea)
3. Mersin
4. Diyarbakır (Diyarbakir)
5. Şanlıurfa (Sanliurfa; Urfa)
6. Voronezh (Vorónezh)
7. Volgogrado (Volgogrado; Stalingrado)
8. Perm
9. Krasnodar
10. Shymkent (Chimkent)
11. Astaná (Nur-Sultán)
12. Nankín (Nanjing)
13. Harbin
14. Shenyang (Mukden)
15. Dalian
16. Qingdao (Tsingtao)
17. Jinan
18. Zhengzhou
19. Xi'an (Xian)
20. Hangzhou
21. Suzhou
22. Ningbo
23. Changsha
24. Kunming
25. Fuzhou
26. Xiamen
27. Hefei
28. Nanchang
29. Taiyuan
30. Shijiazhuang
31. Urumqi
32. Lanzhou
33. Guiyang
34. Nanning
35. Changchun
36. Wuxi
37. Dongguan
38. Foshan
39. Pionyang (Pyongyang)
40. Daegu (Taegu)
41. Incheon (Inchon)
42. Daejeon
43. Gwangju
44. Ulsan
45. Sapporo
46. Kobe
47. Fukuoka
48. Kawasaki
49. Saitama
50. Hiroshima
51. Sendai
52. Kitakyushu
53. Bangalore (Bengaluru)
54. Chennai (Madrás)
55. Hyderabad (Haidarabad)
56. Ahmedabad
57. Pune (Poona)
58. Surat
59. Jaipur
60. Lucknow (Lucnow)
61. Kanpur
62. Nagpur
63. Patna
64. Bhopal
65. Indore
66. Vadodara
67. Visakhapatnam
68. Agra
69. Faisalabad
70. Rawalpindi
71. Multan
72. Peshawar
73. Gujranwala
74. Islamabad
75. Khulna
76. Katmandú (Katmandu)
77. Phnom Penh (Nom Pen)
78. Da Nang
79. Hai Phong (Haiphong)
80. Can Tho
81. Quezon City
82. Davao
83. Semarang
84. Palembang
85. Makassar
86. Tangerang
87. Bekasi
88. Depok
89. Yeda (Jeddah)
90. Medina
91. Mashhad (Meshed)
92. Isfahán (Ispahán)
93. Shiraz
94. Tabriz (Tabrís)
95. Karaj
96. Basora
97. Mosul
98. Erbil (Arbil)
99. Doha
100. Sanaa (Saná)
101. Jerusalén
102. Kaohsiung
103. Taichung
104. Nuevo Taipéi
105. Tainan

### D30106_01 – Nombra un municipio del área metropolitana de Madrid, Barcelona, Lisboa u Oporto.
Granice: Cuenta cualquier municipio que forme parte de esas áreas metropolitanas, sea de España o de Portugal. No cuentan las ciudades centrales (Madrid, Barcelona, Lisboa, Oporto) ni los municipios fuera de estas áreas.
Osnovni popis: Sintra; Badalona; L'Hospitalet de Llobregat; Getafe; Alcobendas; Alcalá de Henares; Cascais; Almada; Amadora; Oeiras; Vila Nova de Gaia; Matosinhos; Loures; Odivelas; Seixal; Barreiro; Setúbal; Vila Franca de Xira; Maia; Valongo; Gondomar; Póvoa de Varzim; Vila do Conde; Santa Coloma de Gramenet; Sant Adrià de Besòs; Sant Cugat del Vallès; Rubí; Pozuelo de Alarcón; Las Rozas; Majadahonda; Boadilla del Monte; Leganés; Móstoles; Alcorcón; Torrejón de Ardoz; Rivas-Vaciamadrid; Mafra; Sesimbra; Alcochete; Moita; Espinho
Novi:
1. Fuenlabrada
2. Parla
3. Coslada
4. San Sebastián de los Reyes (San Sebastian de los Reyes)
5. San Fernando de Henares
6. Mejorada del Campo
7. Arganda del Rey
8. Pinto
9. Valdemoro
10. Collado Villalba
11. Villaviciosa de Odón
12. Tres Cantos
13. Torrelodones
14. Colmenar Viejo
15. Humanes de Madrid
16. Griñón
17. Velilla de San Antonio
18. Paracuellos de Jarama
19. Daganzo de Arriba
20. Algete
21. Brunete
22. Villanueva de la Cañada
23. Villanueva del Pardillo
24. Galapagar
25. Hoyo de Manzanares
26. Cornellà de Llobregat (Cornella de Llobregat)
27. El Prat de Llobregat (El Prat)
28. Sant Boi de Llobregat (Sant Boi)
29. Esplugues de Llobregat
30. Sant Feliu de Llobregat
31. Castelldefels
32. Viladecans
33. Gavà (Gava)
34. Sabadell
35. Terrassa
36. Mataró (Mataro)
37. Granollers
38. Cerdanyola del Vallès (Cerdanyola)
39. Ripollet
40. Montcada i Reixac (Montcada)
41. Badia del Vallès
42. Barberà del Vallès
43. Sant Just Desvern
44. Sant Joan Despí (Sant Joan Despi)
45. Santa Perpètua de Mogoda
46. Molins de Rei
47. Pallejà
48. Martorell
49. Montgat
50. Tiana
51. El Masnou
52. Premià de Mar
53. Sant Vicenç dels Horts
54. Cervelló
55. Begues
56. Montijo
57. Palmela
58. Santo Tirso
59. Trofa
60. Paredes
61. Arouca
62. Oliveira de Azeméis
63. Santa Maria da Feira
64. São João da Madeira (Sao Joao da Madeira)
65. Vale de Cambra

### D30203_01 – Nombra una capital de un país de Asia.
Granice: Cuenta la capital actual de cualquier país asiático, incluidos Oriente Medio, el Cáucaso y Asia Central; no cuentan ciudades que no son capital ni capitales de países europeos.
Osnovni popis: Tokio; Pekín; Seúl; Bangkok; Nueva Delhi; Yakarta; Manila; Hanói; Teherán; Bagdad; Damasco; Riad; Ankara; Kabul; Islamabad; Katmandú; Ulán Bator; Amán; Beirut; Doha; Kuwait; Manama; Abu Dabi; Mascate; Bakú; Ereván; Tiflis; Taskent; Astaná; Biskek; Dusambé; Asjabad; Vientián; Nom Pen; Daca; Colombo; Malé; Timbu; Bandar Seri Begawan; Kuala Lumpur; Singapur; Dili; Saná; Naipyidó
Novi:
1. Pionyang (Pyongyang)
2. Taipéi (Taipei)
3. Putrajaya
4. Rangún (Yangón)
5. Nicosia (Lefkosia)

### D30204_01 – Nombra un mar, golfo o estrecho de Europa o Asia.
Granice: Vale cualquier mar, golfo, bahía o estrecho con nombre situado en Europa o en Asia; no valen océanos, ríos, lagos, países ni ciudades.
Osnovni popis: Mar Mediterráneo; Mar Negro; Mar del Norte; Mar Báltico; Estrecho de Gibraltar; Bósforo; Mar Adriático; Mar Egeo; Mar Cantábrico; Mar Caspio; Golfo Pérsico; Golfo de Vizcaya; Dardanelos; Estrecho de Ormuz; Estrecho de Malaca; Canal de la Mancha; Mar del Japón; Mar Amarillo; Mar Arábigo; Mar Jónico; Mar Tirreno; Mar Balear; Mar de Alborán; Golfo de León; Golfo de Génova; Golfo de Cádiz; Golfo de Bengala; Golfo de Nápoles; Golfo de Valencia; Estrecho de Messina; Mar Ligur; Mar Céltico; Mar de Irlanda; Mar de Azov; Mar Blanco; Mar de Mármara; Mar de Barents; Golfo de Finlandia; Golfo de Botnia; Golfo de Riga; Golfo de Corinto; Golfo de Omán; Golfo de Tarento; Estrecho de Otranto; Estrecho de Bonifacio; Estrecho de Kerch; Estrecho de Øresund; Gran Belt; Estrecho de Taiwán; Estrecho de Corea; Mar de China Oriental; Mar de China Meridional; Mar de Kara; Mar de Láptev; Golfo de Trieste
Novi:
1. Mar Rojo
2. Mar de Arabia
3. Mar de Creta
4. Mar de Tracia
5. Mar de Cerdeña
6. Mar de Noruega
7. Mar de Okhotsk (Mar de Ojotsk)
8. Mar de Bering
9. Mar de Siberia Oriental
10. Mar de Chukotka
11. Mar de Wadden (Mar de Frisia)
12. Mar de las Hébridas
13. Mar de Andamán
14. Mar de Célebes
15. Mar de Java
16. Mar de Banda
17. Mar de Timor
18. Mar de Sulu
19. Mar de Filipinas
20. Mar de Flores
21. Mar Interior de Seto
22. Golfo de Tailandia (Golfo de Siam)
23. Golfo de Tonkín (Golfo de Tonquín)
24. Golfo de Adén
25. Golfo de Aqaba (Golfo de Áqaba)
26. Golfo de Suez
27. Golfo de Cambay (Golfo de Khambhat)
28. Golfo de Kutch
29. Golfo de Mannar
30. Golfo de Salónica (Golfo Termaico)
31. Golfo Sarónico
32. Golfo de Patras
33. Golfo de Rosas (Golfo de Roses)
34. Golfo de Almería
35. Golfo de Venecia
36. Golfo de Quarnero (Golfo de Kvarner)
37. Golfo de Gaeta
38. Golfo de Cagliari
39. Golfo de Orosei
40. Golfo de Policastro
41. Golfo de Bothnia
42. Golfo de Dánzig (Golfo de Gdansk)
43. Golfo de Morbihan
44. Estrecho de Bering
45. Estrecho de Bab el-Mandeb
46. Estrecho de Sonda
47. Estrecho de Lombok
48. Estrecho de Singapur
49. Estrecho de Palk
50. Estrecho de Tsushima
51. Estrecho de Tsugaru
52. Estrecho de La Pérouse
53. Estrecho de Skagerrak (Skagerrak)
54. Kattegat (Cattegat)
55. Pequeño Belt
56. Canal de San Jorge
57. Canal del Norte
58. Canal de Bristol
59. Estrecho de Menai
60. Pentland Firth
61. Estrecho de Menorca (Canal de Menorca)
62. Mar de Liguria
63. Mar de Irlanda del Norte
64. Mar Muerto
65. Mar de Aral

### D30205_01 – Nombra un río muy largo de Asia
Granice: Vale cualquier río que fluya sobre todo por Asia, incluidos los que Asia comparte con Europa (p. ej. Ural). No valen ríos europeos como el Volga o el Danubio.
Osnovni popis: Yangtsé; Ganges; Tigris; Éufrates; Huang He; Mekong; Brahmaputra; Indo; Amur; Lena; Ob; Yenisei; Irtysh; Amu Daria; Syr Daria; Irawadi; Salween; Kolimá; Tarim; Songhua; Ural
Novi:
1. Río Perla (Zhujiang; Pearl)
2. Río Rojo (Hong He)
3. Chao Phraya
4. Godavari
5. Krishna
6. Yamuna (Jumna)
7. Narmada
8. Kaveri (Cauvery)
9. Mahanadi
10. Sutlej
11. Jhelum
12. Chenab
13. Ravi
14. Beas
15. Helmand
16. Kura
17. Araks (Aras)
18. Ili
19. Tobol
20. Ishim
21. Angará (Angara)
22. Vilyuy
23. Aldán (Aldan)
24. Indigirka
25. Anadyr
26. Yalu
27. Tumen
28. Han
29. Naktong
30. Orontes (Asi)
31. Jordán (Jordan)
32. Chatt al-Arab (Shatt al-Arab)
33. Karún (Karun)
34. Kızılırmak (Kizilirmak)
35. Sakarya
36. Hari Rud
37. Zeravshan
38. Kapuas
39. Mahakam
40. Barito
41. Chindwin
42. Sittang
43. Rajang
44. Xi Jiang (Xijiang)
45. Han Shui (Hanshui)
46. Min Jiang (Minjiang)
47. Wei He (Río Wei)
48. Huai He (Río Huai)
49. Liao He (Río Liao)
50. Usuri (Ussuri)
51. Selenga
52. Argún (Argun)
53. Hooghly (Hugli)
54. Kosi
55. Gandak
56. Tapti
57. Kamchatka
58. Olenyok

### D30401_01 – Nombra un lago de montaña de la península ibérica (España, Portugal, Andorra o Gibraltar) al que se llega a pie por un sendero
Granice: Cuentan solo lagos naturales o glaciares de alta montaña (aprox. desde 1.500 m) a los que se accede caminando; no cuentan embalses, lagos junto a carreteras ni lagos al lado de un pueblo.
Osnovni popis: Laguna de Peñalara; Laguna Grande de Gredos; Laguna Negra de Urbión; Ibón de Plan; Ibón de Anayet; Lagoa Comprida; Lagos de Saliencia; Ibón de Bachimaña; Lagoa Seca
Novi:
1. Estany de Sant Maurici (Estany de Sant Maurici)
2. Ibón de Estanés
3. Ibón de Acherito
4. Ibón de Respomuso (Ibón de Respumoso)
5. Ibón de Ip
6. Ibón de Escalar
7. Ibón de Llauset (Ibón de Llauset)
8. Ibones de Cregüeña (Lagos de Cregüeña)
9. Ibón de Marboré (Lago de Marboré)
10. Ibón de Tebarray
11. Ibón de Brazato
12. Ibón de Urdiceto
13. Estany Gran d'Amitges (Estany d'Amitges)
14. Estany de Colomers (Estanys de Colomers)
15. Estany de Certascan (Estany de Certascan)
16. Estany de Mariolo
17. Estany Negre
18. Estany de Baborte
19. Estany Llong
20. Estanys de Tristaina (Estany de Tristaina)
21. Estany de l'Illa
22. Estany de Pessons (Estanys de Pessons)
23. Estanys de Juclar (Estany de Juclà)
24. Estany de Siscaró
25. Estany Primer
26. Estany de Montmalús
27. Laguna de la Caldera (Laguna de Caldera)
28. Laguna de Río Seco
29. Laguna de las Yeguas
30. Laguna de Vacares
31. Laguna de Aguas Verdes
32. Laguna del Barco
33. Laguna de los Caballeros
34. Laguna Grande de Neila (Laguna de Neila)
35. Laguna Negra de Neila
36. Laguna de los Pájaros
37. Laguna de Claveles
38. Laguna Larga
39. Lago del Valle
40. Lago de Cerveriz
41. Lago de Calabazosa (Lago de la Cueva)
42. Lago de Truchillas
43. Lagoa Escura
44. Lagoa Redonda
45. Lagoa Longa

### D30403_01 – Nombra una isla famosa como destino de vacaciones para los turistas de Iberia.
Granice: Vale cualquier isla con nombre propio en un mar u océano que visitan turistas de la región, también las de España y Portugal; no valen penínsulas, ciudades ni archipiélagos enteros.
Osnovni popis: Mallorca; Ibiza; Menorca; Formentera; Tenerife; Gran Canaria; Lanzarote; Fuerteventura; La Gomera; La Palma; Madeira; Porto Santo; Creta; Rodas; Corfú; Cefalonia; Zakynthos; Santorini; Mykonos; Paros; Naxos; Kos; Córcega; Cerdeña; Sicilia; Elba; Capri; Ischia; Malta; Gozo; Djerba; Lampedusa; Hvar; Brač; Krk; Cuba
Novi:
1. El Hierro
2. Cabrera
3. Tabarca (Isla de Tabarca)
4. La Graciosa
5. Isla de Lobos
6. Isla de Arousa
7. Isla de Ons
8. Isla de Sálvora
9. Isla de San Simón
10. Isla de Santa Clara
11. Isla Dragonera (Sa Dragonera)
12. Es Vedrà
13. Isla de Espalmador
14. Terceira
15. São Miguel (Sao Miguel)
16. Pico
17. Faial
18. São Jorge
19. Santa María
20. Flores
21. Corvo
22. Berlengas (Isla Berlenga)
23. Ilha da Culatra (Culatra)
24. Ilha de Tavira
25. Ilha Deserta
26. Ilha de Armona
27. Chipre
28. Tasos
29. Samotracia
30. Lesbos
31. Quíos
32. Samos
33. Ítaca
34. Léucade (Lefkada)
35. Paxos
36. Skiathos
37. Skopelos
38. Antiparos
39. Milos
40. Ios
41. Sifnos
42. Serifos
43. Tinos
44. Andros
45. Amorgos
46. Karpathos
47. Egina
48. Hydra
49. Poros
50. Spetses
51. Skyros
52. Korčula
53. Vis
54. Lošinj
55. Cres
56. Pag
57. Mljet
58. Lastovo
59. Pantelleria
60. Salina
61. Lípari
62. Stromboli
63. Vulcano
64. Procida
65. Giglio
66. Ponza
67. La Maddalena
68. Ustica
69. Favignana
70. Murano
71. Burano
72. Belle-Île (Belle-Ile)
73. Île de Ré (Isla de Ré)
74. Oléron
75. Porquerolles
76. Gran Bretaña
77. Irlanda
78. Jersey
79. Guernsey
80. Isla de Wight
81. Puerto Rico
82. Jamaica
83. República Dominicana
84. Isla Margarita
85. Aruba
86. Curazao
87. Barbados
88. Trinidad
89. Antigua
90. Cozumel
91. Isla Mujeres
92. Holbox
93. Bali
94. Phuket
95. Zanzíbar
96. Mauricio
97. Reunión
98. Sal (Isla de Sal)
99. Boa Vista
100. Santiago
101. São Vicente
102. Santo Antão
103. Fogo
104. Maio
105. São Tomé
106. Príncipe

### D30501_01 – Nombra un objeto o prenda que conviene meter en la maleta para unas vacaciones de playa.
Granice: Cuenta cualquier objeto o prenda de ropa que se lleve para la playa; no cuenta comida ni bebida.
Osnovni popis: Bañador; Bikini; Crema solar; Gafas de sol; Toalla de playa; Chanclas; Sombrero; Gorra; Camiseta; Pantalón corto; Vestido ligero; Sombrilla plegable; Bolsa de playa; Protector labial; Repelente de mosquitos; Pareo; Gafas de buceo; Pala y cubo; Esterilla de playa; Colchoneta hinchable; Tubo de buceo; Gel de aloe vera; Botella reutilizable; Libro; Nevera portátil; Pinzas para la toalla
Novi:
1. Mochila
2. Cámara de fotos (Cámara)
3. Móvil (Teléfono móvil; Smartphone)
4. Cargador (Cargador del móvil)
5. Funda impermeable para el móvil (Funda estanca)
6. Bolsa estanca
7. Aftersun (After sun; Crema hidratante después del sol)
8. Aletas
9. Tabla de surf
10. Bodyboard
11. Pelota de playa (Balón de playa; Pelota)
12. Frisbee (Disco volador)
13. Cometa
14. Hamaca
15. Silla de playa (Silla plegable)
16. Tumbona
17. Parasol (Sombrilla)
18. Toalla de microfibra
19. Camisa de lino
20. Pantalones de lino
21. Falda
22. Camiseta de tirantes (Camiseta sin mangas)
23. Sandalias
24. Zapatillas de agua (Escarpines; Calzado de agua)
25. Camiseta de licra (Camiseta UV)
26. Neopreno
27. Pañuelo
28. Riñonera
29. Ropa de recambio (Muda)
30. Ropa interior
31. Pijama
32. Neceser (Bolsa de aseo)
33. Cepillo de dientes
34. Champú
35. Gel de ducha
36. Peine
37. Gomas del pelo (Coletero)
38. Pasador
39. Bolsa de basura
40. Bolsa de plástico
41. Candado
42. Cartera
43. Documentación (DNI)
44. Chaqueta fina (Sudadera)
45. Ropa de abrigo ligera
46. Bote de cremas
47. Toallitas húmedas
48. Pañuelos de papel (Kleenex)
49. Cuaderno
50. Auriculares
51. Altavoz portátil (Altavoz bluetooth)
52. Balón
53. Palas de padel
54. Bolsa isotérmica
55. Hielo
56. Visera
57. Pulsera impermeable
58. Gafas de agua

### D30804_01 – Nombra un tejido o textil de decoración que haya en una casa, como cortinas, cojines o alfombras.
Granice: Vale cualquier textil doméstico de decoración o uso en la casa (salón, cocina, baño, entrada); no vale ropa de cama, ropa personal ni muebles.
Osnovni popis: Cortina; Cojín; Alfombra; Mantel; Tapiz; Servilleta; Moqueta; Felpudo; Visillo; Estor; Funda de sofá; Cortina de ducha; Paño de cocina; Camino de mesa
Novi:
1. Toalla (Toalla de baño)
2. Alfombrilla de baño (Alfombrilla)
3. Manta (Manta de sofá)
4. Plaid
5. Funda de cojín
6. Mantelería
7. Mantel individual (Salvamanteles)
8. Cortina de baño
9. Cortinas de cocina
10. Cenefa
11. Tapete (Tapete de ganchillo)
12. Centro de mesa
13. Cubremesa
14. Delantal
15. Guante de cocina (Manopla)
16. Agarradera
17. Trapo (Trapo de cocina)
18. Bayeta
19. Paño
20. Funda de silla
21. Funda de sillón
22. Estera
23. Esterilla
24. Alfombra de yute
25. Alfombrilla de entrada
26. Gobelino
27. Cortina de puerta
28. Pantalla de lámpara de tela
29. Cortina enrollable
30. Cortina de lamas
31. Colgadura
32. Toalla de mano (Toalla de manos)
33. Albornoz
34. Funda de la tabla de planchar
35. Cobertor de sofá
36. Pie de cama
37. Guardapolvos

### D30906_01 – Nombra un aperitivo salado de bolsa o a granel (patatas fritas, frutos secos, palomitas u otro similar) que se venda en al menos dos países de la región.
Granice: Cuentan los aperitivos salados como patatas fritas, frutos secos, palomitas o nachos vendidos en dos o más países de la región. No cuentan los dulces, las chocolatinas ni las comidas completas, y un sabor por sí solo (p. ej. "jamón") no basta.
Osnovni popis: Lay's; Pringles; Doritos; Cheetos; Ruffles; Nachos; Palomitas; Cacahuetes; Almendras; Pistachos; Anacardos; Avellanas; Nueces; Pipas de girasol; Pretzels; Kettle Chips
Novi:
1. Gusanitos
2. Ganchitos
3. Kikos (Maíz frito)
4. Cortezas de cerdo (Chicharrones)
5. Torreznos
6. Tostitos
7. Fritos
8. Takis
9. Sensations
10. Habas fritas
11. Garbanzos tostados
12. Altramuces (Tremoços)
13. Palitos de pan (Grissini)
14. Rosquilletas
15. Cheese Tris
16. Tortitas de arroz
17. Mini Cheddars
18. Twiglets
19. Monster Munch
20. Wotsits
21. Quavers
22. Hula Hoops
23. Walkers
24. Bugles
25. Matutano
26. Risi
27. Facundo
28. Snatt's
29. Grefusa
30. Mezcla de frutos secos (Frutos secos variados)
31. Cacahuetes salados (Cacahuetes fritos)
32. Cacahuetes con cáscara
33. Almendras fritas (Almendras saladas)
34. Nueces de la India
35. Nueces de macadamia (Macadamia)
36. Maíz tostado (Maíz tostado con sal)
37. Palomitas saladas (Pop corn; Popcorn)
38. Patatas fritas (Patatas chips; Chips)
39. Patatas onduladas
40. Aros de cebolla
41. Snack de queso
42. Triangulitos (Triángulos de maíz)

### D31002_01 – Nombra un modelo de coche totalmente eléctrico a la venta en Iberia.
Granice: Solo cuentan coches de pasajeros 100 % eléctricos (sin híbridos enchufables ni de gasolina). Se da un modelo por respuesta; una marca sola no cuenta.
Osnovni popis: Tesla Model 3; Tesla Model Y; Tesla Model S; Tesla Model X; Nissan Leaf; Renault Zoe; Renault 5 E-Tech; Renault Megane E-Tech; Hyundai Ioniq 5; Hyundai Kona Electric; Kia EV6; Kia e-Niro; Volkswagen ID.3; Volkswagen ID.4; Cupra Born; Skoda Enyaq; Peugeot e-208; Peugeot e-2008; Opel Corsa-e; Citroën ë-C4; Fiat 500e; Mini Cooper SE; BMW iX; BMW i4; Mercedes-Benz EQA; Audi e-tron; Audi Q4 e-tron; Porsche Taycan; Ford Mustang Mach-E; Volvo EX30; Polestar 2; MG4; BYD Atto 3; BYD Dolphin; Dacia Spring; Smart EQ fortwo
Novi:
1. Nissan Ariya
2. Renault Twingo E-Tech
3. Renault Kangoo E-Tech
4. Renault Scenic E-Tech
5. Renault Twizy
6. Peugeot e-308
7. Peugeot e-3008
8. Peugeot e-5008
9. Citroën ë-C3
10. Citroën ë-Berlingo
11. Citroën Ami
12. Opel Mokka-e
13. Opel Astra Electric
14. Fiat 600e
15. Hyundai Ioniq 6
16. Hyundai Inster
17. Kia EV3
18. Kia EV9
19. Kia Soul EV
20. Volkswagen ID.5
21. Volkswagen ID.7
22. Volkswagen ID. Buzz
23. Volkswagen e-Golf
24. Volkswagen e-up!
25. Skoda Elroq
26. Seat Mii Electric
27. Cupra Tavascan
28. Audi Q8 e-tron
29. Audi e-tron GT
30. Audi Q6 e-tron
31. BMW i3
32. BMW i5
33. BMW i7
34. BMW iX1
35. BMW iX3
36. Mini Aceman
37. Mini Countryman Eléctrico
38. Mercedes-Benz EQB
39. Mercedes-Benz EQC
40. Mercedes-Benz EQE
41. Mercedes-Benz EQS
42. Smart #1
43. Smart #3
44. Volvo EX40
45. Volvo C40 Recharge
46. Volvo EX90
47. Polestar 3
48. Polestar 4
49. MG ZS EV
50. MG5 Eléctrico
51. MG Marvel R
52. BYD Seal
53. BYD Han
54. BYD Tang
55. BYD Atto 2
56. Lexus UX 300e
57. Toyota bZ4X
58. Subaru Solterra
59. Mazda MX-30
60. Honda e
61. Jaguar I-Pace
62. Leapmotor T03
63. Leapmotor C10
64. Xpeng G6
65. Zeekr 001
66. DS 3 E-Tense
67. Alfa Romeo Junior Elettrica
68. Jeep Avenger Electric
69. Ford Explorer Electric
70. Ford Puma Gen-E
71. Porsche Macan Eléctrico
72. Lotus Eletre
73. Hyundai Ioniq Electric

### D31002_02 – Nombra una marca que fabrique o venda furgonetas, camiones o autobuses en Iberia.
Granice: Cuenta cualquier marca que ofrezca vehículos comerciales (furgonetas, camiones o autobuses) en Iberia, aunque también fabrique turismos. No cuentan modelos sueltos ni marcas que solo fabriquen turismos.
Osnovni popis: Mercedes-Benz; Volkswagen; Ford; Renault; Peugeot; Citroën; Fiat; Opel; Toyota; Nissan; Hyundai; Kia; Iveco; Volvo; Scania; MAN; DAF; Isuzu; Mitsubishi Fuso; Hino; Yutong; King Long; Higer; Temsa; Solaris; Irizar; Setra; Maxus; Piaggio
Novi:
1. Pegaso
2. Barreiros
3. Ebro
4. Santana
5. Tatra
6. Tata
7. Ashok Leyland
8. Neoplan
9. Van Hool
10. EvoBus
11. Sunsundegui
12. Beulas
13. Castrosua
14. Unvi
15. Ayats
16. Indcar
17. Noge
18. Mack
19. Kenworth
20. Freightliner
21. Foton
22. Dongfeng
23. Shacman
24. Sinotruk
25. JAC
26. LDV
27. Heuliez
28. Karsan
29. BYD
30. Goupil
31. Mahindra
32. Suzuki
33. Daihatsu
34. UD Trucks
35. Alexander Dennis
36. Wrightbus
37. Optare

### D31006_02 – Nombra una tienda de electrónica o electrodomésticos de cadena conocida en España, Portugal, Andorra o Gibraltar.
Granice: Solo cadenas o grandes tiendas conocidas que vendan electrónica o electrodomésticos; no tiendas de barrio, tiendas online sin local ni marcas de productos.
Osnovni popis: MediaMarkt; El Corte Inglés; Fnac; Worten; Carrefour; Phone House; PcComponentes; Alcampo; Euronics; Radio Popular
Novi:
1. Conforama
2. Miró (Mirò)
3. Tien21 (Tien 21)
4. Expert
5. Electro Depot
6. Milar
7. PC City
8. PC Box
9. Coolmod
10. Mi Store (Xiaomi Store)
11. Apple Store
12. Movistar
13. Vodafone
14. Hipercor
15. Eroski
16. Continente
17. Chip7
18. Globaldata
19. PC Diga
20. Nanochip
21. Pixmania
22. Maxmat
23. Sonivel

### D31301_01 – Nombra una película o serie de espías o agentes secretos que se conozca en España, Portugal, Andorra o Gibraltar.
Granice: Vale el título de una película o serie cuyo tema principal son espías o agentes secretos, sin importar el país de origen; no valen solo nombres de personajes.
Osnovni popis: Misión imposible; Goldfinger; Skyfall; Casino Royale; 007 contra el Dr. No; Operación Trueno; El espía que me amó; El caso Bourne; Kingsman: Servicio secreto; Homeland; Mata Hari; Espías como nosotros; Alias; The Americans; Killing Eve; El expediente Ipcress; El agente de C.I.P.O.L.
Novi:
1. Desde Rusia con amor
2. Vive y deja morir
3. Diamantes para la eternidad
4. El hombre de la pistola de oro
5. Solo se vive dos veces
6. Al servicio secreto de su Majestad
7. Moonraker
8. Solo para sus ojos
9. Octopussy
10. Panorama para matar
11. Alta tensión
12. Licencia para matar
13. GoldenEye
14. El mañana nunca muere
15. El mundo nunca es suficiente
16. Muere otro día
17. Quantum of Solace
18. Spectre
19. Sin tiempo para morir
20. La supremacía Bourne
21. El ultimátum de Bourne
22. Jason Bourne
23. El topo
24. El espía que surgió del frío
25. Los 39 escalones
26. Con la muerte en los talones
27. Atómica
28. Salt
29. Mr. y Mrs. Smith
30. Spy
31. Johnny English
32. Agente 86 (Superagente 86)
33. Austin Powers
34. True Lies
35. Tenet
36. Los Vengadores
37. Agentes de S.H.I.E.L.D.
38. Chuck
39. La Femme Nikita (Nikita)
40. Archer
41. Slow Horses
42. El infiltrado (Night Manager)
43. Jack Ryan
44. Berlin Station
45. Burn Notice (Sin identidad)
46. Anacleto: Agente secreto (Anacleto agente secreto)
47. Mortadelo y Filemón
48. Spy Game (Juego de espías)

### D31506_01 – Nombra un deporte que practicaban los niños durante las vacaciones de verano (años 70 a 2000) en España, Portugal, Andorra o Gibraltar.
Granice: Vale cualquier deporte que los niños practicaban en verano, en la calle, la playa, la piscina, un club o un campamento; no cuentan los deportes que solo se veían en la tele como espectáculo de adultos.
Osnovni popis: Fútbol; Natación; Baloncesto; Ciclismo; Voleibol; Patinaje; Tenis de mesa; Balonmano; Atletismo; Hockey sobre patines; Surf; Tenis; Bádminton; Waterpolo; Kárate; Judo; Piragüismo; Pelota vasca; Tiro con arco
Novi:
1. Fútbol sala (Futsal)
2. Pádel (Padel)
3. Gimnasia rítmica
4. Gimnasia artística (Gimnasia)
5. Rugby
6. Béisbol
7. Voley playa (Vóley playa; Voleibol de playa)
8. Palas (Palas de playa)
9. Frontenis
10. Petanca (Bolos)
11. Skateboarding (Monopatín; Skate)
12. BMX
13. Esquí acuático
14. Vela (Optimist)
15. Windsurf
16. Remo
17. Buceo (Snorkel)
18. Equitación (Hípica)
19. Golf
20. Minigolf
21. Esgrima
22. Boxeo
23. Taekwondo
24. Aikido
25. Saltos de trampolín (Saltos)
26. Natación sincronizada
27. Squash
28. Frisbee
29. Escalada
30. Senderismo
31. Triatlón
32. Paddle surf (Surf de remo)
33. Bodyboard
34. Kitesurf
35. Cricket
36. Hockey sobre hierba
37. Salto de comba (Comba)
38. Orientación
39. Lucha (Lucha libre)

### D31604_01 – Nombra un lenguaje de programación.
Granice: Cuenta cualquier lenguaje de programación con nombre propio. No cuentan frameworks, librerías, programas ni lenguajes de marcado como HTML o CSS.
Osnovni popis: Python; Java; JavaScript; C; C++; C#; PHP; TypeScript; Ruby; Go; Rust; Kotlin; Swift; Visual Basic; BASIC; Scratch; Pascal; Delphi; Perl; R; Lua; Dart; Scala; Haskell; Lisp; Prolog; Fortran; Bash; Ensamblador; Objective-C; COBOL; Logo; Julia; Erlang; Elixir; Ada; Groovy; Clojure
Novi:
1. SQL
2. MATLAB
3. Smalltalk
4. ALGOL
5. APL
6. Forth
7. Rexx
8. Tcl
9. AWK
10. PowerShell
11. Zig
12. Nim
13. Crystal
14. F#
15. OCaml
16. Racket
17. Scheme
18. Eiffel
19. Simula
20. ABAP
21. Solidity
22. Mojo
23. VBA
24. VB.NET
25. PL/SQL
26. Transact-SQL
27. Verilog
28. VHDL
29. LabVIEW
30. Processing
31. CoffeeScript
32. Elm
33. Modula-2
34. Oberon
35. PL/I
36. Brainfuck
37. LOLCODE
38. Raku
39. Perl 6
40. Wolfram
41. Mathematica
42. Stata
43. SAS
44. GW-BASIC
45. Visual FoxPro
46. dBase
47. Clipper
48. RPG
49. JCL
50. G-code
51. D
52. Pike
53. Io
54. Hack
55. Apex
56. Ceylon
57. Chapel
58. Gleam
59. Vala

### D31801_01 – Nombra clubes de España o Portugal que hayan disputado la Liga de Campeones de la UEFA.
Granice: Cuenta cualquier club de España o Portugal que haya jugado al menos un partido de la Liga de Campeones, incluida la fase previa; no cuentan la Liga Europa ni la Conference League.
Osnovni popis: Real Madrid; FC Barcelona; Benfica; FC Porto; Atlético de Madrid; Sporting CP; Sevilla FC; Valencia CF; Villarreal CF; Athletic Club; RC Deportivo de La Coruña; RC Celta de Vigo; Málaga CF; Girona FC; SC Braga; Boavista FC
Novi:
1. Real Sociedad
2. Real Betis (Betis)
3. CA Osasuna (Osasuna)

### D31901_01 – Nombra una ciudad que haya sido sede de unos Juegos Olímpicos de verano o de invierno.
Granice: Vale cualquier ciudad que haya organizado al menos una edición de los Juegos Olímpicos de verano o de invierno; no valen países enteros ni ciudades que solo fueron candidatas.
Osnovni popis: Barcelona; París; Londres; Atenas; Pekín; Río de Janeiro; Tokio; Los Ángeles; Sídney; Roma; Múnich; Montreal; Moscú; Seúl; Ciudad de México; Atlanta; Berlín; Ámsterdam; Estocolmo; Helsinki; Melbourne; Amberes; San Luis; Sochi; Turín; Vancouver; Salt Lake City; Nagano; Lillehammer; Albertville; Calgary; Sarajevo; Sapporo; Innsbruck; Grenoble; Oslo; Garmisch-Partenkirchen; Cortina d'Ampezzo; Chamonix; San Moritz; Lake Placid; PyeongChang
Novi:
1. Squaw Valley (Olympic Valley)
2. Milán (Milan)

### D31903_01 – Nombra una marca de ropa o material deportivo que se venda en la península ibérica.
Granice: Vale cualquier marca de ropa, calzado o equipamiento deportivo, internacional o local, que se venda en España, Portugal, Andorra o Gibraltar. No valen tiendas que no tengan marca propia, ni nombres de deportistas o equipos.
Osnovni popis: Nike; Adidas; Puma; Reebok; Under Armour; New Balance; Asics; Joma; Kelme; Umbro; Kappa; Fila; Lotto; Diadora; Mizuno; Salomon; The North Face; Quechua; Munich; Victoria; Hummel; Le Coq Sportif; Ellesse; Champion; Speedo; Arena; Head; Wilson; Babolat; Yonex; Spalding; Mikasa; Quiksilver; Billabong; Rip Curl; Columbia
Novi:
1. Decathlon
2. Kipsta
3. Domyos
4. Nabaiji
5. Kalenji
6. Forclaz
7. Wedze
8. Tribord
9. Rossignol
10. Atomic
11. Fischer
12. Völkl (Volkl)
13. Dynastar
14. Black Diamond
15. Petzl
16. Mammut
17. Jack Wolfskin
18. Berghaus
19. Millet
20. Lafuma
21. Trangoworld
22. Ternua
23. Altus
24. Astore
25. Boreal
26. Hi-Tec
27. Merrell
28. Hoka
29. Brooks
30. Saucony
31. On Running (On)
32. Skechers
33. Vans
34. Converse
35. Oakley
36. Roxy
37. O'Neill
38. Volcom
39. Havaianas
40. Gola
41. Mitre
42. Select
43. Molten
44. Rawlings
45. Callaway
46. TaylorMade
47. Titleist
48. Ping
49. Slazenger
50. Dunlop
51. Prince
52. J'hayber
53. Luanvi
54. Rox
55. Paredes
56. Sergio Tacchini
57. Lonsdale
58. Everlast
59. Venum
60. Gymshark
61. Lululemon
62. Fabletics
63. Uhlsport
64. Erima
65. Jako
66. Macron
67. Errea
68. Legea
69. Patrick
70. Craft
71. Odlo
72. Zoot
73. Buff
74. Vibram
75. Reusch

### D32002_01 – Nombra una raza de perro grande o gigante.
Granice: Vale cualquier raza conocida por su tamaño grande o gigante; no valen mestizos ni un perro concreto.
Osnovni popis: San Bernardo; Gran Danés; Mastín; Terranova; Rottweiler; Bullmastiff; Bernés de la montaña; Mastín del Pirineo; Gran Pirineo; Lebrel irlandés; Leonberger; Mastín napolitano; Dogo argentino; Alano; Komondor; Dogo canario
Novi:
1. Pastor alemán
2. Labrador (Labrador retriever)
3. Golden retriever
4. Dóberman (Doberman)
5. Bóxer (Boxer)
6. Husky siberiano (Husky)
7. Malamute de Alaska
8. Pastor belga (Malinois)
9. Pastor australiano
10. Setter irlandés
11. Pointer
12. Dálmata
13. Weimaraner
14. Braco alemán
15. Galgo español (Galgo)
16. Galgo afgano (Lebrel afgano)
17. Borzoi (Lebrel ruso)
18. Lebrel escocés (Deerhound)
19. Saluki
20. Rhodesian Ridgeback (Ridgeback de Rodesia)
21. Cane Corso
22. Dogo de Burdeos
23. Boerboel
24. Fila brasileiro
25. Kangal
26. Pastor del Cáucaso
27. Pastor de Asia Central
28. Akita (Akita inu)
29. Akita americano
30. Bobtail (Pastor inglés antiguo)
31. Collie
32. Kuvasz
33. Hovawart
34. Landseer
35. Mastín tibetano
36. Perro de presa mallorquín (Ca de Bou)
37. Cão da Serra da Estrela (Perro de la Sierra de la Estrella)
38. Rafeiro do Alentejo
39. Cão de Castro Laboreiro
40. Perdiguero de Burgos
41. Pachón navarro
42. Pastor leonés (Carea leonés)
43. Pastor vasco
44. Pastor maremmano abruzzese (Maremmano)
45. Pastor de Brie
46. Beauceron
47. Schnauzer gigante
48. Perro de agua portugués
49. Pastor suizo blanco

### D32006_01 – Nombra un animal que se suele tener como mascota en casa.
Granice: Solo animales que la gente tiene habitualmente como mascota en casa; no animales de granja ni salvajes.
Osnovni popis: Perro; Gato; Conejo; Hámster; Cobaya; Canario; Periquito; Pez dorado; Loro; Tortuga; Hurón; Rata; Chinchilla; Iguana; Jerbo; Agapornis; Cacatúa
Novi:
1. Conejo enano
2. Erizo africano
3. Pez betta (Pez luchador)
4. Peces tropicales
5. Guppy
6. Carpa koi (Koi)
7. Pez gato
8. Ratón
9. Degú
10. Ardilla listada
11. Lagarto
12. Gecko leopardo (Gecko)
13. Camaleón
14. Dragón barbudo
15. Serpiente (Pitón real)
16. Serpiente del maíz
17. Tarántula
18. Axolotl
19. Rana
20. Tritón
21. Cangrejo ermitaño
22. Ninfa (Carolina)
23. Diamante mandarín (Pinzón)
24. Jilguero
25. Loro gris (Yaco)
26. Guacamayo
27. Mandarín
28. Cerdo vietnamita (Mini pig)
29. Petauro del azúcar
30. Tortuga de agua (Tortuga de Florida)
31. Insecto palo
32. Hámster ruso
33. Hámster sirio

### D32203_01 – Nombra una ley, principio o efecto físico con nombre fijo que se enseña en el colegio o instituto.
Granice: Cuentan solo leyes, principios y efectos de la física con nombre fijo (normalmente el de su descubridor) que se estudian en secundaria o bachillerato; no cuentan unidades, instrumentos, fórmulas sueltas ni conceptos de química o biología.
Osnovni popis: Principio de Arquímedes; Efecto fotoeléctrico; Leyes de Newton; Ley de la gravitación universal; Efecto Doppler; Ley de Ohm; Ley de Hooke; Ley de Coulomb; Principio de Pascal; Ley de Boyle-Mariotte; Ley de Snell; Ley de Faraday; Efecto Venturi; Efecto Magnus; Principio de incertidumbre de Heisenberg; Efecto Joule; Ley de Gay-Lussac; Ley de Charles; Ley de Lenz; Ley de Kirchhoff; Principio de Fermat; Principio de Bernoulli; Efecto Coriolis
Novi:
1. Leyes de Kepler (Ley de Kepler)
2. Ley de Stefan-Boltzmann
3. Ley de Wien (Ley del desplazamiento de Wien)
4. Ley de Planck
5. Ley de Ampère (Ley de Ampere)
6. Ley de Gauss
7. Ley de Biot-Savart
8. Fuerza de Lorentz (Ley de Lorentz)
9. Efecto Zeeman
10. Efecto Hall
11. Efecto Compton
12. Efecto Peltier
13. Efecto Seebeck
14. Efecto Tyndall
15. Efecto Casimir
16. Efecto Cherenkov
17. Efecto Raman
18. Efecto Meissner
19. Efecto Leidenfrost
20. Efecto túnel (Efecto tunel)
21. Principio de Huygens
22. Principio de exclusión de Pauli (Principio de Pauli)
23. Principio de superposición
24. Principio de equivalencia
25. Principio de relatividad de Galileo (Relatividad de Galileo)
26. Teorema de Torricelli (Principio de Torricelli)
27. Ley de Stokes
28. Ley de Poiseuille
29. Ley de Hubble
30. Ley de Fourier
31. Ley de enfriamiento de Newton
32. Ley de Malus
33. Ley de Brewster
34. Ley de Bragg
35. Ley de Dulong-Petit
36. Leyes de la termodinámica (Principios de la termodinámica)
37. Ley de Curie
38. Ley de Moseley
39. Ley de Avogadro
40. Ley de Dalton
41. Ley de Graham
42. Principio de conservación de la energía
43. Principio de conservación del momento
44. Ley de Joule-Thomson
45. Ley de Hooke-Young
46. Efecto Mpemba
47. Efecto Stark
48. Efecto Thomson
49. Efecto Barkhausen
50. Efecto Zenón cuántico

### D32406_01 – Nombra una costumbre o un objeto tradicional de una boda en la región ibérica (España, Portugal, Andorra, Gibraltar).
Granice: Cuentan costumbres, rituales y objetos típicos que se usan o se hacen durante la boda; no cuentan lugares, comidas en general ni personas como padrinos o invitados.
Osnovni popis: Arras; Lluvia de arroz; Ramo de la novia; Lanzamiento del ramo; Liga de la novia; Lazo; Tarta nupcial; Brindis; Primer baile; Latas atadas al coche; Alianzas; Velo; Vestido blanco; Serenata
Novi:
1. Despedida de soltero (Despedida de soltera)
2. Pedida de mano (Petición de mano)
3. Anillo de compromiso
4. Marcha nupcial (Marcha nupcial de Mendelssohn)
5. Vals nupcial
6. Pétalos de rosa (Lluvia de pétalos)
7. Confeti
8. Corte de la corbata (Corbata del novio)
9. Liga del novio
10. Algo viejo, algo nuevo, algo prestado, algo azul (Algo azul)
11. Beso de los novios (Beso)
12. Bendición de los anillos
13. Misa nupcial (Ceremonia religiosa)
14. Libro de firmas (Libro de invitados)
15. Detalles de boda (Recuerdos de boda; Detalles)
16. Corte de la tarta
17. Lista de bodas (Lista de regalos)
18. Sobre con dinero (Regalo en metálico)
19. Baile del billete (Baile del dinero)
20. Dança da gravata (Baile de la corbata)
21. Corona de azahar (Azahar)
22. Tocado (Tocado de la novia)
23. Mantilla
24. Traje de novia
25. Chaqué
26. Traje del novio
27. Coche de novios engalanado (Coche decorado)
28. Bocinazos (Pitadas de claxon)
29. Cohetes (Petardos)
30. Aurresku
31. Jota
32. Sardana
33. Muñeira
34. Sevillanas
35. Cencerrada
36. Arco de espadas
37. Ofrenda floral a la Virgen (Ramo a la Virgen)
38. Entrada de los novios
39. Baile de la novia
40. Entrada triunfal
41. Fotografías (Álbum de fotos)
42. Luna de miel
43. Viaje de novios
44. Tarjeta de invitación (Invitaciones)
45. Dama de arras
46. Cinta
47. Banda de música
48. Cortejo nupcial
