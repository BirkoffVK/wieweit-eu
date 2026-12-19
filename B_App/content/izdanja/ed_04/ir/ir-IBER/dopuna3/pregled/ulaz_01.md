# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Iberia" (countries: AD, ES, GI, PT). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Español.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30102_01 – Nombra una ciudad de Europa o Asia con más de un millón de habitantes.
Granice: Vale cualquier ciudad de Europa o Asia con más de un millón de habitantes dentro de sus límites municipales (no solo su área metropolitana); no valen regiones, provincias ni países.
Sumnjivo: preklapanje 0.33
Odgovori: Moscú; Londres; Madrid; París; Berlín; Roma; Estambul; Tokio; Pekín; Shanghái; Delhi; Bombay; Calcuta; Seúl; Bangkok; Yakarta; Manila; Dubái; Teherán; Bagdad; Riad; La Meca; Hamburgo; Múnich; Viena; Budapest; Varsovia; Praga; Barcelona; Milán; Kiev; Járkov; Minsk; Bucarest; Sofía; Belgrado; Colonia; Birmingham; San Petersburgo; Kazán; Samara; Ekaterimburgo; Nóvosibirsk; Cheliábinsk; Nizhni Nóvgorod; Ufá; Rostov del Don; Krasnoyarsk; Bakú; Tiflis; Ereván; Ankara; Esmirna; Bursa; Antalya; Adana; Konya; Gaziantep; Damasco; Alepo; Amán; Kabul; Karachi; Lahore; Daca; Chattogram; Hanói; Ciudad Ho Chi Minh; Kuala Lumpur; Singapur; Taipéi; Hong Kong; Osaka; Yokohama; Nagoya; Kioto; Busan; Yangón; Mandalay; Surabaya; Bandung; Medan; Chongqing; Cantón; Shenzhen; Tianjin; Wuhan; Chengdu; Taskent; Almatý; Ulán Bator 🚀; Omsk 🚀

### D30106_01 – Nombra un municipio del área metropolitana de Madrid, Barcelona, Lisboa u Oporto.
Granice: Cuenta cualquier municipio que forme parte de esas áreas metropolitanas, sea de España o de Portugal. No cuentan las ciudades centrales (Madrid, Barcelona, Lisboa, Oporto) ni los municipios fuera de estas áreas.
Odgovori: Sintra; Badalona; L'Hospitalet de Llobregat; Getafe 🚀; Alcobendas; Alcalá de Henares; Cascais; Almada; Amadora; Oeiras; Vila Nova de Gaia; Matosinhos; Loures; Odivelas; Seixal; Barreiro; Setúbal; Vila Franca de Xira; Maia; Valongo; Gondomar; Póvoa de Varzim; Vila do Conde; Santa Coloma de Gramenet; Sant Adrià de Besòs 🚀; Sant Cugat del Vallès; Rubí; Pozuelo de Alarcón; Las Rozas; Majadahonda; Boadilla del Monte; Leganés; Móstoles; Alcorcón; Torrejón de Ardoz; Rivas-Vaciamadrid; Mafra; Sesimbra; Alcochete; Moita; Espinho

### D30202_01 – Nombra un pueblo de montaña de Iberia que esté a más de 1.500 metros de altitud.
Granice: Cuentan núcleos habitados o pueblos reconocibles en zonas de montaña de España, Andorra o Portugal, con su altitud aproximada superior a 1.500 m. No cuentan picos, puertos, refugios, pantanos ni estaciones de esquí sin núcleo urbano propio.
Sumnjivo: malo odgovora (5)
Odgovori: Pas de la Casa 🚀; Soldeu; Canillo; Arinsal; Valdelinares 🚀

### D30203_01 – Nombra una capital de un país de Asia.
Granice: Cuenta la capital actual de cualquier país asiático, incluidos Oriente Medio, el Cáucaso y Asia Central; no cuentan ciudades que no son capital ni capitales de países europeos.
Sumnjivo: preklapanje 0.37
Odgovori: Tokio; Pekín; Seúl; Bangkok; Nueva Delhi; Yakarta; Manila; Hanói; Teherán; Bagdad; Damasco; Riad; Ankara; Kabul; Islamabad; Katmandú; Ulán Bator; Amán; Beirut; Doha; Kuwait; Manama; Abu Dabi; Mascate; Bakú; Ereván; Tiflis; Taskent; Astaná; Biskek; Dusambé; Asjabad; Vientián; Nom Pen; Daca; Colombo; Malé; Timbu; Bandar Seri Begawan; Kuala Lumpur; Singapur 🚀; Dili; Saná; Naipyidó 🚀

### D30204_01 – Nombra un mar, golfo o estrecho de Europa o Asia.
Granice: Vale cualquier mar, golfo, bahía o estrecho con nombre situado en Europa o en Asia; no valen océanos, ríos, lagos, países ni ciudades.
Odgovori: Mar Mediterráneo; Mar Negro; Mar del Norte; Mar Báltico; Estrecho de Gibraltar; Bósforo; Mar Adriático; Mar Egeo; Mar Cantábrico; Mar Caspio; Golfo Pérsico; Golfo de Vizcaya; Dardanelos; Estrecho de Ormuz; Estrecho de Malaca; Canal de la Mancha; Mar del Japón; Mar Amarillo; Mar Arábigo; Mar Jónico; Mar Tirreno; Mar Balear; Mar de Alborán; Golfo de León; Golfo de Génova; Golfo de Cádiz; Golfo de Bengala; Golfo de Nápoles; Golfo de Valencia; Estrecho de Messina; Mar Ligur; Mar Céltico; Mar de Irlanda; Mar de Azov 🚀; Mar Blanco 🚀; Mar de Mármara; Mar de Barents; Golfo de Finlandia; Golfo de Botnia; Golfo de Riga; Golfo de Corinto; Golfo de Omán; Golfo de Tarento; Estrecho de Otranto; Estrecho de Bonifacio; Estrecho de Kerch; Estrecho de Øresund; Gran Belt; Estrecho de Taiwán; Estrecho de Corea; Mar de China Oriental; Mar de China Meridional; Mar de Kara; Mar de Láptev; Golfo de Trieste

### D30205_01 – Nombra un río muy largo de Asia
Granice: Vale cualquier río que fluya sobre todo por Asia, incluidos los que Asia comparte con Europa (p. ej. Ural). No valen ríos europeos como el Volga o el Danubio.
Odgovori: Yangtsé; Ganges; Tigris; Éufrates; Huang He; Mekong; Brahmaputra; Indo; Amur; Lena; Ob 🚀; Yenisei; Irtysh; Amu Daria; Syr Daria; Irawadi; Salween; Kolimá; Tarim; Songhua; Ural 🚀

### D30206_01 – Nombra un río que forme o cruce la frontera entre España y Portugal.
Granice: Cuenta cualquier río que marque la frontera o la cruce en algún tramo. No cuentan los ríos que solo están en un país ni los afluentes que nunca tocan la frontera.
Sumnjivo: malo odgovora (8)
Odgovori: Tajo; Duero; Guadiana; Miño; Limia; Caia 🚀; Chanza 🚀; Ardila

### D30401_01 – Nombra un lago de montaña de la península ibérica (España, Portugal, Andorra o Gibraltar) al que se llega a pie por un sendero
Granice: Cuentan solo lagos naturales o glaciares de alta montaña (aprox. desde 1.500 m) a los que se accede caminando; no cuentan embalses, lagos junto a carreteras ni lagos al lado de un pueblo.
Sumnjivo: malo odgovora (9)
Odgovori: Laguna de Peñalara; Laguna Grande de Gredos; Laguna Negra de Urbión 🚀; Ibón de Plan; Ibón de Anayet; Lagoa Comprida 🚀; Lagos de Saliencia; Ibón de Bachimaña; Lagoa Seca

### D30403_01 – Nombra una isla famosa como destino de vacaciones para los turistas de Iberia.
Granice: Vale cualquier isla con nombre propio en un mar u océano que visitan turistas de la región, también las de España y Portugal; no valen penínsulas, ciudades ni archipiélagos enteros.
Sumnjivo: preklapanje 0.40
Odgovori: Mallorca; Ibiza; Menorca; Formentera; Tenerife; Gran Canaria; Lanzarote; Fuerteventura; La Gomera 🚀; La Palma; Madeira; Porto Santo; Creta; Rodas; Corfú; Cefalonia; Zakynthos; Santorini; Mykonos; Paros; Naxos; Kos; Córcega; Cerdeña; Sicilia; Elba; Capri; Ischia; Malta; Gozo; Djerba 🚀; Lampedusa; Hvar; Brač; Krk; Cuba; Cabo Verde

### D30501_01 – Nombra un objeto o prenda que conviene meter en la maleta para unas vacaciones de playa.
Granice: Cuenta cualquier objeto o prenda de ropa que se lleve para la playa; no cuenta comida ni bebida.
Sumnjivo: preklapanje 0.31
Odgovori: Bañador; Bikini; Crema solar; Gafas de sol; Toalla de playa; Chanclas; Sombrero; Gorra; Camiseta; Pantalón corto; Vestido ligero; Sombrilla plegable; Bolsa de playa; Protector labial; Repelente de mosquitos; Pareo; Gafas de buceo; Pala y cubo; Esterilla de playa; Colchoneta hinchable; Tubo de buceo; Gel de aloe vera; Botella reutilizable; Libro; Nevera portátil 🚀; Pinzas para la toalla 🚀

### D30804_01 – Nombra un tejido o textil de decoración que haya en una casa, como cortinas, cojines o alfombras.
Granice: Vale cualquier textil doméstico de decoración o uso en la casa (salón, cocina, baño, entrada); no vale ropa de cama, ropa personal ni muebles.
Odgovori: Cortina; Cojín; Alfombra; Mantel; Tapiz; Servilleta; Moqueta; Felpudo 🚀; Visillo 🚀; Estor; Funda de sofá; Cortina de ducha; Paño de cocina; Camino de mesa

### D30906_01 – Nombra un aperitivo salado de bolsa o a granel (patatas fritas, frutos secos, palomitas u otro similar) que se venda en al menos dos países de la región.
Granice: Cuentan los aperitivos salados como patatas fritas, frutos secos, palomitas o nachos vendidos en dos o más países de la región. No cuentan los dulces, las chocolatinas ni las comidas completas, y un sabor por sí solo (p. ej. "jamón") no basta.
Sumnjivo: preklapanje 0.41
Odgovori: Lay's; Pringles; Doritos; Cheetos; Ruffles; Nachos; Palomitas; Cacahuetes; Almendras; Pistachos; Anacardos; Avellanas; Nueces; Pipas de girasol 🚀; Patatas fritas de bolsa; Pretzels; Kettle Chips 🚀

### D31002_01 – Nombra un modelo de coche totalmente eléctrico a la venta en Iberia.
Granice: Solo cuentan coches de pasajeros 100 % eléctricos (sin híbridos enchufables ni de gasolina). Se da un modelo por respuesta; una marca sola no cuenta.
Odgovori: Tesla Model 3; Tesla Model Y; Tesla Model S; Tesla Model X; Nissan Leaf; Renault Zoe; Renault 5 E-Tech; Renault Megane E-Tech; Hyundai Ioniq 5; Hyundai Kona Electric; Kia EV6; Kia e-Niro; Volkswagen ID.3; Volkswagen ID.4; Cupra Born; Skoda Enyaq; Peugeot e-208; Peugeot e-2008; Opel Corsa-e; Citroën ë-C4; Fiat 500e; Mini Cooper SE; BMW iX; BMW i4; Mercedes-Benz EQA; Audi e-tron; Audi Q4 e-tron; Porsche Taycan; Ford Mustang Mach-E; Volvo EX30; Polestar 2; MG4; BYD Atto 3; BYD Dolphin; Dacia Spring 🚀; Smart EQ fortwo 🚀

### D31002_02 – Nombra una marca que fabrique o venda furgonetas, camiones o autobuses en Iberia.
Granice: Cuenta cualquier marca que ofrezca vehículos comerciales (furgonetas, camiones o autobuses) en Iberia, aunque también fabrique turismos. No cuentan modelos sueltos ni marcas que solo fabriquen turismos.
Sumnjivo: preklapanje 0.45
Odgovori: Mercedes-Benz; Volkswagen; Ford; Renault; Peugeot; Citroën; Fiat; Opel; Toyota; Nissan; Hyundai; Kia; Iveco; Volvo; Scania; MAN; DAF; Isuzu; Mitsubishi Fuso; Hino; Yutong; King Long; Higer; Temsa; Solaris; Irizar 🚀; Setra 🚀; Maxus; Piaggio

### D31006_02 – Nombra una tienda de electrónica o electrodomésticos de cadena conocida en España, Portugal, Andorra o Gibraltar.
Granice: Solo cadenas o grandes tiendas conocidas que vendan electrónica o electrodomésticos; no tiendas de barrio, tiendas online sin local ni marcas de productos.
Odgovori: MediaMarkt; El Corte Inglés; Fnac; Worten; Carrefour; Phone House; PcComponentes; Auchan; Alcampo; Continente; Euronics 🚀; Hipercor; Radio Popular 🚀

### D31301_01 – Nombra una película o serie de espías o agentes secretos que se conozca en España, Portugal, Andorra o Gibraltar.
Granice: Vale el título de una película o serie cuyo tema principal son espías o agentes secretos, sin importar el país de origen; no valen solo nombres de personajes.
Odgovori: Misión imposible; Goldfinger; Skyfall; Casino Royale; 007 contra el Dr. No; Operación Trueno 🚀; El espía que me amó; El caso Bourne; Kingsman: Servicio secreto; Homeland; Los vengadores; Mata Hari; Espías como nosotros; Alias; The Americans; Killing Eve; El expediente Ipcress; El agente de C.I.P.O.L. 🚀

### D31506_01 – Nombra un deporte que practicaban los niños durante las vacaciones de verano (años 70 a 2000) en España, Portugal, Andorra o Gibraltar.
Granice: Vale cualquier deporte que los niños practicaban en verano, en la calle, la playa, la piscina, un club o un campamento; no cuentan los deportes que solo se veían en la tele como espectáculo de adultos.
Sumnjivo: preklapanje 0.44
Odgovori: Fútbol; Natación; Baloncesto; Ciclismo; Voleibol; Patinaje; Tenis de mesa; Balonmano; Atletismo; Hockey sobre patines; Surf; Tenis; Bádminton; Waterpolo; Kárate; Judo; Piragüismo; Pelota vasca 🚀; Tiro con arco 🚀

### D31604_01 – Nombra un lenguaje de programación.
Granice: Cuenta cualquier lenguaje de programación con nombre propio. No cuentan frameworks, librerías, programas ni lenguajes de marcado como HTML o CSS.
Odgovori: Python; Java; JavaScript; C; C++; C#; PHP; TypeScript; Ruby; Go; Rust; Kotlin; Swift; Visual Basic; BASIC; Scratch; Pascal; Delphi; Perl; R; Lua; Dart; Scala; Haskell; Lisp; Prolog; Fortran; Bash; Ensamblador; Objective-C; COBOL 🚀; Logo 🚀; Julia; Erlang; Elixir; Ada; Groovy; Clojure

### D31801_01 – Nombra clubes de España o Portugal que hayan disputado la Liga de Campeones de la UEFA.
Granice: Cuenta cualquier club de España o Portugal que haya jugado al menos un partido de la Liga de Campeones, incluida la fase previa; no cuentan la Liga Europa ni la Conference League.
Sumnjivo: preklapanje 0.38
Odgovori: Real Madrid; FC Barcelona; Benfica; FC Porto; Atlético de Madrid; Sporting CP; Sevilla FC; Valencia CF; Villarreal CF; Athletic Club; RC Deportivo de La Coruña; RC Celta de Vigo; Málaga CF 🚀; Girona FC; SC Braga; Boavista FC 🚀

### D31901_01 – Nombra una ciudad que haya sido sede de unos Juegos Olímpicos de verano o de invierno.
Granice: Vale cualquier ciudad que haya organizado al menos una edición de los Juegos Olímpicos de verano o de invierno; no valen países enteros ni ciudades que solo fueron candidatas.
Sumnjivo: preklapanje 0.33
Odgovori: Barcelona; París; Londres; Atenas; Pekín; Río de Janeiro; Tokio; Los Ángeles; Sídney; Roma; Múnich; Montreal; Moscú; Seúl; Ciudad de México; Atlanta; Berlín; Ámsterdam; Estocolmo; Helsinki; Melbourne; Amberes 🚀; San Luis; Sochi; Turín; Vancouver; Salt Lake City; Nagano; Lillehammer; Albertville; Calgary; Sarajevo; Sapporo; Innsbruck; Grenoble; Oslo; Garmisch-Partenkirchen; Cortina d'Ampezzo; Chamonix; San Moritz; Lake Placid; Squaw Valley 🚀; PyeongChang