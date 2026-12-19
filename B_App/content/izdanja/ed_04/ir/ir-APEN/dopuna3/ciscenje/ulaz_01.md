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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30106_01 – Cita un comune o un quartiere che fa parte dell'area urbana di una città della regione.
Granice: Conta un comune vicino o un quartiere che fa parte dell'agglomerato urbano di una città; non conta la città principale stessa.
Osnovni popis: Sliema; Birkirkara; St. Julian's; Mosta; Qormi; Gżira; Ħamrun; Msida; Marsa; Ostia; Pozzuoli; Ercolano; Torre del Greco; Moncalieri; Sesto San Giovanni; Monza; Cinisello Balsamo; Scandicci; Carouge; Lancy; Köniz; Massagno; Borgo Maggiore
Novi:
1. Floriana (Il-Furjana)
2. Pietà (Pieta)
3. Ta' Xbiex
4. Santa Venera
5. Attard
6. Balzan
7. Lija
8. Żabbar (Zabbar)
9. Fgura
10. Paola
11. Tarxien
12. San Ġwann (San Gwann)
13. Swieqi
14. Pembroke
15. Naxxar
16. Birgu (Vittoriosa)
17. Cospicua
18. Senglea
19. Fiumicino
20. Ciampino
21. Guidonia Montecelio
22. Frascati
23. Trastevere
24. Testaccio
25. EUR
26. Prati
27. Rho
28. Cologno Monzese
29. Segrate
30. Assago
31. Corsico
32. Bresso
33. Cusano Milanino
34. San Donato Milanese
35. Rozzano
36. Pioltello
37. Navigli
38. Brera
39. Isola
40. Rivoli
41. Collegno
42. Grugliasco
43. Nichelino
44. Venaria Reale
45. Settimo Torinese
46. San Salvario
47. Portici
48. Casoria
49. Afragola
50. Giugliano in Campania
51. San Giorgio a Cremano
52. Vomero
53. Posillipo
54. Sesto Fiorentino
55. Campi Bisenzio
56. Bagno a Ripoli
57. Fiesole
58. Casalecchio di Reno
59. San Lazzaro di Savena
60. Sestri Ponente
61. Nervi
62. Pegli
63. Bagheria
64. Monreale
65. Misterbianco
66. Modugno
67. Mestre
68. Marghera
69. Lido di Venezia
70. Dübendorf
71. Kloten
72. Opfikon
73. Wallisellen
74. Schlieren
75. Dietikon
76. Adliswil
77. Vernier
78. Meyrin
79. Onex
80. Plan-les-Ouates
81. Riehen
82. Birsfelden
83. Binningen
84. Muttenz
85. Allschwil
86. Ostermundigen
87. Bümpliz
88. Prilly
89. Renens
90. Pully
91. Paradiso
92. Viganello
93. Castagnola
94. Canobbio
95. Serravalle
96. Dogana
97. Domagnano
98. Acquaviva
99. Chiesanuova

### D30203_01 – Nomina un'ex capitale di un paese asiatico che oggi non è più capitale.
Granice: Conta solo una città che in passato è stata capitale di uno Stato asiatico attuale e oggi non lo è più; le capitali attuali non contano.
Osnovni popis: Kyoto; Nanchino; Karachi; Yangon; Almaty; Kolkata; Nara; Ayutthaya; Xi'an; Hue; Mandalay
Novi:
1. Istanbul (Costantinopoli)
2. Saigon (Ho Chi Minh City)
3. Kamakura
4. Gyeongju
5. Gaeseong (Kaesong)
6. Luoyang
7. Kaifeng
8. Hangzhou
9. Chongqing
10. Bagan (Pagan)
11. Sukhothai
12. Thonburi
13. Luang Prabang
14. Kandy
15. Anuradhapura
16. Polonnaruwa
17. Esfahan (Isfahan)
18. Samarcanda (Samarkand)
19. Bukhara (Buchara)
20. Yogyakarta
21. Quezon City
22. Punakha
23. Edirne (Adrianopoli)
24. Fatehpur Sikri
25. Agra
26. Karakorum
27. Merv

### D30401_01 – Cita un lago di montagna che si raggiunge a piedi.
Granice: Lago naturale o glaciale in alta quota (circa sopra 1000 m), raggiungibile con un sentiero; non bacini artificiali e non laghi di pianura o costieri.
Osnovni popis: Lago di Braies; Lago di Carezza; Lago di Sorapiss; Oeschinensee; Lago di Sils; Lago di Pilato; Lago Scaffaiolo; Lago Santo Modenese
Novi:
1. Lago di Misurina
2. Lago di Dobbiaco
3. Lago di Anterselva
4. Lago di Antermoia
5. Lago di Tovel
6. Lago di Cornisello
7. Laghi di Fusine
8. Lago Miserin
9. Lago di Devero
10. Lago di Saoseo
11. Lago Bianco
12. Lago Nero
13. Lago di Cavloc
14. Laghi Gemelli
15. Lago Baccio
16. Lago Nero di Cima Libro
17. Lago del Paione
18. Lago della Duchessa
19. Lago di Campotosto
20. Bachalpsee
21. Arnensee
22. Lago di Cadagno
23. Lago Tremorgio
24. Blausee
25. Lac de Derborence
26. Lac de Fully
27. Lej da Staz
28. Lai da Palpuogna
29. Seebergsee

### D30402_01 – Nomina una vetta alpina più alta di 3000 metri in Svizzera o in Italia.
Granice: Sono valide solo cime con nome proprio che superano i 3000 metri sul livello del mare; non contano passi, valichi, nomi di gruppi montuosi o cime più basse.
Osnovni popis: Monte Bianco; Cervino; Monte Rosa; Jungfrau; Eiger; Gran Paradiso; Weisshorn; Dom; Finsteraarhorn; Aletschhorn; Piz Bernina; Ortles; Gran Zebrù; Monte Disgrazia; Adamello; Presanella; Monte Viso; Grand Combin; Breithorn; Lyskamm; Mönch; Piz Palü; Dent Blanche; Zinalrothorn; Alphubel; Schreckhorn; Wetterhorn; Piz Roseg; Monte Cevedale
Novi:
1. Punta Gnifetti (Signalkuppe)
2. Nordend
3. Castore
4. Polluce
5. Piramide Vincent
6. Grandes Jorasses
7. Dente del Gigante
8. Mont Maudit
9. Mont Blanc du Tacul
10. Aiguille Blanche de Peuterey
11. Mont Dolent
12. Mont Vélan
13. Grivola
14. Monte Emilius
15. Rocciamelone
16. Weißkugel (Palla Bianca)
17. Similaun
18. Marmolada (Punta Penia)
19. Cima Tosa
20. Antelao
21. Civetta
22. Pelmo
23. Monte Cristallo
24. Tofana di Mezzo (Tofane)
25. Piz Boè
26. Sassolungo (Langkofel)
27. Punta San Matteo
28. Pizzo Tresero
29. Palon de la Mare
30. Cima Undici
31. Nadelhorn
32. Täschhorn
33. Lenzspitze
34. Weissmies
35. Lagginhorn
36. Fletschhorn
37. Strahlhorn
38. Rimpfischhorn
39. Allalinhorn
40. Ober Gabelhorn
41. Dent d'Hérens
42. Pigne d'Arolla
43. Mont Collon
44. Bietschhorn
45. Gspaltenhorn
46. Blüemlisalp (Blüemlisalphorn)
47. Doldenhorn
48. Balmhorn
49. Altels
50. Tödi
51. Piz Kesch
52. Piz Buin
53. Piz Linard
54. Piz Ela
55. Piz Badile (Pizzo Badile)
56. Piz Cengalo (Pizzo Cengalo)
57. Piz Zupò
58. Piz Morteratsch
59. Piz Corvatsch
60. Piz Nair
61. Piz Platta
62. Rheinwaldhorn
63. Monte Leone
64. Ofenhorn (Punta d'Arbola)
65. Basòdino (Basodino)
66. Galenstock
67. Dammastock
68. Gross Fiescherhorn
69. Fiescherhorn
70. Gross Grünhorn
71. Lauteraarhorn
72. Grosshorn
73. Wildstrubel
74. Tschingelhorn
75. Titlis
76. Piz Pisoc
77. Piz d'Err
78. Cima di Castello
79. Pizzo Stella

### D30605_01 – Cita un tipo di edificio, secondo il suo uso o la sua forma.
Granice: Conta un tipo generico di edificio, per uso o per forma (per esempio casa, chiesa, fabbrica). Non conta un singolo edificio con nome proprio, né una parte di edificio.
Osnovni popis: Casa; Chiesa; Fabbrica; Scuola; Ospedale; Teatro; Stazione; Municipio; Castello; Torre; Villa; Palazzo; Capanna; Magazzino; Garage; Cappella; Biblioteca; Museo; Negozio; Monastero; Cattedrale; Mulino; Stalla; Serra; Trullo; Palafitta; Grattacielo; Albergo; Caserma; Carcere; Faro; Stadio; Chalet; Masseria; Nuraghe; Bunker; Rifugio; Capannone; Ristorante
Novi:
1. Basilica
2. Pieve
3. Santuario
4. Battistero
5. Campanile
6. Sinagoga
7. Moschea
8. Arena (Anfiteatro)
9. Terme
10. Cinema
11. Auditorium
12. Palazzetto dello sport (Palasport)
13. Palestra
14. Piscina
15. Ippodromo
16. Mercato coperto (Mercato)
17. Supermercato
18. Centro commerciale
19. Galleria
20. Banca
21. Ufficio postale (Posta)
22. Tribunale
23. Vigili del fuoco
24. Ambasciata
25. Università
26. Liceo
27. Asilo
28. Scuola materna
29. Seminario
30. Conservatorio
31. Osservatorio
32. Ambulatorio
33. Farmacia
34. Casa di riposo (Ricovero)
35. Sanatorio
36. Pensione
37. Ostello
38. Agriturismo
39. Locanda
40. Osteria
41. Pizzeria
42. Bar
43. Caffè
44. Gelateria
45. Pasticceria
46. Panificio (Forno)
47. Frantoio
48. Caseificio
49. Acciaieria
50. Raffineria
51. Centrale elettrica (Centrale)
52. Diga
53. Hangar
54. Aeroporto (Terminal)
55. Porto
56. Autostazione
57. Parcheggio multipiano
58. Silo
59. Fienile
60. Cascinale
61. Capanno
62. Baracca
63. Igloo
64. Chiosco
65. Casa colonica (Cascina)
66. Villetta
67. Casa a schiera
68. Appartamento (Condominio)
69. Abbazia
70. Fortezza (Forte)
71. Cimitero

### D31001_01 – Cita un marchio di autoradio, altoparlanti o amplificatori per auto.
Granice: Conta solo il nome del marchio (anche di un'azienda produttrice di apparecchi audio per auto); non contano nomi di modelli, tipi di prodotto né accessori.
Osnovni popis: Pioneer; Sony; JVC; Kenwood; Alpine; Blaupunkt; JBL; Bose; Focal; Hertz; Audison; Clarion; Panasonic; Kicker; Rockford Fosgate; Harman Kardon; Infinity; Crunch; Pyle; Ground Zero; Mac Audio; Nakamichi; Mosconi; Grundig
Novi:
1. Phonocar (Phonocar)
2. Voxson
3. Autovox
4. Roadstar
5. Philips
6. Becker
7. Telefunken
8. Sanyo
9. Mitsubishi
10. Eclipse
11. Hifonics
12. Boston Acoustics
13. Polk Audio
14. MTX
15. Eton
16. Morel
17. Dynaudio
18. Helix
19. Brax
20. Zapco
21. Phoenix Gold
22. JL Audio
23. Cerwin-Vega
24. Magnat
25. ESX
26. Dietz
27. Gladen
28. Axton
29. Digital Designs
30. Bang & Olufsen
31. Elettromedia
32. Vibe Audio

### D31002_01 – Cita un modello di automobile sportiva molto noto nei paesi della lega.
Granice: Conta solo un modello di auto sportiva stradale; non valgono marche da sole, auto da corsa né modelli con nome di animale.
Osnovni popis: Ferrari F40; Ferrari Testarossa; Ferrari 308 GTB; Ferrari 488; Ferrari LaFerrari; Ferrari Enzo; Ferrari Dino; Ferrari 250 GTO; Lamborghini Countach; Lamborghini Diablo; Lamborghini Aventador; Porsche 911; Porsche Boxster; Porsche 918 Spyder; Alfa Romeo Spider; Alfa Romeo 33 Stradale; Alfa Romeo 8C; Lancia Stratos; Maserati GranTurismo; Maserati MC20; Fiat 124 Spider; Aston Martin DB5; Aston Martin Vantage; Lotus Elise; Mazda MX-5; Chevrolet Corvette; BMW M3; Audi R8; Nissan GT-R
Novi:
1. Ferrari 458 Italia
2. Ferrari F50
3. Ferrari 328
4. Ferrari 348
5. Ferrari F355
6. Ferrari 360 Modena
7. Ferrari F430
8. Ferrari 512 TR
9. Ferrari 550 Maranello
10. Ferrari 599 GTB
11. Ferrari California
12. Ferrari F12
13. Ferrari 812 Superfast
14. Ferrari SF90
15. Ferrari Roma
16. Ferrari Portofino
17. Ferrari 275 GTB
18. Ferrari Daytona (Ferrari 365 GTB/4)
19. Ferrari Mondial
20. Ferrari 456
21. Ferrari 612 Scaglietti
22. Lamborghini Miura
23. Lamborghini Huracán (Lamborghini Huracan)
24. Lamborghini Espada
25. Lamborghini Jarama
26. Lamborghini Jalpa
27. Lamborghini Silhouette
28. Lamborghini Centenario
29. Lamborghini Sián
30. Lamborghini Revuelto
31. Lamborghini Islero
32. Maserati Bora
33. Maserati Merak
34. Maserati Khamsin
35. Maserati 3200 GT
36. Maserati MC12
37. Maserati Ghibli
38. Maserati Shamal
39. Maserati Biturbo
40. Maserati Mistral
41. Alfa Romeo 4C
42. Alfa Romeo Brera
43. Alfa Romeo GTV
44. Alfa Romeo Giulia Sprint GT
45. Alfa Romeo Giulietta Sprint
46. Alfa Romeo Montreal
47. Alfa Romeo SZ
48. Alfa Romeo RZ
49. Alfa Romeo 8C Competizione
50. Lancia Fulvia Coupé
51. Lancia Montecarlo
52. Lancia Delta Integrale
53. Lancia 037
54. Lancia Aurelia B24
55. De Tomaso Mangusta
56. De Tomaso Vallelunga
57. De Tomaso Guarà
58. Fiat X1/9
59. Fiat Coupé
60. Fiat Dino
61. Fiat 850 Spider
62. Fiat Barchetta
63. Fiat Abarth 595 (Abarth 500)
64. Abarth 124 Spider
65. Abarth 695
66. Pagani Zonda
67. Pagani Huayra
68. Bizzarrini 5300 GT
69. Iso Grifo
70. Iso Rivolta
71. ATS 2500 GT
72. Porsche 356
73. Porsche 924
74. Porsche 928
75. Porsche 944
76. Porsche 968
77. Porsche 959
78. Porsche Carrera GT
79. Porsche Taycan
80. Porsche 914
81. Jaguar E-Type
82. Jaguar XK120
83. Jaguar F-Type
84. Jaguar XJ220
85. Aston Martin DB4
86. Aston Martin DB9
87. Aston Martin DBS
88. Aston Martin Vanquish
89. Lotus Esprit
90. Lotus Europa
91. Lotus Evora
92. McLaren F1
93. McLaren 720S
94. McLaren P1
95. Audi TT
96. Audi Quattro
97. BMW M1
98. BMW Z4
99. BMW Z8
100. BMW Z3
101. BMW M2
102. Mercedes 300 SL (Mercedes Gullwing)
103. Mercedes SLS AMG
104. Mercedes AMG GT
105. Mercedes SL
106. Nissan 350Z
107. Nissan 370Z
108. Nissan Skyline GT-R
109. Nissan Fairlady Z
110. Toyota Supra
111. Toyota MR2
112. Toyota GT86
113. Toyota Celica
114. Honda NSX
115. Honda S2000
116. Mazda RX-7
117. Mazda RX-8
118. Mitsubishi 3000GT
119. Ford GT
120. Ford GT40
121. Chevrolet Camaro
122. Bugatti Veyron
123. Bugatti Chiron

### D31003_01 – Cita una parte dell'auto che si consuma con l'uso e va sostituita dopo un certo tempo o chilometraggio.
Granice: Parti con durata limitata che si sostituiscono periodicamente o alla rottura; non sono liquidi (olio, carburante, liquido dei freni) e non sono pneumatici.
Osnovni popis: Pastiglie dei freni; Dischi dei freni; Ganasce dei freni; Tergicristalli; Batteria; Filtro dell'aria; Filtro dell'abitacolo; Filtro dell'olio; Filtro del carburante; Frizione; Ammortizzatori; Lampadine; Marmitta; Cinghia dell'alternatore; Giunto omocinetico; Silent-block; Cuscinetti delle ruote
Novi:
1. Candele (Candele di accensione)
2. Candelette
3. Cinghia di distribuzione (Cinghia dentata)
4. Cinghia dei servizi (Cinghia trapezoidale)
5. Tendicinghia
6. Pompa dell'acqua
7. Guarnizione della testata
8. Spingidisco
9. Cavi delle candele
10. Bobine
11. Sonda lambda
12. Catalizzatore
13. Filtro antiparticolato (FAP)
14. Fusibili
15. Motorino d'avviamento
16. Alternatore
17. Braccetti (Braccio oscillante)
18. Testine dello sterzo (Testina)
19. Snodi sferici
20. Cuffie dei semiassi
21. Tamburi dei freni
22. Iniettori
23. Compressore del climatizzatore
24. Paraolio
25. Rotula (Rotule)

### D31006_01 – Cita un negozio di elettronica o di elettrodomestici conosciuto in Italia, Svizzera, Malta o San Marino.
Granice: Contano catene e marchi di negozi noti di elettronica o elettrodomestici con punti vendita nella regione; non contano singoli negozi di quartiere, marche di prodotti né siti di vendita senza negozio fisico.
Osnovni popis: MediaWorld; Unieuro; Euronics; Expert; Interdiscount; Fust; Melectronics; Digitec
Novi:
1. Trony
2. Comet
3. Marco Polo Expert (Expert Marco Polo)
4. Fnac

### D31202_01 – Cita un capo di abbigliamento sportivo, cioè un indumento che si indossa per fare sport, allenarsi o andare in palestra.
Granice: Conta ogni indumento indossato per praticare sport o allenamento fisico; non contano scarpe, accessori, costumi da bagno e capi da passeggio o tempo libero.
Osnovni popis: Tuta; Pantaloncini; Leggings; Felpa; Pantaloni della tuta; Giacca a vento; Canottiera; Maglia da calcio; Tuta da sci; Gonnellina da tennis; Kimono da judo; Calzamaglia; Pantaloncini da ciclismo; Reggiseno sportivo; Maglia termica
Novi:
1. Pantaloni da ciclismo (Salopette)
2. Salopette da ciclismo
3. Maglia da ciclismo
4. Maglia da corsa
5. Maglia da running
6. Maglietta sportiva (T-shirt tecnica)
7. Maglietta da palestra
8. Top da palestra
9. Canotta da basket
10. Divisa da basket
11. Pantaloncini da basket
12. Pantaloncini da calcio
13. Calzettoni (Calzettoni da calcio)
14. Pantaloncini da corsa
15. Pantaloncini da running
16. Pantaloncini da palestra
17. Pantaloni da running
18. Collant da running
19. Collant sportivo
20. Giacca antivento
21. Giacca da running
22. K-way
23. Giubbotto antipioggia
24. Pile sportivo
25. Giacca da sci
26. Pantaloni da sci
27. Salopette da sci
28. Giacca da snowboard
29. Sottotuta
30. Intimo tecnico
31. Intimo termico
32. Maglia da sci di fondo
33. Body da ginnastica
34. Body da danza
35. Gonna da danza
36. Tutina da ginnastica
37. Divisa da pallavolo
38. Divisa da rugby
39. Maglia da rugby
40. Maglia da basket
41. Maglia da tennis
42. Polo da tennis
43. Abito da tennis
44. Tuta da jogging
45. Tuta da ginnastica artistica
46. Tuta da scherma
47. Giacca da scherma
48. Kimono da karate
49. Dobok
50. Pantaloncini da boxe
51. Muta
52. Muta da sub
53. Muta da surf
54. Maglia da sub
55. Tuta da motociclista
56. Tuta da kart
57. Tuta da pilota
58. Tuta da equitazione
59. Giacca da equitazione
60. Pantaloni da equitazione
61. Pantaloni da golf
62. Polo da golf
63. Maglia da hockey
64. Giacca da arrampicata
65. Pantaloni da arrampicata
66. Pantaloni da trekking
67. Pantaloni da montagna
68. Giacca da trekking
69. Giacca da montagna
70. Pantaloni da yoga
71. Pantaloni da pilates
72. Maglia da yoga
73. Tuta felpata
74. Completo da jogging
75. Gilet sportivo
76. Gilet da running
77. Gilet da ciclismo
78. Maglia a maniche lunghe
79. Maglia a maniche corte
80. Giacca da tuta
81. Pantaloni da allenamento
82. Pantaloncini da allenamento
83. Canotta da allenamento
84. Body

### D31204_01 – Nomina un marchio di abbigliamento conosciuto in tutta la regione (Italia, Svizzera, Malta, San Marino, Vaticano).
Granice: Conta marchi e case di moda di vestiti e abbigliamento sportivo; non conta negozi generici, tipi di capi, né marchi di sole scarpe, borse o profumi.
Osnovni popis: Benetton; Gucci; Armani; Prada; Versace; Zara; Diesel; Dolce & Gabbana; Max Mara; Moncler; Stone Island; Fila; Kappa; Valentino; Missoni; Moschino; Fendi; Lacoste; Nike; Adidas; Levi's; H&M; Calzedonia; Intimissimi; OVS; Ellesse; Sergio Tacchini; Trussardi; Pinko; Liu Jo; Yamamay; Replay; Brunello Cucinelli; Roberto Cavalli; Sisley; Mammut; Tally Weijl; Akris; Calida
Novi:
1. Armani Exchange
2. Gianfranco Ferré
3. Salvatore Ferragamo
4. Etro
5. Marni
6. Bottega Veneta
7. Loro Piana
8. Zegna (Ermenegildo Zegna)
9. Herno
10. Stefanel
11. Patrizia Pepe
12. Twin-Set
13. Elisabetta Franchi
14. Alberta Ferretti
15. Blumarine
16. Iceberg
17. Gaudì
18. Byblos
19. Genny
20. Krizia
21. Mila Schön
22. Laura Biagiotti
23. Ferrè
24. Richmond
25. John Richmond
26. Dirk Bikkembergs
27. Bikkembergs
28. Ermanno Scervino
29. Philipp Plein
30. Dsquared2
31. Harmont & Blaine
32. Boggi
33. Motivi
34. Antony Morato
35. Gas
36. Miss Sixty
37. Fornarina
38. Carrera Jeans
39. Napapijri
40. K-Way
41. Colmar
42. Peuterey
43. Save the Duck
44. CP Company
45. Paul&Shark (Paul & Shark)
46. Lotto
47. Diadora
48. Robe di Kappa
49. PKZ
50. Playlife
51. Undercolors
52. Piazza Italia
53. Terranova
54. Original Marines
55. Guess
56. Pepe Jeans
57. Wrangler
58. Hugo Boss
59. Tommy Hilfiger
60. Charles Vögele
61. Superdry
62. Bogner
63. Jack Wolfskin

### D31506_01 – Nomina uno sport o un gioco all'aperto che i bambini praticavano durante le vacanze estive (anni '70–2000).
Granice: Conta solo uno sport o un gioco praticato all'aperto da bambini durante le vacanze estive; non contano luoghi di vacanza (mare, campeggio), attività scolastiche né giochi al chiuso.
Osnovni popis: Calcio; Nuoto; Bicicletta; Pallavolo; Beach volley; Ping pong; Pattinaggio; Nascondino; Pesca; Corsa; Tennis; Tuffi; Skateboard; Canoa; Surf; Palla prigioniera; Tiro alla fune
Novi:
1. Pallacanestro (Basket)
2. Guardie e ladri
3. Un due tre stella
4. Strega comanda colore
5. Regina reginella
6. Mosca cieca
7. Campana (Settimana)
8. Biglie (Palline)
9. Ruba bandiera
10. Elastico (Gioco dell'elastico)
11. Cerchio (Hula hoop)
12. Giro girotondo (Girotondo)
13. Acchiapparella (Acchiappino)
14. Tana libera tutti
15. Tiro con l'arco
16. Frisbee
17. Aquilone (Aquiloni)
18. Fionda
19. Trottola
20. Carrello (Cassette)
21. Carrettino
22. Monopattino
23. Rollerblade (Pattini in linea)
24. Go-kart
25. Beach tennis
26. Badminton
27. Paddle
28. Snorkeling
29. Paddle surf (SUP)
30. Pedalò
31. Vela
32. Canottaggio
33. Mountain bike
34. Equitazione
35. Arrampicata
36. Escursionismo (Trekking)
37. Gioco dei quattro cantoni
38. Caccia al tesoro
39. Pistole ad acqua
40. Gavettoni
41. Partitella (Partita a calcetto)
42. Palla al muro (Palla contro il muro)
43. Tamburello
44. Pallacorda
45. Staffetta

### D31801_01 – Cita squadre di calcio di Svizzera, Italia, Malta o San Marino che hanno giocato in Champions League.
Granice: Conta ogni club di questi quattro Paesi che ha disputato almeno una partita di Champions League, anche nei turni preliminari; non contano Coppa UEFA, Europa League o Coppa delle Coppe.
Osnovni popis: Juventus; Milan; Inter; Roma; Lazio; Napoli; Atalanta; Sampdoria; Parma; Basilea; Young Boys; Grasshoppers; Valletta; Floriana; Birkirkara; La Fiorita
Novi:
1. Fiorentina
2. Udinese
3. Bologna
4. Chievo (Chievo Verona)
5. Zurigo (FC Zurigo)
6. Sion
7. Thun
8. Servette
9. Sliema Wanderers
10. Hibernians (Hibernians Paola)
11. Balzan
12. Marsaxlokk
13. Tre Fiori
14. Folgore
15. Tre Penne
16. Murata
17. Domagnano
18. Libertas
19. Cosmos
20. Faetano
21. Virtus

### D31803_01 – Cita una parte fisica o una struttura di uno stadio di calcio.
Granice: Contano solo elementi fissi dello stadio o del campo (per esempio tribune, porte, tabellone); non contano persone, cibi, oggetti portati dai tifosi, né nomi di squadre o città.
Osnovni popis: tribuna; curva; gradinata; distinti; anello; porta; traversa; palo; rete; area di rigore; cerchio di centrocampo; bandierina del calcio d'angolo; panchina; spogliatoi; tunnel; sala stampa; tabellone; maxischermo; torre faro; seggiolino; prato; pista d'atletica; recinzione; tornello; biglietteria; fossato; gabbia
Novi:
1. Spalti
2. Settore ospiti
3. Parterre
4. Tribuna stampa
5. Tribuna autorità (Tribuna d'onore)
6. Tribuna centrale
7. Curva nord
8. Curva sud
9. Terreno di gioco (Rettangolo di gioco)
10. Linea di fondo
11. Linea laterale
12. Linea di porta
13. Linea di metà campo
14. Punto di rigore (Dischetto)
15. Lunetta
16. Area tecnica
17. Cabina di commento (Cabina stampa)
18. Skybox (Palco vip)
19. Palco d'onore
20. Chioschi
21. Servizi igienici (Bagni)
22. Sala medica (Infermeria)
23. Sala antidoping
24. Sala conferenze
25. Zona mista (Mixed zone)
26. Riflettori (Fari)
27. Pensilina (Copertura)
28. Barriere
29. Rete di protezione
30. Scalinata
31. Sottopassaggio
32. Cartelloni pubblicitari (Led a bordo campo)
33. Segnapunti
34. Campo di allenamento
35. Club shop

### D31804_01 – Cita una nazionale di calcio che ha giocato almeno una partita in una fase finale dei Mondiali maschili.
Granice: Conta ogni nazionale maschile che ha disputato almeno una partita in una fase finale dei Mondiali, anche una sola volta e anche se oggi non esiste più (es. Unione Sovietica). Non contano squadre di club, Mondiali femminili né semplici qualificazioni.
Osnovni popis: Brasile; Germania; Italia; Argentina; Francia; Spagna; Inghilterra; Paesi Bassi; Uruguay; Messico; Belgio; Portogallo; Svizzera; Svezia; Stati Uniti; Giappone; Corea del Sud; Croazia; Danimarca; Polonia; Russia; Unione Sovietica; Austria; Cile; Colombia; Camerun; Marocco; Nigeria; Senegal; Ghana; Costa d'Avorio; Egitto; Arabia Saudita; Iran; Australia; Canada; Costa Rica; Ecuador; Perù; Paraguay; Bolivia; Cecoslovacchia; Repubblica Ceca; Ungheria; Romania; Bulgaria; Jugoslavia; Serbia; Serbia e Montenegro; Bosnia ed Erzegovina; Slovenia; Slovacchia; Grecia; Turchia; Norvegia; Scozia; Galles; Irlanda del Nord; Tunisia; Algeria; Honduras; El Salvador; Cuba; Giamaica; Trinidad e Tobago; Panama; Haiti; Zaire; Corea del Nord; Cina; Kuwait; Iraq; Qatar; Nuova Zelanda; Togo; Indie Orientali Olandesi
Novi:
1. Repubblica d'Irlanda (Irlanda)
2. Sudafrica
3. Ucraina
4. Israele
5. Angola
6. Emirati Arabi Uniti
7. Islanda
8. Germania Est (Repubblica Democratica Tedesca)

### D31902_01 – Cita un atleta di uno sport invernale sulla neve o sul ghiaccio.
Granice: Conta il nome di un atleta reale che pratica o ha praticato uno sport sulla neve o sul ghiaccio (sci alpino, sci di fondo, biathlon, salto con gli sci, pattinaggio, curling, bob ecc.); non contano squadre, allenatori o atleti di sport non invernali.
Osnovni popis: Alberto Tomba; Deborah Compagnoni; Federica Brignone; Sofia Goggia; Manuela Di Centa; Giorgio Di Centa; Dorothea Wierer; Arianna Fontana; Carolina Kostner; Lara Gut-Behrami; Marco Odermatt; Dario Cologna; Didier Cuche; Beat Feuz; Michelle Gisin; Vreni Schneider; Stefania Belmondo; Lisa Vittozzi; Simon Ammann; Amos Mosaner; Carlo Janka; Erika Hess; Maria Walliser; Christof Innerhofer; Peter Fill; Alex Insam
Novi:
1. Gustav Thöni (Gustavo Thöni)
2. Piero Gros
3. Paolo De Chiesa
4. Richard Kerschbaumer
5. Isolde Kostner
6. Giorgio Rocca
7. Kristian Ghedina
8. Werner Heel
9. Dominik Paris
10. Max Blardone
11. Massimiliano Blardone
12. Ramon Zenhäusern
13. Loïc Meillard
14. Franjo von Allmen
15. Niels Hintermann
16. Mauro Caviezel
17. Paul Accola
18. Pirmin Zurbriggen
19. Peter Müller
20. Franz Heinzer
21. Urs Lehmann
22. Bernhard Russi
23. Michela Figini
24. Sonja Nef
25. Corinne Suter
26. Wendy Holdener
27. Dominique Gisin
28. Gianluca Cologna
29. Federico Pellegrino
30. Francesco De Fabiani
31. Maurizio De Zolt
32. Silvio Fauner
33. Gabriella Paruzzi
34. Armin Zöggeler
35. Lukas Hofer
36. Dominik Windisch
37. Davide Ghiotto
38. Francesca Lollobrigida
39. Andrea Giovannini
40. Sonja Henie
41. Stéphane Lambiel
42. Shaun White
43. Mikaela Shiffrin
44. Marcel Hirscher
45. Lindsey Vonn
46. Hermann Maier
47. Aksel Lund Svindal
48. Kjetil Jansrud
49. Benjamin Raich
50. Ingemar Stenmark
51. Tina Maze
52. Janica Kostelić
53. Bode Miller
54. Ted Ligety
55. Petra Vlhová
56. Anja Pärson
57. Michela Moioli
58. Giuliano Razzoli
59. Manfred Mölgg
60. Daniela Ceccarelli
61. Silvano Beltrametti
62. Michael von Grünigen
63. Cristian Zorzi
