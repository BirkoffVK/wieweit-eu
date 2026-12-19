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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0801_01 – Cita un marchio di elettrodomestici per la casa venduto in Italia, Svizzera, Malta, San Marino o Vaticano
Granice: Solo nomi di marchi di apparecchi per la casa; non negozi, catene di vendita o marche di alimenti e caffè.
Osnovni popis: Bosch; Siemens; Miele; Electrolux; AEG; Zanussi; Whirlpool; Indesit; Ariston; Candy; Hoover; Smeg; De'Longhi; Philips; Braun; Kenwood; Moulinex; Rowenta; Tefal; Krups; Hotpoint; Beko; Haier; Samsung; LG; Thermomix; Vorwerk; Ariete; Girmi; Russell Hobbs; Dyson; Gorenje; Bauknecht; Liebherr; Neff; Sharp; Panasonic; Nespresso; Gaggia; Imetec; Hisense; Grundig; Ignis; Rex
Novi:
1. Kärcher
2. Saeco
3. Jura
4. V-Zug
5. Schulthess
6. Severin
7. Clatronic
8. Polti
9. iRobot
10. Xiaomi
11. Elica
12. KitchenAid
13. Olimpia Splendid
14. Ardes
15. Laica
16. Silvercrest
17. Folletto
18. Nilfisk
19. Bissell
20. Roborock
21. Toshiba
22. Midea
23. Daewoo
24. Bompani
25. Franke
26. Faber
27. Teka
28. Fagor
29. Bertazzoni
30. Magimix
31. Ninja
32. Argo
33. Vortice
34. Beghelli
35. Breville
36. Asko
37. Amica
38. Zerowatt
39. Zoppas
40. Vestel
41. Constructa
42. Gaggenau
43. Bomann
44. Brandt
45. Lofra
46. Ecovacs
47. Dreame
48. Telefunken
49. Atag
50. Pitsos
51. Zanker
52. Küppersbusch
53. Philco
54. Sauter
55. Domo
56. Tristar
57. Blaupunkt

### K0801_02 – Cita un alimento o una bevanda che si può scaldare o cuocere nel microonde in Italia, Svizzera, Malta, San Marino o Vaticano
Granice: Solo cibi e bevande; non stoviglie, contenitori o apparecchi.
Osnovni popis: Pasta; Latte; Acqua; Caffè; Zuppa; Minestra; Brodo; Pizza; Riso; Risotto; Patate; Verdure; Popcorn; Uova; Pesce; Pollo; Carne; Pane; Focaccia; Lasagne; Tortellini; Gnocchi; Polenta; Cioccolato; Burro; Formaggio; Avena; Tè; Castagne; Vino
Novi:
1. Cioccolata calda
2. Cornetto (brioche; croissant)
3. Sugo (salsa di pomodoro)
4. Ragù
5. Fagioli
6. Parmigiana
7. Pasta al forno
8. Minestrone
9. Ravioli
10. Hamburger
11. Salsiccia
12. Wurstel
13. Cappuccino
14. Panino
15. Piadina
16. Cannelloni
17. Piselli
18. Zucca
19. Broccoli
20. Salmone
21. Cotoletta
22. Arrosto
23. Tisana (infuso)
24. Camomilla
25. Budino
26. Torta
27. Couscous
28. Canederli
29. Arancini
30. Fonduta
31. Hot dog
32. Lenticchie
33. Passato di verdura
34. Pasta e fagioli
35. Mela
36. Besciamella
37. Toast
38. Mais
39. Spinaci
40. Carote
41. Cavolfiore
42. Asparagi
43. Cozze
44. Merluzzo
45. Frittata
46. Pancake
47. Quinoa
48. Marshmallow
49. Patata dolce
50. Supplì
51. Cotechino
52. Zampone
53. Kebab
54. Falafel
55. Ceci

### K0802_01 – Cita un alimento che si cuoce in acqua bollente.
Granice: Cibi che si lessano o cuociono in acqua bollente o sobbollente, anche come ingrediente; non intere ricette.
Osnovni popis: Pasta; Riso; Uova; Patate; Gnocchi; Tortellini; Ravioli; Fagioli; Ceci; Lenticchie; Broccoli; Cavolfiore; Carote; Spinaci; Asparagi; Polpo; Cotechino
Novi:
1. Würstel (wurstel)
2. Fagiolini
3. Mais (pannocchia)
4. Castagne
5. Gamberi
6. Farro
7. Orzo
8. Polenta
9. Pollo
10. Canederli
11. Agnolotti
12. Cappelletti
13. Salsiccia
14. Bietole
15. Cicoria
16. Piselli
17. Fave
18. Cavolo
19. Cavolini di Bruxelles
20. Barbabietola
21. Cozze
22. Aragosta
23. Granchio
24. Baccalà
25. Semolino
26. Gallina
27. Quinoa
28. Cardi
29. Strangolapreti
30. Passatelli
31. Zucchine
32. Cime di rapa
33. Merluzzo
34. Sedano rapa
35. Prosciutto cotto
36. Finocchi
37. Topinambur
38. Bulgur
39. Crauti
40. Pizzoccheri
41. Casoncelli
42. Couscous

### K0802_02 – Cita un alimento che si cucina in padella.
Granice: Solo cibi da friggere, rosolare o saltare in padella; non intere ricette e non piatti composti.
Osnovni popis: Uova; Patate; Bistecca; Salsiccia; Pancetta; Cipolla; Funghi; Zucchine; Melanzane; Peperoni; Gamberi; Calamari; Pollo; Crêpe; Würstel; Spinaci; Tofu; Pomodori verdi
Novi:
1. Cotoletta
2. Pesce
3. Hamburger
4. Scaloppine
5. Fiori di zucca
6. Bacon
7. Fegato
8. Tacchino
9. Salmone
10. Trota
11. Sogliola
12. Merluzzo
13. Tonno
14. Seppie
15. Radicchio
16. Cicoria
17. Broccoli
18. Asparagi
19. Pomodori
20. Fagiolini
21. Cavolfiore
22. Provola
23. Scamorza
24. Aglio
25. Gnocchi
26. Pasta
27. Riso
28. Filetto
29. Speck
30. Coniglio
31. Agnello
32. Carote
33. Porri
34. Mais
35. Pane
36. Prosciutto
37. Peperoncino
38. Costata
39. Costine
40. Tempeh
41. Seitan
42. Branzino
43. Zucca

### K0803_01 – Cita un fiore che si coltiva in giardino in Svizzera, Italia, Malta o San Marino.
Granice: Solo fiori da giardino (anche in vaso); non alberi, non ortaggi, non erbe aromatiche.
Osnovni popis: Rosa; Tulipano; Girasole; Margherita; Garofano; Geranio; Petunia; Dalia; Begonia; Gerbera; Lavanda; Giglio; Peonia; Ortensia; Crisantemo; Viola del pensiero; Ciclamino; Iris; Narciso; Calendula; Papavero; Anemone; Gladiolo; Fiordaliso; Verbena; Primula; Bocca di leone; Nasturzio; Zinnia; Surfinia
Novi:
1. Bougainvillea (buganvillea)
2. Ranuncolo
3. Camelia
4. Azalea
5. Gelsomino
6. Glicine
7. Mughetto
8. Nontiscordardimé
9. Violetta
10. Ibisco
11. Bucaneve
12. Croco
13. Giacinto
14. Stella alpina (edelweiss)
15. Genziana
16. Fucsia
17. Tagete
18. Orchidea
19. Campanula
20. Malvarosa
21. Calla
22. Fresia
23. Impatiens
24. Elleboro (rosa di Natale)
25. Giunchiglia
26. Muscari
27. Clematide
28. Rododendro
29. Ginestra
30. Cosmea
31. Aster
32. Digitale
33. Speronella (delphinium)
34. Echinacea
35. Rudbeckia
36. Agapanto
37. Amaryllis
38. Aquilegia
39. Malva
40. Lupino
41. Forsythia
42. Gipsofila
43. Lobelia
44. Pervinca
45. Cineraria
46. Ipomea
47. Phlox
48. Semprevivo
49. Allium
50. Nigella
51. Passiflora
52. Lantana
53. Astilbe
54. Salvia ornamentale
55. Statice
56. Agerato
57. Cleome
58. Acanto
59. Sedum
60. Fritillaria

### K0803_02 – Cita un albero da frutto o un arbusto da bacche coltivato in Svizzera, Italia, Malta o San Marino.
Granice: Solo piante da frutto da giardino: alberi, arbusti e piccoli frutti che danno frutti commestibili; non ortaggi, non fiori.
Osnovni popis: Melo; Pero; Fragola; Ciliegio; Pesco; Fico; Vite; Olivo; Arancio; Limone; Albicocco; Susino; Melograno; Mandorlo; Noce; Lampone; Mirtillo; Ribes; Mora; Castagno; Nocciolo; Melo cotogno; Mandarino; Fico d'India; Nespolo; Uva spina; Sambuco
Novi:
1. Kiwi (actinidia)
2. Cachi (kaki)
3. Pesco noce (nettarina)
4. Amarena (ciliegio acido)
5. Pompelmo
6. Bergamotto
7. Cedro
8. Kumquat
9. Carrubo
10. Pistacchio
11. Giuggiolo
12. Corbezzolo
13. Gelso
14. Mirtillo rosso
15. Fragola di bosco
16. Goji
17. Dattero (palma da datteri)
18. Sorbo
19. Azzeruolo
20. Chinotto
21. Rosa canina
22. Avocado
23. Lime
24. Percoco
25. Aronia
26. Olivello spinoso
27. Feijoa
28. Banano
29. Mirto
30. Marasco

### K0804_01 – Cita un mobile o un oggetto che si trova in una camera da letto
Granice: Solo mobili e biancheria da letto che si trovano in una camera da letto; niente oggetti da bagno o da cucina.
Osnovni popis: Letto; Armadio; Comodino; Materasso; Cuscino; Lenzuolo; Coperta; Federa; Piumone; Trapunta; Cassettiera; Testiera; Copriletto; Letto a castello; Tappeto; Specchio; Lampada da comodino; Coprimaterasso; Rete del letto; Baule ai piedi del letto
Novi:
1. Sveglia
2. Cabina armadio
3. Tende
4. Toeletta
5. Plaid
6. Copripiumino
7. Poltrona
8. Scarpiera
9. Appendiabiti
10. Cassapanca
11. Settimanale
12. Tenda oscurante
13. Culla
14. Lettino
15. Sedia
16. Scrivania
17. Termocoperta
18. Zanzariera
19. Lenzuolo con angoli
20. Radiosveglia
21. Pouf
22. Baldacchino
23. Cuscino cervicale
24. Guardaroba
25. Doghe
26. Pantofole
27. Sgabello
28. Mensola
29. Libreria
30. Quadro
31. Paravento

### K0804_02 – Cita un oggetto decorativo che si appende a una parete o si espone in casa
Granice: Solo oggetti puramente decorativi, appesi a una parete o posati in casa; niente mobili, lampade né oggetti d'uso quotidiano.
Osnovni popis: Quadro; Specchio; Vaso; Orologio a muro; Cornice; Candela; Mensola; Arazzo; Statuetta; Centrotavola; Stampa; Pannello decorativo; Maschera veneziana
Novi:
1. Crocifisso
2. Poster
3. Fotografia
4. Scultura
5. Piatto decorativo (piatto da parete)
6. Presepe
7. Statua
8. Candelabro
9. Ceramica
10. Vetro di Murano
11. Orologio a cucù
12. Icona
13. Bomboniera
14. Trofeo
15. Busto
16. Fiori secchi
17. Ventaglio
18. Portacandele
19. Globo di neve
20. Mappamondo
21. Conchiglie
22. Cornicello portafortuna
23. Maiolica
24. Souvenir
25. Clessidra
26. Ghirlanda
27. Acchiappasogni
28. Modellino di nave
29. Coppa
30. Madonnina
31. Fiori finti
32. Ricamo incorniciato
33. Veliero in bottiglia
34. Targa
35. Santino
36. Ex voto
37. Murales

### K0806_01 – Cita un ingrediente che si usa per fare una torta.
Granice: Solo ingredienti da mettere nell'impasto o nella farcia e nella copertura; non utensili, teglie, forni, piatti già pronti né marche; le spezie non contano.
Osnovni popis: farina; zucchero; uova; burro; latte; lievito; sale; olio; cacao; cioccolato; miele; mandorle; nocciole; panna; ricotta; mascarpone; yogurt; limone; arancia; uvetta; frutta candita; mele; pere; fragole; frutti di bosco; marmellata; amido di mais; bicarbonato; zucca; pinoli; pistacchi; noci; albicocche; ciliegie; pesche
Novi:
1. zucchero a velo
2. albumi
3. tuorli
4. zucchero di canna
5. zucchero vanigliato
6. fecola di patate
7. cioccolato bianco
8. crema pasticcera
9. glassa
10. panna montata
11. carote
12. banane
13. cocco (cocco grattugiato)
14. caffè
15. rum
16. caramello
17. colla di pesce (gelatina)
18. marzapane
19. crema di nocciole
20. frutta secca
21. estratto di vaniglia (vanillina)
22. farina di cocco
23. formaggio fresco
24. latte condensato
25. Marsala
26. ribes
27. prugne
28. sciroppo d'acero
29. semi di papavero
30. fiocchi d'avena
31. granella di zucchero
32. codette
33. pasta di zucchero
34. farina integrale
35. lievito di birra
36. savoiardi
37. amaretti
38. biscotti
39. castagne
40. frutta fresca
41. ananas
42. Alchermes
43. fichi
44. datteri
45. kiwi
46. panna acida
47. latticello
48. agar agar
49. farina di riso
50. farina di farro
51. semolino
52. ammoniaca per dolci
53. melassa
54. sciroppo d'agave
55. colorante alimentare

### K0901_01 – Cita una crema o una salsa da spalmare sul pane, diffusa in almeno due paesi della regione.
Granice: Solo prodotti da spalmare direttamente sul pane (creme, confetture, burro, formaggi spalmabili); non piatti cotti, non pani o prodotti da forno.
Osnovni popis: Nutella; Burro; Marmellata; Miele; Formaggio spalmabile; Hummus; Patè; Gianduia; Burro di arachidi; Nocciolata; Lardo; Kunserva
Novi:
1. Crema al cioccolato (cioccolato spalmabile)
2. Crema di pistacchio
3. Robiola
4. 'Nduja
5. Patè di olive (olivada)
6. Margarina
7. Tahini
8. Stracchino (crescenza)
9. Ricotta
10. Patè di tonno
11. Patè di fegato
12. Crema di carciofi
13. Pesto
14. Guacamole
15. Composta di frutta
16. Crema di marroni
17. Strutto
18. Ovomaltine
19. Senape
20. Maionese
21. Crema di mandorle
22. Burro di mandorle
23. Salame spalmabile
24. Crema di peperoni
25. Crema di funghi
26. Tapenade
27. Gelatina di frutta
28. Dulce de leche
29. Bigilla

### K0901_02 – Cita un piatto preparato con il pane come ingrediente principale, diffuso in almeno due paesi della regione.
Granice: Solo piatti cotti o preparati in cui il pane è l'ingrediente principale; non tipi di pane, non semplice pane con un condimento.
Osnovni popis: Panzanella; Ribollita; Pappa al pomodoro; Pancotto; Acquacotta; Canederli; Pan perduto; Ħobż biż-żejt; Ftattat ħobż; Brotsuppe; Budino di pane
Novi:
1. Zuppa pavese
2. Panada
3. Passatelli
4. Mozzarella in carrozza
5. Pane frattau
6. Fotzelschnitten (fotzelschnitte)
7. Käseschnitte (croûte au fromage)
8. Zuppa valpellinese
9. Strangolapreti
10. Torta di pane
11. Pane cotto
12. Zuppa gallurese
13. Suppa cuata
14. Sformato di pane
15. Frisella

### K0902_01 – Cita un piatto in cui l'uovo è l'ingrediente principale.
Granice: Solo piatti in cui l'uovo è l'ingrediente principale. Non contano la pasta all'uovo, i dolci o le torte in cui l'uovo è un ingrediente secondario, né le salse come la maionese.
Osnovni popis: Frittata; Uova al tegame; Uova strapazzate; Uova sode; Uova alla coque; Uova ripiene; Uova in camicia; Uova alla benedettina
Novi:
1. Uova al pomodoro (uova in purgatorio)
2. Uova al forno
3. Frittata di cipolle
4. Frittata di spaghetti
5. Frittata di zucchine
6. Frittata di patate
7. Frittatine
8. Stracciatella
9. Zuppa pavese
10. Uova alla fiorentina
11. Uova in cocotte
12. Frittata di asparagi
13. Frittata di erbe
14. Uova alla russa
15. Scotch egg
16. Shakshuka
17. Uova in trippa

### K0903_01 – Cita un piatto legato a una festa o a una ricorrenza, tradizionale in Italia, Malta, Svizzera, San Marino o Vaticano.
Granice: Solo piatti legati a una festività religiosa o civile o a una ricorrenza (Natale, Capodanno, Pasqua, Carnevale, San Giuseppe, Ognissanti ecc.). Non contano piatti di tutti i giorni, ingredienti singoli né prodotti industriali.
Osnovni popis: Panettone; Pandoro; Colomba pasquale; Pastiera napoletana; Agnello pasquale; Cotechino con lenticchie; Torrone; Baccalà alla vigilia; Capitone; Chiacchiere; Zeppole di San Giuseppe; Torta pasqualina; Cuccìa; Fave dei morti; Pan co' santi; Figolla; Prinjolata; Imbuljuta tal-kawkaw; Brunsli
Novi:
1. Uovo di Pasqua (uova di cioccolato)
2. Tortellini in brodo
3. Casatiello
4. Struffoli
5. Panforte
6. Ricciarelli
7. Frittelle di carnevale
8. Castagnole
9. Cappone
10. Frutta martorana (pasta reale)
11. Lenticchie
12. Zampone
13. Cappelletti in brodo
14. Cassata siciliana
15. Pandolce genovese
16. Lebkuchen
17. Läckerli (basler läckerli)
18. Mailänderli
19. Zimtsterne
20. Guetzli
21. Zopf (treccia)
22. Tronchetto di Natale (bûche de Noël)
23. Kwareżimal
24. Cicerchiata
25. Cavallucci
26. Pizzelle
27. Mostaccioli
28. Panpepato
29. Pangiallo
30. Galani
31. Crostoli
32. Graffe
33. Bignè di San Giuseppe
34. Sfinci di San Giuseppe
35. Pane dei morti
36. Caldarroste
37. Anguilla
38. Insalata di rinforzo
39. Capretto
40. Stollen
41. Birnbrot
42. Spitzbuben
43. Fastnachtschüechli
44. Pizza di Pasqua (pizza al formaggio)
45. Pinza
46. Fugassa veneziana
47. Fritole
48. Gubana
49. Presnitz
50. Buccellato
51. Sanguinaccio
52. Carbone dolce
53. Oca di San Martino
54. Qagħaq tal-għasel
55. Qagħaq tal-appostli
56. Sfrappole
57. Frittelle di San Giuseppe
58. Cuddura cu l'ova
59. Pupi di zucchero
60. Torta della Befana
61. Totenbeinli
62. Osterfladen
63. Tortano

### K0904_01 – Cita un frutto intero fresco che si trova nei supermercati di Italia, Svizzera, Malta e San Marino.
Granice: Frutti interi freschi venduti al supermercato; non succhi, non macedonie, non verdure, non varietà di mela.
Osnovni popis: Arancia; Banana; Mela; Pera; Limone; Mandarino; Clementina; Kiwi; Fragola; Uva; Pesca; Albicocca; Ciliegia; Prugna; Anguria; Melone; Ananas; Mango; Avocado; Papaia; Fico; Fico d'India; Cachi; Melograno; Lampone; Mirtillo; Lime; Pompelmo
Novi:
1. Nespola
2. Mora
3. Litchi
4. Dattero
5. Frutto della passione (maracuja)
6. Cocco
7. Pesca noce (nettarina)
8. Cantalupo (melone giallo)
9. Arancia rossa
10. Ribes
11. Mirtillo rosso
12. Frutto del drago (pitaya)
13. Physalis (alchechengi)
14. Nashi (pera asiatica)
15. Mandarancio
16. Pomelo
17. Kumquat
18. Mela cotogna
19. Uva spina
20. Guava
21. Mangostano
22. Carambola
23. Cedro
24. Bergamotto
25. Granadilla
26. Tamarillo
27. Feijoa
28. Kiwi giallo
29. Giuggiola
30. Rambutan
31. Fragola di bosco
32. Amarene

### K0905_02 – Cita una marca di acqua minerale o da tavola che si trova in questa regione. Solo nomi di marchi, non tipi di acqua o località.
Granice: 
Osnovni popis: San Pellegrino; Acqua Panna; San Benedetto; Levissima; Ferrarelle; Sant'Anna; Rocchetta; Recoaro; Fiuggi; Boario; Sangemini; Henniez; Valser; Rhäzüns; Passugger; Aproz; Eptinger
Novi:
1. Evian
2. Perrier
3. Lete
4. Uliveto
5. Lauretana
6. Norda
7. Egeria
8. Vitasnella
9. San Bernardo
10. Vittel
11. Volvic
12. Badoit
13. Arkina
14. Aquella
15. Gerolsteiner
16. Spa
17. Vera
18. Surgiva
19. Pejo
20. Levico
21. Gaudianello
22. Montecatini
23. Smeraldina
24. Guizza
25. Lilia
26. Maniva
27. Plose
28. Prata
29. Fonte Margherita
30. San Martino
31. Acqua di Nepi
32. Contrex
33. Adelbodner
34. Elmer
35. Apollinaris
36. Selters
37. Aquafina
38. Voss
39. ExxonWater
40. Bracca
41. Vallelonga
42. Fonti di Vinadio
43. Cutolo Rionero
44. Fonte Tavina
45. Ulmeta
46. Natía
47. Lauenen
48. Chaudfontaine
49. Fiji
50. Smartwater

### K0906_01 – Cita un marchio di biscotti o cookie venduto in almeno due paesi della regione.
Granice: Solo nomi di marchi (es. Mulino Bianco), non tipi di biscotto come frollini, digestive o cookie; il marchio deve essere venduto in almeno due paesi della regione.
Osnovni popis: Oreo; Lotus; McVitie's; Mulino Bianco; Loacker; Pavesi; Balocco; Bahlsen
Novi:
1. Kambly
2. Saiwa
3. Doria
4. Galbusera
5. Ringo
6. Plasmon
7. Misura
8. LU
9. Prince
10. Tuc
11. Belvita
12. Ritz
13. Wernli
14. Hug
15. Gentilini
16. Colussi
17. Bauli
18. Matilde Vicenzi
19. Lazzaroni
20. Delacre
21. Chips Ahoy
22. Walkers
23. Jacob's
24. Gullón
25. Roland
26. Läckerli Huus
27. Crich
28. Pick Up
29. Griesson
30. De Beukelaer
31. Maryland
32. Fox's
33. Tunnock's
34. Gerblé
35. Cuétara
36. Midor

### K1001_01 – Cita un accessorio per auto che si monta o si aggiunge dentro l'auto e si compra nei negozi.
Granice: Solo oggetti fisici da montare o aggiungere all'interno dell'auto, venduti nei negozi. Non contano ricambi del motore, comandi dell'abitacolo né servizi o abbonamenti.
Osnovni popis: Tappetini; Navigatore GPS; Copri-sedili; Tendina parasole; Supporto per smartphone; Caricatore da auto; Profumatore per auto; Seggiolino per bambini; Coprivolante; Cuscino lombare; Telecamera di bordo; Portabicchieri; Specchietto per bambini; Frigorifero portatile; Rete divisoria per cani
Novi:
1. Autoradio
2. Aspirapolvere da auto
3. Estintore
4. Giubbotto catarifrangente
5. Triangolo
6. Bloccasterzo (antifurto)
7. Sensori di parcheggio
8. Kit vivavoce (vivavoce bluetooth)
9. Allarme
10. Organizer per auto
11. Cuscino poggiatesta
12. Telecamera di retromarcia
13. Altoparlanti
14. Subwoofer
15. Trasmettitore FM
16. Adattatore accendisigari
17. Kit di pronto soccorso
18. Raschietto per ghiaccio
19. Cestino portarifiuti
20. Bracciolo
21. Tavolino da viaggio
22. Specchietto panoramico
23. Pomello del cambio
24. Amaca per cani
25. Pellicole oscuranti
26. Appendiabiti per auto
27. Ventilatore da auto
28. Cuccia da auto
29. Head-up display
30. Rete portaoggetti
31. Pedaliera sportiva

### K1001_02 – Cita un oggetto fisico che si tiene di solito nel vano portaoggetti davanti al passeggero.
Granice: Solo oggetti fisici tenuti comunemente nel vano portaoggetti del cruscotto. Non contano documenti né i loro dati legali, né oggetti che stanno di norma nel bagagliaio.
Osnovni popis: Occhiali da sole; Fazzoletti di carta; Caricabatterie; Carta stradale; Caramelle; Occhiali da vista; Accendino; Pacchetto di sigarette; Gomma da masticare; Torcia; Guanti; Monete per il parcheggio; Salviettine umidificate; Penna; Cerotti; Crema per le mani; Ombrellino pieghevole; Coltellino multiuso; Giocattolo per bambini
Novi:
1. Disco orario
2. Cavo USB
3. CD
4. Fusibili
5. Telecomando del cancello
6. Panno in microfibra
7. Igienizzante (gel disinfettante)
8. Lampadine di ricambio
9. Pile (batterie)
10. Cuffie
11. Auricolari
12. Matita
13. Taccuino (blocco note)
14. Custodia per occhiali
15. Chiavi di scorta
16. Telecomando garage
17. Telepass
18. Deodorante
19. Pettine
20. Burrocacao
21. Straccio
22. Antiappannante
23. Mascherina
24. Power bank
25. Portamonete
26. Agenda
27. Profumo
28. Specchietto
29. Spazzola
30. Rossetto
31. Guanti in lattice
32. Bussola
33. Posacenere
34. Libro
35. Rivista
36. Biglietti da visita
37. Sacchetti per il mal d'auto

### K1002_02 – Cita un modello di auto piccola da città o compatta, molto diffuso nei paesi della lega.
Granice: Nome del modello con la marca (non solo la marca). Ogni modello conta una volta. Modelli con nome di animale non contano.
Osnovni popis: Fiat 500; Fiat Punto; Fiat Uno; Fiat Seicento; Autobianchi A112; Smart ForTwo; Renault Twingo; Renault Clio; Renault 5; Toyota Aygo; Toyota Yaris; Volkswagen Polo; Ford Ka; Ford Fiesta; Opel Corsa; Peugeot 208; Citroën C1; Hyundai i10; Hyundai i20; Kia Picanto; Dacia Sandero; SEAT Ibiza; Škoda Fabia; Lancia Ypsilon; Suzuki Alto; MINI Cooper; Honda Jazz
Novi:
1. Volkswagen Golf
2. Fiat Cinquecento
3. Fiat 126
4. Fiat 600
5. Fiat Bravo
6. Fiat Grande Punto
7. Lancia Y10
8. Lancia Delta
9. Alfa Romeo MiTo
10. Volkswagen up!
11. Renault Megane
12. Renault 4
13. Peugeot 205
14. Peugeot 206
15. Peugeot 207
16. Citroën C3
17. Citroën 2CV
18. Nissan Micra
19. Suzuki Swift
20. Suzuki Ignis
21. Kia Rio
22. Audi A1
23. Mercedes Classe A
24. Ford Focus
25. Fiat Tipo
26. Fiat Stilo
27. Fiat 127
28. Fiat 500e
29. Lancia Y
30. Alfa Romeo 147
31. Alfa Romeo Giulietta
32. Volkswagen Lupo
33. Opel Astra
34. Opel Adam
35. Peugeot 106
36. Peugeot 107
37. Peugeot 108
38. Peugeot 307
39. Citroën C2
40. Citroën AX
41. Citroën Saxo
42. Citroën C4
43. Toyota Auris
44. Toyota Corolla
45. Toyota iQ
46. Mazda 2
47. Honda Civic
48. Daihatsu Cuore
49. Hyundai i30
50. Hyundai Getz
51. Kia Ceed
52. Škoda Citigo
53. Škoda Octavia
54. Smart ForFour
55. MINI One
56. Dacia Logan
57. Dacia Spring
58. Daewoo Matiz
59. BMW Serie 1
60. Audi A3
61. Renault Modus
62. Opel Agila
63. Opel Karl
64. Fiat 850
65. Toyota Starlet
66. Nissan Note
67. Nissan Pixo
68. Suzuki Celerio
69. Suzuki Splash
70. Suzuki Wagon R
71. Daihatsu Sirion
72. Hyundai Atos
73. SEAT Arosa
74. SEAT Mii
75. Chevrolet Spark
76. Chevrolet Aveo
77. Mitsubishi Space Star
78. Tata Nano

### K1003_01 – Cita un componente del motore che i conducenti conoscono per nome.
Granice: Solo parti dentro il motore o montate direttamente su di esso; non carrozzeria, non cambio, non freni, non tubi di scarico o marmitte.
Osnovni popis: Pistone; Candela; Valvola; Turbo; Albero motore; Biella; Carburatore; Alternatore; Filtro dell'olio; Iniettore; Testata; Cinghia di distribuzione; Termostato; Bobina; Pompa dell'acqua; Volano; Motorino di avviamento; Coppa dell'olio; Bilanciere; Collettore di aspirazione; Collettore di scarico
Novi:
1. Cilindro
2. Radiatore
3. Filtro dell'aria
4. Albero a camme
5. Camera di scoppio (camera di combustione)
6. Guarnizione della testata
7. Blocco motore (basamento)
8. Pompa dell'olio
9. Pompa della benzina (pompa carburante)
10. Filtro del carburante
11. Sonda lambda
12. Intercooler
13. Catena di distribuzione
14. Spinterogeno (distributore)
15. Candeletta
16. Astina dell'olio (asta dell'olio)
17. Centralina motore (centralina)
18. Common rail
19. Punterie
20. Fasce elastiche (segmenti)
21. Pompa di iniezione
22. Ventola
23. Debimetro
24. Corpo farfallato (valvola a farfalla)
25. Valvola EGR
26. Cinghia dei servizi
27. Puleggia
28. Cavi candele
29. Tappo dell'olio
30. Coperchio punterie
31. Paraolio
32. Guarnizioni
33. Vaso di espansione
34. Molla della valvola
35. Spinotto
36. Cuscinetti di banco
37. Tenditore
38. Supporti motore
39. Guida valvole
40. Sede valvole
41. Sensore di temperatura

### K1003_02 – Cita una marca di olio motore o di carburante venduta nei distributori di benzina.
Granice: Solo marche di olio motore o di carburante venduti alle pompe di benzina; non case automobilistiche, non marche di pneumatici.
Osnovni popis: Eni; Shell; Esso; Castrol; Mobil; Q8; IP; TotalEnergies; Tamoil; Agip; Erg; Api; Valvoline; Avia; Liqui Moly; Migrol; Pennzoil; Fuchs; Elf
Novi:
1. BP
2. OMV
3. Aral
4. Texaco
5. Motul
6. Selenia
7. Bardahl
8. Petronas
9. Repsol
10. Lukoil
11. Gulf
12. Chevron
13. Beyfin
14. Costantin
15. Agrola
16. Coop Pronto
17. Mannol
18. Wynn's
19. Havoline
20. Quaker State
21. ExxonMobil
22. V-Power
23. Total Quartz
24. i-Sint
25. Ravenol
26. Mol
27. Orlen
28. Socar
29. Neste
30. Cepsa
31. Galp
32. Saras
33. Kroon-Oil
34. Pakelo

### K1004_01 – Cita un attrezzo che si trova di solito in un garage o in un'officina domestica.
Granice: Solo attrezzi a mano o elettrici; non contano pezzi di ricambio o componenti per auto, né materiali come vernice, colla o viti.
Osnovni popis: martello; cacciavite; trapano; chiave inglese; pinza; seghetto; sega; metro a nastro; livella; flessibile; avvitatore; lima; compressore; morsa; tenaglia; pialla; scalpello; chiave a brugola; squadra; levigatrice; filo a piombo
Novi:
1. banco da lavoro
2. cric
3. saldatrice
4. chiave a croce
5. chiave a pipa
6. chiave dinamometrica
7. chiave combinata
8. chiave a stella
9. chiave a forchetta
10. set di chiavi
11. cricchetto
12. piede di porco
13. tronchese
14. pappagallo
15. sega circolare
16. motosega
17. mola da banco
18. tassellatore
19. pistola per silicone
20. saldatore
21. multimetro
22. carica batterie
23. pompa
24. calibro
25. raspa
26. tornio
27. ascia
28. taglierino (cutter)
29. spatola
30. morsetto (serrapezzi)
31. martello di gomma (mazzuolo)
32. mazza
33. cesoia
34. pinza a becchi
35. pinza autobloccante
36. sega a nastro
37. mola
38. cavalletto
39. ponte sollevatore (sollevatore)
40. avvitatore a percussione
41. pistola ad aria compressa
42. pistola termica
43. fiamma ossidrica (cannello)
44. tester
45. lampada portatile
46. booster
47. gonfiatore
48. livella laser
49. spazzola metallica
50. punzone
51. estrattore
52. smontagomme
53. incudine
54. fresatrice
55. accetta
56. raschietto
57. sargente
58. chiave a T
59. chiave per candele
60. maglio
61. leva
62. forbici da lamiera
63. martello pneumatico
64. stazione di saldatura
65. faro da lavoro
66. squadretta
67. goniometro
68. bulino
69. pressa
70. roncola
71. tagliavetro
72. sgorbia

### K1004_02 – Cita un oggetto che si tiene di solito nel bagagliaio dell'auto.
Granice: Oggetti di uso quotidiano o da viaggio; non contano attrezzi per guasti o forature (triangolo, cric, ruota di scorta, kit di emergenza) né oggetti fissi come il tappetino di serie.
Osnovni popis: valigia; passeggino; borsa della spesa; bottiglie d'acqua; ombrello; borsone; zaino; coperta; ombrellone; racchette da tennis; giacca; scatole di cartone; giochi per bambini; pallone; mazze da golf; sedia da campeggio; pinne e maschera; sacchi della spazzatura
Novi:
1. borsa frigo (borsa termica)
2. tenda da campeggio
3. borsa da palestra
4. bicicletta (bici)
5. monopattino
6. catene da neve
7. pacchi
8. bagaglio
9. borsa da viaggio
10. cesta da picnic
11. telo mare
12. sdraio
13. canna da pesca
14. casco
15. sacco a pelo
16. tavolo da campeggio
17. scarpe da ginnastica
18. stivali
19. stivali di gomma
20. sci
21. scarponi da sci
22. liquido lavavetri
23. olio motore
24. tanica
25. carrello della spesa
26. scatola
27. cassa
28. casse d'acqua
29. asciugamano
30. lettino
31. scarponi
32. impermeabile
33. k-way
34. borsa del mare
35. racchettoni
36. sacchetti di plastica
37. borse riutilizzabili
38. valigetta
39. skateboard
40. tavola da surf
41. tanica d'acqua
42. cassetta di frutta
43. tovaglia
44. cuscino
45. borsa dei pannolini
46. giacca antipioggia
47. guanti
48. sciarpa
49. cappellino
50. borsa della piscina
51. carrellino
52. attrezzi da giardino
53. sacchi di terra
54. legna
55. sedia a rotelle
56. stampelle
57. rete portaoggetti

### K1005_01 – Cita un apparecchio che in casa si ricarica o funziona tramite USB.
Granice: Conta ogni dispositivo che si ricarica o si alimenta tramite una porta USB, anche con un caricabatterie USB. Non contano cavi, adattatori e caricabatterie in sé.
Osnovni popis: Smartphone; Tablet; Auricolari wireless; Power bank; Smartwatch; Altoparlante bluetooth; E-reader; Mouse wireless; Fotocamera digitale; Action cam; Fitness tracker; Spazzolino elettrico; Rasoio elettrico; Torcia LED; Lampada da scrivania USB; Ventilatore USB; Radio portatile; Navigatore portatile; Scaldamani USB; Tazza riscaldante USB
Novi:
1. Tastiera wireless (tastiera bluetooth)
2. Webcam
3. Hard disk esterno
4. Chiavetta USB
5. Mouse
6. Tastiera
7. Controller
8. Nintendo Switch
9. Ventilatore portatile (mini ventilatore)
10. Umidificatore
11. Tagliacapelli
12. Regolabarba (rifinitore)
13. Massaggiatore
14. Aspirapolvere portatile
15. Drone
16. Lettore MP3
17. Lampada LED
18. Lampada da lettura
19. Luce notturna (lampada da notte)
20. Microfono USB
21. Stampante
22. Gamepad (joystick)
23. Console portatile
24. Diffusore di aromi
25. Frullatore portatile
26. Montalatte
27. Frigorifero portatile
28. Epilatore
29. Pistola massaggiante
30. Cuscino riscaldante
31. Idropulsore dentale
32. Aspirabriciole
33. Videocamera
34. Telecamera di sicurezza
35. Hotspot portatile
36. Proiettore portatile
37. Sveglia digitale
38. Termometro digitale
39. Lucine natalizie
40. Purificatore d'aria portatile
41. Plaid riscaldante
42. Modem USB
43. Tavoletta grafica
44. Penna 3D
45. Localizzatore Bluetooth
46. Mini stampante
47. Cornice digitale
48. Bollitore USB

### K1005_02 – Cita un apparecchio che in casa si collega a una presa di corrente.
Granice: Conta gli apparecchi elettrici alimentati dalla rete di casa, anche tramite un alimentatore. Non contano le prese, le spine, le prolunghe e gli apparecchi a batteria.
Osnovni popis: Frigorifero; Lavatrice; Lavastoviglie; Forno elettrico; Forno a microonde; Bollitore elettrico; Tostapane; Asciugacapelli; Ferro da stiro; Aspirapolvere; Televisore; Computer; Lampada da tavolo; Macchina per il caffè elettrica; Frullatore; Frullatore a immersione; Robot da cucina; Asciugatrice; Ventilatore; Condizionatore; Radiatore elettrico; Congelatore; Cappa aspirante; Piano a induzione; Scaldabagno elettrico; Stampante; Router Wi-Fi; Console da gioco; Piastra per capelli; Friggitrice ad aria; Deumidificatore; Purificatore d'aria; Termoventilatore; Macchina per il pane; Griglia elettrica; Scaldasalviette; Impianto stereo; Scaldabiberon; Gelatiera
Novi:
1. Friggitrice
2. Spremiagrumi
3. Centrifuga
4. Macchina per il caffè a capsule
5. Affettatrice
6. Bimby (Thermomix)
7. Fornetto elettrico
8. Caldaia
9. Boiler
10. Stufa elettrica
11. Umidificatore
12. Scopa elettrica
13. Robot aspirapolvere
14. Radio
15. Lettore DVD
16. Decoder
17. Monitor
18. Modem
19. Citofono
20. Macchina da cucire
21. Diffusore antizanzare
22. Termocoperta
23. Tritatutto
24. Macinacaffè
25. Estrattore di succo
26. Tritacarne
27. Planetaria
28. Slow cooker
29. Macchina per waffle
30. Crêpière
31. Scaldavivande
32. Yogurtiera
33. Essiccatore
34. Macchina sottovuoto
35. Lavasciuga
36. Pompa di calore
37. Giradischi
38. Lettore Blu-ray
39. Proiettore
40. Telefono fisso
41. Fax
42. Scanner
43. Lampadario
44. Campanello elettrico
45. Videocitofono
46. Tapparella elettrica
47. Idropulitrice
48. Minibar
49. Cantinetta vini
50. Erogatore d'acqua
51. Apriscatole elettrico
52. Coltello elettrico
53. Scaldaletto
54. Piano cottura elettrico
55. Scaldapiatti
56. Sterilizzatore
57. Pannello radiante
58. Server NAS
59. Fotocopiatrice
60. Distruggidocumenti
61. Videoregistratore
62. Macchina da scrivere
63. Gasatore
64. Tritaghiaccio
65. Grattugia elettrica
66. Affilacoltelli elettrico
67. Materassino elettrico

### K1006_01 – Cita un apparecchio elettronico che si trova di solito in un soggiorno.
Granice: Conta un apparecchio elettronico tipico del soggiorno (TV, audio, gioco, streaming); non contano lampade, mobili, elettrodomestici da cucina né apparecchi per la cura personale.
Osnovni popis: Televisore; Console per videogiochi; Casse acustiche; Impianto stereo; Lettore DVD; Soundbar; Decoder; Giradischi; Videoregistratore
Novi:
1. Smart TV
2. Home theater
3. Proiettore
4. Amplificatore
5. Radio
6. Telecomando
7. Tablet
8. Router
9. Modem
10. Smart speaker (Alexa)
11. Lettore CD
12. Subwoofer
13. Speaker bluetooth (casse bluetooth)
14. Nintendo Switch
15. Chromecast
16. Fire TV Stick
17. Apple TV
18. Computer
19. Laptop
20. Ripetitore Wi-Fi
21. Telefono fisso
22. Telefono cordless
23. Mangiacassette
24. Registratore
25. Karaoke
26. Cornice digitale
27. Antenna
28. Cuffie
29. Condizionatore
30. Ventilatore
31. Radiosveglia
32. Google Nest
33. Termostato intelligente
34. Nintendo Wii
35. Videocamera
36. Fotocamera
37. Umidificatore
38. Purificatore d'aria
39. Stufa elettrica
40. Telecamera di sorveglianza
41. Citofono
42. Videocitofono
43. Sveglia digitale
44. Lettore MP3
45. Televisore a tubo catodico
46. Registratore digitale

### K1101_01 – Cita una malattia diffusa.
Granice: Malattie comuni che quasi tutti conoscono, anche infezioni o malattie croniche; niente malattie rare e niente semplici sintomi come mal di testa o febbre.
Osnovni popis: influenza; raffreddore; Covid-19; cancro; diabete; infarto; asma; polmonite; bronchite; otite; cistite; gastroenterite; morbillo; varicella; orecchioni; emicrania; allergia; carie; ipertensione; ictus; depressione; artrosi; osteoporosi; epatite; herpes; congiuntivite; calcoli renali; afte; verruche
Novi:
1. scarlattina
2. rosolia
3. pertosse (tosse convulsa)
4. tetano
5. poliomielite (polio)
6. tubercolosi
7. meningite
8. malaria
9. AIDS (HIV)
10. peste
11. vaiolo
12. mononucleosi
13. tonsillite
14. faringite
15. sinusite
16. gastrite
17. colite
18. ulcera
19. morbo di Crohn
20. celiachia
21. intolleranza al lattosio
22. emorroidi
23. appendicite
24. cirrosi
25. ernia
26. ernia del disco
27. mal di schiena (lombalgia)
28. sciatica
29. scoliosi
30. artrite
31. artrite reumatoide
32. gotta
33. sclerosi multipla
34. Parkinson
35. Alzheimer
36. demenza
37. epilessia
38. angina pectoris (angina)
39. aritmia
40. trombosi
41. aterosclerosi
42. ipercolesterolemia (colesterolo alto)
43. obesità
44. anoressia
45. bulimia
46. disturbo d'ansia (ansia)
47. schizofrenia
48. autismo
49. ipotiroidismo
50. anemia
51. leucemia
52. linfoma
53. melanoma
54. tumore al seno
55. glaucoma
56. cataratta
57. miopia
58. astigmatismo
59. psoriasi
60. eczema
61. dermatite
62. acne
63. orticaria
64. pediculosi (pidocchi)
65. herpes zoster (fuoco di Sant'Antonio)
66. gengivite
67. BPCO
68. tendinite
69. talassemia
70. insufficienza renale
71. endometriosi
72. Ebola
73. rabbia
74. malattia di Lyme
75. intossicazione alimentare
76. sindrome di Down
77. SLA
78. salmonellosi
79. colera
80. dengue
81. epatite B
82. epatite C
83. laringite
84. rinite
85. reflusso gastroesofageo
86. steatosi epatica
87. calcoli biliari
88. pancreatite
89. fibromialgia
90. lupus
91. fibrillazione atriale
92. scompenso cardiaco
93. embolia
94. attacchi di panico
95. disturbo bipolare
96. ADHD
97. dislessia
98. ipertiroidismo
99. Hashimoto
100. presbiopia
101. ipermetropia
102. degenerazione maculare
103. scabbia
104. micosi
105. piede d'atleta
106. candida
107. parodontite (piorrea)
108. enfisema
109. fibrosi cistica
110. tunnel carpale
111. epicondilite
112. labirintite
113. sordità
114. emofilia
115. prostatite
116. ipertrofia prostatica
117. ovaio policistico
118. SARS
119. toxoplasmosi
120. botulismo
121. tifo
122. dissenteria
123. distrofia muscolare
124. itterizia
125. rachitismo
126. scorbuto
127. pleurite
128. febbre gialla
129. peritonite
130. mastite
131. listeriosi
132. brucellosi
133. Zika
134. vaiolo delle scimmie (mpox)
135. ipoglicemia

### K1101_02 – Cita una marca di farmaco in compresse o crema.
Granice: Solo marche note di compresse o creme vendute in più paesi della regione; niente principi attivi come paracetamolo o ibuprofene e niente marche locali di nicchia.
Osnovni popis: Tachipirina; Aspirina; Brufen; Nurofen; Voltaren; Panadol; Maalox; Gaviscon; Imodium; Bepanthen; Moment; Vicks VapoRub
Novi:
1. Augmentin
2. Brioschi
3. Cardioaspirina
4. Enterogermina
5. Buscopan
6. Betadine
7. Zyrtec
8. Ventolin
9. Viagra
10. Aulin
11. Oki
12. Novalgina
13. Saridon
14. Cibalgina
15. Dafalgan
16. Efferalgan
17. Fastum gel
18. Flector
19. Fluimucil
20. Mucosolvan
21. Bisolvon
22. Tantum Verde
23. Strepsils
24. Benagol
25. Neo Borocillina
26. Dulcolax
27. Zantac
28. Nexium
29. Eutirox
30. Xanax
31. Tavor
32. En
33. Valium
34. Lexotan
35. Stilnox
36. Prozac
37. Zoloft
38. Cialis
39. Lipitor
40. Crestor
41. Coumadin
42. Eliquis
43. Xarelto
44. Plavix
45. Lasix
46. Glucophage
47. Bactrim
48. Zithromax
49. Ciproxin
50. Bentelan
51. Deltacortene
52. Visine
53. Otrivin
54. Vicks
55. Tachifludec
56. Fenistil
57. Canesten
58. Lamisil
59. Zovirax
60. Connettivina
61. Yasmin
62. Plasil
63. Motilium
64. Xamamina
65. Biochetasi
66. Citrosodina
67. Alka-Seltzer
68. Supradyn
69. Berocca
70. Togal
71. Arcoxia
72. Toradol
73. Optalidon
74. Voltarol
75. Lasonil
76. Zerinol
77. Actigrip
78. Aspirina C
79. Froben
80. Normacol
81. Mylanta
82. Riopan
83. Pantorc
84. Cipralex
85. Levitra
86. Sortis
87. Zocor
88. Cardirene
89. Norvasc
90. Triatec
91. Coversyl
92. Zimox
93. Klacid
94. Rocefin
95. Fucidin
96. Medrol
97. Tobral
98. Clarityn
99. Aerius
100. Telfast
101. Symbicort
102. Seretide
103. Rinazina
104. Rinofluimucil
105. Rinogutt
106. Mycostatin
107. Pevaryl
108. Trosyd
109. Daktarin
110. Cicatrene
111. Normix
112. Peridon
113. Vomex
114. Travelgum
115. Eparema
116. Polase
117. Cebion
118. Dibase
119. Rivotril
120. Allegra
121. Zestril
122. Tareg
123. Dentinox

### K1103_01 – Cita una professione sanitaria non medica, cioè un lavoro nella cura o nell'assistenza alla salute delle persone; non contano le specialità mediche né i medici.
Granice: Solo professioni sanitarie non mediche (anche di assistenza o diagnostica), non le specialità mediche e non i medici.
Osnovni popis: infermiere; farmacista; ostetrica; fisioterapista; operatore socio-sanitario; logopedista; psicologo; soccorritore; igienista dentale; tecnico di radiologia; dietista; tecnico di laboratorio biomedico; podologo; ortottista; tecnico ortopedico
Novi:
1. ottico (optometrista)
2. osteopata
3. chiropratico
4. infermiere pediatrico
5. educatore professionale
6. odontotecnico
7. assistente di studio odontoiatrico (assistente dentale)
8. psicoterapeuta
9. biologo nutrizionista (nutrizionista)
10. paramedico
11. audioprotesista
12. terapista occupazionale
13. massaggiatore
14. naturopata
15. assistente sanitario
16. badante
17. assistente domiciliare
18. caposala
19. ortoprotesista
20. tecnico di farmacia (assistente di farmacia)
21. psicomotricista
22. audiometrista
23. puericultrice
24. barelliere
25. tecnico sanitario
26. massofisioterapista
27. chinesiologo
28. operatore sanitario
29. musicoterapeuta
30. counselor
31. tecnico di neurofisiopatologia
32. tecnico della prevenzione
33. tecnico della riabilitazione psichiatrica
34. ausiliario socio-assistenziale
35. infermiere di famiglia
36. infermiere di sala operatoria
37. tecnico di dialisi
38. perfusionista
39. gessista
40. volontario del soccorso
41. infermiere di comunità
42. tecnico di anatomia patologica
43. mediatore culturale sanitario
44. arteterapeuta

### K1103_02 – Cita un medico o uno scienziato della medicina famoso per le sue scoperte o per la sua attività, che ha studiato o lavorato in Italia, Malta, Svizzera, San Marino o Vaticano; non contano infermieri né altre professioni.
Granice: Solo medici o ricercatori medici che hanno studiato o lavorato in Italia, Malta, Svizzera, San Marino o Vaticano; non infermieri, non altre discipline scientifiche.
Osnovni popis: Andrea Vesalio; Rita Levi-Montalcini; Galeno; Camillo Golgi; Luigi Galvani; Giuseppe Moscati; Theodor Kocher; Girolamo Fracastoro; Marcello Malpighi; Giovanni Battista Morgagni; Gabriele Falloppio; Bartolomeo Eustachio; Giovanni Maria Lancisi; Carlo Forlanini; Themistocles Zammit; Paracelsus; Antonio Scarpa; Ugo Cerletti
Novi:
1. Carl Gustav Jung (Jung)
2. Umberto Veronesi
3. William Harvey
4. Maria Montessori
5. Cesare Lombroso
6. Santorio Santorio
7. Girolamo Fabrici d'Acquapendente (Fabrici d'Acquapendente)
8. Realdo Colombo
9. Giovanni Battista Grassi
10. Daniel Bovet
11. Renato Dulbecco
12. Salvador Luria
13. Gaspare Tagliacozzi
14. Francesco Redi
15. Bernardino Ramazzini
16. Eugen Bleuler
17. Hermann Rorschach
18. Albrecht von Haller
19. Max Bircher-Benner
20. David Bruce
21. Edward de Bono
22. Rolf Zinkernagel
23. Trotula de Ruggiero
24. Gino Strada
25. Aldo Castellani
26. Vincenzo Tiberio
27. Mondino de Liuzzi
28. Taddeo Alderotti
29. Costantino l'Africano
30. Domenico Cotugno
31. Antonio Maria Valsalva
32. Giorgio Baglivi
33. Gaspard Bauhin
34. Felix Platter
35. Walter Rudolf Hess
36. Girolamo Mercuriale
37. Giovanni Domenico Santorini
38. Girolamo Cardano
39. Giulio Bizzozero
40. Gaspare Aselli
41. Angelo Mosso
42. Carlo Urbani
43. Guido Baccelli
44. Antonio Cardarelli
45. Luigi Sacco
46. Luigi Rolando
47. Vittorio Erspamer
48. Gianni Bonadonna
49. Ludwig Binswanger
50. Auguste Forel
51. Paul Niehans
52. Auguste Rollier
53. Ferdinand Sauerbruch
54. Luigi Luca Cavalli-Sforza
55. Guglielmo da Saliceto

### K1104_01 – Cita un'attività con cui ci si rilassa o si riduce lo stress nella regione.
Granice: Attività concrete del tempo libero; no farmaci, no terapie mediche.
Osnovni popis: Yoga; Meditazione; Passeggiare; Leggere; Ascoltare musica; Massaggio; Sauna; Terme; Giardinaggio; Nuotare; Esercizi di respirazione; Correre; Andare in bicicletta; Siesta; Pesca; Lavorare a maglia; Dipingere; Cucinare; Ballare; Bagno caldo; Tai chi
Novi:
1. Guardare la TV (guardare la televisione)
2. Andare al mare
3. Centro benessere (spa)
4. Trekking (escursionismo)
5. Pilates
6. Guardare un film (cinema)
7. Puzzle
8. Enigmistica (cruciverba)
9. Suonare uno strumento (suonare)
10. Cantare
11. Disegnare
12. Fai da te (bricolage)
13. Prendere il sole (abbronzarsi)
14. Aperitivo
15. Prendere un caffè
16. Fare shopping (shopping)
17. Uscire con gli amici
18. Gita fuori porta
19. Picnic
20. Stretching
21. Videogiochi
22. Giocare a carte
23. Sudoku
24. Scacchi
25. Giochi da tavolo
26. Fotografia
27. Tenere un diario
28. Cucito
29. Ricamo
30. Fare l'orto
31. Rilassarsi in spiaggia
32. Tisana
33. Idromassaggio
34. Bagno turco
35. Aromaterapia
36. Riposare
37. Portare fuori il cane
38. Andare in barca
39. Vela
40. Sciare
41. Pattinaggio
42. Bocce
43. Nordic walking
44. Campeggio
45. Visitare un museo
46. Andare a un concerto
47. Colorare mandala
48. Fare dolci
49. Ascoltare podcast
50. Pregare
51. Nuotare nel lago
52. Ascoltare la radio
53. Coro
54. Osservare gli uccelli
55. Riflessologia
56. Passare tempo con la famiglia
57. Accarezzare il gatto
58. Golf
59. Tennis
60. Zumba
61. Shinrin-yoku
62. Andare a teatro
63. Karaoke
64. Ceramica
65. Audiolibri
66. Andare in chiesa
67. Ritiro spirituale
68. Camminare scalzi
69. Qi gong
70. Estetista

### K1104_02 – Cita un alimento considerato sano nella regione.
Granice: Solo cibi naturali; no integratori, no farmaci.
Osnovni popis: Olio d'oliva; Verdura; Frutta; Mele; Pesce; Legumi; Pomodori; Yogurt; Noci; Avena; Spinaci; Broccoli; Arance; Mandorle; Ceci; Lenticchie; Carciofi; Pane integrale; Castagne; Aglio; Pesce azzurro; Cavolo nero; Fichi d'India
Novi:
1. Carote
2. Zucchine
3. Melanzane
4. Peperoni
5. Cipolle
6. Finocchi
7. Cavolfiore
8. Radicchio
9. Rucola
10. Kiwi
11. Limoni
12. Pere
13. Uva
14. Albicocche
15. Pesche
16. Ciliegie
17. Fragole
18. Mirtilli
19. Lamponi
20. Melograno
21. Zucca
22. Cavolo cappuccio
23. Cavoletti di Bruxelles
24. Cime di rapa
25. Bietole
26. Asparagi
27. Piselli
28. Fagioli
29. Fave
30. Soia
31. Orzo
32. Farro
33. Quinoa
34. Riso integrale
35. Semi di lino
36. Semi di chia
37. Semi di zucca
38. Nocciole
39. Pistacchi
40. Uova
41. Latte
42. Kefir
43. Miele
44. Cetrioli
45. Patate
46. Patate dolci
47. Lattuga
48. Zenzero
49. Avocado
50. Banane
51. Salmone
52. Acciughe
53. Sgombro
54. Tonno
55. Funghi
56. Barbabietola
57. Sedano
58. Datteri
59. Prugne
60. Olive
61. Fagiolini
62. Cicoria
63. Cachi
64. Cavolo

### K1105_01 – Cita un'attrezzatura di protezione che si indossa sul corpo durante lo sport.
Granice: Solo protezioni indossate sul corpo contro infortuni durante l'attività sportiva; non palle, racchette né altri attrezzi di gioco.
Osnovni popis: casco; parastinchi; paradenti; ginocchiere; gomitiere; guanti da portiere; maschera da scherma; conchiglia; paraschiena; paraspalle; occhiali protettivi
Novi:
1. elmetto
2. guanti da boxe
3. caschetto da boxe
4. occhialini da sci
5. maschera da sci
6. paratibie
7. cavigliera
8. polsiere
9. parapolsi
10. paraseno
11. corpetto protettivo
12. giubbotto protettivo
13. protezione per il collo
14. paracoccige
15. tuta da motociclista
16. guanti da ciclismo
17. guanti da sci
18. tutore
19. protezione per il petto
20. caschetto da ciclismo
21. paracolpi

### K1105_02 – Cita un esercizio di stretching o di allenamento fisico conosciuto con un nome preciso.
Granice: Solo esercizi con un nome riconosciuto (es. squat, plank); non sport interi e non descrizioni generiche come "correre" o "fare stretching".
Osnovni popis: squat; plank; flessioni; affondi; addominali; trazioni; burpee; jumping jack; saluto al sole; ponte; mountain climber; gatto-mucca; cobra
Novi:
1. sit-up
2. stacco da terra
3. panca piana
4. hip thrust
5. dip
6. russian twist
7. jump squat
8. sollevamento sui polpacci
9. cane a testa in giù
10. guerriero
11. posizione del bambino
12. albero
13. posizione del loto
14. bicycle crunch
15. superman
16. plank laterale
17. wall sit
18. leg raise
19. curl
20. military press
21. spaccata
22. candela
23. kettlebell swing
24. rematore
25. salto con la corda

### K1106_01 – Cita un taglio o un'acconciatura di capelli con un nome preciso e riconosciuto, usato in Italia, Svizzera, Malta, San Marino o Vaticano.
Granice: Solo nomi di tagli o acconciature (es. caschetto, codino); non colori, prodotti, tecniche di tintura né nomi di celebrità.
Osnovni popis: Caschetto; Undercut; Codino; Chignon; Treccia; Frangia; Pixie; Mullet; Taglio a zero; Mohawk; Afro; Dreadlocks; Taglio militare; Fade; Pompadour; Taglio a scodella; Treccine africane
Novi:
1. Carré
2. Sfumatura
3. Treccia a spina di pesce
4. Treccia a corona
5. Taglio scalato
6. Taglio sfilato
7. Cotonata
8. Boccoli
9. Codini
10. Ciuffo
11. Taglio alla maschietta
12. Garçonne
13. Man bun
14. Semiraccolto

### K1201_01 – Cita un tipo di cappotto o di giacca.
Granice: Solo nomi di tipi di cappotti e giacche (anche da esterno o da lavoro); non marche, non materiali (come pelle o pile), non scarpe, guanti o cappelli.
Osnovni popis: Piumino; Cappotto; Giubbotto; Giaccone; Impermeabile; Trench; Parka; Piumino smanicato; Gilet; Bomber; Chiodo; Eskimo; Anorak; Giacca a vento; Softshell; Hardshell; Blazer; Giacca di jeans; Montgomery; Loden; Duffle coat; Pastrano; Spolverino; Caban; Trapper; Giacca sahariana; Giacca militare; Mackintosh; Giacca da sci; Redingote
Novi:
1. Mantella
2. Mantello
3. Poncho
4. Pelliccia
5. Cappotto doppiopetto
6. Giacca da caccia
7. Giacca da lavoro
8. Giacca impermeabile
9. Smoking
10. Frac
11. Giacca sportiva
12. Giacca da cuoco
13. Giacca trapuntata
14. Giacca imbottita
15. Cappotto cammello
16. Bolero
17. Tabarro
18. Giacca da motociclista
19. Giacca da pilota
20. Giacca da camera
21. Giacca di tweed
22. Giacca di velluto
23. Chesterfield
24. Giacca da equitazione

### K1202_01 – Cita un capo da mare o da piscina, cioè qualcosa che si indossa o si porta in spiaggia o in piscina.
Granice: Solo capi o oggetti da spiaggia e piscina (indossati o portati con sé); non creme, asciugamani da bagno domestici o ombrelloni fissi.
Osnovni popis: Costume da bagno; Bikini; Costume intero; Boxer da mare; Slip da mare; Pareo; Infradito; Occhiali da sole; Cappello di paglia; Cuffia; Occhialini da nuoto; Telo mare; Materassino; Secchiello; Pinne
Novi:
1. Sandali
2. Ciabatte
3. Scarpette da scoglio
4. Borsa da mare
5. Pantaloncini da bagno
6. Copricostume
7. Kaftano
8. Muta
9. Maschera da snorkeling
10. Boccaglio
11. Salvagente
12. Braccioli
13. Ciambella gonfiabile
14. Palla da spiaggia
15. Sdraio
16. Racchettoni
17. Paletta
18. Formine
19. Borsa frigo
20. Visiera
21. Cappellino
22. Frisbee
23. Pantaloncini
24. Maglia anti-UV

### K1202_02 – Cita un capo di abbigliamento per la parte superiore del corpo, come maglia, camicia o top.
Granice: Capi per il busto e le braccia (maglie, camicie, top, maglioni, felpe); giacche, cappotti e pantaloni esclusi.
Osnovni popis: Maglietta; Camicia; Polo; Canottiera; Top; Camicetta; Maglione; Felpa; Camicia hawaiana; Dolcevita; Body; Gilet
Novi:
1. Cardigan
2. Tunica
3. Corsetto
4. Reggiseno
5. Maglia termica
6. Lupetto
7. Smanicato
8. Camicia di jeans
9. Camicia di flanella
10. Marinière
11. Maglia da calcio
12. Maglia da ciclista
13. Camiciola
14. Hoodie
15. Girocollo
16. Bustier
17. Tank top
18. Maglia intima
19. Maglia della salute
20. Maglia

### K1203_01 – Cita una marca di scarpe, stivali o sneakers che si vende in Italia, a San Marino, in Vaticano, a Malta o nel Canton Ticino.
Granice: Solo il nome del marchio o dell'azienda produttrice. Non contano tipi di calzatura, negozi o catene di vendita.
Osnovni popis: Nike; adidas; Puma; Geox; Converse; Superga; Diadora; Lotto; Clarks; Bata; Birkenstock; Dr. Martens; Timberland; Tod's; Ferragamo; Hogan; Fila; Vans; Crocs; ECCO; Camper; Reebok; New Balance; ASICS; Kappa; Prada; Scarpa; La Sportiva; Saucony; Hush Puppies; Bally; Lowa; Mephisto
Novi:
1. Skechers
2. Salomon
3. Merrell
4. Hoka
5. On Running
6. Ugg
7. Havaianas
8. Nero Giardini
9. Golden Goose
10. Gucci
11. Valentino
12. Dolce & Gabbana
13. Versace
14. Fratelli Rossetti
15. Santoni
16. Church's
17. Columbia
18. The North Face
19. Mizuno
20. Brooks
21. Under Armour
22. Jordan
23. Lacoste
24. Veja
25. Premiata
26. Sergio Tacchini
27. Giuseppe Zanotti
28. Jimmy Choo
29. Christian Louboutin
30. Kickers
31. Palladium
32. Rieker
33. Gabor
34. Tamaris
35. Meindl
36. Aku
37. Zamberlan
38. Garmont
39. Dolomite
40. Tecnica
41. Nordica
42. Sidi
43. Vibram
44. Pollini
45. Casadei
46. Baldinini
47. Pantofola d'Oro
48. Lumberjack
49. Stonefly
50. Frau
51. Igi&Co
52. Vagabond
53. Umbro
54. Navyboot
55. Manolo Blahnik
56. Stuart Weitzman
57. Fred Perry
58. Moreschi
59. Alberto Guardiani
60. Cesare Paciotti
61. Fornarina
62. Liu Jo
63. Joma
64. Gola
65. Hanwag
66. Paul Green

### K1204_02 – Cita un motivo o una fantasia tipica di stoffe e vestiti.
Granice: Un disegno che si ripete su tessuti o capi; non un colore da solo, non il tessuto stesso.
Osnovni popis: Righe; Quadri; Pois; Fiori; Scozzese; Leopardato; Zebrato; Paisley; Pied-de-poule; Vichy; Arlecchino; Batik; Tie-dye; Mimetico; Damascato; Cuori; Stelle
Novi:
1. Gessato
2. Spigato (spina di pesce)
3. Pitonato
4. Geometrico
5. Astratto
6. Argyle
7. Greca
8. Occhio di pernice
9. Principe di Galles
10. Millerighe
11. Tigrato
12. Cerchi
13. Toile de Jouy
14. Liberty
15. Fiorellini
16. Ancore
17. Tropicale
18. Hawaiano
19. Etnico
20. Optical
21. Ikat
22. Chevron
23. Fiammato

### K1205_01 – Cita una valigia o una borsa da viaggio.
Granice: Conta solo bagagli e borse per viaggiare (valigie, trolley, zaini, borsoni); non conta la borsa da donna o da mano.
Osnovni popis: Valigia; Trolley; Zaino; Borsone; Valigia da cabina; Borsa da weekend; Zaino da trekking; Beauty case; Baule; Necessaire; Porta abiti
Novi:
1. Borsa da viaggio
2. Sacca
3. Duffel
4. Marsupio
5. Zaino da cabina
6. Valigia morbida
7. Bagaglio a mano
8. Valigetta
9. Ventiquattrore
10. Borsa da palestra
11. Borsa da cabina
12. Bagaglio da stiva
13. Borsa a rotelle
14. Valigia di cartone
15. Cappelliera
16. Sacca da marinaio
