# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga JIE

Igra: Interrail liga JIE – igrači iz regije (RO, MD, BG, GR, AL); odgovori na rumunjskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na rumunjskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\ciscenje\izlaz_04.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K2203_01 – Numește un fizician sau un chimist din această regiune.
Granice: Persoană născută sau care a activat în principal în Albania, Bulgaria, Grecia, Republica Moldova sau România; doar fizicieni și chimiști, nu matematicieni, medici sau ingineri.
Osnovni popis: Costin Nenițescu; Horia Hulubei; Ștefan Procopiu; Ilie Murgulescu; Ivan Stranski; Gheorghi Nadjakov; Dimitrie Hurmuzescu; Asen Zlatarov; Eugen Bădărău; Nicolae Vasilescu-Karpen
Novi:
1. Petru Poni
2. Nicolae Teclu
3. Constantin Istrati
4. Lazăr Edeleanu
5. Gheorghe Spacu
6. Raluca Ripan
7. Cristofor Simionescu
8. Alexandru Proca
9. Șerban Țițeica
10. Radu Grigorovici
11. Ioan Agârbiceanu
12. Elisaveta Karamihailova
13. Rostislav Kaishev (Rostislav Kaischew)
14. Democrit
15. Constantin Miculescu

### K2204_01 – Numește un laureat al Premiului Nobel, cunoscut în Europa de Sud-Est.
Granice: Orice categorie și orice naționalitate; trebuie să fie o persoană (nu o instituție) care a primit efectiv Premiul Nobel.
Osnovni popis: Maica Tereza; Albert Einstein; Marie Curie; Ivo Andrić; Elie Wiesel; Herta Müller; Odysseas Elytis; Giorgos Seferis; Elias Canetti; George Emil Palade; Ilia Mecikov
Novi:
1. Stefan Hell
2. Mihail Gorbaciov
3. Andrei Saharov
4. Aleksandr Soljenițîn
5. Boris Pasternak
6. Ivan Pavlov
7. Mihail Șolohov
8. Rabindranath Tagore
9. Nelson Mandela
10. Barack Obama
11. Martin Luther King
12. Malala Yousafzai
13. Winston Churchill
14. Ernest Hemingway
15. Gabriel García Márquez
16. Bob Dylan
17. Alexander Fleming
18. Max Planck
19. Niels Bohr
20. Wilhelm Röntgen
21. Robert Koch
22. Albert Schweitzer
23. Albert Camus
24. Jean-Paul Sartre
25. Thomas Mann
26. Hermann Hesse
27. Günter Grass
28. Orhan Pamuk
29. Peter Handke
30. Svetlana Aleksievici
31. Wisława Szymborska
32. Czesław Miłosz
33. Samuel Beckett
34. Pierre Curie
35. Pablo Neruda
36. Dario Fo
37. Kazuo Ishiguro
38. Toni Morrison

### K2205_01 – Numește un dezastru natural care a lovit sud-estul Europei (cutremur, inundație, erupție, secetă, alunecare de teren sau un eveniment cu nume).
Granice: Doar dezastre naturale din țările ligii (AL, BG, GR, MD, RO), fie tipuri de dezastre, fie evenimente concrete; nu accidente tehnice sau război.
Osnovni popis: Cutremur; Inundație; Secetă; Incendiu de pădure; Alunecare de teren; Avalanșă; Grindină; Erupție vulcanică; Erupția Santorini; Cutremurul de la Vrancea; Cutremurul din 1977; Cutremurul din 1940; Cutremurul din Durrës 2019; Cutremurul de la Kefalonia 1953; Cutremurul de la Salonic 1978
Novi:
1. Cutremurul din Atena 1999
2. Incendiile din Attica 2018 (Incendiul de la Mati)
3. Incendiile din Grecia 2007
4. Incendiile din Evros 2023
5. Inundațiile din 2005 (România)
6. Inundațiile din 2010 (România)
7. Inundațiile din 1970 (România)
8. Inundațiile din Moldova 2008
9. Inundațiile din Varna 2014
10. Cutremurul din Kalamata 1986
11. Cutremurul din Kefalonia 2014
12. Cutremurul din Samos 2020
13. Cutremurul din Strazhitsa 1986
14. Cutremurul din Chirpan 1928
15. Cutremurul din 1986 (Vrancea)
16. Cutremurul din 1990 (Vrancea)
17. Cutremurul din 1802 (Vrancea)
18. Viscol
19. Tornadă
20. Caniculă
21. Ploaie torențială
22. Val de căldură
23. Furtuna Elias

### K2205_02 – Numește un vânt sau o furtună cu nume din sud-estul Europei (vânt regional, vânt local sau furtună cu nume propriu).
Granice: Doar vânturi regionale sau locale cu nume cunoscut și furtuni cu nume propriu din țările ligii; nu vânturi generice fără nume local.
Osnovni popis: Meltemi; Etesii; Crivăț; Košava; Sirocco; Boreas; Vardar; Ianos; Zorbas; Daniel
Novi:
1. Austru
2. Nemira
3. Băltărețul
4. Traversul
5. Suhoveiul
6. Zephyros
7. Notos
8. Euros
9. Lips
10. Maestro
11. Gregale
12. Sharaki
13. Ostro

### K2206_01 – Numește o figură geometrică plană (2D), pe care o știi din școală sau din viața de zi cu zi.
Granice: Doar figuri plane, desenate pe hârtie sau pe ecran; nu corpuri 3D precum cub, sferă sau cilindru; nu litere, cifre sau semne de circulație.
Osnovni popis: cerc; pătrat; triunghi; dreptunghi; romb; trapez; oval; stea; inimă; paralelogram; hexagon; octogon; pentagon; elipsă; semicerc; sector; semilună; deltoid
Novi:
1. cvadrilater
2. poligon
3. heptagon
4. decagon
5. nonagon
6. dodecagon
7. inel
8. coroană circulară
9. segment circular
10. pentagramă
11. hexagramă
12. cruce
13. triunghi echilateral
14. triunghi isoscel
15. triunghi dreptunghic
16. triunghi scalen
17. poligon regulat
18. semidisc
19. stea cu cinci colțuri

### K2302_01 – Numește o revoltă, o revoluție sau o mișcare de independență din istoria Europei de Sud-Est.
Granice: Doar revolte, revoluții și mișcări de independență cu nume; războaie fără nume proprii și evenimente din afara regiunii nu contează.
Osnovni popis: Revoluția din 1848; Revoluția din 1821 (Eterie); Revoluția din 1989; Răscoala lui Tudor Vladimirescu; Răscoala lui Horea, Cloșca și Crișan; Răscoala din 1907; Răscoala din aprilie 1876; Răscoala de la Ilinden; Revolta lui Skanderbeg; Revolta lui Ali Pașa; Revolta din Creta (1866–1869); Răscoala de la Kresna-Razlog; Revolta din 1997 (Albania)
Novi:
1. Răscoala lui Spartacus
2. Răscoala Asăneștilor (Răscoala lui Petru și Asan)
3. Răscoala lui Petar Delian
4. Răscoala din Septembrie 1923
5. Răscoala din Himara
6. Revolta Orlov 1770
7. Răscoala de la Tatarbunar
8. Răscoala țărănească din 1888
9. Revolta de la Brașov 1987
10. Liga de la Prizren
11. Declarația de independență a Albaniei 1912
12. Răscoala de la Preobrajenie
13. Răscoala din Stara Zagora 1875
14. Revoluția din 1843 (Atena)
15. Revolta de la Goudi 1909
16. Răscoala din Creta 1897
17. Mișcarea pașoptistă
18. Răscoala din 1821 din Moldova
19. Revoluția din Timișoara 1989

### K2303_01 – Numește un grad militar sau o unitate a forțelor armate.
Granice: Vale: grad de soldat până la general sau de ofițer și subofițer din orice armă, ori unitate militară (de la pluton la divizie sau escadrilă). Nu valabile: arme, ministere, persoane concrete, ranguri civile sau polițienești.
Osnovni popis: general; colonel; maior; căpitan; locotenent; sublocotenent; sergent; caporal; soldat; plutonier; mareșal; amiral; brigadă; regiment; batalion; divizie; companie; pluton; corp de armată; escadrilă
Novi:
1. locotenent-colonel
2. locotenent-major
3. general-maior
4. general-locotenent
5. general de armată
6. plutonier-major
7. plutonier adjutant
8. sergent-major
9. maistru militar
10. caporal clasa I
11. comandor
12. contraamiral
13. viceamiral
14. recrut
15. cadet
16. detașament
17. grupă
18. echipă
19. armată
20. flotă
21. legiune
22. cohortă
23. centurie
24. escadron
25. brigadă mecanizată
26. regiment de infanterie
27. căpitan de rangul 1
28. ofițer
29. subofițer

### K2305_01 – Numește un erou sau un monstru din mitologia antică (greacă sau tracică).
Granice: Doar personaje din mituri (eroi, monștri, creaturi); nu zei, nu oameni istorici, nu animale obișnuite.
Osnovni popis: Hercule; Ahile; Odiseu; Perseu; Theseu; Minotaurul; Medusa; Cerber; Sirenele; Pegas; Orfeu; Icar; Polifem; Hidra din Lerna; Chiron; Harpiile; Jason; Prometeu
Novi:
1. Bellerofon
2. Cadmos
3. Atalanta
4. Meleagru
5. Scylla
6. Charybda
7. Himera
8. Echidna
9. Tifon
10. Gorgone
11. Grifon
12. Ladon
13. Argus
14. Ciclopi
15. Centauri
16. Satiri
17. Sfinx
18. Nessus
19. Talos
20. Leul din Nemeea
21. Mistrețul din Erimant
22. Taurul din Creta
23. Pasărea Stimfalică
24. Cerbul din Cerynea
25. Gerion
26. Empusa
27. Lamia
28. Giganții
29. Ajax
30. Hector
31. Agamemnon
32. Patrocle
33. Diomede
34. Menelau
35. Enea
36. Dioscurii
37. Rhesus

### K2305_02 – Numește o invenție sau o construcție din Antichitate.
Granice: Lucruri create până în anul 476 d.Hr.; nu descoperiri moderne, nu persoane, nu orașe.
Osnovni popis: Piramidele din Giza; Colosseum; Moneda metalică; Apeductul; Via Egnatia; Via Appia; Teatrul antic; Partenonul; Biblioteca din Alexandria; Scrierea cuneiformă; Papirusul; Calendarul egiptean; Șurubul lui Arhimede; Clepsidra; Mecanismul din Antikythera; Hipocaustul; Betonul roman
Novi:
1. Acropole
2. Pantheon
3. Circul Maxim
4. Forul Roman
5. Teatrul din Epidaur
6. Templul lui Zeus Olimpianul
7. Statuia lui Zeus din Olimpia
8. Farul din Alexandria
9. Colosul din Rhodos
10. Grădinile suspendate ale Babilonului
11. Mausoleul din Halicarnas
12. Templul Artemidei din Efes
13. Zidul lui Hadrian
14. Termele lui Caracalla
15. Arcul lui Titus
16. Columna lui Traian
17. Podul lui Traian
18. Tropaeum Traiani
19. Limes
20. Catapulta
21. Balista
22. Moara de apă
23. Roata olarului
24. Alfabetul grecesc
25. Abacul
26. Pergamentul
27. Codex
28. Sticla suflată
29. Mozaicul
30. Drumul roman
31. Cloaca Maxima
32. Odeonul lui Herodes Atticus
33. Hipodromul
34. Sarmizegetusa Regia
35. Trirema
36. Ceasul solar

### K2306_01 – Numește trupe sau artiști de muzică pop sau rock care au devenit populari din 1960 încoace în cel puțin trei dintre țările Albania, Bulgaria, Grecia, Moldova și România.
Granice: Trupe și artiști internaționali sau regionali, cunoscuți în cel puțin trei dintre aceste țări; nu se contează formații care au fost populare doar într-o singură țară.
Osnovni popis: The Beatles; Queen; ABBA; Rolling Stones; Led Zeppelin; Pink Floyd; Michael Jackson; Madonna; Elvis Presley; Bee Gees; Yanni; Nana Mouskouri
Novi:
1. Scorpions
2. Modern Talking
3. Boney M
4. Smokie
5. Sweet
6. Uriah Heep
7. Deep Purple
8. Black Sabbath
9. AC/DC
10. Metallica
11. Iron Maiden
12. Guns N' Roses
13. Bon Jovi
14. U2
15. Depeche Mode
16. Duran Duran
17. Dire Straits
18. Eagles
19. Supertramp
20. Genesis
21. Phil Collins
22. Elton John
23. David Bowie
24. Bob Dylan
25. The Doors
26. Jimi Hendrix
27. Santana
28. Eric Clapton
29. Sting
30. Prince
31. Whitney Houston
32. Celine Dion
33. Britney Spears
34. Backstreet Boys
35. Spice Girls
36. Nirvana
37. Red Hot Chili Peppers
38. Linkin Park
39. Coldplay
40. Rihanna
41. Shakira
42. Lady Gaga
43. Beyoncé
44. Eminem
45. Eros Ramazzotti
46. Al Bano și Romina Power
47. Toto Cutugno
48. Adriano Celentano
49. Julio Iglesias
50. Demis Roussos
51. Mikis Theodorakis
52. Rammstein
53. Roxette
54. Ace of Base
55. Europe
56. a-ha
57. Dschinghis Khan
58. Gipsy Kings
59. Bryan Adams
60. Joe Cocker
61. Tina Turner
62. Gloria Gaynor
63. Donna Summer
64. Enigma
65. Rod Stewart
66. Kiss

### K2306_02 – Numește jucării, jocuri sau modele care au fost populare în copilărie din 1960 încoace în cel puțin trei dintre țările Albania, Bulgaria, Grecia, Moldova și România.
Granice: Jucării, jocuri, mode și fenomene de copilărie, cunoscute în cel puțin trei dintre aceste țări; nu se contează jucării care au fost populare doar într-o singură țară.
Osnovni popis: Lego; Păpușa Barbie; Cubul lui Rubik; Hula-hoop; Monopoly; Domino; Hot Wheels; Tamagotchi; Yo-yo; Game Boy; Șotron; Furby; Slinky
Novi:
1. Matchbox
2. Matrioșka
3. Cuburi
4. Mașinuțe
5. Role
6. Trotinetă
7. Fidget spinner
8. Pokémon
9. Beyblade
10. Nintendo
11. PlayStation
12. Tetris
13. Super Mario
14. Dame
15. Șah
16. Rummikub
17. Jenga
18. Uno
19. Scrabble
20. Elastic
21. Coarda
22. De-a v-ați ascunselea
23. Leapșa
24. Baba-oarba
25. Telefonul fără fir
26. Plastilină
27. Zmeu
28. Ursuleț de pluș
29. Cărți de joc
30. Fotbal de masă
31. Pistol cu apă
32. Meccano
33. Playmobil
34. Tren electric
35. Nu te supăra frate
36. Ludo
37. Atari

### K2401_01 – Numește autori de science-fiction sau fantasy citiți în Europa de Sud-Est.
Granice: Autori de science-fiction sau fantasy, din orice țară. Nu contează scenariștii, regizorii sau autorii care au scris doar proză realistă.
Osnovni popis: Jules Verne; Isaac Asimov; Arthur C. Clarke; Ray Bradbury; Frank Herbert; J. R. R. Tolkien; J. K. Rowling; George R. R. Martin; Stanisław Lem; H. G. Wells; Philip K. Dick; Ursula K. Le Guin; Andrzej Sapkowski; Terry Pratchett; Neil Gaiman; Douglas Adams; Mary Shelley; Aldous Huxley
Novi:
1. Robert A. Heinlein
2. George Orwell
3. Michael Crichton
4. Orson Scott Card
5. Robert Jordan
6. Brandon Sanderson
7. C. S. Lewis
8. Michael Ende
9. Lewis Carroll
10. Mihail Bulgakov
11. Arkadi și Boris Strugațki
12. Ivan Efremov
13. Alexander Beliaev
14. Kir Bulîciov
15. Aleksandr Volkov
16. Vladimir Colin
17. Ion Hobana
18. Liubomir Dilov (Lyuben Dilov)
19. Liu Cixin
20. Andy Weir
21. Suzanne Collins
22. Stephenie Meyer
23. Rick Riordan
24. Cornelia Funke
25. Edgar Rice Burroughs
26. Kurt Vonnegut
27. Karel Čapek
28. Evgheni Zamiatin
29. Michael Moorcock
30. Roger Zelazny
31. Dan Simmons
32. Ted Chiang

### K2401_02 – Numește poeți celebri citiți în Europa de Sud-Est.
Granice: Poeți din orice țară și din orice epocă. Nu contează scriitorii care au scris doar proză sau piese de teatru.
Osnovni popis: Homer; Dante Alighieri; Francesco Petrarca; Omar Khayyam; Rumi; Aleksandr Pușkin; Lord Byron; Walt Whitman; Emily Dickinson; Pablo Neruda; Rainer Maria Rilke; Hafez; Charles Baudelaire; Victor Hugo; Heinrich Heine; Ovidiu; Vergiliu; Horațiu; Mihai Eminescu; Tudor Arghezi; Lucian Blaga; George Coșbuc; Hristo Botev; Nazım Hikmet; Taras Șevcenko; Adam Mickiewicz; Sándor Petőfi; Konstantinos Kavafis; Matsuo Bashō; Johann Wolfgang von Goethe; Friedrich Schiller; Friedrich Hölderlin
Novi:
1. Nichita Stănescu
2. Ion Barbu
3. George Bacovia
4. Vasile Alecsandri
5. Octavian Goga
6. Ana Blandiana
7. Marin Sorescu
8. Alexandru Macedonski
9. Nicolae Labiș
10. Veronica Micle
11. Paul Celan
12. Tristan Tzara
13. Ivan Vazov
14. Pencho Slaveykov
15. Nikola Vaptsarov
16. Peyo Yavorov
17. Dimcho Debelyanov
18. Elisaveta Bagryana
19. Hristo Smirnenski
20. Dionysios Solomos
21. Kostis Palamas
22. Yiannis Ritsos
23. Angelos Sikelianos
24. Kostas Karyotakis
25. Sappho
26. Pindar
27. Hesiod
28. Naim Frashëri
29. Gjergj Fishta
30. Lasgush Poradeci
31. Migjeni
32. Dritëro Agolli
33. Ismail Kadare
34. Fan Noli
35. Jeronim de Rada
36. Grigore Vieru
37. Alexei Mateevici
38. William Shakespeare
39. John Keats
40. Percy Bysshe Shelley
41. T. S. Eliot
42. Robert Frost
43. Edgar Allan Poe
44. Serghei Esenin
45. Vladimir Maiakovski
46. Anna Ahmatova
47. Marina Țvetaeva
48. Mihail Lermontov
49. Federico García Lorca
50. Arthur Rimbaud
51. Paul Verlaine
52. Guillaume Apollinaire
53. Wisława Szymborska
54. Octavio Paz

### K2402_02 – Numește o limbă minoritară sau un dialect regional vorbit în Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Comunități sau variante regionale ale unei limbi, nu limba oficială a unui stat (română, bulgară, greacă, albaneză, moldovenească standard).
Osnovni popis: Aromână; Turcă; Romani; Maghiară; Săsească; Șvăbească bănățeană; Găgăuză; Pomakă; Arvanitică; Gheg; Tosc; Csángó; Lipovenească; Meglenoromână; Ladino
Novi:
1. Ucraineană
2. Sârbă
3. Croată
4. Slovacă
5. Cehă
6. Rusă
7. Tătară
8. Bulgară
9. Germană
10. Idiș
11. Armeană
12. Greacă
13. Albaneză
14. Italiană
15. Poloneză
16. Macedoneană
17. Slavo-macedoneană
18. Greacă pontică
19. Tsakoniană
20. Cretană
21. Vlahă
22. Dialect bănățean
23. Dialect ardelenesc
24. Dialect moldovenesc
25. Dialect oltenesc
26. Dialect maramureșean
27. Istro-română
28. Tătară crimeeană

### K2403_01 – Numește o carte (roman, nuvelă sau poveste) care a fost ecranizată
Granice: Titlul cărții, nu al filmului; cărți cu film realizat după ele; nu piese de teatru, nu seriile de filme fără carte-sursă
Osnovni popis: Dracula; Cartea junglei; Moby Dick; Ben-Hur; Zorba; Mary Poppins; Război și pace; Ion; Pădurea spânzuraților; Moara cu noroc
Novi:
1. Harry Potter
2. Stăpânul inelelor
3. Hobbitul
4. Cronicile din Narnia
5. Dune
6. Marele Gatsby
7. Anna Karenina
8. Doctor Jivago
9. Vrăjitorul din Oz
10. Alice în Țara Minunilor
11. Peter Pan
12. Pinocchio
13. Oliver Twist
14. Cei trei muschetari
15. Contele de Monte Cristo
16. Mizerabilii
17. Cocoșatul de la Notre-Dame (Notre-Dame de Paris)
18. Robinson Crusoe
19. Insula comorilor
20. Orgoliu și prejudecată
21. Codul lui Da Vinci
22. Tăcerea mieilor
23. Forrest Gump
24. Nașul
25. Zbor deasupra unui cuib de cuci
26. Jocurile foamei
27. Ultimul mohican
28. Winnetou
29. Quo Vadis
30. Moromeții
31. Baltagul
32. Enigma Otiliei
33. Răscoala
34. Sub jug
35. Ultima ispită
36. Mandolina căpitanului Corelli
37. Shining
38. Misery
39. Jocul tronurilor
40. Twilight

### K2403_02 – Numește un tip de carte sau de publicație
Granice: Tip, formă sau fel de carte ori publicație, nu un titlu concret; nu gen literar de conținut (ca poezie sau thriller), nu limbi și nu formate digitale
Osnovni popis: atlas; carte de bucate; enciclopedie; dicționar; benzi desenate; manual școlar; ghid de călătorie; revistă; ziar; album foto; almanah; antologie; broșură; catalog; agendă; carte de telefon; fotoroman
Novi:
1. carte de colorat
2. abecedar
3. carte de povești
4. carte pentru copii
5. carte ilustrată
6. carte de buzunar
7. carte de rugăciuni
8. psaltire
9. carte de cântece
10. culegere de probleme
11. culegere
12. jurnal
13. lexicon
14. gramatică
15. ghid
16. hartă
17. cotidian
18. săptămânal
19. buletin
20. monografie
21. tratat
22. manga
23. carte pop-up
24. carte audio
25. carte de vise
26. bucoavnă

### K2405_01 – Numește un cuvânt internațional, pe care îl înțeleg oamenii în Europa de Sud-Est și în alte țări.
Granice: Cuvânt de origine internațională, identic sau foarte asemănător în mai multe limbi și cunoscut de majoritatea oamenilor. Nu expresii, nu cuvinte care există doar într-o singură țară.
Osnovni popis: taxi; pizza; hotel; restaurant; internet; computer; robot; radio; sport; telefon
Novi:
1. cafe
2. bar
3. film
4. cinema
5. autobus
6. aeroport
7. stadion
8. fotbal
9. tenis
10. basket
11. cola
12. ok
13. laptop
14. email
15. selfie
16. spaghete
17. espresso
18. cappuccino
19. tv
20. video
21. audio
22. foto
23. teatru
24. opera
25. balet
26. student
27. doctor
28. vitamină
29. atom
30. vodcă
31. cacao
32. ciocolată
33. ananas
34. whisky
35. tango
36. yoga
37. karaoke
38. ketchup
39. hamburger
40. sandviș
41. cocktail
42. club
43. disco
44. motel
45. camping
46. metru
47. parc
48. supermarket
49. stop
50. test
51. party
52. hobby
53. zero
54. euro
55. dolar
56. bancă
57. golf
58. metrou

### K2405_02 – Numește o limbă străină, pe care elevii din școlile din Europa de Sud-Est o studiază ca a doua limbă.
Granice: Limbă străină, nu limba maternă a țării, predată ca materie obligatorie sau opțională în școală. Nu dialecte și nu limbi studiate doar la universitate.
Osnovni popis: engleză; franceză; germană; italiană; spaniolă; rusă; chineză
Novi:
1. latină
2. turcă
3. japoneză
4. portugheză
5. arabă
6. neerlandeză

### K2406_01 – Numește un talisman, un obicei sau o superstiție legată de noroc sau ghinion, cunoscută în cel puțin două țări ale regiunii Sud-Estul Europei
Granice: Obiect, gest sau credință populară legată de noroc sau ghinion; nu rugăciuni sau sărbători religioase întregi, nu superstiții care există doar într-o singură țară
Osnovni popis: Mărțișor; Ochiul albastru; Potcoava; Trifoiul cu patru foi; Usturoiul; Oglinda spartă; Pisica neagră; Cucuvaia; Scuipatul peste umăr
Novi:
1. Vineri 13
2. Numărul 13
3. A bate în lemn
4. Ghicitul în cafea
5. Fluieratul în casă
6. Sarea vărsată
7. Trecerea pe sub scară
8. Mâncărimea palmei
9. Urechile care ard
10. Mătura
11. Ata roșie
12. Pâinea cu bănuț de Anul Nou
13. Moneda de noroc
14. Ghicitul în cărți
15. Mâna lui Fatima
16. Primul oaspete din anul nou

### K2406_02 – Numește un animal care apare într-o fabulă cu morală, spusă în Sud-Estul Europei
Granice: Animal din fabule cu o învățătură morală, populare sau scrise (inclusiv fabulele lui Esop și ale lui La Fontaine adaptate în regiune); nu personaje umane și nu animale din basme fără morală
Osnovni popis: Vulpea; Lupul; Furnica; Corbul; Greierele; Leul; Broasca țestoasă; Iepurele; Măgarul; Ursul; Șoarecele; Broasca
Novi:
1. Cioara
2. Câinele
3. Capra
4. Cocoșul
5. Lebăda
6. Racul
7. Știuca
8. Barza
9. Cerbul
10. Cucul
11. Albina
12. Țânțarul
13. Musca
14. Șarpele
15. Maimuța
16. Elefantul
17. Pisica
18. Oaia
19. Porcul
20. Calul
21. Boul
22. Găina
23. Rândunica
24. Vrabia
25. Cămila
26. Mierla
