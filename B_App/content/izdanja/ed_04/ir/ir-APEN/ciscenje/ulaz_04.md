# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga APEN

Igra: Interrail liga APEN – igrači iz regije (IT, CH (Tessin), MT, SM, VA); odgovori na talijanskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na talijanskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\ciscenje\izlaz_04.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1906_01 – Cita un pilota di motociclismo su strada o in pista.
Granice: Pilota reale che corre o ha corso in gare di moto su strada o in pista (MotoGP, Superbike, Moto2, Moto3 ecc.); non conta il motocross né altri sport.
Osnovni popis: Valentino Rossi; Giacomo Agostini; Marco Simoncelli; Francesco Bagnaia; Max Biaggi; Loris Capirossi; Andrea Dovizioso; Marco Melandri; Andrea Iannone; Franco Morbidelli; Luca Marini; Fausto Gresini; Andrea Locatelli; Michele Pirro; Walter Villa; Thomas Lüthi; Dominique Aegerter; Carlo Ubbiali
Novi:
1. Mick Doohan
2. Kevin Schwantz
3. Wayne Rainey
4. Eddie Lawson
5. Freddie Spencer
6. Kenny Roberts
7. Barry Sheene
8. Mike Hailwood
9. Phil Read
10. Jarno Saarinen
11. Ángel Nieto
12. Casey Stoner
13. Jorge Lorenzo
14. Marc Márquez
15. Álex Márquez
16. Dani Pedrosa
17. Nicky Hayden
18. Colin Edwards
19. Troy Bayliss
20. Carl Fogarty
21. Jonathan Rea
22. Toprak Razgatlıoğlu
23. Tom Sykes
24. Chaz Davies
25. Fabio Quartararo
26. Joan Mir
27. Maverick Viñales
28. Jack Miller
29. Brad Binder
30. Jorge Martín
31. Enea Bastianini
32. Marco Bezzecchi
33. Fabio Di Giannantonio
34. Aleix Espargaró
35. Pol Espargaró
36. Johann Zarco
37. Alex Rins
38. Luca Cadalora
39. Pier Paolo Bianchi
40. Stefano Perugini
41. Roberto Locatelli
42. Manuel Poggiali
43. Alex De Angelis
44. Mattia Pasini
45. Alessandro Gramigni
46. Loris Reggiani
47. Franco Uncini
48. Marco Lucchinelli
49. Virginio Ferrari
50. Mario Lega
51. Jesko Raffin
52. Randy Krummenacher
53. Danilo Petrucci
54. Romano Fenati
55. Niccolò Antonelli
56. Andrea Migno
57. Celestino Vietti
58. Dennis Foggia
59. Nicolò Bulega
60. Lorenzo Savadori
61. Michel Fabrizio
62. Tarquinio Provini
63. Renzo Pasolini
64. Umberto Masetti
65. Libero Liberati
66. Nello Pagani
67. Stefano Manzi
68. Lorenzo Baldassarri
69. Mattia Casadei
70. Gilberto Parlotti

### K2001_01 – Cita un pesce selvatico che vive in fiumi, laghi o mare in Italia, Svizzera o Malta.
Granice: Solo pesci che vivono allo stato selvatico; pesci d'acquario non contano.
Osnovni popis: Trota; Carpa; Anguilla; Acciuga; Sardina; Branzino; Orata; Tonno; Pesce spada; Luccio; Sgombro; Persico; Cavedano; Barbo; Cefalo; Temolo; Coregone
Novi:
1. Lucioperca (Sandra)
2. Salmerino alpino
3. Trota marmorata
4. Trota iridea
5. Sogliola
6. Rombo
7. Nasello
8. Triglia
9. Scorfano
10. Dentice
11. Sarago
12. Cernia
13. Murena
14. Pesce San Pietro
15. Rana pescatrice
16. Razza
17. Palombo
18. Aguglia
19. Ricciola
20. Lampuga (Lampuki)
21. Boga
22. Occhiata
23. Salpa
24. Sugarello
25. Palamita
26. Tombarello
27. Alalunga
28. Pagello
29. Pagro
30. Gallinella di mare
31. Merlano
32. Zerro
33. Menola
34. Alaccia
35. Sarda
36. Spratto
37. Alborella
38. Gobione
39. Scardola
40. Rovella
41. Triotto
42. Tinca
43. Savetta
44. Vairone
45. Lasca
46. Pigo
47. Carassio
48. Persico sole
49. Gambusia
50. Siluro
51. Agone
52. Bottatrice
53. Scazzone
54. Ghiozzo
55. Cobite
56. Lampreda
57. Storione
58. Cheppia
59. Spinarello
60. Pesce gatto
61. Ciprino
62. Corvina
63. Ombrina

### K2003_01 – Cita un uccello d'acqua dolce che vive su laghi, stagni o fiumi di questa regione.
Granice: Solo uccelli legati ad acque dolci (anatre, cigni, oche, aironi, folaghe e simili); non uccelli marini o costieri, non gabbiani.
Osnovni popis: Germano reale; Cigno reale; Martin pescatore; Airone cenerino; Folaga; Gallinella d'acqua; Alzavola; Mestolone; Moretta; Svasso maggiore; Tuffetto; Garzetta; Cormorano; Fischione; Moriglione; Marzaiola; Airone bianco maggiore; Nitticora; Smergo maggiore; Porciglio; Tarabuso
Novi:
1. Oca selvatica
2. Oca granaiola
3. Casarca
4. Canapiglia
5. Codone
6. Pesciaiola
7. Quattrocchi
8. Smergo minore
9. Tarabusino
10. Airone rosso
11. Spatola
12. Mignattaio
13. Gru
14. Falco pescatore
15. Pavoncella
16. Cavaliere d'Italia
17. Beccaccino
18. Merlo acquaiolo
19. Ballerina gialla
20. Falco di palude
21. Voltolino
22. Schiribilla
23. Cigno minore
24. Svasso piccolo
25. Anatra mandarina
26. Oca del Canada
27. Anatra muta
28. Moretta tabaccata
29. Piro piro piccolo
30. Cannaiola
31. Pittima reale
32. Cigno nero
33. Oca egiziana
34. Anatra selvatica
35. Anatra
36. Oca
37. Corriere piccolo
38. Cannareccione
39. Basettino
40. Forapaglie
41. Sterna comune
42. Mignattino

### K2003_02 – Cita un uccello migratore che in autunno lascia la regione per svernare e torna in primavera.
Granice: Uccelli che lasciano questa regione in autunno e tornano in primavera per nidificare; non uccelli che restano tutto l'anno, non rapaci diurni, non semplici uccelli di passaggio senza nidificazione qui.
Osnovni popis: Rondine; Cicogna bianca; Rondone; Cuculo; Usignolo; Balestruccio; Upupa; Rigogolo; Quaglia; Succiacapre; Pigliamosche; Balia nera; Culbianco; Luì verde; Averla capirossa; Beccafico
Novi:
1. Cicogna nera
2. Rondine montana
3. Rondine rossiccia
4. Topino
5. Gruccione
6. Ghiandaia marina
7. Tortora selvatica
8. Sterpazzola
9. Sterpazzolina
10. Canapino
11. Cannaiola
12. Cannareccione
13. Forapaglie
14. Salciaiola
15. Codirosso
16. Stiaccino
17. Pettazzurro
18. Luì grosso
19. Luì piccolo
20. Balia dal collare
21. Averla piccola
22. Averla cenerina
23. Ortolano
24. Strillozzo
25. Prispolone
26. Calandro
27. Cutrettola
28. Re di quaglie
29. Sgarza ciuffetto
30. Nitticora
31. Tarabusino
32. Voltolino
33. Schiribilla
34. Sterna comune
35. Fraticello
36. Mignattino
37. Torcicollo
38. Assiolo
39. Rondone maggiore
40. Rondone pallido
41. Capinera

### K2004_01 – Cita un felino selvatico che si può vedere in uno zoo o parco faunistico della regione (anche europeo); non contano gatti domestici, animali estinti o altri mammiferi.
Granice: 
Osnovni popis: Leone; Tigre; Leopardo; Giaguaro; Puma; Lince; Ghepardo; Gatto selvatico; Leopardo delle nevi; Giaguarondi; Caracal; Gatto di Pallas
Novi:
1. Serval
2. Ocelot
3. Margay
4. Gatto dorato
5. Gatto leopardo
6. Gatto pescatore
7. Gatto di Geoffroy
8. Gatto delle sabbie
9. Gatto dalla testa piatta
10. Gatto marmorizzato
11. Pantera nera (Pantera)
12. Leopardo nebuloso
13. Tigre siberiana (Tigre dell'Amur)
14. Tigre di Sumatra
15. Lince iberica
16. Lince boreale
17. Lince rossa
18. Lince canadese
19. Leone bianco
20. Leone asiatico
21. Tigre bianca
22. Gatto selvatico africano
23. Gatto delle pampas
24. Gatto andino
25. Oncilla
26. Gatto rugginoso
27. Gatto di Temminck
28. Leopardo di Amur
29. Leopardo africano
30. Jaguar

### K2005_01 – Cita una farfalla o una falena (nome comune o specie) che si incontra nella regione.
Granice: Conta solo una farfalla o falena precisa, con nome comune o nome di specie; non valgono solo il genere o la famiglia (es. "lepidotteri") né insetti di altro tipo.
Osnovni popis: Macaone; Cavolaia; Vanessa io; Vanessa del cardo; Cleopatra; Cedronella; Podalirio; Falena tigre; Sfinge testa di morto; Sfinge colibrì; Bombice del gelso; Falena dell'edera; Grande pavone di notte; Licena rame
Novi:
1. Vanessa atalanta (Atalanta)
2. Vanessa dell'ortica
3. Virgola
4. Iride
5. Pafia
6. Rapaiola
7. Aurora
8. Colias croceo (Colias)
9. Polissena
10. Apollo
11. Galatea
12. Maniola
13. Icaro
14. Charaxes jasius (Ninfa del corbezzolo)
15. Monarca
16. Pavonia minore
17. Processionaria del pino
18. Limantria
19. Sfinge occhiuta
20. Sfinge del tiglio
21. Piralide del mais
22. Tignoletta della vite
23. Carpocapsa
24. Zigena
25. Cavolaia minore
26. Silvandra
27. Megera
28. Ninfa del caprifoglio
29. Licena del rumice
30. Libitea
31. Satiro maggiore
32. Tarma
33. Tignola

### K2006_01 – Cita una razza di cavallo o di pony.
Granice: Vale solo il nome di una razza specifica (non "cavallo" o "pony" da soli); ogni razza di cavallo o pony va bene, anche straniera.
Osnovni popis: Haflinger; Lipizzano; Maremmano; Murgese; Purosangue inglese; Arabo; Frisone; Shetland; Appaloosa; Quarter horse; Percheron; Anglo-arabo; Welsh pony; Connemara; Sarda; Franches-Montagnes; Sanfratellano; Bardigiano; Salernitano; Persano
Novi:
1. Quarab
2. Tennessee walker
3. Mustang
4. Criollo
5. Paso fino
6. Morgan
7. Clydesdale
8. Shire
9. Suffolk punch
10. Ardennese (Ardenne)
11. Belga
12. Brabantese
13. Trakehner
14. Hannover
15. Holstein
16. Oldenburg
17. Westfalen
18. Selle français
19. Camargue
20. Andaluso (Pura Raza Española)
21. Lusitano
22. Pinto
23. Paint horse
24. Akhal-Teke
25. Orlov
26. Falabella
27. Highland pony
28. Dartmoor
29. Exmoor
30. New Forest
31. Fjord
32. Islandese (Cavallo islandese)
33. Gotland
34. Konik
35. Standardbred
36. Trottatore francese
37. Trottatore italiano
38. Cavallo del Delta
39. Pony di Esperia
40. TPR (Tiro pesante rapido)
41. Cavallo Tolfetano
42. Cavallo del Catria
43. Napoletano
44. Orientale siciliano
45. Einsiedler
46. Przewalski
47. Berbero
48. Pony sardo

### K2101_02 – Cita un albero che viene piantato nei parchi, nei giardini pubblici o lungo le strade delle città in Italia, Svizzera, Malta o San Marino.
Granice: Conta ogni albero (non arbusto) piantato come alberatura o nel verde pubblico; alberi da frutto e piante del bosco selvatico non contano.
Osnovni popis: Platano; Tiglio; Ippocastano; Pino domestico; Pino marittimo; Pino d'Aleppo; Magnolia; Cipresso; Palma; Olmo; Bagolaro; Robinia; Leccio; Cedro; Sofora; Ficus; Catalpa; Jacaranda
Novi:
1. Acero
2. Acero campestre
3. Acero riccio
4. Acero montano
5. Frassino
6. Quercia
7. Farnia
8. Roverella
9. Carpino
10. Betulla
11. Pioppo
12. Pioppo cipressino
13. Salice piangente
14. Ontano
15. Carrubo
16. Albizia
17. Albero di Giuda
18. Ginkgo
19. Liquidambar
20. Tulipifero
21. Paulonia
22. Eucalipto
23. Pino nero
24. Pino silvestre
25. Abete rosso
26. Cedro dell'Himalaya
27. Tasso
28. Sequoia
29. Washingtonia
30. Mimosa
31. Lagerstroemia
32. Melia
33. Pero da fiore
34. Ciliegio da fiore
35. Gelso
36. Koelreuteria
37. Ailanto
38. Celtis
39. Schinus molle (Albero del pepe)
40. Tamerice
41. Casuarina
42. Orniello
43. Faggio
44. Sorbo
45. Cerro
46. Pioppo bianco
47. Albero di Giuda del Canada
48. Araucaria

### K2102_01 – Cita una pianta selvatica comune che cresce da sola nei campi, ai bordi delle strade o negli orti.
Granice: Solo piante spontanee di campi, margini di strade e orti (erbacce e piante selvatiche comuni); non piante coltivate, non alberi, non fiori di prato o di montagna.
Osnovni popis: Papavero; Tarassaco; Ortica; Cicoria; Gramigna; Malva; Camomilla selvatica; Cardo campestre; Convolvolo; Equiseto; Romice; Farinello; Grespino; Veccia
Novi:
1. Achillea
2. Acetosella
3. Bardana
4. Borsa del pastore
5. Centocchio
6. Cuscuta
7. Crescione
8. Fumaria
9. Lamio
10. Lappola
11. Margherita
12. Millefoglio
13. Morella
14. Piantaggine
15. Poligono
16. Portulaca
17. Ranuncolo
18. Senecio
19. Stellaria
20. Trifoglio
21. Veronica
22. Verbasco
23. Amaranto
24. Avena selvatica
25. Sorghetta
26. Digitaria
27. Setaria
28. Parietaria
29. Cirsio
30. Cardo
31. Finocchio selvatico
32. Carota selvatica
33. Lattuga selvatica
34. Senape selvatica
35. Fiordaliso
36. Nigella
37. Gittaione
38. Capsella
39. Rucola selvatica
40. Calendula selvatica
41. Enula
42. Cardo mariano
43. Ortica morta
44. Papavero rosso
45. Cicerbita
46. Silene

### K2104_01 – Cita un cactus o una pianta grassa (succulenta) che si tiene come pianta da appartamento.
Granice: Solo specie concrete di cactus o piante succulente, cioè con foglie o fusti carnosi, tenute in casa; non il termine generico «cactus» e non le piante da balcone in vaso in generale.
Osnovni popis: Aloe vera; Sansevieria; Crassula ovata; Opuntia; Kalanchoe; Echeveria; Mammillaria; Sedum; Agave; Euphorbia milii; Schlumbergera; Yucca; Haworthia; Echinocactus grusonii; Adenium obesum; Senecio rowleyanus; Lithops; Stapelia; Gasteria; Aeonium; Rhipsalis; Ferocactus; Pachyphytum
Novi:
1. Aloe arborescens
2. Aloe aristata
3. Aloe variegata
4. Cactus di Pasqua (Hatiora)
5. Opuntia microdasys (Orecchie di coniglio)
6. Echinopsis
7. Cereus
8. Cleistocactus
9. Gymnocalycium
10. Astrophytum
11. Parodia
12. Rebutia
13. Epiphyllum
14. Hoya
15. Portulacaria afra
16. Sempervivum
17. Graptopetalum
18. Crassula perforata
19. Crassula arborescens
20. Crassula muscosa
21. Kalanchoe blossfeldiana
22. Kalanchoe tomentosa
23. Kalanchoe daigremontiana
24. Haworthia fasciata
25. Euphorbia trigona
26. Euphorbia obesa
27. Pachypodium
28. Conophytum
29. Sedum morganianum (Coda d'asino)
30. Echeveria elegans
31. Cotyledon
32. Lampranthus
33. Delosperma
34. Pianta di giada
35. Zamioculcas
36. Euphorbia
37. Pietra vivente

### K2105_01 – Cita un legume o un seme di pianta coltivata per l'alimentazione o per l'olio.
Granice: Legumi (fagioli, piselli, ceci, lenticchie, fave ecc.) e semi oleosi o alimentari (girasole, sesamo ecc.); cereali non contano.
Osnovni popis: fagiolo; lenticchia; pisello; cece; fava; girasole; soia; sesamo; lino; arachide; colza; canapa; cicerchia; lupino
Novi:
1. borlotto (Fagiolo borlotto)
2. cannellino (Fagiolo cannellino)
3. fagiolo dall'occhio
4. fagiolino
5. fagiolo mungo
6. fagiolo azuki
7. edamame
8. veccia
9. roveja
10. semi di papavero
11. semi di zucca
12. cartamo
13. senape
14. chia
15. ricino
16. pisello proteico
17. fagiolo di Spagna
18. fagiolo nero
19. fagiolo rosso
20. cece nero
21. lenticchia rossa
22. pisello secco
23. fava secca
24. soia verde

### K2106_02 – Cita un arbusto piantato come siepe o come pianta ornamentale nei giardini.
Granice: Arbusti da siepe o da giardino; non sono alberi ad alto fusto, non sono fiori erbacei e non sono piante coltivate solo per il frutto.
Osnovni popis: bosso; ligustro; alloro; lauroceraso; oleandro; lavanda; ortensia; rododendro; azalea; pittosporo; photinia; tuia; viburno; forsizia; agrifoglio; mirto; ginestra; camelia; berberis
Novi:
1. buddleja
2. weigela
3. spirea
4. deutzia
5. filadelfo
6. lillà
7. gelsomino
8. caprifoglio
9. cotoneaster
10. piracanta
11. mahonia
12. nandina
13. evonimo
14. corniolo
15. sambuco
16. escallonia
17. eleagno
18. ibisco
19. rosa
20. rosmarino
21. salvia
22. santolina
23. abelia
24. tasso
25. carpino
26. ginepro
27. lentisco
28. corbezzolo
29. alaterno
30. palla di neve
31. bouganville
32. gardenia
33. calicanto
34. cisto
35. tamerice
36. laurotino
37. euonimo
38. choisya
39. hebe
40. plumbago
41. magnolia stellata
42. potentilla
43. kerria
44. ligustro giapponese

### K2202_01 – Cita un astronomo o un esploratore dello spazio famoso, nato o attivo in Italia, in Svizzera, a Malta, a San Marino o in Vaticano.
Granice: Conta solo una persona reale con ricerche astronomiche documentate o con un volo spaziale o stratosferico; non contano personaggi di fantasia né divulgatori senza osservazioni o voli.
Osnovni popis: Galileo Galilei; Samantha Cristoforetti; Margherita Hack; Giovanni Domenico Cassini; Luca Parmitano; Giovanni Virginio Schiaparelli; Paolo Nespoli; Franco Malerba; Claude Nicollier; Umberto Guidoni; Maurizio Cheli; Roberto Vittori; Giuseppe Piazzi; Auguste Piccard
Novi:
1. Angelo Secchi
2. Giovanni Battista Donati
3. Giovanni Battista Riccioli
4. Francesco Maria Grimaldi
5. Geminiano Montanari
6. Barnaba Oriani
7. Giuseppe Colombo (Bepi Colombo)
8. Riccardo Giacconi
9. Giuseppe Occhialini
10. Giovanni Bignami
11. Franco Pacini
12. Paolo Maffei
13. Vincenzo Cerulli
14. Annibale de Gasparis
15. Fritz Zwicky
16. Michel Mayor
17. Didier Queloz
18. Walter Villadei
19. Giovanni Battista Hodierna
20. Guy Consolmagno
21. George Coyne
22. Ruggero Giuseppe Boscovich
23. Piero Benvenuti
24. Cesare Barbieri

### K2203_01 – Cita un fisico o un chimico famoso nato in Svizzera, Italia, Malta, San Marino o Città del Vaticano.
Granice: Conta solo chi è nato in uno di questi paesi e è noto per ricerche in fisica o chimica. Non contano ingegneri, matematici puri, biologi, medici e scrittori, anche se hanno studiato chimica. Non contano persone nate altrove che hanno solo lavorato in questi paesi.
Osnovni popis: Alessandro Volta; Galileo Galilei; Enrico Fermi; Guglielmo Marconi; Evangelista Torricelli; Amedeo Avogadro; Emilio Segrè; Carlo Rubbia; Giulio Natta; Ettore Majorana; Kurt Wüthrich; Richard R. Ernst; Heinrich Rohrer; Jacques Dubochet; Felix Bloch; Stanislao Cannizzaro; Augusto Righi; Antonio Pacinotti; Bruno Pontecorvo; Auguste Piccard; Ascanio Sobrero
Novi:
1. Albert Hofmann
2. Paul Scherrer
3. Charles Édouard Guillaume
4. Karl Alexander Müller
5. Michel Mayor
6. Didier Queloz
7. Ernst Stueckelberg
8. Albert Eschenmoser
9. Johann Jakob Balmer
10. Jean-Charles Galissard de Marignac
11. Auguste de la Rive
12. Luigi Galvani
13. Macedonio Melloni
14. Orso Mario Corbino
15. Franco Rasetti
16. Edoardo Amaldi
17. Bruno Rossi
18. Giorgio Parisi
19. Riccardo Giacconi
20. Nicola Cabibbo
21. Antonino Zichichi
22. Carlo Rovelli
23. Giacomo Ciamician
24. Giuseppe Occhialini
25. Gilberto Bernardini
26. Marcello Conversi
27. Oreste Piccioni
28. Gabriele Veneziano
29. Luciano Maiani

### K2204_01 – Cita un vincitore del premio Nobel (persona, con nome e cognome, di qualsiasi paese) che è noto nella nostra regione.
Granice: Conta solo il premio Nobel per una persona (fisica, chimica, medicina, letteratura, pace, economia); non contano altri premi, né premi a organizzazioni.
Osnovni popis: Albert Einstein; Marie Curie; Rita Levi-Montalcini; Madre Teresa di Calcutta; Ernest Hemingway; Nelson Mandela; Martin Luther King; Barack Obama; Dario Fo; Guglielmo Marconi; Enrico Fermi; Luigi Pirandello; Grazia Deledda; Alexander Fleming; Hermann Hesse; Winston Churchill; Malala Yousafzai; Henri Dunant; Bob Dylan; Eugenio Montale; Salvatore Quasimodo; Carlo Rubbia; Giulio Natta; Gabriel García Márquez; Pablo Neruda; Albert Schweitzer; Ernest Rutherford; Aung San Suu Kyi
Novi:
1. Camillo Golgi
2. Giosuè Carducci
3. Daniel Bovet
4. Renato Dulbecco
5. Giorgio Parisi
6. Riccardo Giacconi
7. Emilio Segrè
8. Franco Modigliani
9. Carl Spitteler
10. Paul Karrer
11. Alfred Werner
12. Wolfgang Pauli
13. Kurt Wüthrich
14. Jacques Dubochet
15. Thomas Mann
16. Max Planck
17. Niels Bohr
18. Werner Heisenberg
19. Erwin Schrödinger
20. Pierre Curie
21. Wilhelm Röntgen
22. Robert Koch
23. Ivan Pavlov
24. Rudyard Kipling
25. Bertrand Russell
26. Albert Camus
27. Jean-Paul Sartre
28. Samuel Beckett
29. Toni Morrison
30. Kazuo Ishiguro
31. Elias Canetti
32. Kofi Annan
33. Michail Gorbačëv (Mikhail Gorbachev)
34. Jimmy Carter
35. Dalai Lama
36. Desmond Tutu
37. Lech Wałęsa
38. Elie Wiesel
39. Al Gore
40. Paul Dirac
41. Max Born
42. Otto Hahn
43. Richard Ernst
44. Michel Mayor
45. Didier Queloz
46. Richard Feynman
47. Linus Pauling
48. Orhan Pamuk
49. Daniel Kahneman
50. Octavio Paz
51. Seamus Heaney
52. Wisława Szymborska
53. Annie Ernaux
54. Peter Higgs
55. Francis Crick
56. James Watson
57. Alexander Solženicyn
58. Boris Pasternak
59. Patrick Modiano
60. Jean-Marie Le Clézio
61. Mario Vargas Llosa
62. Doris Lessing
63. Elfriede Jelinek
64. Günter Grass
65. Heinrich Böll
66. Herta Müller
67. Peter Handke
68. Han Kang
69. Abdulrazak Gurnah
70. Louise Glück
71. Jon Fosse
72. Olga Tokarczuk
73. Svetlana Aleksievič
74. Mo Yan
75. Alice Munro
76. Tomas Tranströmer
77. Harold Pinter
78. Gabriela Mistral
79. Nadine Gordimer
80. Wole Soyinka
81. Naguib Mahfuz
82. V. S. Naipaul
83. Joseph Brodsky
84. Czesław Miłosz
85. Odysseas Elytis
86. Giorgos Seferis
87. Halldór Laxness
88. Knut Hamsun
89. Selma Lagerlöf
90. Rabindranath Tagore

### K2205_01 – Cita un disastro naturale o un tipo di disastro naturale che ha colpito l'Italia, Malta o la Svizzera.
Granice: Eventi naturali concreti (terremoti, eruzioni, alluvioni, frane) o tipi di disastro naturale. Non contano incidenti tecnici, disastri causati dall'uomo e guerre.
Osnovni popis: Eruzione del Vesuvio (79 d.C.); Terremoto dell'Aquila; Terremoto di Messina; Alluvione di Firenze; Terremoto del Friuli; Terremoto dell'Irpinia; Terremoto del Centro Italia; Terremoto dell'Emilia; Alluvione di Genova; Alluvione del Polesine; Eruzione dell'Etna del 1669; Terremoto della Val di Noto; Tsunami di Stromboli; Frana di Elm; Terremoto; Alluvione; Eruzione vulcanica; Valanga; Frana; Mareggiata; Tromba d'aria; Grandinata; Siccità
Novi:
1. Terremoto di Amatrice
2. Terremoto di Norcia
3. Terremoto del Belice
4. Terremoto dell'Umbria e delle Marche (Terremoto di Assisi)
5. Terremoto del Molise (Terremoto di San Giuliano di Puglia)
6. Terremoto di Casamicciola
7. Terremoto di Avezzano
8. Terremoto di Basilea
9. Terremoto del Vallese
10. Alluvione del Po
11. Alluvione del Piemonte
12. Frana di Sarno
13. Frana di Casamicciola
14. Alluvione delle Marche
15. Alluvione dell'Emilia-Romagna
16. Alluvione di Venezia
17. Acqua alta
18. Alluvione di Giampilieri
19. Alluvione delle Cinque Terre
20. Alluvione della Valtellina
21. Frana di Gondo
22. Frana di Goldau
23. Frana di Blatten
24. Eruzione dell'Etna
25. Eruzione dello Stromboli
26. Eruzione del Vesuvio del 1944
27. Eruzione del Vesuvio del 1631
28. Bradisismo
29. Valanga di Rigopiano
30. Crollo del ghiacciaio della Marmolada
31. Ondata di calore
32. Maremoto di Messina
33. Terremoto di Ischia
34. Eruzione del Vesuvio
35. Incendio boschivo
36. Gelata
37. Nevicata
38. Uragano mediterraneo (Medicane)
39. Nubifragio

### K2205_02 – Cita un vento o una tempesta con nome proprio che si conosce in Italia, Malta o Svizzera.
Granice: Venti regionali con nome proprio o tempeste famose con nome proprio. Non contano nomi di venti di altre regioni del mondo né nomi generici come "vento forte".
Osnovni popis: Scirocco; Bora; Maestrale; Tramontana; Libeccio; Ponente; Levante; Grecale; Ostro; Garbino; Föhn; Bise; Vaia; Lothar
Novi:
1. Breva
2. Tivano
3. Ora del Garda (Ora)
4. Pelèr
5. Joran
6. Vaudaire
7. Majjistral
8. Grigal
9. Lvant
10. Punent
11. Lbiċ
12. Nofsinhar
13. Zefiro
14. Favonio
15. Ponentino
16. Medicane
17. Vivian
18. Burglind
19. Cleopatra
20. Tempesta Alex
21. Adrian
22. Gregale

### K2206_01 – Cita una figura geometrica piana che si trova su oggetti di uso quotidiano.
Granice: Solo figure piane (2D), non solidi come cubo, sfera o cilindro; conta la forma, non il nome dell'oggetto.
Osnovni popis: Cerchio; Quadrato; Rettangolo; Triangolo; Esagono; Ottagono; Rombo; Croce; Stella; Trapezio; Ovale; Semicerchio; Pentagono; Mezzaluna; Cuore
Novi:
1. Parallelogramma
2. Deltoide
3. Quadrilatero
4. Spirale
5. Settore circolare
6. Corona circolare
7. Anello
8. Esagramma
9. Pentacolo
10. Eptagono
11. Decagono
12. Dodecagono
13. Trapezio isoscele
14. Triangolo equilatero
15. Triangolo rettangolo
16. Lunula
17. Freccia
18. Poligono
19. Croce greca
20. Stella a sei punte
21. Segmento circolare

### K2301_01 – Cita un partito politico che esiste o è esistito in Svizzera, Italia, Malta o San Marino.
Granice: Vale ogni partito politico nazionale di questi Paesi, attuale o storico, e anche partiti regionali come la Lega dei Ticinesi; non contano movimenti senza forma di partito, coalizioni né partiti di altri Paesi.
Osnovni popis: Partito Democratico; Movimento 5 Stelle; Forza Italia; Lega; Fratelli d'Italia; Democrazia Cristiana; Partito Comunista Italiano; Partito Socialista Italiano; Movimento Sociale Italiano; Alleanza Nazionale; Rifondazione Comunista; Italia Viva; Italia dei Valori; Partito Repubblicano Italiano; Partito Liberale Italiano; Partito Socialista Democratico Italiano; Partito Radicale; Più Europa; Azione; Partito d'Azione; Margherita; Partito Popolare Italiano; Partito dell'Amore; Svizzerische Volkspartei; Sozialdemokratische Partei der Schweiz; FDP.Die Liberalen; Die Mitte; Grüne Schweiz; Grünliberale Partei; Lega dei Ticinesi; Partit Laburista; Partit Nazzjonalista; Alternattiva Demokratika; Partito Democratico Cristiano Sammarinese; Partito Socialista Sammarinese
Novi:
1. Lega per Salvini Premier
2. Popolo della Libertà (PdL)
3. Nuovo Centrodestra
4. Scelta Civica
5. Sinistra Ecologia Libertà (SEL)
6. Sinistra Italiana
7. Articolo Uno
8. Liberi e Uguali
9. Partito Democratico della Sinistra (PDS)
10. Democratici di Sinistra (DS)
11. Federazione dei Verdi (Verdi)
12. Alleanza Verdi e Sinistra
13. Noi Moderati
14. Partito Sardo d'Azione
15. Union Valdôtaine
16. Partito Nazionale Fascista
17. Partito Socialista Unitario
18. Democrazia Proletaria
19. Partito Nazionale Monarchico
20. Fronte dell'Uomo Qualunque
21. Partito Comunista dei Lavoratori
22. Comunisti Italiani
23. Fiamma Tricolore
24. CasaPound
25. Forza Nuova
26. PSIUP
27. La Rete
28. Alleanza Democratica
29. Sinistra Arcobaleno
30. Coraggio Italia
31. Impegno Civico
32. Unione Popolare
33. Potere al Popolo
34. Unione Democratica di Centro (UDC svizzera)
35. Partito Popolare Democratico (PPD)
36. Partito Evangelico Svizzero (PEV)
37. Movimento Cittadini Ginevrini (MCG)
38. Unione Democratica Federale (UDF)
39. Azione Nazionale
40. Democratici Svizzeri
41. Partito Pirata Svizzero
42. Partito Cristiano Sociale
43. Partito Liberale Svizzero
44. Il Centro
45. Partito Socialista Svizzero
46. Partit Demokratiku
47. Volt Malta
48. Imperium Europa
49. Moviment Patrijotti Maltin
50. Partito dei Democratici
51. Sinistra Unita
52. Alleanza Popolare
53. Repubblica Futura
54. Domani Motus Liberi
55. Noi per la Repubblica
56. Partito Comunista Sammarinese
57. Partito Socialista Unitario Sammarinese
58. Partito Progressista Democratico Sammarinese
59. Unione per la Repubblica
60. Alleanza Riformista
61. Socialisti per le Riforme
62. Patto Segni
63. Lista Pannella
64. Cristiani Democratici Uniti

### K2302_01 – Cita un'arma o una protezione del corpo usata in passato (fino circa al 1900) in Italia, Svizzera, Malta, San Marino o Vaticano; non contano armi o armature moderne né termini generici come "arma" o "armatura"
Granice: 
Osnovni popis: Spada; Lancia; Arco; Balestra; Alabarda; Picca; Elmo; Scudo; Pavese; Cotta di maglia; Armatura a piastre; Brigantina; Pugnale; Stiletto; Rapiera; Archibugio; Mazza ferrata; Gladio; Falcione; Bombarda
Novi:
1. Giavellotto
2. Fionda
3. Clava
4. Ascia
5. Ascia da battaglia
6. Martello d'arme
7. Flagello
8. Misericordia
9. Stocco
10. Sciabola
11. Scimitarra
12. Spadone
13. Spada a due mani
14. Pilum
15. Hasta
16. Scutum (Scudo romano)
17. Rotella
18. Brocchiero
19. Cervelliera
20. Bacinetto
21. Barbuta
22. Visiera
23. Gorgiera
24. Corsaletto
25. Lorica
26. Lorica segmentata
27. Schinieri
28. Gambali
29. Bracciali
30. Spallacci
31. Guanto d'arme
32. Giaco
33. Armatura gotica
34. Partigiana
35. Ronca
36. Spiedo
37. Lucerna
38. Bardiche
39. Cannone
40. Colubrina
41. Spingarda
42. Pistola a ruota
43. Pistola a pietra focaia
44. Fucile a pietra focaia
45. Fucile
46. Carabina
47. Trabucco
48. Catapulta
49. Balista
50. Ariete
51. Torre d'assedio
52. Onagro
53. Mangano
54. Spada lunga
55. Cotta
56. Dardo
57. Quadrello
58. Frecce
59. Cappello di ferro

### K2303_01 – Cita un mestiere svolto come dipendente dello Stato, di una regione o di un comune.
Granice: Conta solo il mestiere (la professione), non il nome di un ministero o di un ufficio. Non contano i lavori in aziende private, le cariche elettive come sindaco o deputato e i ruoli dei dipendenti di imprese statali di tipo commerciale.
Osnovni popis: Insegnante; Medico; Infermiere; Carabiniere; Vigile del fuoco; Poliziotto; Vigile urbano; Finanziere; Militare; Giudice; Professore universitario; Netturbino; Bibliotecario; Assistente sociale; Doganiere; Ostetrica; Ricercatore universitario; Cantoniere; Bidello; Cancelliere; Guardia forestale; Guardia di frontiera; Segretario comunale; Gendarme; Impiegato comunale; Ufficiale giudiziario
Novi:
1. Preside (Dirigente scolastico)
2. Segretario scolastico
3. Funzionario
4. Impiegato pubblico (Impiegato statale)
5. Archivista
6. Prefetto
7. Questore
8. Ufficiale dell'anagrafe
9. Messo comunale
10. Operaio comunale
11. Giardiniere comunale
12. Ispettore del lavoro
13. Ispettore scolastico
14. Agente delle entrate
15. Funzionario delle imposte
16. Agente di polizia penitenziaria
17. Guardia carceraria
18. Guardia costiera
19. Guardiacaccia
20. Ufficiale
21. Diplomatico
22. Ambasciatore
23. Console
24. Pubblico ministero
25. Procuratore
26. Ufficiale di stato civile
27. Direttore didattico
28. Insegnante di sostegno
29. Educatore
30. Maestra d'asilo
31. Educatrice di asilo nido
32. Archeologo
33. Direttore di museo
34. Custode di museo
35. Medico condotto
36. Veterinario pubblico
37. Operatore socio-sanitario
38. Dirigente medico
39. Tecnico di laboratorio
40. Ingegnere comunale
41. Geometra comunale
42. Architetto comunale
43. Agente di polizia locale
44. Poliziotto cantonale
45. Poliziotto federale
46. Guardia cantonale
47. Guardia svizzera
48. Usciere
49. Ricercatore
50. Vigile
51. Impiegato dell'anagrafe
52. Funzionario comunale
53. Dipendente pubblico

### K2304_01 – Cita un santo o una figura religiosa storica (fondatore, riformatore, papa o vescovo) venerata in questa regione.
Granice: Solo persone realmente vissute che sono state canonizzate, beatificate o riconosciute come fondatori o riformatori; non santi leggendari, non figure di fantasia e non persone viventi.
Osnovni popis: San Francesco d'Assisi; Sant'Antonio da Padova; San Benedetto da Norcia; San Giovanni Bosco; Padre Pio; San Pietro; San Paolo; San Carlo Borromeo; San Nicola di Bari; San Giovanni XXIII; San Giovanni Paolo II; Santa Chiara d'Assisi; Santa Caterina da Siena; San Marino; Sant'Ambrogio; Sant'Agostino d'Ippona; San Gregorio Magno; San Filippo Neri; Sant'Ignazio di Loyola; Santa Rita da Cascia; Giovanni Calvino; Huldrych Zwingli; San Gerolamo; San Gallo; San Publio; Dun Gorg Preca; Pietro Valdo; Santa Giuseppina Bakhita
Novi:
1. Sant'Anselmo d'Aosta
2. San Bernardo di Chiaravalle
3. San Bernardo di Mentone
4. San Domenico
5. San Tommaso d'Aquino
6. Sant'Antonio abate
7. San Bonaventura
8. San Bernardino da Siena
9. San Giuseppe da Copertino
10. San Giuseppe Moscati
11. San Gennaro
12. Sant'Agata
13. Santa Rosalia
14. Santa Lucia
15. San Martino di Tours
16. San Gottardo
17. San Teodulo
18. San Maurizio
19. Santa Verena
20. Niklaus von Flüe (San Nicolao della Flüe)
21. Santa Caterina da Genova
22. San Leone Magno
23. San Pio X
24. San Paolo VI
25. Santa Francesca Cabrini
26. San Carlo Acutis (Carlo Acutis)
27. Pier Giorgio Frassati
28. San Luigi Gonzaga
29. San Gabriele dell'Addolorata
30. San Leopoldo Mandić
31. San Luigi Orione
32. San Giuseppe Cottolengo
33. San Camillo de Lellis
34. San Gregorio VII
35. San Pietro Damiani
36. San Romualdo
37. San Colombano
38. Sant'Ubaldo
39. San Cataldo
40. Santa Francesca Romana
41. San Felice e Regola
42. San Fridolino
43. Maria Adeodata Pisani
44. Nazju Falzon
45. San Leo
46. San Francesco Saverio
47. San Girolamo Emiliani
48. San Giorgio
49. San Sebastiano
50. San Rocco
51. Santa Barbara
52. Sant'Efisio
53. San Pietro Martire
54. Santa Agnese
55. Santa Cecilia
56. San Lorenzo
57. San Vitale
58. Sant'Apollinare
59. San Zeno
60. San Petronio
61. San Geminiano
62. San Zaccaria

### K2305_01 – Cita un eroe, una divinità o un mostro di un mito antico.
Granice: Personaggi e creature di miti antichi (greci, romani, etruschi, maltesi); non santi, non personaggi biblici, non figure di fiabe moderne.
Osnovni popis: Ulisse; Enea; Ercole; Perseo; Achille; Medusa; Minotauro; Cerbero; Polifemo; Cariddi; Icaro; Dedalo; Teseo; Sisifo; Sfinge; Chimera; Pegaso; Orfeo; Tantalo
Novi:
1. Zeus (Giove)
2. Era (Giunone)
3. Poseidone (Nettuno)
4. Ade (Plutone)
5. Apollo
6. Artemide (Diana)
7. Atena (Minerva)
8. Afrodite (Venere)
9. Ares (Marte)
10. Efesto (Vulcano)
11. Ermes (Mercurio)
12. Demetra (Cerere)
13. Dioniso (Bacco)
14. Estia (Vesta)
15. Eros (Cupido)
16. Persefone (Proserpina)
17. Crono (Saturno)
18. Rea
19. Urano
20. Gea
21. Prometeo
22. Atlante
23. Pandora
24. Bellerofonte
25. Giasone
26. Medea
27. Edipo
28. Antigone
29. Elettra
30. Oreste
31. Agamennone
32. Ettore
33. Paride
34. Elena
35. Priamo
36. Menelao
37. Aiace
38. Diomede
39. Penelope
40. Telemaco
41. Circe
42. Calipso
43. Sirene
44. Scilla
45. Idra di Lerna
46. Ciclopi
47. Arpie
48. Gorgoni
49. Minosse
50. Arianna
51. Fetonte
52. Narciso
53. Eco
54. Orione
55. Piramo e Tisbe
56. Dafne
57. Adone
58. Psiche
59. Endimione
60. Atteone
61. Meleagro
62. Atalanta
63. Cadmo
64. Romolo
65. Remo
66. Lupa capitolina
67. Giano
68. Quirino
69. Bellona
70. Fauno
71. Pan
72. Silvano
73. Fortuna
74. Nemesi
75. Ecate
76. Tifone
77. Echidna
78. Argo
79. Pitone
80. Centauri
81. Chirone
82. Satiri
83. Ninfe
84. Fenice
85. Grifone
86. Furie
87. Erinni
88. Parche
89. Moire
90. Caronte
91. Tinia
92. Uni
93. Menrva
94. Turan
95. Fufluns
96. Charun
97. Vanth
98. Turms
99. Leone di Nemea
100. Titani
101. Giganti
102. Lamia
103. Idra

### K2305_02 – Cita un oggetto che gli archeologi trovano spesso negli scavi di antiche civiltà dell'area mediterranea.
Granice: Oggetti mobili di epoca antica (ceramica, monete, attrezzi, gioielli, armi), trovati in scavi in Italia, Malta, Svizzera o San Marino/Vaticano; no edifici, no resti umani, no opere d'arte monumentali.
Osnovni popis: Anfora; Moneta; Lucerna; Punta di freccia; Ceramica; Fibula; Ascia; Lama d'ossidiana; Statuetta di Venere; Peso da telaio
Novi:
1. Vaso
2. Brocca
3. Olla
4. Coppa
5. Kylix
6. Cratere
7. Oinochoe
8. Lekythos
9. Piatto
10. Tegola
11. Mattone
12. Fusaiola
13. Gemma
14. Anello
15. Collana
16. Perla
17. Bracciale
18. Spillone
19. Specchio
20. Pettine
21. Ago
22. Spillo
23. Chiodo
24. Coltello
25. Pugnale
26. Spada
27. Raschiatoio
28. Lama di selce
29. Selce
30. Amuleto
31. Statuetta
32. Terracotta
33. Statuetta votiva
34. Ex voto
35. Idolo
36. Mortaio
37. Macina
38. Macinello
39. Pestello
40. Ago d'osso
41. Arpione
42. Amo
43. Sigillo
44. Tavoletta
45. Iscrizione
46. Epigrafe
47. Ostrakon
48. Terra sigillata
49. Bronzetto
50. Elmo
51. Cinturone
52. Chiave
53. Balsamario
54. Unguentario
55. Vetro
56. Ciotola
57. Pentola
58. Situla
59. Specchio etrusco
60. Bulla
61. Attrezzo di pietra
62. Lancia
63. Ceramica dipinta
64. Frammento di ceramica
65. Osso lavorato
66. Dado
67. Pedina
68. Bilancia
69. Peso
70. Lingotto
71. Aes rude

### K2306_01 – Cita un giocattolo, un gioco o una moda infantile diffusa dal 1960 in Italia, Svizzera, Malta, San Marino o Città del Vaticano
Granice: Solo giocattoli, giochi da tavolo, videogiochi, collezioni e mode per bambini; non libri, film, cartoni animati o personaggi TV.
Osnovni popis: Lego; Barbie; Figurine Panini; Monopoli; Cubo di Rubik; Playmobil; Tamagotchi; Game Boy; Trottola; Subbuteo; Cicciobello
Novi:
1. Big Jim
2. Action Man
3. Hot Wheels
4. Matchbox
5. Scalextric
6. Polistil
7. Meccano
8. Duplo
9. Furby
10. Pokémon
11. Carte Pokémon
12. Yu-Gi-Oh!
13. Magic: The Gathering
14. Beyblade
15. Spirograph
16. Slime
17. Fidget spinner
18. Nintendo
19. Super Mario
20. PlayStation
21. Sega Mega Drive
22. Atari
23. Pong
24. Game & Watch
25. Commodore 64
26. Nintendo DS
27. Wii
28. Minecraft
29. Fortnite
30. Pac-Man
31. Tetris
32. Space Invaders
33. Cluedo
34. Risiko
35. Scarabeo (Scrabble)
36. Taboo
37. Trivial Pursuit
38. Indovina chi
39. Forza 4
40. Uno
41. Memory
42. Jenga
43. Twister
44. Pictionary
45. Tombola
46. Battaglia navale
47. Dixit
48. Catan
49. Carcassonne
50. Ticket to Ride
51. Il gioco della vita
52. Calcio balilla
53. Flipper
54. Biglie
55. Peluche
56. Baby Born
57. My Little Pony
58. Polly Pocket
59. Sylvanian Families
60. Gormiti
61. Transformers
62. Masters of the Universe
63. Power Rangers
64. Digimon
65. Super Santos
66. Tazos
67. Pogs
68. Cubo magico
69. Bambola
70. Mattoncini
71. Pokémon Go

### K2306_02 – Cita un movimento sociale, una riforma di legge o un cambiamento culturale avvenuto dopo il 1945 in Italia, Svizzera, Malta, San Marino o Città del Vaticano
Granice: Solo nomi di movimenti, riforme o svolte culturali con data o periodo; non singole persone, non partiti e non eventi di politica estera.
Osnovni popis: Sessantotto; Legge sul divorzio; Movimento femminista; Legge 194 sull'aborto; Movimento hippie; Movimento ecologista; Pride; Statuto dei lavoratori; Riforma sanitaria; Movimento pacifista; Fridays for Future; Me Too; Movimento No Global; Marcia Perugia-Assisi; Diritto di voto femminile in Svizzera
Novi:
1. Referendum istituzionale del 1946
2. Suffragio femminile in Italia
3. Costituzione italiana
4. Autunno caldo
5. Movimento del Settantasette
6. Anni di piombo
7. Mani pulite
8. Tangentopoli
9. Boom economico (Miracolo economico)
10. Riforma Basaglia (Legge 180)
11. Chiusura dei manicomi
12. Legge Merlin
13. Obiezione di coscienza
14. Riforma del diritto di famiglia
15. Unioni civili
16. Legge Cirinnà
17. Matrimonio egualitario in Svizzera
18. Diritto di voto alle donne in Appenzello
19. Sciopero delle donne del 1991
20. Sciopero femminista del 2019
21. Marcia per il clima
22. Movimento delle Sardine
23. Movimento No TAV
24. Referendum sul nucleare del 1987
25. Referendum sull'acqua pubblica
26. Referendum sul nucleare del 2011
27. Iniziativa contro l'immigrazione di massa
28. Iniziativa sui minareti
29. Iniziativa popolare per l'abolizione dell'esercito
30. Adesione allo Spazio economico europeo (votazione 1992)
31. Indipendenza di Malta
32. Malta repubblica
33. Adesione di Malta all'Unione europea
34. Referendum sul divorzio a Malta
35. Unioni civili a Malta
36. Matrimonio egualitario a Malta
37. Referendum sul divorzio a San Marino
38. Referendum sull'aborto a San Marino
39. Voto alle donne a San Marino
40. Concilio Vaticano II
41. Revisione del Concordato
42. Contestazione studentesca
43. Rivoluzione sessuale
44. Movimento operaio
45. Movimento studentesco
46. Girotondi
47. Popolo viola
48. V-Day
49. Movimento antinucleare
50. Occupazione delle università
51. Movimento per i diritti civili
52. Movimento omosessuale
53. Movimento Lgbt
54. Riforma della scuola media unica
55. Divorzio breve
56. Legge sul biotestamento
57. Abolizione del servizio militare obbligatorio
58. Sciopero generale
59. Marcia della pace
60. Iniziativa Schwarzenbach

### K2401_01 – Cita autori di fantascienza o fantasy
Granice: Autori che scrivono prevalentemente fantascienza o fantasy, di qualsiasi Paese ed epoca; conta anche chi è morto; non conta chi ha scritto solo occasionalmente un libro di genere.
Osnovni popis: J. R. R. Tolkien; J. K. Rowling; Jules Verne; H. G. Wells; Isaac Asimov; George R. R. Martin; Mary Shelley; Michael Ende; Frank Herbert; Arthur C. Clarke; Ray Bradbury; Douglas Adams; Ursula K. Le Guin; Philip K. Dick; Stanisław Lem; Terry Pratchett; Neil Gaiman; Aldous Huxley; Robert A. Heinlein; Anne McCaffrey; Andrzej Sapkowski; Licia Troisi; Karel Čapek; William Gibson
Novi:
1. Valerio Evangelisti
2. Lino Aldani
3. Vittorio Curtoni
4. Robert Silverberg
5. Larry Niven
6. Orson Scott Card
7. Dan Simmons
8. Iain M. Banks
9. Alastair Reynolds
10. Vernor Vinge
11. Kim Stanley Robinson
12. Octavia Butler
13. N. K. Jemisin
14. Brandon Sanderson
15. Robert Jordan
16. Patrick Rothfuss
17. Joe Abercrombie
18. Raymond E. Feist
19. David Eddings
20. Terry Brooks
21. Robin Hobb
22. Jim Butcher
23. Cornelia Funke
24. Christopher Paolini
25. Diana Wynne Jones
26. Susanna Clarke
27. Marion Zimmer Bradley
28. C. S. Lewis
29. Lord Dunsany
30. Edgar Rice Burroughs
31. Philip José Farmer
32. Fredric Brown
33. Jack Vance
34. Roger Zelazny
35. Harlan Ellison
36. Theodore Sturgeon
37. A. E. van Vogt
38. Alfred Bester
39. Poul Anderson
40. Clifford D. Simak
41. Samuel R. Delany
42. Brian Aldiss
43. J. G. Ballard
44. John Wyndham
45. Olaf Stapledon
46. Arkadij e Boris Strugackij
47. Michael Moorcock
48. Lois McMaster Bujold
49. Andy Weir
50. Ted Chiang
51. Liu Cixin
52. Ann Leckie
53. Suzanne Collins
54. Veronica Roth
55. Rick Riordan
56. Walter Moers
57. Kai Meyer
58. Andreas Eschbach
59. Philip Pullman
60. Neal Stephenson
61. Lewis Carroll
62. L. Frank Baum
63. Gene Wolfe

### K2401_02 – Cita poeti famosi
Granice: Poeti la cui opera principale è la poesia o il poema in versi, di qualsiasi Paese ed epoca; non contano cantautori né drammaturghi puri.
Osnovni popis: Dante Alighieri; William Shakespeare; Omero; Virgilio; Ovidio; Orazio; Catullo; Saffo; Francesco Petrarca; Giacomo Leopardi; Ugo Foscolo; Alessandro Manzoni; Giosuè Carducci; Giovanni Pascoli; Giuseppe Ungaretti; Eugenio Montale; Trilussa; Johann Wolfgang von Goethe; Friedrich Schiller; Friedrich Hölderlin; Heinrich Heine; Rainer Maria Rilke; Lord Byron; John Keats; Percy Bysshe Shelley; William Wordsworth; William Blake; Walt Whitman; Emily Dickinson; Edgar Allan Poe; Charles Baudelaire; Arthur Rimbaud; Paul Verlaine; Stéphane Mallarmé; Fernando Pessoa; Federico García Lorca; Antonio Machado; Pablo Neruda; Aleksandr Puškin; Michail Lermontov; T. S. Eliot; William Butler Yeats; Rumi; Hafez; Omar Khayyam; Rabindranath Tagore; Li Bai; Matsuo Bashō
Novi:
1. Gabriele D'Annunzio
2. Umberto Saba
3. Salvatore Quasimodo
4. Cesare Pavese
5. Pier Paolo Pasolini
6. Alda Merini
7. Franco Fortini
8. Edoardo Sanguineti
9. Andrea Zanzotto
10. Mario Luzi
11. Attilio Bertolucci
12. Sandro Penna
13. Vittorio Sereni
14. Giorgio Caproni
15. Amelia Rosselli
16. Patrizia Cavalli
17. Valerio Magrelli
18. Vittoria Colonna
19. Gaspara Stampa
20. Torquato Tasso
21. Ludovico Ariosto
22. Matteo Maria Boiardo
23. Luigi Pulci
24. Angelo Poliziano
25. Lorenzo de' Medici
26. Guido Cavalcanti
27. Guido Guinizzelli
28. Cecco Angiolieri
29. Jacopone da Todi
30. Giuseppe Gioachino Belli
31. Carlo Porta
32. Giuseppe Parini
33. Vittorio Alfieri
34. Arrigo Boito
35. Guido Gozzano
36. Dino Campana
37. Aldo Palazzeschi
38. Filippo Tommaso Marinetti
39. Camillo Sbarbaro
40. Clemente Rebora
41. Giorgio Orelli
42. Fabio Pusterla
43. Alberto Nessi
44. Dun Karm Psaila
45. Rużar Briffa
46. Gottfried Keller
47. Conrad Ferdinand Meyer
48. Albrecht von Haller
49. Dylan Thomas
50. Robert Frost
51. Ezra Pound
52. Sylvia Plath
53. Wisława Szymborska
54. Czesław Miłosz
55. Anna Achmatova
56. Marina Cvetaeva
57. Osip Mandel'štam
58. Boris Pasternak
59. Vladimir Majakovskij
60. Sergej Esenin
61. Paul Celan
62. Georg Trakl
63. Else Lasker-Schüler
64. Gottfried Benn
65. Novalis
66. Joseph von Eichendorff
67. Eduard Mörike
68. Ingeborg Bachmann
69. Allen Ginsberg
70. Langston Hughes
71. Maya Angelou
72. Seamus Heaney
73. W. H. Auden
74. Philip Larkin
75. Ted Hughes
76. Robert Burns
77. Alfred Tennyson
78. Robert Browning
79. John Milton
80. John Donne
81. Samuel Taylor Coleridge
82. Alexander Pope
83. Geoffrey Chaucer
84. Lucrezio
85. Properzio
86. Tibullo
87. Lucano
88. Stazio
89. Giovenale
90. Marziale
91. Pindaro
92. Esiodo
93. Alceo
94. Anacreonte
95. Callimaco
96. Apollonio Rodio
97. Guillaume Apollinaire
98. Alfred de Musset
99. Paul Éluard
100. Jacques Prévert
101. Louis Aragon
102. Alphonse de Lamartine
103. Gérard de Nerval
104. Jorge Luis Borges
105. Octavio Paz
106. Mario Benedetti
107. Vicente Huidobro
108. Gabriela Mistral
109. César Vallejo
110. Rubén Darío
111. Rafael Alberti
112. Luís de Camões
113. Konstantinos Kavafis
114. Odysseas Elytis
115. Giorgos Seferis
116. Jannis Ritsos
117. Adonis
118. Mahmud Darwish
119. Nâzım Hikmet
120. Kahlil Gibran
121. Kabir
122. Kobayashi Issa

### K2402_01 – Cita un soprannome noto di una città o di una regione della zona.
Granice: Solo soprannomi d'uso comune (es. "La Superba"); non nomi ufficiali, non nomi di Stati, province o cantoni.
Osnovni popis: La Città Eterna; La Superba; La Serenissima; Capitale morale; La Dotta; La Grassa; Partenope; Fior del Mediterraneo; Isola dei Cavalieri; Città del Giglio; Città del Santo; Cuore verde d'Italia; Città Umilissima
Novi:
1. Regina dell'Adriatico
2. La Madonnina
3. La Rossa
4. Città delle torri
5. Firenze del Sud
6. Città dei Sassi
7. Perla dell'Adriatico
8. Roma delle Alpi
9. Città Silenziosa (Silent City)
10. Città Vittoriosa
11. Città Invitta
12. Città Cospicua
13. Capitale olimpica
14. Città federale
15. Antica Terra della Libertà
16. Conca d'Oro
17. Belpaese (Bel Paese)
18. Stivale
19. Città del Palio
20. Città dei baci
21. Città dei mosaici
22. Città del violino
23. Città dello Stretto
24. Piccola Vienna
25. Città dei Dogi
26. Culla del Rinascimento
27. Città dei Papi
28. Città del Concilio
29. Isola di Calipso
30. Terra della Libertà
31. Isola dei nuraghi
32. Trinacria
33. Capitale del caffè
34. Città degli orsi
35. Tacco d'Italia
36. Porta d'Oriente
37. Perla del Mediterraneo

### K2402_02 – Cita una varietà dialettale o una lingua di minoranza locale della zona.
Granice: Solo dialetti e lingue regionali o di minoranza (es. "Friulano"); non le lingue ufficiali nazionali come italiano, francese, tedesco, inglese o maltese.
Osnovni popis: Sardo; Napoletano; Siciliano; Veneto; Friulano; Romancio; Ladino; Romanesco; Genovese; Piemontese; Lombardo; Schwiizerdütsch; Romagnolo; Emiliano; Franco-provenzale; Occitano; Sloveno; Ticinese; Arbëresh; Walser; Grico; Cimbro; Mòcheno; Alguerese; Tabarchino
Novi:
1. Pugliese
2. Calabrese
3. Abruzzese
4. Marchigiano
5. Umbro
6. Toscano
7. Fiorentino
8. Livornese
9. Pisano
10. Senese
11. Bolognese
12. Ferrarese
13. Parmigiano
14. Reggiano
15. Modenese
16. Mantovano
17. Bresciano
18. Bergamasco
19. Milanese
20. Comasco
21. Valtellinese
22. Trentino
23. Sudtirolese (Tedesco sudtirolese)
24. Valdostano
25. Gardenese
26. Fassano
27. Badiotto
28. Ampezzano
29. Cadorino
30. Bellunese
31. Trevigiano
32. Padovano
33. Veronese
34. Vicentino
35. Istroveneto
36. Istriano
37. Triestino
38. Gradese
39. Sassarese
40. Gallurese
41. Campidanese
42. Logudorese
43. Nuorese
44. Salentino
45. Barese
46. Foggiano
47. Lucano
48. Molisano
49. Lunigianese
50. Cilentano
51. Catanese
52. Palermitano
53. Messinese
54. Berndeutsch
55. Baseldeutsch
56. Zürichdeutsch
57. Walliserdeutsch
58. Bündnerdeutsch
59. Svizzero tedesco
60. Poschiavino
61. Bregagliotto
62. Sursilvano
63. Vallader
64. Puter
65. Surmiran
66. Sutsilvano
67. Rumantsch Grischun
68. Jenisch
69. Gozitano (Għawdxi)
70. Lombardo alpino
71. Croato molisano
72. Gallo-italico di Sicilia
73. Livinallese

### K2403_01 – Cita tipi di libri o pubblicazioni (non titoli singoli)
Granice: Conta un genere o tipo di pubblicazione stampata o digitale, come atlante o fumetto; non contano titoli singoli, autori o generi letterari come giallo o fantasy.
Osnovni popis: Atlante; Libro di cucina; Enciclopedia; Fumetto; Romanzo; Dizionario; Guida turistica; Libro di testo; Diario; Biografia; Rivista; Quotidiano; Catalogo; Antologia; Libro illustrato; Manga; Saggio; Raccolta di poesie; Libretto d'istruzioni; Messale; Guida telefonica; Bugiardino
Novi:
1. Libro per bambini
2. Libro pop-up
3. Libro tattile
4. Libro da colorare
5. Libro di favole
6. Raccolta di fiabe
7. Racconto
8. Raccolta di racconti
9. Novella
10. Poema
11. Opera teatrale
12. Copione
13. Libretto d'opera
14. Sceneggiatura
15. Memorie
16. Epistolario
17. Cronaca
18. Manuale
19. Prontuario
20. Vademecum
21. Annuario
22. Almanacco
23. Calendario
24. Agenda
25. Rubrica
26. Album
27. Album di figurine
28. Libro fotografico
29. Catalogo d'arte
30. Libro d'arte
31. Glossario
32. Grammatica
33. Quaderno
34. Eserciziario
35. Sussidiario
36. Abbecedario
37. Sillabario
38. Libro di preghiere
39. Breviario
40. Bibbia
41. Dispensa
42. Tesi di laurea
43. Atti di convegno
44. Rivista scientifica
45. Settimanale
46. Mensile
47. Bollettino
48. Opuscolo
49. Pieghevole
50. Brochure
51. Volantino
52. Libretto
53. Graphic novel
54. Fotoromanzo
55. Audiolibro
56. E-book
57. Libro-gioco
58. Libro cartonato
59. Libro in braille
60. Libro sensoriale
61. Mappa
62. Spartito
63. Libro di storia
64. Libro di viaggio

### K2403_02 – Cita libri che sono diventati film
Granice: Conta solo il titolo del libro come opera letteraria, non il titolo del film; il libro deve essere stato adattato come film noto e l'adattamento deve esistere.
Osnovni popis: Pinocchio; Il Signore degli Anelli; Dracula; Il nome della rosa; Gomorra; Don Camillo; Il conte di Montecristo; Heidi; Piccole donne; Cuore; Il Gattopardo; Il Decameron; Io non ho paura
Novi:
1. Il giardino dei Finzi-Contini
2. La ciociara
3. Cristo si è fermato a Eboli
4. Il postino
5. I promessi sposi
6. Il deserto dei Tartari
7. Se questo è un uomo
8. La tregua
9. Il buio oltre la siepe
10. Gli indifferenti
11. Il conformista
12. Il piccolo principe
13. Alice nel Paese delle Meraviglie
14. Il Mago di Oz
15. Peter Pan
16. Il giro del mondo in 80 giorni
17. Ventimila leghe sotto i mari
18. Viaggio al centro della Terra
19. I tre moschettieri
20. I miserabili
21. Notre-Dame de Paris
22. Madame Bovary
23. Anna Karenina
24. Guerra e pace
25. Delitto e castigo
26. Il dottor Živago
27. Orgoglio e pregiudizio
28. Jane Eyre
29. Cime tempestose
30. Frankenstein
31. Lo Hobbit
32. Harry Potter e la pietra filosofale
33. Il codice da Vinci
34. Il diavolo veste Prada
35. Il grande Gatsby
36. Via col vento
37. Il Padrino
38. Il vecchio e il mare
39. Pippi Calzelunghe
40. L'isola del tesoro
41. Moby Dick
42. Il libro della giungla
43. Il richiamo della foresta
44. Zanna Bianca
45. Le avventure di Tom Sawyer
46. Oliver Twist
47. Canto di Natale
48. Il fu Mattia Pascal
49. Il silenzio degli innocenti
50. Il profumo
51. Il tamburo di latta
52. La storia infinita
53. Momo
54. Romeo e Giulietta
55. Amleto
56. Otello
57. Macbeth
58. Il giardino segreto
59. Fahrenheit 451
60. 1984
61. Il signore delle mosche
62. Shining
63. It
64. Misery
65. Carrie
66. Il miglio verde
67. Lolita

### K2404_01 – Cita un tipo di emoji o di emoticon molto diffuso (faccina, gesto, cuore o simbolo)
Granice: Conta solo il nome di un tipo di faccina, gesto o simbolo emoji/emoticon; non app, tastiere, marchi o singole versioni grafiche.
Osnovni popis: Faccina sorridente; Pollice in su; Cuore; Faccina che piange dalle risate; Occhiolino; Faccina con occhi a cuore; Faccina che piange; Faccina arrabbiata; Pollice in giù; Fuoco; Stella; Bacio; Cacca sorridente; Faccina con monocolo
Novi:
1. Faccina che ride
2. Faccina sorridente con occhi sorridenti
3. Faccina con occhiali da sole
4. Faccina pensierosa
5. Faccina che dorme
6. Faccina spaventata
7. Faccina imbarazzata
8. Faccina arrossita
9. Faccina con l'aureola
10. Faccina diavolo
11. Faccina che fa la linguaccia
12. Faccina nauseata
13. Faccina con mascherina
14. Faccina con mano sulla bocca
15. Faccina neutra
16. Faccina triste
17. Faccina delusa
18. Faccina preoccupata
19. Faccina che urla
20. Faccina che sbadiglia
21. Faccina nerd
22. Faccina clown
23. Fantasma
24. Robot
25. Alieno
26. Scimmia che si copre gli occhi
27. Mani che applaudono
28. Mani giunte
29. Mano che saluta
30. Segno OK
31. Segno di vittoria
32. Pugno
33. Muscolo
34. Occhi
35. Cuore spezzato
36. Cento
37. Brillantini
38. Coriandoli
39. Palloncino
40. Regalo
41. Torta di compleanno
42. Fiore
43. Rosa
44. Teschio
45. Sole
46. Luna
47. Arcobaleno
48. Bomba
49. Zzz
50. Gatto sorridente
51. Unicorno
52. Pizza
53. Hamburger
54. Brindisi
55. Pallone da calcio
56. Razzo
57. Faccina con la lingua fuori

### K2404_02 – Cita un tasto o un simbolo stampato su una tastiera
Granice: Conta un tasto (anche di funzione) o un segno presente su una tastiera; non i nomi di singole lettere o cifre e non le funzioni dei programmi.
Osnovni popis: Invio; Maiuscole; Barra spaziatrice; Tabulazione; Chiocciola; Cancelletto; Euro; Canc; Backspace; Blocco maiuscole; Esc; Ctrl; Alt; Tasto Windows; E commerciale; Asterisco; Percento; Dollaro; Barra; Barra rovesciata; Trattino basso; Virgolette; Apostrofo; Punto esclamativo; Punto interrogativo; Sterlina; Alt Gr; Parentesi graffe; Parentesi quadre; Tilde; Accento circonflesso; Pagina su; Pagina giù; Home; Fine; Stamp; Tasto Menu; Pausa
Novi:
1. Frecce direzionali
2. Freccia su
3. Freccia giù
4. Freccia sinistra
5. Freccia destra
6. Tasti funzione
7. F1
8. F5
9. F11
10. F12
11. Fn
12. Insert
13. Blocco numerico (Bloc Num)
14. Blocco scorrimento
15. Punto
16. Virgola
17. Punto e virgola
18. Due punti
19. Trattino
20. Più
21. Meno
22. Uguale
23. Maggiore
24. Minore
25. Parentesi tonde
26. Barra verticale
27. Accento grave
28. Accento acuto
29. Command (Cmd)
30. Option
31. Tastierino numerico
32. Scroll Lock
33. Num Lock
34. Cancella
35. Maiusc

### K2405_02 – Cita una parola internazionale che si capisce quasi ovunque senza doverla tradurre
Granice: Parole uguali o quasi uguali in molte lingue del mondo, come taxi o hotel; non contano parole che esistono solo in italiano
Osnovni popis: Taxi; Hotel; Pizza; Computer; Sport; Bus; Film; Tram; Caffè; Espresso; Pasta; Bar; Stop; OK
Novi:
1. Radio
2. Telefono
3. Televisione
4. Internet
5. Email
6. Ciao
7. Hamburger
8. Hot dog
9. Ketchup
10. Cinema
11. Tennis
12. Football
13. Golf
14. Rugby
15. Jazz
16. Rock
17. Pop
18. Hip hop
19. Cocktail
20. Menu
21. Ristorante
22. Motel
23. Metro
24. Aeroporto
25. Banca
26. Parking
27. Mamma
28. Papà
29. Baby
30. Boss
31. Show
32. Shopping
33. Weekend
34. Online
35. Smartphone
36. Tablet
37. Laptop
38. Selfie
39. Wi-Fi
40. Spaghetti
41. Cappuccino
42. Sauna
43. Zero
44. Amen
45. Coca-Cola
46. Whisky
47. Vodka
48. Champagne
49. Banana
50. Tè
51. Cioccolato
52. Pizzeria
53. Opera
54. Stadio
55. Auto
56. Stazione
57. Università
58. Bye bye
59. Wow
60. Mini
61. Super
62. Sandwich
63. Yoga
64. Karaoke
65. Sushi
66. Kebab
67. Tango
68. Samba
69. Zombie
70. Robot
71. Pub
72. Chat
73. Link
74. Like
75. Software
76. App
77. Video
78. Audio
79. Foto
