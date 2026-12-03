import io
D='C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/'
sing={'0014':'church','0077':'cloud','0067':'sun','0068':'moon','0050':'kilometre','0074':'rain','0072':'weather','0098':'grass','0088':'pig','0083':'animal','0096':'flower','0073':'time','0056':'nature','0076':'wind','0066':'island','0010':'bank','0090':'bird','0075':'snow','0065':'sea','0086':'horse','0084':'dog','0087':'cow','0032':'bus','0033':'train','0017':'office','0099':'theatre','0100':'cinema','0016':'hotel','0013':'school','0057':'mountain','0092':'tree','0197':'till','0305':'track','0085':'cat','0097':'flowers'}
plur={'0068':'moons','0084':'dogs','0090':'birds','0092':'trees','0057':'mountains','0050':'kilometres','0077':'clouds','0087':'cows','0010':'banks','0014':'churches','0085':'cats','0097':'flowers'}
W="""0001|city|citty|sity|cittey
0002|place|plase|plaace|placce
0004|village|vilage|villige|villadge
0005|street|streat|stret|streett
0006|road|roed|raod|roadd
0007|path|paht|paath|patth
0008|square|squar|sqare|squere
0009|shop|shopp|shap|shoppe
0010|bank|bannk|banc|bankk
0011|post office|post offise|post ofice|post offis
0012|post|poast|pohst|postt
0013|school|scool|schol|skool
0014|church|churh|chruch|curch
0015|park|parc|parck|paark
0016|hotel|hottel|hotle|hotell
0017|office|ofice|offise|offfice
0018|police|polise|polic|pollice
0020|exit|exsit|exitt|eksit
0022|centre|centrre|cenre|centere
0024|country|contry|countrey|cuntry
0026|beach|beatch|bech|beachh
0027|station|statoin|stasion|stationn
0031|car|carr|kar|caar
0032|bus|bos|buus|bbus
0033|train|trane|trian|trainn
0034|bicycle|bycicle|bicicle|biscycle
0035|plane|planne|plaane|planee
0036|ship|shipp|shiip|shep
0039|ticket|tiket|ticcket|tickit
0041|journey|journy|jurney|journee
0042|holiday|holliday|holidai|holyday
0043|arrival|arrivle|arival|arrivall
0050|kilometre|kilomtre|killometre|kilometrre
0056|nature|natur|nayture|natcher
0057|mountain|mountian|mounain|mountin
0061|forest|forrest|forist|forrst
0063|river|rivver|rivir|riverr
0064|lake|laike|lak|lakke
0065|sea|seaa|sae|ssea
0066|island|iland|islnad|islend
0067|sun|sunn|sonn|suun
0068|moon|mooon|moone|mon
0072|weather|wether|wheather|weathir
0073|time|tyme|timm|tiem
0074|rain|rane|raine|rrain
0075|snow|snoe|snnow|sno
0076|wind|whind|winnd|wnd
0077|cloud|clowd|cloudd|clould
0078|degree|degre|degrea|degreee
0079|spring|sprng|springg|spirng
0080|summer|sumer|summr|sommer
0081|autumn|autum|autmn|autunm
0082|winter|wintter|winer|wintre
0083|animal|animall|anamal|anmial
0084|dog|dogg|dawg|doog
0085|cat|catt|kat|caat
0086|horse|hores|horce|horsse
0087|cow|cou|cowe|coww
0088|pig|pigg|pyg|piig
0090|bird|burd|birdd|brid
0092|tree|tre|treee|trea
0096|flower|flowar|flouer|flowr
0097|flowers|flowrs|flouers|flowars
0098|grass|gras|grasss|grars
0099|theatre|theatrre|thearte|theatere
0100|cinema|cinemma|sinema|cineama
0101|university|univeristy|universty|universety
0113|museum|musuem|musium|museeum
0114|supermarket|supermarkit|supermaket|supermarcket
0115|railway|railwai|raleway|railwy
0120|countryside|contryside|countrside|countrysyde
0121|world|wurld|worlld|wrold
0122|room|roomm|rume|rhoom
0130|holidays|holidaze|hollidays|holydays
0136|shop|shopp|shap|shoppp
0142|bakery|bakerry|bakary|backery
0144|library|libary|librery|liberry
0145|nursery|nurcery|nursary|nurserey
0159|car park|car parc|carr park|car parck
0160|playground|playgroud|plaground|playgrownd
0165|airport|airpot|aeroport|airportt
0170|tram|trame|tramm|traam
0171|taxi|taksi|taxxi|taxie
0178|tourist|turist|tourrist|touriest
0184|trip|tripp|trep|triip
0192|postcard|postcrad|postcad|poastcard
0193|departure|departur|depature|departer
0197|till|tiil|tilll|tyll
0253|hen|henn|hene|hhen
0300|capital|capitle|capitall|capitel
0303|stop|stopp|stap|stoop
0304|underground|undergroud|undergrund|undergroudn
0305|track|trak|tracc|trackk
0323|department store|departmant store|department stor|depratment store
0325|zoo|zooo|zou|zuu
0331|season|seeson|seasen|seasson
0481|city map|city mapp|citty map|city mep
0482|house number|house numer|hous number|housse number
0508|bus stop|bus stopp|buss stop|bus stap"""
S="""0001-S1|We live in a big {city}.
0001-S2|The {city} has a station and a school.
0002-S1|This is a lovely {place} to read.
0002-S2|The police are already at the {place} of the accident.
0004-S1|My grandad lives in a small {village}.
0004-S2|There is only one church in the {village}.
0005-S1|My friend lives on this {street}.
0005-S2|The {street} in front of the house is very noisy.
0006-S1|The {road} to Split runs along the sea.
0006-S2|Lots of cars drive on the {road} between the villages.
0007-S1|We walk along the {path} through the forest.
0007-S2|The {path} to the lake is not far.
0008-S1|There is an old church on the big {square}.
0008-S2|We are meeting at the {square} in the town centre.
0009-S1|We buy bread at the {shop} on the corner.
0009-S2|The {shop} opens at nine and closes at seven.
0010-S1|I get my money from the {bank}.
0010-S2|The account at the {bank} costs nothing.
0011-S1|I am going to the {post office} to buy stamps.
0011-S2|The {post office} is right next to the bank and closes at six.
0012-S1|The {post} comes every morning at ten o'clock.
0012-S2|The postman brings the {post} to every house.
0013-S1|The children go to the {school} every morning.
0013-S2|In the {school} we learn to read and write.
0014-S1|On Sunday we go to the {church}.
0014-S2|The {church} has a tall tower and big bells.
0015-S1|At the weekend we go for a walk in the {park}.
0015-S2|Lots of children are playing on the grass in the {park}.
0016-S1|We are sleeping in a nice {hotel} by the sea.
0016-S2|The {hotel} has a room free for two people.
0017-S1|My mother works in a small {office}.
0017-S2|There is a computer and a phone in the {office}.
0018-S1|Please call the {police} at once!
0018-S2|The thief is being searched for by the {police} all over the city.
0020-S1|The {exit} is on the left next to the stairs.
0020-S2|Where is the {exit} here?
0022-S1|The hotel is right in the {centre}.
0022-S2|There are many old houses in the {centre} of the city.
0024-S1|Germany is a big {country} in Europe.
0024-S2|Which {country} would you like to visit on holiday?
0026-S1|We lie on the {beach} all day.
0026-S2|The children are building a sandcastle on the {beach}.
0027-S1|The train leaves from the {station} in town.
0027-S2|We are waiting at the {station} for our friends.
0031-S1|My dad drives to work in the {car} every day.
0031-S2|The {car} has four wheels and an engine.
0032-S1|I take the {bus} to school every morning.
0032-S2|The {bus} is full and many people are standing.
0033-S1|The {train} to Vienna leaves at eight o'clock.
0033-S2|We prefer to take the {train} rather than the plane.
0034-S1|I go to school on my {bicycle}.
0034-S2|The {bicycle} has two wheels and a bell.
0035-S1|The {plane} lands in Vienna in an hour.
0035-S2|We are flying to Spain on the {plane}.
0036-S1|The big {ship} is slowly leaving the harbour.
0036-S2|We are taking the {ship} to the island.
0039-S1|I am buying a {ticket} to Berlin.
0039-S2|The {ticket} costs only five euros.
0041-S1|The {journey} to Italy takes two days.
0041-S2|We are going on a long {journey} in the summer.
0042-S1|My {holiday} starts on Monday.
0042-S2|After the {holiday} I go back to working in the office.
0043-S1|The {arrival} of the train is at ten o'clock.
0043-S2|We are waiting for the {arrival} of our guests.
0050-S1|It is only two {kilometres} to the station.|P
0050-S2|The village is three {kilometres} from here.|P
0056-S1|On holiday we enjoy the beautiful {nature} in the mountains.
0056-S2|The {nature} around here is especially beautiful in spring.
0057-S1|In summer we climb a high {mountain}.
0057-S2|The {mountain} is covered in snow in winter.
0061-S1|We go mushroom picking in the {forest}.
0061-S2|Many tall trees grow in the {forest}.
0063-S1|In summer the children swim in the {river}.
0063-S2|The {river} flows right through the town.
0064-S1|In summer we like swimming in the {lake}.
0064-S2|The {lake} is deep and the water is cold.
0065-S1|On holiday we swim in the {sea} every day.
0065-S2|The {sea} is calm and blue today.
0066-S1|We are taking the ship to a small {island}.
0066-S2|There are no cars on the {island}.
0067-S1|We are lying on the beach in the warm {sun}.
0067-S2|The {sun} rises in the east and sets in the west.
0068-S1|Tonight the {moon} is bright and full.
0068-S2|In the evening the {moon} rises over the mountains.
0072-S1|The {weather} is nice today, so we are going swimming.
0072-S2|What will the {weather} be like in Zagreb tomorrow?
0073-S1|I have no {time} left, the train is about to leave.
0073-S2|I need a lot of {time} and peace to read.
0074-S1|There is a lot of {rain} and strong wind today.
0074-S2|The {rain} is falling on the street all day.
0075-S1|There is a lot of {snow} here in winter.
0075-S2|The children like playing in the {snow}.
0076-S1|A strong {wind} is blowing from the sea today.
0076-S2|The {wind} is cold, I need a jacket.
0077-S1|There is a dark {cloud} in the sky.
0077-S2|A big {cloud} is now covering the sun.
0078-S1|It is only ten {degrees} outside today.|P
0078-S2|In summer it is often over thirty {degrees}.|P
0079-S1|Every {spring} the flowers in the park bloom.
0079-S2|The {spring} is my favourite season.
0080-S1|Every {summer} we go to the seaside.
0080-S2|The {summer} is hot and the days are long.
0081-S1|Every {autumn} the colourful leaves fall from the trees.
0081-S2|The {autumn} is cool and often rainy.
0082-S1|Every {winter} there is lots of snow on the mountains.
0082-S2|The {winter} is cold and the nights are long.
0083-S1|The {animal} at the zoo eats grass.
0083-S2|The farmer feeds every {animal} on the farm.
0084-S1|I go for a walk with the {dog} every evening.
0084-S2|The {dog} barks loudly when someone rings the bell.
0085-S1|The {cat} sleeps on the sofa all day.
0085-S2|My {cat} is catching a mouse in the garden.
0086-S1|The {horse} is running fast across the meadow.
0086-S2|The girl likes riding the {horse}.
0087-S1|The {cow} gives lots of milk every day.
0087-S2|A {cow} is standing in the meadow eating grass.
0088-S1|The {pig} likes rolling in the mud.
0088-S2|A fat {pig} lives on the farm.
0090-S1|A small {bird} is singing in the tree.
0090-S2|The {bird} is flying over the lake with its wings.
0092-S1|There is a big {tree} in the garden.
0092-S2|The cat is climbing the {tree}.
0096-S1|I am giving my mother a red {flower}.
0096-S2|The {flower} in the garden smells very good.
0097-S1|There are beautiful {flowers} in a vase on the table.|P
0097-S2|In spring I like buying fresh {flowers}.|P
0098-S1|The children are sitting in the {grass} eating ice cream.
0098-S2|The cow is eating fresh {grass} in the meadow.
0099-S1|Tonight we are going to the {theatre}.
0099-S2|At the {theatre} we are watching a play with many actors.
0100-S1|On Saturday we are going to the {cinema} to see a film.
0100-S2|At the {cinema} there is a new film on today.
0101-S1|My sister studies medicine at the {university}.
0101-S2|The {university} has many students from all over Europe.
0113-S1|On Sunday we are visiting the {museum} in the old town.
0113-S2|Old pictures hang on the walls in the {museum}.
0114-S1|I buy milk and bread at the {supermarket}.
0114-S2|The {supermarket} on the corner is open late.
0115-S1|We would rather use the {railway} than the car.
0115-S2|The {railway} is fast and runs every hour.
0120-S1|My grandparents live in the {countryside}.
0120-S2|It is quieter in the {countryside} than in the city.
0121-S1|He likes travelling around the whole {world}.
0121-S2|More than eight billion people live in the {world}.
0122-S1|There is still a free {place} in the car for you.
0122-S2|There is not enough {room} in the boot for all the bags.
0130-S1|The {holidays} start next week and last a long time.|P
0130-S2|In the {holidays} we are going to my grandma's.|P
0136-S1|We buy bread at the {shop} on the corner.
0136-S2|The {shop} is closed on Sunday.
0142-S1|We buy the bread at the {bakery}.
0142-S2|The {bakery} smells of fresh bread in the morning.
0144-S1|I borrow a book from the {library}.
0144-S2|It is quiet in the {library}, and everyone is reading.
0145-S1|The little boy goes to the {nursery} every morning.
0145-S2|The children play and sing at the {nursery}.
0159-S1|We are parking the car in the {car park} in front of the hotel.
0159-S2|Lots of cars are standing in rows in the {car park}.
0160-S1|The children are playing with the ball in the {playground}.
0160-S2|There is a slide and a swing in the {playground}.
0165-S1|We are taking a taxi to the {airport}.
0165-S2|The plane lands on time at the {airport}.
0170-S1|I take the {tram} into the centre.
0170-S2|The {tram} stops at every stop.
0171-S1|We call the {taxi} and go to the station.
0171-S2|The {taxi} is waiting outside the hotel for the guests.
0178-S1|The {tourist} is photographing the old church.
0178-S2|A {tourist} asks us the way to the beach.
0184-S1|On Saturday we are going on a {trip} to the lake.
0184-S2|The {trip} was nice but a bit long.
0192-S1|I will send you a {postcard} from my holiday.
0192-S2|There is a picture of the sea on the {postcard}.
0193-S1|The {departure} of the train is at eight o'clock.
0193-S2|Please be on time for the {departure} of the bus.
0197-S1|I pay at the {till} with my card.
0197-S2|Lots of people are standing in a line at the {till}.
0253-S1|The {hen} lays an egg every morning.
0253-S2|A {hen} is running around in the farmyard.
0300-S1|Zagreb is the {capital} of Croatia.
0300-S2|Many people live in the {capital}.
0303-S1|We are waiting at the {stop} for the tram.
0303-S2|The {stop} is right next to the park.
0304-S1|I take the {underground} to work.
0304-S2|The {underground} runs under the ground.
0305-S1|The train departs from {track} three.
0305-S2|The train is entering the station on the {track}.
0323-S1|There are clothes, shoes and toys in the {department store}.
0323-S2|The {department store} has five floors and an escalator.
0325-S1|At the weekend we visit the {zoo} and see monkeys.
0325-S2|There are lions and elephants in the {zoo}.
0331-S1|Summer is my favourite {season}.
0331-S2|Every {season} has its own colour and its own weather.
0481-S1|We are looking for the street on the {city map}.
0481-S2|The {city map} shows all the streets and squares in the town.
0482-S1|What is your {house number}, please?
0482-S2|The {house number} is next to the door: twelve.
0508-S1|I am waiting at the {bus stop} for the bus.
0508-S2|The {bus stop} is right in front of the school."""
Wd={l.split('|')[0]:l.split('|')[1:] for l in W.split('\n')}
Sd={}
for l in S.split('\n'):
    p=l.split('|'); Sd['W-07-'+p[0]]=(p[1],len(p)>2)
out=[];nw=ns=0
for line in io.open(D+'S_07_A1_1_de.tsv',encoding='utf-8').read().split('\n'):
    if not line.strip(): continue
    f=line.split('\t')
    if f[0]=='W':
        d=Wd[f[1][5:]]
        out.append('\t'.join(['W',f[1],d[0],'|'.join(d[1:4])])); nw+=1
    else:
        sent,pl=Sd[f[1]]
        assert '{' in sent
        ds=[]
        for x in f[4].split('|'):
            c=x.split(':')[0]
            ds.append(c+':'+(plur if pl else sing)[c[5:]])
        out.append('\t'.join(['S',f[1],f[2],sent,'|'.join(ds)])); ns+=1
io.open(D+'S_07_A1_1_en.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(nw,ns)
