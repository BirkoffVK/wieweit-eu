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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\ciscenje\izlaz_03.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1106_01 – Nombra un producto de maquillaje o cosmética que se aplique en la cara.
Granice: Solo productos para el rostro (piel, ojos, cejas, labios); no cuerpo, cabello, uñas ni perfumes.
Osnovni popis: base de maquillaje; corrector; polvos compactos; colorete; sombra de ojos; máscara de pestañas; lápiz de ojos; labial; brillo de labios; bálsamo labial; iluminador; primer; fijador de maquillaje; crema hidratante facial; crema de noche; sérum facial; tónico facial; limpiador facial; agua micelar; desmaquillante; mascarilla facial; crema de contorno de ojos; protector solar facial; base en cojín
Novi:
1. base de maquillaje líquida
2. base en polvo
3. base mineral
4. BB cream
5. CC cream
6. crema con color
7. polvos sueltos (polvos translúcidos)
8. polvos bronceadores (bronceador)
9. terracota
10. contouring
11. paleta de contorno
12. colorete en crema
13. colorete en polvo
14. iluminador líquido
15. sombra de ojos en crema
16. paleta de sombras
17. prebase de sombras
18. delineador líquido
19. lápiz de cejas
20. sombra de cejas
21. gel de cejas
22. pomada de cejas
23. fijador de cejas
24. rímel waterproof
25. pestañas postizas
26. pegamento de pestañas
27. rizador de pestañas
28. serum de pestañas
29. perfilador de labios (lápiz de labios)
30. tinte de labios
31. labial líquido
32. labial mate
33. bálsamo con color
34. lip tint
35. crema antiarrugas
36. crema antiedad
37. contorno de labios
38. exfoliante facial
39. exfoliante
40. mascarilla de arcilla
41. mascarilla hidratante
42. sérum de vitamina C
43. ácido hialurónico
44. retinol
45. niacinamida
46. leche limpiadora
47. espuma limpiadora
48. aceite limpiador
49. bálsamo limpiador
50. toallitas desmaquillantes
51. toallitas faciales
52. discos de algodón
53. agua termal
54. bruma facial
55. fijador
56. corrector verde
57. corrector de color
58. maquillaje en barra
59. base en barra
60. polvos de arroz
61. polvos compactos de arroz
62. polvos de sol
63. papel matificante
64. parches de ojos
65. parches para el contorno de ojos
66. cinta de ojos
67. loción facial
68. crema para el día
69. crema nutritiva
70. crema reparadora
71. crema antimanchas
72. crema anti-acné
73. barritas para granos
74. gel para granos
75. tratamiento anti-acné
76. tiras de limpieza
77. tiras para puntos negros
78. mascarilla de puntos negros
79. vaporizador facial
80. rodillo de jade
81. gua sha
82. rodillo facial
83. crema blanqueadora
84. autobronceador facial
85. autobronceador
86. lápiz de ojos blanco
87. kohl
88. khol
89. sombra de ojos en polvo
90. sombra líquida
91. glitter facial
92. purpurina
93. pegatinas de cara
94. tatuaje temporal
95. maquillaje de fantasía
96. pintura de cara
97. pintacaras
98. aceite facial
99. aceite de rosa mosqueta
100. vaselina
101. crema de manteca de karité
102. gel de aloe vera
103. aloe vera

### K1201_01 – Nombra un tipo de abrigo o chaqueta para protegerse del frío.
Granice: Solo prendas de abrigo o chaquetas (exteriores). No cuentan tejidos, calzado, gorros, guantes ni otras prendas.
Osnovni popis: abrigo; chaqueta; chaquetón; cazadora; anorak; parka; plumífero; gabardina; trinchera; impermeable; chubasquero; cortavientos; forro polar; bomber; sobretodo; capote; duffel coat; pelliza; montgomery
Novi:
1. abrigo de piel (abrigo de pieles)
2. abrigo de lana
3. cazadora de cuero (chupa; chupa de cuero; cazadora de piel)
4. cazadora vaquera (chaqueta vaquera; chaqueta tejana)
5. chaqueta acolchada
6. chaleco acolchado (chaleco de plumas)
7. capa (capa española)
8. poncho
9. casaca
10. cazadora de aviador
11. canadiense
12. softshell
13. gabán
14. tabardo
15. zamarra
16. chaqueta de esquí
17. loden
18. cabán (chaquetón marinero)

### K1202_01 – Nombra una prenda de baño o una cosa que se lleva a la playa o a la piscina
Granice: Solo objetos que se ponen o se llevan a la playa o a la piscina (no comida, no bebida, no juguetes de bebé)
Osnovni popis: Bañador; Bikini; Toalla; Sombrilla; Chanclas; Gafas de sol; Protector solar; Gorra; Sandalias; Gorro de baño; Gafas de natación; Pelota de playa; Cubo y pala; Tabla de surf; Flotador; Colchoneta; Pareo; Hamaca; Aletas
Novi:
1. gafas de bucear (máscara de buceo)
2. tubo de buceo (snorkel)
3. neopreno (traje de neopreno)
4. manguitos (brazaletes)
5. slip (bañador slip)
6. bañador bóxer
7. tankini
8. bolsa de playa (capazo)
9. nevera portátil
10. sombrero de paja (pamela)
11. tumbona
12. silla de playa
13. esterilla
14. albornoz
15. aftersun
16. escarpines (zapatillas de agua)
17. paletas de playa (palas de playa)
18. frisbee
19. tapones para los oídos
20. pinza para la nariz
21. tabla de paddle surf
22. bodyboard
23. churro de piscina (churro)
24. chaleco salvavidas
25. toalla de microfibra
26. camiseta de lycra

### K1202_02 – Nombra una prenda de vestir para la parte de arriba del cuerpo
Granice: Solo prendas para el torso y los brazos (sin chaquetas ni abrigos, sin vestidos y sin pantalones)
Osnovni popis: Camiseta; Camisa; Polo; Blusa; Sudadera; Top; Jersey; Camiseta de tirantes; Cárdigan; Chaleco; Camiseta térmica; Guayabera; Rebeca
Novi:
1. body
2. camiseta de manga larga
3. tank top
4. jersey de cuello alto (cuello cisne)
5. polar (forro polar)
6. camisa vaquera (camisa tejana)
7. camisa de lino
8. bustier
9. camiseta de fútbol
10. túnica
11. bolero
12. niki
13. jersey de lana
14. camiseta de rayas
15. maillot (camiseta de ciclismo)
16. camiseta de baloncesto
17. camiseta de tirantes finos

### K1203_01 – Nombra una marca de calzado conocida en España, Portugal, Andorra o Gibraltar.
Granice: Marcas o fabricantes de zapatos y botas, con venta o presencia en la región. No cuentan tiendas de ropa generalistas ni cadenas de moda que vendan zapatos solo como parte de su surtido, ni tipos de calzado.
Osnovni popis: Nike; Adidas; Puma; Converse; Vans; Skechers; New Balance; Reebok; Asics; Fila; Lotto; Timberland; Dr. Martens; Clarks; Geox; Ecco; Camper; Pikolinos; Panama Jack; Callaghan; Martinelli; Hispanitas; Fluchos; Chiruca; Kelme
Novi:
1. Gioseppo
2. Munich
3. Victoria
4. Pablosky
5. Paredes
6. Mustang
7. Rieker
8. Merrell
9. Salomon
10. Hoka
11. Brooks
12. Saucony
13. Mizuno
14. Joma
15. Kappa
16. Diadora
17. Umbro
18. Hi-Tec
19. Hunter
20. Crocs
21. Birkenstock
22. UGG
23. Havaianas
24. Ipanema
25. Melissa
26. Fly London
27. Gabor
28. Hush Puppies
29. Dockers
30. Xti
31. Castañer
32. Superga
33. Sorel
34. Lacoste
35. Under Armour
36. Jordan
37. Kickers
38. Sperry
39. Lloyd
40. Vibram
41. Altra

### K1204_01 – Nombra una marca de ropa o calzado de moda de España o Portugal.
Granice: Marcas o diseñadores de moda (ropa, calzado o accesorios) de España o Portugal; no tiendas sin marca propia ni marcas de otros países.
Osnovni popis: Zara; Mango; Bershka; Pull&Bear; Massimo Dutti; Stradivarius; Oysho; Desigual; Springfield; Lefties; Adolfo Domínguez; Loewe; Custo Barcelona; Scalpers; Tous; Salsa; Women'secret; Mayoral; Lois; Cortefiel; Ana Salazar; Dielmar; Hoss Intropia; Purificación García
Novi:
1. Sfera
2. Parfois
3. Sacoor Brothers
4. Bimba y Lola
5. Uterqüe
6. Pedro del Hierro
7. Roberto Verino
8. Carolina Herrera
9. Paco Rabanne
10. Balenciaga
11. Manolo Blahnik
12. Camper
13. Pronovias
14. Rosa Clará
15. Jesús del Pozo
16. Agatha Ruiz de la Prada
17. Victorio & Lucchino
18. TCN
19. El Ganso
20. Pompeii
21. Hawkers
22. Bóboli
23. Ecoalf
24. Skunkfunk
25. Brownie
26. Lola Casademunt
27. Ailanto
28. Devota & Lomba
29. Maya Hansen
30. Juana Martín
31. Francis Montesinos
32. Elio Berhanyer
33. Pertegaz
34. Lorenzo Caprile
35. Silbon
36. Gocco
37. Tiffosi
38. Zippy
39. Sita Murt
40. Blanco
41. Don Algodón
42. Fátima Lopes
43. Miguel Vieira
44. Luís Buchinho
45. Alexandra Moura
46. Josefinas
47. Katty Xiomara
48. Storytailors
49. Munich
50. Victoria
51. Gioseppo
52. Mustang

### K1204_02 – Nombra un estampado o dibujo típico de telas y prendas.
Granice: Dibujos o patrones de tela (rayas, cuadros, lunares, flores, animales, camuflaje); no colores lisos, no tipos de tejido (algodón, lana) y no nombres de prendas.
Osnovni popis: Rayas; Cuadros; Lunares; Flores; Leopardo; Cebra; Escocés; Príncipe de Gales; Pata de gallo; Cachemir; Vichy; Camuflaje; Espiga; Zigzag; Pepita; Corazones
Novi:
1. Rombos
2. Argyle
3. Estrellas
4. Tie-dye
5. Batik
6. Geométrico
7. Abstracto
8. Serpiente
9. Tigre
10. Jirafa
11. Vaca
12. Dálmata
13. Rayas marineras
14. Ikat
15. Étnico
16. Tropical
17. Hawaiano
18. Hojas
19. Palmeras
20. Jacquard
21. Damasco
22. Toile de Jouy
23. Liberty
24. Arabescos
25. Ondas
26. Anclas
27. Calaveras
28. Cuadrícula
29. Madras
30. Estampado militar
31. Mariposas
32. Plumas

### K1205_01 – Nombra una maleta, bolsa o mochila que se use para viajar.
Granice: Equipaje y bolsas de viaje (maletas, mochilas, neceseres, bolsas de deporte para viajar). No cuentan bolsos de mano, carteras ni bolsos de hombro para la ciudad.
Osnovni popis: maleta; mochila; trolley; bolsa de viaje; neceser; maleta de cabina; bolsa de deporte; petate; funda para trajes; baúl; macuto
Novi:
1. mochila de senderismo (mochila de trekking)
2. mochila de montaña
3. riñonera
4. maleta rígida
5. maleta blanda
6. maletín
7. bolsa de lona
8. bolsa de fin de semana (weekender)
9. bolsa de playa
10. mochila escolar
11. mochila de portátil
12. mochila de viaje
13. maleta grande
14. organizador de maleta
15. bolsa estanca
16. mochila antirrobo
17. saco de dormir
18. bolsa de cosméticos
19. bolsa para zapatos
20. mochila de ciclismo

### K1302_01 – Nombra un ser mágico o una criatura de los cuentos y leyendas tradicionales contados en España, Portugal, Andorra o Gibraltar.
Granice: Valen brujas, hadas, duendes, gigantes, ogros, sirenas, dragones, hombres lobo y seres parecidos de la tradición oral o de leyendas. No valen personajes concretos con nombre propio de un cuento o libro (como Caperucita o Blancanieves) ni criaturas inventadas para películas o series.
Osnovni popis: Bruja; Hada; Duende; Gigante; Ogro; Sirena; Dragón; Hombre lobo; Trasgo; Coco; Bicho-papão; Meiga; Mora encantada; Xana; Lamia; Anjana; Basajaun; Mairu; Jentil
Novi:
1. Nuberu
2. Busgosu
3. Güestia
4. Santa Compaña
5. Estantigua
6. Cuélebre
7. Sacamantecas
8. Tarasca
9. Mouro
10. Moura
11. Olharapo
12. Homem do Saco
13. Cuca
14. Basa Andere
15. Tartalo
16. Gaueko
17. Mari
18. Sorgina
19. Galtzagorri
20. Iratxo
21. Herensuge
22. Akerbeltz
23. Sugaar
24. Follet
25. Bruixa
26. Unicornio
27. Centauro
28. Minotauro
29. Cíclope
30. Troll
31. Elfo
32. Gnomo
33. Enano
34. Basilisco
35. Grifo
36. Fantasma
37. Vampiro
38. Zombi
39. Gorgona
40. Harpía
41. Medusa
42. Fénix
43. Hidra
44. Ojáncano
45. Ojáncana
46. Tentirujo
47. Banshee

### K1304_01 – Nombra una saga de películas con al menos tres películas (por ejemplo, de la misma historia o personajes), conocida en España o Portugal.
Granice: No cuentan películas sueltas, series de televisión, ni sagas de libros con una sola adaptación.
Osnovni popis: Star Wars; Harry Potter; El señor de los anillos; Indiana Jones; Jurassic Park; James Bond; Toy Story; Spider-Man; Regreso al futuro; Piratas del Caribe; Misión: Imposible; Rápido y furioso; Shrek; Los Vengadores; Batman; Matrix; Alien; Terminator; Rocky; Jungla de cristal; Solo en casa; El padrino; Los juegos del hambre; Transformers; Torrente; Crepúsculo; Mad Max; Madagascar; La era del hielo; Mi villano favorito; Men in Black; Ocean's; Kung Fu Panda; Cars; REC
Novi:
1. Bourne
2. Karate Kid
3. Superman
4. Resident Evil
5. Saw
6. Scream
7. Pesadilla en Elm Street
8. Viernes 13
9. Halloween
10. Cómo entrenar a tu dragón
11. Hotel Transilvania
12. Minions
13. Iron Man
14. Capitán América
15. Thor
16. Guardianes de la Galaxia
17. X-Men
18. Underworld
19. Las crónicas de Narnia
20. El Hobbit
21. Divergente
22. Maze Runner
23. Ant-Man
24. La Momia
25. Rambo
26. Arma letal
27. Bad Boys
28. Loca academia de policía
29. Padre no hay más que uno
30. Austin Powers
31. Scary Movie
32. American Pie
33. Aterriza como puedas
34. Jumanji
35. Frozen
36. Tadeo Jones
37. Mortadelo y Filemón
38. El planeta de los simios
39. Star Trek
40. Los Mercenarios
41. Transporter
42. Taken
43. John Wick
44. Kill Bill
45. Cincuenta sombras de Grey
46. After
47. Millennium
48. Wallace y Gromit
49. Cazafantasmas
50. Ocho apellidos
51. Tiburón

### K1304_02 – Nombra un monstruo o un villano de una película de terror.
Granice: No cuentan monstruos de series, cómics, videojuegos ni de películas que no sean de terror o suspense.
Osnovni popis: Freddy Krueger; Jason Voorhees; Michael Myers; Drácula; Frankenstein; El hombre lobo; La momia; Chucky; Pennywise; Hannibal Lecter; Leatherface; Ghostface; Jigsaw; Samara; Candyman; Nosferatu; Gremlins; Regan; Pinhead; Kayako; Annabelle; La Llorona
Novi:
1. El hombre invisible
2. Criatura de la Laguna Negra
3. La cosa
4. Depredador
5. Xenomorfo
6. Slender Man
7. Creeper
8. La monja
9. Valak
10. Carrie
11. Damien
12. Norman Bates
13. Cujo
14. Tiburón
15. Godzilla
16. King Kong
17. Pazuzu
18. Sadako
19. Cabeza de Pirámide
20. Hombre de mimbre
21. Krampus
22. Zombi
23. Vampiro
24. Leprechaun
25. El Aro

### K1305_01 – Nombra una canción de una banda sonora de película que se haya hecho famosa gracias a esa película.
Granice: Cuenta solo canciones que se volvieron conocidas por una película (en la banda sonora o en una escena) y no los éxitos que ya eran famosos antes del film.
Osnovni popis: My Heart Will Go On; Eye of the Tiger; Stayin' Alive; Somewhere Over the Rainbow; Moon River; Singin' in the Rain; Take My Breath Away; Ghostbusters; I Will Always Love You; Footloose; (I've Had) The Time of My Life; Unchained Melody; Hakuna Matata; Gonna Fly Now; Cups (When I'm Gone)
Novi:
1. Flashdance... What a Feeling (What a Feeling)
2. Danger Zone
3. Let It Go (Libre soy)
4. A Whole New World (Un mundo ideal)
5. Circle of Life (El ciclo sin fin)
6. Can You Feel the Love Tonight
7. Remember Me (Recuérdame)
8. Under the Sea
9. Beauty and the Beast (La Bella y la Bestia)
10. Lose Yourself
11. Shallow
12. City of Stars
13. Kiss from a Rose
14. Streets of Philadelphia
15. Gangsta's Paradise
16. You're the One That I Want
17. Summer Nights
18. Don't You (Forget About Me)
19. Raindrops Keep Fallin' on My Head
20. Chariots of Fire
21. Axel F
22. Colors of the Wind (Colores en el viento)
23. You'll Be in My Heart
24. We Don't Talk About Bruno (No se habla de Bruno)
25. How Far I'll Go

### K1305_02 – Nombra un humorista o cómico famoso en España y Portugal y en otros países de la región.
Granice: Cuenta solo a personas conocidas por el humor en el escenario, la televisión o el cine, de cualquier país de la región y no a presentadores sin humor.
Osnovni popis: Charlie Chaplin; Mr. Bean; Chiquito de la Calzada; Laurel y Hardy; Buster Keaton; Groucho Marx; Woody Allen; Jim Carrey; Eddie Murphy; Herman José; El Gran Wyoming; Andreu Buenafuente; Raul Solnado; Gila; Eugenio
Novi:
1. Tricicle
2. Faemino y Cansado
3. Martes y Trece
4. Cruz y Raya
5. Los Morancos
6. Lina Morgan
7. Paco Martínez Soria
8. Alfredo Landa
9. Tony Leblanc
10. Joaquín Reyes
11. Carlos Latre
12. Florentino Fernández
13. Dani Rovira
14. Berto Romero
15. Ernesto Sevilla
16. Goyo Jiménez
17. Leo Harlem
18. Eva Hache
19. Silvia Abril
20. Ángel Martín
21. Josema Yuste
22. Millán Salcedo
23. Pepe Rubianes
24. Miliki
25. Dani Mateo
26. Fernando Esteso
27. Andrés Pajares
28. Pablo Chiapella
29. Bruno Nogueira
30. Ricardo Araújo Pereira
31. Gato Fedorento
32. Maria Rueff
33. Pedro Tochas
34. José Pedro Gomes
35. António Feio
36. Nilton
37. Rui Sinel de Cordes
38. Vasco Santana
39. António Silva
40. Peter Sellers
41. Mel Brooks
42. Jerry Lewis
43. Louis de Funès
44. Ricky Gervais
45. John Cleese
46. José Mota

### K1306_01 – Nombra una serie infantil o de dibujos animados que se haya emitido en España o Portugal, de cualquier década.
Granice: Cuentan series o dibujos animados pensados para niños y emitidos en España o Portugal. No cuentan películas, series para adultos ni programas que no se emitieron en la región.
Osnovni popis: Dragon Ball; Pokémon; Bob Esponja; Peppa Pig; Heidi; Los Caballeros del Zodiaco; Dora la exploradora; Doraemon; Marco; Oliver y Benji; Caillou
Novi:
1. La abeja Maya
2. Vickie el vikingo
3. La vuelta al mundo de Willy Fog (Willy Fog)
4. David el Gnomo
5. Las Tortugas Ninja
6. Ulises 31
7. Candy Candy
8. Digimon
9. Yu-Gi-Oh!
10. Sakura Cazadora de Cartas
11. Inspector Gadget
12. Las Supernenas
13. Phineas y Ferb
14. Gravity Falls
15. Ben 10
16. Los Padrinos Mágicos
17. Jimmy Neutrón
18. Rugrats
19. Hey Arnold
20. Pocoyó
21. Los Lunnis
22. Barrio Sésamo
23. Fraggle Rock
24. Pippi Calzaslargas
25. Tom y Jerry
26. Barbapapá
27. Pingu
28. Bob el constructor
29. Shin Chan
30. Naruto
31. One Piece
32. Dartacán y los tres mosqueteros
33. Zipi y Zape
34. Los Pitufos
35. Los Osos Gummi
36. Oggy y las cucarachas
37. Ladybug
38. La Patrulla Canina (Paw Patrol)
39. Bluey
40. Los Backyardigans
41. Hora de aventuras
42. Johnny Bravo
43. El laboratorio de Dexter
44. Ruy el pequeño Cid (Ruy)
45. La Pantera Rosa
46. Looney Tunes
47. Mortadelo y Filemón
48. Las aventuras de Tintín (Tintín)

### K1306_02 – Nombra una serie internacional de una plataforma de streaming vista en España o Portugal y estrenada en los últimos 15 años.
Granice: Cuentan series de plataformas de streaming (p. ej. Netflix, HBO Max, Disney+, Prime Video) estrenadas desde hace unos 15 años, de cualquier país. No cuentan películas, series de canales tradicionales ni series anteriores a esa fecha.
Osnovni popis: Stranger Things; La casa de papel; Squid Game; The Crown; Bridgerton; The Witcher; Narcos; Élite; Wednesday; The Last of Us; Dark; Sex Education; Ozark; The Mandalorian; Succession
Novi:
1. The Boys
2. The Umbrella Academy
3. Lupin
4. Emily in Paris
5. Las chicas del cable
6. Vis a vis
7. Paquita Salas
8. Veneno
9. Sky Rojo
10. Chernobyl
11. Mindhunter
12. Cobra Kai
13. You
14. Arcane
15. Loki
16. WandaVision
17. Andor
18. House of the Dragon
19. Ted Lasso
20. The Marvelous Mrs. Maisel
21. The Handmaid's Tale
22. Euphoria
23. The White Lotus
24. The Bear
25. Severance
26. 13 Reasons Why
27. Gambito de dama (The Queen's Gambit)
28. Sense8
29. Daredevil
30. Alice in Borderland
31. All of Us Are Dead
32. Black Mirror
33. Orange Is the New Black
34. House of Cards

### K1401_01 – Nombra una cantante solista famosa en la región ibérica.
Granice: Solo mujeres que cantan como solistas, no como miembros de un grupo; vale cualquier país y cualquier idioma, siempre que sean conocidas en España, Portugal o Andorra.
Osnovni popis: Rosalía; Shakira; Amaia; Aitana; Lola Índigo; Malú; Bebe; Paulina Rubio; Thalía; Christina Aguilera; Rocío Jurado; Rocío Dúrcal; Isabel Pantoja; Lola Flores; Marisol; Mónica Naranjo; Chenoa; Concha Buika; Jeanette; Julieta Venegas; Amália Rodrigues; Mariza; Carminho; Dulce Pontes; Sara Tavares; Ana Moura; Ana Belén; Massiel; Pastora Soler; Rosa López; Maria João
Novi:
1. Karol G
2. Becky G
3. Dua Lipa
4. Taylor Swift
5. Beyoncé
6. Rihanna
7. Lady Gaga
8. Madonna
9. Adele
10. Britney Spears
11. Jennifer Lopez
12. Anitta
13. Olivia Rodrigo
14. Billie Eilish
15. Ariana Grande
16. Selena Gomez
17. Katy Perry
18. Kylie Minogue
19. Whitney Houston
20. Celine Dion
21. Mariah Carey
22. Alicia Keys
23. Sia
24. Camila Cabello
25. Gloria Estefan
26. Celia Cruz
27. Nathy Peluso
28. Vanesa Martín
29. Merche
30. Ana Torroja
31. Marta Sánchez
32. Rosana
33. Niña Pastori
34. Estrella Morente
35. Edurne
36. India Martínez
37. Rozalén
38. Ana Mena
39. Chanel
40. Blanca Paloma
41. Teresa Salgueiro
42. Cuca Roseta
43. Mísia
44. Marisa Liz
45. Mafalda Veiga
46. Maria del Mar Bonet
47. Sílvia Pérez Cruz
48. Marina Rossell
49. Núria Feliu
50. Natalia Lafourcade

### K1402_01 – Nombra un instrumento de percusión que se golpee, agite o raspe y que se toque en orquestas, bandas o grupos musicales.
Granice: Vale cualquier instrumento de percusión, también las piezas de batería; no valen instrumentos de cuerda ni de viento.
Osnovni popis: Batería; Bombo; Timbal; Platillos; Triángulo; Xilófono; Marimba; Vibráfono; Glockenspiel; Caja; Tambor; Gong; Maracas; Güiro; Conga; Bongó; Látigo; Celesta
Novi:
1. Pandereta
2. Castañuelas
3. Cajón (cajón flamenco)
4. Crótalos
5. Pandero
6. Sonajas
7. Cascabeles
8. Campanas tubulares
9. Campana
10. Cencerro
11. Caja china
12. Wood block
13. Claves
14. Cabasa
15. Shaker
16. Tom
17. Charles (hi-hat)
18. Zambomba
19. Carraca
20. Tamboril
21. Txalaparta
22. Pandeiro
23. Adufe
24. Reco-reco
25. Cuíca
26. Agogô
27. Berimbau
28. Tabla
29. Djembé
30. Darbuka
31. Tam-tam
32. Carillón
33. Palo de lluvia
34. Handpan
35. Steel drum
36. Crash
37. Ride
38. Tambor militar
39. Bodhrán
40. Pandeireta
41. Caixa

### K1403_01 – Nombra un estilo de baile conocido en España, Portugal, Andorra o Gibraltar: de salón, folclórico, de club o de escenario.
Granice: Cuenta cualquier estilo de baile con nombre propio que se conozca o se practique en la región. No cuentan canciones, instrumentos, pasos sueltos ni coreografías concretas.
Osnovni popis: Flamenco; Sevillanas; Paso doble; Tango; Vals; Salsa; Bachata; Ballet; Jota; Sardana; Bolero; Rumba; Chachachá; Merengue; Charlestón; Hip hop; Samba; Fandango; Muiñeira; Kizomba; Zapateado; Claqué; Swing; Seguidillas; Bulerías; Chotis; Malhão; Vira; Corridinho; Chula; Zortziko; Aurresku
Novi:
1. Soleá
2. Alegrías
3. Tientos
4. Tangos flamencos
5. Malagueña
6. Verdiales
7. Jota navarra
8. Contrapás
9. Ball de bastons
10. Paloteo
11. Ezpatadantza
12. Zambra
13. Lambada
14. Danza del vientre
15. Zumba
16. Danza contemporánea
17. Jazz
18. Break dance
19. Twerk
20. Reggaeton
21. Milonga
22. Cumbia
23. Mambo
24. Foxtrot
25. Quickstep
26. Jive
27. Rock and roll
28. Twist
29. Country
30. Line dance
31. Pole dance
32. Dancehall
33. Afrobeats
34. Semba
35. Kuduro
36. Funaná
37. Morna
38. Vira do Minho
39. Pauliteiros de Miranda
40. Bailinho da Madeira
41. Chamarrita
42. Habanera
43. Contradanza
44. Mazurca
45. Polca
46. Ball pla
47. Tarantela
48. Sirtaki
49. Bhangra
50. Capoeira
51. Bossa nova
52. Forró
53. Danzón
54. Rueda de casino
55. Bollywood
56. Popping
57. Locking
58. Street dance
59. Danza del león
60. Rondeña
61. Boogie-woogie
62. Danza del paloteo
63. Cancán
64. Danza oriental
65. Zouk
66. Danza africana
67. Moonwalk

### K1404_01 – Nombra un tipo de número de circo o de artista callejero que se pueda ver en España, Portugal, Andorra o Gibraltar.
Granice: Vale cada tipo de artista o número (p. ej. malabarista, payaso), no compañías, personas concretas ni lugares; cada tipo cuenta una sola vez.
Osnovni popis: payaso; malabarista; mimo; tragafuegos; equilibrista; funambulista; acróbata; trapecista; contorsionista; domador; zanquero; estatua humana; ventrílocuo; mago; tragasables; hombre orquesta
Novi:
1. escupefuego
2. faquir
3. hombre bala
4. cañón humano
5. adiestrador de animales
6. dómador de leones
7. titiritero
8. marionetista
9. caricaturista
10. pintacaras
11. globoflexia
12. mago de cerca
13. hipnotizador
14. cuentacuentos
15. músico callejero
16. cantante callejero
17. bailarín callejero
18. pintor callejero
19. artista del hula hoop
20. aro
21. monociclista
22. patinador
23. saltimbanqui
24. volatinero
25. bailarina de cuerda
26. acróbata aéreo
27. telas aéreas
28. mástil chino
29. rueda cyr
30. diábolo
31. bolas de contacto
32. malabares con fuego
33. equilibrista de sillas
34. mimo estatua
35. anunciador
36. augusto
37. excéntrico musical
38. hombre fuerte
39. forzudo
40. cuerda floja
41. zancos
42. cantautor callejero
43. organillero

### K1405_01 – Nombra un cantante de ópera conocido en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta cantantes de ópera de cualquier época que nacieron allí o actuaron allí de forma destacada. No cuentan cantantes de zarzuela, musicales, flamenco o cantautores que no hayan hecho ópera.
Osnovni popis: Plácido Domingo; José Carreras; Montserrat Caballé; Victoria de los Ángeles; Alfredo Kraus; Teresa Berganza; Jaume Aragall; Pilar Lorengar; Miguel Fleta; Conchita Supervía; Luísa Todi
Novi:
1. Luciano Pavarotti (Pavarotti)
2. Maria Callas
3. Enrico Caruso
4. Cecilia Bartoli
5. Anna Netrebko
6. Jonas Kaufmann
7. Juan Diego Flórez
8. Andrea Bocelli
9. Roberto Alagna
10. Rolando Villazón
11. Elina Garanča
12. Ainhoa Arteta
13. María Bayo
14. Javier Camarena
15. Carlos Álvarez
16. Juan Pons
17. Giacomo Aragall
18. Ismael Jordi
19. Beniamino Gigli
20. Mario Lanza
21. Renata Tebaldi
22. Mirella Freni
23. Elvira de Hidalgo
24. Julián Gayarre
25. Hipólito Lázaro
26. Francisco Viñas
27. María Barrientos
28. Lucrezia Bori
29. Maria Malibran
30. Elisabete Matos
31. Ruggero Raimondi
32. Joan Sutherland
33. Renata Scotto
34. Kiri Te Kanawa
35. Elisabeth Schwarzkopf
36. Carlos Chausson
37. Ángel Ódena
38. Celso Albelo
39. Ángeles Blancas
40. Sonia Ganassi
41. Marina Rebeka
42. Sonya Yoncheva

### K1406_01 – Nombra un álbum musical famoso en todo el mundo.
Granice: Solo títulos de álbumes (no canciones sueltas ni nombres de artistas); álbumes de estudio o en directo, de cualquier género y época.
Osnovni popis: Thriller; Abbey Road; The Dark Side of the Moon; Back in Black; Bad; Rumours; Nevermind; Sgt. Pepper's Lonely Hearts Club Band; Hotel California; Purple Rain; Appetite for Destruction; 21; The Wall; Back to Black; Like a Virgin; Born in the USA; The Joshua Tree; Off the Wall; Lemonade; Random Access Memories; Kind of Blue; What's Going On; Jagged Little Pill; Hybrid Theory; Viva la Vida; Divide; Tubular Bells; The Velvet Underground & Nico
Novi:
1. Pet Sounds
2. Highway 61 Revisited
3. Blood on the Tracks
4. Legend
5. Led Zeppelin IV
6. Houses of the Holy
7. Physical Graffiti
8. Paranoid
9. Master of Puppets
10. Highway to Hell
11. Tommy
12. Who's Next
13. The Rise and Fall of Ziggy Stardust
14. Revolver
15. Rubber Soul
16. Let It Be
17. The White Album
18. Exile on Main St.
19. Sticky Fingers
20. London Calling
21. Never Mind the Bollocks
22. Ramones
23. The Doors
24. Are You Experienced
25. Time Out
26. A Love Supreme
27. In Utero
28. Ten
29. Californication
30. Blood Sugar Sex Magik
31. Dookie
32. American Idiot
33. The Marshall Mathers LP
34. Illmatic
35. The Chronic
36. Straight Outta Compton
37. The College Dropout
38. My Beautiful Dark Twisted Fantasy
39. Good Kid, M.A.A.D City
40. To Pimp a Butterfly
41. OK Computer
42. Kid A
43. In Rainbows
44. Parachutes
45. A Rush of Blood to the Head
46. AM
47. (What's the Story) Morning Glory?
48. Definitely Maybe
49. Urban Hymns
50. Is This It
51. Hot Fuss
52. Wish You Were Here
53. Animals
54. Brothers in Arms
55. Graceland
56. Bridge Over Troubled Water
57. Born to Run
58. Mellon Collie and the Infinite Sadness
59. Siamese Dream
60. Tapestry
61. Blue
62. Songs in the Key of Life
63. Future Nostalgia
64. Folklore
65. 1989
66. Midnights
67. Lover
68. Reputation
69. Renaissance
70. Good 4 U
71. Sour
72. Happier Than Ever
73. When We All Fall Asleep, Where Do We Go?
74. After Hours
75. Starboy
76. Un verano sin ti
77. El mal querer
78. Motomami
79. Los Ángeles
80. Pablo Honey
81. The Bends
82. Rattle and Hum
83. Achtung Baby
84. War
85. Unforgettable Fire
86. Sign o' the Times
87. 1999

### K1501_01 – Nombra un pintor famoso que se estudie en las clases de arte.
Granice: Cuenta cualquier pintor real de cualquier época o nacionalidad; no escultores ni arquitectos.
Osnovni popis: Pablo Picasso; Salvador Dalí; Francisco de Goya; Diego Velázquez; El Greco; Joan Miró; Vincent van Gogh; Leonardo da Vinci; Claude Monet; Rembrandt van Rijn; Johannes Vermeer; Frida Kahlo; Gustav Klimt; Edvard Munch; Henri Matisse; Paul Cézanne; Rafael; Joaquín Sorolla; Julio Romero de Torres; Bartolomé Esteban Murillo; Caravaggio; El Bosco; Pieter Bruegel; Wassily Kandinsky; Paul Gauguin; Georges Seurat; Andy Warhol; Edward Hopper; Édouard Manet; Pierre-Auguste Renoir; Edgar Degas; Eugène Delacroix; Sandro Botticelli; Tiziano; Peter Paul Rubens; René Magritte; Diego Rivera; Piet Mondrian; Amedeo Modigliani; Henri de Toulouse-Lautrec; Albrecht Dürer; Paula Rego; Josefa de Óbidos; Maria Helena Vieira da Silva; Columbano Bordalo Pinheiro; Amadeo de Souza-Cardoso
Novi:
1. Francisco Goya
2. Zurbarán
3. Francisco de Zurbarán
4. José de Ribera
5. Juan Gris
6. Antoni Tàpies
7. Antonio López
8. Santiago Rusiñol
9. Ramon Casas
10. Joaquín Torres-García
11. Eduardo Chillida
12. Fernando Botero
13. Mark Rothko
14. Jackson Pollock
15. Roy Lichtenstein
16. Banksy
17. Jean-Michel Basquiat
18. Keith Haring
19. Giotto
20. Miguel Ángel
21. Masaccio
22. Fra Angelico
23. Giorgione
24. Tintoretto
25. Veronese
26. Canaletto
27. Artemisia Gentileschi
28. Jan van Eyck
29. Hans Holbein
30. Lucas Cranach
31. Caspar David Friedrich
32. Francis Bacon
33. Lucian Freud
34. David Hockney
35. William Turner
36. John Constable
37. Gustave Courbet
38. Camille Pissarro
39. Alfred Sisley
40. Berthe Morisot
41. Mary Cassatt
42. Paul Klee
43. Egon Schiele
44. Marc Chagall
45. Kazimir Malévich
46. Marcel Duchamp
47. Max Ernst
48. Yves Tanguy
49. Giorgio de Chirico
50. Umberto Boccioni
51. Frans Hals
52. Jacques-Louis David
53. Théodore Géricault
54. Jean-Auguste-Dominique Ingres
55. Rafael Sanzio
56. Luis Paret
57. Mariano Fortuny
58. Ignacio Zuloaga
59. Ricardo Baroja
60. Eduardo Rosales
61. José de Madrazo
62. Federico de Madrazo
63. Francisco Pacheco
64. Alonso Cano
65. Juan de Valdés Leal
66. Luis de Morales
67. Pedro Berruguete
68. Juan de Juanes
69. Francisco Ribalta
70. Claudio Coello
71. Juan Carreño de Miranda
72. Fernando Gallego
73. Bartolomé Bermejo
74. Jaume Huguet
75. Luis Meléndez
76. Antoni Clavé
77. Josep Maria Sert
78. Joan Ponç
79. Maruja Mallo
80. Remedios Varo
81. Ángeles Santos
82. Joan Brossa
83. Eduardo Arroyo
84. Miquel Barceló
85. Manolo Valdés
86. Equipo Crónica
87. Pablo Palazuelo
88. Esteban Vicente
89. Rafael Zabaleta
90. Joaquín Mir
91. Isidre Nonell
92. Darío de Regoyos
93. Cristóbal Rojas
94. Domingos Sequeira
95. Vieira Portuense
96. Grão Vasco
97. Nuno Gonçalves
98. Almada Negreiros
99. José de Almada Negreiros
100. Carlos Botelho
101. Júlio Pomar
102. Joana Vasconcelos
103. Vhils
104. Mário Eloy
105. Aurélia de Souza
106. Henrique Pousão
107. Silva Porto
108. José Malhoa
109. Marques de Oliveira
110. Cristino da Silva
111. Mário Cesariny

### K1502_01 – Nombra un material o herramienta que se usa en la clase de plástica del colegio.
Granice: Solo materiales y herramientas de clase de plástica o educación artística; no obras de arte ni materiales solo para adultos; no lápices ni rotuladores.
Osnovni popis: pincel; témpera; plastilina; acuarela; arcilla; esponja; bloc de dibujo; vaso de agua; trapo; caballete; paleta; lienzo; carboncillo; pastel; palillo de modelar; pintura de dedos
Novi:
1. tijeras
2. pegamento (cola; barra de pegamento)
3. cartulina
4. papel de seda
5. papel charol
6. goma eva
7. ceras (ceras de colores)
8. punzón
9. regla
10. compás
11. escuadra (cartabón)
12. purpurina
13. limpiapipas
14. cartón
15. papel de lija
16. cúter
17. pistola de silicona
18. pintura acrílica
19. tinta china
20. rodillo
21. tampón (sello)
22. mandil (bata; delantal)
23. papel kraft
24. pasta de modelar
25. tizas
26. papel pinocho

### K1502_02 – Nombra un objeto, distinto de material de escritura, que un alumno lleva en la mochila al colegio.
Granice: Objetos cotidianos que se llevan al colegio; no lápices, bolígrafos, cuadernos, rotuladores ni cosas del estuche; no libros.
Osnovni popis: botella de agua; bocadillo; fiambrera; móvil; auriculares; pañuelos de papel; bolsa de deporte; zapatillas de gimnasia; sudadera; llavero; monedero; tarjeta de transporte; cepillo de dientes; gorra; paraguas; coletero; peluche; amuleto de la suerte
Novi:
1. agenda
2. carpeta
3. calculadora
4. ropa de deporte (camiseta de gimnasia)
5. chándal
6. toalla
7. chaqueta
8. bufanda
9. guantes
10. gorro
11. dinero
12. zumo
13. galletas
14. fruta
15. bollo
16. cargador
17. batería externa (powerbank)
18. peine
19. desodorante
20. colonia
21. tiritas
22. gel desinfectante
23. mascarilla
24. flauta
25. balón (pelota)
26. cromos
27. cartas

### K1503_01 – Nombra un videojuego o una consola de los años 80 y 90 que jugaban los niños en España, Portugal, Andorra o Gibraltar.
Granice: Solo videojuegos o consolas clásicos (aprox. 1980–2000). No juegos de mesa ni de cartas, no juegos de móvil recientes ni de PC actual.
Osnovni popis: Super Mario Bros.; Tetris; Sonic; Pac-Man; PlayStation; Nintendo Entertainment System; Super Nintendo; Game Boy; Sega Mega Drive; Nintendo 64; Pokémon; Donkey Kong; Mario Kart; Zelda; Space Invaders; Pong; Sega Master System; ZX Spectrum; Street Fighter II; Mortal Kombat; Crash Bandicoot; Final Fantasy; Lemmings; Atari 2600; Snake; Abadía del Crimen
Novi:
1. Sega Saturn
2. Game Gear
3. Neo Geo
4. Amstrad CPC
5. Commodore 64
6. MSX
7. Atari 7800
8. Atari Lynx
9. ColecoVision
10. Intellivision
11. Dreamcast
12. Game Boy Color
13. Streets of Rage
14. Golden Axe
15. Alex Kidd
16. Bomberman
17. Contra
18. Double Dragon
19. Metal Slug
20. Kirby
21. Metroid
22. Castlevania
23. Mega Man
24. Duck Hunt
25. Super Mario World
26. Super Mario Land
27. Super Mario 64
28. Donkey Kong Country
29. Star Fox
30. F-Zero
31. Zelda: Ocarina of Time
32. GoldenEye 007
33. Gran Turismo
34. Resident Evil
35. Metal Gear Solid
36. Tekken
37. Spyro
38. Tomb Raider
39. Worms
40. Prince of Persia
41. Dizzy
42. Phantomas
43. La Pulga
44. Army Moves
45. Livingstone Supongo
46. Emilio Butragueño Fútbol
47. Out Run
48. Arkanoid
49. Bubble Bobble
50. Pang
51. Puzzle Bobble
52. Galaga
53. Frogger
54. Asteroids
55. Breakout
56. Paperboy
57. Gauntlet
58. Boulder Dash
59. Sensible Soccer
60. International Superstar Soccer
61. SimCity
62. Doom
63. Monkey Island
64. Wolfenstein 3D
65. Duke Nukem 3D
66. Tamagotchi

### K1503_02 – Nombra un juego de mesa conocido en toda la península ibérica.
Granice: Solo juegos que se juegan sobre un tablero. No juegos de cartas, no videojuegos, no juegos de dados sin tablero.
Osnovni popis: Monopoly; Parchís; Juego de la Oca; Ajedrez; Damas; Serpientes y escaleras; Trivial; Catán; Ludo; Backgammon; Cluedo; Risk; El juego de la vida; Stratego; Otelo; Quién es quién
Novi:
1. Scrabble
2. Pictionary
3. Mastermind
4. Hundir la flota
5. Conecta 4
6. Dominó
7. Go
8. Mancala
9. Carcassonne
10. Ticket to Ride
11. Pandemic
12. Rummikub
13. Diplomacy
14. Juego del molino
15. Tres en raya
16. Jenga
17. Jogo do Ganso
18. Banco Imobiliário
19. Batalha Naval
20. Detetive
21. Mikado

### K1504_01 – Nombra un juguete electrónico o de pilas que tuvieron muchos niños en su infancia.
Granice: Cuentan juguetes con pilas o electrónica y aparatos de bolsillo para jugar; no cuentan consolas de sobremesa, ordenadores ni teléfonos móviles.
Osnovni popis: Game Boy; Tamagotchi; Game & Watch; Simon; Furby; Walkman; Walkie-talkie; Nintendo DS; Calculadora; Speak & Spell; PSP; Teddy Ruxpin; Mattel Electronics Football
Novi:
1. Digimon
2. Brick Game (Tetris de bolsillo)
3. Etch A Sketch
4. Coche teledirigido (coche radiocontrol)
5. Helicóptero teledirigido
6. Muñeca interactiva
7. Baby Born
8. Nenuco
9. Scalextric
10. Pistola láser
11. Walkie-talkies
12. Reloj digital (reloj Casio)
13. Piano electrónico
14. Teclado de juguete
15. Karaoke infantil
16. VTech
17. Leapfrog
18. Pocket Pong
19. Consola de bolsillo
20. Tren eléctrico
21. Teléfono de juguete
22. Peluche con voz

### K1505_01 – Nombra una fruta o verdura que un niño suele llevar en la fiambrera al colegio.
Granice: Solo frutas y verduras frescas que se comen tal cual o listas para picar (también cherry y uvas). No cuentan platos cocinados, zumos, galletas, frutos secos ni conservas.
Osnovni popis: Manzana; Plátano; Naranja; Mandarina; Uva; Fresa; Pera; Melocotón; Albaricoque; Cereza; Kiwi; Melón; Sandía; Piña; Ciruela; Higo; Granada; Frambuesa; Arándano; Nectarina; Pomelo; Caqui; Chirimoya; Níspero; Tomate cherry; Zanahoria; Pepino; Pimiento; Apio; Brócoli; Calabacín; Lechuga; Maíz; Judía verde; Espárrago; Rábano; Guisante; Remolacha
Novi:
1. Mango
2. Papaya
3. Lichi
4. Aguacate
5. Dátil
6. Mora
7. Grosella
8. Ciruela claudia
9. Paraguaya
10. Rabanitos
11. Palitos de zanahoria
12. Palitos de pepino
13. Palitos de apio
14. Cherry
15. Maíz dulce
16. Coliflor
17. Lima
18. Limón
19. Pimiento dulce
20. Pepinillo
21. Maracuyá

### K1506_01 – Nombra un personaje de dibujos animados infantiles (años 70 a 2000) que se emitiera en la televisión de España o Portugal.
Granice: Cuentan personajes de series animadas para niños emitidas en España o Portugal entre los años 70 y 2000. No cuentan películas, cómics, series de imagen real ni personajes de series para adultos.
Osnovni popis: Tom y Jerry; Mickey Mouse; Pato Donald; Los Picapiedra; Scooby-Doo; Pikachu; Bugs Bunny; Los Pitufos; Heidi; Doraemon; Pippi Calzaslargas; Snoopy; Oso Yogi; La Pantera Rosa; Pinky y Cerebro; Thundercats; Bob Esponja
Novi:
1. Willy Fog
2. Vickie
3. Maya (La abeja Maya)
4. Ulises
5. Goku
6. Vegeta
7. Shin Chan
8. Nobita
9. Candy
10. Marco
11. Sandy Bell
12. Spiderman
13. Inspector Gadget
14. Piolín
15. Silvestre
16. Correcaminos
17. Coyote
18. Speedy González
19. Pato Lucas
20. Porky
21. Elmer Gruñón
22. Popeye
23. Pluto
24. Goofy (Tribilín)
25. Chip y Dale
26. Dartacán
27. Seiya de Pegaso
28. Sailor Moon
29. Ranma
30. Naruto
31. Ash
32. Pingu
33. Barbapapá
34. David el Gnomo
35. Pitufina
36. Papá Pitufo
37. Charlie Brown
38. Garfield
39. Pablo Mármol
40. Los Supersónicos
41. Zipi y Zape
42. Mortadelo
43. Filemón
44. Patricio Estrella (Patricio)
45. Calamardo
46. Don Cangrejo
47. Franklin
48. Pocoyó
49. Epi y Blas
50. Dexter
51. Johnny Bravo
52. Las Supernenas
53. Shaggy
54. Betty Boop
55. Daisy

### K1603_01 – Nombra un videojuego de fútbol.
Granice: Cualquier época y plataforma; no cuentan jugadores, equipos ni personajes.
Osnovni popis: FIFA; Pro Evolution Soccer; eFootball; Football Manager; Winning Eleven; Super Mario Strikers; FIFA Street; Dream League Soccer; Champ Manager; Sensible Soccer; Kick Off
Novi:
1. PC Fútbol
2. FIFA Manager
3. Pro Evolution Soccer 2
4. Actua Soccer
5. This Is Football
6. Striker
7. Emilio Butragueño Fútbol
8. Michel Fútbol Master
9. Captain Tsubasa
10. Sensible World of Soccer
11. Virtua Striker
12. Top Eleven
13. Score! Hero
14. FIFA Mobile

### K1604_01 – Nombra un programa informático que casi todo el mundo en España y Portugal haya usado alguna vez.
Granice: Sólo programas o aplicaciones de ordenador (también de escritorio); no valen marcas de ordenadores, sistemas operativos ni páginas web.
Osnovni popis: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Adobe Acrobat Reader; Adobe Photoshop; Paint; Bloc de notas; VLC media player; Skype; Zoom; Microsoft Teams; Microsoft Outlook; Microsoft Office; Windows Media Player; Buscaminas; Spotify; Avast; WinRAR; 7-Zip; Opera; Adobe Flash Player
Novi:
1. Adobe Illustrator
2. AutoCAD
3. Calculadora
4. WordPad
5. Microsoft Access
6. Microsoft Publisher
7. OneNote
8. Dropbox
9. iTunes
10. Winamp
11. Nero Burning ROM (Nero)
12. CCleaner
13. Norton Antivirus
14. McAfee
15. Kaspersky
16. Windows Defender
17. GIMP
18. Audacity
19. OBS Studio
20. Discord
21. Steam
22. Telegram Desktop
23. Thunderbird
24. Google Earth
25. MSN Messenger
26. eMule
27. uTorrent
28. LimeWire
29. Solitario
30. Notepad++
31. LibreOffice
32. OpenOffice

### K1605_02 – Nombra un canal de televisión de España, Portugal, Andorra o Gibraltar.
Granice: Solo nombres de canales de televisión (públicos, privados o de pago) de estos países; no emisoras de radio, no plataformas de streaming, no programas concretos.
Osnovni popis: TVE; Antena 3; Telecinco; RTP1; SIC; TVI; La 2; Cuatro; laSexta; TV3; RTP2; Canal Sur; ETB; Neox; Boing; SIC Notícias; CNN Portugal; Benfica TV; Sporting TV; Porto Canal; TVI24; Nova; Clan; Mega; Energy; Divinity; CMTV; RTP Memória; Andorra Televisió; GBC
Novi:
1. Telemadrid
2. Canal 9
3. Á Punt
4. Aragón TV
5. TVG (Televisión de Galicia)
6. TPA
7. Canal Extremadura
8. IB3
9. Televisión Canaria
10. Gol
11. Teledeporte
12. Canal 24 Horas
13. Paramount Network
14. Atreseries
15. FDF
16. Be Mad
17. DMAX
18. Trece
19. Real Madrid TV
20. Barça TV
21. Disney Channel
22. Nickelodeon
23. Cartoon Network
24. Comedy Central
25. AXN
26. Calle 13
27. Odisea
28. Movistar Plus+
29. Super3
30. Esport3
31. RTP3
32. RTP Madeira
33. RTP Açores
34. RTP Internacional
35. SIC Radical
36. SIC Mulher
37. TVI Reality
38. TVI Ficção
39. Eurosport
40. Sport TV
41. Eleven Sports
42. DAZN
43. Fox Life
44. Betevé
45. 8TV

### K1606_01 – Nombra un tipo de estafa o ataque informático que exista en Iberia.
Granice: Nombre técnico o usual de una clase de estafa o ataque (p. ej. phishing). No cuenta un mensaje concreto, una marca de antivirus ni un consejo de seguridad.
Osnovni popis: Phishing; Smishing; Vishing; Ransomware; Malware; Spyware; Troyano; Virus informático; Gusano informático; Keylogger; Pharming; Ataque DDoS; Hombre en el medio; Estafa nigeriana; Estafa sentimental; Estafa del falso nieto; Estafa del soporte técnico; Fraude del falso director; Estafa de la lotería premiada; Estafa de inversiones falsas; Fuerza bruta
Novi:
1. Spoofing
2. Ingeniería social
3. Clonación de tarjetas
4. Skimming
5. Estafa del Bizum
6. Estafa del código de verificación
7. Estafa del paquete retenido
8. Estafa piramidal
9. Estafa de la Policía falsa
10. Suplantación de identidad
11. Robo de identidad
12. SIM swapping
13. Cryptojacking
14. Botnet
15. Adware
16. Rootkit
17. Backdoor
18. Inyección SQL
19. Exploit
20. Zero-day
21. Doxing
22. Sextorsión
23. Ciberacoso
24. Grooming
25. Hacking
26. Hackeo
27. Baiting
28. Quishing
29. Whaling
30. Ataque de diccionario
31. Credential stuffing
32. Carding

### K1701_01 – Nombra una canción o villancico que se cante en Navidad, Nochevieja o Reyes en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta el título de una canción de Navidad, en cualquier idioma de la región; no cuentan canciones de otras fiestas ni nombres de intérpretes.
Osnovni popis: Noche de paz; Feliz Navidad; Jingle Bells; Campana sobre campana; Blanca Navidad; All I Want for Christmas Is You; Last Christmas; Rodolfo, el reno de la nariz roja; El tamborilero; Adeste Fideles; Santa Claus is Coming to Town; Los peces en el río; El cant dels ocells
Novi:
1. Ya vienen los Reyes
2. Pastores venid
3. Ande, ande, ande la marimorena
4. Hacia Belén va una burra
5. La Marimorena
6. Dime niño de quién eres
7. Fum, fum, fum
8. El noi de la mare
9. Beber y beber
10. En el portal de Belén
11. Los pastores a Belén
12. Ríu, ríu, chíu
13. Navidad, Navidad
14. Mi burrito sabanero
15. Campanas de Belén
16. Vamos pastorcitos
17. Esta noche es Nochebuena
18. El desembre congelat
19. O Holy Night
20. Santa Claus llegó a la ciudad
21. Hark the Herald Angels Sing
22. Little Drummer Boy
23. Wonderful Christmastime
24. Do They Know It's Christmas
25. Fairytale of New York
26. Driving Home for Christmas
27. Mary's Boy Child
28. Let It Snow
29. Jingle Bell Rock
30. Rockin' Around the Christmas Tree
31. It's Beginning to Look a Lot Like Christmas
32. Have Yourself a Merry Little Christmas
33. Santa Baby

### K1702_01 – Nombra un juego, concurso o puesto típico de una fiesta popular de pueblo en España, Portugal, Andorra o Gibraltar.
Granice: Vale cualquier juego de feria, concurso popular o puesto de fiesta de pueblo, también de fiestas patronales. No vale el tipo de fiesta, las atracciones mecánicas grandes (norias, montañas rusas) ni los puestos de comida o bebida.
Osnovni popis: Carrera de sacos; Palo ensebado; Tiro al blanco; Tómbola; Rifa; Pesca de patos; Tiro de cuerda; Tiro al plato; Bingo; Dardos; Lanzamiento de aros; Hinchables; Bolos; Concurso de tortillas; Concurso de paellas; Gincana; Concurso de disfraces; Lanzamiento de herraduras; Tiro con carabina de aire; Ruleta de la fortuna; Jogo da malha
Novi:
1. Carrera de cintas (Cinta en bici)
2. Carrera de huevos y cuchara
3. Juego de la rana
4. Bolos castellanos
5. Bolos leoneses
6. Petanca
7. Chito
8. Tiro de barra
9. Levantamiento de piedra
10. Juego de las sillas
11. Piñata
12. Puesto de tiro
13. Jogo do pau
14. Corrida de sacos
15. Corrida de ovos
16. Puxar à corda
17. Tiro às latas
18. Argolas
19. Pesca dos patinhos
20. Concurso de baile
21. Concurso de petanca

### K1703_02 – Nombra una tarea de huerto, jardín o finca que se hace en primavera.
Granice: Trabajos al aire libre en huerto, jardín o campo que se hacen sobre todo de marzo a mayo; no tareas de la casa ni cosechas de verano.
Osnovni popis: Sembrar; Plantar; Trasplantar; Cortar el césped; Abonar; Podar; Desherbar; Labrar la tierra; Regar; Desbrozar; Tratar contra plagas; Esquilar ovejas; Injertar; Entutorar; Acolchar; Encalar troncos
Novi:
1. Rastrillar
2. Binar
3. Cavar
4. Entresacar
5. Aporcar
6. Pinzar
7. Despuntar
8. Escamondar
9. Sulfatar
10. Estercolar
11. Plantar patatas
12. Sembrar tomates
13. Sembrar maíz
14. Plantar flores
15. Plantar árboles
16. Preparar el semillero
17. Hacer semilleros
18. Segar la hierba
19. Esquilar
20. Limpiar acequias
21. Limpiar el huerto
22. Cavar el huerto
23. Revisar el riego
24. Escarificar el césped
25. Airear el césped
26. Colocar tutores

### K1704_01 – Nombra una comida o bebida típica para un picnic o una barbacoa en España, Portugal, Andorra o Gibraltar
Granice: Solo comidas y bebidas que se llevan o se preparan al aire libre (picnic, barbacoa, merienda campestre). No cuentan platos de restaurante, utensilios ni recetas sin nombre propio.
Osnovni popis: Chorizo; Tortilla de patatas; Sangría; Cerveza; Salchichas; Costillas; Pollo asado; Sardinas asadas; Ensaladilla rusa; Empanada; Jamón; Croquetas; Gazpacho; Paella; Calçots; Espetada; Morcilla; Pan con tomate; Queso manchego; Pimientos asados; Bifanas; Churrasco; Pastel de nata; Butifarra; Fuet
Novi:
1. Panceta
2. Longaniza
3. Chuletón
4. Chuletas de cordero
5. Entrecot
6. Secreto ibérico
7. Presa ibérica
8. Pluma ibérica
9. Lomo
10. Hamburguesa
11. Perrito caliente
12. Pinchos morunos
13. Brochetas
14. Patatas fritas
15. Pan
16. Bocadillo
17. Bocadillo de tortilla
18. Bocata de jamón
19. Sándwich
20. Empanadilla
21. Ensalada de pasta
22. Ensalada de patata
23. Ensalada de arroz
24. Queso
25. Fruta
26. Sandía
27. Melón
28. Tinto de verano
29. Vino tinto
30. Vino blanco
31. Clara
32. Gaseosa
33. Refresco
34. Limonada
35. Estrella Galicia
36. Mahou
37. Cruzcampo
38. San Miguel
39. Estrella Damm
40. Salchichón
41. Cordero asado
42. Sardinha assada
43. Frango assado
44. Frango no churrasco
45. Entrecosto
46. Febras
47. Choriço assado
48. Chouriço assado
49. Linguiça
50. Pão com chouriço

### K1704_02 – Nombra una fiesta religiosa celebrada en España, Portugal, Andorra o Gibraltar
Granice: Solo días festivos o fiestas religiosas con nombre propio de cualquier religión (cristiana, judía, musulmana u otra). No cuentan procesiones sueltas, romerías locales sin festividad religiosa ni periodos como el Adviento o la Cuaresma.
Osnovni popis: Navidad; Semana Santa; Reyes Magos; Pascua de Resurrección; Viernes Santo; Todos los Santos; Inmaculada Concepción; Asunción de la Virgen; San Juan; Corpus Christi; Domingo de Ramos; Pentecostés; Ascensión; Día de los Difuntos; Santiago Apóstol; Miércoles de Ceniza; Santo Antonio; Yom Kipur; Pésaj; Eid al-Fitr; Eid al-Adha; Janucá; Rosh Hashaná; Candelaria; Sukkot
Novi:
1. San Antonio
2. San Pedro
3. San Fermín
4. San Isidro
5. Nochevieja
6. Año Nuevo
7. Jueves Santo
8. Sábado Santo
9. Domingo de Pascua
10. Lunes de Pascua
11. Ramadán
12. Purim
13. Natividad de la Virgen
14. Virgen del Pilar
15. Virgen del Rocío
16. Virgen de Covadonga
17. Virgen de Fátima
18. Nuestra Señora de Meritxell
19. Nuestra Señora de Europa
20. Nuestra Señora de Guadalupe
21. Virgen de Montserrat
22. Virgen de los Desamparados
23. Virgen de la Almudena
24. Sagrado Corazón
25. Cristo Rey
26. Santos Populares
27. Santa Águeda
28. San Blas
29. San Antón
30. Santa Lucía
31. Sant Jordi
32. Nuestra Señora del Carmen
33. Fieles Difuntos
34. Corpo de Deus
35. Imaculada Conceição
36. Assunção de Nossa Senhora
37. Páscoa
38. Sexta-feira Santa

### K1705_01 – Nombra un regalo típico que se hace a una pareja de novios en España, Portugal, Andorra o Gibraltar.
Granice: Objetos o productos que se regalan a los novios. No cuentan el dinero, los sobres, los viajes, la lista de bodas ni los lugares.
Osnovni popis: Vajilla; Cristalería; Cubertería; Batería de cocina; Cafetera; Batidora; Juego de sábanas; Toallas; Mantelería; Edredón; Manta; Botella de cava; Jamonero; Figura de porcelana; Azulejos; Marco de fotos; Reloj de pared; Lámpara; Jarrón; Cuadro; Cerámica de Talavera; Aspiradora; Juego de cuchillos; Centro de mesa
Novi:
1. Juego de café
2. Juego de té
3. Servicio de mesa
4. Cubertería de plata
5. Tetera
6. Thermomix
7. Freidora de aire
8. Microondas
9. Tostadora
10. Exprimidor
11. Hervidor
12. Olla
13. Sartén
14. Cazuelas
15. Olla exprés
16. Cuchillos
17. Jarra
18. Champanera
19. Botellero
20. Decantador
21. Alfombra
22. Albornoces
23. Paño de cocina
24. Plancha
25. Espejo
26. Candelabros
27. Figura de Lladró
28. Porcelana
29. Cerámica de Sargadelos
30. Sargadelos
31. Vista Alegre
32. Bordallo Pinheiro
33. Lote de vinos
34. Botella de vino
35. Cesta gourmet

### K1706_01 – Nombra un cultivo de campos o huertos que se cosecha en verano u otoño en la península ibérica.
Granice: Planta cultivada como alimento o forraje y cosechada en verano u otoño en España, Portugal, Andorra o Gibraltar; no cuentan las plantas silvestres ni las cosechas de primavera o invierno.
Osnovni popis: Maíz; Trigo; Cebada; Avena; Centeno; Arroz; Girasol; Sorgo; Uva; Aceituna; Almendra; Nuez; Castaña; Higo; Granada; Membrillo; Melocotón; Manzana; Pera; Caqui; Patata; Tomate; Melón; Sandía; Calabaza; Remolacha azucarera; Garbanzo; Lenteja; Alfalfa; Algodón; Algarroba; Chufa
Novi:
1. Pimiento
2. Berenjena
3. Calabacín
4. Pepino
5. Judía verde
6. Cebolla
7. Ajo
8. Pimiento de Padrón
9. Zanahoria
10. Espinaca
11. Lechuga
12. Apio
13. Guisante
14. Haba
15. Mijo
16. Lino
17. Comino
18. Perejil
19. Mandarina
20. Naranja
21. Limón
22. Kiwi
23. Níspero
24. Chirimoya
25. Aguacate
26. Mango
27. Avellana
28. Pistacho
29. Cereza
30. Albaricoque
31. Ciruela
32. Lúpulo
33. Azafrán
34. Colza
35. Soja
36. Cacahuete
37. Alubia
38. Boniato
39. Batata
40. Alcachofa
41. Puerro
42. Coliflor
43. Col
44. Cardo
45. Borraja
46. Maíz forrajero
47. Tabaco

### K1801_02 – Nombra clubes de fútbol de otro país en los que jugaron futbolistas famosos de España, Portugal, Andorra o Gibraltar.
Granice: El club debe estar en un país distinto al del jugador. El jugador debe ser de España, Portugal, Andorra o Gibraltar. Solo cuentan clubes, no selecciones.
Osnovni popis: Real Madrid; Manchester United; Juventus; Liverpool; Chelsea; Arsenal; Barcelona; Al-Nassr; Inter de Milán; AC Milan; Manchester City; Bayern de Múnich; Fiorentina; Schalke 04; Inter Miami
Novi:
1. Borussia Dortmund
2. Bayer Leverkusen
3. Wolfsburgo
4. Paris Saint-Germain (PSG)
5. Olympique de Marsella
6. Olympique de Lyon
7. Mónaco
8. Ajax
9. PSV Eindhoven
10. Feyenoord
11. Benfica
12. Sporting CP
13. Oporto
14. Braga
15. Roma
16. Lazio
17. Nápoles
18. Atalanta
19. Everton
20. Tottenham
21. Newcastle
22. Aston Villa
23. West Ham
24. Leicester City
25. Wolverhampton
26. Swansea City
27. Galatasaray
28. Fenerbahçe
29. Beşiktaş
30. Olympiacos
31. Celtic
32. Zenit San Petersburgo
33. Shakhtar Donetsk
34. Dinamo de Kiev
35. Red Bull Salzburgo
36. Al-Hilal
37. Al-Ittihad
38. Al-Ahli
39. Los Angeles FC
40. Los Angeles Galaxy
41. New York City FC
42. Guangzhou Evergrande
43. Vissel Kobe

### K1802_01 – Nombra una competición de fútbol de clubes (liga o copa) que se dispute en España, Portugal, Andorra o Gibraltar.
Granice: Solo ligas y copas nacionales de clubes de estos cuatro países; no cuentan competiciones europeas o mundiales, selecciones ni amistosos.
Osnovni popis: LaLiga; Copa del Rey; Supercopa de España; Segunda División; Primeira Liga; Taça de Portugal; Taça da Liga; Supertaça Cândido de Oliveira; Campeonato de Portugal; Primera Federación; Copa Federación; Primera División de Andorra; Copa Constitució; Gibraltar Premier Division; Rock Cup
Novi:
1. Liga F (Liga Iberdrola)
2. Copa de la Reina
3. Segunda Federación
4. Tercera Federación
5. Segunda División B (Segunda B)
6. Liga Portugal 2 (Segunda Liga)
7. Campeonato Nacional de Seniores
8. Segona Divisió d'Andorra
9. Supercopa d'Andorra
10. Gibraltar Second Division
11. Pepe Reyes Cup
12. Gibraltar Intermediate League
13. Liga BPI

### K1803_02 – Nombra un objeto o elemento físico que se ve en un estadio de fútbol en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta cosas fijas o móviles del recinto (instalaciones, objetos, decoración del estadio); no cuenta personas, jugadores, árbitros ni equipos.
Osnovni popis: Césped; Portería; Marcador; Gradas; Asientos; Banderín de córner; Pantalla gigante; Vallas publicitarias; Focos; Banquillo; Vestuarios; Bufanda; Torniquetes; Túnel de vestuarios; Palcos; Cubierta; Cabina de prensa; Cuadro de sustituciones
Novi:
1. Redes
2. Líneas del campo (Líneas de cal)
3. Círculo central
4. Área
5. Punto de penalti
6. Balón (Pelota)
7. Megafonía (Altavoces)
8. Cámaras de televisión
9. Bandera (Banderas)
10. Pancarta
11. Tifo
12. Monitor del VAR
13. Pantallas LED (Cintas LED)
14. Sala de prensa
15. Zona VIP
16. Tienda del club
17. Aseos (Baños)
18. Bar (Cantina)
19. Torre de iluminación
20. Vomitorio
21. Barandillas
22. Camilla
23. Riego automático (Aspersores)
24. Césped artificial
25. Pizarra táctica
26. Bancos de suplentes
27. Mástil
28. Cabina de comentaristas
29. Escudo del club

### K1805_01 – Nombra un entrenador o director técnico que haya dirigido a un club o a una selección de la región Iberia.
Granice: Solo entrenadores reales de clubes o selecciones que hayan dirigido en la región (ES, PT, AD, GI) o en sus equipos; no cuentan jugadores ni directores deportivos sin banquillo.
Osnovni popis: Pep Guardiola; José Mourinho; Vicente del Bosque; Johan Cruyff; Luis Aragonés; Luis Enrique; Carlo Ancelotti; Rafael Benítez; Diego Simeone; Fabio Capello; Fernando Santos; Carlos Queiroz; Julen Lopetegui; Unai Emery; Jorge Jesus; Bobby Robson; Javier Clemente; Helenio Herrera
Novi:
1. Zinedine Zidane (Zidane)
2. Marcelino García Toral (Marcelino)
3. Ernesto Valverde (Valverde)
4. Xavi Hernández (Xavi)
5. Quique Setién
6. Manuel Pellegrini (Pellegrini)
7. Mauricio Pochettino (Pochettino)
8. Marcelo Bielsa (Bielsa)
9. Louis van Gaal (Van Gaal)
10. Frank Rijkaard (Rijkaard)
11. Bernd Schuster
12. Jupp Heynckes
13. José Antonio Camacho (Camacho)
14. Jorge Valdano
15. Michael Laudrup
16. Ronald Koeman (Koeman)
17. Quique Sánchez Flores
18. Juande Ramos
19. Joaquín Caparrós
20. José Bordalás
21. Imanol Alguacil
22. Jorge Sampaoli
23. Miguel Muñoz
24. Paulo Bento
25. Sérgio Conceição
26. Rúben Amorim
27. Nuno Espírito Santo
28. André Villas-Boas
29. Vítor Pereira
30. Luiz Felipe Scolari (Scolari)
31. Roberto Martínez
32. Béla Guttmann
33. Artur Jorge
34. Marco Silva
35. Jesualdo Ferreira
36. Paulo Fonseca
37. Bruno Lage
38. Rui Vitória
39. Carlos Carvalhal
40. Julio Ribas
41. Koldo Álvarez
42. Gaizka Garitano
43. Pepe Mel
44. José Luis Mendilibar
45. Javi Gracia
46. Vujadin Boškov
47. Radomir Antić

### K1805_02 – Nombra un defensa o centrocampista de fútbol que haya jugado en un club o con una selección de la región Iberia.
Granice: Solo jugadores reales de defensa o mediocampo que hayan jugado en un club o con una selección de la región; no cuentan delanteros, porteros ni entrenadores.
Osnovni popis: Sergio Ramos; Iniesta; Xavi; Carles Puyol; Luka Modrić; Figo; Sergio Busquets; Cesc Fàbregas; Pepe; Fernando Hierro; Ricardo Carvalho; Rúben Dias; Deco; Nacho Fernández; Gaizka Mendieta; Fernando Redondo; Rúi Costa; José Fonte; Bruno Alves; Joan Capdevila; Rafael Márquez; Javier Mascherano
Novi:
1. Marcelo
2. Dani Carvajal (Carvajal)
3. Gerard Piqué (Piqué)
4. Jordi Alba
5. Raphaël Varane (Varane)
6. Casemiro
7. Toni Kroos (Kroos)
8. Xabi Alonso
9. Claude Makélélé
10. Zinedine Zidane (Zidane)
11. Thiago Alcântara (Thiago)
12. Koke
13. Rodri
14. Pedri
15. Gavi
16. Frenkie de Jong
17. Ivan Rakitić
18. Diego Godín (Godín)
19. Gabi
20. Saúl Ñíguez (Saúl)
21. Roberto Carlos
22. Míchel Salgado
23. Ronald Araujo
24. Éder Militão
25. David Alaba
26. Antonio Rüdiger
27. Dani Alves
28. Juanfran
29. Filipe Luís
30. Aymeric Laporte
31. Íñigo Martínez
32. João Cancelo
33. Bernardo Silva
34. Bruno Fernandes
35. João Moutinho
36. Renato Sanches
37. Vitinha
38. William Carvalho
39. Danilo Pereira
40. Maniche
41. Luisão
42. Fábio Coentrão
43. Thomas Partey
44. Mario Suárez
45. Raúl García
46. Miranda
47. Mikel Arteta
48. Michael Essien
49. Clarence Seedorf
50. Sergi Roberto
51. Marc Bartra
52. Dani Parejo
53. Fabián Ruiz
54. Mikel Merino
55. Martín Zubimendi
56. Marcos Senna

### K1806_01 – Nombra un regate o truco con el balón que hacen los futbolistas.
Granice: Movimientos con el balón en los pies que tienen nombre propio, para regatear o engañar al rival; no cuentan posiciones, reglas ni jugadas de equipo.
Osnovni popis: Caño; Elástico; Sombrero; Tijera; Taconazo; Ruleta; Cruyff; Giro de Marsella; Rabona; Vaselina; Chilena; Recorte; Paradinha
Novi:
1. Croqueta (La croqueta)
2. Finta (Amago)
3. Autopase
4. Lambretta
5. Arcoíris (Rainbow flick)
6. Giro de Maradona (Pirueta)
7. Sombrerito
8. Pase de tacón
9. Cola de vaca

### K1901_01 – Nombra un deportista de España o Portugal que haya ganado una medalla olímpica.
Granice: Vale cualquier deporte y cualquier época, siempre que la medalla fuera para España o Portugal. No valen medallas para otro país, ni Paralímpicos. Andorra y Gibraltar no cuentan porque no tienen medallas olímpicas propias.
Osnovni popis: Rafael Nadal; Miguel Induráin; Pau Gasol; Rosa Mota; Carlos Lopes; Fermín Cacho; Nelson Évora; Mireia Belmonte
Novi:
1. Gervasio Deferr
2. Carolina Marín
3. Saúl Craviotto
4. David Cal
5. Theresa Zabell
6. Ruth Beitia
7. Arantxa Sánchez Vicario
8. Conchita Martínez
9. Sergi Bruguera
10. Isabel Fernández
11. Miriam Blasco
12. Almudena Muñoz
13. Joel González
14. Lydia Valentín
15. Gemma Mengual
16. Ona Carbonell
17. Jordi Llopart
18. Joan Lino Martínez
19. Javier Gómez Noya
20. Marc Gasol
21. Ricky Rubio
22. Rudy Fernández
23. Maialen Chourraut
24. Sandra Sánchez
25. Alberto Ginés
26. Marcus Cooper
27. Fernanda Ribeiro
28. Rui Silva
29. Francis Obikwelu
30. Pedro Pichardo
31. Patrícia Mamona
32. Telma Monteiro
33. Jorge Fonseca
34. Nuno Delgado

### K1903_01 – Nombra una prenda o accesorio de ropa que se lleva puesto para hacer deporte.
Granice: Solo prendas o complementos textiles que se llevan puestos al practicar deporte. No cuentan el calzado, los aparatos ni las protecciones rígidas (casco, espinilleras).
Osnovni popis: Camiseta; Pantalón corto; Chándal; Sudadera; Sujetador deportivo; Mallas; Calcetines; Gorra; Maillot de ciclismo; Guantes; Bañador; Chaqueta deportiva; Cortavientos; Forro polar; Culotte; Gorro de natación; Visera; Polo; Calentadores; Mallas de compresión; Cinta para el pelo; Muñequeras; Riñonera; Braga de cuello
Novi:
1. Camiseta térmica
2. Pantalón largo
3. Peto
4. Calcetines de compresión
5. Pantalón de ciclista
6. Traje de neopreno (Neopreno)
7. Cinta para la frente (Banda de sudor)
8. Chubasquero
9. Chaleco
10. Falda de tenis
11. Vestido de tenis
12. Leotardo
13. Kimono (Judogi)
14. Manguitos
15. Tobilleras
16. Bermudas
17. Camiseta sin mangas (Camiseta de tirantes)
18. Pasamontañas
19. Buff
20. Bikini

### K1904_01 – Nombra un lugar donde la gente va a nadar
Granice: Tipos de lugar (por ejemplo piscina o playa); no nombres propios de piscinas, playas, lagos o ríos concretos.
Osnovni popis: piscina; playa; mar; río; lago; embalse; balneario; cala; polideportivo; ría; poza; piscina natural; laguna; albufera; ibón
Novi:
1. piscina municipal
2. piscina comunitaria
3. estanque
4. cascada (salto de agua)
5. presa
6. bahía
7. océano
8. caleta
9. parque acuático
10. playa fluvial
11. arroyo
12. piscina olímpica
