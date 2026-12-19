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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0205_01 – Elenca i fiumi più lunghi d'Europa
Granice: Fiumi con nome proprio che scorrono in Europa, compresa la Russia europea; ammessi anche fiumi che segnano il confine con l'Asia; non laghi, canali o fiumi asiatici.
Osnovni popis: Volga; Danubio; Ural; Dnepr; Don; Pečora; Kama; Dnestr; Oka; Reno; Elba; Vistola; Loira; Tago
Novi:
1. Po (Fiume Po)
2. Senna (Seine)
3. Rodano (Rhône)
4. Tamigi (Thames)
5. Garonna (Garonne)
6. Ebro (Ebre)
7. Duero (Douro)
8. Meno (Main)
9. Mosa (Maas)
10. Mosella (Mosel)
11. Oder (Odra)
12. Neva
13. Neman (Niemen; Memel)
14. Dvina Settentrionale (Severnaja Dvina)
15. Dvina Occidentale (Daugava)
16. Vjatka (Vyatka)
17. Belaja (Bielaja)
18. Sava
19. Drava (Drau)
20. Tibisco (Tisza; Theiss)
21. Prut
22. Inn
23. Tevere (Tiber)
24. Adige
25. Guadiana
26. Guadalquivir
27. Vyčegda (Vychegda)
28. Sura
29. Moscova (Moskva)
30. Bug Meridionale (Southern Bug)
31. Bug Occidentale (Western Bug)
32. Desna
33. Kuban
34. Terek
35. Warta
36. Narva
37. Aar (Aare)
38. Ticino
39. Morava
40. Mur (Mura)
41. Saale
42. Weser
43. Ems

### D0402_01 – Nomina un ghiacciaio europeo con nome proprio.
Granice: Conta ogni ghiacciaio europeo con nome proprio, in qualsiasi paese. Non contano vette, laghi glaciali né ghiacciai senza nome.
Osnovni popis: Ghiacciaio dell'Aletsch; Mer de Glace; Vatnajökull; Ghiacciaio del Rodano; Ghiacciaio del Morteratsch; Ghiacciaio dei Forni; Pasterze; Jostedalsbreen; Ghiacciaio del Gorner; Ghiacciaio del Miage; Ghiacciaio di Hintereis; Ghiacciaio del Presena; Ghiacciaio del Basodino; Ghiacciaio del Pizol; Nigardsbreen; Ghiacciaio di Unteraar; Breiðamerkurjökull; Svartisen
Novi:
1. Ghiacciaio della Marmolada (Marmolada)
2. Ghiacciaio dell'Adamello (Adamello)
3. Ghiacciaio del Lys (Lysgletscher)
4. Ghiacciaio del Belvedere (Belvedere)
5. Ghiacciaio dei Giganti
6. Ghiacciaio della Brenva (Brenva)
7. Ghiacciaio del Calderone (Calderone)
8. Ghiacciaio di Fiescher (Fieschergletscher)
9. Ghiacciaio del Trift (Triftgletscher)
10. Ghiacciaio di Tsanfleuron (Tsanfleuron)
11. Ghiacciaio di Fee (Feegletscher)
12. Ghiacciaio di Findel (Findelgletscher)
13. Ghiacciaio di Zmutt (Zmuttgletscher)
14. Ghiacciaio di Allalin (Allalingletscher)
15. Ghiacciaio di Rosenlaui (Rosenlauigletscher)
16. Ghiacciaio dello Steingletscher (Steingletscher)
17. Ghiacciaio di Roseg (Roseggletscher)
18. Ghiacciaio di Palü (Vadret da Palü)
19. Ghiacciaio di Tschierva (Tschiervagletscher)
20. Ghiacciaio di Silvretta (Silvrettagletscher)
21. Ghiacciaio di Grindelwald (Grindelwaldgletscher)
22. Ghiacciaio di Argentière (Argentière)
23. Ghiacciaio des Bossons (Bossons)
24. Ghiacciaio Blanc (Glacier Blanc)
25. Ghiacciaio di Hallstatt (Hallstätter Gletscher)
26. Ghiacciaio del Gepatsch (Gepatschferner)
27. Ghiacciaio del Vernagt (Vernagtferner)
28. Ghiacciaio dello Stubai (Stubaier Gletscher)
29. Ghiacciaio di Hintertux (Hintertuxer Gletscher)
30. Langjökull
31. Hofsjökull
32. Mýrdalsjökull (Myrdalsjökull)
33. Eyjafjallajökull
34. Svínafellsjökull
35. Sólheimajökull
36. Falljökull
37. Skaftafellsjökull
38. Hardangerjøkulen
39. Folgefonna
40. Engabreen
41. Briksdalsbreen
42. Kronebreen
43. Monacobreen

### D0403_01 – Cita un'isola situata in un fiume o in un lago della regione.
Granice: Solo isole in acque dolci (fiumi, laghi) di Svizzera, Italia, Malta, San Marino o Vaticano; isole di mare, coste o lagune non contano.
Osnovni popis: Isola Tiberina; Isola Bella; Isola Madre; Isola dei Pescatori; Isola Comacina; Monte Isola; Isola di San Giulio; Isola Maggiore; Isola Polvese; Isola Minore; Isola Bisentina; Isola del Garda; Isolino Virginia; Isola di Loreto; Isola di Peilz
Novi:
1. Isole di Brissago (Isola di Brissago; Isola Grande)
2. Isola di San Pietro (Petersinsel; Sankt Petersinsel)
3. Ufenau (Isola di Ufenau)
4. Lützelau (Luetzelau)
5. Schwanau (Isola di Schwanau)
6. Île Rousseau (Isola Rousseau; Isola di Rousseau)
7. Île de Salagnon (Isola di Salagnon)
8. Île de la Harpe (Isola della Harpe)
9. Isola Martana (Martana)
10. Isolino San Giovanni (Isolino di San Giovanni; Isola di San Giovanni)
11. Isolino Partegora (Partegora)
12. Isola di San Biagio (Isola dei Conigli; Isola di Manerba)
13. Isola del Liri (Isola Liri)
14. Isolotto di Santa Caterina

### D0406_01 – Cita un fiume noto per rafting, canoa o kayak.
Granice: Solo corsi d'acqua reali di Svizzera, Italia, San Marino o Città del Vaticano; non valgono sport, tratti di fiume, località o centri sportivi.
Osnovni popis: Tevere; Piave; Adige; Ticino; Noce; Sesia; Dora Baltea; Tagliamento; Brenta; Serchio; Nera; Saane; Lao; Sagittario
Novi:
1. Inn (En)
2. Reno Anteriore (Vorderrhein)
3. Reno Posteriore (Hinterrhein)
4. Aare (Aar)
5. Rodano (Rhône)
6. Simme
7. Lütschine
8. Reuss
9. Maggia
10. Melezza
11. Verzasca
12. Moesa
13. Brenno
14. Vispa (Vièze)
15. Landquart
16. Albula
17. Orba
18. Natisone
19. Isonzo (Soča)
20. Cordevole
21. Sarca
22. Chiese
23. Oglio
24. Toce (Tosa)
25. Dora Riparia
26. Orco
27. Stura
28. Po
29. Magra
30. Arno
31. Aniene
32. Velino
33. Corno
34. Lima
35. Mincio
36. Pescara
37. Sangro
38. Tirso

### D0505_01 – Nomina uno sport o un'attività in acqua praticati in vacanza al mare
Granice: Solo sport o attività in o sull'acqua di mare praticati come svago in vacanza; non valgono il bagno semplice, il nuoto in piscina né le gare agonistiche.
Osnovni popis: Surf; Windsurf; Kitesurf; Snorkeling; Immersione subacquea; Sci nautico; Wakeboard; Canoa; Paddle surf; Parasailing; Moto d'acqua; Banana boat; Bodyboard; Vela; Pesca subacquea; Flyboard; Pedalò
Novi:
1. Nuoto (Nuotare; Fare il bagno)
2. Gita in gommone (Gommone)
3. Gita in barca (Escursione in barca; Giro in barca)
4. Pesca sportiva (Pesca; Pesca in barca)
5. Apnea (Free diving; Freediving)
6. Acquagym (Aquagym)
7. Acquabike (Aquabike)
8. Tuffi (Tuffarsi)
9. Pallanuoto (Waterpolo)
10. Catamarano (Gita in catamarano)
11. Gita in motoscafo (Motoscafo)
12. Wing foil (Wingfoil)
13. Efoil (E-foil; Hydrofoil)
14. Tubing (Ciambella trainata; Donut)
15. Snuba
16. Skimboard
17. Bodysurf (Body surf)
18. Remata (Voga)
19. Dragon boat
20. Outrigger (Canoa polinesiana)
21. Pallavolo in acqua
22. Giochi in acqua (Palla in acqua)
23. Seabob (Sea bob)
24. Nuoto con maschera
25. Windsurf foil
26. Aquascooter (Scooter subacqueo)

### D0506_01 – Nomina un grande aeroporto internazionale in Europa.
Granice: Conta ogni grande scalo internazionale europeo, indicato con il nome o con la città; non contano piccoli aeroporti regionali né scali fuori dall'Europa.
Osnovni popis: Roma Fiumicino; Milano Malpensa; Milano Linate; Venezia Marco Polo; Bologna; Napoli Capodichino; Malta International; Zurigo; Ginevra; Basilea-Mulhouse; Lussemburgo; Londra Heathrow; Londra Gatwick; Parigi Charles de Gaulle; Parigi Orly; Francoforte sul Meno; Monaco di Baviera; Amburgo; Berlino Brandeburgo; Amsterdam Schiphol; Bruxelles Zaventem; Madrid Barajas; Barcellona El Prat; Lisbona Portela; Nizza Côte d'Azur; Vienna Schwechat; Praga Ruzyně; Budapest Ferenc Liszt; Copenaghen Kastrup; Stoccolma Arlanda; Atene Eleftherios Venizelos; Istanbul; Dublino; Mosca Šeremetʹevo; Varsavia Chopin; Porto Francisco Sá Carneiro
Novi:
1. Roma Ciampino (Ciampino)
2. Catania Fontanarossa (Catania)
3. Palermo Falcone Borsellino (Palermo)
4. Bergamo Orio al Serio (Orio al Serio)
5. Torino Caselle (Caselle)
6. Pisa Galilei (Pisa)
7. Firenze Peretola (Peretola)
8. Cagliari Elmas (Cagliari)
9. Verona Villafranca (Verona)
10. Bari Palese (Bari)
11. Brindisi
12. Genova Cristoforo Colombo (Genova)
13. Olbia
14. Lugano Agno (Lugano)
15. Düsseldorf (Dusseldorf)
16. Stoccarda
17. Hannover
18. Norimberga
19. Colonia Bonn (Colonia)
20. Lione Saint-Exupéry (Lione)
21. Marsiglia Provenza (Marsiglia)
22. Tolosa Blagnac (Tolosa)
23. Malaga Costa del Sol (Malaga)
24. Palma di Maiorca (Palma de Mallorca)
25. Valencia
26. Siviglia
27. Bilbao
28. Ibiza
29. Faro
30. Bruxelles Charleroi (Charleroi)
31. Eindhoven
32. Manchester
33. Londra Luton (Luton)
34. Londra Stansted (Stansted)
35. Londra City (London City)
36. Birmingham
37. Edimburgo
38. Glasgow
39. Oslo Gardermoen (Oslo)
40. Helsinki Vantaa (Helsinki)
41. Riga
42. Vilnius
43. Tallinn
44. Cracovia
45. Danzica
46. Bucarest Otopeni (Bucarest)
47. Sofia
48. Belgrado Nikola Tesla (Belgrado)
49. Zagabria
50. Lubiana
51. Salonicco
52. Tirana
53. Larnaca
54. Antalya
55. Kiev Boryspil (Kiev)
56. San Pietroburgo Pulkovo (San Pietroburgo)
57. Reykjavik Keflavik (Keflavik)
58. Innsbruck
59. Salisburgo

### D2103_01 – Cita un fungo velenoso che cresce nei boschi.
Granice: Conta solo una specie di fungo che cresce spontaneamente nei boschi della regione ed è velenosa o mortale se mangiata; funghi commestibili, funghi coltivati e funghi che crescono solo su piante coltivate non contano.
Osnovni popis: Tignosa verde; Ovolo malefico; Angelo distruttore; Ovolo panterino; Porcino di Satana; Falso gallinaccio; Vescia gialla; Falsa spugnola; Entoloma lividio; Cortinario; Galerina marginata
Novi:
1. Amanita verna (Amanita primaverile)
2. Cortinarius rubellus (Cortinario splendidissimo)
3. Lepiota bruno-incarnata (Lepiota brunoincarnata)
4. Inocybe patouillardii (Inocibe di Patouillard)
5. Clitocybe dealbata (Clitocibe dealbata; Clitocibe bianco)
6. Clitocybe rivulosa (Clitocibe rivulosa)
7. Paxillus involutus (Paxillo involuto; Paxillo)
8. Tricholoma pardinum (Tricholoma tigrino)
9. Russula emetica (Colombina rossa; Colombina emetica)
10. Hypholoma fasciculare (Falso chiodino; Chiodino zolfino)
11. Coprinopsis atramentaria (Coprino atramentario; Coprinus atramentarius)
12. Agaricus xanthodermus (Prataiolo giallo; Prataiolo ingiallente)
13. Lactarius torminosus (Lattario peloso)
14. Hebeloma crustuliniforme (Hebeloma)
15. Psilocybe semilanceata (Psilocibe)
16. Gymnopilus junonius (Gymnopilus spectabilis)
17. Entoloma rhodopolium (Entoloma rhodopolium)
18. Chlorophyllum molybdites (Lepiota dai sporo verde)
19. Inocybe fastigiata (Inocibe fastigiata)
20. Galerina autumnalis (Galerina autunnale)
