# build_ep43.py (22. 12. 2026.) - natpisi za EP43 "Dvoboj za zadnji muffin"; alat i naredbe: oglas_natpisi.py
# Raspored: logo i "Duel", pitanje, ispod dva igrača jedan ispod drugog: odgovor i traka koja se puni (utrka).
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje: duel pitanje iz baze (HR-02.04.02-001); točan odgovor je isti u svim zemljama
TEKST = {
    "hr": dict(oznaka="Duel 1 na 1", pitanje="Koji je najveći grčki otok?", odgovori=("Rodos", "Kreta"), ocjena=("netočno", "točno"),
        naslov="Izazovi prijatelja 1 na 1", podnaslov="Odvozi vožnje, osvoji karte za duele"),
    "de": dict(oznaka="Duell 1 gegen 1", pitanje="Welche ist die größte griechische Insel?", odgovori=("Rhodos", "Kreta"), ocjena=("falsch", "richtig"),
        naslov="Fordere Freunde 1 gegen 1 heraus", podnaslov="Mach Fahrten, hol dir Fahrscheine für Duelle"),
    "az": dict(oznaka="Təkbətək duel", pitanje="Ən böyük yunan adası hansıdır?", odgovori=("Rodos", "Krit"), ocjena=("yanlış", "düzgün"),
        naslov="Dostunu təkbətək duelə çağır", podnaslov="Səfər et, duel biletləri qazan"),
    "bg": dict(oznaka="Дуел 1 на 1", pitanje="Кой е най-големият гръцки остров?", odgovori=("Родос", "Крит"), ocjena=("грешно", "вярно"),
        naslov="Предизвикай приятел 1 на 1", podnaslov="Пътувай и печели билети за дуели"),
    "bs": dict(oznaka="Duel 1 na 1", pitanje="Koji je najveći grčki otok?", odgovori=("Rodos", "Krit"), ocjena=("netačno", "tačno"),
        naslov="Izazovi prijatelja 1 na 1", podnaslov="Odvozi vožnje, osvoji karte za duele"),
    "ca": dict(oznaka="Duel 1 contra 1", pitanje="Quina és l’illa grega més gran?", odgovori=("Rodes", "Creta"), ocjena=("incorrecte", "correcte"),
        naslov="Repta un amic 1 contra 1", podnaslov="Fes trajectes i guanya bitllets per a duels"),
    "cs": dict(oznaka="Duel 1 na 1", pitanje="Který je největší řecký ostrov?", odgovori=("Rhodos", "Kréta"), ocjena=("špatně", "správně"),
        naslov="Vyzvi kamaráda 1 na 1", podnaslov="Jezdi a získej jízdenky na duely"),
    "da": dict(oznaka="Duel 1 mod 1", pitanje="Hvilken er den største græske ø?", odgovori=("Rhodos", "Kreta"), ocjena=("forkert", "rigtigt"),
        naslov="Udfordr en ven 1 mod 1", podnaslov="Kør ture, og vind billetter til dueller"),
    "de-CH": dict(oznaka="Duell 1 gegen 1", pitanje="Welche ist die grösste griechische Insel?", odgovori=("Rhodos", "Kreta"), ocjena=("falsch", "richtig"),
        naslov="Fordere Freunde 1 gegen 1 heraus", podnaslov="Mach Fahrten, hol dir Fahrscheine für Duelle"),
    "el": dict(oznaka="Μονομαχία 1 εναντίον 1", pitanje="Ποιο είναι το μεγαλύτερο ελληνικό νησί;", odgovori=("Ρόδος", "Κρήτη"), ocjena=("λάθος", "σωστό"),
        naslov="Προκάλεσε έναν φίλο 1 εναντίον 1", podnaslov="Κάνε διαδρομές, κέρδισε εισιτήρια για μονομαχίες"),
    "en": dict(oznaka="1-on-1 duel", pitanje="Which is the largest Greek island?", odgovori=("Rhodes", "Crete"), ocjena=("wrong", "correct"),
        naslov="Challenge a friend 1-on-1", podnaslov="Complete trips, win duel tickets"),
    "es": dict(oznaka="Duelo 1 contra 1", pitanje="¿Cuál es la mayor isla griega?", odgovori=("Rodas", "Creta"), ocjena=("incorrecto", "correcto"),
        naslov="Reta a un amigo 1 contra 1", podnaslov="Haz viajes y gana billetes para duelos"),
    "es-AR": dict(oznaka="Duelo 1 contra 1", pitanje="¿Cuál es la isla griega más grande?", odgovori=("Rodas", "Creta"), ocjena=("incorrecto", "correcto"),
        naslov="Desafiá a un amigo 1 contra 1", podnaslov="Hacé viajes y ganá boletos para duelos"),
    "et": dict(oznaka="Duell üks ühele", pitanje="Milline on suurim Kreeka saar?", odgovori=("Rhodos", "Kreeta"), ocjena=("vale", "õige"),
        naslov="Kutsu sõber duellile üks ühele", podnaslov="Tee sõite, võida duellipileteid"),
    "fi": dict(oznaka="Kaksintaistelu", pitanje="Mikä on Kreikan suurin saari?", odgovori=("Rodos", "Kreeta"), ocjena=("väärin", "oikein"),
        naslov="Haasta kaveri 1 vastaan 1", podnaslov="Aja matkoja, voita lippuja kaksintaisteluihin"),
    "fr": dict(oznaka="Duel 1 contre 1", pitanje="Quelle est la plus grande île grecque ?", odgovori=("Rhodes", "Crète"), ocjena=("faux", "juste"),
        naslov="Défie un ami en 1 contre 1", podnaslov="Fais des trajets, gagne des billets de duel"),
    "ga": dict(oznaka="Comhrac 1 ar 1", pitanje="Cad é an t-oileán Gréagach is mó?", odgovori=("Ródas", "An Chréit"), ocjena=("mícheart", "ceart"),
        naslov="Tabhair dúshlán do chara 1 ar 1", podnaslov="Déan turais, buaigh ticéid comhraic"),
    "hu": dict(oznaka="Párbaj 1 az 1 ellen", pitanje="Melyik a legnagyobb görög sziget?", odgovori=("Rodosz", "Kréta"), ocjena=("hibás", "helyes"),
        naslov="Hívd ki egy barátod 1 az 1 ellen", podnaslov="Utazz, és nyerj jegyeket párbajokhoz"),
    "hy": dict(oznaka="Մենամարտ մեկը մեկի դեմ", pitanje="Ո՞րն է ամենամեծ հունական կղզին։", odgovori=("Հռոդոս", "Կրետե"), ocjena=("սխալ", "ճիշտ"),
        naslov="Մարտահրավեր նետիր ընկերոջդ", podnaslov="Ուղևորվիր, շահիր տոմսեր մենամարտերի համար"),
    "is": dict(oznaka="Einvígi 1 gegn 1", pitanje="Hver er stærsta gríska eyjan?", odgovori=("Ródos", "Krít"), ocjena=("rangt", "rétt"),
        naslov="Skoraðu á vin 1 gegn 1", podnaslov="Ljúktu ferðum, vinndu miða í einvígi"),
    "it": dict(oznaka="Duello 1 contro 1", pitanje="Qual è la più grande isola greca?", odgovori=("Rodi", "Creta"), ocjena=("sbagliato", "giusto"),
        naslov="Sfida un amico 1 contro 1", podnaslov="Completa viaggi, vinci biglietti per i duelli"),
    "ka": dict(oznaka="დუელი ერთი ერთზე", pitanje="რომელია უდიდესი ბერძნული კუნძული?", odgovori=("როდოსი", "კრეტა"), ocjena=("არასწორია", "სწორია"),
        naslov="გამოიწვიე მეგობარი ერთი ერთზე", podnaslov="იმგზავრე და მოიგე დუელის ბილეთები"),
    "la": dict(oznaka="Certamen singulare", pitanje="Quae est maxima insula Graeca?", odgovori=("Rhodus", "Creta"), ocjena=("perperam", "recte"),
        naslov="Provoca amicum ad certamen", podnaslov="Itinera perfice, tesseras certaminum accipe"),
    "lb": dict(oznaka="Duell 1 géint 1", pitanje="Wat ass déi gréisst griichesch Insel?", odgovori=("Rhodos", "Kreta"), ocjena=("falsch", "richteg"),
        naslov="Fuerder e Frënd eraus, 1 géint 1", podnaslov="Maach Faarten, gewann Tickets fir Duellen"),
    "lt": dict(oznaka="Dvikova 1 prieš 1", pitanje="Kuri yra didžiausia Graikijos sala?", odgovori=("Rodas", "Kreta"), ocjena=("neteisingai", "teisingai"),
        naslov="Mesk draugui iššūkį 1 prieš 1", podnaslov="Keliauk ir laimėk bilietų dvikovoms"),
    "lv": dict(oznaka="Duelis 1 pret 1", pitanje="Kura ir lielākā grieķu sala?", odgovori=("Rodosa", "Krēta"), ocjena=("nepareizi", "pareizi"),
        naslov="Izaicini draugu 1 pret 1", podnaslov="Brauc un laimē biļetes dueļiem"),
    "mk": dict(oznaka="Дуел 1 на 1", pitanje="Кој е најголемиот грчки остров?", odgovori=("Родос", "Крит"), ocjena=("погрешно", "точно"),
        naslov="Предизвикај пријател 1 на 1", podnaslov="Заврши возења, освој билети за дуели"),
    "mt": dict(oznaka="Duell 1 kontra 1", pitanje="Liema hija l-akbar gżira Griega?", odgovori=("Rodi", "Kreta"), ocjena=("ħażin", "tajjeb"),
        naslov="Isfida ħabib 1 kontra 1", podnaslov="Agħmel vjaġġi, irbaħ biljetti għad-duelli"),
    "nb": dict(oznaka="Duell 1 mot 1", pitanje="Hvilken er den største greske øya?", odgovori=("Rhodos", "Kreta"), ocjena=("feil", "riktig"),
        naslov="Utfordre en venn 1 mot 1", podnaslov="Kjør turer, vinn billetter til dueller"),
    "nl": dict(oznaka="Duel 1 tegen 1", pitanje="Wat is het grootste Griekse eiland?", odgovori=("Rhodos", "Kreta"), ocjena=("fout", "goed"),
        naslov="Daag een vriend uit, 1 tegen 1", podnaslov="Maak ritten, win kaartjes voor duels"),
    "pl": dict(oznaka="Pojedynek 1 na 1", pitanje="Która grecka wyspa jest największa?", odgovori=("Rodos", "Kreta"), ocjena=("źle", "dobrze"),
        naslov="Wyzwij znajomego na pojedynek 1 na 1", podnaslov="Ukończ przejazdy, zdobądź bilety na pojedynki"),
    "pt-BR": dict(oznaka="Duelo 1 contra 1", pitanje="Qual é a maior ilha grega?", odgovori=("Rodes", "Creta"), ocjena=("errado", "certo"),
        naslov="Desafie um amigo 1 contra 1", podnaslov="Faça viagens e ganhe passagens para duelos"),
    "pt-PT": dict(oznaka="Duelo 1 contra 1", pitanje="Qual é a maior ilha grega?", odgovori=("Rodes", "Creta"), ocjena=("errado", "certo"),
        naslov="Desafia um amigo 1 contra 1", podnaslov="Faz viagens e ganha bilhetes para duelos"),
    "ro": dict(oznaka="Duel 1 la 1", pitanje="Care este cea mai mare insulă grecească?", odgovori=("Rodos", "Creta"), ocjena=("greșit", "corect"),
        naslov="Provoacă un prieten 1 la 1", podnaslov="Fă călătorii, câștigă bilete pentru dueluri"),
    "ru": dict(oznaka="Дуэль 1 на 1", pitanje="Какой греческий остров самый большой?", odgovori=("Родос", "Крит"), ocjena=("неверно", "верно"),
        naslov="Вызови друга на дуэль 1 на 1", podnaslov="Совершай поездки, получай билеты на дуэли"),
    "sk": dict(oznaka="Duel 1 na 1", pitanje="Ktorý je najväčší grécky ostrov?", odgovori=("Rodos", "Kréta"), ocjena=("nesprávne", "správne"),
        naslov="Vyzvi priateľa 1 na 1", podnaslov="Absolvuj jazdy, získaj lístky na duely"),
    "sl": dict(oznaka="Dvoboj 1 na 1", pitanje="Kateri je največji grški otok?", odgovori=("Rodos", "Kreta"), ocjena=("napačno", "pravilno"),
        naslov="Izzovi prijatelja 1 na 1", podnaslov="Opravi vožnje, osvoji vozovnice za dvoboje"),
    "sq": dict(oznaka="Duel 1 kundër 1", pitanje="Cili është ishulli më i madh grek?", odgovori=("Rodos", "Kreta"), ocjena=("gabim", "saktë"),
        naslov="Sfido një mik 1 kundër 1", podnaslov="Bëj udhëtime, fito bileta për duele"),
    "sr": dict(oznaka="Duel 1 na 1", pitanje="Koje je najveće grčko ostrvo?", odgovori=("Rodos", "Krit"), ocjena=("netačno", "tačno"),
        naslov="Izazovi prijatelja 1 na 1", podnaslov="Odvozi vožnje, osvoji karte za duele"),
    "sr-ME": dict(oznaka="Duel 1 na 1", pitanje="Koje je najveće grčko ostrvo?", odgovori=("Rodos", "Krit"), ocjena=("netačno", "tačno"),
        naslov="Izazovi prijatelja 1 na 1", podnaslov="Odvozi vožnje, osvoji karte za duele"),
    "sv": dict(oznaka="Duell 1 mot 1", pitanje="Vilken är den största grekiska ön?", odgovori=("Rhodos", "Kreta"), ocjena=("fel", "rätt"),
        naslov="Utmana en vän 1 mot 1", podnaslov="Gör resor, vinn biljetter till dueller"),
    "tr": dict(oznaka="Bire bir düello", pitanje="En büyük Yunan adası hangisidir?", odgovori=("Rodos", "Girit"), ocjena=("yanlış", "doğru"),
        naslov="Arkadaşına bire bir meydan oku", podnaslov="Yolculuk yap, düello biletleri kazan"),
    "uk": dict(oznaka="Дуель 1 на 1", pitanje="Який найбільший грецький острів?", odgovori=("Родос", "Крит"), ocjena=("неправильно", "правильно"),
        naslov="Виклич друга на дуель 1 на 1", podnaslov="Здійснюй поїздки, вигравай квитки на дуелі"),
}
IGRACI, OTKRIJ, PUNO = ("Wie", "Weit"), (42, 146), (0.24, 1.0)           # Weit odgovori kad odloži mobitel; tada se vide i ocjene
KRAJ_KARTICA, CRVENA, KORAKA = 306, "#C8452F", 8


def kartica(K, ime, odgovor, ocjena, udio, stanje, tocno):
    """stanje: 0 = razmišlja, 1 = odgovorio, 2 = ocijenjeno; udio = koliko je traka puna (0-1)"""
    w, h = 980, 150; jak = tocno and stanje == 2
    im = K.ploca(w, h, 30, ON.BIJELA, ON.ZUTA if jak else ON.PLAVA, 11 if jak else 5); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(150, 54, 27, ON.ZUTA if jak else ON.PLAVA), (26, 24)); K.pisi(d, 101, 64, ime, 700, 37, "#111111" if jak else "#FFFFFF", "m")
    if stanje == 0:
        for i in range(3): d.ellipse((206 + i * 32, 44, 222 + i * 32, 60), fill=ON.SIVA)
    else: K.pisi(d, 200, 70, odgovor, 700, K.stane(odgovor, 700, 54, 440), ON.TAMNA)
    boja = ON.ZELENA if tocno else CRVENA
    if stanje == 2: K.pisi(d, w - 32, 66, ocjena, 700, K.stane(ocjena, 700, 42, 270), boja, "r")
    im.alpha_composite(K.ploca(w - 60, 30, 15, "#D5DDE0"), (30, 98))
    if udio > 0.04:
        b = int((w - 60) * udio); im.alpha_composite(K.ploca(b, 30, 15, boja if stanje == 2 else ON.PLAVA), (30, 98))
        if jak: r = K.vozilo("rakete", 74); im.alpha_composite(r, (min(30 + b - 52, w - 26 - r.width), 113 - r.height // 2))
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA)
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y0 = 30; W = ON.W; dalje = sek(cfg["poziv"]["od"])
    v = K.stane(T["oznaka"], 700, 38, 480); wb = int(K.sirina(T["oznaka"], 700, v)) + 56; b = K.ploca(wb, 66, 33, ON.ZUTA); K.pisi(K.D.Draw(b), wb / 2, 46, T["oznaka"], 700, v, "#111111", "m")
    L = [(zg, 50 + zg.width / 2, y0 + zg.height / 2, 0.0, dalje, False), (b, W - 50 - wb / 2, y0 + zg.height / 2, 0.0, dalje, False)]
    y = y0 + zg.height + 14; hp = 116; p = K.ploca(980, hp, 30, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 28, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 78, T["pitanje"], 600, K.stane(T["pitanje"], 600, 58, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, kraj, True)); y += hp + 14
    ocjena = OTKRIJ[1]                                                   # ocjene za oboje kad je i drugi gotov
    for i in (0, 1):
        yy = y + 75 + i * 164; k = lambda u, s: kartica(K, IGRACI[i], T["odgovori"][i], T["ocjena"][i], u, s, i == 1)
        st = [(-99, 0.0, 0)]
        if i == 0: st += [(OTKRIJ[0] + 2 * j, PUNO[0] * (j + 1) / KORAKA, 1) for j in range(KORAKA)] + [(ocjena, PUNO[0], 2)]
        else: st += [(ocjena + 2 * j, PUNO[1] * (j + 1) / KORAKA, 2) for j in range(KORAKA)]
        for j, (f, u, s) in enumerate(st):
            do = kraj if j == len(st) - 1 else sek(st[j + 1][0]) + 0.35                 # sljedeća se pretopi preko prethodne
            L.append((k(u, s), W / 2, yy, -0.5 if f < 0 else sek(f), do, j == 0))      # samo prvo pojavljivanje iskoči, punjenje trake se pretapa
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 314, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP43", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
