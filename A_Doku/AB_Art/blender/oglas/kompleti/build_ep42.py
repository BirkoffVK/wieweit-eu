# build_ep42.py (22. 12. 2026.) - natpisi za EP42 "Obiteljska piramida"; alat i naredbe: oglas_natpisi.py
# Raspored: logo i "4 zasebna računa", pitanje, ispod 2 x 2 kartice (svaki član obitelji svoj odgovor), mali je zlatan.
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje i odgovori: napisao Claude za ovaj oglas; kilometri kao EP41 (put oko 766 km): bus 49, vlak 67, raketa 134; auto 58 = između busa i vlaka
# odgovori su redom: bus, auto, vlak, raketa; es-AR ima noja, jer je alpaka ondje obična
TEKST = {
    "hr": dict(racuni="4 zasebna računa", pitanje="Navedi životinju s farme.", tko=("Tata", "Mama", "Baka", "Mali"),
        odgovori=("Krava", "Koza", "Puran", "Alpaka"), vozila=("autobus", "auto", "vlak", "raketa"), naslov="Jedna obitelj, 4 zasebna računa", podnaslov="Probaj besplatno"),
    "de": dict(racuni="4 eigene Konten", pitanje="Nenne ein Tier vom Bauernhof.", tko=("Papa", "Mama", "Oma", "Der Kleine"),
        odgovori=("Kuh", "Ziege", "Pute", "Alpaka"), vozila=("Bus", "Auto", "Zug", "Rakete"), naslov="Eine Familie, 4 eigene Konten", podnaslov="Kostenlos ausprobieren"),
    "az": dict(racuni="4 ayrı hesab", pitanje="Bir ferma heyvanının adını çək.", tko=("Ata", "Ana", "Nənə", "Balaca"),
        odgovori=("İnək", "Keçi", "Hinduşka", "Alpaka"), vozila=("avtobus", "avtomobil", "qatar", "raket"), naslov="Bir ailə, 4 ayrı hesab", podnaslov="Pulsuz sına"),
    "bg": dict(racuni="4 отделни профила", pitanje="Назови животно от фермата.", tko=("Татко", "Мама", "Баба", "Малкият"),
        odgovori=("Крава", "Коза", "Пуйка", "Алпака"), vozila=("автобус", "кола", "влак", "ракета"), naslov="Едно семейство, 4 профила", podnaslov="Пробвай безплатно"),
    "bs": dict(racuni="4 zasebna naloga", pitanje="Navedi životinju s farme.", tko=("Tata", "Mama", "Nana", "Mali"),
        odgovori=("Krava", "Koza", "Ćurka", "Alpaka"), vozila=("autobus", "auto", "voz", "raketa"), naslov="Jedna porodica, 4 zasebna naloga", podnaslov="Probaj besplatno"),
    "ca": dict(racuni="4 comptes separats", pitanje="Digues un animal de granja.", tko=("Papa", "Mama", "Àvia", "El petit"),
        odgovori=("Vaca", "Cabra", "Gall dindi", "Alpaca"), vozila=("autobús", "cotxe", "tren", "coet"), naslov="Una família, 4 comptes separats", podnaslov="Prova-ho gratis"),
    "cs": dict(racuni="4 samostatné účty", pitanje="Jmenuj zvíře z farmy.", tko=("Táta", "Máma", "Babička", "Prcek"),
        odgovori=("Kráva", "Koza", "Krůta", "Alpaka"), vozila=("autobus", "auto", "vlak", "raketa"), naslov="Jedna rodina, 4 samostatné účty", podnaslov="Vyzkoušej zdarma"),
    "da": dict(racuni="4 separate konti", pitanje="Nævn et dyr fra bondegården.", tko=("Far", "Mor", "Mormor", "Den lille"),
        odgovori=("Ko", "Ged", "Kalkun", "Alpaka"), vozila=("bus", "bil", "tog", "raket"), naslov="Én familie, 4 separate konti", podnaslov="Prøv gratis"),
    "de-CH": dict(racuni="4 eigene Konten", pitanje="Nenne ein Tier vom Bauernhof.", tko=("Papi", "Mami", "Grosi", "Der Kleine"),
        odgovori=("Kuh", "Ziege", "Truthahn", "Alpaka"), vozila=("Bus", "Auto", "Zug", "Rakete"), naslov="Eine Familie, 4 eigene Konten", podnaslov="Kostenlos ausprobieren"),
    "el": dict(racuni="4 ξεχωριστοί λογαριασμοί", pitanje="Πες ένα ζώο της φάρμας.", tko=("Μπαμπάς", "Μαμά", "Γιαγιά", "Μικρός"),
        odgovori=("Αγελάδα", "Κατσίκα", "Γαλοπούλα", "Αλπακά"), vozila=("λεωφορείο", "αυτοκίνητο", "τρένο", "ρουκέτα"), naslov="Μία οικογένεια, 4 λογαριασμοί", podnaslov="Δοκίμασε δωρεάν"),
    "en": dict(racuni="4 separate accounts", pitanje="Name a farm animal.", tko=("Dad", "Mum", "Gran", "Junior"),
        odgovori=("Cow", "Goat", "Turkey", "Alpaca"), vozila=("bus", "car", "train", "rocket"), naslov="One family, 4 separate accounts", podnaslov="Try it for free"),
    "es": dict(racuni="4 cuentas separadas", pitanje="Di un animal de granja.", tko=("Papá", "Mamá", "Abuela", "Peque"),
        odgovori=("Vaca", "Cabra", "Pavo", "Alpaca"), vozila=("autobús", "coche", "tren", "cohete"), naslov="Una familia, 4 cuentas separadas", podnaslov="Pruébalo gratis"),
    "es-AR": dict(racuni="4 cuentas separadas", pitanje="Decí un animal de granja.", tko=("Papá", "Mamá", "Abuela", "Nene"),
        odgovori=("Vaca", "Cabra", "Pavo", "Avestruz"), vozila=("colectivo", "auto", "tren", "cohete"), naslov="Una familia, 4 cuentas separadas", podnaslov="Probalo gratis"),
    "et": dict(racuni="4 eraldi kontot", pitanje="Nimeta üks taluloom.", tko=("Issi", "Emme", "Vanaema", "Pisike"),
        odgovori=("Lehm", "Kits", "Kalkun", "Alpaka"), vozila=("buss", "auto", "rong", "rakett"), naslov="Üks pere, 4 eraldi kontot", podnaslov="Proovi tasuta"),
    "fi": dict(racuni="4 erillistä tiliä", pitanje="Nimeä maatilan eläin.", tko=("Isi", "Äiti", "Mummo", "Kuopus"),
        odgovori=("Lehmä", "Vuohi", "Kalkkuna", "Alpakka"), vozila=("bussi", "auto", "juna", "raketti"), naslov="Yksi perhe, 4 erillistä tiliä", podnaslov="Kokeile ilmaiseksi"),
    "fr": dict(racuni="4 comptes séparés", pitanje="Cite un animal de la ferme.", tko=("Papa", "Maman", "Mamie", "Le petit"),
        odgovori=("Vache", "Chèvre", "Dinde", "Alpaga"), vozila=("bus", "voiture", "train", "fusée"), naslov="Une famille, 4 comptes séparés", podnaslov="Essaie gratuitement"),
    "ga": dict(racuni="4 chuntas ar leith", pitanje="Ainmnigh ainmhí feirme.", tko=("Daidí", "Mamaí", "Mamó", "Leaidín"),
        odgovori=("Bó", "Gabhar", "Turcaí", "Alpaca"), vozila=("bus", "carr", "traein", "roicéad"), naslov="Teaghlach amháin, 4 chuntas", podnaslov="Bain triail as saor in aisce"),
    "hu": dict(racuni="4 külön fiók", pitanje="Mondj egy állatot a farmról.", tko=("Apa", "Anya", "Nagyi", "Kicsi"),
        odgovori=("Tehén", "Kecske", "Pulyka", "Alpaka"), vozila=("busz", "autó", "vonat", "rakéta"), naslov="Egy család, 4 külön fiók", podnaslov="Próbáld ki ingyen"),
    "hy": dict(racuni="4 առանձին հաշիվ", pitanje="Նշիր ֆերմայի մի կենդանի։", tko=("Հայրիկ", "Մայրիկ", "Տատիկ", "Փոքրիկ"),
        odgovori=("Կով", "Այծ", "Հնդկահավ", "Ալպակա"), vozila=("ավտոբուս", "մեքենա", "գնացք", "հրթիռ"), naslov="Մեկ ընտանիք, 4 առանձին հաշիվ", podnaslov="Փորձիր անվճար"),
    "is": dict(racuni="4 aðskildir aðgangar", pitanje="Nefndu dýr á sveitabæ.", tko=("Pabbi", "Mamma", "Amma", "Stubbur"),
        odgovori=("Kýr", "Geit", "Kalkúnn", "Alpaka"), vozila=("strætó", "bíll", "lest", "eldflaug"), naslov="Ein fjölskylda, 4 aðgangar", podnaslov="Prófaðu ókeypis"),
    "it": dict(racuni="4 account separati", pitanje="Nomina un animale da fattoria.", tko=("Papà", "Mamma", "Nonna", "Piccolo"),
        odgovori=("Mucca", "Capra", "Tacchino", "Alpaca"), vozila=("autobus", "auto", "treno", "razzo"), naslov="Una famiglia, 4 account separati", podnaslov="Prova gratis"),
    "ka": dict(racuni="4 ცალკე ანგარიში", pitanje="დაასახელე ფერმის ცხოველი.", tko=("მამა", "დედა", "ბებო", "პატარა"),
        odgovori=("ძროხა", "თხა", "ინდაური", "ალპაკა"), vozila=("ავტობუსი", "მანქანა", "მატარებელი", "რაკეტა"), naslov="ერთი ოჯახი, 4 ცალკე ანგარიში", podnaslov="სცადე უფასოდ"),
    "la": dict(racuni="4 rationes separatae", pitanje="Nomina animal villaticum.", tko=("Tata", "Mamma", "Avia", "Parvulus"),
        odgovori=("Vacca", "Capra", "Gallopavo", "Alpaca"), vozila=("laophorium", "autoraeda", "hamaxostichus", "rocheta"), naslov="Una familia, 4 rationes", podnaslov="Experire gratis"),
    "lb": dict(racuni="4 separat Konten", pitanje="Nenn en Déier vum Bauerenhaff.", tko=("Papp", "Mamm", "Boma", "Klengen"),
        odgovori=("Kou", "Geess", "Schnuddelhong", "Alpaka"), vozila=("Bus", "Auto", "Zuch", "Rakéit"), naslov="Eng Famill, 4 separat Konten", podnaslov="Probéier et gratis"),
    "lt": dict(racuni="4 atskiros paskyros", pitanje="Įvardyk ūkio gyvūną.", tko=("Tėtis", "Mama", "Močiutė", "Mažylis"),
        odgovori=("Karvė", "Ožka", "Kalakutas", "Alpaka"), vozila=("autobusas", "automobilis", "traukinys", "raketa"), naslov="Viena šeima, 4 atskiros paskyros", podnaslov="Išbandyk nemokamai"),
    "lv": dict(racuni="4 atsevišķi konti", pitanje="Nosauc fermas dzīvnieku.", tko=("Tētis", "Mamma", "Omīte", "Mazais"),
        odgovori=("Govs", "Kaza", "Tītars", "Alpaka"), vozila=("autobuss", "automašīna", "vilciens", "raķete"), naslov="Viena ģimene, 4 atsevišķi konti", podnaslov="Izmēģini bez maksas"),
    "mk": dict(racuni="4 посебни сметки", pitanje="Наведи животно од фарма.", tko=("Тато", "Мама", "Баба", "Малиот"),
        odgovori=("Крава", "Коза", "Мисирка", "Алпака"), vozila=("автобус", "автомобил", "воз", "ракета"), naslov="Едно семејство, 4 сметки", podnaslov="Пробај бесплатно"),
    "mt": dict(racuni="4 kontijiet separati", pitanje="Semmi annimal tar-razzett.", tko=("Papà", "Mamà", "Nanna", "Iż-żgħir"),
        odgovori=("Baqra", "Mogħża", "Dundjan", "Alpaka"), vozila=("karozza tal-linja", "karozza", "ferrovija", "rokit"), naslov="Familja waħda, 4 kontijiet", podnaslov="Ipprova b’xejn"),
    "nb": dict(racuni="4 egne kontoer", pitanje="Nevn et dyr på gården.", tko=("Pappa", "Mamma", "Bestemor", "Minsten"),
        odgovori=("Ku", "Geit", "Kalkun", "Alpakka"), vozila=("buss", "bil", "tog", "rakett"), naslov="Én familie, 4 egne kontoer", podnaslov="Prøv gratis"),
    "nl": dict(racuni="4 aparte accounts", pitanje="Noem een boerderijdier.", tko=("Papa", "Mama", "Oma", "Kleintje"),
        odgovori=("Koe", "Geit", "Kalkoen", "Alpaca"), vozila=("bus", "auto", "trein", "raket"), naslov="Eén gezin, 4 aparte accounts", podnaslov="Probeer het gratis"),
    "pl": dict(racuni="4 osobne konta", pitanje="Wymień zwierzę z farmy.", tko=("Tata", "Mama", "Babcia", "Mały"),
        odgovori=("Krowa", "Koza", "Indyk", "Alpaka"), vozila=("autobus", "samochód", "pociąg", "rakieta"), naslov="Jedna rodzina, 4 osobne konta", podnaslov="Wypróbuj za darmo"),
    "pt-BR": dict(racuni="4 contas separadas", pitanje="Diga um animal da fazenda.", tko=("Papai", "Mamãe", "Vovó", "Caçula"),
        odgovori=("Vaca", "Cabra", "Peru", "Alpaca"), vozila=("ônibus", "carro", "trem", "foguete"), naslov="Uma família, 4 contas separadas", podnaslov="Experimente grátis"),
    "pt-PT": dict(racuni="4 contas separadas", pitanje="Diz um animal da quinta.", tko=("Papá", "Mamã", "Avó", "Miúdo"),
        odgovori=("Vaca", "Cabra", "Peru", "Alpaca"), vozila=("autocarro", "carro", "comboio", "foguete"), naslov="Uma família, 4 contas separadas", podnaslov="Experimenta grátis"),
    "ro": dict(racuni="4 conturi separate", pitanje="Numește un animal de la fermă.", tko=("Tata", "Mama", "Buni", "Piciul"),
        odgovori=("Vacă", "Capră", "Curcan", "Alpaca"), vozila=("autobuz", "mașină", "tren", "rachetă"), naslov="O familie, 4 conturi separate", podnaslov="Încearcă gratuit"),
    "ru": dict(racuni="4 отдельных аккаунта", pitanje="Назови животное с фермы.", tko=("Папа", "Мама", "Бабушка", "Малыш"),
        odgovori=("Корова", "Коза", "Индюк", "Альпака"), vozila=("автобус", "автомобиль", "поезд", "ракета"), naslov="Одна семья, 4 аккаунта", podnaslov="Попробуй бесплатно"),
    "sk": dict(racuni="4 samostatné účty", pitanje="Povedz zviera z farmy.", tko=("Ocko", "Mama", "Babka", "Drobec"),
        odgovori=("Krava", "Koza", "Morka", "Alpaka"), vozila=("autobus", "auto", "vlak", "raketa"), naslov="Jedna rodina, 4 samostatné účty", podnaslov="Vyskúšaj zadarmo"),
    "sl": dict(racuni="4 ločeni računi", pitanje="Povej žival s kmetije.", tko=("Ati", "Mami", "Babi", "Mali"),
        odgovori=("Krava", "Koza", "Puran", "Alpaka"), vozila=("avtobus", "avto", "vlak", "raketa"), naslov="Ena družina, 4 ločeni računi", podnaslov="Preizkusi brezplačno"),
    "sq": dict(racuni="4 llogari të veçanta", pitanje="Thuaj një kafshë ferme.", tko=("Babi", "Mami", "Gjyshja", "I vogli"),
        odgovori=("Lopë", "Dhi", "Gjel deti", "Alpaka"), vozila=("autobus", "makinë", "tren", "raketë"), naslov="Një familje, 4 llogari të veçanta", podnaslov="Provoje falas"),
    "sr": dict(racuni="4 zasebna naloga", pitanje="Navedi životinju sa farme.", tko=("Tata", "Mama", "Baka", "Mali"),
        odgovori=("Krava", "Koza", "Ćurka", "Alpaka"), vozila=("autobus", "auto", "voz", "raketa"), naslov="Jedna porodica, 4 zasebna naloga", podnaslov="Probaj besplatno"),
    "sr-ME": dict(racuni="4 zasebna naloga", pitanje="Navedi životinju sa farme.", tko=("Tata", "Mama", "Baka", "Mali"),
        odgovori=("Krava", "Koza", "Ćurka", "Alpaka"), vozila=("autobus", "auto", "voz", "raketa"), naslov="Jedna porodica, 4 zasebna naloga", podnaslov="Probaj besplatno"),
    "sv": dict(racuni="4 separata konton", pitanje="Nämn ett djur på bondgården.", tko=("Pappa", "Mamma", "Mormor", "Lillen"),
        odgovori=("Ko", "Get", "Kalkon", "Alpacka"), vozila=("buss", "bil", "tåg", "raket"), naslov="En familj, 4 separata konton", podnaslov="Prova gratis"),
    "tr": dict(racuni="4 ayrı hesap", pitanje="Bir çiftlik hayvanı söyle.", tko=("Baba", "Anne", "Babaanne", "Ufaklık"),
        odgovori=("İnek", "Keçi", "Hindi", "Alpaka"), vozila=("otobüs", "araba", "tren", "roket"), naslov="Bir aile, 4 ayrı hesap", podnaslov="Ücretsiz dene"),
    "uk": dict(racuni="4 окремі облікові записи", pitanje="Назви тварину з ферми.", tko=("Тато", "Мама", "Бабуся", "Малий"),
        odgovori=("Корова", "Коза", "Індик", "Альпака"), vozila=("автобус", "автомобіль", "потяг", "ракета"), naslov="Одна родина, 4 облікові записи", podnaslov="Спробуй безкоштовно"),
}
VOZILA, KM, OTKRIJ = ("bus", "auto", "zug", "rakete"), ("+49 km", "+58 km", "+67 km", "+134 km"), (72, 96, 120, 160)
KRAJ_KARTICA = 306


def kartica(K, tko, odgovor, vozilo, naziv, km, puna, jak):
    w, h = 481, 186; jak = jak and puna; im = K.ploca(w, h, 30, ON.BIJELA, ON.ZUTA if jak else ON.PLAVA, 11 if jak else 5); d = K.D.Draw(im)
    vt = K.stane(tko, 700, 33, w - 26 - 24 - 62 - K.sirina(km, 700, 50 if jak else 44)); wt = int(K.sirina(tko, 700, vt)) + 40; im.alpha_composite(K.ploca(wt, 46, 23, ON.ZUTA if jak else ON.PLAVA), (22, 20))
    K.pisi(d, 22 + wt / 2, 55, tko, 700, vt, "#111111" if jak else "#FFFFFF", "m")
    if not puna:
        for i in range(3): d.ellipse((206 + i * 30, 112, 220 + i * 30, 126), fill=ON.SIVA)
        return im
    K.pisi(d, w - 26, 60, km, 700, 50 if jak else 44, ON.ZELENA if jak else ON.TAMNA, "r")
    ic = K.vozilo(vozilo, 98); im.alpha_composite(ic, (24 + (98 - ic.width) // 2, 124 - ic.height // 2))
    K.pisi(d, 140, 127, odgovor, 700, K.stane(odgovor, 700, 54, w - 166), ON.TAMNA); K.pisi(d, 140, 164, naziv, 500, 32, ON.PLAVA); return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA)
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y0 = 30; W = ON.W; dalje = sek(cfg["poziv"]["od"])
    v = K.stane(T["racuni"], 700, 38, 480); wb = int(K.sirina(T["racuni"], 700, v)) + 56; b = K.ploca(wb, 66, 33, ON.ZUTA); K.pisi(K.D.Draw(b), wb / 2, 46, T["racuni"], 700, v, "#111111", "m")
    L = [(zg, 50 + zg.width / 2, y0 + zg.height / 2, 0.0, dalje, False), (b, W - 50 - wb / 2, y0 + zg.height / 2, 0.0, dalje, False)]
    y = y0 + zg.height + 12; hp = 104; p = K.ploca(980, hp, 30, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 28, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 71, T["pitanje"], 600, K.stane(T["pitanje"], 600, 54, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, kraj, True)); y += hp + 12
    for i in range(4):
        x, yy = 50 + 240.5 + (i % 2) * 499, y + 93 + (i // 2) * 198; a = (T["tko"][i], T["odgovori"][i], VOZILA[i], T["vozila"][i], KM[i])
        L.append((kartica(K, *a, False, False), x, yy, -0.5, sek(OTKRIJ[i]) + 0.45, True)); L.append((kartica(K, *a, True, i == 3), x, yy, sek(OTKRIJ[i]), kraj, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 384, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP42", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
