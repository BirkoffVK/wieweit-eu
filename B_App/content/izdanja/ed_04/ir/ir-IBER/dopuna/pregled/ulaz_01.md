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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0102_01 – Nombra una ciudad de la región con una plaza mayor o central famosa.
Granice: Solo ciudades, no pueblos ni regiones; la plaza debe ser la principal o central de la ciudad y conocida por su nombre o como atracción turística.
Sumnjivo: preklapanje 0.37
Odgovori: Madrid; Plaza Mayor (Madrid); Salamanca; Lisboa; Praça do Comércio; Santiago de Compostela; Praza do Obradoiro; Puerta del Sol; Toledo; Plaza de Zocodover; Rossio; Zaragoza; Plaza del Pilar; Pamplona; Plaza del Castillo; Valladolid; Plaza Mayor (Valladolid); Segovia; Plaza Mayor de Segovia; Cáceres; Plaza Mayor de Cáceres; Trujillo; Burgos; Bilbao; Plaza Nueva (Bilbao); Granada; Plaza Bib-Rambla; Oporto; Praça da Liberdade; Gibraltar; Casemates Square 🚀; Andorra la Vella; Plaça del Poble 🚀

### D0203_01 – Nombra una capital europea que esté a orillas de un río.
Granice: Solo capitales nacionales de países europeos que estén directamente junto a un río (también vale la ciudad sobre el río); ciudades que solo están junto al mar, a un lago o a un fiordo no cuentan, y el nombre del río solo vale como alias.
Sumnjivo: preklapanje 0.41
Odgovori: Viena; Budapest; París; Londres; Berlín; Praga; Roma; Madrid; Lisboa; Varsovia; Belgrado; Bratislava; Kiev; Ámsterdam; Bruselas; Bucarest; Zagreb; Ljubljana; Sarajevo; Riga; Vilna; Dublín; Skopie; Luxemburgo; Bern; Minsk; Podgorica; Chisináu 🚀; Andorra la Vella 🚀

### D0204_01 – Nombra islas griegas que visitan muchos turistas.
Granice: Vale cualquier isla griega que reciba turistas, grande o pequeña. No cuentan islas de otros países, ciudades del continente griego ni regiones enteras.
Odgovori: Mykonos; Santorini; Creta; Rodas; Corfú; Zakynthos; Cefalonia; Kos; Lefkada; Ítaca; Naxos; Paros; Skiathos; Hydra 🚀; Milos; Ios; Samos; Egina; Quíos; Lesbos; Spetses; Sifnos; Syros; Tinos; Thassos; Antiparos; Folegandros; Paxos; Kythira; Limnos; Kalymnos; Kárpathos; Ikaria 🚀; Alonissos

### D0205_01 – Nombra un río muy largo de Europa
Granice: Cuenta cualquier río que nazca o discurra por Europa y sea uno de sus ríos más largos (también los que cruzan hasta Asia, como el Volga o el Ural); no cuentan lagos, canales, arroyos ni ríos fuera de Europa.
Odgovori: Volga; Danubio; Rin; Ural; Dniéper; Don; Pechora 🚀; Kama; Oka 🚀; Dniéster; Vístula; Elba; Óder; Loira; Ródano; Ebro; Tajo; Duero; Guadiana; Sava; Tisza

### D0402_01 – Nombra glaciares de Europa
Granice: Cualquier glaciar con nombre propio en un país europeo, incluidos Islandia y Noruega; no cuentan los glaciares de otros continentes ni las descripciones genéricas como "glaciar" sin nombre.
Odgovori: Aletsch; Vatnajökull; Mer de Glace; Pasterze; Jostedalsbreen; Marmolada; Aneto; Maladeta; Hintereisferner 🚀; Langjökull; Mýrdalsjökull; Ródano; Morteratsch; Okjökull 🚀

### D0505_01 – Nombra un deporte o actividad que se practique en el agua o sobre ella en la playa o el mar durante las vacaciones
Granice: Cuentan los deportes y actividades acuáticas practicados en el mar o en la playa; no cuentan los nadadores de competición, los deportes de río o lago ni los paseos en barco sin actividad propia.
Odgovori: Surf; Buceo; Moto acuática; Esnórquel; Natación; Kayak; Windsurf; Kitesurf; Paddle surf; Pedalo; Vela; Bodyboard; Esquí acuático; Parasailing; Pesca submarina; Banana boat 🚀; Flyboard 🚀; Wakeboard

### D0506_01 – Nombra un aeropuerto grande de Europa al que vuelan muchos viajeros desde España o Portugal.
Granice: Cuenta cualquier aeropuerto europeo de gran tráfico de pasajeros, por nombre de aeropuerto o de ciudad; no cuentan aeropuertos regionales pequeños, aeropuertos fuera de Europa ni aeropuertos sin vuelos regulares.
Sumnjivo: preklapanje 0.33
Odgovori: Madrid-Barajas; Barcelona-El Prat; Lisboa-Portela; Londres-Heathrow; París-Charles de Gaulle; Fráncfort; Ámsterdam-Schiphol; Roma-Fiumicino; Múnich; Zúrich; Bruselas; Milán-Malpensa; Berlín-Brandeburgo; Londres-Gatwick; Porto; Faro; Málaga; Palma de Mallorca; Dublín; Mánchester; Viena; Praga; Venecia-Marco Polo; Atenas; Niza; Ibiza; Gibraltar 🚀; Bérgamo 🚀; Valencia; Sevilla; Bilbao; Stansted; Luton; Edimburgo; Hamburgo; Düsseldorf; Lyon; Marsella; Ginebra; Budapest; Varsovia; Copenhague; Estocolmo-Arlanda; Oslo; Nápoles; Pisa; Toulouse

### D0801_01 – Nombra un alimento o una bebida que se puede calentar o cocinar en el microondas.
Granice: Solo comidas y bebidas, no objetos ni recipientes; cuenta cualquier alimento o bebida que se caliente, descongele o cocine en el microondas.
Odgovori: Leche; Café; Agua; Sopa; Palomitas; Pizza; Arroz; Pasta; Patatas; Verduras; Pan; Té; Caldo; Huevo; Chocolate; Mantequilla; Puré de patatas; Tortilla; Pollo; Hamburguesa; Salchichas; Queso; Lasaña; Beicon; Croquetas; Avena; Pescado; Mejillones 🚀; Natillas 🚀; Empanada; Brócoli; Quesadilla

### D0804_01 – Nombra un mueble o una pieza fija de una cocina o de un comedor.
Granice: Cuentan muebles y elementos fijos de cocina o comedor; no cuentan electrodomésticos (nevera, horno, lavavajillas) ni utensilios pequeños como vajilla, cubiertos u ollas.
Odgovori: Mesa; Silla; Armario; Encimera; Fregadero; Grifo; Campana extractora; Estantería; Taburete; Aparador; Vitrina; Lámpara colgante; Isla de cocina; Cajón; Azulejos; Barra de desayuno; Trinchero 🚀; Carrusel 🚀

### D0806_01 – Nombra un ingrediente que se use para hacer un bizcocho o tarta casera.
Granice: Cuentan solo los ingredientes que van en la masa o en el relleno o cobertura de un bizcocho o tarta casera. No cuentan utensilios, pasteles ya hechos, especias ni hierbas.
Odgovori: Harina; Huevo; Azúcar; Mantequilla; Leche; Aceite; Levadura; Chocolate; Yogur; Cacao; Limón; Naranja; Nata; Almendra; Nuez; Manzana; Plátano; Fresa; Coco; Ron; Miel; Sal; Maicena; Azúcar glas; Pasas; Queso crema; Cerveza 🚀; Patata 🚀

### D0901_01 – Nombra un alimento o una bebida que se tome habitualmente en el desayuno en España, Portugal, Andorra o Gibraltar.
Granice: Vale cualquier alimento o bebida que se tome en el desayuno en al menos un país de la región; no cuentan las comidas principales, las cenas ni los tipos de pan sueltos.
Odgovori: Café con leche; Zumo de naranja; Tostada con tomate; Churros; Chocolate caliente; Pastel de nata; Magdalenas; Galletas María; Cereales; Yogur; Croissant; Fruta fresca; Leche; Té; Mermelada; Mantequilla; Pão com manteiga; Bica; Ensaimada; Galão; Bolo de arroz 🚀; Horchata con fartons 🚀

### D1001_01 – Nombra una marca de equipos de sonido para coche (radios, altavoces, amplificadores o subwoofers).
Granice: Cuenta cualquier marca de audio pensada para vehículos que se venda en España, Portugal, Andorra o Gibraltar; no cuentan los fabricantes de coches, las tiendas ni los modelos concretos de aparatos.
Sumnjivo: preklapanje 0.32
Odgovori: Pioneer; Sony; JVC; Kenwood; Alpine; Blaupunkt; Bose; JBL; Clarion; Panasonic; Philips; Infinity; Harman Kardon; Focal; Hertz; Rockford Fosgate; Kicker; Crunch; Caliber; Pyle; Mac Audio; Audison; Helix; Morel; Ground Zero; Grundig; Becker 🚀; Nakamichi 🚀

### D1002_01 – Nombra un coche clásico del pasado, ya fuera de producción, muy recordado en Iberia.
Granice: Solo modelos concretos (p. ej. SEAT 600 o simplemente 600) que ya no se fabrican; no marcas sin modelo, no coches actuales ni modelos de otros tipos de vehículo.
Odgovori: SEAT 600; Citroën 2CV; Volkswagen Escarabajo; Renault 4; Renault 5; SEAT 124; SEAT 127; SEAT 131 🚀; SEAT 850; SEAT Marbella; Renault Dauphine 🚀; Simca 1200; Land Rover Santana; Ford Escort

### D1003_01 – Nombra piezas del motor de un coche.
Granice: Solo piezas dentro del motor o montadas directamente sobre él (bloque, culata, pistones, accesorios fijados al motor); no cuentan la carrocería, el chasis, el radiador ni sistemas enteros como "el motor".
Odgovori: Pistón; Cilindro; Bloque de cilindros; Culata; Cigüeñal; Árbol de levas; Válvula; Biela; Cárter; Volante de inercia 🚀; Bomba de agua; Bomba de aceite; Colector de admisión; Colector de escape; Turbocompresor; Inyector; Bujía; Carburador; Cadena de distribución; Junta de culata; Motor de arranque 🚀; Alternador; Balancín; Muelle de válvula; Segmento

### D1004_01 – Nombra una empresa de alquiler de coches o de asistencia en carretera que opere en la península ibérica.
Granice: Valen empresas de alquiler de coches y clubes o servicios de asistencia en carretera que operen en España, Portugal, Andorra o Gibraltar. No valen marcas de coches ni aseguradoras genéricas sin servicio de asistencia propio.
Odgovori: Hertz; Avis; Europcar; Sixt; Enterprise; Rent a Car; RACE; RACC; Goldcar; ACP; Centauro; Record Go 🚀; Ada 🚀

### D1101_01 – Nombra un instrumento o aparato que se usa en la consulta de un médico.
Granice: Solo herramientas y aparatos de exploración, diagnóstico o medición usados en la consulta, en cualquier país de la región; no medicamentos, no partes del cuerpo, no operaciones ni pruebas de laboratorio.
Odgovori: Estetoscopio; Termómetro; Tensiómetro; Martillo de reflejos 🚀; Otoscopio; Oftalmoscopio; Espéculo; Abatelenguas 🚀; Pulsioxímetro; Electrocardiógrafo; Báscula; Tallímetro; Desfibrilador; Ecógrafo; Glucómetro; Dermatoscopio; Lámpara de hendidura; Nebulizador

### D1303_01 – Nombra una serie de comedia (sitcom) que se haya emitido en España o Portugal.
Granice: Cuentan series de humor cuyo núcleo es la comedia, como sitcoms y comedias de situación; no valen dramas, telenovelas, series policiacas, noticiarios, concursos ni programas de variedades.
Odgovori: Friends; Los Simpson; The Big Bang Theory; Seinfeld; Cheers; Frasier; Aída; La que se avecina; Aquí no hay quien viva; Modern Family; How I Met Your Mother; The Office; Dos hombres y medio; Padres forzosos; El príncipe de Bel-Air; Mr. Bean; Malcolm; Padre de familia; Fawlty Towers 🚀; Allô Allô 🚀

### D1604_01 – Nombra una empresa de internet o tecnología fundada en los últimos 50 años que se conozca en España o Portugal.
Granice: Vale cualquier empresa de internet, software o plataformas digitales fundada después de 1975 y conocida en España o Portugal; no valen fabricantes de ordenadores ni portátiles, ni empresas fundadas antes de 1975.
Odgovori: Google; Meta; Amazon; Netflix; YouTube; WhatsApp; Instagram; Spotify; X; TikTok; Uber; Airbnb; Booking.com; LinkedIn; eBay; PayPal; Telegram; Yahoo; Tinder; Waze; Zoom; Dropbox; Trivago; Zalando; Vinted; Glovo; Cabify; Wallapop; Revolut; Farfetch; Skyscanner; Idealista 🚀; Sapo 🚀

### D1801_01 – Nombra clubes de fútbol de España o Portugal cuya camiseta principal es a rayas.
Granice: Cuentan clubes de España, Portugal, Andorra o Gibraltar cuya camiseta principal tiene rayas (de cualquier color o categoría); no cuentan los equipos que solo usan rayas en una equipación alternativa.
Odgovori: Athletic Club; Atlético de Madrid; Fútbol Club Barcelona; Sporting Clube de Portugal; Real Betis Balompié; Real Sociedad; Club Atlético Osasuna; Real Club Deportivo de La Coruña; Real Sporting de Gijón; Girona Fútbol Club; Levante Unión Deportiva; Málaga Club de Fútbol; Racing de Santander 🚀; Sociedad Deportiva Eibar 🚀; Vitória Sport Clube; Boavista Futebol Clube

### D1803_01 – Nombra una prenda o accesorio que un aficionado lleva puesto para mostrar a qué equipo apoya.
Granice: Cuenta lo que se lleva puesto sobre el cuerpo o la piel (ropa, complementos, pintura); no cuentan banderas, instrumentos ni objetos que se sostienen en la mano.
Sumnjivo: preklapanje 0.36
Odgovori: Camiseta; Bufanda; Gorra; Gorro; Sudadera; Chaqueta; Chándal; Pulsera; Pañuelo; Pintura facial 🚀; Chapa 🚀