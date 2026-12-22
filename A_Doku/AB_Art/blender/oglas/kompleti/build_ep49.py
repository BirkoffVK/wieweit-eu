# build_ep49.py (22. 12. 2026.) - natpisi za EP49 "Brzina ili rijetkost"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje u jednom redu, pa dva mjesta jedno ispod drugog: najbrži odgovor (bus) i najrjeđi (raketa). Dok odgovora nema, na
# mjestu stoji traka: "Tko će dalje?" pa "Ona još razmišlja ...". Pitanje: baza, izdanje 04, 02.06.30; obje brojke vrijede za isti put (~497 km).
# Mijenja se samo TEKST; 3D se ne renderira ponovno.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(pitanje="Navedi državu u Europi.", tko="Tko će stići dalje?", ceka="Ona još razmišlja ...", brzo=("Najbrži odgovor", "Njemačka", "Bus", "+29 km"), rijetko=("Najrjeđi odgovor", "San Marino", "Raketa!", "+87 km"),
        naslov="Ne pobjeđuje najbrži, nego najrjeđi!", podnaslov="3 besplatne vožnje svaki dan"),
    "de": dict(pitanje="Nenne ein Land in Europa.", tko="Wer kommt weiter?", ceka="Sie überlegt noch ...", brzo=("Schnellste Antwort", "Deutschland", "Bus", "+29 km"), rijetko=("Seltenste Antwort", "San Marino", "Rakete!", "+87 km"),
        naslov="Seltene Antwort schlägt schnelle!", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "az": dict(pitanje="Avropada bir ölkənin adını çək.", tko="Kim daha uzağa gedəcək?", ceka="O hələ düşünür...", brzo=("Ən sürətli cavab", "Almaniya", "Avtobus", "+29 km"), rijetko=("Ən nadir cavab", "San-Marino", "Raket!", "+87 km"),
        naslov="Nadir cavab sürətlini üstələyir!", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(pitanje="Назови държава в Европа.", tko="Кой ще стигне по-далеч?", ceka="Тя още мисли...", brzo=("Най-бърз отговор", "Германия", "Автобус", "+29 km"), rijetko=("Най-рядък отговор", "Сан Марино", "Ракета!", "+87 km"),
        naslov="Редкият отговор бие бързия!", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(pitanje="Navedi državu u Evropi.", tko="Ko će stići dalje?", ceka="Ona još razmišlja...", brzo=("Najbrži odgovor", "Njemačka", "Autobus", "+29 km"), rijetko=("Najrjeđi odgovor", "San Marino", "Raketa!", "+87 km"),
        naslov="Ne pobjeđuje najbrži, nego najrjeđi!", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(pitanje="Digues un país d’Europa.", tko="Qui arribarà més lluny?", ceka="Ella encara s’ho pensa...", brzo=("Resposta més ràpida", "Alemanya", "Autobús", "+29 km"), rijetko=("Resposta més rara", "San Marino", "Coet!", "+87 km"),
        naslov="La més rara guanya la més ràpida!", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(pitanje="Jmenuj stát v Evropě.", tko="Kdo dojede dál?", ceka="Ona ještě přemýšlí...", brzo=("Nejrychlejší odpověď", "Německo", "Autobus", "+29 km"), rijetko=("Nejvzácnější odpověď", "San Marino", "Raketa!", "+87 km"),
        naslov="Vzácná odpověď poráží rychlou!", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(pitanje="Nævn et land i Europa.", tko="Hvem når længst?", ceka="Hun tænker stadig...", brzo=("Hurtigste svar", "Tyskland", "Bus", "+29 km"), rijetko=("Sjældneste svar", "San Marino", "Raket!", "+87 km"),
        naslov="Det sjældne slår det hurtige!", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(pitanje="Nenne ein Land in Europa.", tko="Wer kommt weiter?", ceka="Sie überlegt noch ...", brzo=("Schnellste Antwort", "Deutschland", "Bus", "+29 km"), rijetko=("Seltenste Antwort", "San Marino", "Rakete!", "+87 km"),
        naslov="Seltene Antwort schlägt schnelle!", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(pitanje="Ανέφερε μια χώρα στην Ευρώπη.", tko="Ποιος θα φτάσει πιο μακριά;", ceka="Εκείνη ακόμα σκέφτεται...", brzo=("Πιο γρήγορη απάντηση", "Γερμανία", "Λεωφορείο", "+29 km"), rijetko=("Πιο σπάνια απάντηση", "Άγιος Μαρίνος", "Ρουκέτα!", "+87 km"),
        naslov="Η σπάνια νικά τη γρήγορη!", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(pitanje="Name a country in Europe.", tko="Who will get further?", ceka="She’s still thinking...", brzo=("Fastest answer", "Germany", "Bus", "+29 km"), rijetko=("Rarest answer", "San Marino", "Rocket!", "+87 km"),
        naslov="Rare beats fast!", podnaslov="3 free rides every day"),
    "es": dict(pitanje="Nombra un país de Europa.", tko="¿Quién llegará más lejos?", ceka="Ella todavía lo piensa...", brzo=("Respuesta más rápida", "Alemania", "Autobús", "+29 km"), rijetko=("Respuesta más rara", "San Marino", "¡Cohete!", "+87 km"),
        naslov="¡La más rara gana a la más rápida!", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(pitanje="Nombrá un país de Europa.", tko="¿Quién llegará más lejos?", ceka="Ella todavía lo está pensando...", brzo=("Respuesta más rápida", "Alemania", "Colectivo", "+29 km"), rijetko=("Respuesta más rara", "San Marino", "¡Cohete!", "+87 km"),
        naslov="¡La más rara le gana a la más rápida!", podnaslov="3 viajes gratis por día"),
    "et": dict(pitanje="Nimeta riik Euroopas.", tko="Kes jõuab kaugemale?", ceka="Tema veel mõtleb...", brzo=("Kiireim vastus", "Saksamaa", "Buss", "+29 km"), rijetko=("Haruldaseim vastus", "San Marino", "Rakett!", "+87 km"),
        naslov="Ei võida kiireim, vaid haruldaseim!", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(pitanje="Mainitse Euroopan maa.", tko="Kuka pääsee pidemmälle?", ceka="Hän miettii vielä...", brzo=("Nopein vastaus", "Saksa", "Bussi", "+29 km"), rijetko=("Harvinaisin vastaus", "San Marino", "Raketti!", "+87 km"),
        naslov="Nopein ei voita, vaan harvinaisin!", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(pitanje="Cite un pays d’Europe.", tko="Qui ira le plus loin ?", ceka="Elle réfléchit encore...", brzo=("Réponse la plus rapide", "Allemagne", "Bus", "+29 km"), rijetko=("Réponse la plus rare", "Saint-Marin", "Fusée !", "+87 km"),
        naslov="La plus rare bat la plus rapide !", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(pitanje="Ainmnigh tír san Eoraip.", tko="Cé a rachaidh níos faide?", ceka="Tá sí fós ag smaoineamh...", brzo=("An freagra is tapúla", "An Ghearmáin", "Bus", "+29 km"), rijetko=("An freagra is annaimhe", "San Mairíne", "Roicéad!", "+87 km"),
        naslov="Buann an t-annamh ar an tapa!", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(pitanje="Nevezz egy európai országot.", tko="Ki jut messzebbre?", ceka="A lány még gondolkodik...", brzo=("Leggyorsabb válasz", "Németország", "Busz", "+29 km"), rijetko=("Legritkább válasz", "San Marino", "Rakéta!", "+87 km"),
        naslov="A ritka legyőzi a gyorsat!", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(pitanje="Նշիր մի երկիր Եվրոպայում։", tko="Ո՞վ ավելի հեռու կհասնի", ceka="Նա դեռ մտածում է...", brzo=("Ամենաարագ պատասխանը", "Գերմանիա", "Ավտոբուս", "+29 km"), rijetko=("Ամենահազվադեպ պատասխանը", "Սան Մարինո", "Հրթիռ", "+87 km"),
        naslov="Հաղթում է ոչ թե արագը, այլ հազվադեպը", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(pitanje="Nefndu land í Evrópu.", tko="Hver kemst lengra?", ceka="Hún er enn að hugsa...", brzo=("Fljótasta svarið", "Þýskaland", "Strætó", "+29 km"), rijetko=("Sjaldgæfasta svarið", "San Marínó", "Eldflaug!", "+87 km"),
        naslov="Sjaldgæft svar sigrar hratt svar!", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(pitanje="Cita un paese in Europa.", tko="Chi arriverà più lontano?", ceka="Lei sta ancora pensando...", brzo=("Risposta più veloce", "Germania", "Autobus", "+29 km"), rijetko=("Risposta più rara", "Liechtenstein", "Razzo!", "+87 km"),
        naslov="Non vince la più veloce, ma la più rara!", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(pitanje="დაასახელე ქვეყანა ევროპაში.", tko="ვინ წავა უფრო შორს?", ceka="ის ჯერ კიდევ ფიქრობს...", brzo=("უსწრაფესი პასუხი", "გერმანია", "ავტობუსი", "+29 km"), rijetko=("უიშვიათესი პასუხი", "სან-მარინო", "რაკეტა!", "+87 km"),
        naslov="იშვიათი ამარცხებს სწრაფს!", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(pitanje="Nomina civitatem Europaeam.", tko="Quis longius perveniet?", ceka="Illa adhuc cogitat...", brzo=("Responsum celerrimum", "Germania", "Laophorium", "+29 km"), rijetko=("Responsum rarissimum", "Sanctus Marinus", "Rocheta!", "+87 km"),
        naslov="Rarum celere vincit!", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(pitanje="Nenn e Land an Europa.", tko="Wie kënnt méi wäit?", ceka="Hatt iwwerleet nach...", brzo=("Déi schnellst Äntwert", "Däitschland", "Bus", "+29 km"), rijetko=("Déi rarst Äntwert", "San Marino", "Rakéit!", "+87 km"),
        naslov="Déi rar Äntwert schléit déi séier!", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(pitanje="Įvardyk valstybę Europoje.", tko="Kas nukeliaus toliau?", ceka="Ji dar galvoja...", brzo=("Greičiausias atsakymas", "Vokietija", "Autobusas", "+29 km"), rijetko=("Rečiausias atsakymas", "San Marinas", "Raketa!", "+87 km"),
        naslov="Laimi ne greičiausias, o rečiausias!", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(pitanje="Nosauc valsti Eiropā.", tko="Kurš tiks tālāk?", ceka="Viņa vēl domā...", brzo=("Ātrākā atbilde", "Vācija", "Autobuss", "+29 km"), rijetko=("Retākā atbilde", "Sanmarīno", "Raķete!", "+87 km"),
        naslov="Uzvar nevis ātrākā, bet retākā!", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(pitanje="Наведи држава во Европа.", tko="Кој ќе стигне подалеку?", ceka="Таа сѐ уште размислува...", brzo=("Најбрз одговор", "Германија", "Автобус", "+29 km"), rijetko=("Најредок одговор", "Сан Марино", "Ракета!", "+87 km"),
        naslov="Не победува најбрзиот, туку најреткиот!", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(pitanje="Semmi pajjiż fl-Ewropa.", tko="Min se jasal l-iktar ’il bogħod?", ceka="Hi għadha taħseb...", brzo=("Ir-risposta l-iktar mgħaġġla", "Ġermanja", "Karozza tal-linja", "+29 km"), rijetko=("Ir-risposta l-iktar rari", "San Marino", "Rokit!", "+87 km"),
        naslov="Ir-rari jirbaħ fuq il-mgħaġġel!", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(pitanje="Nevn et land i Europa.", tko="Hvem kommer lengst?", ceka="Hun tenker fortsatt...", brzo=("Raskeste svar", "Tyskland", "Buss", "+29 km"), rijetko=("Sjeldneste svar", "San Marino", "Rakett!", "+87 km"),
        naslov="Det sjeldne slår det raske!", podnaslov="3 gratis turer hver dag"),
    "nl": dict(pitanje="Noem een land in Europa.", tko="Wie komt het verst?", ceka="Zij denkt nog na...", brzo=("Snelste antwoord", "Duitsland", "Bus", "+29 km"), rijetko=("Zeldzaamste antwoord", "San Marino", "Raket!", "+87 km"),
        naslov="Zeldzaam wint van snel!", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(pitanje="Wymień państwo w Europie.", tko="Kto dojedzie dalej?", ceka="Ona jeszcze myśli...", brzo=("Najszybsza odpowiedź", "Niemcy", "Autobus", "+29 km"), rijetko=("Najrzadsza odpowiedź", "San Marino", "Rakieta!", "+87 km"),
        naslov="Rzadka odpowiedź bije szybką!", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(pitanje="Cite um país da Europa.", tko="Quem vai chegar mais longe?", ceka="Ela ainda está pensando...", brzo=("Resposta mais rápida", "Alemanha", "Ônibus", "+29 km"), rijetko=("Resposta mais rara", "San Marino", "Foguete!", "+87 km"),
        naslov="A mais rara vence a mais rápida!", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(pitanje="Nomeia um país da Europa.", tko="Quem vai chegar mais longe?", ceka="Ela ainda está a pensar...", brzo=("Resposta mais rápida", "Alemanha", "Autocarro", "+29 km"), rijetko=("Resposta mais rara", "São Marinho", "Foguete!", "+87 km"),
        naslov="A mais rara vence a mais rápida!", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(pitanje="Numește o țară din Europa.", tko="Cine ajunge mai departe?", ceka="Ea încă se gândește...", brzo=("Cel mai rapid răspuns", "Germania", "Autobuz", "+29 km"), rijetko=("Cel mai rar răspuns", "San Marino", "Rachetă!", "+87 km"),
        naslov="Răspunsul rar îl bate pe cel rapid!", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(pitanje="Назови страну Европы.", tko="Кто доедет дальше?", ceka="Она ещё думает...", brzo=("Самый быстрый ответ", "Германия", "Автобус", "+29 km"), rijetko=("Самый редкий ответ", "Сан-Марино", "Ракета!", "+87 km"),
        naslov="Побеждает не быстрый, а редкий!", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(pitanje="Uveď krajinu v Európe.", tko="Kto sa dostane ďalej?", ceka="Ona ešte premýšľa...", brzo=("Najrýchlejšia odpoveď", "Nemecko", "Autobus", "+29 km"), rijetko=("Najvzácnejšia odpoveď", "San Maríno", "Raketa!", "+87 km"),
        naslov="Vzácna odpoveď porazí rýchlu!", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(pitanje="Navedi državo v Evropi.", tko="Kdo bo prišel dlje?", ceka="Ona še razmišlja...", brzo=("Najhitrejši odgovor", "Nemčija", "Avtobus", "+29 km"), rijetko=("Najredkejši odgovor", "San Marino", "Raketa!", "+87 km"),
        naslov="Ne zmaga najhitrejši, ampak najredkejši!", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(pitanje="Përmend një vend në Evropë.", tko="Kush do të shkojë më larg?", ceka="Ajo ende po mendohet...", brzo=("Përgjigjja më e shpejtë", "Gjermania", "Autobus", "+29 km"), rijetko=("Përgjigjja më e rrallë", "San Marino", "Raketë!", "+87 km"),
        naslov="Nuk fiton më e shpejta, por më e rralla!", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(pitanje="Navedi državu u Evropi.", tko="Ko će stići dalje?", ceka="Ona još razmišlja...", brzo=("Najbrži odgovor", "Nemačka", "Autobus", "+29 km"), rijetko=("Najređi odgovor", "San Marino", "Raketa!", "+87 km"),
        naslov="Ne pobeđuje najbrži, nego najređi!", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(pitanje="Navedi državu u Evropi.", tko="Ko će stići dalje?", ceka="Ona još razmišlja...", brzo=("Najbrži odgovor", "Njemačka", "Autobus", "+29 km"), rijetko=("Najrjeđi odgovor", "San Marino", "Raketa!", "+87 km"),
        naslov="Ne pobjeđuje najbrži, nego najrjeđi!", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(pitanje="Nämn ett land i Europa.", tko="Vem kommer längst?", ceka="Hon tänker fortfarande...", brzo=("Snabbaste svaret", "Tyskland", "Buss", "+29 km"), rijetko=("Ovanligaste svaret", "San Marino", "Raket!", "+87 km"),
        naslov="Det ovanliga slår det snabba!", podnaslov="3 gratis resor varje dag"),
    "tr": dict(pitanje="Avrupa’da bir ülke söyle.", tko="Kim daha uzağa gidecek?", ceka="O hâlâ düşünüyor...", brzo=("En hızlı cevap", "Almanya", "Otobüs", "+29 km"), rijetko=("En nadir cevap", "San Marino", "Roket!", "+87 km"),
        naslov="Nadir cevap hızlıyı yener!", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(pitanje="Назви країну Європи.", tko="Хто доїде далі?", ceka="Вона ще думає...", brzo=("Найшвидша відповідь", "Німеччина", "Автобус", "+29 km"), rijetko=("Найрідша відповідь", "Сан-Марино", "Ракета!", "+87 km"),
        naslov="Перемагає не найшвидша, а найрідша!", podnaslov="3 безкоштовні поїздки щодня"),
}
BRZO, RIJETKO, KRAJ_KARTICA, HK = 44, 204, 306, 206                      # sličice 3D videa (24/s); visina kartice
sek = lambda f: (f - 1) / ON.FPS


def kartica(K, T, vozilo, jak):
    oz, od, na, km = T; h = HK; im = K.ploca(980, h, 38, ON.BIJELA, ON.ZUTA if jak else ON.SIVA, 12 if jak else 6); d = K.D.Draw(im); x = 226
    ic = K.vozilo(vozilo, 160); im.alpha_composite(ic, (36 + (160 - ic.width) // 2, (h - ic.height) // 2)); w = int(K.sirina(oz, 700, 34)) + 44
    im.alpha_composite(K.ploca(w, 52, 26, ON.ZUTA if jak else ON.SIVA), (x, 24)); K.pisi(d, x + w / 2, 62, oz, 700, 34, "#111111" if jak else "#FFFFFF", "m")
    v = 86 if jak else 72; K.pisi(d, 940, 150, km, 700, v, ON.ZELENA if jak else ON.TAMNA, "r"); sl = 940 - K.sirina(km, 700, v) - 30 - x
    K.pisi(d, x, 134, od, 700, K.stane(od, 700, 68, sl), ON.TAMNA); K.pisi(d, x, 182, na, 500, 42, ON.PLAVA); return im


def trak(K, t): p = K.ploca(980, HK, 38, ON.PLAVA); K.pisi(K.D.Draw(p), 490, HK / 2 + 20, t, 700, K.stane(t, 700, 58, 860), "#FFFFFF", "m"); return p


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 30
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 12
    p = K.pitanje(T["pitanje"]); L.append((p, W / 2, y + p.height / 2, -0.5, kraj, True)); y += p.height + 12
    L.append((trak(K, T["tko"]), W / 2, y + HK / 2, -0.5, sek(BRZO), True)); L.append((kartica(K, T["brzo"], "bus", False), W / 2, y + HK / 2, sek(BRZO), kraj, True)); y += HK + 12
    L.append((trak(K, T["ceka"]), W / 2, y + HK / 2, sek(BRZO + 24), sek(RIJETKO), True)); L.append((kartica(K, T["rijetko"], "rakete", True), W / 2, y + HK / 2, sek(RIJETKO), kraj, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + HK, 40 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP49", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
