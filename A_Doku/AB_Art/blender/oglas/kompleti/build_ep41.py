# build_ep41.py (22. 12. 2026.) - natpisi za EP41 "Dijaspora: 1 pitanje, 2 jezika"; alat i naredbe: oglas_natpisi.py
# Raspored je vlastiti: dvije široke kartice jedna ispod druge, svaka s pitanjem na svom jeziku i odgovorom ispod njega.
# Mijenja se samo TEKST (novi jezik = novi redak, --jezik <kod>); 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje i odgovori: napisao Claude za ovaj oglas (Kresimir 22. 12.: svaki oglas ima svoje pitanje); kilometri iz V-41, dio B: isti put od oko 766 km -> bus +49 km, raketa +134 km
# 39 jezika = jezici sučelja u bazi 22. 12. 2026. (Geminijev tekst je imao 35)
KRAJ_KARTICA = 306
# Obje kartice su na jeziku oglasa (Kresimir 29. 12.; od 22. do 29. 12. donja je bila njemačka, u de i de-CH engleska).
# "rijetko" (domaća stvar zemlje) se više ne prikazuje, ostaje samo kao zapis
TEKST = {
    "hr": dict(pitanje="Navedi nešto što ide u kofer.", carape="Čarape", bus="autobus", rijetko="Ajvar", naslov="Igrajte zajedno na 39 jezika", podnaslov="3 besplatne vožnje svaki dan"),
    "de": dict(pitanje="Nenne etwas, das in den Koffer kommt.", carape="Socken", bus="Bus", rijetko="Schwarzbrot", naslov="Spielt zusammen in 39 Sprachen", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "az": dict(pitanje="Çamadana qoyulan bir şey de.", carape="Corab", bus="avtobus", rijetko="Narşərab", naslov="39 dildə birlikdə oynayın", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(pitanje="Назови нещо, което слагаш в куфара.", carape="Чорапи", bus="автобус", rijetko="Лютеница", naslov="Играйте заедно на 39 езика", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(pitanje="Navedi nešto što ide u kofer.", carape="Čarape", bus="autobus", rijetko="Sudžuka", naslov="Igrajte zajedno na 39 jezika", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(pitanje="Digues una cosa que va a la maleta.", carape="Mitjons", bus="autobús", rijetko="Fuet", naslov="Jugueu junts en 39 idiomes", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(pitanje="Jmenuj něco, co patří do kufru.", carape="Ponožky", bus="autobus", rijetko="Lázeňské oplatky", naslov="Hrajte spolu ve 39 jazycích", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(pitanje="Nævn noget, der skal i kufferten.", carape="Sokker", bus="bus", rijetko="Lakrids", naslov="Spil sammen på 39 sprog", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(pitanje="Nenne etwas, das in den Koffer kommt.", carape="Socken", bus="Bus", rijetko="Cervelat", naslov="Spielt zusammen in 39 Sprachen", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(pitanje="Πες κάτι που μπαίνει στη βαλίτσα.", carape="Κάλτσες", bus="λεωφορείο", rijetko="Ρίγανη", naslov="Παίξτε μαζί σε 39 γλώσσες", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(pitanje="Name something that goes in a suitcase.", carape="Socks", bus="bus", rijetko="Teabags", naslov="Play together in 39 languages", podnaslov="3 free rides every day"),
    "es": dict(pitanje="Di algo que va en la maleta.", carape="Calcetines", bus="autobús", rijetko="Jamón", naslov="Jugad juntos en 39 idiomas", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(pitanje="Decí algo que va en la valija.", carape="Medias", bus="colectivo", rijetko="Dulce de leche", naslov="Jueguen juntos en 39 idiomas", podnaslov="3 viajes gratis por día"),
    "et": dict(pitanje="Nimeta midagi, mis läheb kohvrisse.", carape="Sokid", bus="buss", rijetko="Kama", naslov="Mängige koos 39 keeles", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(pitanje="Nimeä jotain matkalaukkuun kuuluvaa.", carape="Sukat", bus="bussi", rijetko="Salmiakki", naslov="Pelatkaa yhdessä 39 kielellä", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(pitanje="Cite une chose qui va dans la valise.", carape="Chaussettes", bus="bus", rijetko="Camembert", naslov="Jouez ensemble en 39 langues", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(pitanje="Ainmnigh rud a théann sa mhála taistil.", carape="Stocaí", bus="bus", rijetko="Arán sóide", naslov="Imrígí le chéile i 39 dteanga", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(pitanje="Mondj valamit, ami a bőröndbe kerül.", carape="Zokni", bus="busz", rijetko="Pirospaprika", naslov="Játsszatok együtt 39 nyelven", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(pitanje="Նշիր մի բան, որ դնում են ճամպրուկի մեջ։", carape="Գուլպա", bus="ավտոբուս", rijetko="Բաստուրմա", naslov="Խաղացեք միասին 39 լեզվով", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(pitanje="Nefndu eitthvað sem fer í ferðatöskuna.", carape="Sokkar", bus="strætó", rijetko="Harðfiskur", naslov="Spilið saman á 39 tungumálum", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(pitanje="Nomina qualcosa che va in valigia.", carape="Calzini", bus="autobus", rijetko="Parmigiano", naslov="Giocate insieme in 39 lingue", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(pitanje="დაასახელე, რა იდება ჩემოდანში.", carape="წინდები", bus="ავტობუსი", rijetko="ჩურჩხელა", naslov="ითამაშეთ ერთად 39 ენაზე", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(pitanje="Quid in capsam viatoriam ponitur?", carape="Tibialia", bus="laophorium", rijetko="Garum", naslov="Ludite simul 39 linguis", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(pitanje="Nenn eppes, wat an d’Wallis kënnt.", carape="Strëmp", bus="Bus", rijetko="Kachkéis", naslov="Spillt zesummen an 39 Sproochen", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(pitanje="Įvardyk, kas dedama į lagaminą.", carape="Kojinės", bus="autobusas", rijetko="Juoda duona", naslov="Žaiskite kartu 39 kalbomis", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(pitanje="Nosauc kaut ko, ko liek čemodānā.", carape="Zeķes", bus="autobuss", rijetko="Rupjmaize", naslov="Spēlējiet kopā 39 valodās", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(pitanje="Наведи нешто што оди во куфер.", carape="Чорапи", bus="автобус", rijetko="Ајвар", naslov="Играјте заедно на 39 јазици", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(pitanje="Semmi xi ħaġa li tmur fil-bagalja.", carape="Kalzetti", bus="karozza tal-linja", rijetko="Galletti", naslov="Ilagħbu flimkien b’39 lingwa", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(pitanje="Nevn noe som skal i kofferten.", carape="Sokker", bus="buss", rijetko="Brunost", naslov="Spill sammen på 39 språk", podnaslov="3 gratis turer hver dag"),
    "nl": dict(pitanje="Noem iets dat in de koffer gaat.", carape="Sokken", bus="bus", rijetko="Hagelslag", naslov="Speel samen in 39 talen", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(pitanje="Wymień coś, co pakuje się do walizki.", carape="Skarpetki", bus="autobus", rijetko="Kabanosy", naslov="Grajcie razem w 39 językach", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(pitanje="Diga algo que vai na mala.", carape="Meias", bus="ônibus", rijetko="Paçoca", naslov="Joguem juntos em 39 idiomas", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(pitanje="Diz algo que vai na mala.", carape="Meias", bus="autocarro", rijetko="Bacalhau", naslov="Joguem juntos em 39 línguas", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(pitanje="Numește ceva ce se pune în valiză.", carape="Șosete", bus="autobuz", rijetko="Zacuscă", naslov="Jucați împreună în 39 de limbi", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(pitanje="Назови вещь, которую кладут в чемодан.", carape="Носки", bus="автобус", rijetko="Гречка", naslov="Играйте вместе на 39 языках", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(pitanje="Povedz niečo, čo patrí do kufra.", carape="Ponožky", bus="autobus", rijetko="Bryndza", naslov="Hrajte spolu v 39 jazykoch", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(pitanje="Povej nekaj, kar gre v kovček.", carape="Nogavice", bus="avtobus", rijetko="Potica", naslov="Igrajte skupaj v 39 jezikih", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(pitanje="Thuaj diçka që futet në valixhe.", carape="Çorape", bus="autobus", rijetko="Çaj mali", naslov="Luani bashkë në 39 gjuhë", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(pitanje="Navedi nešto što ide u kofer.", carape="Čarape", bus="autobus", rijetko="Ajvar", naslov="Igrajte zajedno na 39 jezika", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(pitanje="Navedi nešto što ide u kofer.", carape="Čarape", bus="autobus", rijetko="Pršut", naslov="Igrajte zajedno na 39 jezika", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(pitanje="Nämn något som ska ner i resväskan.", carape="Strumpor", bus="buss", rijetko="Knäckebröd", naslov="Spela tillsammans på 39 språk", podnaslov="3 gratis resor varje dag"),
    "tr": dict(pitanje="Bavula konan bir şey söyle.", carape="Çorap", bus="otobüs", rijetko="Salça", naslov="39 dilde birlikte oynayın", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(pitanje="Назви щось, що кладуть у валізу.", carape="Шкарпетки", bus="автобус", rijetko="Сало", naslov="Грайте разом 39 мовами", podnaslov="3 безкоштовні поїздки щодня"),
}
# donja kartica: termofor i raketa na jeziku oglasa (Kresimir 29. 12.); raketa je ista riječ kao u build_ep24.py
RAKETA = {
    "hr": ("Termofor", "raketa"), "de": ("Wärmflasche", "Rakete"), "az": ("Qrelka", "raket"), "bg": ("Термофор", "ракета"),
    "bs": ("Termofor", "raketa"), "ca": ("Bossa d'aigua calenta", "coet"), "cs": ("Termofor", "raketa"), "da": ("Varmedunk", "raket"),
    "de-CH": ("Bettflasche", "Rakete"), "el": ("Θερμοφόρα", "ρουκέτα"), "en": ("Hot-water bottle", "rocket"), "es": ("Bolsa de agua caliente", "cohete"),
    "es-AR": ("Bolsa de agua caliente", "cohete"), "et": ("Kuumaveepudel", "rakett"), "fi": ("Kuumavesipullo", "raketti"), "fr": ("Bouillotte", "fusée"),
    "ga": ("Buidéal te", "roicéad"), "hu": ("Melegvizes palack", "rakéta"), "hy": ("Ջեռակ", "հրթիռ"), "is": ("Hitapoki", "eldflaug"),
    "it": ("Borsa dell'acqua calda", "razzo"), "ka": ("სათბურა", "რაკეტა"), "la": ("Uter aquae calidae", "rocheta"), "lb": ("Bull", "Rakéit"),
    "lt": ("Guminė šildyklė", "raketa"), "lv": ("Termofors", "raķete"), "mk": ("Термофор", "ракета"), "mt": ("Borża tal-misħun", "rokit"),
    "nb": ("Varmeflaske", "rakett"), "nl": ("Warmwaterkruik", "raket"), "pl": ("Termofor", "rakieta"), "pt-BR": ("Bolsa de água quente", "foguete"),
    "pt-PT": ("Saco de água quente", "foguete"), "ro": ("Buiotă", "rachetă"), "ru": ("Грелка", "ракета"), "sk": ("Termofor", "raketa"),
    "sl": ("Termofor", "raketa"), "sq": ("Termofor", "raketë"), "sr": ("Termofor", "raketa"), "sr-ME": ("Termofor", "raketa"),
    "sv": ("Värmeflaska", "raket"), "tr": ("Termofor", "roket"), "uk": ("Грілка", "ракета"),
}


def kartice(jezik):
    T = TEKST[jezik]; kod = jezik.split("-")[0].upper()
    return [
        dict(jezik=kod, pitanje=T["pitanje"], odgovor=T["carape"], vozilo="bus", naziv=T["bus"], km="+49 km", od=1, odg=52),
        dict(jezik=kod, pitanje=T["pitanje"], odgovor=RAKETA[jezik][0], vozilo="rakete", naziv=RAKETA[jezik][1], km="+134 km", jak=True, od=10, odg=146),
    ]


def kartica(K, o, puna):
    """jezik i pitanje gore; ispod vozilo, odgovor i kilometri (puna) ili tri točke dok lik još tipka"""
    jak = puna and o.get("jak", False); h = 296; im = K.ploca(980, h, 40, ON.BIJELA, ON.ZUTA if jak else ON.PLAVA, 12 if jak else 6); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(104, 64, 20, ON.PLAVA), (34, 30)); K.pisi(d, 86, 77, o["jezik"], 700, 42, "#FFFFFF", "m")
    K.pisi(d, 160, 80, o["pitanje"], 600, K.stane(o["pitanje"], 600, 48, 780), ON.TAMNA)
    d.line((36, 118, 944, 118), fill="#D5DBDC", width=4)
    if not puna:
        for i in range(3): d.ellipse((450 + i * 34, 196, 466 + i * 34, 212), fill=ON.SIVA)
        return im
    ic = K.vozilo(o["vozilo"], 146); im.alpha_composite(ic, (36 + (150 - ic.width) // 2, 202 - ic.height // 2))
    vk = 92 if jak else 78; mjesto = lambda: 940 - K.sirina(o["km"], 700, vk) - 250; redovi = [o["odgovor"]]
    if K.stane(o["odgovor"], 700, 74, mjesto()) < 56:                    # dug odgovor: manji kilometri, pa po potrebi dva reda
        vk = 72
        if " " in o["odgovor"] and K.stane(o["odgovor"], 700, 74, mjesto()) < 56: redovi = o["odgovor"].split(" ", 1)
    K.pisi(d, 940, 232, o["km"], 700, vk, ON.ZELENA if jak else ON.TAMNA, "r")
    if len(redovi) == 1: K.pisi(d, 210, 204, o["odgovor"], 700, K.stane(o["odgovor"], 700, 74, mjesto()), ON.TAMNA)
    else:
        v = min(K.stane(r, 700, 52, mjesto()) for r in redovi)
        for i, r in enumerate(redovi): K.pisi(d, 210, 170 + 50 * i, r, 700, v, ON.TAMNA)
    K.pisi(d, 210, 262 if len(redovi) == 1 else 268, o["naziv"], 500, 44 if len(redovi) == 1 else 40, ON.PLAVA); return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA)
    zg = K.zaglavlje(); L = [(zg, 50 + zg.width / 2, ON.VRH + zg.height / 2, 0.0, sek(cfg["poziv"]["od"]), False)]; y = ON.VRH + zg.height + 18
    for o in kartice(cfg["jezik"]):
        a, b = kartica(K, o, False), kartica(K, o, True); s = y + a.height / 2
        L.append((a, ON.W / 2, s, sek(o["od"]) if o["od"] > 1 else -0.5, sek(o["odg"]) + 0.45, True)); L.append((b, ON.W / 2, s, sek(o["odg"]), kraj, True)); y += a.height + 18
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, ON.W / 2, ON.VRH + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y - 18, ON.VRH + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP41", jezik=jezik, slicica=408, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
