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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_02 – Cita una cascata naturale nell'area di Svizzera, Italia, San Marino, Vaticano o Malta.
Granice: Conta solo cascate naturali (non dighe, fontane o cascate artificiali); Malta non ha cascate naturali note.
Osnovni popis: Cascate delle Marmore; Cascate del Reno; Cascate di Reichenbach; Staubbachfälle; Giessbachfälle; Cascate del Toce; Cascata di Varone; Cascate del Lillaz
Novi:
1. Cascate di Fanes
2. Cascate del Serio
3. Cascate di Riva
4. Cascate di Stanghe
5. Cascate di Parcines
6. Cascate Nardis
7. Fiumelatte
8. Cascate di Trümmelbach
9. Cascata del Pissevache
10. Cascate di Foroglio
11. Cascate di Monte Gelato
12. Cascate dell'Acquacheta
13. Cascate del Rutor
14. Cascate del Dardagna
15. Cascata di Handeck
16. Cascate di Lares
17. Cascate del Piumogna
18. Cascate di Saent

### K0101_03 – Cita un canale navigabile artificiale o un corso d'acqua canalizzato nell'area di Svizzera, Italia, San Marino, Vaticano o Malta.
Granice: Conta solo canali artificiali o corsi d'acqua canalizzati su cui si può navigare; non contano fiumi naturali, canali solo per irrigazione né il Canal Grande di Venezia.
Osnovni popis: Naviglio Grande; Naviglio Pavese; Naviglio della Martesana; Canale Milano-Cremona-Po; Canale del Brenta; Litoranea Veneta
Novi:
1. Naviglio di Bereguardo
2. Naviglio di Paderno
3. Canale dei Navicelli
4. Canale Bianco
5. Idrovia Ferrarese
6. Canale Fissero-Tartaro-Canalbianco
7. Canale Nuovissimo del Brenta
8. Canale Lemene
9. Zihlkanal
10. Linthkanal
11. Canal d'Entreroches
12. Canale della Broye
13. Hagneckkanal
14. Canale Burana-Po di Volano

### K0102_01 – Cita una città con un centro storico famoso, che sia una delle attrazioni più note del suo paese.
Granice: Solo città, non paesi o villaggi; il centro storico deve essere una nota attrazione turistica.
Osnovni popis: Roma; Firenze; Venezia; Napoli; Siena; Verona; La Valletta; Bologna; Lucca; Assisi; Bergamo; Berna; Lucerna; Lecce; Matera; Mdina; San Marino; Ravenna; Urbino; Ferrara; Perugia; Ginevra; Zurigo; Basilea
Novi:
1. Pisa
2. Torino
3. Genova
4. Palermo
5. Siracusa
6. Mantova
7. Padova
8. Trieste
9. Vicenza
10. Cremona
11. Pavia
12. Como
13. Trento
14. Bolzano
15. Modena
16. Parma
17. Lugano
18. Bellinzona
19. Friburgo
20. Losanna
21. Coira
22. Soletta
23. Schaffhausen
24. Spoleto
25. Orvieto
26. Viterbo
27. Cagliari
28. Catania
29. Trapani
30. Noto
31. Ragusa
32. Modica
33. Alghero
34. Gubbio
35. Cortona
36. Arezzo
37. Pistoia
38. Brescia
39. Piacenza
40. Treviso
41. Udine
42. Aosta
43. Asti
44. Ancona
45. Otranto
46. Trani
47. Gallipoli
48. Bari
49. Birgu
50. Sion
51. San Gallo
52. Winterthur

### K0103_01 – Cita località il cui nome contiene il nome di un santo.
Granice: Valgono paesi e frazioni in CH, IT, MT, SM con un nome di santo (San, Santa, Sant', Saint, Sankt). Non valgono città senza nome di santo né nomi di santi da soli.
Osnovni popis: San Gallo; Sanremo; San Marino; San Gimignano; Santa Margherita Ligure; San Benedetto del Tronto; Santa Marinella; Santa Maria di Leuca; Santa Maria Capua Vetere; San Giovanni Rotondo; San Bernardino; Santa Venera; San Ġiljan; San Pawl il-Baħar; Santa Luċija; San Ġwann; Saint-Vincent
Novi:
1. San Donato Milanese
2. San Giuliano Milanese
3. San Vito al Tagliamento
4. San Daniele del Friuli
5. San Giovanni in Persiceto
6. San Casciano in Val di Pesa
7. Santa Fiora
8. San Quirico d'Orcia
9. San Candido
10. San Martino di Castrozza
11. San Vigilio di Marebbe
12. St. Moritz
13. Sankt Margrethen
14. Saint-Maurice
15. Saint-Imier
16. San Vittore
17. San Nazzaro
18. San Pellegrino Terme
19. San Severo
20. San Felice Circeo
21. San Vito Lo Capo
22. San Teodoro
23. Santa Teresa Gallura
24. Santo Stefano di Camastra
25. San Giovanni Valdarno
26. Sant'Agata de' Goti
27. Sant'Agnello
28. Sant'Antioco
29. San Leo
30. Saint-Prex
31. Sankt Antönien
32. Sant'Ilario d'Enza
33. San Biagio di Callalta

### K0103_02 – Cita località il cui nome contiene una parola per «ponte».
Granice: Valgono località in CH, IT, MT, SM il cui nome contiene una parola per ponte in una lingua locale (ponte, pont, Brugg, Brücke ecc.). Non valgono nomi di ponti famosi o di quartieri senza questa parola nel nome.
Osnovni popis: Ponte di Legno; Ponte Tresa; Pontedera; Ponte San Pietro; Ponte di Piave; Ponte Valtellina; Ponte San Giovanni; Brugg
Novi:
1. Pontremoli
2. Ponte Nossa
3. Pontassieve
4. Pontedassio
5. Ponte dell'Olio
6. Pont-Saint-Martin
7. Pont-Canavese
8. Pontebba
9. Pontecagnano
10. Pontecorvo
11. Pontelandolfo
12. Pontoglio
13. Ponteranica
14. Pontevico
15. Ponte Capriasca
16. Ponte Brolla
17. Pontresina
18. Ponte nelle Alpi
19. Ponte Buggianese
20. Ponte San Nicolò
21. Pontelongo
22. Pontinvrea
23. Ponte Lambro

### K0103_03 – Cita località il cui nome contiene una parola per «montagna» o «collina».
Granice: Valgono località in CH, IT, MT, SM il cui nome contiene una parola per montagna, monte, colle, collina o mont (in qualsiasi lingua locale). Non valgono nomi di montagne o colline da sole, né località senza tale parola nel nome.
Osnovni popis: Montepulciano; Montecatini Terme; Montevarchi; Colle Val d'Elsa; Montreux; Montagnola; Montegiardino; Monte San Savino; Montana; Montecarlo; Monte Carasso
Novi:
1. Montalcino
2. Montefiascone
3. Monteriggioni
4. Montesilvano
5. Montichiari
6. Montegrotto Terme
7. Montebelluna
8. Montecchio Maggiore
9. Montefalco
10. Monte Sant'Angelo
11. Monte di Procida
12. Montesarchio
13. Monthey
14. Monteceneri
15. Le Mont-sur-Lausanne
16. Collegno
17. Collecchio
18. Colle Isarco
19. Montalto Uffugo
20. Montoro
21. Monte Argentario
22. Montone
23. Collebeato
24. Colle Umberto

### K0103_04 – Cita località il cui nome significa «nuovo».
Granice: Valgono località in CH, IT, SM il cui nome contiene una parola per nuovo in una lingua locale (nuovo, nova, nuova, neu, nouveau, novi ecc.). Non valgono località il cui nome ha altra origine, anche se suona simile.
Osnovni popis: Neuchâtel; Neuhausen am Rheinfall; Novi Ligure; Nova Milanese; Villanova d'Asti; Castelnuovo Don Bosco; Castelnuovo di Garfagnana; Nova Siri; Novacella
Novi:
1. Villeneuve
2. La Neuveville
3. Neunkirch
4. Neuenegg
5. Neuenhof
6. Neu St. Johann
7. Châteauneuf
8. Terranova di Pollino
9. Terranova da Sibari
10. Castelnovo ne' Monti
11. Castelnovo di Sotto
12. Castelnuovo Scrivia
13. Castelnuovo Berardenga
14. Cittanova
15. Nova Levante
16. Nova Ponente
17. Novafeltria
18. Villanova Mondovì
19. Villanova del Ghebbo
20. Borgonovo Val Tidone
21. Roccanova
22. Casalnuovo di Napoli
23. Novi di Modena
24. Novi Velia
25. Napoli
26. Neuhaus

### K0104_01 – Cita una montagna o una vetta molto alta di questa area.
Granice: Solo singole vette con nome proprio, non catene montuose, passi o colli; non vale una vetta fuori dall'area.
Osnovni popis: Monte Bianco; Cervino; Etna; Monte Rosa; Jungfrau; Eiger; Gran Sasso; Gran Paradiso; Piz Bernina; Ortles; Monviso; Dom; Weisshorn; Finsteraarhorn; Piz Palü; Adamello
Novi:
1. Nordend
2. Lyskamm
3. Weissmies
4. Aletschhorn
5. Mönch
6. Piz Roseg
7. Piz Buin
8. Grand Combin
9. Dent Blanche
10. Königspitze
11. Cevedale
12. Marmolada
13. Tre Cime di Lavaredo
14. Civetta
15. Monte Pelmo
16. Antelao
17. Monte Disgrazia
18. Presolana
19. Monte Cimone
20. Monte Vettore
21. Monte Amiata
22. Stromboli
23. Vesuvio
24. Säntis
25. Pilatus
26. Rigi
27. Titlis
28. Piz Badile
29. Wetterhorn
30. Schreckhorn
31. Tödi
32. Piz Kesch
33. Rocciamelone
34. Monte Baldo
35. Monte Grappa
36. Pizzo Cengalo
37. Punta Gnifetti
38. Alphubel
39. Täschhorn
40. Nadelhorn
41. Lagginhorn
42. Sassolungo
43. Catinaccio
44. Sciliar
45. Monte Cristallo
46. Cima d'Asta
47. Monte Pisanino
48. Monte Cervati
49. Monte Pollino

### K0104_02 – Cita una regione storica o una provincia tradizionale di questa area.
Granice: Solo nomi tradizionali di regioni o territori (anche italiane, come Toscana, o svizzere, come Vallese); non interi Stati, non singole città e non province amministrative moderne senza nome proprio.
Osnovni popis: Toscana; Lombardia; Piemonte; Sicilia; Sardegna; Veneto; Liguria; Emilia; Romagna; Marche; Umbria; Lazio; Abruzzo; Puglia; Calabria; Campania; Basilicata; Molise; Friuli; Trentino; Alto Adige; Valle d'Aosta; Ticino; Grigioni; Vallese; Tirolo; Brianza; Lunigiana
Novi:
1. Salento
2. Garfagnana
3. Maremma
4. Chianti
5. Franciacorta
6. Monferrato
7. Langhe
8. Roero
9. Canavese
10. Ossola
11. Cadore
12. Polesine
13. Carnia
14. Venezia Giulia
15. Ciociaria
16. Irpinia
17. Sannio
18. Cilento
19. Capitanata
20. Murgia
21. Barbagia
22. Gallura
23. Logudoro
24. Campidano
25. Oltrepò Pavese
26. Lomellina
27. Mugello
28. Casentino
29. Emmental
30. Oberland Bernese
31. Surselva
32. Sopraceneri
33. Sottoceneri
34. Mendrisiotto
35. Appenzello
36. Gruyère
37. Seeland
38. Giura
39. Svizzera centrale
40. Savoia
41. Venezia Tridentina
42. Tuscia
43. Sabina
44. Ogliastra
45. Bassa Padana
46. Pianura Padana
47. Marca Trevigiana
48. Contea di Modica

### K0104_03 – Cita un parco nazionale ufficiale di questa area.
Granice: Solo parchi nazionali ufficialmente istituiti in Italia o in Svizzera; non parchi regionali, riserve naturali, parchi marini o aree protette locali.
Osnovni popis: Gran Paradiso; Cinque Terre; Stelvio; Gargano; Abruzzo, Lazio e Molise; Vesuvio; Pollino; Majella; Aspromonte; Circeo; Arcipelago Toscano; Asinara; La Maddalena; Parco nazionale svizzero; Sila; Dolomiti Bellunesi; Foreste Casentinesi; Val Grande; Appennino Tosco-Emiliano
Novi:
1. Gran Sasso e Monti della Laga
2. Monti Sibillini
3. Alta Murgia
4. Appennino Lucano Val d'Agri Lagonegrese
5. Cilento, Vallo di Diano e Alburni
6. Pantelleria

### K0105_01 – Cita una località con impianti per sport invernali (sci o neve) frequentata dai turisti.
Granice: Località alpine o appenniniche in Svizzera o Italia; non Malta, San Marino o Città del Vaticano; non singole piste o impianti.
Osnovni popis: Cortina d'Ampezzo; St. Moritz; Zermatt; Cervinia; Davos; Madonna di Campiglio; Sestriere; Livigno; Bormio; Verbier; Crans-Montana; Val Gardena; Arosa; Corvara; Courmayeur; Campo Imperatore; Roccaraso; Engelberg; Lenzerheide
Novi:
1. Alta Badia
2. Kronplatz
3. Alpe di Siusi
4. Val di Fassa
5. Canazei
6. Ortisei
7. San Martino di Castrozza
8. Pinzolo
9. Passo Tonale
10. Ponte di Legno
11. Aprica
12. Bardonecchia
13. Claviere
14. Limone Piemonte
15. La Thuile
16. Pila
17. Champoluc
18. Gressoney
19. Alagna Valsesia
20. Macugnaga
21. Abetone
22. Sestola
23. Ovindoli
24. Prato Nevoso
25. Folgaria
26. Andalo
27. Sappada
28. Tarvisio
29. Arabba
30. Laax
31. Flims
32. Gstaad
33. Wengen
34. Grindelwald
35. Mürren
36. Adelboden
37. Saas-Fee
38. Andermatt
39. Villars
40. Les Diablerets
41. Leysin
42. Champéry
43. Nendaz
44. Lenk
45. Klosters
46. Flumserberg
47. Pontresina
48. Scuol
49. Disentis
50. Airolo
51. Bosco Gurin
52. Leukerbad
53. Bettmeralp
54. Zinal
55. Grächen
56. Chiesa in Valmalenco
57. Lavarone
58. Monterosa Ski

### K0105_02 – Cita una località costiera di Italia o Malta nota per spiagge e vacanze estive.
Granice: Città o località sul mare in Italia o Malta, conosciute per spiagge e turismo estivo; non singole spiagge, baie o isole.
Osnovni popis: Rimini; Sorrento; Positano; Amalfi; Riccione; Jesolo; Sliema; Sanremo; Viareggio; Taormina; Alassio; Lignano Sabbiadoro; Forte dei Marmi; Mellieħa; Bugibba; Cesenatico; Diano Marina; Marsalforn
Novi:
1. Gallipoli
2. Bibione
3. Caorle
4. Cattolica
5. Gabicce Mare
6. Senigallia
7. San Benedetto del Tronto
8. Pescara
9. Vieste
10. Peschici
11. Tropea
12. Scalea
13. Maratea
14. Paestum
15. Gaeta
16. Sperlonga
17. San Felice Circeo
18. Terracina
19. Alghero
20. Porto Cervo
21. Santa Teresa Gallura
22. Villasimius
23. Cefalù
24. San Vito Lo Capo
25. Giardini Naxos
26. Otranto
27. Porto Cesareo
28. Santa Maria di Leuca
29. Polignano a Mare
30. Monopoli
31. Pesaro
32. Lerici
33. Camogli
34. Portofino
35. Santa Margherita Ligure
36. Rapallo
37. Finale Ligure
38. Laigueglia
39. Bordighera
40. Ventimiglia
41. Lido di Camaiore
42. Marina di Pietrasanta
43. Castiglione della Pescaia
44. Follonica
45. Porto Santo Stefano
46. St. Paul's Bay
47. Marsaskala
48. Marsaxlokk
49. St. Julian's
50. Qawra
51. Xemxija
52. Birżebbuġa
53. Gżira

### K0105_03 – Cita una spiaggia, baia o caletta famosa con nome proprio in Italia o Malta.
Granice: Spiagge, baie o calette con nome proprio in Italia o Malta; non intere città o località; non isole intere.
Osnovni popis: Blue Lagoon; Spiaggia dei Conigli; La Pelosa; Scala dei Turchi; Baia delle Zagare; Cala Goloritzé; Cala Luna; Mondello; Paradise Bay; Golden Bay; Ramla Bay; Cala Mariolu
Novi:
1. Cala Brandinchi
2. Spiaggia Rosa
3. Baia del Silenzio
4. Cala Violina
5. Cala Domestica
6. Tuerredda
7. Costa Rei
8. Porto Giunco
9. Cala Rossa
10. Isola Bella
11. Baia dei Turchi
12. Torre dell'Orso
13. Baia Verde
14. Punta Prosciutto
15. Baia di Ieranto
16. Lama Monachile
17. Grotticelle
18. Cala Pulcino
19. Għadira Bay
20. Armier Bay
21. Pretty Bay
22. St. Peter's Pool
23. Fomm ir-Riħ
24. Għar Lapsi
25. Xlendi Bay
26. Dwejra Bay
27. San Blas Bay
28. Hondoq ir-Rummien
29. Santa Maria Bay
30. Baia Sardinia
31. Cala di Volpe
32. Spiaggia del Principe
33. La Cinta
34. Is Arutas
35. Cala Sinzias
36. Baia di Paraggi
37. San Fruttuoso
38. Cala Gonone
39. Cala Biriola
40. Baia delle Sirene

### K0106_01 – Cita una città della regione nota per la sua industria pesante o per l'attività mineraria.
Granice: Conta solo città con siderurgia, chimica pesante, cantieri, meccanica pesante o storica attività estrattiva; non contano poli solo commerciali, turistici o di servizi.
Osnovni popis: Taranto; Terni; Genova; Piombino; Carrara; Sesto San Giovanni; Gela; Augusta; Priolo Gargallo; Ravenna; Iglesias; Carbonia; Winterthur; Dalmine; Baden
Novi:
1. Brescia
2. Lecco
3. Savona
4. La Spezia
5. Monfalcone
6. Porto Marghera
7. Porto Torres
8. Portoscuso
9. Brindisi
10. Pomigliano d'Arco
11. Castellammare di Stabia
12. Sestri Ponente
13. Cornigliano
14. Bagnoli
15. Bolzano
16. Gerlafingen
17. Visp
18. Monthey
19. Pratteln
20. Chippis
21. Massa Marittima
22. Gavorrano
23. Abbadia San Salvatore
24. Caltanissetta
25. Bodio
26. Schaffhausen
27. Emmenbrücke
28. Torino
29. Sarroch
30. Cogne
31. Lovere
32. Ancona
33. Riva Trigoso
34. Gonnesa
35. Montevecchio
36. Olten

### K0202_02 – Cita un passo di montagna con nome proprio in Svizzera o Italia
Granice: Un valico o passo stradale con nome proprio. Le montagne, i villaggi e le città non contano.
Osnovni popis: Passo del San Gottardo; Passo del Brennero; Passo dello Stelvio; Passo del Sempione; Passo della Furka; Passo della Grimsel; Passo del Bernina; Passo del Gran San Bernardo; Passo del Pordoi; Passo dello Spluga; Passo del San Bernardino; Passo del Giulia; Passo dell'Albula; Passo della Maloja; Passo del Lucomagno; Passo del Tonale; Passo di Gavia; Passo del Mortirolo; Passo Sella; Passo di Giau; Passo di Falzarego; Passo della Cisa; Passo del Turchino; Passo della Futa; Passo dei Giovi; Passo di Resia
Novi:
1. Passo del Flüela
2. Passo dell'Ofen
3. Passo del Susten
4. Passo del Klausen
5. Passo dell'Oberalp
6. Passo del Nufenen
7. Passo del Piccolo San Bernardo
8. Passo del Moncenisio
9. Colle del Monginevro
10. Colle di Tenda
11. Passo di Costalunga
12. Passo Rolle
13. Passo Valles
14. Passo Campolongo
15. Passo Gardena
16. Passo Fedaia
17. Passo San Pellegrino
18. Passo Manghen
19. Passo della Mendola
20. Passo del Rombo
21. Passo Pennes
22. Passo del Predil
23. Passo del Muraglione
24. Passo dell'Abetone
25. Passo del Cerreto
26. Passo del Bracco
27. Passo del Brallo
28. Passo del Penice
29. Passo della Presolana
30. Passo di Croce Domini
31. Passo del Vivione
32. Passo San Marco
33. Passo del Foscagno
34. Passo dell'Aprica
35. Passo di Sant'Antonio
36. Passo della Raticosa
37. Passo della Consuma
38. Colle dell'Agnello
39. Colle della Maddalena
40. Colle del Nivolet
41. Passo del San Giacomo
42. Passo del Gries
43. Passo del Pragel
44. Passo di Pramollo
45. Passo di Monte Croce Carnico
46. Passo di Monte Croce Comelico
47. Passo Cereda
48. Passo Duran
49. Passo Staulanza
50. Passo Mauria
51. Passo Cibiana
52. Passo Lavazè
53. Passo Oclini
54. Passo delle Palade
55. Passo delle Erbe
56. Passo di Campo Carlo Magno
57. Passo dei Mandrioli
58. Passo del Tremalzo
59. Passo del Lupo
60. Passo del Giovo

### K0203_01 – Cita una capitale di uno Stato sovrano al di fuori dell'Europa.
Granice: Conta la capitale di uno Stato sovrano la cui sede si trova fuori dall'Europa (es. Washington, Pechino). Non contano Mosca, Ankara e Nicosia né città che non sono capitali (es. New York, Istanbul).
Osnovni popis: Washington; Ottawa; Città del Messico; Brasilia; Buenos Aires; Santiago del Cile; Lima; Bogotà; Caracas; Quito; La Paz; Sucre; Montevideo; Asunción; Il Cairo; Rabat; Algeri; Tunisi; Tripoli; Abuja; Nairobi; Addis Abeba; Pretoria; Città del Capo; Kinshasa; Dakar; Accra; Dodoma; Kampala; Khartum; Luanda; Maputo; Harare; Lusaka; Antananarivo; Tokyo; Pechino; Nuova Delhi; Islamabad; Dacca; Kabul; Teheran; Baghdad; Riad; Damasco; Beirut; Amman; Doha; Abu Dhabi; Kuwait; Manama; Mascate; Sanaa; Bangkok; Hanoi; Manila; Giacarta; Kuala Lumpur; Singapore; Seul; Pyongyang; Ulan Bator; Astana; Tashkent; Bishkek; Dushanbe; Ashgabat; Kathmandu; Thimphu; Colombo; Malé; Naypyidaw; Phnom Penh; Vientiane; Canberra; Wellington; Port Moresby; Funafuti; Suva; Nuku'alofa; Honiara; Port Vila; Apia
Novi:
1. L'Avana
2. Kingston
3. Santo Domingo
4. Port-au-Prince
5. Panama
6. San José
7. Managua
8. Tegucigalpa
9. San Salvador
10. Città del Guatemala
11. Belmopan
12. Georgetown
13. Paramaribo
14. Nassau
15. Bridgetown
16. Castries
17. Kingstown
18. Roseau
19. Saint John's
20. Basseterre
21. Saint George's
22. Port of Spain
23. Bamako
24. Niamey
25. N'Djamena
26. Ouagadougou
27. Yamoussoukro
28. Monrovia
29. Freetown
30. Conakry
31. Bissau
32. Banjul
33. Nouakchott
34. Praia
35. Lomé
36. Porto-Novo
37. Libreville
38. Malabo
39. Yaoundé
40. Bangui
41. Brazzaville
42. Kigali
43. Gitega
44. Gibuti
45. Asmara
46. Mogadiscio
47. Giuba
48. Windhoek
49. Gaborone
50. Maseru
51. Mbabane
52. Lilongwe
53. Port Louis
54. Victoria
55. Moroni
56. São Tomé
57. Dili
58. Bandar Seri Begawan
59. Tarawa
60. Majuro
61. Palikir
62. Yaren

### K0301_01 – Cita cose o situazioni che un automobilista incontra durante un lungo viaggio in autostrada.
Granice: Oggetti, luoghi o situazioni lungo la strada; niente paesi, città o marche.
Osnovni popis: Casello; Autogrill; Area di servizio; Area di sosta; Galleria; Svincolo; Corsia di emergenza; Corsia di sorpasso; Autovelox; Tutor; Ingorgo; Cantiere; Guardrail; Viadotto; Cavalcavia; Vignetta; Pedaggio; Colonnina SOS; Rotatoria; Pannello a messaggio variabile; Cinghiale; Autostoppista
Novi:
1. Telepass
2. Distributore di benzina
3. Area di rifornimento
4. Rallentamento
5. Incidente
6. Tamponamento
7. Camion
8. Tir
9. Segnaletica
10. Cartello stradale
11. Limite di velocità
12. Spartitraffico
13. Polizia stradale
14. Pattuglia
15. Coni stradali
16. Entrata
17. Barriera antirumore
18. Nebbia
19. Pioggia
20. Bagni
21. Toilette
22. Caffè
23. Panino
24. Navigatore
25. Radio
26. Traffico
27. Colonnina di ricarica
28. Parcheggio
29. Carro attrezzi
30. Soccorso stradale
31. Colpo di sonno
32. Stanchezza
33. Pausa
34. Cabina del casello
35. Telecamere
36. Salita
37. Curva
38. Autovelox mobile
39. Banchina
40. Nuvola di insetti sul parabrezza

### K0301_02 – Cita gallerie stradali note nella regione, percorse in automobile.
Granice: Solo gallerie stradali (non ferroviarie) con nome proprio; niente ponti né viadotti.
Osnovni popis: Galleria del San Gottardo; Galleria del San Bernardino; Galleria del Gran San Bernardo; Galleria del Sempione; Traforo del Gran Sasso
Novi:
1. Traforo del Monte Bianco
2. Traforo del Frejus
3. Galleria del Tenda
4. Galleria del Monte Ceneri
5. Galleria del Gubrist
6. Galleria del Seelisberg
7. Galleria del Belchen
8. Galleria Munt la Schera
9. Galleria del Monte Olimpino
10. Galleria dell'Axen
11. Galleria del Melogno

### K0302_01 – Cita un mestiere o una funzione del personale che lavora sulle ferrovie in Svizzera o in Italia, in stazione o a bordo treno.
Granice: Conta solo il ruolo professionale (es. macchinista, capotreno); non contano aziende, uffici direzionali, nomi di persone o generiche professioni non legate alla ferrovia.
Osnovni popis: Macchinista; Capotreno; Controllore; Capostazione; Ferroviere; Manovratore; Assistente di bordo; Bigliettaio; Deviatore; Casellante; Fuochista
Novi:
1. Dirigente movimento
2. Dirigente centrale operativo
3. Addetto alla manovra
4. Verificatore
5. Manutentore
6. Guardalinee
7. Cantoniere
8. Guardabarriere
9. Agente di condotta
10. Conducente di locomotiva
11. Frenatore
12. Addetto alle informazioni
13. Capo squadra manutenzione
14. Responsabile di stazione
15. Zugführer
16. Fahrdienstleiter
17. Addetto alla ristorazione di bordo
18. Capo servizio
19. Operatore di stazione
20. Capo deposito
21. Tecnico di manutenzione dei rotabili
22. Segnalatore

### K0302_02 – Cita una linea ferroviaria panoramica o di montagna con un nome proprio, molto amata dai turisti, in Svizzera o in Italia (anche a cremagliera o storica).
Granice: Conta solo linee ferroviarie con nome proprio, aperte al pubblico; non contano singole stazioni, funivie, cabinovie né treni turistici su strada.
Osnovni popis: Bernina Express; Glacier Express; Gornergratbahn; Jungfraubahn; Rigi Bahn; Wengernalpbahn; Centovallina; Trenino Genova–Casella; Pilatusbahn; Monte Generoso Bahn
Novi:
1. Treno Rosso del Bernina
2. Ferrovia retica dell'Albula
3. Treno del Foliage
4. Trenino Verde della Sardegna
5. Ferrovia Circumetnea
6. Ferrovia del Renon
7. Transiberiana d'Italia
8. Ferrovia delle Meraviglie
9. Ferrovia della Val Venosta
10. Gotthard Panorama Express
11. Wilhelm Tell Express
12. GoldenPass
13. Brienz Rothorn Bahn
14. Schynige Platte Bahn
15. Furka Dampfbahn
16. Voralpen-Express
17. Mont-Blanc Express
18. Chocolate Train
19. Tranvia Sassi-Superga
20. Matterhorn Gotthard Bahn
21. Ferrovia Trento-Malè
22. Ferrovia Cuneo-Ventimiglia
23. Ferrovia Sulmona-Carpinone
24. Ferrovia Porrettana
25. Ferrovia Montreux-Oberland Bernese

### K0303_01 – Cita un marchio di automobili.
Granice: Marchi di auto per passeggeri venduti o costruiti in Europa; non moto, camion, né singoli modelli.
Osnovni popis: Fiat; Volkswagen; Mercedes-Benz; BMW; Audi; Ferrari; Alfa Romeo; Renault; Peugeot; Citroën; Toyota; Ford; Opel; Tesla; Lancia; Lamborghini; Maserati; Porsche; Škoda; SEAT; Dacia; Hyundai; Kia; Volvo; Jaguar; Honda; Nissan; Mazda; Suzuki; Mini; Smart; Abarth; Bugatti; Pagani; Lada
Novi:
1. Mitsubishi
2. Subaru
3. Lexus
4. Jeep
5. Land Rover
6. Chevrolet
7. Chrysler
8. Dodge
9. Cadillac
10. Rolls-Royce
11. Bentley
12. Aston Martin
13. McLaren
14. Lotus
15. Infiniti
16. Alpine
17. DS
18. Cupra
19. Polestar
20. MG
21. BYD
22. Saab
23. Innocenti
24. Autobianchi
25. De Tomaso
26. Alpina
27. Genesis
28. SsangYong
29. Daewoo
30. Maybach
31. Morgan
32. Koenigsegg
33. Lynk & Co
34. Ineos
35. DR Automobiles
36. Simca
37. Talbot
38. Rover
39. Austin
40. Triumph
41. Trabant
42. Wartburg
43. Zastava
44. Yugo
45. Ligier
46. Aixam
47. Microcar
48. Mahindra
49. Tata
50. Hummer
51. Pontiac

### K0303_02 – Cita un tipo di veicolo che circola su strada.
Granice: Veicoli stradali; non treni, tram, navi o aerei.
Osnovni popis: Automobile; Motocicletta; Bicicletta; Autobus; Camion; Furgone; Motorino; Camper; Trattore; Ambulanza; Ape; Risciò; Quad; Monopattino; Tuk-tuk
Novi:
1. Taxi
2. Tir
3. Autoarticolato
4. Furgoncino
5. Minibus
6. Pullman
7. Filobus
8. Pompieri
9. Autoambulanza
10. Auto della polizia
11. Pick-up
12. SUV
13. Berlina
14. Station wagon
15. Cabriolet
16. Monovolume
17. Utilitaria
18. Limousine
19. Ciclomotore
20. Quadriciclo
21. Minicar
22. Carro attrezzi
23. Betoniera
24. Autocisterna
25. Spazzaneve
26. Spazzatrice
27. Camion della spazzatura
28. Autogru
29. Bici elettrica
30. Carrozza
31. Calesse
32. Carretto
33. Carro agricolo
34. Segway
35. Handbike
36. Sidecar
37. Fuoristrada
38. Jeep
39. Veicolo elettrico

### K0304_01 – Cita una compagnia aerea che vola verso la regione o al suo interno, anche low-cost.
Granice: Compagnie con voli regolari o charter da/per un aeroporto della regione o tra due sue località; non contano aerei o compagnie che solo sorvolano la regione.
Osnovni popis: Ryanair; easyJet; ITA Airways; Lufthansa; Swiss; Air France; KLM; British Airways; Wizz Air; Vueling; Air Malta; Emirates; Turkish Airlines; Qatar Airways; Volotea; Austrian Airlines; Iberia; Air Dolomiti; Edelweiss Air; Aegean Airlines; Neos; Blue Panorama
Novi:
1. Eurowings
2. Condor
3. TUI fly
4. Jet2
5. Norwegian
6. SAS
7. Finnair
8. TAP Air Portugal
9. LOT Polish Airlines
10. Aer Lingus
11. Brussels Airlines
12. Luxair
13. Etihad
14. Ethiopian Airlines
15. EgyptAir
16. Royal Air Maroc
17. Tunisair
18. Air Algérie
19. Delta Air Lines
20. American Airlines
21. United Airlines
22. Air Canada
23. Singapore Airlines
24. Saudia
25. Pegasus
26. SunExpress
27. Transavia
28. Corendon
29. Smartwings
30. Helvetic Airways
31. Aeroitalia
32. Air Europa
33. Croatia Airlines
34. Air Serbia
35. El Al
36. Albastar
37. Sky Alps
38. Meridiana
39. Air One
40. Air Transat
41. Eurowings Discover
42. Discover Airlines
43. Flybe

### K0304_02 – Cita un tipo di aereo di linea o un costruttore di aerei che vola sopra la regione.
Granice: Modelli di aerei di linea o charter e famosi aerei passeggeri, oppure i costruttori; non contano nomi di compagnie.
Osnovni popis: Airbus; Boeing; Airbus A320; Boeing 737; Airbus A321; Airbus A319; Airbus A330; Airbus A350; Airbus A380; Boeing 777; Boeing 787 Dreamliner; Boeing 767; Boeing 757; Boeing 747; ATR 72; Embraer; Bombardier; De Havilland Canada Dash 8
Novi:
1. Airbus A220
2. Airbus A318
3. Airbus A340
4. Airbus A310
5. Airbus A300
6. Boeing 737 MAX
7. Boeing 717
8. Boeing 727
9. Boeing 707
10. McDonnell Douglas MD-80
11. McDonnell Douglas MD-11
12. McDonnell Douglas DC-9
13. McDonnell Douglas DC-10
14. Douglas DC-3
15. Concorde
16. Fokker 100
17. Fokker 70
18. Avro RJ
19. BAe 146
20. Canadair CRJ
21. Embraer E-Jet
22. Embraer 190
23. Saab 340
24. Airbus A330neo
25. Airbus A321neo
26. Airbus A320neo
27. Boeing 737-800
28. Boeing 777X
29. Tupolev
30. Ilyushin
31. Sukhoi Superjet
32. Comac C919
33. Lockheed L-1011 TriStar
34. Dornier 328
35. Fokker
36. McDonnell Douglas
37. Lockheed
38. De Havilland
39. Aerospatiale
40. Sukhoi
41. Canadair

### K0305_01 – Cita un oggetto che i passeggeri portano con sé su un autobus o un tram.
Granice: Solo oggetti che il passeggero porta con sé (in mano, in spalla o su un carrello); non animali, non biglietti, non veicoli interi.
Osnovni popis: zaino; ombrello; valigia; borsa; smartphone; portafoglio; passeggino; sacchetto della spesa; bottiglia d'acqua; giornale; libro; borsone; carrello della spesa; mazzo di chiavi; sacchetto di cibo; mazzo di fiori; custodia per strumento musicale; chitarra; pianta in vaso; contrabbasso
Novi:
1. cuffie
2. auricolari
3. valigetta
4. sacca
5. bastone da passeggio
6. pacco
7. scatola
8. cartella
9. borsa della spesa
10. ventaglio
11. mascherina
12. fazzoletti
13. bicchiere di caffè
14. panino
15. merenda
16. tablet
17. computer portatile
18. power bank
19. occhiali da sole
20. cappello
21. rivista
22. cartellina
23. marsupio
24. sacchetto del pane
25. busta
26. sacco
27. sci
28. skateboard
29. tavola da surf
30. racchetta da tennis
31. pallone
32. violino
33. stampelle
34. borsa termica
35. sacchetto di plastica
36. pacchetto di fazzoletti
37. bottiglietta
38. valigia a rotelle
39. borsa da palestra
40. cestino

### K0401_02 – Cita un bacino artificiale creato da una diga.
Granice: Solo laghi artificiali creati da una diga; i laghi naturali non contano.
Osnovni popis: Lago di Resia; Lago di Campotosto; Lago di Vogorno; Lago di Luzzone; Lago di Cancano; Lac de Moiry; Lac de Dix; Lago di Ridracoli; Lac de Emosson; Lago di Santa Giustina; Lago di Lei; Lac de Mauvoisin; Lago del Salto
Novi:
1. Lago di Vagli
2. Lago di Beauregard
3. Lago di Place-Moulin
4. Lago di Ceresole Reale
5. Lago di Barrea
6. Lago di Bilancino
7. Lago di Suviana
8. Lago di Corbara
9. Lago di Occhito
10. Lago Omodeo
11. Lago del Turano
12. Lago Arvo
13. Lago Cecita
14. Lago di Livigno
15. Lago di Vernago
16. Lago di Corlo
17. Lago del Vajont
18. Lago di Barcis
19. Lac de Salanfe
20. Lac de Tseuzier
21. Lac de la Gruyère
22. Sihlsee
23. Wägitalersee
24. Grimselsee
25. Göscheneralpsee
26. Lai da Marmorera
27. Lago di Sambuco
28. Lago d'Albigna
29. Zervreilasee
30. Lac de Hongrin
31. Lago di Pietra del Pertusillo
32. Lago Ampollino
33. Lago di Cignana
34. Lago del Brasimone
35. Lago del Mis
36. Lago di Mignano
37. Lago di Cingoli
38. Lago di San Giacomo
39. Lago Alto del Flumendosa
40. Lago del Coghinas
41. Lago di Cedrino
42. Lago del Moncenisio
43. Lago Bianco
44. Räterichsbodensee
45. Oberaarsee

### K0402_02 – Cita una gola, un canyon o una grotta naturale visitata dai turisti.
Granice: Gole, canyon e grotte naturali con un nome proprio; gallerie, tunnel, miniere e cave non valgono.
Osnovni popis: Via Mala; Verzasca-Schlucht; Aareschlucht; Grotte di Castellana; Grotta Blu; Grotta Gigante; Grotta Azzurra; Ruinaulta; Gole dell'Alcantara; Grotta di Nettuno; Gola della Rossa e di Frasassi; Hölloch; Ghar Dalam; Grotte di Toirano; Gola del Furlo; Gola del Raganello; Taminaschlucht; Grotte di Pertosa; Vallorbe-Höhlen; Gole del Sagittario
Novi:
1. Orrido di Bellano
2. Orrido di Sant'Anna
3. Orrido di Botri
4. Orrido di Nesso
5. Grotte di Frasassi
6. Grotta del Vento
7. Grotte di Stiffe
8. Grotte di Oliero
9. Grotta Zinzulusa
10. Grotta del Bue Marino
11. Grotta di Ispinigoli
12. Grotte di Is Zuddas
13. Grotte di Borgio Verezzi
14. Grotte di Pastena
15. Grotte di Collepardo
16. Grotte di Castelcivita
17. Grotta del Cavallone
18. Grotte di Bossea
19. Gole della Breggia
20. Grotte di Saint-Léonard
21. Grotte di Beatus
22. Grotte di Réclère
23. Gorges du Trient
24. Gornerschlucht
25. Rosenlauischlucht
26. Gorges de l'Areuse
27. Dalaschlucht
28. Gole dell'Infernaccio
29. Grotta di Monte Cucco
30. Grotta di Su Mannau
31. Grotta Verde

### K0403_02 – Cita una penisola, un capo o un promontorio della regione.
Granice: Solo penisole, capi e promontori con nome proprio; isole non contano.
Osnovni popis: Penisola Salentina; Gargano; Penisola Sorrentina; Promontorio del Circeo; Monte Argentario; Monte Conero; Punta Ala; Punta Campanella; Capo Palinuro; Capo Colonna; Santa Maria di Leuca; Capo d'Otranto; Capo Passero; Capo Spartivento; Capo Carbonara; Capo Caccia; Capo Testa; Penisola del Sinis; Capo Sant'Elia; Capo Peloro; Capo Milazzo; Capo Vaticano; Capo Mele; Delimara
Novi:
1. Capo Miseno
2. Punta Licosa
3. Capo Rizzuto
4. Capo Zafferano
5. Capo Gallo
6. Capo San Vito
7. Capo d'Orlando
8. Capo Boeo
9. Capo Lilibeo
10. Capo Trionto
11. Capo dell'Armi
12. Capo Spulico
13. Promontorio di Portofino
14. Capo Mortola
15. Capo Noli
16. Capo Berta
17. Punta Chiappa
18. Punta Mesco
19. Capo Falcone
20. Capo Figari
21. Capo Sandalo
22. Capo San Marco
23. Capo Frasca
24. Capo Teulada
25. Capo Ferrato
26. Capo Comino
27. Capo Pecora
28. Capo Mannu
29. Capo Bellavista
30. Capo Sant'Andrea
31. Capo Calavà
32. Capo Murro di Porco
33. Penisola di Sirmione
34. Penisola della Maddalena
35. Penisola Magnisi
36. Ras il-Pellegrin
37. Ras ir-Raħeb
38. Ras Ħanżir
39. Capo Linaro
40. Punta Penna
41. Capo Rama

### K0404_01 – Cita una valle o vallata con nome proprio della regione.
Granice: Valli e vallate con nome proprio, anche fluviali, in Italia, Svizzera, San Marino o Vaticano. Intere regioni, catene montuose e singoli fiumi senza valle non contano.
Osnovni popis: Valtellina; Engadina; Valcamonica; Val d'Orcia; Valdarno; Valdichiana; Val di Susa; Val Venosta; Val Pusteria; Val Gardena; Valle del Serchio; Valtrompia; Val Brembana; Valseriana; Valsesia; Val d'Ossola; Val di Non; Val di Sole; Valnerina; Val Poschiavo; Val Bregaglia; Val Maggia; Val Verzasca; Valle Leventina; Valle Intelvi; Val Müstair; Val Bedretto
Novi:
1. Val Badia
2. Val di Fassa
3. Val di Fiemme
4. Val Passiria
5. Val Sarentino
6. Val Martello
7. Val Senales
8. Val Aurina
9. Valle Isarco
10. Val di Funes
11. Val Ridanna
12. Val di Cembra
13. Val di Ledro
14. Val Rendena
15. Val di Genova
16. Val di Zoldo
17. Val d'Ayas
18. Valtournenche
19. Valpelline
20. Val di Rhêmes
21. Val Savarenche
22. Valgrisenche
23. Val Ferret
24. Val Veny
25. Valchiavenna
26. Val Masino
27. Val Malenco
28. Val di Mello
29. Val Sabbia
30. Val Varaita
31. Val Maira
32. Val Pellice
33. Val Chisone
34. Val Formazza
35. Val Vigezzo
36. Val Anzasca
37. Valle Antigorio
38. Val Bormida
39. Val Trebbia
40. Val Taro
41. Val d'Arda
42. Val Nure
43. Val d'Aveto
44. Val Fontanabuona
45. Val Polcevera
46. Val Bisagno
47. Val di Vara
48. Val di Cecina
49. Val di Sieve
50. Valtiberina
51. Valdinievole
52. Vallo di Diano
53. Val d'Agri
54. Valle del Belice
55. Valle dei Mulini
56. Val Canale
57. Valcellina
58. Val Resia
59. Valsugana
60. Vallagarina
61. Valpolicella
62. Valpantena
63. Val Mesolcina
64. Val Calanca
65. Val Blenio
66. Val Bavona
67. Val Onsernone
68. Val Lumnezia
69. Val d'Anniviers
70. Val d'Hérens
71. Val de Bagnes
72. Lötschental
73. Saastal
74. Mattertal
75. Goms
76. Simmental
77. Kandertal
78. Lauterbrunnental
79. Haslital
80. Valle Peligna
81. Val Roveto
82. Val di Comino
83. Val Cavallina
84. Val Taleggio
85. Val Imagna
86. Valle di Cadore
87. Valle Stura
88. Valle d'Itria
89. Valle del Sagittario
90. Valle Caudina
91. Valle del Liri

### K0404_02 – Cita una grande foresta o un bosco esteso con nome proprio della regione.
Granice: Foreste, boschi e pinete con nome proprio in Italia, Svizzera, Malta, San Marino o Vaticano. Singoli alberi, parchi e giardini cittadini non contano.
Osnovni popis: Foresta Casentinesi; Sila; Vallombrosa; Foresta Umbra; Bosco della Mesola; Bosco Fontana; Pineta di Classe; Cansiglio; Pineta di Tombolo; Foresta di Tarvisio; Sihlwald; Bois de Finges; Buskett Gardens; Selva di Fasano; Foresta di Monte Arcosu
Novi:
1. Foresta di Paneveggio
2. Foresta di Camaldoli
3. Foresta della Lama
4. Real Bosco di Ficuzza
5. Bosco del Sasseto
6. Selva del Lamone
7. Pineta di San Vitale
8. Pineta di San Rossore
9. Pineta di Castel Fusano
10. Pineta di Cervia
11. Giganti della Sila
12. Bosco del Montello
13. Bremgartenwald
14. Forêt du Jorat
15. Bois de Chênes
16. Foresta di Campigna
17. Bosco di Sant'Antonio
18. Foresta di Gariglione
19. Selva Pisana
20. Bosco del Cammarata
21. Foresta dei Nebrodi
22. Foresta di Malabotta
23. Pineta di Alberese
24. Bosco della Panfilia
25. Foresta del Cusna
26. Foresta di Monte Peglia
27. Foresta del Teso
28. Bosco della Fagiana
29. Bosco di Carpaneto
30. Selva di Meana

### K0405_01 – Cita un animale selvatico minacciato o protetto nella regione.
Granice: Animali selvatici noti come minacciati o protetti; niente animali domestici né da allevamento.
Osnovni popis: Lupo; Orso bruno marsicano; Stambecco; Lince euroasiatica; Gipeto; Lontra; Tartaruga Caretta; Falco pellegrino; Aquila reale; Grifone; Camoscio appenninico; Gatto selvatico; Gufo reale; Cicogna bianca; Foca monaca; Vipera dell'Orsini; Lepre appenninica; Aquila di Bonelli; Capovaccaio
Novi:
1. Orso bruno alpino
2. Cervo sardo
3. Muflone
4. Nibbio reale
5. Falco lanario
6. Falco della regina
7. Grillaio
8. Gallo cedrone
9. Fagiano di monte
10. Pernice bianca
11. Francolino di monte
12. Civetta capogrosso
13. Pollo sultano
14. Fenicottero
15. Tartaruga liuto
16. Tartaruga verde
17. Capodoglio
18. Delfino comune
19. Balenottera comune
20. Tursiope
21. Squalo bianco
22. Pinna nobilis
23. Corallo rosso
24. Testuggine di Hermann
25. Testuggine palustre europea
26. Tritone crestato italiano
27. Salamandrina dagli occhiali
28. Salamandra di Lanza
29. Ululone dal ventre giallo
30. Lepre variabile
31. Cervo della Mesola
32. Cicogna nera
33. Gru
34. Occhione
35. Fratino
36. Cavaliere d'Italia
37. Ibis eremita
38. Berta maggiore
39. Uccello delle tempeste
40. Aquila anatraia
41. Lucertola maltese
42. Marmotta
43. Camoscio alpino
44. Capra di Montecristo
45. Sciacallo dorato
46. Cernia bruna

### K0405_02 – Cita un parco naturale o una riserva naturale della regione che non sia un parco nazionale.
Granice: Aree naturali protette con nome proprio (parchi naturali o regionali, riserve, riserve della biosfera) che non sono parchi nazionali.
Osnovni popis: Parco Ela; Parco del Ticino; Parco del Conero; Parco Adamello Brenta; Parco delle Alpi Apuane; Parco dei Colli Euganei; Riserva della biosfera Appennino Tosco-Emiliano; Riserva della biosfera Valle del Ticino; Majjistral Nature and History Park; Buskett Gardens; Parc Adula; Parc Jura vaudois; Parc Chasseral; Parco del Monte Cucco; Parco Naturale Paneveggio Pale di San Martino
Novi:
1. Parco delle Madonie
2. Parco dell'Etna
3. Parco dei Nebrodi
4. Parco del Delta del Po
5. Parco della Maremma
6. Parco di Migliarino San Rossore Massaciuccoli
7. Parco naturale Fanes-Senes-Braies
8. Parco naturale Sciliar-Catinaccio
9. Parco naturale Tre Cime
10. Parco naturale Puez-Odle
11. Parco naturale Vedrette di Ries-Aurina
12. Parco naturale Gruppo di Tessa
13. Parco naturale Dolomiti Friulane
14. Parco naturale Prealpi Giulie
15. Parco naturale Dolomiti d'Ampezzo
16. Riserva dello Zingaro
17. Riserva naturale di Vendicari
18. Riserva naturale Saline di Trapani e Paceco
19. Riserva naturale Cavagrande del Cassibile
20. Parco regionale di Portofino
21. Parco di Montemarcello-Magra
22. Parco del Beigua
23. Parco dell'Aveto
24. Parco naturale Orsiera Rocciavrè
25. Parco naturale Alpi Marittime
26. Parco naturale Mont Avic
27. Parco delle Orobie Bergamasche
28. Parco regionale Campo dei Fiori
29. Parco Nord Milano
30. Parco di Monza
31. Parco dell'Adda Nord
32. Parco del Mincio
33. Parco dell'Alto Garda Bresciano
34. Parco dell'Adamello
35. Parco regionale della Lessinia
36. Parco regionale dell'Appia Antica
37. Parco regionale dei Castelli Romani
38. Parco regionale dei Monti Simbruini
39. Parco regionale di Bracciano-Martignano
40. Parco regionale Gola della Rossa e di Frasassi
41. Parco regionale Vena del Gesso Romagnolo
42. Parco regionale Sasso Simone e Simoncello
43. Parco regionale Monte San Bartolo
44. Parco dei Laghi di Suviana e Brasimone
45. Parc Régional Gruyère Pays-d'Enhaut
46. Parc Naturel Pfyn-Finges
47. Parc du Doubs
48. Parc Gantrisch
49. Biosfera Entlebuch
50. Parc Val Calanca
51. Parc Biosfera Val Müstair
52. Parc Beverin
53. Parc Binntal
54. Parc Diemtigtal
55. Jurapark Aargau
56. Riserva naturale di Għadira
57. Riserva Is-Simar
58. Riserva naturale Il-Ballut
59. Parco naturale delle Capanne di Marcarolo
60. Parco naturale Alta Valle Pesio

### K0502_01 – Cita una città europea che molte persone della regione visitano per un weekend di city break.
Granice: Conta solo una città, non uno Stato o una regione. Valgono anche città italiane, svizzere, maltesi o sammarinesi, se sono una meta tipica per un weekend.
Osnovni popis: Parigi; Londra; Barcellona; Vienna; Praga; Roma; Berlino; Amsterdam; Budapest; Lisbona; Firenze; Venezia; Milano; Monaco di Baviera; Madrid; Atene; Bruxelles; Copenaghen; Dublino; Edimburgo; Salisburgo; Zurigo; Ginevra; Napoli; Cracovia; Lubiana; Porto
Novi:
1. Bruges
2. Bratislava
3. Varsavia
4. Riga
5. Tallinn
6. Vilnius
7. Stoccolma
8. Oslo
9. Helsinki
10. Reykjavik
11. Valencia
12. Siviglia
13. Malaga
14. Bilbao
15. Granada
16. Lione
17. Nizza
18. Marsiglia
19. Bordeaux
20. Strasburgo
21. Colonia
22. Amburgo
23. Francoforte
24. Dresda
25. Lipsia
26. Norimberga
27. Heidelberg
28. Innsbruck
29. Graz
30. Zagabria
31. Dubrovnik
32. Spalato
33. Belgrado
34. Sofia
35. Bucarest
36. Istanbul
37. Valletta
38. Palma di Maiorca
39. Anversa
40. Gand
41. Rotterdam
42. L'Aia
43. Utrecht
44. Glasgow
45. Manchester
46. Liverpool
47. Bath
48. Oxford
49. Cambridge
50. Lucerna
51. Berna
52. Basilea
53. Bologna
54. Torino
55. Verona
56. Lugano
57. Tirana
58. Sarajevo
59. Mostar
60. Skopje
61. Podgorica
62. Kotor
63. Colmar
64. Annecy
65. Tolosa
66. Nantes
67. Siena
68. Pisa
69. Bergamo
70. Genova
71. Palermo
72. Dusseldorf
73. Stoccarda
74. Brno
75. Gdansk
76. Breslavia
77. Poznań
78. Bergen
79. Goteborg
80. Malmö
81. Aarhus
82. Cork
83. Belfast
84. Cardiff
85. York

### K0601_01 – Cita un attrezzo a mano, senza motore, usato in giardino o nei campi per lavorare la terra o tagliare piante.
Granice: Attrezzi azionati a mano in giardino o nei campi, come zappa o forbici. Esclusi attrezzi a motore (tosaerba, motosega, motozappa) e strumenti di misura.
Osnovni popis: Zappa; Vanga; Rastrello; Badile; Forbici da potatura; Cesoie; Forca; Innaffiatoio; Carriola; Piccone; Falce; Falcetto; Roncola; Sarchiello; Paletta da giardino; Seghetto; Bidente
Novi:
1. Piantatoio
2. Cesoie da siepe
3. Tosasiepi manuale
4. Forbici da fiori
5. Svettatoio
6. Scopa a ventaglio
7. Rastrello a ventaglio
8. Accetta
9. Scure
10. Ascia
11. Falce fienaia
12. Tridente
13. Pennato
14. Zappino
15. Cazzuola
16. Cesoia a due mani
17. Troncarami
18. Piantabulbi
19. Rastrello per foglie
20. Coltello da innesto
21. Potatoio
22. Mazza
23. Mazzuolo
24. Vanga a punta
25. Vanga a lama quadra
26. Sega ad arco

### K0602_01 – Cita una macchina agricola usata in un'azienda agricola.
Granice: Veicoli e macchine usati in un'azienda agricola; nessun attrezzo a mano.
Osnovni popis: Trattore; Mietitrebbia; Trebbiatrice; Aratro; Seminatrice; Falciatrice; Rimorchio agricolo; Rotoballe; Irroratrice; Motocoltivatore; Erpice; Spandiconcime; Mungitrice; Trinciatrice; Carrello elevatore
Novi:
1. Trinciacaricatrice
2. Imballatrice
3. Rotopressa
4. Pressa
5. Voltafieno
6. Ranghinatore
7. Spandiliquame
8. Botte per liquami
9. Carro miscelatore
10. Raccoglitrice
11. Vendemmiatrice
12. Mietilegatrice
13. Vangatrice
14. Fresa
15. Ripuntatore
16. Estirpatore
17. Rullo
18. Piantatrice di patate
19. Trapiantatrice
20. Barra irroratrice
21. Sgranatrice
22. Robot di mungitura
23. Sollevatore telescopico
24. Pala caricatrice
25. Trincia
26. Zappatrice
27. Scuotitore
28. Cippatrice
29. Raccoglisassi
30. Scavapatate
31. Raccoglitrice di patate
32. Carro botte
33. Carro trincia-miscelatore
34. Spandisale
35. Seminatrice di precisione
36. Livellatrice laser
37. Aratro a versoio
38. Falcia-condizionatrice
39. Decespugliatore
40. Cimatrice

### K0603_01 – Cita un materiale che copre il tetto o la facciata esterna di un edificio.
Granice: Conta il materiale che forma il rivestimento esterno di tetto o muro; non contano le strutture portanti, gli infissi e i materiali da interno.
Osnovni popis: Tegola; Coppo; Ardesia; Intonaco; Lamiera; Travertino; Fibrocemento; Tegola in cemento; Mattone a vista; Rame; Canna palustre
Novi:
1. Embrice
2. Tegola marsigliese
3. Tegola portoghese
4. Tegola bituminosa
5. Scandole di legno
6. Paglia
7. Piode
8. Zinco
9. Titanio-zinco
10. Alluminio
11. Pannello sandwich
12. Legno
13. Cotto
14. Pietra naturale
15. Marmo
16. Clinker
17. Gres
18. Vetro
19. Tetto verde
20. Lastre di pietra
21. Tufo
22. Piastrelle
23. Pietra
24. Calce
25. Sasso
26. Pannelli solari
27. Rivestimento in legno
28. Perlinato
29. Cemento
30. Laterizio
31. Pannelli fotovoltaici
32. Lastre di rame

### K0603_02 – Cita un materiale che isola dal freddo, dal caldo, dai rumori o dall'acqua negli edifici.
Granice: Conta il materiale usato per isolare o impermeabilizzare un edificio; non contano le vernici, gli intonaci e gli impianti di riscaldamento.
Osnovni popis: Polistirolo; Lana di roccia; Lana di vetro; Guaina bituminosa; Poliuretano espanso; Sughero; Argilla espansa; Lana di pecora; Canapa
Novi:
1. Fibra di legno
2. Cellulosa
3. Lana di cellulosa
4. Polistirene estruso
5. Polistirene espanso sinterizzato
6. Vetro cellulare
7. Perlite
8. Vermiculite
9. Lino
10. Fibra di cocco
11. Calcecanapa
12. Aerogel
13. Pannelli sottovuoto
14. PIR
15. Guaina liquida
16. Membrana impermeabilizzante
17. Guaina in PVC
18. Telo traspirante
19. Barriera al vapore
20. Cartone bituminoso
21. Paglia
22. Balle di paglia
23. Fibra di poliestere
24. Guaina ardesiata
25. Neoprene
26. Pannello isolante
27. Cappotto termico
28. Feltro
29. Gomma
30. Terra cruda
31. XPS

### K0604_01 – Cita un ferramento di porte o finestre (cerniera, serratura, maniglia e simili).
Granice: Solo pezzi di ferramenta di porte e finestre; non porte o finestre intere, non vetri e non mobili.
Osnovni popis: Cerniera; Serratura; Maniglia; Pomolo; Catenaccio; Spioncino; Scrocco; Cilindro; Fermaporta; Paletto; Guarnizione; Maniglione antipanico; Cremonese; Nottolino; Compasso
Novi:
1. Martellina
2. Quadro
3. Placca
4. Rosetta
5. Perno
6. Catenella di sicurezza
7. Battiporta
8. Chiave
9. Gancio
10. Chiudiporta
11. Bocchetta
12. Zanca
13. Ferma imposta
14. Gancetto
15. Cardine di persiana
16. Serratura a cilindro
17. Pomo
18. Cerniera a scomparsa
19. Serratura elettrica
20. Serratura di sicurezza
21. Cilindro europeo
22. Chiusura a scatto
23. Carrucola
24. Serratura multipunto
25. Sensore
26. Regolatore di apertura
27. Battente
28. Ferma battente
29. Lucchetto
30. Chiavistello a scorrere

### K0605_01 – Cita una parte strutturale o un elemento costruttivo di un edificio.
Granice: Elementi portanti o costruttivi di una casa o di un palazzo, come tetto, muro, trave o solaio. Non arredi, non impianti (tubi, cavi) e non tipi di finestre o porte.
Osnovni popis: tetto; muro; fondamenta; pilastro; colonna; trave; solaio; arco; volta; capriata; cupola; facciata; scala; architrave; cordolo; balcone
Novi:
1. Soffitto
2. Pavimento
3. Parete
4. Tramezzo
5. Putrella
6. Soletta
7. Platea
8. Plinto
9. Falda
10. Colmo
11. Gronda
12. Comignolo
13. Grondaia
14. Vano scale
15. Rampa
16. Gradino
17. Pianerottolo
18. Terrazzo
19. Davanzale
20. Soglia
21. Controsoffitto
22. Puntone
23. Mensola
24. Contrafforte
25. Sperone
26. Muro portante
27. Muro di tamponamento
28. Cappotto
29. Intelaiatura
30. Telaio
31. Pavimentazione
32. Struttura portante
33. Orditura
34. Arcata
35. Nicchia
36. Scalinata
37. Camino
38. Canna fumaria
39. Tetto a falde
40. Volta a botte
41. Volta a crociera
42. Abside
43. Sottotetto

### K0606_01 – Cita un tessile che si usa per arredare e decorare una stanza.
Granice: Tessili per decorare e arredare la casa (tende, tappeti, cuscini, copritavoli ecc.); non abiti, non biancheria da letto o da bagno.
Osnovni popis: tenda; tendina; tendaggio; tappeto; passatoia; cuscino; plaid; copridivano; arazzo; drappo; tovaglia; runner; portiera; copritavolo
Novi:
1. Mantovana
2. Tenda a pacchetto
3. Tovaglietta americana
4. Centrino
5. Copripoltrona
6. Coprisedia
7. Tappezzeria
8. Velo
9. Voile
10. Tulle
11. Zerbino
12. Stuoia
13. Kilim
14. Baldacchino
15. Cortina
16. Panneggio
17. Tenda a rullo
18. Tenda in lino
19. Tenda in velluto
20. Sottopiatto
21. Centrotavola
22. Coperta di lana
23. Tovagliolo
24. Fodera
25. Telo
26. Pannello giapponese
27. Tenda da interno
28. Tessuto d'arredamento
29. Stoffa
30. Passamaneria
31. Federa
32. Cuscino decorativo
33. Frange
34. Nappe
35. Tappeto persiano
36. Tappeto orientale
37. Moquette
38. Copriletto
39. Paravento di stoffa

### K0606_02 – Cita un tipo di lampada o di apparecchio di illuminazione presente in una casa.
Granice: Tipi di lampade e corpi illuminanti per interni; non lampioni stradali, non lampadine come singolo componente, non candele.
Osnovni popis: lampadario; lampada da tavolo; abat-jour; applique; faretto; plafoniera; piantana; lampada a sospensione; lanterna; lampada da comodino; lampada a braccio; lampada a stelo ad arco
Novi:
1. lampada da lettura
2. lampada a incasso
3. luce notturna (lampada da notte)
4. lume (lume da notte)
5. lampada Tiffany
6. lampadario di Murano (lampadario in vetro di Murano)
7. lampada a olio (lume a petrolio)
8. lampada di sale (lampada di sale dell'Himalaya)
9. lampada alogena
10. lampada a binario (faretti su binario)
11. lampada a fungo
12. lampada lava
13. lampada a LED
14. striscia LED
15. lampada a candela

### K0701_01 – Cita un artigiano che viene a casa tua per riparare o installare qualcosa.
Granice: Solo mestieri che lavorano a domicilio presso privati (riparazione o installazione sul posto); niente negozi, fabbriche o professioni in cliniche e uffici.
Osnovni popis: idraulico; elettricista; imbianchino; falegname; muratore; fabbro; tecnico della caldaia; riparatore di elettrodomestici; installatore di condizionatori; piastrellista; vetraio; antennista; giardiniere; spazzacamino; arrotino; lattoniere; serramentista; tapparellista; parquettista; cartongessista; tappezziere; fumista
Novi:
1. tecnico del gas
2. tecnico del riscaldamento
3. intonacatore
4. carpentiere
5. tuttofare
6. montatore di cucine (montatore di mobili)
7. tecnico informatico (riparatore di computer)
8. disinfestatore (derattizzatore)
9. installatore di pannelli solari (installatore fotovoltaico)
10. installatore di allarmi (installatore di antifurti)
11. ascensorista (manutentore di ascensori)
12. stuccatore
13. decoratore
14. traslocatore
15. tecnico della fibra (installatore di internet)
16. restauratore di mobili
17. potatore
18. installatore di porte
19. installatore di zanzariere
20. posatore di moquette

### K0702_02 – Cita uno strumento o un apparecchio medico usato da medici e infermieri.
Granice: Solo strumenti e apparecchi per la diagnosi o la cura; non contano farmaci, materiali di consumo come guanti o garze, esami e reparti.
Osnovni popis: stetoscopio; termometro; siringa; ago; bisturi; defibrillatore; sfigmomanometro; ossimetro; respiratore; forbici chirurgiche; pinza emostatica; sonda; otoscopio; flebo; cannula; pompa infusionale; laringoscopio; oftalmoscopio; lampada scialitica
Novi:
1. elettrocardiografo (ECG)
2. ecografo
3. glucometro
4. spirometro
5. abbassalingua (depressore linguale)
6. endoscopio
7. tomografo (TAC)
8. apparecchio per radiografie (radiografo)
9. laccio emostatico
10. martelletto per i riflessi (martelletto neurologico)
11. aerosol (nebulizzatore)
12. speculum
13. dermatoscopio
14. elettrobisturi
15. autoclave
16. porta aghi
17. divaricatore (retrattore)
18. aspiratore chirurgico
19. monitor multiparametrico
20. pallone Ambu (rianimatore manuale)
21. incubatrice
22. audiometro
23. elettroencefalografo (EEG)
24. emodialisi (apparecchio per dialisi)
25. lampada frontale
26. gastroscopio
27. colposcopio
28. tonometro
29. curette

### K0703_01 – Cita un mestiere antico che oggi è scomparso o quasi.
Granice: Solo mestieri che erano diffusi in passato e oggi sono rari o spariti; non i mestieri artigianali ancora comuni (per esempio falegname o fabbro).
Osnovni popis: lavandaio; acquaiolo; carbonaio; arrotino; lampionaio; impagliatore; vetturino; scrivano pubblico; cerusico; cenciaiolo; ghiacciaiolo
Novi:
1. maniscalco
2. mondina
3. bottaio
4. cantastorie
5. carrettiere
6. dattilografa
7. telegrafista
8. lustrascarpe
9. mugnaio
10. stagnino
11. ombrellaio
12. conciabrocche
13. lattaio ambulante
14. stalliere
15. carradore
16. cordaio
17. ciabattino
18. scalpellino
19. cardatore
20. filatrice
21. linotipista
22. compositore tipografico
23. centralinista
24. sensale
25. cavadenti
26. fochista
27. mulattiere
28. battiloro
29. setaiolo
30. gualchieraio
31. salassatore
32. trovarobe

### K0703_02 – Cita un mestiere artigianale che fa, lavora o ripara tessuti, abiti, maglieria, ricami o tappeti.
Granice: Solo mestieri legati a stoffa, abiti, maglia, ricamo, merletto e tappeti; non calzature, pelle o lavori in legno e metallo.
Osnovni popis: sarto; tessitore; ricamatrice; modista; cappellaio; tintore; merlettaia; maglierista; rammendatrice; tappezziere; arazziere; filatore; pellicciaio; tappetaio
Novi:
1. camiciaio
2. modellista
3. costumista
4. stilista
5. cucitrice
6. velaio (cucitore di vele)
7. tendaggista
8. feltraio
9. cardatore
10. setaiolo
11. stampatore di tessuti
12. restauratore di tappeti
13. tombolista
14. calzettaio
15. pantalonaio
16. orlatrice
17. bustaia
18. cravattaio
19. lanaiolo

### K0705_01 – Cita un documento che un'azienda o una persona usa per registrare, offrire o confermare una vendita, un acquisto o un lavoro.
Granice: Documenti commerciali e amministrativi legati a vendita, acquisto, lavoro o fisco; non sono mezzi di pagamento, né oggetti da ufficio, né professioni.
Osnovni popis: Fattura; Contratto; Preventivo; Ricevuta; Ordine d'acquisto; Nota di credito; Fattura pro forma; Bolla di consegna; Busta paga; Estratto conto; Dichiarazione dei redditi
Novi:
1. Scontrino (scontrino fiscale)
2. Ricevuta fiscale
3. Fattura elettronica
4. Conferma d'ordine
5. Offerta (offerta commerciale)
6. Contratto di lavoro
7. Atto di compravendita (rogito)
8. Certificato di garanzia (garanzia)
9. Bolletta
10. Nota di debito
11. Ordine di vendita
12. Fattura di acconto
13. Listino prezzi
14. Contratto di compravendita
15. Lettera d'incarico
16. Buono di lavoro (scheda lavori)
17. Buono d'ordine
18. Dichiarazione IVA
19. Certificazione unica (CU)
20. Bilancio
21. Nota spese
22. Voucher
23. Rapporto di intervento
24. Richiesta d'offerta
25. Lettera di vettura (lettera di trasporto)
26. Registro IVA
27. Verbale di consegna

### K0705_02 – Cita un modo di pagare o un servizio per gestire denaro, per esempio con carta, contanti o app.
Granice: Modi di pagare e servizi di gestione del denaro usati da privati o aziende; non sono professioni né singole banche.
Osnovni popis: Contanti; Carta di credito; Carta di debito; Bancomat; Bonifico; Assegno; PayPal; Apple Pay; Google Pay; Revolut; TWINT; Satispay; Bancomat Pay; Addebito diretto; Vaglia postale
Novi:
1. Carta prepagata (carta ricaricabile)
2. PostePay
3. Visa
4. Mastercard
5. Bollettino postale
6. Klarna
7. American Express (Amex)
8. Contrassegno (pagamento alla consegna)
9. PostFinance (carta PostFinance)
10. Bitcoin (criptovalute)
11. Western Union
12. PagoPA
13. Buoni pasto (ticket restaurant)
14. Conto corrente
15. Libretto di risparmio (libretto postale)
16. Home banking (internet banking)
17. Pagamento contactless
18. Pagamento a rate (rateizzazione)
19. Samsung Pay
20. Amazon Pay
21. Scalapay
22. Maestro
23. V Pay
24. Wise
25. MoneyGram
26. F24
27. Gift card (carta regalo)
28. Conto deposito
29. Mobile banking
30. N26
31. Hype
32. Pagamento con QR code
33. Cambiale
34. Assegno turistico (traveller's cheque)
35. Bonifico istantaneo
36. Google Wallet
37. Postamat (carta Postamat)
38. Buy now pay later
39. MAV
40. Paysafecard
41. Wero

### K0706_01 – Cita un componente o un dispositivo di un computer o di uno smartphone.
Granice: Solo parti fisiche e dispositivi (hardware) di computer o telefono; non programmi, non marche, non servizi.
Osnovni popis: Processore; Memoria RAM; Hard disk; SSD; Scheda madre; Scheda video; Tastiera; Mouse; Schermo; Batteria; Altoparlante; Microfono; Fotocamera; Webcam; Ventola; Alimentatore; Scheda SIM; Porta USB; Touchpad; Sensore di impronte
Novi:
1. Stampante
2. Chiavetta USB (pendrive)
3. Cuffie
4. Scheda audio
5. Scheda di rete (scheda Wi-Fi)
6. Lettore DVD (lettore CD)
7. Scanner
8. Modem
9. Router
10. Giroscopio
11. Dissipatore
12. Porta HDMI
13. Scheda SD (memory card)
14. Lettore di schede SD
15. Unità ottica
16. Antenna
17. Case (telaio)
18. Touchscreen (schermo tattile)
19. Accelerometro
20. Sensore di prossimità
21. GPS (ricevitore GPS)
22. Chip NFC
23. Chipset
24. Joystick (gamepad)
25. Obiettivo
26. Flash
27. Porta jack (presa cuffie)
28. Porta USB-C
29. Tavoletta grafica
30. Stylus (pennino)
31. Pulsante di accensione
32. Sensore di luminosità
33. Motore di vibrazione
34. Pila CMOS
35. Gruppo di continuità (UPS)

### K0706_02 – Cita un tipo di file del computer o del telefono, con estensione o tipo di contenuto.
Granice: Solo formati di file (estensione o tipo di file) usati su computer o telefono; non programmi, non siti web, non nomi di software.
Osnovni popis: PDF; DOCX; DOC; XLSX; XLS; PPTX; TXT; JPG; PNG; GIF; MP3; MP4; WAV; ZIP; RAR; EXE; HTML; CSV; MOV; AVI; MKV; SVG; ISO; APK; DMG
Novi:
1. PPT
2. BMP
3. 7Z
4. DLL
5. XML
6. JSON
7. ODT
8. ODS
9. RTF
10. TIFF (TIF)
11. WEBP
12. HEIC
13. PSD
14. WMA
15. AAC
16. FLAC
17. OGG
18. M4A
19. WMV
20. MPEG (MPG)
21. TAR
22. GZ
23. BAT
24. MSI
25. JAR
26. JS
27. CSS
28. PHP
29. SQL
30. LOG
31. TMP
32. EPUB
33. VCF
34. ICS
35. TORRENT
36. SWF
37. TTF
38. DWG
39. RAW
40. AI
41. EPS
42. FLV
43. WEBM
44. 3GP
45. PY
46. DB
47. INI
48. BIN
49. IMG
50. MOBI
51. OTF
52. PKG
53. IPA
54. AIFF
55. MID
56. XLSM
57. DOCM
58. ODP
59. STL
60. GPX
61. KML
