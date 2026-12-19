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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\ciscenje\izlaz_04.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1905_01 – Nombra un jugador o jugadora de baloncesto conocido en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta cualquier jugador o jugadora de baloncesto, de cualquier liga o nacionalidad. No cuentan equipos ni clubes, ni entrenadores.
Osnovni popis: Pau Gasol; Marc Gasol; Ricky Rubio; Rudy Fernández; Juan Carlos Navarro; José Manuel Calderón; Sergio Llull; Nikola Mirotić; Fernando Martín; Luka Dončić; Dražen Petrović; Michael Jordan; Kobe Bryant; LeBron James; Stephen Curry; Larry Bird; Magic Johnson; Kareem Abdul-Jabbar; Shaquille O'Neal; Dirk Nowitzki; Hakeem Olajuwon; Giannis Antetokounmpo; Nikola Jokić; Arvydas Sabonis; Vlade Divac; Jorge Garbajosa; Sergio Rodríguez; Alex Abrines; Willy Hernangómez
Novi:
1. Epi (Juan Antonio San Epifanio)
2. Juan Antonio Corbalán (Corbalán)
3. Felipe Reyes
4. Carlos Jiménez
5. Víctor Claver
6. Serge Ibaka
7. Usman Garuba
8. Santi Aldama
9. Juancho Hernangómez
10. Facundo Campazzo
11. Walter Tavares
12. Fran Vázquez
13. Anna Cruz
14. Laia Palau
15. Amaya Valdemoro
16. Alba Torrens
17. Lucila Pascua
18. Sancho Lyttle
19. Tim Duncan
20. Tony Parker
21. Manu Ginóbili
22. Allen Iverson
23. Wilt Chamberlain
24. Bill Russell
25. Charles Barkley
26. Scottie Pippen
27. Dennis Rodman
28. Kevin Durant
29. Kawhi Leonard
30. Chris Paul
31. Russell Westbrook
32. James Harden
33. Anthony Davis
34. Victor Wembanyama
35. Isiah Thomas
36. Patrick Ewing
37. Kevin Garnett
38. Steve Nash
39. Yao Ming
40. Toni Kukoč
41. Pablo Prigioni
42. Marcelinho Huertas
43. Rudy Gobert
44. Nicolas Batum
45. Luis Scola
46. Andrés Nocioni
47. Dejan Bodiroga
48. Evan Fournier
49. Nando de Colo

### K1906_01 – Nombra un campeón del mundo de motociclismo de velocidad que no sea español ni portugués.
Granice: Cuenta cualquier título mundial de Grand Prix (125, 250, 350 o 500 cc, o MotoGP). No cuentan campeonatos como WSBK ni pilotos sin título mundial, ni pilotos españoles o portugueses.
Osnovni popis: Valentino Rossi; Giacomo Agostini; Mick Doohan; Casey Stoner; Wayne Rainey; Kevin Schwantz; Wayne Gardner; Eddie Lawson; Freddie Spencer; Kenny Roberts; Barry Sheene; Nicky Hayden; Fabio Quartararo; Francesco Bagnaia; Phil Read
Novi:
1. Mike Hailwood
2. Carlo Ubbiali
3. Geoff Duke
4. John Surtees
5. Jarno Saarinen
6. Loris Capirossi
7. Max Biaggi
8. Daijiro Kato
9. Tetsuya Harada
10. Anton Mang
11. Kork Ballington
12. Marco Melandri
13. Andrea Dovizioso
14. Franco Morbidelli
15. Brad Binder
16. Johann Zarco
17. Tom Lüthi
18. Sandro Cortese
19. Gábor Talmácsi
20. Marco Lucchinelli
21. Franco Uncini
22. Kenny Roberts Jr.
23. Enea Bastianini
24. Danny Kent
25. Luigi Taveri
26. Hugh Anderson
27. Jim Redman
28. Walter Villa
29. Fausto Gresini
30. Stefan Dörflinger
31. Haruchika Aoki

### K2001_01 – Nombra un mamífero salvaje pequeño que se pueda ver en jardines o parques de la región.
Granice: Solo mamíferos salvajes pequeños (roedores, insectívoros, quirópteros, carnívoros pequeños, conejos); no aves, no animales domésticos, no mamíferos grandes.
Osnovni popis: Erizo común; Conejo común; Ardilla roja; Gineta; Garduña; Musaraña común; Rata de agua; Topo ibérico; Lirón careto; Ratón de campo; Murciélago enano; Erizo moruno; Comadreja
Novi:
1. Murciélago de herradura
2. Musgaño
3. Rata común (Rata parda)
4. Rata negra
5. Ratón doméstico (Ratón casero)
6. Topillo (Campañol)
7. Turón
8. Tejón
9. Nutria
10. Lirón gris
11. Zorro
12. Gato montés
13. Liebre ibérica
14. Musaraña enana

### K2001_02 – Nombra un pez que viva en libertad en los ríos, lagos o el mar de la región.
Granice: Solo peces que viven de forma salvaje en la naturaleza de la región; peces de acuario y especies criadas solo en piscifactorías no cuentan.
Osnovni popis: Trucha común; Sardina; Boquerón; Merluza; Lubina; Dorada; Carpa; Atún rojo; Salmón; Bacalao; Caballa; Jurel; Lucio; Pez espada; Barbo; Black-bass; Pintarroja; Caballito de mar; Pez luna; Cacho
Novi:
1. Anguila
2. Lamprea
3. Sábalo
4. Tenca
5. Boga
6. Bermejuela
7. Gobio
8. Pardilla
9. Calandino
10. Lisa
11. Mújol
12. Sargo
13. Besugo
14. Rape
15. Rodaballo
16. Lenguado
17. Salmonete
18. Raya
19. Congrio
20. Mero
21. Abadejo
22. Bonito
23. Palometa
24. Pez sable
25. Gallo
26. Breca
27. Dentón
28. Corvina
29. Bacaladilla
30. Tintorera
31. Marrajo
32. Cazón
33. Rosada
34. Cabracho
35. Salema
36. Alosa
37. Esturión
38. Trucha arcoíris
39. Siluro
40. Gambusia
41. Tiburón

### K2003_01 – Nombra un ave que viva de forma habitual en agua dulce (lagos, ríos, lagunas o humedales) en la región.
Granice: Cuentan aves que viven en lagos, ríos, lagunas y humedales de agua dulce, como patos, cisnes, gansos, garzas y otras aves acuáticas. No cuentan aves marinas ni de costa, ni aves que solo pasan por el agua sin depender de ella.
Osnovni popis: Ánade real; Cisne vulgar; Garza real; Focha común; Gallineta; Porrón europeo; Somormujo lavanco; Zampullín común; Martín pescador; Cerceta común; Ánade friso; Cuchara común; Pato colorado; Ánsar común; Martinete; Garza imperial; Calamón común; Avetoro común
Novi:
1. Ánade azulón
2. Silbón europeo
3. Ánade rabudo
4. Cerceta carretona
5. Pato cucharón
6. Porrón moñudo
7. Porrón pardo
8. Garcilla bueyera
9. Garceta común
10. Garceta grande
11. Garcilla cangrejera
12. Avetorillo común
13. Agachadiza común
14. Rascón europeo
15. Cigüeñuela común
16. Avefría europea
17. Andarríos chico
18. Espátula común
19. Morito común
20. Cigüeña negra
21. Cisne negro
22. Zampullín cuellinegro
23. Mirlo acuático
24. Carricero común
25. Águila pescadora
26. Focha cornuda
27. Tarro blanco
28. Ganso del Nilo

### K2003_02 – Nombra un ave de costas o del mar que se vea habitualmente en la región.
Granice: Cuentan aves de costas, playas, estuarios, marismas costeras y mar abierto, como gaviotas, charranes, cormoranes y limícolas. No cuentan aves de agua dulce (lagos, ríos, humedales interiores) ni aves rapaces.
Osnovni popis: Gaviota patiamarilla; Gaviota reidora; Charrán común; Cormorán grande; Flamenco común; Avoceta común; Archibebe común; Ostrero euroasiático; Chorlitejo patinegro; Correlimos común; Zarapito real; Vuelvepiedras; Gaviota sombría; Charrán patinegro; Pardela cenicienta; Alcatraz atlántico; Cormorán moñudo; Págalo pomarino; Pardela balear; Paíño europeo
Novi:
1. Gaviota de Audouin
2. Gaviota cabecinegra
3. Gaviota argéntea
4. Gaviota tridáctila
5. Gaviota enana
6. Charrancito común
7. Pagaza piconegra
8. Negrón común
9. Eider común
10. Alca común
11. Arao común
12. Frailecillo atlántico
13. Págalo grande
14. Págalo parásito
15. Pardela capirotada
16. Pardela mediterránea
17. Pardela sombría
18. Chorlito gris
19. Chorlitejo grande
20. Chorlitejo chico
21. Chorlito dorado
22. Correlimos tridáctilo
23. Correlimos gordo
24. Aguja colinegra
25. Aguja colipinta
26. Zarapito trinador
27. Archibebe claro
28. Archibebe oscuro
29. Andarríos grande
30. Espátula
31. Pelícano

### K2004_01 – Nombra un mono o simio que se pueda ver en un zoo de la región ibérica.
Granice: Cuenta cualquier especie de mono o simio que se exhiba en un zoo de la región. No cuentan lémures, otros animales ni humanos.
Osnovni popis: Chimpancé; Gorila; Orangután; Macaco de Berbería; Babuino; Capuchino; Gibón; Siamang; Mandril; Mono ardilla; Mono araña; Macaco rhesus; Mono aullador; Cercopiteco; Tamarino; Colobo; Mangabey; Narigudo; Macaco japonés
Novi:
1. Macaco de Gibraltar
2. Macaco cangrejero
3. Macaco de cola de cerdo
4. Macaco de cola de león
5. Cercopiteco diana
6. Mono de Brazza
7. Tití
8. Saki
9. Uacarí
10. Mono lanudo
11. Papión sagrado
12. Gelada
13. Langur
14. Bonobo
15. Gorila de llanura occidental
16. Tamarino emperador
17. Tití pigmeo
18. Mono vervet

### K2005_01 – Nombra un escarabajo que se pueda encontrar en España, Portugal, Andorra o Gibraltar.
Granice: Cualquier especie o tipo de escarabajo (coleóptero), también los comunes en jardines y casas. No cuentan otros insectos, como mariposas, moscas o cucarachas, ni las larvas.
Osnovni popis: Mariquita; Escarabajo pelotero; Ciervo volante; Luciérnaga; Escarabajo de la patata; Gorgojo; Escarabajo rinoceronte; Cetonia dorada; Dítisco; Escarabajo tigre; Capricornio
Novi:
1. Escarabajo bombardero
2. Cárabo
3. Escarabajo de la harina (Tenebrio)
4. Escarabajo de la alfombra
5. Carcoma
6. Cantárida
7. Aceitera
8. Escarabajo estercolero
9. Gran capricornio
10. Picudo rojo (Escarabajo rojo de la palmera)
11. Escarabajo enterrador (Necróforo)
12. Mariquita de siete puntos
13. Escarabajo de agua
14. Escarabajo de la corteza (Barrenillo)
15. Pimelia
16. Escarabajo de las ortigas
17. Crisomélido
18. Escarabajo de la madera

### K2006_01 – Nombra una raza de caballo o de poni.
Granice: Vale cualquier raza reconocida de caballo o poni; no valen cruces, tipos genéricos ni nombres de ejemplares concretos.
Osnovni popis: Pura Raza Española; Lusitano; Árabe; Pura Sangre Inglés; Shetland; Poni de Gales; Appaloosa; Cuarto de milla; Frisón; Holsteiner; Haflinger; Islandés; Connemara; Lipizzano; Percherón; Bretón; Pottok; Mallorquín; Garrano; Asturcón; Sorraia
Novi:
1. Hispano-árabe
2. Hispano-bretón
3. Losino
4. Jaca navarra
5. Jaca gallega
6. Menorquín (Pura Raza Menorquina)
7. Marismeño
8. Monchina
9. Burguete
10. Falabella
11. Clydesdale
12. Shire
13. Suffolk Punch
14. Ardenés
15. Hannoveriano
16. Trakehner
17. Oldenburgués
18. Selle français
19. Camargue
20. Fiordo
21. Highland
22. Dartmoor
23. Exmoor
24. New Forest
25. Morgan
26. Mustang
27. Paint
28. Criollo
29. Paso fino
30. Mangalarga
31. Akhal-teke
32. Welsh cob
33. Tinker
34. Mérens
35. Murgese
36. Konik
37. Przewalski
38. Alter Real
39. Warmblood

### K2101_01 – Nombra un árbol frutal que crezca en la península ibérica y dé fruto comestible.
Granice: Cuentan los árboles cuyo fruto se come, también conservado o procesado (p. ej. aceitunas). No cuentan arbustos, frutos de baya ni árboles de frutos secos como almendro, nogal o castaño.
Osnovni popis: manzano; peral; cerezo; guindo; ciruelo; melocotonero; albaricoquero; higuera; olivo; naranjo; limonero; mandarino; granado; membrillero; níspero; algarrobo; caqui; palmera datilera; morera
Novi:
1. azufaifo
2. serbal
3. acerolo
4. madroño
5. pomelo
6. limero
7. cidro
8. aguacate
9. chirimoyo
10. mango
11. guayabo
12. naranjo amargo
13. clementino
14. endrino
15. nectarino
16. paraguayo
17. azarollo
18. kumquat

### K2102_01 – Nombra una planta silvestre que crezca sola en campos de cultivo, cunetas o jardines de la región.
Granice: Solo plantas que aparecen sin haber sido sembradas ni plantadas (malas hierbas y plantas de bordes de caminos). No cuentan cultivos, árboles, arbustos ni flores de jardinería comprada.
Osnovni popis: Amapola; Diente de león; Ortiga; Cardo; Malva; Correhuela; Cerraja; Verdolaga; Mostaza silvestre; Jaramago; Cenizo; Hierba mora
Novi:
1. Margarita
2. Llantén
3. Acedera
4. Cola de caballo
5. Bolsa de pastor
6. Ababol
7. Grama
8. Avena loca
9. Cizaña
10. Cebada loca
11. Colleja
12. Amaranto
13. Lengua de vaca
14. Cardo mariano
15. Achicoria
16. Manzanilla silvestre
17. Rabanillo
18. Mastuerzo
19. Hinojo
20. Zanahoria silvestre
21. Trébol
22. Viborera
23. Borraja
24. Verbena
25. Hierba de San Juan
26. Mercurial
27. Almorejo
28. Pata de gallo

### K2104_01 – Nombra un cactus o una planta suculenta que se cultive en maceta como planta de interior en casa.
Granice: Cuenta cualquier cactus o suculenta (planta de hojas o tallos carnosos que acumula agua) que se tenga en maceta dentro de casa; no cuentan plantas de jardín o de campo que nunca se cultivan en casa.
Osnovni popis: Aloe vera; Lengua de suegra; Kalanchoe; Árbol de jade; Echeveria; Cactus de Navidad; Corona de Cristo; Siempreviva; Haworthia; Aeonium; Mammillaria; Cadena de corazones; Rosario de cuentas; Piedras vivas; Asiento de suegra; Orejas de conejo; Gasteria; Rosa del desierto
Novi:
1. Cactus erizo
2. Cactus barril
3. Chumbera (Opuntia)
4. Crásula (Crassula)
5. Sedum
6. Euforbia
7. Cola de burro
8. Agave
9. Yuca
10. Epífilo
11. Zamioculca
12. Collar de perlas
13. Pachyphytum
14. Cactus San Pedro
15. Cactus del anciano
16. Gymnocalycium
17. Ferocactus
18. Astrophytum
19. Rebutia
20. Echinopsis
21. Hoya

### K2203_01 – Nombra un instrumento de medida que se usa en la región (en casa, en el colegio, en el coche o en un laboratorio).
Granice: Vale cualquier aparato para medir una magnitud (longitud, peso, temperatura, tiempo, presión, velocidad…); no valen las unidades de medida ni las medidas en sí.
Osnovni popis: Termómetro; Báscula; Regla; Cinta métrica; Cronómetro; Reloj; Probeta; Pipeta; Barómetro; Higrómetro; Pluviómetro; Anemómetro; Brújula; Sextante; Velocímetro; Cuentakilómetros; Tensiómetro; Glucómetro; Alcoholímetro; Pie de rey; Manómetro; Multímetro; Voltímetro; Amperímetro; Dinamómetro; Vaso medidor; Sonómetro; Contador Geiger; Podómetro
Novi:
1. Micrómetro
2. Goniómetro (Transportador)
3. Nivel (Nivel de burbuja)
4. Metro (Flexómetro)
5. Taxímetro
6. Tacómetro
7. Altímetro
8. Sismógrafo
9. Osciloscopio
10. Espectrómetro
11. Calorímetro
12. Densímetro
13. Refractómetro
14. Bureta
15. Matraz aforado
16. Pesapersonas
17. Peso de cocina
18. Luxómetro
19. Dosímetro
20. Contador de agua
21. Contador eléctrico
22. Telémetro
23. Teodolito
24. pHmetro
25. Pulsioxímetro
26. Termómetro clínico
27. Reloj de arena
28. Metrónomo
29. Radar de velocidad
30. Medidor de CO2
31. Reloj de sol
32. Cronógrafo
33. Nivel láser
34. Termómetro de cocina

### K2204_01 – Nombra una persona premiada con el Premio Nobel que sea conocida en la península ibérica.
Granice: Solo personas físicas premiadas con el Nobel, de cualquier categoría y país; no cuentan instituciones, otros premios ni personas que solo se conozcan fuera de la región.
Osnovni popis: Albert Einstein; Marie Curie; Santiago Ramón y Cajal; Pablo Neruda; Gabriel García Márquez; Mario Vargas Llosa; José Saramago; Ernest Hemingway; Barack Obama; Nelson Mandela; Martin Luther King; Madre Teresa de Calcuta; Malala Yousafzai; Bob Dylan; Alexander Fleming; Camilo José Cela; Albert Camus; Juan Ramón Jiménez; Winston Churchill; Jacinto Benavente; Vicente Aleixandre; Gabriela Mistral; Severo Ochoa; Iván Pávlov; José Echegaray; António Egas Moniz; Mario Molina
Novi:
1. Max Planck
2. Niels Bohr
3. Rabindranath Tagore
4. Rigoberta Menchú
5. Aung San Suu Kyi
6. Dalai Lama
7. Henry Kissinger
8. Jimmy Carter
9. Al Gore
10. Mijaíl Gorbachov
11. Lech Wałęsa
12. Elie Wiesel
13. Kofi Annan
14. Albert Schweitzer
15. Thomas Mann
16. Hermann Hesse
17. Samuel Beckett
18. Toni Morrison
19. Rudyard Kipling
20. Octavio Paz
21. Miguel Ángel Asturias
22. Jean-Paul Sartre
23. Bertrand Russell
24. Orhan Pamuk
25. Kazuo Ishiguro
26. Doris Lessing
27. Elfriede Jelinek
28. Peter Handke
29. Alice Munro
30. Annie Ernaux
31. Wisława Szymborska
32. Seamus Heaney
33. Naguib Mahfuz
34. Wole Soyinka
35. Paul Dirac
36. Richard Feynman
37. Peter Higgs
38. Erwin Schrödinger
39. Werner Heisenberg
40. Enrico Fermi
41. Wilhelm Röntgen
42. Robert Koch
43. Linus Pauling
44. Francis Crick
45. James Watson
46. Rita Levi-Montalcini
47. Jennifer Doudna
48. Emmanuelle Charpentier
49. Katalin Karikó
50. Muhammad Yunus
51. José Ramos-Horta
52. Carlos Filipe Ximenes Belo
53. Wangari Maathai
54. Willy Brandt
55. Juan Manuel Santos
56. Óscar Arias
57. Adolfo Pérez Esquivel
58. Luis Federico Leloir
59. Bernardo Houssay
60. Ernst Chain
61. Howard Florey
62. Henri Bergson
63. Luigi Pirandello
64. Dario Fo
65. Patrick Modiano
66. Günter Grass
67. Aleksandr Solzhenitsyn
68. Boris Pasternak
69. Elias Canetti
70. Mo Yan
71. Kenzaburō Ōe
72. Yasunari Kawabata

### K2205_02 – Nombra un viento o una tormenta con nombre propio que haya soplado o azotado España o Portugal
Granice: Vientos con nombre regional tradicional y tormentas con nombre oficial que hayan afectado a España o Portugal; no cuentan vientos genéricos como "viento fuerte" ni huracanes de otras cuencas oceánicas
Osnovni popis: Cierzo; Tramontana; Levante; Poniente; Mistral; Siroco; Terral; Solano; Nortada; Galerna; Gloria; Filomena; Xynthia; Klaus; Garbí; Gregal; Lebeche; Ábrego; Leslie
Novi:
1. Bochorno
2. Nordés
3. Embat
4. Migjorn
5. Jaloque
6. Marinada
7. Llebeig
8. Suestada
9. Elsa
10. Fabien
11. Ophelia
12. Herminia
13. Garbino

### K2301_01 – Nombra un partido político que haya tenido diputados en el Congreso, la Asamblea de la República, el Consell General de Andorra o el Parlamento de Gibraltar.
Granice: Cuentan partidos actuales o históricos con escaños nacionales de España, Portugal, Andorra o Gibraltar. No cuentan coaliciones, sindicatos ni partidos sin escaños.
Osnovni popis: PSOE; PP; Vox; Podemos; Ciudadanos; IU; PCE; ERC; Junts; PNV; BNG; UPyD; UCD; AP; CDS; PS; PSD; CDS-PP; PCP; BE; Chega; Iniciativa Liberal; Livre; PAN; Democràcia Andorrana; Partit Socialdemòcrata; GSLP; GSD
Novi:
1. Convergència Democràtica de Catalunya (CDC)
2. Unió Democràtica de Catalunya (UDC)
3. Coalición Canaria (CC)
4. UPN (Unión del Pueblo Navarro)
5. Foro Asturias
6. Eusko Alkartasuna (EA)
7. Aralar
8. Partido Aragonés (PAR)
9. Chunta Aragonesista (CHA)
10. Partido Andalucista (PA)
11. Unión Valenciana (UV)
12. Nueva Canarias (NC)
13. Teruel Existe
14. Partido Regionalista de Cantabria (PRC)
15. Iniciativa per Catalunya Verds (ICV)
16. PSC (Partit dels Socialistes de Catalunya)
17. CUP (Candidatura d'Unitat Popular)
18. Herri Batasuna (HB)
19. Euskadiko Ezkerra (EE)
20. PSUC
21. Fuerza Nueva
22. CEDA
23. Falange Española
24. Comunión Tradicionalista
25. Partido Socialista Popular (PSP)
26. Más País
27. Partido Renovador Democrático (PRD)
28. Partido Ecologista Os Verdes (PEV)
29. Partido Popular Monárquico (PPM)
30. UDP
31. Coalició Reformista
32. Unió Laurediana
33. Liberals d'Andorra
34. Andorra Endavant
35. Concòrdia
36. Ciutadans Compromesos
37. Segle XXI
38. Partit Liberal d'Andorra (PLA)
39. Gibraltar Liberal Party
40. Integration with Britain Movement
41. AACR (Association for the Advancement of Civil Rights)
42. Gibraltar Labour Party
43. Progressive Democratic Party

### K2302_01 – Nombra una guerra o batalla con nombre propio que se libró en Andorra, España, Gibraltar o Portugal, o que afectó directamente a estos territorios.
Granice: Cuentan guerras y batallas con nombre propio que tuvieron lugar en Andorra, España, Gibraltar o Portugal, o que les afectaron directamente (también en el mar cercano o en ultramar). No cuentan combates sin nombre ni conflictos de otros países sin afectación directa de la región.
Osnovni popis: Guerra de la Independencia; Guerra Civil Española; Batalla de Trafalgar; Guerra de Sucesión Española; Reconquista; Batalla de Covadonga; Batalla de Las Navas de Tolosa; Batalla del Ebro; Gran Asedio de Gibraltar; Sitios de Zaragoza; Guerras Carlistas; Batalla de Aljubarrota; Batalla de Bailén; Batalla de Vitoria; Batalla de Salamanca; Guerra de Restauración portuguesa; Guerra Hispano-Estadounidense; Batalla de Ourique; Batalla de Brunete; Batalla del Jarama; Batalla de Teruel; Batalla de Almansa; Guerra de Numancia; Segunda Guerra Púnica; Batalla de Alcazarquivir; Guerra de las Naranjas; Batalla de Guadalete; Batalla de Toro; Batalla de Nájera; Guerras Cántabras; Batalla de Guadalajara; Batalla de Cabo de San Vicente; Batalla de Albuera; Batalla de Alarcos; Batalla de Montes Claros; Guerra de la Convención; Guerras Liberales portuguesas; Sitio de Gerona
Novi:
1. Batalla de Lepanto
2. Armada Invencible (Armada Española)
3. Revuelta Comunera (Batalla de Villalar)
4. Guerra de Granada
5. Batalla del Salado
6. Batalla de Roncesvalles
7. Batalla de Zalaca (Batalla de Sagrajas)
8. Batalla de Uclés
9. Guerra del Rif
10. Desastre de Annual (Batalla de Annual)
11. Guerra de África
12. Guerra de Cuba
13. Guerra de Flandes
14. Batalla de Vimeiro
15. Batalla de Buçaco (Batalla del Bussaco)
16. Batalla de Talavera
17. Batalla de Ocaña
18. Batalla de Arapiles
19. Líneas de Torres Vedras
20. Batalla de Fuentes de Oñoro
21. Batalla de Somosierra
22. Batalla de Tudela
23. Batalla de Tamames
24. Sitio de Badajoz
25. Sitio de Cádiz
26. Batalla de Chiclana (Batalla de La Barrosa)
27. Batalla de Belchite
28. Batalla de Madrid (Defensa de Madrid)
29. Batalla de Santander
30. Batalla de Bilbao
31. Bombardeo de Guernica
32. Asedio del Alcázar de Toledo
33. Asedio de Oviedo
34. Guerra dels Segadors (Guerra de los Segadores)
35. Batalla de Rande (Batalla de Vigo)
36. Batalla de Brihuega
37. Batalla de Villaviciosa
38. Sitio de Barcelona
39. Batalla de Clavijo
40. Batalla de Munda
41. Sitio de Numancia

### K2303_01 – Nombra un puesto de trabajo pagado por el Estado, una región o un municipio.
Granice: Profesión u oficio remunerado por una administración pública (de España, Portugal, Andorra o Gibraltar); no cuentan empresas privadas, ministerios ni instituciones concretas.
Osnovni popis: Policía; Bombero; Guardia civil; Maestro de escuela pública; Profesor de instituto público; Médico de centro de salud; Enfermero del sistema público de salud; Juez; Fiscal; Militar; Diplomático; Barrendero; Socorrista municipal; Aduanero; Inspector de Hacienda; Controlador aéreo; Bibliotecario; Trabajador social; Jardinero municipal; Conserje de colegio público; Sepulturero municipal; Inspector de pesas y medidas; Secretario judicial
Novi:
1. Cartero
2. Funcionario
3. Profesor universitario
4. Policía local (Policía municipal)
5. Mosso d'Esquadra
6. Ertzaintza
7. Bombero forestal
8. Agente forestal
9. Guardacostas
10. Ministro
11. Alcalde
12. Concejal
13. Diputado
14. Senador
15. Secretario de ayuntamiento
16. Interventor
17. Funcionario de prisiones
18. Celador
19. Auxiliar administrativo
20. Archivero
21. Médico forense
22. Inspector de trabajo
23. Orientador escolar
24. Guía de museo
25. Conductor de autobús municipal
26. Peón de carreteras
27. Arquitecto municipal
28. Educador social
29. Ordenanza
30. Juez de paz
31. Cónsul
32. Auxiliar de enfermería
33. Matrona
34. Técnico de emergencias sanitarias
35. Psicólogo
36. Operador del 112

### K2304_01 – Nombra una persona (no monarca) que impulsó un gran cambio político o social en España, Portugal, Andorra o Gibraltar.
Granice: Cuentan reformadores, revolucionarios, políticos y pensadores que cambiaron leyes, el sistema político o la sociedad. No cuentan monarcas ni personas que solo escribieron sin influir en el cambio.
Osnovni popis: Marqués de Pombal; Adolfo Suárez; Mário Soares; Manuel Azaña; Pablo Iglesias; Juan Prim; Bartolomé de las Casas; Gaspar Melchor de Jovellanos; Juan Álvarez Mendizábal; Rafael del Riego; Emilio Castelar; Francisco Giner de los Ríos; Joaquín Costa; Francisco Ferrer i Guardia; Francisco Largo Caballero; Afonso Costa; Sá da Bandeira; Otelo Saraiva de Carvalho; Alexandre Herculano; Pi i Margall; Julián Besteiro; Manuel de Arriaga; Álvaro Cunhal
Novi:
1. Indalecio Prieto
2. Felipe González
3. Santiago Carrillo
4. Dolores Ibárruri (La Pasionaria)
5. Clara Campoamor
6. Victoria Kent
7. Concepción Arenal
8. Francisco Franco
9. Miguel Primo de Rivera
10. Niceto Alcalá-Zamora
11. Francesc Macià
12. Lluís Companys
13. Josep Tarradellas
14. Manuel Fraga
15. José Luis Rodríguez Zapatero
16. Pedro Sánchez
17. Jordi Pujol
18. Blas Infante
19. Sabino Arana
20. Práxedes Mateo Sagasta
21. Antonio Cánovas del Castillo
22. José Canalejas
23. Manuel Godoy
24. Conde de Floridablanca
25. Conde de Aranda
26. Conde-Duque de Olivares
27. Pedro Rodríguez de Campomanes
28. Marqués de la Ensenada
29. António de Oliveira Salazar (Salazar)
30. Marcelo Caetano
31. Francisco Sá Carneiro
32. Mouzinho da Silveira
33. António de Spínola
34. António Ramalho Eanes (Ramalho Eanes)
35. Aníbal Cavaco Silva (Cavaco Silva)
36. António Costa
37. Humberto Delgado
38. Joshua Hassan
39. Òscar Ribas Reig
40. Marc Forné
41. Antoni Martí
42. Xavier Espot
43. Pablo Iglesias Turrión

### K2305_01 – Nombra una divinidad de una mitología antigua (griega, romana, nórdica, egipcia, celta u otra)
Granice: Dioses y diosas de culturas antiguas, también de pueblos de la península (p. ej. ibéricos o lusitanos); no héroes, semidioses ni dioses de religiones actuales
Osnovni popis: Zeus; Júpiter; Hera; Juno; Atenea; Minerva; Afrodita; Venus; Apolo; Ares; Marte; Poseidón; Neptuno; Hades; Plutón; Hermes; Mercurio; Artemisa; Diana; Dioniso; Baco; Hefesto; Vulcano; Deméter; Ceres; Perséfone; Proserpina; Eros; Cupido; Hécate; Cronos; Saturno; Urano; Odín; Thor; Freyja; Loki; Frigg; Balder; Ra; Isis; Osiris; Horus; Anubis; Set; Thot; Hathor; Bastet; Ptah; Amón; Endovélico; Ataecina
Novi:
1. Rea
2. Gaia
3. Tetis
4. Helios
5. Selene
6. Eos
7. Pan
8. Hipnos
9. Tánatos
10. Némesis
11. Niké
12. Hebe
13. Iris
14. Asclepio (Esculapio)
15. Hestia
16. Vesta
17. Aurora
18. Flora
19. Fauno
20. Jano
21. Belona
22. Fortuna
23. Tyr
24. Heimdall
25. Njörd
26. Bragi
27. Sif
28. Frey (Freyr)
29. Hel
30. Aegir
31. Nut
32. Geb
33. Shu
34. Tefnut
35. Sekhmet
36. Neftis
37. Sobek
38. Maat
39. Atón
40. Tauret
41. Ahura Mazda
42. Mitra
43. Marduk
44. Ishtar (Inanna)
45. Enlil
46. Enki
47. Baal
48. Astarté
49. Tanit
50. Melqart
51. Baal Hammón
52. Lug (Lugus)
53. Dagda
54. Morrigan
55. Cernunnos
56. Belenos
57. Taranis
58. Teutates
59. Epona
60. Quetzalcóatl
61. Huitzilopochtli
62. Tláloc
63. Inti
64. Viracocha
65. Pachamama
66. Amaterasu
67. Susanoo
68. Izanagi
69. Izanami
70. Nabia
71. Bandua
72. Reve
73. Cosus
74. Trebaruna

### K2305_02 – Nombra un objeto que se haya hallado en excavaciones arqueológicas de la península ibérica
Granice: Objetos muebles encontrados en excavaciones (cerámica, monedas, herramientas, armas, joyas); no edificios, yacimientos ni restos humanos
Osnovni popis: Ánfora; Denario; Sestercio; Fíbula; Falcata; Terra sigillata; Cerámica campaniense; Hacha de sílex; Punta de flecha; Punta de lanza; Pesa de telar; Vaso campaniforme; Moneda de bronce; Lucerna; Kalathos; Torques; Dado; Espejo de bronce; Cuchillo de sílex; Estatuilla
Novi:
1. Fusayola
2. Cuenco
3. Vasija
4. Olla
5. Cántaro
6. Hacha de bronce
7. Espada
8. Daga (Puñal)
9. Espada de antenas
10. Escudo
11. Casco
12. Gladio
13. Lanza
14. Anillo
15. Pulsera (Brazalete)
16. Pendiente
17. Diadema
18. Estela
19. Lápida
20. Ara
21. Lingote
22. Molino (Molino barquiforme)
23. Mortero
24. Hoz
25. Punzón
26. Aguja de hueso
27. Peine de hueso
28. Dedal
29. Anzuelo
30. Llave
31. Ungüentario
32. Tésera de hospitalidad
33. Ídolo oculado
34. Ídolo placa
35. Cuenta de collar
36. Ostracon
37. Dama de Elche
38. Dama de Baza
39. Bronce de Botorrita
40. Tesoro del Carambolo
41. Tesoro de Guarrazar
42. Bicha de Balazote
43. Urna (Urna cineraria)
44. Plato
45. Jarra

### K2306_01 – Nombra juguetes, juegos o modas infantiles que triunfaron en España, Portugal, Andorra o Gibraltar desde 1960.
Granice: Cuentan los juguetes, juegos y modas infantiles conocidos en varios países de la región desde 1960; no cuentan los de otras épocas ni los productos solo para adultos.
Osnovni popis: Cubo de Rubik; Cromos Panini; Barbie; Lego; Playmobil; Scalextric; Hot Wheels; Peonza; Hula hoop; Pokémon; Tamagotchi; Chapas
Novi:
1. Monopoly
2. Cluedo
3. Trivial Pursuit
4. Game Boy
5. Furby
6. Beyblade
7. Tazos
8. Yo-yo
9. Action Man
10. He-Man
11. Transformers
12. My Little Pony
13. Tortugas Ninja
14. Simón
15. Fidget spinner
16. Slime
17. Rainbow Loom
18. Polly Pocket
19. Baby Born
20. Bratz
21. Monster High
22. Meccano
23. Tetris
24. Tonka
25. Pin y Pon
26. Yu-Gi-Oh!
27. Hello Kitty
28. Superbola
29. Pogs
30. Care Bears
31. Sylvanian Families
32. Nintendo
33. Pulseras de goma
34. LOL Surprise
35. Comecocos (Pac-Man)
36. Twister
37. Jenga
38. Uno
39. Pictionary
40. Spirograph
41. Atari

### K2306_02 – Nombra series de televisión conocidas en varios países de la región desde 1960.
Granice: Cuentan series de ficción, dibujos animados o anime emitidas en al menos dos países de la región desde 1960; no cuentan películas, concursos ni programas de noticias.
Osnovni popis: Los Simpson; Dallas; Falcon Crest; Friends; Juego de tronos; Star Trek; Bonanza; El equipo A; Expediente X; Barrio Sésamo; Los Pitufos; Dragon Ball; Mazinger Z
Novi:
1. Dinastía
2. Magnum
3. Los vigilantes de la playa (Baywatch)
4. Colombo
5. Los Ángeles de Charlie
6. Kojak
7. Starsky y Hutch
8. MacGyver
9. Cheers
10. La casa de la pradera
11. Dr. House (House)
12. Perdidos (Lost)
13. Prison Break
14. Los Soprano
15. Breaking Bad
16. The Walking Dead
17. Stranger Things
18. Doctor Who
19. Anatomía de Grey
20. CSI
21. Urgencias
22. Sensación de vivir (Beverly Hills 90210)
23. Salvados por la campana
24. Padre de familia (Family Guy)
25. South Park
26. Bob Esponja
27. Tom y Jerry
28. Los Picapiedra
29. Los Jetson
30. Scooby-Doo
31. Oliver y Benji (Campeones)
32. Sailor Moon
33. Pokémon
34. Naruto
35. Doraemon
36. Shin Chan
37. One Piece
38. Los Caballeros del Zodiaco
39. Candy Candy
40. Heidi
41. Peppa Pig
42. Dora la exploradora
43. Los Teletubbies
44. La abeja Maya
45. Willy Fog
46. David el gnomo
47. Inspector Gadget
48. El coche fantástico
49. Twin Peaks
50. Mad Men
51. Seinfeld
52. Hawai 5-0
53. Pippi Calzaslargas
54. Gossip Girl
55. The Big Bang Theory
56. La casa de papel
57. Black Mirror

### K2401_01 – Nombra un filósofo o ensayista conocido en la península ibérica.
Granice: Filósofos y ensayistas de cualquier época y país. No cuentan poetas ni novelistas, salvo que también sean conocidos como filósofos.
Osnovni popis: Platón; Aristóteles; Sócrates; Séneca; Marco Aurelio; Averroes; Maimónides; Ramon Llull; René Descartes; David Hume; John Locke; Jean-Jacques Rousseau; Voltaire; Michel de Montaigne; Blaise Pascal; Baruch Spinoza; Immanuel Kant; Georg Wilhelm Friedrich Hegel; Friedrich Nietzsche; Karl Marx; Søren Kierkegaard; Martin Heidegger; Ludwig Wittgenstein; Jean-Paul Sartre; Albert Camus; Simone de Beauvoir; Bertrand Russell; Miguel de Unamuno; José Ortega y Gasset; María Zambrano; Fernando Savater
Novi:
1. Epicuro
2. Heráclito
3. Parménides
4. Pitágoras
5. Diógenes
6. Epicteto
7. Cicerón
8. Plotino
9. Agustín de Hipona (San Agustín)
10. Tomás de Aquino
11. Guillermo de Ockham
12. Avicena
13. Ibn Hazm
14. Ibn Arabi
15. Ibn Jaldún
16. Francisco Suárez
17. Francisco de Vitoria
18. Juan Luis Vives
19. Erasmo de Róterdam
20. Nicolás Maquiavelo
21. Tomás Moro
22. Thomas Hobbes
23. Francis Bacon
24. Gottfried Wilhelm Leibniz
25. Adam Smith
26. Montesquieu
27. Denis Diderot
28. Arthur Schopenhauer
29. John Stuart Mill
30. Auguste Comte
31. Edmund Husserl
32. Hannah Arendt
33. Michel Foucault
34. Jacques Derrida
35. Gilles Deleuze
36. Theodor Adorno
37. Jürgen Habermas
38. Herbert Marcuse
39. Walter Benjamin
40. Zygmunt Bauman
41. Byung-Chul Han
42. Slavoj Žižek
43. Noam Chomsky
44. Peter Singer
45. Michael Sandel
46. Martha Nussbaum
47. Judith Butler
48. Simone Weil
49. Emil Cioran
50. Julián Marías
51. Xavier Zubiri
52. Eugenio d'Ors
53. Adela Cortina
54. Javier Gomá
55. Eduardo Galeano
56. Eduardo Lourenço
57. Agostinho da Silva
58. Boaventura de Sousa Santos
59. Michel Onfray
60. Giordano Bruno
61. Baltasar Gracián
62. Gregorio Marañón
63. Gustavo Bueno
64. José Antonio Marina
65. Emilio Lledó
66. Eugenio Trías
67. Ramón Gómez de la Serna

### K2401_02 – Nombra un poeta conocido en la península ibérica.
Granice: Poetas de cualquier época y país. No cuentan dramaturgos ni novelistas que no sean conocidos sobre todo como poetas.
Osnovni popis: Federico García Lorca; Antonio Machado; Pablo Neruda; Fernando Pessoa; Gustavo Adolfo Bécquer; Jorge Luis Borges; Dante Alighieri; Homero; Juan Ramón Jiménez; Miguel Hernández; Francesco Petrarca; Luís de Camões; Charles Baudelaire; Arthur Rimbaud; Walt Whitman; Emily Dickinson; Gabriela Mistral; Rubén Darío; Francisco de Quevedo; San Juan de la Cruz; Virgilio; Johann Wolfgang von Goethe; Luis de Góngora; Garcilaso de la Vega; Rainer Maria Rilke; Octavio Paz; Rosalía de Castro; Luis Cernuda; Vicente Aleixandre; Gloria Fuertes; Ausiàs March; Eugénio de Andrade
Novi:
1. Fray Luis de León
2. Jorge Manrique
3. Rafael Alberti
4. Jorge Guillén
5. Pedro Salinas
6. Dámaso Alonso
7. Gerardo Diego
8. Blas de Otero
9. Gabriel Celaya
10. José Hierro
11. Ángel González
12. José Ángel Valente
13. Antonio Gamoneda
14. Joan Margarit
15. Jaime Gil de Biedma
16. Salvador Espriu
17. Joan Maragall
18. Josep Carner
19. Vicent Andrés Estellés
20. Miquel Martí i Pol
21. Florbela Espanca
22. Sophia de Mello Breyner
23. Cesário Verde
24. Mário de Sá-Carneiro
25. Álvaro de Campos
26. Miguel Torga
27. Herberto Helder
28. Camilo Pessanha
29. António Gedeão
30. Manuel Alegre
31. Ruy Belo
32. Alberto Caeiro
33. Ricardo Reis
34. Bocage
35. Gonzalo de Berceo
36. Arcipreste de Hita
37. Santa Teresa de Jesús
38. Sor Juana Inés de la Cruz
39. Nicanor Parra
40. César Vallejo
41. Mario Benedetti
42. Ernesto Cardenal
43. Pere Gimferrer
44. Luis García Montero
45. Elvira Sastre
46. Benjamín Prado
47. Ezra Pound
48. T. S. Eliot
49. Lord Byron
50. William Blake
51. John Keats
52. Percy Shelley
53. William Wordsworth
54. Paul Verlaine
55. Stéphane Mallarmé
56. Victor Hugo
57. Guillaume Apollinaire
58. Giacomo Leopardi
59. Giuseppe Ungaretti
60. Eugenio Montale
61. Safo
62. Horacio
63. Ovidio
64. Catulo
65. Marcial
66. Omar Jayyam
67. Rumi
68. Rabindranath Tagore
69. Carlos Drummond de Andrade
70. Vinicius de Moraes
71. Alfonsina Storni
72. Alejandra Pizarnik
73. Juan Gelman
74. José Martí
75. Nicolás Guillén
76. Manuel Machado
77. José de Espronceda
78. Luis Rosales
79. Leopoldo Panero
80. Dionisio Ridruejo
81. Ángela Figuera

### K2402_01 – Nombra gestos con la mano o el cuerpo que se usan a diario en la península ibérica y que tienen un significado claro
Granice: Solo gestos con las manos o el cuerpo de la vida cotidiana; no lengua de signos, no gestos deportivos ni de árbitros y no insultos groseros
Osnovni popis: Pulgar hacia arriba; Encogerse de hombros; Dedo índice sobre los labios; Dar dos besos; Saludar con la mano; Dedos en V; Cruzar los dedos; Tocarse la sien con el dedo índice; Parar con la palma abierta; Frotar el pulgar con los dedos; Hacer señas con el dedo índice; Tocar madera; Apuntar con los labios; Tocarse la nariz
Novi:
1. Hacer la señal de la cruz (Santiguarse)
2. Asentir con la cabeza
3. Negar con la cabeza
4. Levantar las cejas
5. Guiñar un ojo
6. Chocar los cinco
7. Apretón de manos
8. Abrazo
9. Palmada en la espalda
10. Pulgar hacia abajo
11. Chocar los puños
12. Hacer comillas con los dedos
13. Taparse la nariz
14. Cruzar los brazos
15. Llevarse la mano al pecho
16. Palmada en la frente
17. Chasquear los dedos
18. Aplaudir
19. Hacer el gesto de llamar por teléfono
20. Señalar con el dedo
21. Despedirse con la mano
22. Levantar la mano para pedir turno
23. Saludo militar
24. Soplar un beso
25. Pedir la cuenta escribiendo en el aire
26. Gesto de OK
27. Rascarse la cabeza
28. Dar un codazo
29. Mano en la cintura

### K2403_01 – Nombra un tipo de libro o publicación (p. ej. atlas, libro de cocina, enciclopedia, cómic)
Granice: Solo la clase o tipo de publicación impresa, no un título concreto ni un autor; no vale una categoría de tema sin formato propio (p. ej. «historia»)
Osnovni popis: Atlas; Libro de cocina; Enciclopedia; Cómic; Novela; Diccionario; Revista; Periódico; Libro de texto; Poemario; Guía de viaje; Manual; Biografía; Autobiografía; Ensayo; Libro de cuentos; Libro infantil; Diario personal; Catálogo; Antología; Anuario; Almanaque; Novela gráfica; Agenda; Libro de bolsillo; Libro de ejercicios; Libro de pasatiempos; Guía telefónica
Novi:
1. Álbum de fotos
2. Álbum de cromos
3. Libro de arte
4. Manga
5. Fotonovela
6. Libro de fotografía
7. Folleto
8. Cuaderno (Libreta)
9. Calendario
10. Tratado
11. Libro de viajes
12. Libro de familia
13. Libro de visitas
14. Misal
15. Biblia
16. Breviario
17. Catecismo
18. Cancionero
19. Libro de partituras
20. Libro de chistes
21. Libro de colorear
22. Libro de adivinanzas
23. Libro pop-up
24. Fanzine
25. Boletín
26. Gaceta
27. Tesis
28. Revista científica
29. Boletín oficial
30. Código
31. Guía de campo
32. Guía de restaurantes
33. Cartilla
34. Cuaderno de dibujo
35. Bestiario
36. Herbario
37. Libro de oraciones
38. Mapa

### K2403_02 – Nombra un libro (novela u obra literaria) que se haya llevado al cine
Granice: Solo el título del libro, no el título de la película; la obra debe haber tenido una adaptación cinematográfica conocida
Osnovni popis: El señor de los anillos; Harry Potter y la piedra filosofal; Los juegos del hambre; Crepúsculo; Cincuenta sombras de Grey; El padrino; Jurassic Park; Drácula; Frankenstein; Los miserables; El nombre de la rosa; El silencio de los corderos; Matar a un ruiseñor; Lo que el viento se llevó; Orgullo y prejuicio; Alicia en el país de las maravillas; Charlie y la fábrica de chocolate; Peter Pan; Heidi; Mary Poppins; El león, la bruja y el armario; Robinson Crusoe; La isla del tesoro; Pinocho; Canción de Navidad; Doctor Zhivago; La vida de Pi; Misery; Carrie; Trainspotting; Ardiente paciencia; Ensayo sobre la ceguera; Psicosis; Marcelino pan y vino; La colmena
Novi:
1. Don Quijote de la Mancha (Don Quijote)
2. El código Da Vinci
3. Ángeles y demonios
4. Los santos inocentes
5. La Regenta
6. Fortunata y Jacinta
7. Soldados de Salamina
8. El capitán Alatriste
9. Las cenizas de Ángela
10. Cumbres borrascosas
11. Jane Eyre
12. Oliver Twist
13. El conde de Montecristo
14. Los tres mosqueteros
15. Moby Dick
16. El gran Gatsby
17. 1984
18. Fahrenheit 451
19. Lolita
20. El resplandor
21. Eso (It)
22. El hobbit
23. El perfume
24. El principito
25. Memorias de África
26. El mago de Oz
27. Tarzán de los monos
28. Ben-Hur
29. Ana Karenina
30. La guerra de los mundos
31. Los viajes de Gulliver
32. El retrato de Dorian Gray
33. Sentido y sensibilidad
34. Los hombres que no amaban a las mujeres (Millennium)
35. El lector
36. La lista de Schindler
37. El amor en los tiempos del cólera
38. La casa de los espíritus
39. Como agua para chocolate
40. Memorias de una geisha
41. Percy Jackson y el ladrón del rayo
42. Divergente
43. El corredor del laberinto
44. El libro de la selva
45. Bambi
46. Los pilares de la Tierra
47. Quo Vadis
48. Los renglones torcidos de Dios
49. El médico
50. Los Maias
51. El crimen del padre Amaro
52. Tristana
53. La familia de Pascual Duarte
54. Rebeca
55. Guerra y paz
56. Cyrano de Bergerac
57. El diario de Ana Frank
58. Forrest Gump
59. Cadena perpetua
60. La milla verde
61. Gomorra
62. Los puentes de Madison
63. Mujercitas
64. El diablo viste de Prada
65. Desayuno en Tiffany's
66. Romeo y Julieta
67. Hamlet

### K2404_01 – Nombra una tecla o un signo impreso en los teclados de uso habitual en España, Portugal, Andorra o Gibraltar.
Granice: Cuentan teclas, letras especiales y signos que están impresos en el teclado; no valen atajos de teclado, nombres de programas ni funciones del ordenador.
Osnovni popis: Ñ; Ç; #; ª; º; _; +; Intro; Mayús; Tab; Esc; Ctrl; Alt; Alt Gr; Supr; Retroceso; Espacio; Bloq Mayús; Bloq Despl; Impr Pant; Inicio; Fin; Re Pág; Av Pág; Tecla Windows
Novi:
1. Arroba (@)
2. Bloq Num (Num Lock)
3. Pausa
4. Insert (Ins)
5. Flechas
6. Teclas de función (F1; F12)
7. Menú contextual
8. Fn
9. Pet Sis

### K2406_01 – Nombra una creencia o un objeto de buena o mala suerte que se conozca en la región ibérica (España, Portugal, Andorra, Gibraltar).
Granice: Creencias y objetos ligados a la suerte o a la mala suerte, conocidos en varios países de la región; no refranes ni dichos.
Osnovni popis: Herradura; Trébol de cuatro hojas; Gato negro; Viernes 13; Romper un espejo; Cruzar los dedos; Mal de ojo; Pata de conejo; Tocar madera; Pasar por debajo de una escalera; Mano de Fátima; Figa; Tirar sal por encima del hombro; Oír cantar a la lechuza; Azabache
Novi:
1. Derramar la sal (Sal derramada)
2. Número 13 (Trece)
3. Paraguas abierto dentro de casa
4. Doce uvas de Nochevieja (Las uvas)
5. Ropa interior roja en Nochevieja
6. Moneda en el zapato
7. Anillo en la copa de cava
8. Lentejas en Año Nuevo
9. Mariquita
10. Estrella fugaz (Pedir un deseo)
11. Soplar las velas y pedir un deseo
12. Pisar caca de perro con el pie izquierdo
13. Urraca
14. Cuervo
15. Moneda en la fuente
16. Poner el pan boca abajo
17. Saltar la hoguera de San Juan
18. Ajo
19. Amuleto
20. Mantel al revés
21. Rama de romero
22. Salir de casa con el pie derecho
23. Sombrero sobre la cama
24. Cuchillo cruzado
