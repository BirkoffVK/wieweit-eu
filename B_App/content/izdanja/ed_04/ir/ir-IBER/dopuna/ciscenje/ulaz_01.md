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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0205_01 – Nombra un río muy largo de Europa
Granice: Cuenta cualquier río que nazca o discurra por Europa y sea uno de sus ríos más largos (también los que cruzan hasta Asia, como el Volga o el Ural); no cuentan lagos, canales, arroyos ni ríos fuera de Europa.
Osnovni popis: Volga; Danubio; Rin; Ural; Dniéper; Don; Pechora; Kama; Oka; Dniéster; Vístula; Elba; Óder; Loira; Ródano; Ebro; Tajo; Duero; Guadiana; Sava; Tisza
Novi:
1. Miño (Mino; Minho)
2. Segura
3. Júcar (Xúquer)
4. Genil
5. Guadalquivir
6. Támesis (Thames)
7. Sena (Seine)
8. Po
9. Tíber (Tevere)
10. Arno
11. Mosa (Meuse; Maas)
12. Mosela (Moselle; Mosel)
13. Meno (Main)
14. Neckar
15. Weser
16. Ems
17. Inn
18. Drava (Drau)
19. Morava
20. Prut
21. Daugava (Dvina Occidental)
22. Dvina Septentrional
23. Neva
24. Niemen (Neman)
25. Severn
26. Shannon
27. Garona (Garonne)
28. Dordoña (Dordogne)
29. Escalda (Escaut; Schelde)
30. Sado
31. Mondego
32. Lima
33. Cávado
34. Zézere
35. Llobregat
36. Turia (Túria)
37. Segre
38. Cinca
39. Jarama
40. Pisuerga
41. Esla
42. Sil
43. Nalón
44. Bidasoa
45. Tormes
46. Henares
47. Odiel
48. Tinto
49. Marne
50. Saona (Saône)
51. Isère
52. Aar
53. Reuss
54. Tesino (Ticino)
55. Adigio (Adige)
56. Piave
57. Moldava (Moldau; Vltava)
58. Bug
59. Desna
60. Donets
61. Kuban

### D0402_01 – Nombra glaciares de Europa
Granice: Cualquier glaciar con nombre propio en un país europeo, incluidos Islandia y Noruega; no cuentan los glaciares de otros continentes ni las descripciones genéricas como "glaciar" sin nombre.
Osnovni popis: Aletsch; Vatnajökull; Mer de Glace; Pasterze; Jostedalsbreen; Marmolada; Aneto; Maladeta; Hintereisferner; Langjökull; Mýrdalsjökull; Morteratsch; Okjökull
Novi:
1. Glaciar del Ossoue (Ossoue)
2. Glaciar de Monte Perdido (Perdido)
3. Glaciar de Posets
4. Glaciar de Corral del Veleta (Corral del Veleta)
5. Glaciar de Gorner (Gornergletscher)
6. Glaciar del Ródano (Rhonegletscher)
7. Glaciar de Fiescher
8. Glaciar de Argentière (Argentière)
9. Glaciar de Bossons (Bossons)
10. Glaciar de Tacul
11. Glaciar de Miage
12. Glaciar de Brenva
13. Glaciar de Trient
14. Glaciar de Silvretta
15. Glaciar de Gepatsch
16. Glaciar de Stubai (Stubaier Gletscher)
17. Glaciar de Hintertux
18. Glaciar de Dachstein
19. Glaciar de Presena
20. Glaciar de Forni
21. Svartisen
22. Folgefonna
23. Nigardsbreen
24. Briksdalsbreen
25. Hardangerjøkulen
26. Engabreen
27. Austfonna
28. Snæfellsjökull
29. Eyjafjallajökull
30. Drangajökull
31. Hofsjökull
32. Breiðamerkurjökull
33. Skaftafellsjökull
34. Svínafellsjökull
35. Sólheimajökull
36. Storglaciären
37. Unteraargletscher

### D0505_01 – Nombra un deporte o actividad que se practique en el agua o sobre ella en la playa o el mar durante las vacaciones
Granice: Cuentan los deportes y actividades acuáticas practicados en el mar o en la playa; no cuentan los nadadores de competición, los deportes de río o lago ni los paseos en barco sin actividad propia.
Osnovni popis: Surf; Buceo; Moto acuática; Esnórquel; Natación; Kayak; Windsurf; Kitesurf; Paddle surf; Pedalo; Vela; Bodyboard; Esquí acuático; Parasailing; Pesca submarina; Banana boat; Flyboard; Wakeboard
Novi:
1. Skimboard (Skimboarding)
2. Kayak de mar
3. Canoa (Piragüismo)
4. Remo
5. Patín a pedales (Hidropedal)
6. Apnea (Buceo libre)
7. Wingfoil (Foil)
8. Efoil
9. Donut (Rosquilla)
10. Plátano hinchable
11. Velero (Catamarán)
12. Optimist
13. Waterpolo
14. Voleibol acuático
15. Natación en aguas abiertas
16. Bañarse (Baño)
17. Aquagym
18. Pesca (Pesca con caña)
19. Tabla hinchable
20. Colchoneta hinchable
21. Tobogán acuático
22. Bote a remo
23. Kayak con fondo de cristal
24. Hidrospeed
25. Aquatlón

### D0801_01 – Nombra un alimento o una bebida que se puede calentar o cocinar en el microondas.
Granice: Solo comidas y bebidas, no objetos ni recipientes; cuenta cualquier alimento o bebida que se caliente, descongele o cocine en el microondas.
Osnovni popis: Leche; Café; Agua; Sopa; Palomitas; Pizza; Arroz; Pasta; Patatas; Verduras; Pan; Té; Caldo; Huevo; Chocolate; Mantequilla; Puré de patatas; Tortilla; Pollo; Hamburguesa; Salchichas; Queso; Lasaña; Beicon; Croquetas; Avena; Pescado; Mejillones; Natillas; Empanada; Brócoli; Quesadilla
Novi:
1. Lentejas (Legumbres)
2. Garbanzos
3. Judías (Alubias)
4. Maíz (Mazorca)
5. Cuscús
6. Quinoa
7. Patata asada (Patata al microondas)
8. Boniato (Batata)
9. Calabaza
10. Zanahoria
11. Guisantes
12. Espinacas
13. Judías verdes
14. Coliflor
15. Pimiento
16. Berenjena
17. Champiñones
18. Manzana asada
19. Compota
20. Bizcocho (Mug cake)
21. Brownie
22. Magdalena
23. Galletas
24. Churros
25. Torrijas
26. Tostadas
27. Sándwich (Bocadillo)
28. Burrito
29. Nachos
30. Arroz con leche
31. Flan (Pudin)
32. Tomate frito (Salsa de tomate)
33. Bechamel
34. Miel solidificada
35. Helado
36. Cola Cao (Colacao; Batido)
37. Vino caliente
38. Canelones
39. Empanadilla
40. Albóndigas
41. Filete (Carne)
42. Jamón
43. Chorizo
44. Morcilla
45. Salmón (Merluza; Bacalao)
46. Gambas
47. Calamares
48. Huevos revueltos (Huevo cocido)
49. Cocido (Potaje; Estofado; Guiso)
50. Fabada
51. Paella
52. Pan de molde
53. Croissant (Cruasán)
54. Hojaldre
55. Bollo (Bollería)
56. Sobras (Comida recalentada)

### D0804_01 – Nombra un mueble o una pieza fija de una cocina o de un comedor.
Granice: Cuentan muebles y elementos fijos de cocina o comedor; no cuentan electrodomésticos (nevera, horno, lavavajillas) ni utensilios pequeños como vajilla, cubiertos u ollas.
Osnovni popis: Mesa; Silla; Armario; Encimera; Fregadero; Grifo; Campana extractora; Estantería; Taburete; Aparador; Vitrina; Lámpara colgante; Isla de cocina; Cajón; Barra de desayuno; Trinchero
Novi:
1. Banco (Banco corrido)
2. Sillón
3. Armario alto (Mueble alto)
4. Armario bajo (Mueble bajo)
5. Mueble bar
6. Cristalera
7. Península (Península de cocina)
8. Rinconera (Mueble esquinero)
9. Especiero
10. Mesa extensible (Mesa abatible)
11. Carrito de cocina (Carro auxiliar)
12. Botellero
13. Chimenea (Hogar; Fogón)
14. Cocina de leña (Cocina económica)
15. Lar (Llar)
16. Vasar
17. Cantarera
18. Copero
19. Salpicadero
20. Escurreplatos empotrado
21. Zócalo
22. Mesa de centro

### D0806_01 – Nombra un ingrediente que se use para hacer un bizcocho o tarta casera.
Granice: Cuentan solo los ingredientes que van en la masa o en el relleno o cobertura de un bizcocho o tarta casera. No cuentan utensilios, pasteles ya hechos, especias ni hierbas.
Osnovni popis: Harina; Huevo; Azúcar; Mantequilla; Leche; Aceite; Levadura; Chocolate; Yogur; Cacao; Limón; Naranja; Nata; Almendra; Nuez; Manzana; Plátano; Fresa; Coco; Ron; Miel; Sal; Maicena; Azúcar glas; Pasas; Queso crema; Cerveza; Patata
Novi:
1. Vainilla (Extracto de vainilla; Esencia de vainilla)
2. Canela
3. Bicarbonato (Bicarbonato sódico)
4. Mermelada
5. Dulce de leche (Cabello de ángel)
6. Crema pastelera (Crema)
7. Mascarpone
8. Requesón
9. Ricotta
10. Leche condensada
11. Leche evaporada
12. Zanahoria
13. Calabaza
14. Calabacín
15. Pera
16. Melocotón
17. Albaricoque
18. Cereza
19. Frambuesa
20. Arándanos
21. Piña
22. Dátiles
23. Higos
24. Avellana
25. Pistacho
26. Cacahuete
27. Piñones
28. Pepitas de chocolate
29. Café
30. Coñac (Brandy; Licor)
31. Vino dulce (Moscatel)
32. Anís
33. Whisky
34. Gelatina
35. Claras de huevo (Yemas)
36. Azúcar moreno (Azúcar de caña)
37. Panela
38. Sirope
39. Sirope de arce
40. Harina de maíz
41. Harina de avena
42. Copos de avena
43. Galletas trituradas
44. Mantequilla de cacahuete
45. Nata montada
46. Yogur griego
47. Sidra
48. Pasta de hojaldre
49. Fondant
50. Merengue
51. Gotas de chocolate
52. Turrón
53. Nutella

### D0901_01 – Nombra un alimento o una bebida que se tome habitualmente en el desayuno en España, Portugal, Andorra o Gibraltar.
Granice: Vale cualquier alimento o bebida que se tome en el desayuno en al menos un país de la región; no cuentan las comidas principales, las cenas ni los tipos de pan sueltos.
Osnovni popis: Café con leche; Zumo de naranja; Tostada con tomate; Churros; Chocolate caliente; Pastel de nata; Magdalenas; Galletas María; Cereales; Yogur; Croissant; Fruta fresca; Leche; Té; Mermelada; Mantequilla; Pão com manteiga; Bica; Ensaimada; Galão; Bolo de arroz; Horchata con fartons
Novi:
1. Tostada con jamón (Tostada con queso)
2. Bocadillo (Bocata)
3. Café solo (Café cortado; Cortado; Carajillo)
4. Café americano (Descafeinado)
5. Colacao (Cola Cao; Nesquik)
6. Batido
7. Tortilla
8. Huevos fritos (Huevos revueltos)
9. Napolitana (Napolitana de chocolate)
10. Palmera (Bollo; Bollería)
11. Donut (Donuts)
12. Sobaos
13. Bizcocho
14. Torrijas
15. Zumo
16. Fruta (Plátano; Manzana)
17. Cuajada
18. Natillas
19. Pan con aceite
20. Pan con chocolate
21. Pan con queso
22. Pan con jamón
23. Miga (Migas)
24. Gofio
25. Tosta (Tostas)
26. Tostas con aguacate
27. Coca
28. Sobrasada
29. Mantecado
30. Pastel (Pasteles)
31. Pastelaria
32. Tosta mista (Tosta mixta; Sándwich mixto; Sandwich mixto)
33. Meia de leite (Meia-de-leite)
34. Abatanado
35. Garoto
36. Pingo
37. Café com cheirinho
38. Torrada (Torradas)
39. Queijo fresco
40. Fiambre (Presunto)
41. Croissant mixto (Croissant con jamón; Croissant com fiambre e queijo)
42. Pão de Deus
43. Pão de leite
44. Bolinho
45. Sumo de laranja
46. Granola
47. Muesli
48. Tortita (Tortitas)
49. Tostada con mantequilla y mermelada
50. Sandwich
51. Leche con galletas
52. Tortilla de patatas
53. Pa de pagès

### D1002_01 – Nombra un coche clásico del pasado, ya fuera de producción, muy recordado en Iberia.
Granice: Solo modelos concretos (p. ej. SEAT 600 o simplemente 600) que ya no se fabrican; no marcas sin modelo, no coches actuales ni modelos de otros tipos de vehículo.
Osnovni popis: SEAT 600; Citroën 2CV; Volkswagen Escarabajo; Renault 4; Renault 5; SEAT 124; SEAT 127; SEAT 131; SEAT 850; SEAT Marbella; Renault Dauphine; Simca 1200; Land Rover Santana; Ford Escort
Novi:
1. SEAT 133 (133)
2. SEAT Ritmo (Ritmo)
3. SEAT Ibiza (Ibiza)
4. SEAT Panda
5. SEAT 128
6. SEAT 1430
7. SEAT 132 (132)
8. SEAT 1500
9. SEAT 800
10. SEAT 1400
11. SEAT Fura (Fura)
12. SEAT Málaga (Málaga)
13. SEAT Ronda (Ronda)
14. Pegaso Z-102 (Pegaso)
15. Biscúter (Biscuter)
16. Isetta
17. Citroën Dyane (Dyane)
18. Citroën Mehari (Mehari)
19. Citroën GS
20. Citroën Visa
21. Citroën AX
22. Citroën BX
23. Citroën CX
24. Citroën DS (Tiburón)
25. Renault 6
26. Renault 8
27. Renault 10
28. Renault 12
29. Renault 18
30. Renault 19
31. Renault 21
32. Renault 7
33. Renault Fuego
34. Renault Floride
35. Dodge Dart (Barreiros Dodge)
36. Austin Mini (Mini)
37. Ford Fiesta
38. Ford Orion
39. Ford Sierra
40. Ford Granada
41. Ford Taunus
42. Opel Corsa
43. Opel Kadett
44. Opel Manta
45. Opel Ascona
46. Peugeot 205
47. Peugeot 404
48. Peugeot 504
49. Peugeot 309
50. Peugeot 304
51. Volkswagen Golf (Golf)
52. Volkswagen Polo
53. Volkswagen Passat
54. Volkswagen Santana
55. Volkswagen Scirocco
56. Volkswagen Transporter (Furgoneta Volkswagen)
57. Fiat 126 (126)
58. Fiat 127
59. Fiat 128
60. Fiat 131
61. Fiat 132
62. Fiat 500 (Fiat 600)
63. Fiat Uno (Uno)
64. Fiat Panda
65. Talbot Horizon (Horizon)
66. Talbot Samba
67. Simca 1000
68. Simca 1100
69. Panhard
70. Lancia Delta
71. Lada Niva (Lada)
72. Skoda 120
73. Dacia 1300
74. Trabant
75. Ebro
76. Santana Aníbal
77. UMM (UMM Alter)
78. Aro

### D1003_01 – Nombra piezas del motor de un coche.
Granice: Solo piezas dentro del motor o montadas directamente sobre él (bloque, culata, pistones, accesorios fijados al motor); no cuentan la carrocería, el chasis, el radiador ni sistemas enteros como "el motor".
Osnovni popis: Pistón; Cilindro; Bloque de cilindros; Culata; Cigüeñal; Árbol de levas; Válvula; Biela; Cárter; Volante de inercia; Bomba de agua; Bomba de aceite; Colector de admisión; Colector de escape; Turbocompresor; Inyector; Bujía; Carburador; Cadena de distribución; Junta de culata; Motor de arranque; Alternador; Balancín; Muelle de válvula; Segmento
Novi:
1. Cojinete de bancada (Cojinete; Casquillo)
2. Cojinete de biela
3. Tapa de balancines (Tapa de válvulas; Tapa de culata)
4. Guía de válvula
5. Asiento de válvula
6. Varilla empujadora
7. Eje de balancines
8. Polea del cigüeñal (Polea)
9. Correa de distribución (Correa dentada)
10. Tensor de la correa (Tensor)
11. Rodillo tensor
12. Piñón de distribución (Piñón)
13. Correa de accesorios (Correa trapezoidal; Correa poli-V)
14. Bulón (Pasador del pistón)
15. Eje de equilibrado
16. Amortiguador de vibraciones
17. Tapa de distribución
18. Colector
19. Bomba de combustible (Bomba de gasolina)
20. Bomba de inyección
21. Rampa de inyección (Raíl común)
22. Termostato
23. Sensor de temperatura
24. Sonda lambda
25. Sensor de posición del cigüeñal
26. Sensor de presión de aceite (Manocontacto de aceite)
27. Varilla del aceite (Varilla de nivel; Bayoneta)
28. Filtro de aceite
29. Filtro de aire
30. Caja del filtro de aire
31. Mariposa (Cuerpo de mariposa; Válvula de mariposa)
32. Válvula EGR
33. Intercooler (Intercambiador)
34. Compresor
35. Camisa (Camisa de cilindro; Camisas)
36. Tapón de aceite
37. Tapón del cárter
38. Soporte del motor (Taco de motor)
39. Bobina (Bobina de encendido)
40. Distribuidor (Delco)
41. Cables de bujía
42. Precalentador (Bujía de precalentamiento)
43. Radiador de aceite
44. Polea del alternador
45. Bomba de vacío
46. Bomba de dirección asistida
47. Compresor del aire acondicionado

### D1004_01 – Nombra una empresa de alquiler de coches o de asistencia en carretera que opere en la península ibérica.
Granice: Valen empresas de alquiler de coches y clubes o servicios de asistencia en carretera que operen en España, Portugal, Andorra o Gibraltar. No valen marcas de coches ni aseguradoras genéricas sin servicio de asistencia propio.
Osnovni popis: Hertz; Avis; Europcar; Sixt; Enterprise; Rent a Car; RACE; RACC; Goldcar; ACP; Centauro; Record Go
Novi:
1. Budget
2. Alamo
3. National
4. Thrifty
5. Dollar
6. Firefly
7. OK Mobility (OK Rent a Car)
8. Marbesol
9. Cicar
10. Niza Cars
11. Pepecar
12. Drivalia
13. Carjet
14. Guerin (Guerin Rent a Car)
15. Ubeeqo
16. Zity
17. Getaround
18. Hiflycar
19. Avancar
20. Winrent
21. Interrent
22. Auriga Crown (Crown Car Rentals)
23. Malagacar
24. Alquiber
25. Arval
26. Mapfre Asistencia (Mapfre)
27. Línea Directa
28. Allianz Assistance
29. Europ Assistance
30. AXA Assistance
31. ACA (Automòbil Club d'Andorra)
32. Automóvil Club de Portugal
33. Avis Budget
34. Rentalcars
35. Auto Europe

### D1101_01 – Nombra un instrumento o aparato que se usa en la consulta de un médico.
Granice: Solo herramientas y aparatos de exploración, diagnóstico o medición usados en la consulta, en cualquier país de la región; no medicamentos, no partes del cuerpo, no operaciones ni pruebas de laboratorio.
Osnovni popis: Estetoscopio; Termómetro; Tensiómetro; Martillo de reflejos; Otoscopio; Oftalmoscopio; Espéculo; Abatelenguas; Pulsioxímetro; Electrocardiógrafo; Báscula; Tallímetro; Desfibrilador; Ecógrafo; Glucómetro; Dermatoscopio; Lámpara de hendidura; Nebulizador
Novi:
1. Camilla (Camilla de exploración; Camilla de reconocimiento)
2. Linterna de exploración (Linterna; Lámpara de exploración)
3. Diapasón
4. Monofilamento
5. Negatoscopio
6. Optotipos (Tabla de optotipos; Cartel de optotipos)
7. Test de visión
8. Tonómetro
9. Retinógrafo
10. Audiómetro
11. Espirómetro
12. Peak flow (Medidor de flujo espiratorio)
13. Cinta métrica
14. Pulsómetro
15. Monitor
16. Doppler (Doppler portátil)
17. Autoclave
18. Esterilizador
19. Carro de curas
20. Material de sutura (Sutura)
21. Bisturí
22. Pinzas (Pinzas de disección)
23. Tijeras
24. Porta agujas
25. Jeringuilla (Jeringa)
26. Aguja
27. Vendas (Gasas)
28. Torniquete (Compresor)
29. Vaso de espéculo
30. Colposcopio
31. Histeroscopio
32. Anoscopio
33. Rectoscopio
34. Laringoscopio
35. Otoscopio de bolsillo
36. Videootoscopio
37. Lupa
38. Lámpara frontal (Espejo frontal; Espejo de Clar)
39. Cubeta (Batea)
40. Mesa de exploración
41. Biombo
42. Taburete
43. Cardiotocógrafo
44. Doppler fetal (Detector fetal)
45. Medidor de colesterol
46. Lector de tiras
47. Tiras reactivas (Tira de orina)
48. Lanceta
49. Dinamómetro
50. Goniómetro
51. Plicómetro
52. Impedanciómetro
53. Mesa de pediatría (Pesabebés)
54. Pediómetro
55. Camilla ginecológica (Potro; Silla ginecológica)
56. Sillón de exploración

### D1303_01 – Nombra una serie de comedia (sitcom) que se haya emitido en España o Portugal.
Granice: Cuentan series de humor cuyo núcleo es la comedia, como sitcoms y comedias de situación; no valen dramas, telenovelas, series policiacas, noticiarios, concursos ni programas de variedades.
Osnovni popis: Friends; Los Simpson; The Big Bang Theory; Seinfeld; Cheers; Frasier; Aída; La que se avecina; Aquí no hay quien viva; Modern Family; How I Met Your Mother; The Office; Dos hombres y medio; Padres forzosos; El príncipe de Bel-Air; Mr. Bean; Malcolm; Padre de familia; Fawlty Towers; Allô Allô
Novi:
1. Los Serrano
2. Siete vidas (7 vidas)
3. Farmacia de guardia
4. Camera Café
5. Allí abajo
6. Escenas de matrimonio
7. Manos a la obra
8. Médico de familia
9. Hostal Royal Manzanares
10. Vecinos
11. Roseanne
12. Cosas de casa (Family Matters)
13. Salvados por la campana
14. Sabrina, cosas de brujas
15. Alf
16. Webster
17. Scrubs
18. Brooklyn Nine-Nine
19. Parks and Recreation
20. Community
21. Las chicas de oro (The Golden Girls)
22. La niñera (The Nanny)
23. Todo el mundo quiere a Raymond (Everybody Loves Raymond)
24. El rey de Queens (The King of Queens)
25. Will y Grace (Will & Grace)
26. Un chapuzas en casa (Home Improvement)
27. Conta-me como foi
28. Os Malucos do Riso
29. Os Batanetes

### D1604_01 – Nombra una empresa de internet o tecnología fundada en los últimos 50 años que se conozca en España o Portugal.
Granice: Vale cualquier empresa de internet, software o plataformas digitales fundada después de 1975 y conocida en España o Portugal; no valen fabricantes de ordenadores ni portátiles, ni empresas fundadas antes de 1975.
Osnovni popis: Google; Meta; Amazon; Netflix; YouTube; WhatsApp; Instagram; Spotify; X; TikTok; Uber; Airbnb; Booking.com; LinkedIn; eBay; PayPal; Telegram; Yahoo; Tinder; Waze; Zoom; Dropbox; Trivago; Zalando; Vinted; Glovo; Cabify; Wallapop; Revolut; Farfetch; Skyscanner; Idealista; Sapo
Novi:
1. Snapchat
2. Pinterest
3. Reddit
4. Twitch
5. Discord
6. Signal
7. Skype
8. Wikipedia
9. Shazam
10. Duolingo
11. Tumblr
12. Flickr
13. MySpace
14. Napster
15. Tuenti
16. Badoo
17. Bumble
18. Tripadvisor
19. Expedia
20. eDreams (Edreams)
21. Atrápalo
22. Rumbo
23. AliExpress (Alibaba)
24. Temu
25. Shein
26. Etsy
27. Shopify
28. PcComponentes
29. Milanuncios
30. InfoJobs (Infojobs)
31. Fotocasa
32. BlaBlaCar (Blablacar)
33. Bolt
34. Deliveroo
35. Just Eat
36. Too Good To Go
37. Slack
38. Canva
39. Trello
40. Wix
41. WordPress
42. GitHub
43. Adobe
44. Steam
45. Epic Games
46. Roblox
47. Minecraft
48. Supercell
49. Candy Crush (King)
50. Rovio
51. Bizum
52. N26
53. Mercado Libre
54. Trustpilot
55. Zendesk
56. Salesforce
57. Oracle
58. Hotmail
59. Meetic
60. Kayak
61. Rentalcars
62. Despegar

### D1801_01 – Nombra clubes de fútbol de España o Portugal cuya camiseta principal es a rayas.
Granice: Cuentan clubes de España, Portugal, Andorra o Gibraltar cuya camiseta principal tiene rayas (de cualquier color o categoría); no cuentan los equipos que solo usan rayas en una equipación alternativa.
Osnovni popis: Athletic Club; Atlético de Madrid; Fútbol Club Barcelona; Sporting Clube de Portugal; Real Betis Balompié; Real Sociedad; Real Club Deportivo de La Coruña; Real Sporting de Gijón; Girona Fútbol Club; Levante Unión Deportiva; Málaga Club de Fútbol; Sociedad Deportiva Eibar
Novi:
1. Deportivo Alavés (Alavés)
2. Unión Deportiva Almería (Almería)
3. Real Club Deportivo Espanyol (Espanyol)
4. Club Deportivo Castellón (Castellón)
5. Fútbol Club Cartagena (Cartagena)
6. Club Deportivo Mirandés (Mirandés)
7. Club Deportivo Lugo (Lugo)
8. Hércules Club de Fútbol (Hércules)
9. Club Atlético Baleares (Atlético Baleares)
10. Vitória Futebol Clube (Vitória de Setúbal)
11. Leixões Sport Club (Leixões)
12. Varzim Sport Club (Varzim)
13. Gil Vicente Futebol Clube (Gil Vicente)

### D2103_01 – Nombra una seta silvestre de los bosques de la región que sea venenosa o mortal para las personas.
Granice: Cuentan setas que crecen de forma silvestre en bosques, matorrales o troncos de la región y que son tóxicas o mortales si se comen; no cuentan setas comestibles, setas de cultivo ni hongos de jardín.
Osnovni popis: Oronja verde; Mosca amanita; Ángel destructor; Boleto satánico; Amanita pantera; Amanita citrina; Seta del olivo; Entoloma lívido; Gírómitra; Galerina; Cortinario
Novi:
1. Amanita verna (Amanita primaveral)
2. Amanita ocreata
3. Amanita gemmata
4. Amanita junquillea
5. Cortinarius rubellus
6. Lepiota brunneoincarnata
7. Lepiota helveola
8. Lepiota cristata
9. Clitocybe dealbata (Clitocybe blanquecina)
10. Clitocybe rivulosa
11. Inocybe patouillardii (Inocybe de Patouillard)
12. Inocybe geophylla
13. Rubroboletus legaliae
14. Caloboletus calopus
15. Hebeloma crustuliniforme (Hebeloma)
16. Paxillus involutus (Paxilo enrollado)
17. Tricholoma pardinum (Tricoloma tigrino)
18. Tricholoma sulphureum
19. Agaricus xanthodermus (Champiñón amarillento)
20. Russula emetica (Rúsula emética)
21. Hypholoma fasciculare (Hongo de azufre)
22. Psilocybe semilanceata
23. Pholiotina rugosa
24. Conocybe filaris
25. Scleroderma citrinum (Falsa trufa)
26. Lactarius torminosus (Lactario torminoso)
27. Lactarius pyrogalus
28. Mycena pura
29. Entoloma rhodopolium
30. Clitocybe amoenolens
31. Ramaria formosa (Ramaria bonita)

### D2106_01 – Nombra una baya o fruto pequeño que crezca de forma silvestre en el monte o el campo.
Granice: Cuenta frutos pequeños y carnosos de plantas que crecen de forma silvestre en España, Portugal, Andorra o Gibraltar; no cuentan frutas que solo se cultivan en huertos, invernaderos o supermercados.
Osnovni popis: Mora; Fresa silvestre; Arándano; Madroño; Frambuesa silvestre; Endrino; Sauco; Escaramujo; Serbal; Grosella silvestre; Mirto
Novi:
1. Arándano rojo
2. Brecina
3. Gayuba (Uva de oso)
4. Majuelo (Espino albar; Majoleta)
5. Cornejo (Cornejo sanguíneo)
6. Agracejo
7. Rosa mosqueta (Agavanzo)
8. Níspero silvestre
9. Cerezo silvestre (Guinda silvestre)
10. Higo silvestre
11. Lentisco
12. Cornicabra (Terebinto)
13. Aladierno
14. Enebro (Enebrina)
15. Acebo
16. Sorba (Sorbo)
17. Piracanta

### D2402_01 – Nombra periódicos o revistas de noticias conocidos en toda la península ibérica
Granice: Cuentan diarios, semanarios y revistas de actualidad o deportivas editados en España, Portugal, Andorra o Gibraltar; no cuentan emisoras de radio, canales de televisión ni webs sin edición en papel.
Osnovni popis: El País; El Mundo; ABC; La Vanguardia; Marca; AS; El Periódico; Expansión; Cinco Días; La Razón; El Economista; Mundo Deportivo; Sport; Público; Expresso; Diário de Notícias; Jornal de Notícias; Correio da Manhã; Jornal de Negócios; O Jogo; A Bola; Record; Visão; Gibraltar Chronicle; Diari d'Andorra
Novi:
1. El Español
2. El Diario Vasco (Diario Vasco)
3. La Voz de Galicia
4. Heraldo de Aragón (Heraldo)
5. Las Provincias
6. Levante-EMV (Levante)
7. Diario de Navarra
8. El Correo
9. Deia
10. La Nueva España
11. Diario Sur (Sur)
12. Diario de Sevilla
13. El Norte de Castilla
14. Faro de Vigo
15. Diario de Mallorca
16. Última Hora
17. El Día
18. Canarias7
19. La Provincia
20. Ara
21. El Punt Avui
22. Interviú
23. Hola (¡Hola!)
24. Lecturas
25. Semana
26. Pronto
27. Diez Minutos
28. El Jueves
29. 20 Minutos (20minutos)
30. Diario de León
31. O Século
32. A Capital
33. Diário Económico
34. Sol
35. Sábado
36. Focus
37. Notícias Magazine
38. Caras
39. Correio do Minho
40. Diário de Coimbra
41. Açoriano Oriental
42. Diário de Notícias da Madeira
43. Jornal da Madeira
44. Correio dos Açores
45. Jornal de Leiria
46. El Periòdic d'Andorra (El Periódico de Andorra)
47. Bondia
48. Gibraltar Panorama
49. Ideal
50. Granada Hoy
