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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_02 – Nombra una cascada natural famosa de la península ibérica.
Granice: Solo cascadas naturales; no cuentan presas, fuentes ni saltos artificiales.
Osnovni popis: Cola de Caballo; Salto del Nervión; Chorros del Río Mundo; Cascata do Arado; Fervenza do Ézaro; Cascata da Fraga da Pena
Novi:
1. Cascada de Sorrosal (Sorrosal)
2. Gradas de Soaso (Cascada de Soaso)
3. Cascada de Cotatuero (Cotatuero)
4. Cascada de Tamborrotera
5. Cascada de la Cimbarra (Cimbarra)
6. Salto de Bierge (Cascada de Bierge)
7. Cascada de Gujuli (Gujuli)
8. Chorro de Navafría
9. Chorro de Horcajo (Chorrera de Horcajo)
10. Cascada del Hervidero
11. Cascadas del Huéznar (Cascadas de San Nicolás del Puerto)
12. Pozo de los Humos (Salto del Pozo de los Humos)
13. Cascada de Orbaneja del Castillo (Orbaneja)
14. Cascada de Pitões das Júnias (Cascata de Pitões das Júnias)
15. Fisgas de Ermelo (Cascata das Fisgas de Ermelo)
16. Cascata do Poço Negro (Poço Negro)
17. Cascata do Tahiti (Tahiti)
18. Cascata da Cabreia (Cabreia)
19. Frecha da Mizarela (Cascata da Frecha da Mizarela)
20. Cascada de Xurés

### K0101_03 – Nombra un canal navegable o artificial de la península ibérica.
Granice: Canales artificiales o ríos canalizados para navegación o riego; no cuentan ríos naturales.
Osnovni popis: Canal de Castilla; Canal Imperial de Aragón; Canal de Urgell; Canal de Isabel II; Canal de Amposta; Canal Bajo del Guadalquivir; Canal de Navarra; Canal de Mira
Novi:
1. Canal de Tauste
2. Canal de Lodosa
3. Canal de Bardenas (Canales de Bardenas)
4. Canal del Henares
5. Canal del Cinca
6. Canal de Orellana (Canal de Orellana y Zújar)
7. Canal de Zújar
8. Canal del Dique
9. Canal del Trasvase Tajo-Segura (Trasvase Tajo-Segura)
10. Canal del Taibilla (Canal Taibilla)
11. Canal de Alviela (Canal do Alviela)
12. Canal de Ovar
13. Canal Central de Aveiro (Canal Central)
14. Canal de São Roque
15. Canal de Cabrera
16. Canal de Piles
17. Canal Alto de Cinca
18. Canal de Serós
19. Canal de Pinilla
20. Canal de Segarra-Garrigues (Segarra-Garrigues)
21. Canal Principal d'Urgell
22. Canal de la Dreta de l'Ebre
23. Canal de l'Esquerra de l'Ebre
24. Canal de Cuéllar

### K0103_01 – Nombra una localidad de la región cuyo nombre incluya un santo (San, Santa, Sant, Santo, São o similar); no calles, edificios ni accidentes geográficos.
Granice: 
Osnovni popis: Santiago de Compostela; San Sebastián; San Fernando; San Lorenzo de El Escorial; San Javier; San Vicente de la Barquera; Sant Cugat del Vallès; Sant Feliu de Llobregat; Sant Julià de Lòria; Santa Coloma; Santo Domingo de la Calzada; Santa Maria da Feira; São João da Madeira; São Pedro do Sul; Santiago do Cacém; São Brás de Alportel; São Martinho do Porto
Novi:
1. San Roque
2. Santa Cruz de Tenerife (Santa Cruz)
3. San Cristóbal de La Laguna (La Laguna)
4. San Sebastián de los Reyes
5. San Martín de Valdeiglesias
6. Santa Eulalia del Río (Santa Eulària des Riu)
7. Sant Antoni de Portmany
8. Sant Joan Despí
9. Sant Boi de Llobregat
10. Sant Adrià de Besòs
11. Santa Perpètua de Mogoda
12. Sant Pere de Ribes
13. Sant Quirze del Vallès
14. Sant Sadurní d'Anoia
15. Sant Vicenç dels Horts
16. Sant Joan de les Abadesses
17. Sant Carles de la Ràpita
18. Santander
19. Santoña
20. Santillana del Mar
21. Santa Pola
22. San Pedro del Pinatar
23. San Pedro de Alcántara
24. San Bartolomé de Tirajana
25. Santa Cruz de la Palma
26. Santo Domingo de Silos
27. San Millán de la Cogolla
28. San Clemente
29. San Juan de Aznalfarache
30. Santa Fe
31. San Esteban de Gormaz
32. Santa Marta de Tormes
33. São João da Pesqueira
34. Santo Tirso
35. Santa Marta de Penaguião
36. Santa Comba Dão
37. Vila Real de Santo António
38. São Bartolomeu de Messines
39. São Vicente (Madeira) (São Vicente)
40. São Teotónio
41. Santo André
42. Sant Julià de Ramis
43. Sant Hilari Sacalm
44. Santa Susanna
45. Santa Margalida
46. Sant Llorenç des Cardassar
47. San Vicente del Raspeig
48. Santa Coloma de Gramenet
49. Santa Coloma de Farners
50. San Andrés del Rabanedo
51. Santiago de la Ribera
52. San Fernando de Henares

### K0103_02 – Nombra una localidad de la región cuyo nombre contenga una palabra para «puente» (Puente, Ponte, Pont o similar); no puentes ni monumentos en sí.
Granice: 
Osnovni popis: Pontevedra; Puente la Reina; Ponte de Lima; Puente Genil; Pontedeume; Ponteareas; Ponte da Barca; Ponte de Sor; Puente del Arzobispo; Pont de Suert; Pont de Vilomara i Rocafort; Pontecesures
Novi:
1. Ponferrada
2. Puente Viesgo
3. Ponteceso
4. Ponte Caldelas
5. As Pontes de García Rodríguez (As Pontes)
6. Ponts
7. Pont de Molins
8. Pontons
9. Pont d'Armentera
10. Pontós
11. Puente del Congosto
12. Puente de Génave
13. Puente San Miguel
14. Puente Duero
15. Puente de Domingo Flórez
16. Puente de Montañana
17. Puentenansa
18. Pontejos
19. Pontével
20. Ponte da Pedra
21. Pontinha
22. Ponte de Vagos
23. Puentelarrá
24. Puente Mayorga
25. Puentedura

### K0103_03 – Nombra una localidad de la región cuyo nombre contenga una palabra para «monte», «montaña», «sierra», «puig» o «colina» en cualquier lengua local; no montañas ni sierras sin población.
Granice: 
Osnovni popis: Montblanc; Puigcerdà; Montalegre; Monte Gordo; Montemor-o-Novo; Montemor-o-Velho; Monte Real; Montoro; Montemayor; Monteagudo; Montcada i Reixac; Montmeló; Montalbán; Montijo; Montanejos; Montesa; Puigpelat
Novi:
1. Collado Villalba
2. Collado Mediano
3. Montefrío
4. Montánchez
5. Montgat
6. Montornès del Vallès
7. Montroig del Camp (Mont-roig del Camp)
8. Monforte de Lemos
9. Monforte (Portugal) (Monforte)
10. Montejaque
11. Montealegre
12. Montellano
13. Montequinto
14. Montmell
15. Monterrei
16. Montargil
17. Montenegro (Faro) (Montenegro)
18. Monte Redondo
19. Monistrol de Montserrat
20. Monistrol de Calders
21. El Puig de Santa Maria (Puig de Santa Maria)
22. Puig-reig
23. Puigdàlber
24. Puigverd de Lleida
25. Serra (Valencia) (Serra)
26. Serra de Outes
27. Sierra Engarcerán
28. Sierra de Yeguas
29. Cerro Muriano
30. El Cerro de Andévalo (Cerro de Andévalo)
31. Puebla de la Sierra
32. Montmajor
33. Muntanyola

### K0104_01 – Nombra un pico o montaña concreta con nombre propio de la península ibérica o de sus islas (no una cordillera ni una sierra entera). Cuenta si es muy alto o muy conocido.
Granice: 
Osnovni popis: Teide; Aneto; Mulhacén; Veleta; Monte Perdido; Posets; Puigmal; Pedraforca; Almanzor; Peñalara; Moncayo; Naranjo de Bulnes; Coma Pedrosa; Pico da Estrela; Pico Ruivo; Pico; Peñón de Gibraltar; Montserrat
Novi:
1. Torre de Cerredo (Torrecerredo)
2. Alcazaba
3. Vignemale
4. Maladeta
5. Perdiguero
6. Collarada
7. Balaitús
8. Peña Ubiña
9. Peña Vieja
10. Peña Trevinca
11. Calar Alto
12. Pico de las Nieves
13. Roque de los Muchachos
14. Roque Nublo
15. Pico Viejo
16. Puig Major
17. Puig de Massanella
18. Puig de Galatzó
19. Monte Toro
20. Sa Talaia
21. Pic de l'Estanyó (Estanyó)
22. Pic de Casamanya
23. Pico Arieiro (Pico do Arieiro)
24. Pico de Aitana (Aitana)
25. Puig Campana
26. Montgó
27. Monte Naranco
28. Monte Igueldo
29. Monte Urgull
30. Tibidabo
31. Montjuïc
32. Monte Aloia
33. Peña Cabarga
34. Pico Tres Mares
35. Pico Espigüete
36. Peña Santa de Enol
37. Cabeza de Hierro
38. Pico Anayet
39. Pico Sobarcal
40. Pico do Gerês

### K0104_02 – Nombra una región histórica o tradicional de la península ibérica o de sus islas, con nombre antiguo o regional (no un país entero). Cuentan también las comarcas tradicionales de una provincia.
Granice: 
Osnovni popis: Castilla; Andalucía; Galicia; Extremadura; Aragón; Navarra; Cataluña; Asturias; La Mancha; Algarve; Alentejo; Ribatejo; Trás-os-Montes; Entre-Douro-e-Minho; Bierzo; Vasconia; Maragatería; Sayago; Alcarria; La Rioja
Novi:
1. Ampurdán (Empordà)
2. Penedès
3. Maestrazgo (Maestrat)
4. Bajo Aragón
5. Cerdaña (Cerdanya)
6. Ribagorza
7. La Jacetania (Jacetania)
8. Somontano
9. Las Hurdes (Hurdes)
10. La Vera
11. Alpujarra (La Alpujarra)
12. Axarquía
13. Campo de Gibraltar
14. Tierra de Campos
15. Garrotxa
16. Priorat
17. Bages
18. Maresme
19. Los Monegros (Monegros)
20. Rías Baixas
21. Rías Altas
22. Costa da Morte
23. Terra Chá
24. Ribeira Sacra
25. Las Merindades (Merindades)
26. Serranía de Ronda
27. Sierra Morena
28. Los Pedroches
29. La Serena
30. Tierra de Barros
31. La Sagra
32. La Moraña
33. Tierra de Pinares
34. Las Encartaciones (Encartaciones)
35. Tierra Estella (Tierra de Estella)
36. Beira Alta
37. Beira Baixa
38. Beira Litoral
39. Douro Litoral
40. Alto Alentejo
41. Baixo Alentejo
42. Terra Quente
43. Els Ports
44. La Cabrera
45. El Condado

### K0104_03 – Nombra un parque nacional oficialmente protegido de la península ibérica o de sus islas (no parques naturales, regionales ni reservas).
Granice: 
Osnovni popis: Doñana; Teide; Picos de Europa; Ordesa y Monte Perdido; Peneda-Gerês; Timanfaya; Sierra Nevada; Aigüestortes i Estany de Sant Maurici; Cabrera; Garajonay; Caldera de Taburiente; Monfragüe; Cabañeros; Tablas de Daimiel; Islas Atlánticas de Galicia; Sierra de Guadarrama
Novi:
1. Sierra de las Nieves

### K0105_01 – Nombra estaciones de esquí de la península ibérica
Granice: Estaciones de esquí o de nieve en España, Andorra o Portugal; no cuentan pueblos ni montañas sin pistas.
Osnovni popis: Baqueira-Beret; Sierra Nevada; Formigal; Grandvalira; La Molina; Candanchú; Astún; Navacerrada; Vallnord; Cerler; Boí Taüll; Panticosa; La Covatilla; Valdesquí; Alto Campoo; Penhas da Saúde; Ordino Arcalís; Valdelinares; Javalambre
Novi:
1. Masella
2. Espot Esquí (Espot)
3. Port Ainé
4. Port del Comte
5. Vall de Núria
6. Tavascan
7. Soldeu-El Tarter (Soldeu; El Tarter)
8. Pas de la Casa
9. Grau Roig
10. Manzaneda
11. San Isidro
12. Fuentes de Invierno
13. Valgrande-Pajares (Pajares)
14. La Pinilla
15. Valdezcaray
16. Leitariegos
17. Navafría (Puerto de Navafría)
18. Tuixent-La Vansa

### K0105_02 – Nombra localidades costeras de Iberia conocidas por sus playas y vacaciones de verano
Granice: Localidades o ciudades costeras de España o Portugal; no playas sueltas, no pueblos de pesca pequeños.
Osnovni popis: Benidorm; Marbella; Albufeira; Lloret de Mar; Salou; Torremolinos; Cascais; Sitges; Nerja; Cambrils; Portimão; Lagos; Vilamoura; Estoril; Torrevieja; Gandía; Peñíscola; Nazaré; Sant Antoni de Portmany; Costa da Caparica; Oropesa del Mar; Benicàssim; Roquetas de Mar; Quarteira; Calella; Estepona; Mojácar
Novi:
1. Fuengirola
2. Benalmádena
3. Dénia
4. Jávea (Xàbia)
5. Calpe (Calp)
6. Altea
7. Santa Pola
8. Tossa de Mar
9. Platja d'Aro (Playa de Aro)
10. Roses (Rosas)
11. Blanes
12. Sanxenxo (Sangenjo)
13. Isla Cristina
14. Chiclana de la Frontera (Chiclana)
15. Conil de la Frontera (Conil)
16. Tarifa
17. Almuñécar
18. Torre del Mar
19. Rincón de la Victoria
20. La Manga (La Manga del Mar Menor)
21. Playa del Inglés
22. Maspalomas
23. Puerto del Carmen
24. Costa Adeje
25. Playa de las Américas
26. Magaluf
27. Alcúdia
28. Santa Ponsa
29. Tavira
30. Armação de Pêra
31. Figueira da Foz
32. Espinho
33. Póvoa de Varzim
34. Alvor
35. Praia da Luz
36. Matalascañas
37. Santa Eulària des Riu (Santa Eulalia del Río)
38. Playa de Palma
39. Cala Millor
40. Cala Ratjada
41. Puerto Pollensa (Port de Pollença)
42. Isla Canela
43. Islantilla
44. Punta Umbría
45. Vera Playa
46. Aguadulce
47. Mazarrón
48. Pineda de Mar
49. Malgrat de Mar
50. Vinaròs
51. La Pineda
52. Corralejo
53. Morro Jable

### K0105_03 – Nombra pequeños pueblos pesqueros o puertos costeros de Iberia
Granice: Pueblos o puertos pequeños en la costa de España o Portugal; no ciudades grandes, no playas ni resorts turísticos grandes.
Osnovni popis: Cadaqués; Cudillero; Combarro; Olhão; Ericeira; Sesimbra; Carvoeiro; Lekeitio; Getaria; Mundaka; Muros; Garrucha; Peniche; Ferragudo; Ondarroa; Cedeira; Burgau
Novi:
1. Llafranc
2. Calella de Palafrugell
3. Tamariu
4. L'Escala
5. L'Estartit
6. Camariñas
7. Muxía
8. Corcubión
9. Fisterra (Finisterre)
10. Malpica de Bergantiños (Malpica)
11. Laxe
12. A Guarda
13. Baiona
14. Luarca
15. Lastres
16. Candás
17. Tapia de Casariego
18. Elantxobe
19. Bermeo
20. Pasaia (Pasajes)
21. Mutriku
22. Zumaia
23. Orio
24. Plentzia
25. San José (Almería) (San José)
26. Las Negras
27. Agua Amarga
28. Cabanas de Tavira
29. Fuseta (Fuzeta)
30. Santa Luzia
31. Costa Nova
32. Afurada
33. Zambujeira do Mar
34. Porto Covo
35. Vila Nova de Milfontes
36. Sagres
37. Salema
38. Fornells
39. Cala Figuera
40. Port de Sóller
41. Cabo de Palos
42. Isla de Tabarca (Tabarca)
43. Barbate

### K0105_04 – Nombra playas o calas famosas de Iberia
Granice: Playas, calas o bahías con nombre propio en España o Portugal; no ciudades ni pueblos enteros.
Osnovni popis: Playa de La Concha; Barceloneta; Praia da Rocha; Praia da Marinha; Playa de Las Catedrales; Playa de la Malvarrosa; Praia da Falésia; Benagil; Cala Comte; Es Trenc; Ses Illetes; Praia do Camilo; Playa de Rodas; Playa de Zurriola; Playa de Ondarreta; Playa de Los Lances; Playa de Bolonia; Playa de Samil; Playa de Matalascañas; Playa del Silencio; Playa de Mónsul
Novi:
1. Playa de la Victoria
2. Playa de la Caleta
3. Cala Macarella
4. Cala Macarelleta
5. Cala Mitjana
6. Cala Turqueta
7. Cala Varques
8. Cala Salada
9. Cala Saona
10. Playa de Migjorn (Platja de Migjorn)
11. Ses Salines (Ibiza) (Playa de Ses Salines)
12. Playa de Cavall d'Hort
13. Playa de Muro
14. Playa de Bogatell
15. Playa de la Mar Bella
16. Nova Icària
17. Playa de Poniente
18. Playa de Levante
19. Playa del Postiguet
20. Playa de San Juan
21. Playa de Las Teresitas (Las Teresitas)
22. Playa de Maspalomas
23. Playa de Papagayo (Playas de Papagayo)
24. Playa de Famara
25. Playa de Cofete
26. Playa de Sotavento
27. Playa de Zahara de los Atunes
28. Playa de Los Genoveses (Los Genoveses)
29. Playa de Barronal
30. Playa de Cantarriján
31. Playa de Maro
32. Playa de Burriana
33. Playa de El Sardinero (El Sardinero)
34. Playa de Langre
35. Playa de Gulpiyuri (Gulpiyuri)
36. Playa de Torimbia
37. Playa de Carnota
38. Playa de A Lanzada
39. Praia do Guincho (Guincho)
40. Praia da Ursa
41. Praia de Carcavelos
42. Praia do Norte
43. Praia da Adraga
44. Praia da Arrifana
45. Praia do Amado
46. Praia de Dona Ana
47. Praia do Barril
48. Praia de Odeceixe
49. Praia da Comporta
50. Praia de Faro
51. Praia da Luz
52. Playa de Calblanque
53. Playa de los Muertos
54. Playa de El Palmar
55. Cala del Moraig
56. Cala Granadella
57. Cala Sa Tuna
58. Cala Aiguablava (Aiguablava)
59. Playa de Rodiles
60. Cala Pi
61. Caló des Moro
62. Cala d'Hort
63. Cala Bassa

### K0106_01 – Nombra una ciudad o municipio de España o Portugal conocido sobre todo por su industria pesada (siderurgia, química, minería o astilleros).
Granice: Cuenta solo localidades con industria pesada reconocida. No cuentan las grandes ciudades por su peso general, ni la industria textil, alimentaria o ligera.
Osnovni popis: Gijón; Huelva; Tarragona; Vigo; Ferrol; Cartagena; Avilés; Sagunto; Puertollano; Ponferrada; Linares; Langreo; Mieres; Sestao; Barakaldo; Setúbal; Barreiro; Sines; Estarreja
Novi:
1. Algeciras
2. San Roque
3. Los Barrios
4. Reinosa
5. Muskiz
6. Almadén
7. Peñarroya-Pueblonuevo
8. Minas de Riotinto (Riotinto)
9. Nerva
10. Puerto Real
11. Flix
12. Palos de la Frontera
13. Seixal
14. Castro Verde
15. Aljustrel
16. Cercs
17. Cardona
18. Castellón de la Plana
19. San Martín del Rey Aurelio
20. Villablino
21. Guardo

### K0202_01 – Nombra un puerto de montaña de Iberia.
Granice: Solo pasos de montaña con nombre (puerto, collado, col) en España, Portugal o Andorra; no montañas, cordilleras, carreteras ni túneles.
Osnovni popis: Puerto de Navacerrada; Puerto de Somosierra; Puerto de Pajares; Puerto de Piedrafita; Puerto del Pico; Puerto de Somport; Puerto del Escudo; Puerto de Leitariegos; Puerto de la Morcuera; Puerto de Cotos; Puerto de Tornavacas; Puerto de Piqueras; Port d'Envalira; Port de la Bonaigua
Novi:
1. Puerto de Canencia
2. Puerto de la Cruz Verde
3. Puerto de los Leones (Alto del León)
4. Puerto de Guadarrama
5. Puerto de Navafría
6. Puerto de Orduña
7. Puerto de Urkiola (Alto de Urkiola)
8. Puerto de Etxegarate (Puerto de Echegárate)
9. Puerto de Velate
10. Puerto de Ibañeta (Ibañeta)
11. Puerto de Belagua
12. Puerto de Cotefablo
13. Puerto de San Glorio
14. Puerto de Tarna
15. Puerto de Ventana
16. Puerto de Piedrasluengas
17. Puerto de Pandetrave
18. Puerto de Santa Inés
19. Puerto de la Ragua
20. Puerto de Despeñaperros (Despeñaperros)
21. Puerto de Honduras
22. Puerto de Béjar
23. Puerto de Menga
24. Puerto del Boquerón
25. Puerto de Mijares
26. Puerto de Foncebadón
27. Puerto de San Isidro
28. Puerto del Manzanal
29. Puerto de Alisas
30. Puerto de los Tornos
31. Puerto de Estacas de Trueba
32. Puerto de Lizarraga
33. Puerto de Larrau
34. Coll de Nargó
35. Coll de Rates
36. Coll de Jou
37. Coll de Panissars
38. Coll de Tosses
39. Coll de la Gallina
40. Coll de Beixalís
41. Coll d'Ordino
42. Port del Cantó
43. Portela do Homem
44. Portela de Leonte
45. Alto do Marão
46. Puerto de Cerredo

### K0202_02 – Nombra un pueblo de montaña conocido por los turistas en Iberia.
Granice: Pueblos o aldeas situados en zonas de montaña (Pirineos, Picos de Europa, Sierra Nevada, Gredos, Serra da Estrela, Andorra, Serra de São Mamede…); no ciudades, no pueblos de costa; solo España, Portugal y Andorra.
Osnovni popis: Benasque; Torla; Vielha; Bielsa; Bulnes; Potes; Valldemossa; Monsanto; Piódão; Marvão; Capileira; Pampaneira; Sotres; Ordino; Canillo
Novi:
1. Aínsa
2. Alquézar
3. Albarracín
4. Mogarraz
5. La Alberca
6. Candelario
7. Mogrovejo
8. Camaleño
9. Covadonga
10. Arenas de Cabrales
11. Poncebos
12. Espinama
13. Tresviso
14. Sallent de Gállego
15. Panticosa
16. Broto
17. Fanlo
18. Ansó
19. Hecho
20. Isaba
21. Roncal
22. Burguete
23. Roncesvalles
24. Zugarramurdi
25. Setcases
26. Camprodon
27. Ribes de Freser
28. Queralbs
29. Llívia
30. Bellver de Cerdanya
31. Esterri d'Àneu
32. Taüll
33. Arties
34. Salardú
35. Gósol
36. Trevélez
37. Bubión
38. Pitres
39. Güéjar Sierra
40. Cazorla
41. Grazalema
42. Zahara de la Sierra
43. Cuacos de Yuste
44. Candeleda
45. Hoyos del Espino
46. Mombeltrán
47. San Martín del Castañar
48. Miranda del Castañar
49. Linhares da Beira
50. Manteigas
51. Sortelha
52. Soajo
53. Lindoso
54. Pitões das Júnias
55. Castro Laboreiro
56. Sistelo
57. Arinsal
58. La Massana
59. Encamp
60. Pal
61. Soldeu
62. El Tarter

### K0203_01 – Nombra una capital de un país fuera de Europa.
Granice: Vale cualquier capital de un país que esté por completo fuera de Europa. No cuentan ciudades que no son capital. No cuentan capitales de países europeos ni de países transcontinentales (p. ej. Ankara, Moscú, Nicosia, Tiflis, Bakú).
Osnovni popis: Washington D.C.; Ciudad de México; Buenos Aires; Brasilia; Lima; Bogotá; Santiago de Chile; Caracas; La Habana; Quito; La Paz; Sucre; Asunción; Montevideo; Panamá; San José; Managua; Tegucigalpa; San Salvador; Ciudad de Guatemala; Santo Domingo; Puerto Príncipe; Kingston; Ottawa; Canberra; Wellington; Tokio; Pekín; Seúl; Pyongyang; Taipéi; Ulán Bator; Manila; Yakarta; Kuala Lumpur; Singapur; Bangkok; Hanói; Phnom Penh; Vientián; Nueva Delhi; Katmandú; Daca; Colombo; Islamabad; Kabul; Teherán; Bagdad; Damasco; Beirut; Ammán; Riad; Abu Dabi; Doha; Kuwait; Taskent; El Cairo; Argel; Túnez; Rabat; Trípoli; Jartum; Dakar; Acra; Abuya; Yamena; Addis Abeba; Nairobi; Kampala; Dodoma; Kinsasa; Luanda; Lusaka; Harare; Maputo; Pretoria; Antananarivo; Mogadiscio; Port Moresby; Suva
Novi:
1. Brazzaville
2. Uagadugú (Ouagadougou)
3. Bamako
4. Niamey
5. Nuakchot (Nouakchott)
6. Banjul
7. Bisáu (Bissau)
8. Conakri (Conakry)
9. Freetown
10. Monrovia
11. Yamusukro (Yamoussoukro)
12. Lomé
13. Porto Novo
14. Libreville
15. Malabo
16. Yaundé (Yaoundé)
17. Bangui
18. Kigali
19. Gitega
20. Windhoek
21. Gaborone
22. Maseru
23. Mbabane
24. Lilongüe (Lilongwe)
25. Port Louis
26. Victoria (Seychelles) (Victoria)
27. Moroni
28. Yibuti (Djibouti)
29. Asmara
30. Juba
31. Saná (Sanaa)
32. Mascate (Muscat)
33. Manama
34. Dusambé (Dushanbe)
35. Biskek (Bishkek)
36. Asjabad (Ashgabat)
37. Naipyidó (Naypyidaw)
38. Timbu (Thimphu)
39. Malé
40. Bandar Seri Begawan
41. Dili
42. Nukualofa
43. Apia
44. Honiara
45. Port Vila
46. Nassau
47. Belmopán
48. Georgetown
49. Paramaribo
50. Bridgetown
51. Puerto España (Port of Spain)
52. Castries
53. Kingstown
54. Roseau
55. Basseterre
56. Saint John's
57. Saint George's
58. Tarawa
59. Funafuti
60. Yaren
61. Majuro
62. Palikir
63. Melekeok

### K0301_01 – Nombra marcas de combustible con gasolineras en las carreteras de España, Portugal, Andorra o Gibraltar.
Granice: Solo marcas con estaciones de servicio o surtidores en la región; no fabricantes sin gasolineras ni tiendas sin surtidores.
Osnovni popis: Repsol; Cepsa; BP; Shell; Galp; Esso; TotalEnergies; Avia; Q8; Carrefour; Ballenoil; Plenoil; Petronor; Alcampo; Disa
Novi:
1. Prio
2. Gulf
3. Campsa
4. Eroski
5. E.Leclerc (Leclerc)
6. Auchan
7. Costco
8. Petroprix
9. Gasexpress (Gas Express)
10. Bonpreu
11. Intermarché
12. Meroil
13. Valcarce

### K0301_02 – Nombra túneles de carretera con nombre propio por los que circulan coches en la península ibérica o en los Pirineos.
Granice: Solo túneles viarios con nombre propio en España, Portugal o Andorra; no ferroviarios ni de metro.
Osnovni popis: Guadarrama; Cadí; Vielha; Vallvidrera; Bielsa; Somport; Marão; Marquês
Novi:
1. Piedrafita
2. Negrón
3. Artxanda (Archanda)
4. Somosierra
5. Envalira
6. Dos Valires
7. La Rovira
8. Garraf
9. Sóller
10. Despeñaperros
11. Beiramar
12. Monsanto
13. Rego
14. Caramulo

### K0302_01 – Nombra un oficio o puesto de trabajo en el ferrocarril, en estaciones, en la vía o a bordo de los trenes de España o Portugal.
Granice: Solo puestos de personal ferroviario (estaciones, vía, trenes); no empresas, no nombres de trenes, no trabajos fuera del ferrocarril.
Osnovni popis: Maquinista; Revisor; Interventor; Jefe de estación; Jefe de tren; Taquillero; Mozo de estación; Guardagujas; Jefe de circulación; Señalero; Peón de vía; Azafata
Novi:
1. Factor de circulación (Factor)
2. Fogonero
3. Guardabarreras (Guardavía)
4. Capataz de vía
5. Ayudante de maquinista
6. Maquinista de maniobras
7. Operador de enclavamientos
8. Mantenedor de vía (Mantenedor de infraestructura)
9. Mantenedor de catenaria
10. Controlador de circulación (Operador de circulación)
11. Jefe de maniobras
12. Agente de atención al cliente
13. Auxiliar de estación
14. Maniobrista
15. Guardafrenos
16. Cantonero
17. Limpiador de trenes
18. Mecánico de tren
19. Vigilante de seguridad

### K0302_02 – Nombra una línea ferroviaria de montaña o de paisaje bonito en España o Portugal que atraiga a turistas.
Granice: Líneas con nombre propio; incluye cremalleras y líneas históricas o turísticas; no vale una sola estación ni la alta velocidad.
Osnovni popis: Cremallera de Núria; Cremallera de Montserrat; Tren de Sóller; Tren de la Fresa; Ferrocarril de Canfranc; Línea del Duero; Línea del Tua; Tren de los Ojos Negros
Novi:
1. Transcantábrico (Tren Transcantábrico)
2. Al-Ándalus (Tren Al-Ándalus)
3. Costa Verde Express
4. Tren de Felipe II
5. Tren de Cervantes
6. Tren del Vino
7. Tren dels Llacs
8. Tren del Ciment
9. Tren de Don Quijote
10. Tren Medieval
11. Ferrocarril de la Robla (La Robla)
12. Línea Ronda-Algeciras (Tren de Ronda)
13. Cercedilla-Cotos (Tren de Cotos)
14. Linha do Corgo
15. Linha do Vouga
16. Comboio Histórico do Douro (Tren Histórico del Duero)
17. Tren de Arganda

### K0303_01 – Nombra tipos de vehículos que se ven en las carreteras de Iberia
Granice: Vehículos que circulan por carretera o calle; no trenes, tranvías ni barcos.
Osnovni popis: coche; camión; autobús; autocar; furgoneta; moto; ciclomotor; bicicleta; tractor; camioneta; taxi; remolque; caravana; quad; patinete; tuk-tuk; ambulancia; coche de policía; camión de bomberos; grúa; hormigonera; máquina barredora; carro tirado por burro
Novi:
1. todoterreno (4x4)
2. SUV
3. monovolumen
4. descapotable
5. bicicleta eléctrica
6. scooter (vespa)
7. motocarro
8. minibús
9. microbús
10. autobús escolar
11. autobús urbano
12. camión cisterna
13. camión de la basura (camión de recogida de basuras)
14. quitanieves
15. carruaje (carro)
16. calesa
17. monopatín
18. triciclo
19. Piaggio Ape (ape)
20. mototaxi
21. carretilla elevadora
22. segway
23. coche eléctrico
24. camión de reparto
25. camión volquete (volquete)

### K0303_02 – Nombra infracciones de tráfico por las que te pueden multar o parar la policía en Iberia
Granice: Faltas al volante o con el vehículo que pueden acarrear multa o control policial en España, Portugal, Andorra o Gibraltar.
Osnovni popis: exceso de velocidad; conducir bajo los efectos del alcohol; conducir bajo los efectos de drogas; usar el móvil al volante; no llevar cinturón de seguridad; saltarse un semáforo en rojo; no respetar una señal de stop; aparcar en doble fila; aparcar en un vado; conducir sin carné; conducir sin seguro; circular sin ITV; adelantar en línea continua; circular en sentido contrario; no respetar la distancia de seguridad; no llevar chaleco reflectante; aparcar en plaza de discapacitados; circular con neumáticos lisos; conducir con auriculares puestos
Novi:
1. no llevar casco (circular sin casco)
2. no usar sistema de retención infantil
3. aparcar en zona de carga y descarga
4. aparcar en paso de peatones
5. aparcar en zona azul sin ticket (aparcar sin pagar la ORA)
6. aparcar en carril bus
7. circular por el carril bus
8. no ceder el paso
9. no respetar el ceda el paso
10. no usar el intermitente (no señalizar el giro)
11. cambio de sentido prohibido
12. giro indebido
13. conducir de forma distraída
14. cambiar de carril sin señalizar
15. circular sin luces
16. conducir temerariamente (conducción temeraria)
17. circular por el arcén
18. adelantar por la derecha
19. dar marcha atrás en autopista
20. no llevar la documentación del vehículo
21. no llevar triángulos de emergencia
22. llevar detector de radar
23. carga mal sujeta
24. ruido excesivo del escape
25. no respetar un paso de peatones
26. exceso de pasajeros
27. carreras ilegales
28. no llevar el permiso de circulación

### K0304_01 – Nombra un lugar o un trámite del aeropuerto por el que pasa todo viajero.
Granice: Vale cualquier paso, zona o servicio dentro del aeropuerto (terminal, controles, embarque, llegada, aparcamiento); no valen aerolíneas, aviones, ciudades ni tipos de vuelo.
Osnovni popis: Facturación; Control de seguridad; Puerta de embarque; Sala de embarque; Control de pasaportes; Aduana; Consigna de equipaje; Cinta de equipajes; Sala de llegadas; Duty free; Tienda de souvenirs; Cafetería; Restaurante; Sala VIP; Mostrador de información; Mostrador de alquiler de coches; Oficina de objetos perdidos; Pasarela telescópica; Capilla; Baños; Cajero automático; Oficina de cambio; Farmacia; Quiosco; Aparcamiento; Escaleras mecánicas; Estación de tren; Oficina de reclamaciones de equipaje; Punto de encuentro
Novi:
1. Mostrador de la aerolínea (Mostrador de aerolínea)
2. Zona de recogida de equipaje (Recogida de equipajes)
3. Punto de información turística
4. Zona de fumadores
5. Control de equipaje de mano
6. Autofacturación (Check-in automático; Quiosco de facturación)
7. Control biométrico
8. Pasillo de embarque
9. Zona infantil (Zona de juegos infantiles)
10. Sala de lactancia
11. Aparcamiento de corta estancia
12. Aparcamiento de larga estancia
13. Parada de taxis (Zona de taxis)
14. Parada de autobús
15. Zona de restauración (Zona de comidas)
16. Cargadores de móvil (Zona de carga de móviles)
17. Wifi gratuito
18. Control de fronteras Schengen
19. Oficina de policía
20. Centro médico (Puesto de primeros auxilios)
21. Mostrador de atención al pasajero
22. Zona de recogida de pasajeros
23. Autobús de pista (Autobús al avión)
24. Sala de tránsito
25. Equipaje fuera de formato (Equipaje especial)
26. Venta de billetes (Taquilla)

### K0305_01 – Nombra algo que la gente hace mientras viaja en autobús, tranvía o metro.
Granice: Actividades de los pasajeros durante el viaje en la región. No cuentan las acciones de conductores o personal ni lo que se hace en las paradas.
Osnovni popis: Leer el periódico; Leer un libro; Escuchar música; Mirar el móvil; Hablar por teléfono; Dormir; Mirar por la ventana; Comer; Validar el billete; Escribir mensajes; Trabajar con el portátil; Hacer crucigramas; Hacer ganchillo
Novi:
1. Charlar con otros pasajeros
2. Hacer fotos (Sacar fotos)
3. Ver series (Ver vídeos)
4. Jugar con el móvil
5. Estudiar
6. Leer apuntes
7. Hacer sudokus
8. Maquillarse
9. Escuchar podcasts
10. Ceder el asiento
11. Mirar a la gente
12. Dibujar
13. Hacer una videollamada
14. Mirar las redes sociales
15. Pulsar el botón de parada (Pulsar el timbre)
16. Agarrarse a la barra
17. Ir de pie
18. Beber café
19. Escuchar conversaciones ajenas
20. Cambiar de asiento
21. Leer en el móvil

### K0305_02 – Nombra un objeto que llevan consigo los pasajeros en el autobús o el tranvía.
Granice: Objetos que los pasajeros traen a bordo, no animales ni equipamiento del vehículo.
Osnovni popis: Mochila; Bolsa de la compra; Paraguas; Maleta; Bolso; Carrito de bebé; Bicicleta plegable; Auriculares; Botella de agua; Periódico; Cesta; Maceta; Contrabajo
Novi:
1. Bolsa de deporte
2. Maletín
3. Portátil (Ordenador portátil)
4. Móvil
5. Cartera
6. Monedero
7. Abono transporte (Tarjeta de transporte)
8. Billete
9. Bastón
10. Muletas
11. Patinete plegable
12. Guitarra
13. Libro
14. Termo
15. Ramo de flores (Flores)
16. Paquete
17. Caja
18. Barra de pan
19. Gafas de sol
20. Tablet
21. Cargador
22. Llaves
23. Silla de paseo
24. Bolsa de playa
25. Nevera portátil
26. Cámara de fotos
27. Casco de moto
28. Casco de bicicleta
29. Instrumento musical

### K0401_01 – Nombra un lago o laguna natural de la península ibérica (España, Portugal, Andorra o Gibraltar) con una localidad conocida a la orilla
Granice: Sólo lagos naturales o lagunas grandes con una localidad con nombre en la orilla; el nombre del lago cuenta; los embalses no cuentan
Osnovni popis: Laguna de la Albufera; Lago de Sanabria; Estany de Banyoles; Laguna de Óbidos; Laguna de las Sete Cidades; Laguna de Gallocanta; Laguna de Fuente de Piedra; Laguna das Furnas; Lagoa de Melides
Novi:
1. Mar Menor
2. Lagunas de Ruidera (Ruidera)
3. Laguna Negra
4. Lago de Carucedo
5. Laguna de Villafáfila (Lagunas de Villafáfila)
6. Albufera de Mallorca (S'Albufera)
7. Laguna de Zóñar
8. Lagoa de Santo André
9. Lagoa de Albufeira
10. Lagoa do Fogo (Lagoa de Fogo)

### K0401_02 – Nombra un embalse o pantano artificial de la península ibérica (España, Portugal o Andorra) creado por una presa
Granice: Sólo lagos artificiales creados por una presa; los lagos naturales y las lagunas no cuentan
Osnovni popis: Embalse de Alqueva; Embalse de Buendía; Embalse de Entrepeñas; Embalse de Riaño; Embalse de Mequinenza; Embalse de La Serena; Embalse de Alcántara; Embalse de Castelo de Bode; Embalse de Contreras; Embalse de Ricobayo; Embalse de Sau; Embalse de Yesa; Embalse de Valdecañas
Novi:
1. Embalse de Almendra
2. Embalse de Cíjara
3. Embalse de García de Sola
4. Embalse de Orellana
5. Embalse de Gabriel y Galán
6. Embalse de Alarcón
7. Embalse de Iznájar
8. Embalse de La Breña
9. Embalse de Bermejales
10. Embalse de Negratín
11. Embalse de Rules
12. Embalse de Béznar
13. Embalse de Guadalcacín
14. Embalse de Zahara-El Gastor
15. Embalse de Tranco de Beas
16. Embalse de La Pedrera
17. Embalse de Santillana
18. Embalse de El Atazar
19. Embalse de El Vellón
20. Embalse de Valmayor
21. Embalse de Pinilla
22. Embalse de Riosequillo
23. Embalse de San Juan
24. Embalse de Barrios de Luna
25. Embalse de Salime
26. Embalse de Belesar
27. Embalse de Portodemouros
28. Embalse del Ebro (Embalse de Ebro)
29. Embalse de Ullíbarri-Gamboa
30. Embalse de Urrunaga
31. Embalse de Itoiz
32. Embalse de Lanuza
33. Embalse de El Grado
34. Embalse de Barasona
35. Embalse de Santa Ana
36. Embalse de Canelles
37. Embalse de Oliana
38. Embalse de Rialb
39. Embalse de Susqueda
40. Embalse de Ribarroja
41. Embalse de Flix
42. Embalse de Guadalest
43. Embalse de Benagéber
44. Embalse de Tous
45. Embalse del Cenajo
46. Embalse de la Fuensanta
47. Embalse del Talave
48. Barragem do Alto Rabagão
49. Barragem de Vilarinho das Furnas
50. Barragem do Pocinho
51. Barragem de Miranda
52. Barragem de Bemposta
53. Barragem de Picote
54. Barragem da Aguieira
55. Barragem de Pedrógão
56. Barragem do Carrapatelo
57. Barragem de Crestuma-Lever
58. Barragem do Alto Lindoso
59. Barragem da Caniçada

### K0402_02 – Nombra gargantas, cañones o cuevas naturales que visitan turistas en España, Portugal, Andorra o Gibraltar
Granice: Solo cuentan gargantas, cañones y cuevas naturales abiertos a visitas turísticas. No cuentan túneles, minas ni construcciones artificiales.
Osnovni popis: Cueva de Altamira; Desfiladero de los Gaitanes; Cuevas del Drach; Cueva de Nerja; St Michael's Cave; Cañón de Añisclo; Garganta del Cares; Cueva de El Soplao; Hoces del Duratón; Cañón del río Lobos; Cueva de Valporquero; Jameos del Agua; Passadiços do Paiva; Cuevas de Artà; Grutas de Mira de Aire; Cueva de los Verdes; Garganta de los Infiernos; Desfiladero de La Hermida; Gorham's Cave Complex; Hoces del Cabriel
Novi:
1. Cuevas de Canelobre (Cueva de Canelobre)
2. Cueva de la Pileta
3. Cueva de Tito Bustillo
4. Cueva de El Pindal
5. Cueva de Covalanas
6. Cueva de El Castillo (Cuevas de El Castillo)
7. Cueva de Ekain
8. Cueva de Santimamiñe
9. Cuevas de Pozalagua
10. Cuevas de Zugarramurdi (Cueva de las Brujas)
11. Cuevas de Sorbas (Karst en Yesos de Sorbas)
12. Cuevas de Campanet
13. Cuevas dels Hams
14. Gruta de las Maravillas (Cueva de las Maravillas)
15. Cuevas del Águila (Cueva del Águila)
16. Cueva de los Casares
17. Cuevas de San José (Grutas de San José)
18. Cueva de Urdazubi (Cuevas de Urdax)
19. Cueva de Mendukilo
20. Cuevas de Ojo Guareña
21. Congost de Mont-rebei (Mont-rebei)
22. Foz de Lumbier
23. Foz de Arbayún
24. Desfiladero de Pancorbo
25. Desfiladero de la Yecla
26. Hoz de Beteta
27. Hoces del Río Riaza
28. Cañón de Almadenes
29. Barranc de l'Infern (Barranco del Infierno)
30. Barranco de Mascún (Cañón de Mascún)
31. Congost de Collegats
32. Hoz del Júcar
33. Garganta Verde
34. Cañón del Alto Tajo (Alto Tajo)
35. Gruta de Santo António
36. Grutas da Moeda
37. Grutas de Alvados
38. Algar do Carvão
39. Gruta das Torres
40. Gruta do Natal
41. Grutas de São Vicente

### K0403_02 – Nombra una península o un cabo de Iberia.
Granice: Cuentan penínsulas y cabos o promontorios con nombre propio en España, Portugal o Gibraltar; no cuentan islas, ciudades ni regiones.
Osnovni popis: Cabo de Finisterre; Cabo de Gata; Cabo de San Vicente; Cabo da Roca; Cabo Trafalgar; Cabo Ortegal; Cap de Creus; Cabo de Palos; Cabo Espichel; Cabo de la Nao; Cabo de Peñas; Cap de Formentor; Península de Setúbal; Península de Troia; Punta Europa
Novi:
1. Cabo Mayor
2. Cabo Machichaco
3. Cabo Higuer
4. Cabo Vilán
5. Cabo Touriñán
6. Cabo Silleiro
7. Estaca de Bares
8. Cabo Sacratif
9. Cabo de las Huertas
10. Cabo de Santa Pola
11. Cabo Roig
12. Cabo de San Antonio
13. Cabo Tiñoso
14. Cabo Cope
15. Cap de Salou
16. Cap de Sant Sebastià
17. Cap Roig
18. Cap de Barbaria
19. Cap de Cavalleria
20. Cap de Favàritx
21. Cap de ses Salines
22. Cap d'Artrutx
23. Cabo Carvoeiro (Cabo Carvoeiro (Peniche))
24. Cabo Mondego
25. Cabo Sardão
26. Cabo de Sines
27. Cabo Raso
28. Ponta de Sagres (Punta de Sagres)
29. Ponta da Piedade
30. Ponta de São Lourenço
31. Cabo Girão
32. Ponta do Pargo
33. Cabo de Santa María
34. Península de la Magdalena
35. Península del Morrazo
36. Península del Barbanza
37. Península de O Grove (Península del Grove)
38. Península de Jandía (Jandía)
39. Punta de Tarifa
40. Punta Carnero

### K0404_01 – Nombra un bosque, selva o zona forestal extensa con nombre propio de la región.
Granice: Bosques, selvas o zonas forestales con nombre propio; un árbol suelto o un parque no cuentan.
Osnovni popis: Selva de Irati; Los Alcornocales; Pinhal de Leiria; Mata Nacional do Buçaco; Bosque de Muniellos; Montes de Valsaín; Selva de Oza; Hayedo de Montejo; Hayedo de Tejera Negra; Monte del Pardo; Bosque de Oma
Novi:
1. Fragas do Eume
2. Fageda d'en Jordà
3. Hayedo de Otzarreta
4. Hayedo de Santa Inés
5. Pinares de Urbión
6. Pinar de Hoyocasero
7. Señorío de Bértiz
8. Bosque de Orgi
9. Laurisilva de Madeira (Floresta Laurissilva)
10. Mata da Albergaria
11. Mata da Margaraça
12. Bosque de Saja
13. Bosque de Poblet
14. Bosque de Los Tilos (Los Tilos)
15. Monteverde de Anaga
16. Pinar de Tamadaba
17. Pinar de Inagua
18. Fraga de Catasós
19. Pinar de Cuéllar
20. Bosque de Gorbea (Hayedo de Gorbea)

### K0404_02 – Nombra un valle con nombre propio de la región.
Granice: Valles de ríos o de montaña con nombre propio; regiones enteras y cordilleras no cuentan.
Osnovni popis: Valle del Duero; Valle del Ebro; Valle del Guadalquivir; Valle de Ordesa; Valle del Jerte; Valle de Arán; Valle del Baztán; Valle del Roncal; Valle de Lozoya; Valle del Tiétar; Valle del Côa; Valle del Mondego; Vall de Madriu-Perafita-Claror; Vall d'Incles
Novi:
1. Valle de Ambroz
2. Valle del Silencio
3. Valle de Mena
4. Valle de Carranza
5. Valle de Benasque
6. Valle de Tena
7. Valle de Hecho
8. Valle de Ansó
9. Valle de Canfranc
10. Valle de Pineta
11. Valle de Bujaruelo
12. Valle de Salazar
13. Valle de Aezkoa
14. Valle del Bidasoa
15. Valle de Liébana (Liébana)
16. Valle de Pas (Valles Pasiegos)
17. Valle del Nalón
18. Valle de Cabuérniga
19. Valle de Laciana
20. Valle de Ancares
21. Valle del Tormes
22. Valle de Ricote
23. Valle del Genal
24. Valle del Guadalhorce
25. Valle de Lecrín
26. Valle de los Pedroches
27. Valle de Alcudia
28. Vall de Boí (Valle de Boí)
29. Vall d'Àneu
30. Vall de Núria
31. Vall Fosca
32. Vall de Cardós
33. Vall Ferrera
34. Vall de Camprodon
35. Vall d'Albaida
36. Vall d'Uixó
37. Vall de Laguar
38. Vall de Gallinera
39. Vall d'Ordino
40. Vall de Sorteny
41. Vale do Tejo
42. Vale do Guadiana
43. Vale do Zêzere
44. Vale do Tâmega
45. Vale do Vouga
46. Vale do Tua
47. Vale do Paiva
48. Vale do Lima
49. Vale do Cávado
50. Vale do Minho

### K0405_01 – Nombra un animal salvaje en peligro de extinción o protegido en la región ibérica.
Granice: Solo animales salvajes que estén amenazados o protegidos por ley; no mascotas ni animales de granja, y no hace falta que vivan en un parque nacional.
Osnovni popis: Lince ibérico; Oso pardo; Lobo ibérico; Quebrantahuesos; Cigüeña negra; Águila imperial ibérica; Águila perdicera; Urogallo cantábrico; Desmán ibérico; Visón europeo; Avutarda; Tortuga boba; Nutria; Galápago europeo; Galápago leproso; Fartet; Mariposa isabelina
Novi:
1. Aguilucho cenizo
2. Buitre negro
3. Alimoche
4. Milano real
5. Cernícalo primilla
6. Sisón común (Sisón)
7. Ganga ortega
8. Foca monje (Foca monje del Mediterráneo)
9. Delfín mular
10. Marsopa común
11. Cachalote
12. Murciélago de herradura
13. Lagarto gigante de El Hierro
14. Lagarto gigante de La Gomera
15. Tortuga mora
16. Tortuga verde
17. Tortuga laúd
18. Sapillo pintojo
19. Gineta
20. Gato montés
21. Cabra montés
22. Rebeco cantábrico (Rebeco)
23. Pardela balear
24. Gaviota de Audouin
25. Avetoro
26. Malvasía cabeciblanca
27. Focha moruna
28. Cerceta pardilla
29. Águila real
30. Águila pescadora
31. Halcón peregrino
32. Búho real
33. Perdiz pardilla
34. Zarapito real
35. Cormorán moñudo
36. Pardela cenicienta
37. Cangrejo de río autóctono (Cangrejo de río)

### K0405_02 – Nombra un espacio natural protegido de la región ibérica que no sea un parque nacional.
Granice: Parques naturales, reservas naturales o reservas de la biosfera con nombre propio; no parques nacionales. Vale en cualquier país de la región.
Osnovni popis: Sierra de Grazalema; Serra da Estrela; Montseny; Cabo de Gata-Níjar; Urdaibai; Ria Formosa; Sintra-Cascais; Arrábida; Sierras de Cazorla, Segura y Las Villas; Somiedo; Redes; Gorbeia; Los Alcornocales; Sierra de Aracena y Picos de Aroche; Albufera; Douro Internacional; Upper Rock; Alt Pirineu; Tejo Internacional
Novi:
1. Delta del Ebro
2. Cadí-Moixeró
3. Els Ports
4. Garraf
5. Sant Llorenç del Munt i l'Obac (Sant Llorenç del Munt)
6. Cap de Creus
7. Aiguamolls de l'Empordà
8. Zona Volcánica de la Garrotxa (Garrotxa)
9. Collserola
10. Sierra Espuña
11. Calblanque
12. Salinas de Santa Pola
13. Serra Gelada
14. Peñagolosa
15. Desert de les Palmes
16. Sierra Calderona
17. Valderejo
18. Izki
19. Urkiola
20. Aizkorri-Aratz
21. Aralar
22. Señorío de Bertiz
23. Saja-Besaya
24. Oyambre
25. Fuentes Carrionas
26. Las Batuecas
27. Arribes del Duero
28. Fuentes del Narcea
29. Ponga
30. Os Ancares
31. Corrubedo
32. Fragas do Eume
33. Baixa Limia-Serra do Xurés
34. Sierra Norte de Sevilla
35. Sierra de Hornachuelos
36. Sierra Mágina
37. Sierra de Huétor
38. Sierra de Baza
39. Bahía de Cádiz
40. Sierra María-Los Vélez
41. Menorca (Reserva de la Biosfera de Menorca)
42. Alvão (Parque Natural do Alvão)
43. Montesinho (Parque Natural de Montesinho)
44. Serra da Malcata
45. Serras de Aire e Candeeiros
46. Ria de Aveiro
47. Vale do Guadiana
48. Costa Vicentina (Sudoeste Alentejano e Costa Vicentina)
49. Serra de São Mamede
50. Berlengas
51. Estuário do Tejo
52. Estuário do Sado
53. Sorteny (Vall de Sorteny)
54. Comapedrosa (Valls del Comapedrosa)
55. Cuenca Alta del Manzanares
56. Sierra de Gredos (Gredos)

### K0502_01 – Nombra una ciudad europea a la que mucha gente de España, Portugal, Andorra o Gibraltar viaja de escapada de fin de semana.
Granice: Solo ciudades (no países ni regiones); vale cualquier ciudad de Europa, también de la propia región.
Osnovni popis: París; Londres; Roma; Ámsterdam; Praga; Berlín; Viena; Budapest; Lisboa; Oporto; Barcelona; Madrid; Sevilla; Granada; Málaga; Valencia; Florencia; Venecia; Milán; Nápoles; Múnich; Bruselas; Brujas; Dublín; Edimburgo; Atenas; Cracovia; Zúrich; Niza; Salzburgo; Estocolmo; Copenhague
Novi:
1. Ginebra
2. Lyon
3. Marsella
4. Burdeos
5. Toulouse
6. Estrasburgo
7. Hamburgo
8. Fráncfort
9. Colonia
10. Varsovia
11. Bucarest
12. Sofía
13. Belgrado
14. Zagreb
15. Dubrovnik
16. Split
17. Liubliana
18. Bratislava
19. Tallin
20. Riga
21. Vilna
22. Helsinki
23. Oslo
24. Reikiavik
25. La Valeta
26. Palermo
27. Bolonia
28. Turín
29. Verona
30. Pisa
31. Génova
32. Coimbra
33. Faro
34. Córdoba
35. Bilbao
36. San Sebastián
37. Santiago de Compostela
38. Palma de Mallorca
39. Róterdam
40. Mánchester
41. Liverpool
42. Oxford
43. Cambridge
44. Bath
45. Belfast
46. Glasgow
47. Luxemburgo
48. Mónaco
49. Bergen
50. Zaragoza
51. Gibraltar
52. Andorra la Vella
53. Cádiz
54. Salamanca
55. Toledo
56. Segovia
57. Ávila
58. Cuenca
59. Ronda
60. Évora
61. Sintra
62. Braga
63. Guimarães
64. Funchal

### K0601_01 – Nombra una herramienta de mano para trabajar en el jardín o en el campo.
Granice: Solo herramientas manuales, sin motor ni eléctricas (no cortacésped, motosierra ni desbrozadora).
Osnovni popis: Azada; Pala; Rastrillo; Tijeras de podar; Regadera; Hoz; Horca; Pico; Guadaña; Serrucho de poda; Podón; Escardillo; Tijera de setos; Pulverizador de mano; Plantador; Legón
Novi:
1. Carretilla
2. Hacha
3. Machete
4. Zapapico
5. Cuchillo de injertar (Navaja de injertar)
6. Tijeras de cosechar
7. Cuchillo de podar
8. Desplantador (Paleta de jardinería)
9. Almocafre
10. Binadera
11. Pala de punta
12. Rastrillo de hojas
13. Escoba de jardín (Escoba de púas)
14. Podadera
15. Bieldo
16. Cuchara de jardinería
17. Azadilla
18. Cortabordes manual (Tijeras de bordes)
19. Tijera de césped
20. Tijeras de poda de altura (Podadora de altura)

### K0602_02 – Nombra una máquina o vehículo que se usa en una explotación agrícola.
Granice: Vehículos y máquinas de la finca o de la granja; no herramientas manuales (azada, pala, tijeras).
Osnovni popis: tractor; cosechadora; arado; remolque agrícola; sembradora; cultivador; segadora; empacadora; pulverizador; grada; cargadora; ordeñadora; abonadora; trilladora; aventadora
Novi:
1. fresadora (rotovátor)
2. motocultor
3. vendimiadora
4. recolectora de aceitunas
5. vibrador de troncos (vibrador de olivos)
6. picadora de forraje
7. ensiladora
8. mezcladora de pienso (remolque mezclador)
9. esparcidor de estiércol
10. cisterna de purín
11. rastrillo hilerador (hileradora)
12. segadora acondicionadora
13. subsolador
14. rodillo
15. sulfatadora
16. pivote de riego
17. cosechadora de algodón
18. arrancadora de patatas
19. plantadora
20. manipulador telescópico
21. tractor de cadenas
22. esquiladora
23. motoazada

### K0603_01 – Nombra un material con el que se cubre el tejado o la fachada exterior de un edificio.
Granice: Cuenta cualquier material usado como capa visible sobre un tejado o una fachada exterior. No cuenta el material interior de paredes, como pintura o papel pintado, ni los ladrillos o bloques de la estructura.
Osnovni popis: Teja; Pizarra; Fibrocemento; Zinc; Cobre; Chapa de acero galvanizado; Revoco; Azulejo; Lámina asfáltica; Policarbonato
Novi:
1. Chapa grecada
2. Panel sándwich
3. Teja de hormigón
4. Piedra natural
5. Cubierta vegetal (Tejado verde)
6. Paja (Colmo)
7. Madera
8. Teja asfáltica (Shingle)
9. Aluminio
10. Acero corten
11. Acero inoxidable
12. Vidrio
13. Mármol
14. Granito
15. Monocapa (Mortero monocapa)
16. SATE (Aislamiento térmico exterior)
17. Cerámica ventilada
18. Estuco
19. Cal
20. Panel composite
21. Hormigón visto
22. Plomo
23. Pintura de fachada
24. Placas de fibrocemento

### K0603_02 – Nombra un producto que se usa para pegar, rellenar huecos o sellar juntas en la construcción.
Granice: Cuenta cualquier pegamento, masilla, sellador o relleno usado en obra para unir piezas, tapar grietas u obturar juntas. No cuenta herramientas, clavos, tornillos ni pinturas.
Osnovni popis: Silicona; Pegamento; Cemento cola; Mortero; Espuma de poliuretano; Masilla; Cola de carpintero; Cola de contacto; Resina epoxi; Lechada de juntas; Cola de conejo; Sellador acrílico
Novi:
1. Yeso
2. Escayola
3. Cal
4. Pasta de agarre
5. Pegamento instantáneo (Loctite)
6. Sellador de poliuretano
7. Poliuretano
8. Pasta de juntas
9. Masilla de poliéster
10. Masilla de madera
11. Cinta de teflón
12. Estopa
13. Pasta sellante para tuberías
14. Betún
15. Imprimación asfáltica
16. Cemento
17. Lechada de cemento
18. Cola de PVC
19. Adhesivo de montaje (Pegamento de montaje)
20. Masilla de vidriero
21. Cola de PVA
22. Mortero de reparación
23. Resina de poliéster
24. Silicona neutra

### K0604_01 – Nombra una pieza de herraje de puerta o ventana.
Granice: Cuentan bisagras, cerraduras, manillas, pomos, pestillos, cerrojos y similares de puertas y ventanas; no cuentan el marco, el cristal ni la puerta o ventana en sí.
Osnovni popis: Bisagra; Cerradura; Manilla; Pomo; Cerrojo; Pestillo; Picaporte; Cierrapuertas; Bombín; Escudo; Resbalón; Falleba; Compás; Cremona; Bisagra continua
Novi:
1. Aldaba
2. Mirilla
3. Tope de puerta
4. Cadena de seguridad
5. Pivote
6. Cierre magnético
7. Barra antipánico
8. Cerradura de embutir
9. Cerradura de sobreponer
10. Cerradura multipunto
11. Cerrojo de seguridad
12. Cerradero (Placa de cierre)
13. Llave
14. Llavín
15. Aldabilla
16. Pasador de ventana
17. Cierre de ventana
18. Brazo extensible (Brazo de apertura)
19. Cierre oscilobatiente
20. Manecilla
21. Pestillo de ventana
22. Cerradura de seguridad
23. Cierre de seguridad

### K0605_01 – Nombra una obra de infraestructura vial o hidráulica, como un puente, un túnel, una presa o una carretera.
Granice: Solo grandes obras de ingeniería civil (puentes, túneles, presas, vías y sus elementos); no edificios, no vehículos y no máquinas de obra.
Osnovni popis: puente; túnel; presa; carretera; autopista; autovía; viaducto; acueducto; rotonda; paso elevado; paso subterráneo; paso a nivel; pasarela; dique; vía férrea; calzada; esclusa; azud
Novi:
1. canal
2. embalse
3. puerto
4. muelle
5. espigón
6. escollera
7. rompeolas
8. cuneta
9. circunvalación
10. ronda
11. rampa
12. aliviadero
13. alcantarillado
14. colector
15. tubería
16. conducción de agua
17. depósito de agua
18. acequia
19. alcantarilla
20. badén
21. trinchera
22. terraplén
23. desmonte
24. peaje
25. enlace
26. intersección
27. variante
28. vado
29. puente colgante
30. puente levadizo
31. puente atirantado
32. estación de bombeo
33. carril bici
34. muro de contención
35. paso de fauna

### K0605_02 – Nombra una parte estructural o un elemento constructivo de una casa, como el tejado, una pared o una viga.
Granice: Solo elementos fijos del edificio (estructura, cerramientos, cubierta, accesos); no muebles, no instalaciones (agua, luz, gas) y no habitaciones.
Osnovni popis: tejado; pared; viga; pilar; columna; cimientos; suelo; fachada; ventana; puerta; escalera; chimenea; balcón; teja; canalón; bóveda; azotea; sótano; tabique; peldaño; dintel; alféizar; forjado; bajante; umbral; cumbrera; jamba; alero; zócalo
Novi:
1. arco
2. buhardilla
3. terraza
4. porche
5. pórtico
6. persiana
7. contraventana (postigo)
8. vigueta
9. revoco
10. moldura
11. rodapié
12. tragaluz (claraboya)
13. vano
14. marco (marco de puerta)
15. portal (zaguán)
16. rellano
17. barandilla
18. pasamanos
19. muro de carga
20. medianera
21. cercha
22. cornisa
23. mirador
24. galería
25. techo
26. tejadillo
27. pilastra
28. contrafuerte
29. arquitrabe
30. solera
31. pilote
32. armadura

### K0606_01 – Nombra un tipo de lámpara o luminaria para una vivienda.
Granice: Lámparas y luminarias de techo, pared, suelo o mesa dentro de casa; no bombillas, no marcas, no interruptores ni enchufes.
Osnovni popis: Lámpara de techo; Lámpara de pie; Lámpara de sobremesa; Araña; Aplique; Lámpara colgante; Flexo; Foco empotrado; Tira LED; Lámpara de noche; Lámpara de lectura; Lámpara de lava; Foco de carril; Lámpara de pinza; Quinqué; Candil
Novi:
1. Foco orientable
2. Lámpara halógena
3. Lámpara de papel
4. Lámpara de mimbre
5. Lámpara industrial
6. Farol
7. Candelabro
8. Lámpara arco
9. Lámpara trípode
10. Lámpara de sal
11. Lámpara solar
12. Luz de emergencia
13. Lámpara de techo con ventilador
14. Tulipa
15. Lámpara infantil
16. Luz nocturna
17. Guirnalda de luces
18. Lámpara de neón
19. Lámpara de ambiente
20. Lámpara de cristal
21. Lámpara de latón
22. Lámpara de rieles
23. Lámpara de fibra óptica
24. Lámpara de infrarrojos
25. Lámpara de queroseno
26. Lámpara de gas
27. Lámpara de espejo

### K0606_02 – Nombra un revestimiento o acabado decorativo para paredes interiores.
Granice: Papeles, enlucidos, pinturas, revestimientos y decoraciones de pared, incluido el arte mural; no suelos, no techos y no marcas comerciales.
Osnovni popis: Papel pintado; Azulejo; Gotelé; Pintura plástica; Yeso; Pladur; Mosaico; Ladrillo visto; Mural; Grafiti; Enlucido; Estuco veneciano; Microcemento; Encalado; Gresite; Friso; Corcho; Piedra natural; Fresco; Tapiz; Pintura de pizarra; Pintura al silicato; Estarcido; Esgrafiado
Novi:
1. Vinilo (vinilo decorativo)
2. Pintura satinada
3. Pintura al temple (temple)
4. Pintura a la cal
5. Tirolesa
6. Alicatado
7. Azulejo sevillano
8. Azulejo portugués
9. Azulejo hidráulico
10. Friso de madera (lambrís)
11. Boiserie
12. Panel 3D
13. Panel acústico
14. Tela (revestimiento textil)
15. Fotomural
16. Trampantojo
17. Cemento pulido
18. Hormigón visto
19. Piedra
20. Pizarra
21. Mármol
22. Espejo
23. Azulejo de metro
24. Pintura magnética
25. Cañizo
26. Bambú
27. Yute
28. Madera reciclada
29. Jardín vertical
30. Terciopelo
31. Cuero
32. Cerámica
33. Papel de fibra de vidrio
34. Pintura efecto óxido
35. Pintura efecto cemento
36. Pintura al óleo

### K0701_01 – Nombra un oficio que viene a casa a reparar o instalar algo.
Granice: Solo oficios que acuden a la casa del cliente para reparar o instalar algo; no tiendas, talleres ni empresas sin visita a domicilio.
Osnovni popis: fontanero; electricista; cerrajero; carpintero; pintor; albañil; técnico de aire acondicionado; técnico de calefacción; técnico de electrodomésticos; cristalero; exterminador de plagas; antenista; tejador; instalador de persianas; deshollinador; afinador de pianos
Novi:
1. gasista (instalador de gas)
2. instalador de placas solares
3. instalador de fibra óptica (técnico de fibra)
4. técnico de internet
5. técnico de alarmas (instalador de alarmas)
6. técnico de ascensores
7. parquetista
8. solador
9. alicatador
10. yesero (escayolista)
11. montador de muebles (montador)
12. instalador de cocinas
13. instalador de ventanas
14. herrero
15. toldero
16. jardinero
17. desatascador
18. técnico de piscinas
19. instalador de mosquiteras
20. técnico de domótica
21. instalador de pladur
22. pulidor de suelos
23. técnico de aerotermia
24. instalador de suelo radiante
25. cortinero
26. técnico informático (informático)
27. técnico de televisión
28. instalador de cámaras de seguridad
29. técnico de contadores
30. técnico de impresoras
31. instalador de toldos
32. instalador de aislamientos
33. instalador de puertas
34. limpiador de chimeneas
35. instalador de chimeneas

### K0702_01 – Nombra una enfermedad o dolencia frecuente que casi todo el mundo conoce.
Granice: Enfermedades y dolencias habituales; no síndromes ni enfermedades raras de especialistas, y no síntomas sueltos como fiebre o tos.
Osnovni popis: gripe; resfriado; migraña; alergia; diabetes; hipertensión; varicela; sarampión; paperas; gastroenteritis; asma; bronquitis; neumonía; otitis; faringitis; conjuntivitis; sinusitis; lumbalgia; anemia; artrosis; osteoporosis; cistitis; herpes labial; tortícolis; acné; cálculos renales; hepatitis; dermatitis; orzuelo; pie de atleta
Novi:
1. rinitis (rinitis alérgica)
2. amigdalitis
3. laringitis
4. rubéola
5. tosferina
6. escarlatina
7. tuberculosis
8. cáncer
9. infarto
10. angina de pecho
11. ictus
12. trombosis
13. varices
14. hemorroides
15. úlcera
16. gastritis
17. colitis
18. estreñimiento
19. diarrea
20. reflujo
21. celiaquía
22. colesterol alto (hipercolesterolemia)
23. obesidad
24. gota
25. artritis
26. reuma (reumatismo)
27. ciática
28. hernia discal
29. escoliosis
30. tendinitis
31. esguince
32. juanetes
33. verrugas
34. sarna
35. piojos (pediculosis)
36. salmonelosis
37. intoxicación alimentaria
38. mononucleosis
39. covid (covid-19)
40. sida (VIH)
41. depresión
42. ansiedad
43. insomnio
44. alzhéimer
45. párkinson
46. epilepsia
47. vértigo
48. cataratas
49. glaucoma
50. miopía
51. astigmatismo
52. hipermetropía
53. presbicia
54. caries
55. gingivitis
56. aftas
57. eccema
58. psoriasis
59. urticaria
60. insolación
61. menopausia
62. endometriosis
63. hipotiroidismo
64. hipertiroidismo
65. anorexia
66. bulimia
67. herpes zóster (culebrilla)
68. hipotensión
69. taquicardia
70. arritmia
71. mononucleosis infecciosa
72. hongos en las uñas
73. fibromialgia
74. cálculos biliares

### K0702_02 – Nombra un tipo de médico según su especialidad, que casi todo el mundo conoce.
Granice: Médicos por área de especialización conocidos en toda la región; no enfermeros, técnicos ni otros profesionales sanitarios sin título de médico.
Osnovni popis: cardiólogo; dermatólogo; pediatra; ginecólogo; psiquiatra; oftalmólogo; otorrinolaringólogo; traumatólogo; neurólogo; urólogo; oncólogo; cirujano; médico de familia; endocrinólogo; reumatólogo; neumólogo; gastroenterólogo; geriatra; alergólogo; anestesista; radiólogo; nefrólogo; hematólogo; internista; podólogo; proctólogo
Novi:
1. dentista (odontólogo)
2. ortodoncista
3. cirujano plástico
4. nutricionista
5. neonatólogo
6. forense (médico forense)
7. neurocirujano
8. cirujano cardiovascular
9. cirujano general
10. cirujano maxilofacial
11. fisiatra (médico rehabilitador)
12. médico del deporte
13. urgenciólogo (médico de urgencias)
14. intensivista
15. inmunólogo
16. genetista
17. angiólogo (cirujano vascular)
18. andrólogo
19. sexólogo
20. obstetra (tocólogo)
21. médico estético
22. algólogo
23. epidemiólogo
24. médico del trabajo
25. hepatólogo
26. infectólogo
27. cirujano pediátrico
28. neumólogo infantil
29. médico nuclear
30. paliativista

### K0703_01 – Nombra un oficio tradicional que hoy casi ha desaparecido.
Granice: Debe ser una profesión que fue común en el pasado en España o Portugal y que hoy es rara o ya no existe. No valen oficios modernos ni los que siguen siendo habituales.
Osnovni popis: aguador; lavandera; farolero; sereno; afilador; pregonero; lechero; hielero; carbonero; telefonista; limpiabotas; cerillero; esquilador
Novi:
1. trapero
2. calderero
3. estañador (hojalatero)
4. herrador
5. arriero
6. carretero
7. cestero
8. espartero
9. segador
10. trillador
11. cordelero
12. sillero
13. batanero
14. cardador
15. curtidor
16. tintorero
17. tonelero
18. boticario
19. barbero
20. sangrador
21. partera (comadrona)
22. nodriza (ama de cría)
23. peón caminero
24. alguacil
25. ascensorista
26. telegrafista
27. linotipista
28. cajista (tipógrafo)
29. mecanógrafo
30. barquillero
31. castañero
32. organillero
33. molinero
34. cantero
35. cuchillero
36. alfarero
37. tejero
38. ladrillero
39. calero
40. leñador
41. resinero
42. corchero
43. sacamuelas
44. curandero
45. zurrador
46. guarnicionero
47. zapatero remendón (remendón)
48. mozo de cuerda
49. buhonero
50. guardabarrera
51. fogonero
52. farero
53. lañador
54. soplador de vidrio
55. boyero
56. vaquero
57. cabrero
58. mozo de equipajes
59. vendedor de periódicos (voceador)
60. aprendiz
61. quincallero
62. trillero
63. hornero
64. pellejero
65. sombrerero

### K0703_02 – Nombra un oficio artesanal que fabrica, teje o repara tejidos, ropa o alfombras.
Granice: Debe ser un oficio artesanal relacionado con hacer, reparar o decorar tela, prendas o alfombras. No valen oficios que trabajan con madera, metal o cuero.
Osnovni popis: sastre; costurera; tejedor; bordador; modista; tapicero; hilandero; encajero; sombrerero; zurcidora; calcetero; colchonero; alfombrero
Novi:
1. alfombrista
2. patronista
3. camisero
4. corsetero
5. guantero
6. gorrero
7. boinero
8. sedero
9. hilador
10. cardador de lana
11. lanero
12. tintorero
13. estampador
14. pasamanero
15. ganchillero
16. tejedor de punto
17. cortinero
18. arreglista
19. planchadora
20. mantero
21. lencero
22. cordonero
23. tejedor de alfombras
24. tejedor de lana
25. entretelador
26. sastre de señoras
27. bordador de oro
28. modista de alta costura
29. tintorero de telas

### K0705_01 – Nombra un documento de uso diario en empresas o entre particulares, como una factura o un contrato.
Granice: Documentos de uso diario en empresas o entre particulares. No valen documentos de identidad, libros ni cartas.
Osnovni popis: Factura; Contrato; Recibo; Presupuesto; Nómina; Pagaré; Albarán; Letra de cambio
Novi:
1. Pedido (orden de compra)
2. Oferta (propuesta comercial)
3. Acta (acta de reunión)
4. Certificado
5. Justificante (justificante de pago)
6. Ticket (tique)
7. Extracto bancario (extracto)
8. Resguardo
9. Escritura (escritura notarial)
10. Poder notarial
11. Testamento
12. Cheque (talón)
13. Giro
14. Formulario
15. Solicitud (instancia)
16. Currículum (CV)
17. Carta de despido
18. Finiquito
19. Póliza (póliza de seguro)
20. Parte de accidente (parte amistoso)
21. Factura proforma
22. Factura rectificativa
23. Nota de abono
24. Nota de gastos
25. Orden de trabajo
26. Carta de porte
27. Informe
28. Balance
29. Cuenta de resultados
30. Estatutos
31. Contrato de compraventa
32. Garantía
33. Memorando
34. Recibí
35. Vale
36. Declaración de la renta
37. Declaración de impuestos
38. Hoja de reclamaciones
39. Carta de pago
40. Boleto

### K0705_02 – Nombra una forma de pago o un servicio para mover dinero que se use en la región.
Granice: Medios de pago y servicios de dinero de uso común. No valen bancos concretos, monedas ni cajeros.
Osnovni popis: Tarjeta de crédito; Tarjeta de débito; Efectivo; Transferencia bancaria; Cheque; Bizum; PayPal; Apple Pay; MB Way; Google Pay; Domiciliación bancaria; Pago sin contacto; Revolut; Western Union; Paysafecard
Novi:
1. Tarjeta prepago (tarjeta recargable)
2. Tarjeta de regalo (cheque regalo)
3. Cheque de viaje (cheque de viajero)
4. Giro postal
5. Ingreso en cuenta
6. Ingreso en efectivo
7. Pago contra reembolso (contra reembolso)
8. Pago a plazos (pago aplazado)
9. Pago móvil (pago con móvil)
10. Pago con QR
11. Transferencia instantánea
12. Adeudo directo
13. Multibanco (referencia Multibanco)
14. Samsung Pay
15. Skrill
16. Wise
17. MoneyGram
18. Bitcoin
19. Criptomoneda
20. Klarna
21. Alipay
22. Payoneer
23. Tarjeta monedero
24. Pago con tarjeta
25. Pago en efectivo
26. Letra
27. Datáfono
28. Banca online (banca por internet)
29. Banca móvil
30. Pago por teléfono
31. Ingreso por ventanilla
32. Tarjeta de fidelización
33. Vale de compra
34. Pago fraccionado
35. Financiación
36. Pago por SMS
37. Ria
38. Tarjeta de crédito revolving

### K0706_01 – Nombra una pieza o un dispositivo de un ordenador o de un teléfono móvil.
Granice: Solo hardware (piezas físicas o aparatos del ordenador o del teléfono); no programas, no aplicaciones, no marcas comerciales.
Osnovni popis: Procesador; Placa base; Memoria RAM; Disco duro; Disco SSD; Tarjeta gráfica; Batería; Pantalla; Teclado; Ratón; Altavoz; Micrófono; Cámara; Ventilador; Fuente de alimentación; Puerto USB; Tarjeta SIM; Antena; Lector de huellas; Sensor de proximidad
Novi:
1. Tarjeta de red (adaptador de red)
2. Tarjeta wifi
3. Tarjeta de sonido (tarjeta de audio)
4. Lector de tarjetas
5. Unidad óptica (lector de CD)
6. Lector de DVD (grabadora de DVD)
7. Pantalla táctil
8. Webcam (cámara web)
9. Cámara trasera
10. Flash
11. Impresora
12. Escáner
13. Disipador
14. Refrigeración líquida
15. Caja del ordenador (torre)
16. Carcasa
17. Puerto HDMI
18. Puerto Ethernet
19. Puerto USB-C
20. Conector de auriculares (jack)
21. Botón de encendido
22. Botones de volumen
23. Giroscopio
24. Acelerómetro
25. Brújula
26. GPS
27. Chip NFC (NFC)
28. Bluetooth
29. Reconocimiento facial
30. Motor de vibración
31. Ranura microSD (tarjeta microSD)
32. Tarjeta SD
33. Memoria interna
34. Memoria USB (pendrive)
35. Disco duro externo
36. Cargador
37. Touchpad (trackpad)
38. Lápiz óptico
39. Módem
40. Router
41. Chipset
42. Puerto VGA
43. Puerto DisplayPort
44. Teclado numérico
45. Auriculares
46. Pila de la BIOS
47. Zócalo

### K0706_02 – Nombra un tipo de archivo informático, identificado por su extensión.
Granice: Archivos de datos (documento, imagen, audio, vídeo, comprimido, programa); no carpetas, no programas concretos, no nombres de sistemas operativos.
Osnovni popis: PDF; Word (DOCX); Excel (XLSX); PowerPoint (PPTX); JPG; PNG; GIF; MP3; MP4; WAV; ZIP; RAR; TXT; CSV; HTML; SVG; ISO; EXE; TTF; ICS
Novi:
1. BMP
2. TIFF
3. WEBP
4. HEIC
5. PSD
6. EPS
7. ODT
8. ODS
9. RTF
10. EPUB
11. MOBI
12. XML
13. JSON
14. CSS
15. JS
16. PHP
17. PY
18. JAR
19. BAT
20. MSI
21. APK
22. DMG
23. DLL
24. INI
25. LOG
26. SQL
27. 7Z
28. GZ
29. TAR
30. AVI
31. MKV
32. MOV
33. WMV
34. FLV
35. MPG
36. 3GP
37. WEBM
38. AAC
39. OGG
40. FLAC
41. WMA
42. M4A
43. MIDI
44. AIFF
45. VCF
46. DWG
47. STL
48. TORRENT
49. OTF
50. BIN

### K0801_02 – Nombra una marca de electrodomésticos que se vende en toda la región.
Granice: Solo nombres de marcas de electrodomésticos (fabricantes), no tiendas ni productos individuales. Debe venderse en varios países de la región.
Osnovni popis: Bosch; Siemens; Philips; Moulinex; Tefal; Rowenta; Taurus; Balay; Teka; Samsung; LG; Whirlpool; Electrolux; Zanussi; Beko; Candy; Hoover; Smeg; Kenwood; Braun; De'Longhi; Jata; Orbegozo; Cecotec
Novi:
1. Ufesa
2. Fagor
3. Edesa
4. Corberó
5. AEG
6. Miele
7. Liebherr
8. Indesit
9. Ariston
10. Hotpoint
11. Franke
12. Cata
13. Neff
14. Haier
15. Hisense
16. Panasonic
17. Daewoo
18. Sharp
19. Gorenje
20. Bauknecht
21. Grundig
22. Severin
23. Russell Hobbs
24. Krups
25. Nespresso
26. Saeco
27. Oster
28. Black+Decker
29. Dyson
30. Thermomix (Vorwerk)
31. Ninja
32. Ariete
33. Imetec
34. Solac
35. Grunkel
36. Flama
37. Palson
38. Bluesky
39. Kärcher
40. KitchenAid
41. Singer
42. Brother
43. Nilfisk
44. Bissell
45. Ecovacs
46. Roborock
47. iRobot (Roomba)
48. Xiaomi
49. Mepamsa
50. Aspes
51. Mellerware
