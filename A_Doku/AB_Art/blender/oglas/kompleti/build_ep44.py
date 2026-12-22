# build_ep44.py (22. 12. 2026.) - natpisi za EP44 "Tko poznaje susjede"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje, ispod semafor s tri igrača u bojama njihovih dugmadi. Red prvo čeka (tri točkice), na pritisak dugmeta pokaže
# odgovor, a kad vozilo stane i ocjenu. Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# jela su iz tri različite susjedne zemlje; u svakom jeziku birati prema njegovim susjedima (česti, rijetki, vrlo rijetki odgovor)
TEKST = {
    "hr": dict(pitanje="Navedi jelo iz susjedne zemlje.", odgovori=("Ćevapi", "Gulaš", "Potica"), ocjene=("Često", "Rijetko", "Super rijetko!"),
        naslov="Koliko poznaješ svoje susjede?", podnaslov="3 besplatne vožnje svaki dan"),
    "de": dict(pitanje="Nenne ein Gericht aus einem Nachbarland.", odgovori=("Wiener Schnitzel", "Raclette", "Smørrebrød"), ocjene=("Häufig", "Selten", "Superselten!"),
        naslov="Wie gut kennst du deine Nachbarn?", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "az": dict(pitanje="Qonşu ölkədən bir yemək adı çək.", odgovori=("Dönər", "Xaçapuri", "Qormə səbzi"), ocjene=("Tez-tez", "Nadir", "Super nadir!"),
        naslov="Qonşularını nə qədər tanıyırsan?", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(pitanje="Назови ястие от съседна страна.", odgovori=("Дюнер", "Сувлаки", "Папанаши"), ocjene=("Често", "Рядко", "Супер рядко!"),
        naslov="Добре ли познаваш съседите си?", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(pitanje="Navedi jelo iz susjedne zemlje.", odgovori=("Pašticada", "Mućkalica", "Jagnjetina u mlijeku"), ocjene=("Često", "Rijetko", "Super rijetko!"),
        naslov="Koliko poznaješ svoje susjede?", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(pitanje="Digues un plat d’un país veí.", odgovori=("Quiche", "Francesinha", "Caçolet"), ocjene=("Habitual", "Rara", "Superrara!"),
        naslov="Coneixes bé els teus veïns?", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(pitanje="Jmenuj jídlo ze sousední země.", odgovori=("Brynzové halušky", "Žurek", "Tafelspitz"), ocjene=("Častá", "Vzácná", "Supervzácná!"),
        naslov="Jak dobře znáš své sousedy?", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(pitanje="Nævn en ret fra et naboland.", odgovori=("Currywurst", "Köttbullar", "Fårikål"), ocjene=("Almindeligt", "Sjældent", "Supersjældent!"),
        naslov="Hvor godt kender du nabolandene?", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(pitanje="Nenne ein Gericht aus einem Nachbarland.", odgovori=("Pizza", "Flammkuchen", "Käsknöpfle"), ocjene=("Häufig", "Selten", "Superselten!"),
        naslov="Wie gut kennst du deine Nachbarn?", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(pitanje="Πες ένα φαγητό από γειτονική χώρα.", odgovori=("Ντονέρ", "Σόπσκα σαλάτα", "Ταβέ κόσι"), ocjene=("Συχνή", "Σπάνια", "Σούπερ σπάνια!"),
        naslov="Πόσο καλά ξέρεις τους γείτονές σου;", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(pitanje="Name a dish from a neighbouring country.", odgovori=("Crêpes", "Irish stew", "Moules-frites"), ocjene=("Common", "Rare", "Super rare!"),
        naslov="How well do you know your neighbours?", podnaslov="3 free rides every day"),
    "es": dict(pitanje="Di un plato de un país vecino.", odgovori=("Crepes", "Cuscús", "Francesinha"), ocjene=("Frecuente", "Rara", "¡Superrara!"),
        naslov="¿Conoces bien a tus vecinos?", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(pitanje="Decí un plato de un país vecino.", odgovori=("Feijoada", "Chivito uruguayo", "Silpancho"), ocjene=("Frecuente", "Rara", "¡Superrara!"),
        naslov="¿Conocés bien a tus vecinos?", podnaslov="3 viajes gratis por día"),
    "et": dict(pitanje="Nimeta üks naaberriigi roog.", odgovori=("Karjala pirukas", "Köttbullar", "Sklandrausis"), ocjene=("Sage", "Haruldane", "Üliharuldane!"),
        naslov="Kui hästi tunned oma naabreid?", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(pitanje="Nimeä naapurimaan ruokalaji.", odgovori=("Janssoninkiusaus", "Surströmming", "Fårikål"), ocjene=("Yleinen", "Harvinainen", "Superharvinainen!"),
        naslov="Kuinka hyvin tunnet naapurimaasi?", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(pitanje="Cite un plat d’un pays voisin.", odgovori=("Pizza", "Paella", "Waterzooi"), ocjene=("Fréquent", "Rare", "Super rare !"),
        naslov="Connais-tu bien tes voisins ?", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(pitanje="Ainmnigh mias ó thír chomharsanachta.", odgovori=("Maróg Yorkshire", "Haggis", "Cawl"), ocjene=("Coitianta", "Annamh", "Fíorannamh!"),
        naslov="An bhfuil aithne agat ar do chomharsana?", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(pitanje="Mondj egy szomszédos országbeli ételt.", odgovori=("Bécsi szelet", "Csevapcsicsa", "Gibanica"), ocjene=("Gyakori", "Ritka", "Szuper ritka!"),
        naslov="Mennyire ismered a szomszédaidat?", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(pitanje="Նշիր մի ուտեստ հարևան երկրից։", odgovori=("Խաչապուրի", "Խինկալի", "Ղորմե սաբզի"), ocjene=("Հաճախ", "Հազվադեպ", "Շատ հազվադեպ"),
        naslov="Լա՞վ ես ճանաչում հարևաններիդ", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(pitanje="Nefndu rétt frá nágrannalandi.", odgovori=("Smurbrauð", "Haggis", "Skerpikjöt"), ocjene=("Algengt", "Sjaldgæft", "Ofursjaldgæft!"),
        naslov="Hversu vel þekkirðu nágrannalöndin?", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(pitanje="Nomina un piatto di un Paese vicino.", odgovori=("Crêpes", "Wiener Schnitzel", "Potica"), ocjene=("Comune", "Rara", "Super rara!"),
        naslov="Quanto conosci i tuoi vicini?", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(pitanje="დაასახელე მეზობელი ქვეყნის კერძი.", odgovori=("დონერი", "ქუთაბი", "ღაფამა"), ocjene=("ხშირად", "იშვიათად", "ძალიან იშვიათად!"),
        naslov="კარგად იცნობ მეზობლებს?", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(pitanje="Nomina cibum terrae vicinae.", odgovori=("Crispae", "Caseus liquatus", "Potica"), ocjene=("Frequens", "Rarum", "Rarissimum!"),
        naslov="Quam bene vicinos tuos novisti?", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(pitanje="Nenn e Plat aus engem Nopeschland.", odgovori=("Currywurscht", "Quiche Lorraine", "Waterzooi"), ocjene=("Heefeg", "Rar", "Super rar!"),
        naslov="Wéi gutt kenns du deng Noperen?", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(pitanje="Įvardyk kaimyninės šalies patiekalą.", odgovori=("Bigosas", "Žurekas", "Sklandrausis"), ocjene=("Dažnas", "Retas", "Itin retas!"),
        naslov="Ar gerai pažįsti savo kaimynus?", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(pitanje="Nosauc kaimiņvalsts ēdienu.", odgovori=("Cepelīni", "Šakotis", "Mulgi putra"), ocjene=("Bieža", "Reta", "Superreta!"),
        naslov="Cik labi pazīsti savus kaimiņus?", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(pitanje="Наведи јадење од соседна земја.", odgovori=("Гирос", "Муќкалица", "Таве коси"), ocjene=("Често", "Ретко", "Супер ретко!"),
        naslov="Колку ги познаваш своите соседи?", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(pitanje="Semmi platt minn pajjiż ġar.", odgovori=("Pizza", "Kuskus", "Brik"), ocjene=("Komuni", "Rari", "Rari ħafna!"),
        naslov="Kemm taf lill-ġirien tiegħek?", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(pitanje="Nevn en rett fra et naboland.", odgovori=("Köttbullar", "Smørrebrød", "Karelsk pirog"), ocjene=("Vanlig", "Sjeldent", "Supersjeldent!"),
        naslov="Hvor godt kjenner du nabolandene?", podnaslov="3 gratis turer hver dag"),
    "nl": dict(pitanje="Noem een gerecht uit een buurland.", odgovori=("Currywurst", "Stoofvlees", "Waterzooi"), ocjene=("Vaak", "Zeldzaam", "Superzeldzaam!"),
        naslov="Hoe goed ken je je buurlanden?", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(pitanje="Wymień danie z sąsiedniego kraju.", odgovori=("Knedliki", "Cepeliny", "Banusz"), ocjene=("Częsta", "Rzadka", "Super rzadka!"),
        naslov="Jak dobrze znasz swoich sąsiadów?", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(pitanje="Diga um prato de um país vizinho.", odgovori=("Ceviche", "Arepa", "Chivito"), ocjene=("Comum", "Rara", "Super-rara!"),
        naslov="Você conhece bem seus vizinhos?", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(pitanje="Diz um prato de um país vizinho.", odgovori=("Paella", "Tortilha", "Salmorejo"), ocjene=("Frequente", "Rara", "Super-rara!"),
        naslov="Conheces bem os teus vizinhos?", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(pitanje="Numește o mâncare dintr-o țară vecină.", odgovori=("Gulaș", "Pljeskavica", "Kavarma"), ocjene=("Frecvent", "Rar", "Superrar!"),
        naslov="Cât de bine îți cunoști vecinii?", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(pitanje="Назови блюдо соседней страны.", odgovori=("Хачапури", "Драники", "Калакукко"), ocjene=("Часто", "Редко", "Суперредко!"),
        naslov="Хорошо ли ты знаешь соседей?", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(pitanje="Povedz jedlo zo susednej krajiny.", odgovori=("Sviečková", "Žurek", "Banoš"), ocjene=("Častá", "Vzácna", "Supervzácna!"),
        naslov="Ako dobre poznáš svojich susedov?", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(pitanje="Povej jed iz sosednje države.", odgovori=("Pica", "Golaž", "Pašticada"), ocjene=("Pogosto", "Redko", "Super redko!"),
        naslov="Kako dobro poznaš svoje sosede?", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(pitanje="Thuaj një gatim nga një vend fqinj.", odgovori=("Giros", "Tavçe gravçe", "Priganica"), ocjene=("E shpeshtë", "E rrallë", "Super e rrallë!"),
        naslov="Sa mirë i njeh fqinjët e tu?", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(pitanje="Navedi jelo iz susedne zemlje.", odgovori=("Gulaš", "Tavče gravče", "Papanaši"), ocjene=("Često", "Retko", "Super retko!"),
        naslov="Koliko poznaješ svoje susede?", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(pitanje="Navedi jelo iz susjedne zemlje.", odgovori=("Ćevapi", "Soparnik", "Tave kosi"), ocjene=("Često", "Rijetko", "Super rijetko!"),
        naslov="Koliko poznaješ svoje susjede?", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(pitanje="Nämn en rätt från ett grannland.", odgovori=("Smørrebrød", "Karelska piroger", "Fårikål"), ocjene=("Vanligt", "Sällsynt", "Supersällsynt!"),
        naslov="Hur väl känner du dina grannländer?", podnaslov="3 gratis resor varje dag"),
    "tr": dict(pitanje="Komşu bir ülkeden bir yemek söyle.", odgovori=("Haçapuri", "Şopska salatası", "Fesencan"), ocjene=("Sık", "Nadir", "Süper nadir!"),
        naslov="Komşularını ne kadar tanıyorsun?", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(pitanje="Назви страву із сусідньої країни.", odgovori=("Гуляш", "Журек", "Плацинда"), ocjene=("Часто", "Рідко", "Суперрідко!"),
        naslov="Чи добре ти знаєш сусідів?", podnaslov="3 безкоштовні поїздки щодня"),
}
IGRACI = (("Wie", "#1F6FE0", "bus", 40, 56), ("Little Q", "#17A05A", "auto", 90, 126), ("Weit", "#D9383A", "rakete", 168, 222))   # ime, boja dugmeta, vozilo, odgovor, ocjena
KRAJ_KARTICA, RED = 306, 112


def red_igraca(K, i, T, stanje):
    """stanje: 0 = čeka, 1 = odgovorio, 2 = vozilo je stalo, vidi se ocjena"""
    ime, boja, voz, _, _ = IGRACI[i]; w, h = 980, RED; jak = i == 2 and stanje == 2
    im = K.ploca(w, h, 28, ON.BIJELA, ON.ZUTA if jak else boja, 11 if jak else 5); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(196, 62, 31, boja), (26, (h - 62) // 2)); K.pisi(d, 124, h // 2 + 13, ime, 700, 37, "#FFFFFF", "m")
    if stanje == 0:
        for j in range(3): d.ellipse((252 + j * 34, h // 2 - 9, 270 + j * 34, h // 2 + 9), fill=ON.SIVA)
        return im
    o = T["odgovori"][i]; ic = K.vozilo(voz, 90); im.alpha_composite(ic, (w - 34 - ic.width, (h - ic.height) // 2))
    if stanje == 1: K.pisi(d, 250, h // 2 + 19, o, 700, K.stane(o, 700, 54, 540), ON.TAMNA)
    else:
        K.pisi(d, 250, 52, o, 700, K.stane(o, 700, 48, 540), ON.TAMNA)
        K.pisi(d, 250, 88, T["ocjene"][i], 700 if jak else 600, K.stane(T["ocjene"][i], 700, 34, 540), ON.ZELENA if jak else ON.SIVA)
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 30
    L = [(zg, 50 + zg.width / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 12
    hp = 112; p = K.ploca(980, hp, 30, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 28, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 76, T["pitanje"], 600, K.stane(T["pitanje"], 600, 57, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, kraj, True)); y += hp + 12
    for i, (_, _, _, od, oc) in enumerate(IGRACI):
        yy = y + RED / 2 + i * (RED + 10); vr = (-0.5, sek(od), sek(oc), kraj)
        for s in (0, 1, 2): L.append((red_igraca(K, i, T, s), W / 2, yy, vr[s], vr[s + 1] + (0.35 if s < 2 else 0), s == 0))      # sljedeće stanje pretopi se preko prethodnog
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 3 * RED + 20, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP44", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
