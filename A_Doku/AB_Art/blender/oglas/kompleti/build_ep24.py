# build_ep24.py (22. 12. 2026.) - natpisi za EP24 "Karta na stolu"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje, ispod jedan po jedan odgovor s vozilom i oznakom rijetkosti; vremena su vezana uz vožnju u 3D-u.
# Mijenja se samo TEKST; 3D se ne renderira ponovno. (compose_ep24_promo.py je starija proba s njemačkim tekstom.)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# hrvatski tekst i odgovori po zemlji: Kresimir odobrio 22. 12. 2026.; odgovori, oznake i vozila su redom: autobus, auto, raketa
TEKST = {
    "hr": dict(pitanje="Navedi narodni instrument.", odgovori=("Tamburica", "Gusle", "Lijerica"), oznake=("Često", "Rijetko", "Super rijetko!"),
        vozila=("autobus", "auto", "raketa"), naslov="Što rjeđi odgovor, to dalje!", podnaslov="3 besplatne vožnje svaki dan"),
    "de": dict(pitanje="Nenne ein Instrument der Volksmusik.", odgovori=("Akkordeon", "Hackbrett", "Maultrommel"), oznake=("Häufig", "Selten", "Superselten!"),
        vozila=("Bus", "Auto", "Rakete"), naslov="Je seltener die Antwort, desto weiter!", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "az": dict(pitanje="Xalq çalğı alətinin adını çək.", odgovori=("Tar", "Kamança", "Tütək"), oznake=("Tez-tez", "Nadir", "Super nadir!"),
        vozila=("avtobus", "avtomobil", "raket"), naslov="Cavab nə qədər nadirdirsə, o qədər uzağa!", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(pitanje="Назови народен инструмент.", odgovori=("Гайда", "Тъпан", "Гъдулка"), oznake=("Често", "Рядко", "Супер рядко!"),
        vozila=("автобус", "кола", "ракета"), naslov="По-рядък отговор, по-далеч!", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(pitanje="Navedi narodni instrument.", odgovori=("Harmonika", "Saz", "Šargija"), oznake=("Često", "Rijetko", "Super rijetko!"),
        vozila=("autobus", "auto", "raketa"), naslov="Što rjeđi odgovor, to dalje!", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(pitanje="Digues un instrument tradicional.", odgovori=("Gralla", "Flabiol", "Sac de gemecs"), oznake=("Habitual", "Rara", "Superrara!"),
        vozila=("autobús", "cotxe", "coet"), naslov="Com més rara la resposta, més lluny!", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(pitanje="Jmenuj lidový nástroj.", odgovori=("Harmonika", "Cimbál", "Niněra"), oznake=("Častá", "Vzácná", "Supervzácná!"),
        vozila=("autobus", "auto", "raketa"), naslov="Čím vzácnější odpověď, tím dál!", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(pitanje="Nævn et folkemusikinstrument.", odgovori=("Harmonika", "Violin", "Rummelpot"), oznake=("Almindeligt", "Sjældent", "Supersjældent!"),
        vozila=("bus", "bil", "raket"), naslov="Jo sjældnere svar, desto længere!", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(pitanje="Nenne ein Instrument der Volksmusik.", odgovori=("Alphorn", "Handorgel", "Trümpi"), oznake=("Häufig", "Selten", "Superselten!"),
        vozila=("Bus", "Auto", "Rakete"), naslov="Je seltener die Antwort, desto weiter!", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(pitanje="Πες ένα παραδοσιακό όργανο.", odgovori=("Μπουζούκι", "Λύρα", "Γκάιντα"), oznake=("Συχνή", "Σπάνια", "Σούπερ σπάνια!"),
        vozila=("λεωφορείο", "αυτοκίνητο", "ρουκέτα"), naslov="Όσο πιο σπάνια, τόσο πιο μακριά!", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(pitanje="Name a folk instrument.", odgovori=("Guitar", "Banjo", "Hurdy-gurdy"), oznake=("Common", "Rare", "Super rare!"),
        vozila=("bus", "car", "rocket"), naslov="The rarer the answer, the further!", podnaslov="3 free rides every day"),
    "es": dict(pitanje="Di un instrumento tradicional.", odgovori=("Guitarra", "Gaita", "Zanfona"), oznake=("Frecuente", "Rara", "¡Superrara!"),
        vozila=("autobús", "coche", "cohete"), naslov="Cuanto más rara, ¡más lejos!", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(pitanje="Decí un instrumento folclórico.", odgovori=("Guitarra", "Charango", "Erke"), oznake=("Frecuente", "Rara", "¡Superrara!"),
        vozila=("colectivo", "auto", "cohete"), naslov="Cuanto más rara, ¡más lejos!", podnaslov="3 viajes gratis por día"),
    "et": dict(pitanje="Nimeta üks rahvapill.", odgovori=("Kannel", "Akordion", "Torupill"), oznake=("Sage", "Haruldane", "Üliharuldane!"),
        vozila=("buss", "auto", "rakett"), naslov="Mida haruldasem, seda kaugemale!", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(pitanje="Nimeä kansansoitin.", odgovori=("Kantele", "Haitari", "Jouhikko"), oznake=("Yleinen", "Harvinainen", "Superharvinainen!"),
        vozila=("bussi", "auto", "raketti"), naslov="Mitä harvinaisempi, sitä pidemmälle!", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(pitanje="Cite un instrument traditionnel.", odgovori=("Accordéon", "Cornemuse", "Vielle à roue"), oznake=("Fréquent", "Rare", "Super rare !"),
        vozila=("bus", "voiture", "fusée"), naslov="Plus c’est rare, plus tu vas loin !", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(pitanje="Ainmnigh uirlis cheoil thraidisiúnta.", odgovori=("Fidil", "Bodhrán", "Píb uilleann"), oznake=("Coitianta", "Annamh", "Fíorannamh!"),
        vozila=("bus", "carr", "roicéad"), naslov="Dá annaimhe an freagra, is ea is faide!", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(pitanje="Mondj egy népi hangszert.", odgovori=("Hegedű", "Cimbalom", "Tekerőlant"), oznake=("Gyakori", "Ritka", "Szuper ritka!"),
        vozila=("busz", "autó", "rakéta"), naslov="Minél ritkább a válasz, annál messzebb!", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(pitanje="Նշիր մի ժողովրդական նվագարան։", odgovori=("Դուդուկ", "Դհոլ", "Քամանչա"), oznake=("Հաճախ", "Հազվադեպ", "Շատ հազվադեպ"),
        vozila=("ավտոբուս", "մեքենա", "հրթիռ"), naslov="Որքան հազվադեպ, այնքան հեռու", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(pitanje="Nefndu þjóðlagahljóðfæri.", odgovori=("Langspil", "Harmonika", "Íslensk fiðla"), oznake=("Algengt", "Sjaldgæft", "Ofursjaldgæft!"),
        vozila=("strætó", "bíll", "eldflaug"), naslov="Því sjaldgæfara svar, því lengra!", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(pitanje="Nomina uno strumento popolare.", odgovori=("Fisarmonica", "Zampogna", "Launeddas"), oznake=("Comune", "Rara", "Super rara!"),
        vozila=("autobus", "auto", "razzo"), naslov="Più rara la risposta, più lontano!", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(pitanje="დაასახელე ხალხური საკრავი.", odgovori=("ფანდური", "დოლი", "ჭიბონი"), oznake=("ხშირად", "იშვიათად", "ძალიან იშვიათად!"),
        vozila=("ავტობუსი", "მანქანა", "რაკეტა"), naslov="რაც უფრო იშვიათია, მით უფრო შორს!", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(pitanje="Nomina instrumentum musicum.", odgovori=("Tibia", "Tympanum", "Sistrum"), oznake=("Frequens", "Rarum", "Rarissimum!"),
        vozila=("laophorium", "autoraeda", "rocheta"), naslov="Quo rarius responsum, eo longius!", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(pitanje="Nenn e Volleksinstrument.", odgovori=("Akkordeon", "Dudelsak", "Dréileier"), oznake=("Heefeg", "Rar", "Super rar!"),
        vozila=("Bus", "Auto", "Rakéit"), naslov="Wat méi rar, wat méi wäit!", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(pitanje="Įvardyk liaudies instrumentą.", odgovori=("Kanklės", "Armonika", "Skudučiai"), oznake=("Dažnas", "Retas", "Itin retas!"),
        vozila=("autobusas", "automobilis", "raketa"), naslov="Kuo retesnis atsakymas, tuo toliau!", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(pitanje="Nosauc tautas instrumentu.", odgovori=("Kokle", "Akordeons", "Stabule"), oznake=("Bieža", "Reta", "Superreta!"),
        vozila=("autobuss", "automašīna", "raķete"), naslov="Jo retāka atbilde, jo tālāk!", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(pitanje="Наведи народен инструмент.", odgovori=("Тапан", "Гајда", "Ќемане"), oznake=("Често", "Ретко", "Супер ретко!"),
        vozila=("автобус", "автомобил", "ракета"), naslov="Поредок одговор, подалеку!", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(pitanje="Semmi strument tradizzjonali.", odgovori=("Kitarra", "Tanbur", "Żaqq"), oznake=("Komuni", "Rari", "Rari ħafna!"),
        vozila=("karozza tal-linja", "karozza", "rokit"), naslov="Iktar ma tkun rari, iktar ’il bogħod!", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(pitanje="Nevn et folkemusikkinstrument.", odgovori=("Hardingfele", "Trekkspill", "Munnharpe"), oznake=("Vanlig", "Sjeldent", "Supersjeldent!"),
        vozila=("buss", "bil", "rakett"), naslov="Jo sjeldnere svar, desto lenger!", podnaslov="3 gratis turer hver dag"),
    "nl": dict(pitanje="Noem een volksinstrument.", odgovori=("Accordeon", "Doedelzak", "Draailier"), oznake=("Vaak", "Zeldzaam", "Superzeldzaam!"),
        vozila=("bus", "auto", "raket"), naslov="Hoe zeldzamer, hoe verder!", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(pitanje="Wymień instrument ludowy.", odgovori=("Akordeon", "Cymbały", "Lira korbowa"), oznake=("Częsta", "Rzadka", "Super rzadka!"),
        vozila=("autobus", "samochód", "rakieta"), naslov="Im rzadsza odpowiedź, tym dalej!", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(pitanje="Diga um instrumento folclórico.", odgovori=("Sanfona", "Berimbau", "Rabeca"), oznake=("Comum", "Rara", "Super-rara!"),
        vozila=("ônibus", "carro", "foguete"), naslov="Quanto mais rara, mais longe!", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(pitanje="Diz um instrumento tradicional.", odgovori=("Concertina", "Cavaquinho", "Sanfona"), oznake=("Frequente", "Rara", "Super-rara!"),
        vozila=("autocarro", "carro", "foguete"), naslov="Quanto mais rara, mais longe!", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(pitanje="Numește un instrument popular.", odgovori=("Vioară", "Cobză", "Drâmbă"), oznake=("Frecvent", "Rar", "Superrar!"),
        vozila=("autobuz", "mașină", "rachetă"), naslov="Cu cât mai rar, cu atât mai departe!", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(pitanje="Назови народный инструмент.", odgovori=("Балалайка", "Гусли", "Варган"), oznake=("Часто", "Редко", "Суперредко!"),
        vozila=("автобус", "автомобиль", "ракета"), naslov="Чем реже ответ, тем дальше!", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(pitanje="Povedz ľudový nástroj.", odgovori=("Fujara", "Husle", "Drumbľa"), oznake=("Častá", "Vzácna", "Supervzácna!"),
        vozila=("autobus", "auto", "raketa"), naslov="Čím vzácnejšia odpoveď, tým ďalej!", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(pitanje="Povej ljudsko glasbilo.", odgovori=("Harmonika", "Citre", "Drumlica"), oznake=("Pogosto", "Redko", "Super redko!"),
        vozila=("avtobus", "avto", "raketa"), naslov="Čim redkejši odgovor, tem dlje!", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(pitanje="Thuaj një instrument popullor.", odgovori=("Çifteli", "Lahutë", "Gajde"), oznake=("E shpeshtë", "E rrallë", "Super e rrallë!"),
        vozila=("autobus", "makinë", "raketë"), naslov="Sa më e rrallë, aq më larg!", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(pitanje="Navedi narodni instrument.", odgovori=("Harmonika", "Gusle", "Gajde"), oznake=("Često", "Retko", "Super retko!"),
        vozila=("autobus", "auto", "raketa"), naslov="Što ređi odgovor, to dalje!", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(pitanje="Navedi narodni instrument.", odgovori=("Gusle", "Harmonika", "Diple"), oznake=("Često", "Rijetko", "Super rijetko!"),
        vozila=("autobus", "auto", "raketa"), naslov="Što rjeđi odgovor, to dalje!", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(pitanje="Nämn ett folkmusikinstrument.", odgovori=("Nyckelharpa", "Dragspel", "Mungiga"), oznake=("Vanligt", "Sällsynt", "Supersällsynt!"),
        vozila=("buss", "bil", "raket"), naslov="Ju ovanligare svar, desto längre!", podnaslov="3 gratis resor varje dag"),
    "tr": dict(pitanje="Bir halk çalgısı söyle.", odgovori=("Bağlama", "Kemençe", "Sipsi"), oznake=("Sık", "Nadir", "Süper nadir!"),
        vozila=("otobüs", "araba", "roket"), naslov="Cevap ne kadar nadirse, o kadar uzağa!", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(pitanje="Назви народний інструмент.", odgovori=("Бандура", "Цимбали", "Дримба"), oznake=("Часто", "Рідко", "Суперрідко!"),
        vozila=("автобус", "автомобіль", "ракета"), naslov="Чим рідша відповідь, тим далі!", podnaslov="3 безкоштовні поїздки щодня"),
}
VOZILA, OD_DO = ("bus", "auto", "rakete"), ((2.0, 6.4), (6.6, 10.2), (10.4, 14.0))      # sekunde
KRAJ_PITANJA = 14.0


def kartica(K, odgovor, oznaka, vozilo, naziv, i):
    """oznaka rijetkosti gore lijevo (siva, zelena, žuta), sličica vozila, odgovor i naziv vozila"""
    w, h = 980, 272; boja = (ON.SIVA, ON.ZELENA, ON.ZUTA)[i]; jak = i == 2
    im = K.ploca(w, h, 40, ON.BIJELA, boja, 12 if jak else 6); d = K.D.Draw(im)
    wo = int(K.sirina(oznaka, 700, 38)) + 52; im.alpha_composite(K.ploca(wo, 58, 29, boja), (36, 28))
    K.pisi(d, 36 + wo / 2, 70, oznaka, 700, 38, "#111111" if jak else "#FFFFFF", "m")
    ic = K.vozilo(vozilo, 164); im.alpha_composite(ic, (36 + (164 - ic.width) // 2, 172 - ic.height // 2))
    K.pisi(d, 226, 170, odgovor, 700, K.stane(odgovor, 700, 80, 710), ON.TAMNA); K.pisi(d, 226, 228, naziv, 500, 44, ON.PLAVA); return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; W = ON.W
    zg = K.zaglavlje(); y = 36; L = [(zg, 50 + zg.width / 2, y + zg.height / 2, 0.0, KRAJ_PITANJA, False)]; y += zg.height + 16
    hp = 122; p = K.ploca(980, hp, 34, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 32, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 81, T["pitanje"], 600, K.stane(T["pitanje"], 600, 58, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, KRAJ_PITANJA, True)); y += hp + 16
    for i, (od, do) in enumerate(OD_DO):
        k = kartica(K, T["odgovori"][i], T["oznake"][i], VOZILA[i], T["vozila"][i], i); L.append((k, W / 2, y + k.height / 2, od, do, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, c["od"], None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 272, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP24", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_PITANJA))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
