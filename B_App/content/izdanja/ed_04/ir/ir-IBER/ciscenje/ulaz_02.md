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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0802_01 – Nombra un alimento que se cocina en sartén.
Granice: Solo alimentos o ingredientes sueltos, no platos completos ni recetas; cuenta cada alimento una sola vez.
Osnovni popis: Huevo; Cebolla; Pollo; Carne de ternera; Filete; Pimiento; Chorizo; Salchicha; Hamburguesa; Gamba; Calamar; Champiñón; Patata; Berenjena; Calabacín; Bacalao; Morcilla; Panceta; Lomo de cerdo; Tomate; Hígado; Sepia
Novi:
1. Ajo
2. Bacon (beicon)
3. Jamón
4. Longaniza
5. Butifarra
6. Sobrasada
7. Chistorra
8. Chuleta de cerdo
9. Muslo de pollo
10. Pavo
11. Conejo
12. Cordero
13. Pato (magret de pato)
14. Foie
15. Atún
16. Salmón
17. Merluza
18. Lenguado
19. Dorada
20. Lubina
21. Sardina
22. Boquerón
23. Anchoa
24. Rape
25. Pescadilla
26. Langostino
27. Pulpo
28. Zamburiña
29. Almeja
30. Puerro
31. Espárrago
32. Judía verde
33. Calabaza
34. Zanahoria
35. Pimiento de Padrón
36. Gulas
37. Haba
38. Alcachofa
39. Tofu
40. Seitán
41. Queso
42. Halloumi
43. Pan
44. Plátano macho
45. Escalope
46. Entrecot
47. Solomillo
48. Chuletón
49. Callos
50. Pisto
51. Pimiento rojo
52. Cebolleta
53. Tortilla
54. Mollejas
55. Presa ibérica
56. Secreto ibérico
57. Panceta curada
58. Lomo adobado
59. Pincho moruno
60. Cachopo
61. Salchichón
62. Jamón de York
63. Queso de cabra
64. Huevo de codorniz
65. Boquerones
66. Alitas de pollo

### K0802_02 – Nombra un alimento que se cuece en agua hirviendo o a fuego lento.
Granice: Solo alimentos que se hierven o cuecen en agua o caldo, no platos completos como cocidos o sopas; cuenta cada alimento una sola vez.
Osnovni popis: Patata; Huevo; Arroz; Pasta; Garbanzo; Alubia; Lenteja; Pulpo; Bacalao; Coliflor; Brócoli; Zanahoria; Judía verde; Calabacín; Espárrago; Maíz; Gamba; Bogavante; Mejillón; Lengua; Castaña
Novi:
1. Boniato (batata)
2. Quinoa (quinua)
3. Cuscús
4. Mijo
5. Cebada
6. Guisante
7. Frijol
8. Soja
9. Remolacha
10. Nabo
11. Grelo
12. Repollo (col)
13. Berza
14. Lombarda
15. Col de Bruselas
16. Acelga
17. Espinaca
18. Cardo
19. Borraja
20. Alcachofa
21. Puerro
22. Calabaza
23. Yuca
24. Salchicha
25. Chorizo
26. Morcilla
27. Callos
28. Manitas de cerdo
29. Codillo
30. Jarrete
31. Gallina
32. Pollo
33. Pavo
34. Percebe
35. Nécora
36. Centollo
37. Buey de mar
38. Cigala
39. Langostino
40. Cangrejo
41. Almeja
42. Berberecho
43. Navaja
44. Ostra
45. Vieira
46. Calamar
47. Sepia
48. Choco
49. Rape
50. Congrio
51. Merluza
52. Salmón
53. Bacalao desalado
54. Trucha
55. Lacón
56. Chirivía
57. Polenta
58. Ñoqui (ñoquis)
59. Sémola
60. Habichuela
61. Habas
62. Huevo pasado por agua
63. Judía blanca
64. Fideos de arroz
65. Pasta integral
66. Arroz integral
67. Arroz basmati
68. Cochinillo
69. Pata de cerdo
70. Oreja de cerdo
71. Rabo de toro

### K0803_01 – Nombra un animal pequeño o un insecto que vive en un jardín o aparece en él en la península ibérica.
Granice: Cuentan insectos, arácnidos, moluscos, reptiles, anfibios y pequeños mamíferos que viven en jardines o los visitan; no cuentan mascotas, animales de granja ni plantas.
Osnovni popis: mariquita; abeja; mariposa; hormiga; caracol; lombriz; araña; lagartija; babosa; erizo; topo; rana; sapo; escarabajo; grillo; libélula; avispa; ratón; cigarra; abejorro; pulgón; cochinilla; luciérnaga; mantis religiosa; musaraña; salamanquesa; tijereta
Novi:
1. gorrión
2. mirlo
3. petirrojo
4. pinzón
5. jilguero
6. verderón
7. carbonero
8. herrerillo
9. paloma
10. tórtola
11. urraca
12. golondrina
13. vencejo
14. salamandra
15. tritón
16. sapo partero
17. culebra
18. mosca
19. mosquito
20. polilla
21. saltamontes
22. chinche
23. cucaracha
24. gusano
25. oruga
26. ciempiés
27. milpiés
28. pececillo de plata
29. tábano
30. avispón
31. abeja carpintera
32. escarabajo pelotero
33. ciervo volante
34. garrapata
35. pulga
36. garduña
37. lirón (lirón careto)
38. murciélago
39. mosca blanca
40. mosca de la fruta
41. termita
42. araña lobo
43. escorpión (alacrán)
44. rana verde (rana común)
45. sapillo pintojo
46. lagartija ibérica
47. lagarto ocelado
48. víbora
49. culebra de escalera
50. abejaruco
51. sírfido
52. procesionaria
53. avispa asiática
54. gaviota
55. mochuelo
56. búho
57. zángano
58. cochinilla de la humedad

### K0803_02 – Nombra una flor que se cultiva en jardines o macetas en la península ibérica.
Granice: Cuentan flores ornamentales que se cultivan en jardines o macetas; no cuentan árboles, arbustos, hortalizas, hierbas aromáticas ni césped.
Osnovni popis: rosa; margarita; clavel; tulipán; geranio; girasol; azucena; violeta; pensamiento; narciso; crisantemo; petunia; begonia; dalia; amapola; hortensia; lirio; caléndula; cala; jacinto; gladiolo; camelia; prímula; agapanto; áster; capuchina; dedalera
Novi:
1. lavanda (espliego)
2. jazmín
3. rosa trepadora
4. gardenia
5. peonía
6. azalea
7. rododendro
8. magnolia
9. hibisco
10. buganvilla
11. clavelina
12. orquídea
13. anémona
14. ranúnculo
15. fresia
16. aciano
17. gerbera
18. zinnia
19. tagete (clavel de moro)
20. cosmos
21. lobelia
22. impatiens (alegría)
23. verbena
24. gazania
25. lantana
26. salvia
27. campanilla
28. nomeolvides
29. lupino
30. altramuz
31. delfinio (espuela de caballero)
32. malvarrosa
33. nardo
34. crocus (azafrán)
35. muscari
36. poinsettia (flor de Pascua)
37. ciclamen
38. violeta africana
39. anturio
40. espatifilo
41. kalanchoe
42. pasiflora (pasionaria)
43. dondiego de noche
44. boca de dragón (antirrino)
45. alhelí
46. alstroemeria
47. ave del paraíso (estrelitzia)
48. nenúfar
49. loto
50. clivia
51. equinácea
52. rudbeckia
53. ababol
54. lisianthus
55. hemerocallis
56. cineraria
57. nasturcio
58. gaillardia
59. coreopsis

### K0804_01 – Nombra un mueble o una pieza de ropa de cama que se encuentre en un dormitorio
Granice: Solo muebles y ropa de cama del dormitorio; no cuarto de baño, salón ni cocina
Osnovni popis: Cama; Colchón; Almohada; Sábana; Manta; Edredón; Armario; Mesilla de noche; Cómoda; Tocador; Cabecero; Somier; Colcha; Funda de almohada; Cojín; Espejo; Baúl; Chifonier
Novi:
1. Sábana bajera (bajera)
2. Sábana encimera (encimera)
3. Protector de colchón (cubrecolchón)
4. Topper
5. Almohada cervical
6. Almohadón
7. Cobertor
8. Manta eléctrica
9. Plumón
10. Cama nido
11. Litera
12. Cama abatible
13. Cuna
14. Moisés
15. Canapé
16. Banqueta
17. Puf
18. Butaca
19. Sillón
20. Escritorio
21. Sinfonier
22. Cajonera
23. Armario empotrado
24. Vestidor
25. Zapatero
26. Perchero
27. Galán de noche (galán)
28. Espejo de pie
29. Despertador
30. Cortinas
31. Alfombra
32. Biombo
33. Sofá cama
34. Estantería
35. Librería
36. Mosquitero
37. Funda de colchón
38. Funda de edredón
39. Cesto de la ropa
40. Pijama
41. Sábana de franela
42. Manta polar
43. Cama de matrimonio
44. Cama individual
45. Cabecero tapizado
46. Dosel
47. Futón
48. Lámpara de mesilla

### K0805_01 – Nombra un objeto que se tire a la basura de casa o se recicle en los contenedores domésticos.
Granice: Solo objetos concretos que se desechan o reciclan en casa. No productos de limpieza ni herramientas, y no tipos de residuos generales como "plástico" o "papel".
Osnovni popis: Botella de plástico; Lata; Periódico; Caja de cartón; Botella de vidrio; Tarro de vidrio; Bolsa de plástico; Revista; Pañal usado; Envase de yogur; Brik de leche; Juguete de plástico roto; Cáscara de plátano; Ropa vieja; Tubo de cartón del papel higiénico; Cáscara de huevo
Novi:
1. Botella de vino
2. Botella de cerveza
3. Botella de agua
4. Frasco de mermelada
5. Bandeja de poliestireno
6. Bolsa de basura
7. Bolsa de papel
8. Caja de pizza
9. Caja de zapatos
10. Caja de cereales
11. Lata de conservas (lata de atún)
12. Lata de cerveza
13. Tapón de corcho
14. Tapón de plástico
15. Chapa
16. Cartón de huevos
17. Papel de aluminio
18. Papel film
19. Papel de cocina
20. Colilla
21. Chicle
22. Pila (pilas usadas)
23. Bombilla fundida
24. Tubo fluorescente
25. Medicamento caducado
26. Cartucho de tinta
27. Cable estropeado
28. Zapatos viejos
29. Calcetín roto
30. Camiseta vieja
31. Sartén vieja
32. Vaso roto
33. Plato roto
34. Taza rota
35. Espejo roto
36. Colchón viejo
37. Toalla vieja
38. Cepillo de dientes
39. Maquinilla desechable
40. Bastoncillo de algodón
41. Toallita húmeda
42. Resto de comida
43. Cáscara de naranja
44. Espina de pescado
45. Hueso de pollo
46. Posos de café
47. Bolsita de té
48. Aceite usado
49. Folleto publicitario
50. Sobre
51. Folio usado
52. Bolígrafo gastado
53. Rotulador seco
54. Spray vacío
55. Bote de champú
56. Tubo de pasta de dientes
57. Cápsula de café
58. Bolsa de patatas
59. Envoltorio de caramelo
60. Plástico de burbujas
61. Cartón de zumo
62. Cuaderno viejo
63. Libro viejo
64. Pañuelo de papel usado
65. Servilleta usada
66. Cinta adhesiva
67. Hojas secas

### K0806_02 – Nombra una forma o nombre de pasta que se venda en los supermercados de la región.
Granice: Solo formas o nombres de pasta seca o fresca; no salsas, no marcas, no pan ni arroz.
Osnovni popis: espaguetis; macarrones; fideos; lasaña; canelones; tallarines; penne; fusilli; pajarita; tortellini; ravioli; ñoquis; rigatoni; tagliatelle; conchiglie; cabello de ángel; linguini; orecchiette; estrellitas
Novi:
1. rotini
2. cavatappi
3. cavatelli
4. cannelloni
5. cappelletti
6. agnolotti
7. tortelloni
8. fettuccine
9. pappardelle
10. tagliolini
11. bucatini
12. vermicelli
13. fideos finos
14. fideuá
15. fideos de arroz
16. gemelli
17. ziti
18. ditalini
19. codos (coditos)
20. casarecce
21. paccheri
22. mafaldine
23. capellini
24. bavette
25. radiatori
26. campanelle
27. tubetti
28. spätzle
29. letras (pasta de letras)
30. pasta de sopa
31. pasta fresca
32. pasta integral
33. pasta al huevo
34. orzo (risoni)
35. fregola
36. trofie
37. pici

### K0901_02 – Nombra un plato hecho con pan como ingrediente principal en España o Portugal.
Granice: Solo comidas o preparaciones cocinadas o preparadas en las que el pan es la base principal (sopas, postres, desayunos, bocadillos, tostadas); no nombres de tipos de pan ni panes sin preparar.
Osnovni popis: Migas; Torrijas; Sopa de ajo; Pan con tomate; Rabanadas; Bocadillo; Tostada; Pudin de pan; Sopas de leche; Gazpacho manchego; Açorda; Sopa alentejana; Pan con chocolate; Francesinha; Bifana
Novi:
1. Tostada con aceite
2. Tostada con tomate
3. Tostada de aguacate
4. Tostada con mantequilla
5. Tostada con mermelada
6. Sopa de tomate
7. Salmorejo
8. Ajoblanco
9. Gazpacho
10. Porra antequerana
11. Gachas
12. Migas manchegas
13. Migas de pastor
14. Panzanella
15. Açorda de marisco
16. Açorda de gambas
17. Torrada
18. Sandes (sandes de panado)
19. Prego (prego no pão)
20. Tosta mista
21. Cachorro
22. Sándwich mixto
23. Sándwich vegetal
24. Bocadillo de tortilla
25. Bocadillo de jamón
26. Bocadillo de calamares
27. Bocadillo de chorizo
28. Bocadillo de lomo
29. Montadito
30. Pepito de ternera
31. Hot dog (perrito caliente)
32. Hamburguesa
33. Canapé
34. Empanada
35. Torrejas
36. Pan perdido
37. Mollete
38. Pitufo
39. Coca
40. Pan con aceite
41. Ajo arriero
42. Atascaburras
43. Croque monsieur
44. Brioche

### K0902_01 – Nombra un plato en el que el huevo sea el ingrediente principal.
Granice: Solo platos donde el huevo es lo principal; no platos con huevo como ingrediente secundario (pasta, bizcochos, mayonesa, rebozados).
Osnovni popis: Tortilla de patatas; Huevos rotos; Huevos fritos; Revuelto; Tortilla francesa; Flan; Tortilla de bacalao; Tortilla de camarones; Huevos a la flamenca; Ovos moles; Ovos a cavalo; Papos de anjo; Tigelada
Novi:
1. Tortilla de jamón
2. Tortilla de chorizo
3. Tortilla de champiñones
4. Tortilla de espinacas
5. Tortilla de calabacín
6. Tortilla de cebolla
7. Tortilla de atún
8. Tortilla paisana
9. Tortilla de verduras
10. Tortilla de queso
11. Tortilla de espárragos
12. Tortilla del Sacromonte
13. Tortilla de setas
14. Tortilla de berenjena
15. Tortilla rellena
16. Huevos al plato
17. Huevos al nido
18. Huevo duro (huevos cocidos)
19. Huevo poché (huevo escalfado)
20. Huevo pasado por agua
21. Huevos benedictinos
22. Huevos rellenos
23. Huevos con chorizo
24. Huevos con jamón
25. Huevos con patatas
26. Huevos con tomate
27. Huevos con bacon
28. Huevos rancheros
29. Huevos Florentina
30. Huevo cocotte
31. Omelette
32. Revuelto de gambas
33. Revuelto de gulas
34. Revuelto de setas
35. Revuelto de espárragos
36. Revuelto de ajetes
37. Revuelto de jamón
38. Revuelto de morcilla
39. Revuelto de bacalao
40. Revuelto de champiñones
41. Revuelto de boletus
42. Ovos mexidos
43. Huevo hilado (fios de ovos)
44. Pudim de ovos
45. Toucinho do céu
46. Tocino de cielo
47. Natillas
48. Crema catalana
49. Soufflé (suflé)
50. Quiche
51. Merengue
52. Leche frita
53. Huevos a la vizcaína

### K0902_02 – Nombra un corte de carne de ternera, cerdo o ave.
Granice: Solo nombres de cortes concretos de vacuno, cerdo o ave; no animales enteros, embutidos, fiambres ni platos.
Osnovni popis: Pechuga; Muslo; Alas; Contramuslo; Sobrecoxa; Coxa; Solomillo; Lomo; Chuleta; Costilla; Chuletón; Entrecot; Filete; Falda; Panceta; Morcillo; Aguja; Jarrete; Rabo; Tapa; Redondo; Presa; Paletilla; Codillo; Carrillera; Costillar; Entrecosto; Pernil; Alcatra; Babilla; Pluma; Secreto
Novi:
1. Rabadilla
2. Lomo bajo
3. Lomo alto
4. Cadera
5. Cuadril
6. Culata de contra
7. Contra
8. Cuello
9. Cabecero de lomo
10. Carré
11. Papada
12. Pierna
13. Pata
14. Manitas de cerdo
15. Oreja
16. Rabo de cerdo
17. Brazuelo
18. Espaldilla
19. Lagarto
20. Abanico ibérico
21. Cinta de lomo
22. Careta
23. Lengua
24. Mollejas
25. Hígado
26. Riñones
27. Callos
28. Corazón
29. Tuétano
30. Contratapa
31. Tapilla
32. Pecho de ternera
33. Pescuezo
34. Cogote
35. Chuletillas
36. Tira de asado
37. Vacío
38. Entraña
39. Matambre
40. Bondiola
41. Chuletas de aguja
42. Chuleta de sajonia
43. Alitas de pollo
44. Pechuga de pato
45. Magret de pato
46. Muslo de pato
47. Higadillos
48. Menudillos
49. Cuarto trasero
50. Cuarto delantero
51. Solomillo de pollo
52. Espinazo
53. Cuello de pollo
54. Bistec
55. Cola de buey
56. Rabillo
57. Tapa de cadera

### K0904_01 – Nombra una fruta tropical o exótica que se venda en España, Portugal, Andorra o Gibraltar.
Granice: Frutas de clima cálido o importadas que se venden en la región (p. ej. mango, piña). No cuentan manzana, pera, uva u otras frutas de clima templado.
Osnovni popis: Plátano; Mango; Piña; Aguacate; Papaya; Kiwi; Coco; Dátil; Maracuyá; Litchi; Chirimoya; Guayaba; Pitahaya; Higo chumbo; Caqui; Carambola
Novi:
1. Mangostán
2. Rambután
3. Tamarindo
4. Guanábana
5. Kumquat
6. Pomelo
7. Lima
8. Níspero
9. Granada
10. Feijoa
11. Yaca (jackfruit)
12. Durián
13. Açaí
14. Physalis (uchuva)
15. Plátano macho
16. Mango de Motril
17. Aguacate Hass
18. Kiwano
19. Kiwi dorado
20. Nashi
21. Goji
22. Noni
23. Pomelo rosa
24. Mandarina
25. Mamey
26. Lúcuma
27. Zapote
28. Cherimoya
29. Jaboticaba
30. Bergamota
31. Yuzu
32. Pummelo
33. Azufaifo
34. Melón
35. Sandía

### K0905_01 – Nombra un tipo de té o de infusión (de hierbas, flores o frutas) que se tome en España, Portugal, Andorra o Gibraltar.
Granice: Solo tipos de té e infusiones con su sabor o ingrediente principal; no marcas, no preparaciones (p. ej. con leche o hielo) y no café.
Osnovni popis: Manzanilla; Menta; Té verde; Té negro; Té de tilo; Té Earl Grey; Té de jazmín; Hibisco; Rooibos; Té blanco; Té chai; Té de jengibre; Poleo; Hierba luisa; Anís en infusión; Té de canela; Tomillo en infusión; Cola de caballo; Azahar
Novi:
1. Té oolong (oolong)
2. Matcha (té matcha)
3. Té Darjeeling (darjeeling)
4. Té Assam
5. Té de Ceilán (ceilán)
6. Té Lapsang Souchong
7. Sencha
8. Té gunpowder
9. Té de bergamota
10. Té de limón
11. Té de menta
12. Té moruno (té a la menta)
13. Té de frutas
14. Té de frutos rojos
15. Té de melocotón
16. Té de vainilla
17. Té de rosas
18. Té de cardamomo
19. Té de naranja
20. Té de rooibos
21. Té de hibisco
22. Té de lavanda
23. Té de romero
24. Salvia
25. Hinojo
26. Anís estrellado
27. Regaliz
28. Melisa (toronjil)
29. Valeriana
30. Pasiflora (pasionaria)
31. Boldo
32. Árnica
33. Diente de león
34. Ortiga
35. Cardo mariano
36. Alcachofera
37. Cúrcuma
38. Jengibre con limón
39. Infusión de frutas del bosque
40. Infusión relajante
41. Infusión digestiva
42. Infusión de eucalipto
43. Infusión de orégano
44. Infusión de romero
45. Infusión de lavanda
46. Infusión de saúco
47. Espino blanco
48. Hierba de San Juan
49. Ginseng
50. Yerba mate
51. Mate cocido
52. Rosa mosqueta
53. Escaramujo
54. Tisana
55. Achicoria
56. Manzanilla con anís
57. Chá de camomila
58. Chá de erva-cidreira
59. Chá de hortelã
60. Chá de funcho
61. Chá de erva-príncipe
62. Chá de lúcia-lima
63. Té de Gorreana
64. Té de las Azores
65. Té de mate

### K1001_01 – Nombra algo que la gente suele guardar en la guantera del coche.
Granice: Solo objetos físicos que se guardan habitualmente en la guantera; no detalles legales de documentos.
Osnovni popis: Mapa de carreteras; Gafas de sol; Pañuelos de papel; Chicles; Bolígrafo; Cargador de móvil; Encendedor; Linterna; Chaleco reflectante; Monedas; Toallitas húmedas; Gel hidroalcohólico; Mando de la puerta del garaje; Peluche
Novi:
1. Documentación del coche (papeles del coche)
2. Permiso de circulación (ficha técnica)
3. Póliza de seguro (seguro del coche)
4. Tarjeta de la ITV (ITV)
5. Manual del coche (libro de instrucciones)
6. Libro de mantenimiento
7. Tique de peaje
8. Tarjeta de aparcamiento
9. Tarjeta de peaje (Via-T)
10. Callejero (mapas)
11. Navegador GPS (GPS)
12. Soporte de móvil
13. Cable USB
14. Cable auxiliar
15. Auriculares
16. Pendrive
17. CD de música
18. CD
19. Caramelos
20. Mentas
21. Botella de agua
22. Servilletas
23. Bolsa de basura
24. Bolsa para el mareo
25. Paraguas pequeño
26. Guantes
27. Botiquín
28. Tiritas
29. Tijeras
30. Pilas
31. Fusibles
32. Navaja
33. Multiherramienta
34. Destornillador
35. Alicates
36. Llave de repuesto
37. Gafas graduadas
38. Estuche de gafas
39. Crema solar
40. Bálsamo labial
41. Bayeta
42. Gamuza
43. Trapo
44. Raspador de hielo
45. Cinta adhesiva
46. Bridas
47. Cinta americana
48. Adaptador de mechero
49. Parte amistoso
50. Mascarilla
51. Desinfectante
52. Pañuelos húmedos
53. Libreta (cuaderno)
54. Tarjeta de visita
55. Cerillas
56. Cenicero portátil
57. Linterna pequeña
58. Ambientador

### K1001_02 – Nombra un accesorio para el interior del coche que se venda en tiendas de recambios o grandes superficies de Iberia.
Granice: Solo artículos que se colocan o se añaden dentro del coche; no recambios del motor ni accesorios exteriores.
Osnovni popis: Alfombrillas; Ambientador; Funda de asiento; Cubrevolante; Soporte para móvil; Cargador USB; Parasol; Organizador de maletero; Cubremaletero; Cojín lumbar; Posavasos; Cámara de salpicadero; Espejo para bebé; Protector de asiento para perros; Cortinilla lateral
Novi:
1. Fundas de asientos
2. Cubrevolante de cuero
3. Reposacabezas
4. Almohada de viaje (cojín de viaje)
5. Cojín de reposacabezas
6. Soporte de tablet
7. Soporte de móvil magnético
8. Soporte para el salpicadero
9. Cargador inalámbrico
10. Adaptador de mechero
11. Cable USB para coche
12. Manos libres
13. Altavoz Bluetooth
14. Transmisor FM
15. Radio (autorradio)
16. Antena
17. Cenicero
18. Cubo de basura (papelera para coche)
19. Papelera de coche
20. Bolsa de basura para coche
21. Organizador de asiento
22. Organizador de respaldo
23. Red de maletero
24. Bandeja de maletero
25. Alfombrilla de maletero
26. Alfombrilla de goma
27. Cubierta de asiento para niños
28. Silla infantil
29. Elevador infantil
30. Espejo retrovisor adicional
31. Espejo interior panorámico
32. Cortinillas
33. Parasol para parabrisas
34. Pantalla parasol
35. Tapacubos
36. Pegatinas
37. Funda del volante
38. Cubrepalanca de cambios
39. Pomo de cambios
40. Pedales deportivos
41. Sensor de aparcamiento
42. Cámara de marcha atrás
43. Cámara de aparcamiento
44. Antirrobo para volante
45. Candado de volante
46. Botiquín
47. Linterna
48. Cubrevolante térmico
49. Calefactor de asiento
50. Masajeador de asiento
51. Aspirador de coche
52. Ambientador colgante
53. Ambientador de rejilla
54. Perchas
55. Gancho para bolsa
56. Colgador
57. Abrigo para silla
58. Mantas
59. Protector de cinturón
60. Cinturón de seguridad
61. Soporte para botella
62. Soporte para gafas
63. Posavasos de coche
64. Bandeja para niños
65. Bandeja de viaje
66. Mesa plegable
67. Hielera de coche
68. Nevera de coche
69. Nevera portátil

### K1002_01 – Nombra un modelo de coche pequeño de ciudad conocido en toda Iberia.
Granice: Solo nombres de modelos de coches compactos urbanos (marca y modelo); una respuesta por modelo; no vale solo la marca ni modelos grandes o SUV.
Osnovni popis: Fiat 500; Fiat Panda; Renault Twingo; Renault Clio; Seat Ibiza; Opel Corsa; Ford Fiesta; Volkswagen up!; Toyota Aygo; Toyota Yaris; Kia Picanto; Hyundai i10; Ford Ka; Dacia Sandero; Mini Cooper; Fiat Punto; Smart Fortwo; Seat Mii; Peugeot 108; Citroën C1; Nissan Micra; Suzuki Swift; Peugeot 206; Renault Zoe
Novi:
1. Seat Arosa
2. Seat Marbella
3. Seat 600
4. Seat Córdoba
5. Fiat Cinquecento
6. Fiat Seicento
7. Fiat Uno
8. Renault 4L
9. Renault 5
10. Renault Twizy
11. Citroën 2CV
12. Citroën AX
13. Citroën Saxo
14. Citroën C2
15. Citroën C3
16. Peugeot 106
17. Peugeot 205
18. Peugeot 107
19. Peugeot 208
20. Peugeot 207
21. Opel Agila
22. Opel Adam
23. Ford Fusion
24. Volkswagen Polo
25. Volkswagen Lupo
26. Toyota iQ
27. Daihatsu Cuore
28. Daihatsu Sirion
29. Honda Jazz
30. Hyundai Atos
31. Hyundai i20
32. Kia Rio
33. Smart Forfour
34. Mini One
35. Dacia Spring
36. Suzuki Alto
37. Suzuki Ignis
38. Suzuki Celerio
39. Mitsubishi Colt
40. Mitsubishi Space Star
41. Chevrolet Spark
42. Chevrolet Matiz
43. Daewoo Matiz
44. Lancia Ypsilon
45. Lancia Y10
46. Alfa Romeo MiTo
47. Citroën Dyane
48. Autobianchi A112

### K1002_02 – Nombra una marca de coches vendida en Iberia.
Granice: Fabricantes de coches (marcas), actuales o antiguas, que se vendieron o se venden en España, Portugal, Andorra o Gibraltar; no modelos sueltos.
Osnovni popis: SEAT; Renault; Peugeot; Citroën; Fiat; Opel; Ford; Volkswagen; Toyota; Mercedes-Benz; BMW; Audi; Škoda; Hyundai; Kia; Dacia; Nissan; Volvo; Tesla; Porsche; Alfa Romeo; Jaguar; Honda; Mazda; Mini; Jeep; Land Rover; Lexus; Suzuki; Mitsubishi; Chevrolet; DS Automobiles; MG; BYD; Subaru; Daewoo; Saab; Rover; Lancia; Ssangyong; Lada; Talbot
Novi:
1. Dodge
2. Chrysler
3. Pontiac
4. Cadillac
5. Buick
6. Lincoln
7. Hummer
8. Ferrari
9. Lamborghini
10. Maserati
11. Bentley
12. Rolls-Royce
13. Aston Martin
14. McLaren
15. Lotus
16. Morgan
17. TVR
18. Maybach
19. Smart
20. Daihatsu
21. Isuzu
22. Infiniti
23. Acura
24. Genesis
25. Datsun
26. Seat Cupra
27. Pegaso
28. Barreiros
29. Santana
30. Authi
31. Simca
32. Matra
33. Panhard
34. Talbot Simca
35. Austin
36. Morris
37. Triumph
38. MG Rover
39. Sunbeam
40. Wartburg
41. Trabant
42. Zastava
43. Yugo
44. Moskvitch
45. Volga
46. Tata
47. Mahindra
48. Great Wall
49. Chery
50. Geely
51. Polestar
52. Lynk & Co
53. Aiways
54. NIO
55. Leapmotor
56. Ora
57. Saab Scania
58. Opel Vauxhall
59. Citroën DS
60. Cherokee
61. Seat Fiat
62. Lada Niva
63. GMC
64. Ram
65. Lotus Cars
66. Pagani
67. Bugatti
68. Koenigsegg
69. Alpine
70. Abarth
71. Alpina
72. Brabus
73. Hispano-Suiza
74. Ebro
75. Ebro Motors
76. Aixam
77. Microcar
78. Ligier
79. Chatenet
80. Mercedes-AMG
81. Maxus

### K1003_01 – Nombra piezas del coche que se desgastan y hay que cambiar
Granice: Piezas mecánicas con vida útil limitada que se sustituyen de vez en cuando; no líquidos (aceite, refrigerante, líquido de frenos), no carrocería ni accesorios.
Osnovni popis: Neumáticos; Pastillas de freno; Discos de freno; Batería; Amortiguadores; Bujías; Correa de distribución; Escobillas del limpiaparabrisas; Filtro de aire; Filtro de aceite; Filtro de combustible; Filtro de habitáculo; Embrague; Bombillas; Rótulas; Correa de accesorios; Silentblocks; Pila de la llave del coche
Novi:
1. Cadena de distribución
2. Kit de distribución
3. Bomba de agua
4. Alternador
5. Motor de arranque
6. Bobinas de encendido
7. Bobina
8. Sonda lambda
9. Catalizador
10. Filtro de partículas
11. Silenciador
12. Escape
13. Tubo de escape
14. Termostato
15. Radiador
16. Manguitos
17. Mangueras
18. Líquido
19. Cable de bujía
20. Cables de bujía
21. Inyectores
22. Bomba de combustible
23. Bomba de gasolina
24. Volante bimasa
25. Kit de embrague
26. Cojinete
27. Rodamientos
28. Rodamiento de rueda
29. Cojinete de rueda
30. Semiejes
31. Fuelles de la transmisión
32. Brazo de suspensión
33. Bieletas
34. Barra estabilizadora
35. Muelles
36. Cuña
37. Cables de freno
38. Zapatas de freno
39. Tambores
40. Latiguillos
41. Pinzas de freno
42. Cilindro de freno
43. Correa poli-V
44. Correa trapezoidal
45. Tensor de correa
46. Polea
47. Limpiaparabrisas
48. Luces
49. Lámpara
50. Fusibles
51. Cojinetes
52. Cremallera de dirección
53. Cremallera
54. Bomba de dirección
55. Amortiguador de dirección
56. Soporte del motor
57. Soportes del motor
58. Neumático
59. Llantas
60. Válvulas
61. Junta de culata
62. Culata
63. Pistones
64. Segmentos
65. Turbo
66. Turbocompresor
67. Sensor de oxígeno
68. Cable del acelerador
69. Cable de embrague
70. Juntas
71. Retenes
72. Cubierta
73. Reten de cigüeñal

### K1004_01 – Nombra algo que solemos guardar en el maletero del coche para el uso diario (compra, ocio, deporte, niños, mascotas), no equipo de emergencia como triángulo, chaleco, gato o rueda de repuesto.
Granice: Cuentan objetos guardados de forma habitual en el maletero; no cuentan equipo de avería o emergencia, ni cosas que solo se llevan en el coche de forma excepcional.
Osnovni popis: Bolsas de la compra; Paraguas; Manta; Mochila; Cochecito de bebé; Nevera portátil; Sillas plegables; Balón; Cubo; Pala de playa; Tabla de surf; Patinete plegable; Transportín para perro; Botas de agua; Chanclas de playa; Ropa de repuesto; Neceser; Bolsa de deporte; Maleta
Novi:
1. Carrito de la compra
2. Bolsa de la playa
3. Toalla de playa
4. Hamaca
5. Mesa plegable
6. Cesta de picnic
7. Cesta
8. Caja de herramientas
9. Bicicleta
10. Bicicleta plegable
11. Monopatín
12. Casco
13. Raquetas
14. Pelota de playa
15. Bolsa de deportes
16. Botas de fútbol
17. Esterilla
18. Mochila de senderismo
19. Botas de montaña
20. Cuerda
21. Tienda de campaña
22. Saco de dormir
23. Mochila de bebé
24. Silla de paseo
25. Silla de coche
26. Trona
27. Cuna de viaje
28. Pañales
29. Bolsa de pañales
30. Pienso
31. Pienso para perros
32. Correa para perro
33. Cama para perro
34. Cuenco para perro
35. Jaula
36. Transportín
37. Rampa para perros
38. Bolsas para excrementos
39. Botella de agua
40. Termo
41. Garrafa de agua
42. Garrafa
43. Bolsa térmica
44. Bolsa de hielo
45. Hielo
46. Leña
47. Bolsa de leña
48. Carbón
49. Barbacoa portátil
50. Barbacoa
51. Paraguas grande
52. Impermeable
53. Chubasquero
54. Chaqueta
55. Abrigo
56. Gorra
57. Sombrero
58. Zapatillas
59. Zapatillas de deporte
60. Botas
61. Calzado de repuesto
62. Bolsa de ropa
63. Bolsas de basura
64. Caja de plástico
65. Caja
66. Caja de cartón
67. Cajas
68. Cesta de la ropa
69. Plantas
70. Maceta
71. Tierra
72. Material de pintura
73. Material de oficina
74. Maletín
75. Portátil
76. Bolsa de golf
77. Palos de golf
78. Tabla de paddle
79. Paddle surf
80. Kayak
81. Piragua
82. Esquís
83. Bastones de esquí
84. Botas de esquí
85. Cadenas de nieve
86. Cadenas
87. Raqueta de nieve
88. Trineo
89. Gafas de esquí
90. Bañador
91. Gafas de buceo
92. Aletas
93. Tubo de snorkel
94. Neopreno
95. Silla
96. Silla plegable
97. Cuerda de saltar
98. Cuerdas
99. Mantas de picnic
100. Esterilla de yoga
101. Mochila escolar
102. Material escolar
103. Libros

### K1005_01 – Nombra un aparato de casa que se carga o funciona con un cable USB
Granice: Aparatos domésticos que se cargan o alimentan por cable USB; no valen el cargador en sí ni aparatos sin USB
Osnovni popis: Teléfono móvil; Tablet; Auriculares inalámbricos; Reloj inteligente; Batería externa; Altavoz portátil; E-reader; Cámara de acción; Ratón inalámbrico; Afeitadora eléctrica; Cepillo de dientes eléctrico; Ventilador USB; Linterna; Lámpara de escritorio
Novi:
1. Auriculares
2. Auriculares con cable
3. Móvil
4. Pulsera de actividad
5. Pulsera de actividad física
6. Cámara
7. Cámara fotográfica
8. Cámara de fotos
9. Cámara de vídeo
10. Webcam
11. Libro electrónico
12. Consola portátil
13. Mando de consola
14. Mando de videojuegos
15. Teclado
16. Teclado inalámbrico
17. Ratón
18. Ratón con cable
19. Altavoz
20. Altavoz inteligente
21. Barra de sonido
22. Batería portátil
23. Cargador inalámbrico
24. Lámpara USB
25. Luz LED USB
26. Tira LED
27. Guirnalda de luces LED
28. Lámpara de noche
29. Ventilador de mesa
30. Ventilador portátil
31. Humidificador
32. Humidificador portátil
33. Difusor de aromas
34. Calentador de manos
35. Calentador de tazas
36. Calentador de café
37. Calientamanos
38. Manta eléctrica USB
39. Maquinilla de afeitar
40. Recortadora de barba
41. Depiladora
42. Irrigador dental
43. Secador de pelo portátil
44. Plancha de pelo
45. Cortapelos
46. Máquina de cortar el pelo
47. Linterna frontal
48. Frontal
49. Mini aspiradora
50. Aspiradora de mano
51. Aspiradora portátil
52. Robot
53. Reloj
54. Reloj digital
55. Despertador
56. Radio portátil
57. Radio
58. Walkman
59. Reproductor MP3
60. MP3
61. iPod
62. Impresora portátil
63. Router portátil
64. Módem 4G
65. Memoria externa
66. Disco duro externo
67. Pendrive
68. Lector de tarjetas
69. Hub USB
70. Concentrador USB
71. Alargador USB
72. Mando a distancia
73. Mando de TV
74. Chromecast
75. Amazon Fire Stick
76. Fire TV Stick
77. Android TV box
78. Pistola de masaje
79. Masajeador
80. Masajeador cervical
81. Estimulador
82. Tensiómetro
83. Tensiómetro de muñeca
84. Termómetro
85. Termómetro digital
86. Termómetro infrarrojo
87. Pulsioxímetro
88. Oxímetro
89. Báscula inteligente
90. Báscula
91. Medidor de glucosa
92. Mosquitero eléctrico
93. Antimosquitos
94. Espantamosquitos
95. Repelente de mosquitos
96. Trampa para mosquitos

### K1005_02 – Nombra un aparato de casa que se enchufa a la red eléctrica
Granice: Aparatos domésticos que se conectan a un enchufe de la red eléctrica; no valen aparatos solo con pilas o batería ni los de coche
Osnovni popis: Nevera; Lavadora; Lavavajillas; Horno; Microondas; Secadora; Secador de pelo; Plancha; Aspiradora; Televisor; Ordenador; Cafetera eléctrica; Hervidor de agua; Tostadora; Batidora; Aire acondicionado; Termo eléctrico; Radiador de aceite; Congelador
Novi:
1. Cocina eléctrica
2. Placa de inducción
3. Vitrocerámica
4. Placa vitrocerámica
5. Campana extractora
6. Campana
7. Freidora de aire
8. Freidora
9. Robot de cocina
10. Procesador de alimentos
11. Thermomix
12. Exprimidor
13. Licuadora
14. Batidora de vaso
15. Minipimer
16. Amasadora
17. Panificadora
18. Máquina de hacer pan
19. Yogurtera
20. Sandwichera
21. Grill
22. Plancha de cocina
23. Plancha de asar
24. Gofrera
25. Crepera
26. Olla a presión eléctrica
27. Olla programable
28. Olla de cocción lenta
29. Arrocera
30. Vaporera
31. Cafetera de cápsulas
32. Cafetera italiana eléctrica
33. Molinillo de café
34. Molinillo eléctrico
35. Calientabiberones
36. Esterilizador
37. Calentador eléctrico
38. Cabezal de ducha eléctrico
39. Estufa eléctrica
40. Estufa
41. Radiador eléctrico
42. Radiador
43. Convector
44. Calefactor
45. Calefactor eléctrico
46. Ventilador
47. Ventilador de pie
48. Ventilador de techo
49. Humidificador
50. Deshumidificador
51. Purificador de aire
52. Aire acondicionado portátil
53. Plancha de vapor
54. Centro de planchado
55. Tabla de planchar eléctrica
56. Vaporizador de ropa
57. Aspiradora robot
58. Robot aspirador
59. Aspiradora de trineo
60. Aspiradora sin bolsa
61. Fregona eléctrica
62. Limpiacristales eléctrico
63. Limpiador a vapor
64. Secamanos eléctrico
65. Afeitadora eléctrica
66. Máquina de afeitar
67. Cortapelos
68. Depiladora
69. Plancha de pelo
70. Rizador
71. Moldeador
72. Rizador de pelo
73. Cepillo secador
74. Calentador de toallas
75. Toallero eléctrico
76. Manta eléctrica
77. Calientacamas
78. Calienta camas
79. Colchón eléctrico
80. Lámpara
81. Lámpara de mesa
82. Lámpara de techo
83. Lámpara de pie
84. Equipo de música
85. Cadena de música
86. Radiocasete
87. Tocadiscos
88. Amplificador
89. Decodificador
90. Descodificador
91. Consola
92. Consola de sobremesa
93. Portátil
94. Router
95. Módem
96. Impresora
97. Fotocopiadora
98. Escáner
99. Fax
100. Teléfono fijo
101. Teléfono inalámbrico
102. Telefonillo
103. Videoportero
104. Alarma
105. Timbre
106. Cargador
107. Depuradora
108. Bomba de agua
109. Depuradora de piscina
110. Triturador de basura
111. Trituradora
112. Fuente
113. Máquina de coser
114. Máquina de coser eléctrica
115. Bordadora
116. Remalladora
117. Cinta de correr
118. Bicicleta estática
119. Elíptica
120. Máquina de remo

### K1006_01 – Nombra una marca de televisores, equipos de audio o electrónica de consumo para el hogar.
Granice: Solo nombres de fabricantes o marcas (no modelos ni tiendas); marcas que se venden en España, Portugal o Andorra; no marcas de electrodomésticos de cocina.
Osnovni popis: Samsung; LG; Sony; Philips; Panasonic; Bose; Sharp; Hisense; TCL; Toshiba; JBL; Yamaha; Sonos; Xiaomi; Pioneer; Denon; Grundig; Thomson; Bang & Olufsen; Harman Kardon; Marantz; Vestel; Onkyo; Technics
Novi:
1. Telefunken
2. Nokia
3. Loewe
4. Metz
5. Blaupunkt
6. Sanyo
7. Hitachi
8. JVC
9. Kenwood
10. Aiwa
11. Akai
12. Nordmende
13. Saba
14. Orion
15. Daewoo
16. Goldstar
17. Sinclair
18. Fagor
19. Inves
20. Ibérica
21. Beats
22. Sennheiser
23. Bowers & Wilkins
24. Klipsch
25. Polk
26. Teufel
27. Cambridge Audio
28. Rega
29. Dual
30. Apple
31. Amazon
32. Google
33. Huawei
34. Oppo
35. Realme
36. OnePlus
37. Roku
38. Vizio
39. Medion
40. Hyundai
41. Strong
42. Engel
43. Infiniton
44. Metronic
45. Energy Sistem
46. Woxter
47. Vieta
48. Nevir
49. Smart Tech
50. Kodak
51. Skyworth
52. Haier
53. Ultimate Ears
54. Anker
55. Soundcore
56. Marshall
57. Edifier
58. Creative
59. Logitech
60. Devialet
61. Libratone
62. Pure
63. Roberts
64. Lenco
65. Muse
66. Fonestar
67. Ibiza Sound

### K1006_02 – Nombra un aparato electrónico típico de un salón o sala de estar.
Granice: Aparatos electrónicos o eléctricos que suelen estar en un salón o sala de estar en España o Portugal; no muebles, no electrodomésticos de cocina ni de baño, no sistemas de calefacción.
Osnovni popis: Televisor; Consola de videojuegos; Altavoz inteligente; Barra de sonido; Router wifi; Decodificador; Reproductor Blu-ray; Equipo de música; Ordenador portátil; Tableta; Reproductor multimedia en streaming; Proyector; Tocadiscos; Robot aspirador; Lámpara inteligente; Enchufe inteligente
Novi:
1. Smart TV
2. Mando a distancia
3. Videoconsola portátil
4. Radio
5. Radiocasete
6. Amplificador
7. Altavoces
8. Altavoz Bluetooth
9. Home cinema
10. Cine en casa
11. Receptor
12. Receptor TDT
13. TDT
14. Antena
15. Android TV
16. Pantalla de proyección
17. Teléfono fijo
18. Teléfono
19. Ordenador de sobremesa
20. Ordenador
21. Impresora
22. Cámara de vigilancia
23. Termostato inteligente
24. Termostato
25. Ventilador
26. Ventilador de techo
27. Aire acondicionado
28. Purificador de aire
29. Humidificador
30. Deshumidificador
31. Radiador eléctrico
32. Estufa
33. Lámpara LED
34. Luces LED
35. Reloj
36. Máquina de karaoke
37. Karaoke
38. Piano eléctrico
39. Teclado musical
40. Guitarra eléctrica
41. Acuario con bomba
42. Pecera
43. Videoportero
44. Altavoz inteligente Alexa
45. Alexa
46. Google Home
47. HomePod
48. Cargador inalámbrico
49. Videocámara
50. Máquina de coser
51. Cinta de correr
52. Bicicleta estática
53. Cámara de fotos
54. Cuadro digital
55. Marco digital
56. Marco de fotos digital
57. Reloj despertador
58. Despertador
59. Mando de videojuegos
60. Mando de consola
61. Mando de la consola
62. Pantalla
63. Monitor

### K1101_02 – Nombra una marca de comprimidos, cremas o geles de farmacia que se vende en varios países de la región.
Granice: Marcas muy conocidas de comprimidos, cremas y geles que se venden en España, Portugal o Andorra; no principios activos genéricos, no jarabes y no marcas de un solo país.
Osnovni popis: Aspirina; Nurofen; Voltaren; Bepanthen; Betadine; Eucerin; Gaviscon; Canesten; Rennie; Lamisil
Novi:
1. Ibuprofeno Cinfa
2. Dolalgial
3. Frenadol
4. Couldina
5. Aspirina Complex
6. Gelocatil
7. Termalgin
8. Paracetamol Cinfa
9. Enantyum
10. Dolo-Neurobión
11. Neurobión
12. Almax
13. Omeprazol
14. Fortasec
15. Fenistil
16. Zovirax
17. Aerius
18. Zyrtec
19. Claritine
20. Clarityn
21. Fluimucil
22. Mucosan
23. Strepsils
24. Bisolvon
25. Vicks
26. Vick Vaporub
27. Voltadol
28. Fastum
29. Fastum Gel
30. Reflex
31. Radio Salil
32. Thrombocid
33. Hirudoid
34. Trombocid
35. Lasonil
36. Arnidol
37. Cumarina
38. Hemoal
39. Ictiol
40. Bepanthol
41. Dermatix
42. Cicatrán
43. Mercromina
44. Cristalmina
45. Aquilea
46. Cutan
47. Rhinomer
48. Sinus
49. Nolotil
50. Optrex
51. Dalsy
52. Tantum Verde
53. Bucometasana
54. Rinomar
55. Hibitane
56. Pharmaton
57. Supradyn
58. Centrum
59. Kukident
60. Corega
61. Arkopharma
62. Normogastryl
63. Eno
64. Alka-Seltzer
65. Buscapina
66. Ebastel
67. Bilastina
68. Nasonex
69. Primperan
70. Tobradex
71. Sensibit
72. Fisiogen
73. Kalobiogen
74. Hidrosaluretil
75. Movicol
76. Duphalac
77. Microlax
78. Dulcolax
79. Imodium
80. Ultra-Levura
81. Fisiocrem
82. Reumon
83. Reumon Gel
84. Voltarén Emulgel
85. Flogoprofen
86. Zeroderm

### K1104_01 – Nombra una actividad con la que la gente en España, Portugal o Andorra se relaja y reduce el estrés.
Granice: Actividad de calma o descanso practicada habitualmente; no cuentan medicamentos, alcohol ni drogas, ni deportes intensos.
Osnovni popis: Siesta; Masaje; Yoga; Leer un libro; Dar un paseo; Meditación; Baño termal; Sauna; Baño en el mar; Tomar el sol; Sobremesa; Tai chi; Tejer; Contemplar el atardecer; Tocar la guitarra
Novi:
1. Escuchar música
2. Escuchar la radio
3. Ver la televisión
4. Ver series
5. Ver películas
6. Ir al cine
7. Pintar
8. Dibujar
9. Colorear
10. Jardinería
11. Cuidar plantas
12. Cocinar
13. Hornear
14. Hacer manualidades
15. Bordar
16. Coser
17. Hacer puzles
18. Jugar a las cartas
19. Jugar a juegos de mesa
20. Jugar al ajedrez
21. Jugar al dominó
22. Hacer crucigramas
23. Pasear por la playa
24. Ir a la playa
25. Pasear por el campo
26. Senderismo
27. Pescar
28. Ir de pesca
29. Observar aves
30. Tomar un café
31. Tomar una infusión
32. Tomar un vino
33. Quedar con amigos
34. Charlar con amigos
35. Ir de tapas
36. Salir a tomar algo
37. Ir de terapia
38. Escribir un diario
39. Escribir
40. Respirar profundamente
41. Ejercicios de respiración
42. Pilates
43. Estiramientos
44. Relajación
45. Baño de espuma
46. Darse un baño
47. Baño caliente
48. Ducha caliente
49. Spa
50. Aromaterapia
51. Velas aromáticas
52. Dormir
53. Echarse una siesta
54. Tumbarse en el sofá
55. Tumbarse en la hamaca
56. Ir a la montaña
57. Contemplar el mar
58. Contemplar las estrellas
59. Mirar las nubes
60. Cuidar de la mascota
61. Pasear al perro
62. Acariciar al gato
63. Jugar con niños
64. Bailar
65. Cantar
66. Tocar el piano
67. Fotografía
68. Hacer fotografías
69. Leer el periódico
70. Leer revistas
71. Podcast
72. Escuchar podcasts
73. Escuchar el mar
74. Sentarse en una terraza
75. Tomar el aperitivo
76. Pasear por la ciudad
77. Ir de compras
78. Visitar museos
79. Reír
80. Reírse
81. Hablar por teléfono
82. Reflexología
83. Acupuntura
84. Reiki
85. Natación
86. Nadar
87. Pasear en bicicleta
88. Ir en bicicleta
89. Hacer bricolaje
90. Reparar cosas
91. Hacer jardinería
92. Cultivar un huerto
93. Cuidar el huerto
94. Regar las plantas
95. Ordenar
96. Pasear en barco
97. Navegar
98. Montar a caballo
99. Peregrinar
100. Hacer el Camino de Santiago
101. Cenar con la familia
102. Reunirse con la familia

### K1105_01 – Nombra un equipo de protección que se lleva puesto al practicar deporte para cuidar una parte del cuerpo.
Granice: Solo equipo que se pone encima o alrededor del cuerpo para protegerlo durante el deporte; no cuentan la ropa normal, las zapatillas ni los balones.
Osnovni popis: Casco; Rodilleras; Espinilleras; Protector bucal; Guantes de portero; Gafas de protección; Chaleco salvavidas; Muñequeras; Coderas; Hombreras; Tobilleras; Coquilla; Protector dorsal; Peto
Novi:
1. Casco de ciclismo
2. Casco de moto
3. Casco de esquí
4. Casco de escalada
5. Casco de equitación
6. Gafas de natación
7. Gafas de esquí
8. Gafas de buceo
9. Máscara de esgrima
10. Guantes de boxeo
11. Guantes de ciclismo
12. Guantes de esquí
13. Guantes de golf
14. Cinturón de halterofilia
15. Cinturón lumbar
16. Faja lumbar
17. Protector de tibias
18. Protector de cuello
19. Protector de cabeza
20. Protector facial
21. Casco de portero
22. Petos
23. Calentadores
24. Protector de codo
25. Protector de rodilla
26. Chaleco protector
27. Chaleco de protección
28. Chaleco antichoque
29. Protector de pecho
30. Protección bucal
31. Protector de dientes
32. Capucha
33. Cubrecabezas
34. Gorro de baño
35. Gorro de natación
36. Tapones para los oídos
37. Mascarilla de buceo
38. Gafas
39. Gafas de sol deportivas
40. Casco de patinaje
41. Casco de patinete
42. Casco de rugby
43. Casco de hockey
44. Casco de béisbol
45. Casco de kayak
46. Casco de hípica
47. Chaleco de equitación
48. Protector de espinillas
49. Espinilleras de fútbol
50. Guantes de bateo
51. Máscara de portero
52. Careta
53. Careta de esgrima
54. Peto de esgrima
55. Peto de karate
56. Protector de karate
57. Guantes de karate
58. Casco de boxeo
59. Protector bucal de boxeo
60. Vendaje
61. Vendas
62. Vendas de boxeo
63. Cinta
64. Cinta deportiva
65. Esparadrapo deportivo
66. Tape
67. Taping
68. Rodilleras de voleibol
69. Rodilleras de vóley
70. Neopreno
71. Traje de neopreno
72. Traje de buceo
73. Chaleco salvavidas inflable
74. Arnés
75. Arnés de escalada
76. Mosquetón
77. Línea de vida
78. Cuerda
79. Protector de pantorrilla
80. Medias de compresión
81. Calcetines de compresión
82. Calzado de seguridad
83. Zapatillas
84. Botas de montaña
85. Plantillas

### K1105_02 – Nombra un ejercicio de estiramiento o de fuerza con nombre propio que se hace en el gimnasio, en casa o en clase.
Granice: Solo ejercicios con nombre concreto de estiramiento, fuerza o gimnasia; no cuentan máquinas con marca propia, deportes ni tipos de entrenamiento en general.
Osnovni popis: Plancha; Sentadilla; Flexiones; Abdominales; Zancada; Burpee; Puente de glúteos; Saludo al sol; Jumping jack; Dominadas; Curl de bíceps; Peso muerto; Gato-vaca; Perro boca abajo; Escalador; Elevación de talones; Postura del niño; Superman
Novi:
1. Sentadilla búlgara
2. Sentadilla con salto
3. Sentadilla sumo
4. Press de banca
5. Press militar
6. Press de hombros
7. Remo con barra
8. Remo con mancuerna
9. Curl de martillo
10. Fondos
11. Fondos de tríceps
12. Extensión de tríceps
13. Patada de glúteo
14. Elevación lateral
15. Elevaciones laterales
16. Elevación de piernas
17. Elevaciones de piernas
18. Bicicleta abdominal
19. Crunch abdominal
20. Plancha lateral
21. Zancada lateral
22. Paso lateral
23. Estocadas
24. Salto de cuerda
25. Skipping
26. Rodillas altas
27. Talones al glúteo
28. Elevación de pelvis
29. Puente de glúteo
30. Hip thrust
31. Kettlebell swing
32. Dominadas con agarre
33. Chin-up
34. Fondos en paralelas
35. Paralelas
36. Pino
37. Vertical
38. Parada de manos
39. Rueda lateral
40. Voltereta
41. Volteretas
42. Puente gimnástico
43. Spagat
44. Espagat
45. Split
46. Mariposa
47. Postura de la mariposa
48. Postura de la cobra
49. Cobra
50. Postura del guerrero
51. Guerrero
52. Postura del árbol
53. Árbol
54. Postura del triángulo
55. Postura del camello
56. Postura del puente
57. Postura de la vaca
58. Postura del loto
59. Loto
60. Postura de la montaña
61. Postura de la silla
62. Postura de la paloma
63. Postura del cuervo
64. Postura del águila
65. Postura del perro
66. Torsión espinal
67. Torsión de columna
68. Estiramiento de cuádriceps
69. Estiramiento de isquiotibiales
70. Estiramiento de gemelos
71. Estiramiento de espalda
72. Estiramiento de tríceps
73. Estiramiento de hombros
74. Estiramiento de cuello
75. Estiramiento de pectoral
76. Estiramiento de cadera
77. Estiramiento del psoas
78. Estiramiento de aductores
79. Estiramiento de mariposa
80. Hiperextensiones
81. Hiperextensión
82. Lumbares
83. Pájaro-perro
84. Bird dog
85. Dead bug
86. Glute bridge
87. Wall sit
88. Sentadilla en pared
89. Silla
90. Silla isométrica
91. V-up
92. Russian twist
93. Giro ruso
94. Gemelos
95. Zancada caminando
96. Peso muerto con piernas rígidas
97. Clean
98. Arranque
99. Dos tiempos
100. Envión
101. Press Arnold
102. Pullover
103. Aperturas
104. Aperturas con mancuernas
105. Cruces de poleas
106. Jalón al pecho
107. Jalón
108. Remo en polea
109. Face pull
110. Encogimientos de hombros
111. Encogimientos
112. Flexiones diamante
113. Flexiones con palmada
114. Flexiones inclinadas
115. Flexiones declinadas
116. Flexiones de pica
117. Flexiones arquero
118. Flexiones en pared
