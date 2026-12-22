# build_ep48.py (22. 12. 2026.) - natpisi za EP48 "Pobjegao im bus"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje, ispod traka s pravilom, pa rezultat (raketa) kad pogode; kad bus ode, umjesto pitanja dosjetka "Bus? Otišao bez njih!".
# Pitanje i odgovor: baza, izdanje 03, 05.04.05 (Muzej Van Gogha = raketa). Mijenja se samo TEKST; 3D se ne renderira ponovno.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(pitanje="Navedi svjetski poznati muzej u Europi.", pravilo="Što rjeđi odgovor, to dalje stigneš.", oznaka="Super rijetko!", odgovor="Muzej Van Gogha", naziv="Raketa!", km="+87 km", otisao="A bus? Otišao bez njih!",
        naslov="Pazi da ne propustiš stanicu!", podnaslov="3 besplatne vožnje svaki dan"),
    "de": dict(pitanje="Nenne ein weltbekanntes Museum in Europa.", pravilo="Je seltener die Antwort, desto weiter kommst du.", oznaka="Superselten!", odgovor="Van Gogh Museum", naziv="Rakete!", km="+87 km", otisao="Und der Bus? Ohne sie weg!",
        naslov="Verpass deine Haltestelle nicht!", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "az": dict(pitanje="Avropada dünyaca məşhur bir muzeyin adını çək.", pravilo="Cavab nə qədər nadirdirsə, bir o qədər uzağa gedirsən.", oznaka="Super nadir!", odgovor="Van Qoq muzeyi", naziv="Raket!", km="+87 km", otisao="Bəs avtobus? Onlarsız getdi!",
        naslov="Dayanacağını qaçırma!", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(pitanje="Назови световноизвестен музей в Европа.", pravilo="Колкото по-рядък е отговорът, толкова по-далеч стигаш.", oznaka="Супер рядко!", odgovor="Музей Ван Гог", naziv="Ракета!", km="+87 km", otisao="А автобусът? Тръгна без тях!",
        naslov="Внимавай да не изпуснеш спирката!", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(pitanje="Navedi svjetski poznati muzej u Evropi.", pravilo="Što rjeđi odgovor, to dalje stigneš.", oznaka="Super rijetko!", odgovor="Muzej Van Gogha", naziv="Raketa!", km="+87 km", otisao="A autobus? Otišao bez njih!",
        naslov="Pazi da ne propustiš stanicu!", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(pitanje="Digues un museu d’Europa famós arreu del món.", pravilo="Com més rara és la resposta, més lluny arribes.", oznaka="Superrara!", odgovor="Museu Van Gogh", naziv="Coet!", km="+87 km", otisao="I l’autobús? Ha marxat sense ells!",
        naslov="Compte, no et passis de parada!", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(pitanje="Uveď světově proslulé muzeum v Evropě.", pravilo="Čím vzácnější odpověď, tím dál se dostaneš.", oznaka="Supervzácná!", odgovor="Van Goghovo muzeum", naziv="Raketa!", km="+87 km", otisao="A autobus? Odjel bez nich!",
        naslov="Pozor, ať nepřejedeš zastávku!", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(pitanje="Nævn et verdensberømt museum i Europa.", pravilo="Jo sjældnere svar, desto længere kommer du.", oznaka="Supersjældent!", odgovor="Van Gogh-museet", naziv="Raket!", km="+87 km", otisao="Og bussen? Kørt uden dem!",
        naslov="Pas på ikke at misse dit stop!", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(pitanje="Nenne ein weltbekanntes Museum in Europa.", pravilo="Je seltener die Antwort, desto weiter kommst du.", oznaka="Superselten!", odgovor="Van Gogh Museum", naziv="Rakete!", km="+87 km", otisao="Und der Bus? Ohne sie weg!",
        naslov="Verpass deine Haltestelle nicht!", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(pitanje="Ονόμασε ένα παγκοσμίως διάσημο μουσείο στην Ευρώπη.", pravilo="Όσο πιο σπάνια η απάντηση, τόσο πιο μακριά φτάνεις.", oznaka="Σούπερ σπάνια!", odgovor="Μουσείο Βαν Γκογκ", naziv="Ρουκέτα!", km="+87 km", otisao="Και το λεωφορείο; Έφυγε χωρίς αυτούς!",
        naslov="Πρόσεχε μη χάσεις τη στάση σου!", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(pitanje="Name a world-famous museum in Europe.", pravilo="The rarer the answer, the further you get.", oznaka="Super rare!", odgovor="Van Gogh Museum", naziv="Rocket!", km="+87 km", otisao="And the bus? Gone without them!",
        naslov="Don’t miss your stop!", podnaslov="3 free rides every day"),
    "es": dict(pitanje="Nombra un museo mundialmente famoso en Europa.", pravilo="Cuanto más rara la respuesta, más lejos llegas.", oznaka="¡Superrara!", odgovor="Museo Van Gogh", naziv="¡Cohete!", km="+87 km", otisao="¿Y el autobús? ¡Se fue sin ellos!",
        naslov="¡Que no se te pase la parada!", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(pitanje="Nombrá un museo mundialmente famoso en Europa.", pravilo="Cuanto más rara la respuesta, más lejos llegás.", oznaka="¡Superrara!", odgovor="Museo Van Gogh", naziv="¡Cohete!", km="+87 km", otisao="¿Y el colectivo? ¡Se fue sin ellos!",
        naslov="¡Que no se te pase la parada!", podnaslov="3 viajes gratis por día"),
    "et": dict(pitanje="Nimeta maailmakuulus muuseum Euroopas.", pravilo="Mida harvem vastus, seda kaugemale jõuad.", oznaka="Üliharuldane!", odgovor="Van Goghi muuseum", naziv="Rakett!", km="+87 km", otisao="Ja buss? Sõitis ilma nendeta!",
        naslov="Vaata, et sa peatust maha ei maga!", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(pitanje="Mainitse maailmankuuluisa museo Euroopassa.", pravilo="Mitä harvinaisempi vastaus, sitä pidemmälle pääset.", oznaka="Superharvinainen!", odgovor="Van Goghin museo", naziv="Raketti!", km="+87 km", otisao="Entä bussi? Lähti ilman heitä!",
        naslov="Varo, ettei pysäkki mene ohi!", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(pitanje="Cite un musée mondialement connu en Europe.", pravilo="Plus la réponse est rare, plus tu vas loin.", oznaka="Super rare !", odgovor="Musée Van Gogh", naziv="Fusée !", km="+87 km", otisao="Et le bus ? Parti sans eux !",
        naslov="Attention à ne pas rater ton arrêt !", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(pitanje="Ainmnigh músaem san Eoraip a bhfuil cáil dhomhanda air.", pravilo="Dá annaimhe an freagra, is ea is faide a théann tú.", oznaka="Fíorannamh!", odgovor="Músaem Van Gogh", naziv="Roicéad!", km="+87 km", otisao="Agus an bus? D’imigh sé gan iad!",
        naslov="Ná caill do stad!", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(pitanje="Nevezz meg egy világhírű múzeumot Európában.", pravilo="Minél ritkább a válasz, annál messzebb jutsz.", oznaka="Szuper ritka!", odgovor="Van Gogh Múzeum", naziv="Rakéta!", km="+87 km", otisao="És a busz? Elment nélkülük!",
        naslov="Nehogy túlmenj a megállón!", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(pitanje="Նշիր աշխարհահռչակ թանգարան Եվրոպայում։", pravilo="Որքան հազվագյուտ է պատասխանը, այնքան ավելի հեռու կհասնես։", oznaka="Շատ հազվադեպ", odgovor="Վան Գոխի թանգարան", naziv="Հրթիռ", km="+87 km", otisao="Իսկ ավտոբո՞ւսը։ Գնա՜ց առանց նրանց",
        naslov="Զգույշ, կանգառդ բաց չթողնես", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(pitanje="Nefndu heimsfrægt safn í Evrópu.", pravilo="Því sjaldgæfara svar, því lengra kemstu.", oznaka="Ofursjaldgæft!", odgovor="Van Gogh-safnið", naziv="Eldflaug!", km="+87 km", otisao="Og strætó? Farinn án þeirra!",
        naslov="Ekki missa af stoppistöðinni!", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(pitanje="Cita un museo europeo famoso nel mondo.", pravilo="Più rara la risposta, più lontano arrivi.", oznaka="Super rara!", odgovor="Van Gogh Museum", naziv="Razzo!", km="+87 km", otisao="E l’autobus? Partito senza di loro!",
        naslov="Occhio a non perdere la fermata!", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(pitanje="დაასახელე მსოფლიოში ცნობილი მუზეუმი ევროპაში.", pravilo="რაც უფრო იშვიათია პასუხი, მით უფრო შორს მიდიხარ.", oznaka="ძალიან იშვიათად!", odgovor="ვან გოგის მუზეუმი", naziv="რაკეტა!", km="+87 km", otisao="ავტობუსი? უმათოდ წავიდა!",
        naslov="არ გამოგრჩეს შენი გაჩერება!", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(pitanje="Nomina museum Europae toto orbe notum.", pravilo="Quo rarius responsum, eo longius progrederis.", oznaka="Rarissimum!", odgovor="Museum Van Gogh", naziv="Rocheta!", km="+87 km", otisao="Et laophorium? Sine eis abiit!",
        naslov="Cave ne stationem praetereas!", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(pitanje="Nenn e weltbekannte Musée an Europa.", pravilo="Wat méi rar d’Äntwert, wat méi wäit kënns du.", oznaka="Super rar!", odgovor="Van Gogh Museum", naziv="Rakéit!", km="+87 km", otisao="An de Bus? Fort ouni si!",
        naslov="Verpass deng Haltestell net!", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(pitanje="Nurodyk pasaulyje garsų muziejų Europoje.", pravilo="Kuo retesnis atsakymas, tuo toliau nuvažiuosi.", oznaka="Itin retas!", odgovor="Van Gogo muziejus", naziv="Raketa!", km="+87 km", otisao="O autobusas? Išvažiavo be jų!",
        naslov="Žiūrėk, nepražiopsok stotelės!", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(pitanje="Nosauc pasaulslavenu muzeju Eiropā.", pravilo="Jo retāka atbilde, jo tālāk tiksi.", oznaka="Superreta!", odgovor="Van Goga muzejs", naziv="Raķete!", km="+87 km", otisao="Un autobuss? Aizbrauca bez viņiem!",
        naslov="Nepalaid garām savu pieturu!", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(pitanje="Наведи светски познат музеј во Европа.", pravilo="Колку е поредок одговорот, толку подалеку стигнуваш.", oznaka="Супер ретко!", odgovor="Музеј Ван Гог", naziv="Ракета!", km="+87 km", otisao="А автобусот? Замина без нив!",
        naslov="Внимавај да не ја пропуштиш станицата!", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(pitanje="Semmi mużew famuż fl-Ewropa.", pravilo="Iktar ma t-tweġiba tkun rari, iktar tasal ’il bogħod.", oznaka="Rari ħafna!", odgovor="Mużew Van Gogh", naziv="Rokit!", km="+87 km", otisao="Il-karozza tal-linja? Telqet mingħajrhom!",
        naslov="Titlifx l-istop tiegħek!", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(pitanje="Nevn et verdensberømt museum i Europa.", pravilo="Jo sjeldnere svar, desto lenger kommer du.", oznaka="Supersjeldent!", odgovor="Van Gogh-museet", naziv="Rakett!", km="+87 km", otisao="Og bussen? Kjørte uten dem!",
        naslov="Ikke kjør forbi stoppet ditt!", podnaslov="3 gratis turer hver dag"),
    "nl": dict(pitanje="Noem een wereldberoemd museum in Europa.", pravilo="Hoe zeldzamer het antwoord, hoe verder je komt.", oznaka="Superzeldzaam!", odgovor="Deutsches Museum", naziv="Raket!", km="+87 km", otisao="En de bus? Vertrokken zonder hen!",
        naslov="Let op dat je je halte niet mist!", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(pitanje="Podaj znane na całym świecie muzeum w Europie.", pravilo="Im rzadsza odpowiedź, tym dalej dojedziesz.", oznaka="Super rzadka!", odgovor="Muzeum Van Gogha", naziv="Rakieta!", km="+87 km", otisao="A autobus? Odjechał bez nich!",
        naslov="Uważaj, żeby nie przegapić przystanku!", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(pitanje="Cite um museu mundialmente famoso na Europa.", pravilo="Quanto mais rara a resposta, mais longe você chega.", oznaka="Super-rara!", odgovor="Museu Van Gogh", naziv="Foguete!", km="+87 km", otisao="E o ônibus? Foi embora sem eles!",
        naslov="Cuidado para não perder seu ponto!", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(pitanje="Diz um museu mundialmente famoso na Europa.", pravilo="Quanto mais rara a resposta, mais longe chegas.", oznaka="Super-rara!", odgovor="Museu Van Gogh", naziv="Foguete!", km="+87 km", otisao="E o autocarro? Foi-se sem eles!",
        naslov="Cuidado, não percas a tua paragem!", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(pitanje="Numește un muzeu renumit mondial din Europa.", pravilo="Cu cât răspunsul e mai rar, cu atât ajungi mai departe.", oznaka="Superrar!", odgovor="Muzeul Van Gogh", naziv="Rachetă!", km="+87 km", otisao="Și autobuzul? A plecat fără ei!",
        naslov="Ai grijă să nu-ți ratezi stația!", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(pitanje="Назови всемирно известный музей в Европе.", pravilo="Чем реже ответ, тем дальше ты доедешь.", oznaka="Суперредко!", odgovor="Музей Ван Гога", naziv="Ракета!", km="+87 km", otisao="А автобус? Уехал без них!",
        naslov="Смотри не пропусти остановку!", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(pitanje="Uveď svetovo známe múzeum v Európe.", pravilo="Čím zriedkavejšia odpoveď, tým ďalej sa dostaneš.", oznaka="Supervzácna!", odgovor="Van Goghovo múzeum", naziv="Raketa!", km="+87 km", otisao="A autobus? Odišiel bez nich!",
        naslov="Pozor, nech nezmeškáš zastávku!", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(pitanje="Navedi svetovno znan muzej v Evropi.", pravilo="Čim redkejši je odgovor, tem dlje prideš.", oznaka="Super redko!", odgovor="Van Goghov muzej", naziv="Raketa!", km="+87 km", otisao="Pa avtobus? Odpeljal brez njih!",
        naslov="Pazi, da ne zamudiš postaje!", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(pitanje="Përmend një muze botërisht të njohur në Evropë.", pravilo="Sa më e rrallë përgjigjja, aq më larg shkon.", oznaka="Super e rrallë!", odgovor="Muzeu Van Gogh", naziv="Raketë!", km="+87 km", otisao="Po autobusi? Iku pa ta!",
        naslov="Kujdes mos humbësh stacionin!", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(pitanje="Navedi svetski poznat muzej u Evropi.", pravilo="Što ređi odgovor, to dalje stižeš.", oznaka="Super retko!", odgovor="Muzej Van Goga", naziv="Raketa!", km="+87 km", otisao="A autobus? Otišao bez njih!",
        naslov="Pazi da ne propustiš stanicu!", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(pitanje="Navedi svjetski poznat muzej u Evropi.", pravilo="Što rjeđi odgovor, to dalje stižeš.", oznaka="Super rijetko!", odgovor="Muzej Van Goga", naziv="Raketa!", km="+87 km", otisao="A autobus? Otišao bez njih!",
        naslov="Pazi da ne propustiš stanicu!", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(pitanje="Nämn ett världsberömt museum i Europa.", pravilo="Ju ovanligare svar, desto längre kommer du.", oznaka="Supersällsynt!", odgovor="Van Gogh-museet", naziv="Raket!", km="+87 km", otisao="Och bussen? Åkte utan dem!",
        naslov="Missa inte din hållplats!", podnaslov="3 gratis resor varje dag"),
    "tr": dict(pitanje="Avrupa’da dünyaca ünlü bir müze söyle.", pravilo="Cevap ne kadar nadirse, o kadar uzağa gidersin.", oznaka="Süper nadir!", odgovor="Van Gogh Müzesi", naziv="Roket!", km="+87 km", otisao="Peki otobüs? Onlarsız gitti!",
        naslov="Durağını kaçırma!", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(pitanje="Назви музей світової слави в Європі.", pravilo="Чим рідша відповідь, тим далі заїдеш.", oznaka="Суперрідко!", odgovor="Музей Ван Гога", naziv="Ракета!", km="+87 km", otisao="А автобус? Поїхав без них!",
        naslov="Дивись не проґав зупинку!", podnaslov="3 безкоштовні поїздки щодня"),
}
POGODAK, OTISAO, KRAJ_KARTICA = 86, 232, 306                             # sličice 3D videa (24/s)
sek = lambda f: (f - 1) / ON.FPS


def rezultat(K, T):
    """kao K.rezultat, ali odgovor ima cijelu širinu (dulji nazivi ostaju čitljivi na mobitelu), a kilometri su u redu ispod"""
    im = K.ploca(980, 272, 40, ON.BIJELA, ON.ZUTA, 12); d = K.D.Draw(im); w = int(K.sirina(T["oznaka"], 700, 36)) + 48
    ic = K.vozilo("rakete", 200); im.alpha_composite(ic, (36, (272 - ic.height) // 2)); x = 264
    im.alpha_composite(K.ploca(w, 56, 28, ON.ZUTA), (x, 26)); K.pisi(d, x + w / 2, 67, T["oznaka"], 700, 36, "#111111", "m")
    K.pisi(d, x, 156, T["odgovor"], 700, K.stane(T["odgovor"], 700, 72, 940 - x), ON.TAMNA); K.pisi(d, 940, 238, T["km"], 700, 80, ON.ZELENA, "r")
    K.pisi(d, x, 234, T["naziv"], 500, K.stane(T["naziv"], 500, 50, 940 - x - 40 - K.sirina(T["km"], 700, 80)), ON.PLAVA)
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 34
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 16
    p = K.pitanje(T["pitanje"]); L.append((p, W / 2, y + p.height / 2, -0.5, sek(OTISAO), True))
    b = K.ploca(980, 150, 36, ON.ZUTA); K.pisi(K.D.Draw(b), 490, 98, T["otisao"], 700, K.stane(T["otisao"], 700, 68, 900), "#111111", "m"); L.append((b, W / 2, y + p.height / 2, sek(OTISAO), kraj, True)); y += p.height + 16
    k = K.traka(T["pravilo"]); L.append((k, W / 2, y + k.height / 2, -0.5, sek(POGODAK), True))
    k = rezultat(K, T); L.append((k, W / 2, y + k.height / 2, sek(POGODAK), kraj, True)); y += k.height
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y, 40 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP48", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
