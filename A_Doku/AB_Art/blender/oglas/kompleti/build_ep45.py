# build_ep45.py (22. 12. 2026.) - natpisi za EP45 "Kratka pauza"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, traka s rečenicom (mijenja se tri puta), ispod tri okrugle značke: zemlja, Interrail, Europa. Značka je siva dok vožnja
# nije gotova, a na kraju svakog tipkanja dobije zeleni rub i kvačicu. Sličice u značkama nemaju teksta ni zastave, vrijede za sve jezike.
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s). Bez "3 minute": tri vožnje su 24 pitanja.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(recenice=("Popodne u uredu ...", "Kratka pauza za mozak!", "Gotovo za danas!"), znacke=("Zemlja", "Interrail", "Europa"),
        naslov="Kratka pauza bez skrolanja", podnaslov="3 besplatne vožnje svaki dan"),
    "de": dict(recenice=("Nachmittag im Büro ...", "Kurze Pause für den Kopf!", "Fertig für heute!"), znacke=("Land", "Interrail", "Europa"),
        naslov="Kurze Pause ohne Scrollen", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "az": dict(recenice=("Ofisdə günortadan sonra...", "Beyin üçün qısa fasilə!", "Bu günlük bu qədər!"), znacke=("Ölkə", "Interrail", "Avropa"),
        naslov="Ekranı sürüşdürmədən qısa fasilə", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(recenice=("Следобед в офиса...", "Кратка почивка за ума!", "Готово за днес!"), znacke=("Държава", "Interrail", "Европа"),
        naslov="Кратка почивка без скролване", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(recenice=("Popodne u uredu...", "Kratka pauza za mozak!", "Gotovo za danas!"), znacke=("Zemlja", "Interrail", "Evropa"),
        naslov="Kratka pauza bez skrolanja", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(recenice=("Tarda a l’oficina...", "Pausa curta per al cap!", "Per avui, ja està!"), znacke=("País", "Interrail", "Europa"),
        naslov="Una pausa curta sense scroll", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(recenice=("Odpoledne v kanceláři...", "Krátká pauza pro hlavu!", "Pro dnešek hotovo!"), znacke=("Země", "Interrail", "Evropa"),
        naslov="Krátká pauza bez scrollování", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(recenice=("Eftermiddag på kontoret...", "En kort pause til hjernen!", "Færdig for i dag!"), znacke=("Land", "Interrail", "Europa"),
        naslov="En kort pause uden scrolling", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(recenice=("Nachmittag im Büro ...", "Kurze Pause für den Kopf!", "Fertig für heute!"), znacke=("Land", "Interrail", "Europa"),
        naslov="Kurze Pause ohne Scrollen", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(recenice=("Απόγευμα στο γραφείο...", "Μικρό διάλειμμα για το μυαλό!", "Τέλος για σήμερα!"), znacke=("Χώρα", "Interrail", "Ευρώπη"),
        naslov="Μικρό διάλειμμα χωρίς σκρολάρισμα", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(recenice=("Afternoon at the office...", "A quick break for your brain!", "Done for today!"), znacke=("Country", "Interrail", "Europe"),
        naslov="A quick break without scrolling", podnaslov="3 free rides every day"),
    "es": dict(recenice=("Tarde en la oficina...", "¡Pausa corta para la mente!", "¡Listo por hoy!"), znacke=("País", "Interrail", "Europa"),
        naslov="Una pausa corta sin scroll", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(recenice=("Tarde en la oficina...", "¡Pausa corta para la cabeza!", "¡Listo por hoy!"), znacke=("País", "Interrail", "Europa"),
        naslov="Una pausa corta sin scrollear", podnaslov="3 viajes gratis por día"),
    "et": dict(recenice=("Pärastlõuna kontoris...", "Väike paus ajule!", "Tänaseks valmis!"), znacke=("Riik", "Interrail", "Euroopa"),
        naslov="Väike paus ilma kerimata", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(recenice=("Iltapäivä toimistolla...", "Lyhyt tauko aivoille!", "Tältä päivältä valmista!"), znacke=("Maa", "Interrail", "Eurooppa"),
        naslov="Lyhyt tauko ilman skrollausta", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(recenice=("Après-midi au bureau...", "Petite pause pour la tête !", "Fini pour aujourd’hui !"), znacke=("Pays", "Interrail", "Europe"),
        naslov="Une petite pause sans scroller", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(recenice=("Tráthnóna san oifig...", "Sos beag don intinn!", "Sin é don lá inniu!"), znacke=("Tír", "Interrail", "An Eoraip"),
        naslov="Sos beag gan scrollú", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(recenice=("Délután az irodában...", "Rövid szünet az agynak!", "Mára kész!"), znacke=("Ország", "Interrail", "Európa"),
        naslov="Rövid szünet görgetés nélkül", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(recenice=("Կեսօրից հետո գրասենյակում...", "Կարճ դադա՜ր ուղեղի համար", "Այսօրվա համար վե՜րջ"), znacke=("Երկիր", "Interrail", "Եվրոպա"),
        naslov="Կարճ դադար առանց սքրոլի", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(recenice=("Síðdegi á skrifstofunni...", "Stutt pása fyrir heilann!", "Komið gott í dag!"), znacke=("Land", "Interrail", "Evrópa"),
        naslov="Stutt pása án þess að skrolla", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(recenice=("Pomeriggio in ufficio...", "Una breve pausa per la mente!", "Finito per oggi!"), znacke=("Paese", "Interrail", "Europa"),
        naslov="Una breve pausa senza scroll", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(recenice=("ნაშუადღევი ოფისში...", "პატარა შესვენება გონებისთვის!", "დღეისთვის მორჩა!"), znacke=("ქვეყანა", "Interrail", "ევროპა"),
        naslov="პატარა შესვენება სქროლის გარეშე", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(recenice=("Post meridiem in officio...", "Brevis quies mentis!", "Satis hodie!"), znacke=("Patria", "Interrail", "Europa"),
        naslov="Brevis quies, nihil volvendum", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(recenice=("Nomëtteg am Büro...", "Kuerz Paus fir de Kapp!", "Fäerdeg fir haut!"), znacke=("Land", "Interrail", "Europa"),
        naslov="Kuerz Paus ouni Scrollen", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(recenice=("Popietė biure...", "Trumpa pertrauka protui!", "Šiandienai viskas!"), znacke=("Šalis", "Interrail", "Europa"),
        naslov="Trumpa pertrauka be skrolinimo", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(recenice=("Pēcpusdiena birojā...", "Īsa pauze prātam!", "Šodienai viss!"), znacke=("Valsts", "Interrail", "Eiropa"),
        naslov="Īsa pauze bez skrollēšanas", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(recenice=("Попладне во канцеларија...", "Кратка пауза за мозокот!", "Готово за денес!"), znacke=("Земја", "Interrail", "Европа"),
        naslov="Кратка пауза без скролање", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(recenice=("Wara nofsinhar fl-uffiċċju...", "Pawża qasira għall-moħħ!", "Daqshekk għal-lum!"), znacke=("Pajjiż", "Interrail", "Ewropa"),
        naslov="Pawża qasira mingħajr scrolling", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(recenice=("Ettermiddag på kontoret...", "En kort pause for hjernen!", "Ferdig for i dag!"), znacke=("Land", "Interrail", "Europa"),
        naslov="En kort pause uten scrolling", podnaslov="3 gratis turer hver dag"),
    "nl": dict(recenice=("Middag op kantoor...", "Korte pauze voor je hoofd!", "Klaar voor vandaag!"), znacke=("Land", "Interrail", "Europa"),
        naslov="Korte pauze zonder scrollen", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(recenice=("Popołudnie w biurze...", "Krótka przerwa dla głowy!", "Na dziś gotowe!"), znacke=("Kraj", "Interrail", "Europa"),
        naslov="Krótka przerwa bez scrollowania", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(recenice=("Tarde no escritório...", "Pausa rápida para a mente!", "Por hoje é só!"), znacke=("País", "Interrail", "Europa"),
        naslov="Uma pausa rápida sem rolar a tela", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(recenice=("Tarde no escritório...", "Pausa curta para a cabeça!", "Por hoje está feito!"), znacke=("País", "Interrail", "Europa"),
        naslov="Uma pausa curta sem scroll", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(recenice=("După-amiază la birou...", "Pauză scurtă pentru minte!", "Gata pe azi!"), znacke=("Țară", "Interrail", "Europa"),
        naslov="Pauză scurtă fără scroll", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(recenice=("После обеда в офисе...", "Короткая пауза для мозга!", "На сегодня всё!"), znacke=("Страна", "Interrail", "Европа"),
        naslov="Короткая пауза без скроллинга", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(recenice=("Popoludnie v kancelárii...", "Krátka pauza pre hlavu!", "Na dnes hotovo!"), znacke=("Krajina", "Interrail", "Európa"),
        naslov="Krátka pauza bez scrollovania", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(recenice=("Popoldne v pisarni...", "Kratek odmor za možgane!", "Za danes končano!"), znacke=("Država", "Interrail", "Evropa"),
        naslov="Kratek odmor brez skrolanja", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(recenice=("Pasdite në zyrë...", "Pushim i shkurtër për mendjen!", "Mbaruam për sot!"), znacke=("Vendi", "Interrail", "Evropa"),
        naslov="Pushim i shkurtër pa skrolluar", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(recenice=("Popodne u kancelariji...", "Kratka pauza za mozak!", "Gotovo za danas!"), znacke=("Zemlja", "Interrail", "Evropa"),
        naslov="Kratka pauza bez skrolovanja", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(recenice=("Popodne u kancelariji...", "Kratka pauza za mozak!", "Gotovo za danas!"), znacke=("Zemlja", "Interrail", "Evropa"),
        naslov="Kratka pauza bez skrolovanja", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(recenice=("Eftermiddag på kontoret...", "En kort paus för hjärnan!", "Klart för i dag!"), znacke=("Land", "Interrail", "Europa"),
        naslov="En kort paus utan skrollande", podnaslov="3 gratis resor varje dag"),
    "tr": dict(recenice=("Ofiste öğleden sonra...", "Zihnine kısa bir mola!", "Bugünlük bu kadar!"), znacke=("Ülke", "Interrail", "Avrupa"),
        naslov="Ekran kaydırmadan kısa bir mola", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(recenice=("Пообіддя в офісі...", "Коротка пауза для мозку!", "На сьогодні все!"), znacke=("Країна", "Interrail", "Європа"),
        naslov="Коротка пауза без скролінгу", podnaslov="3 безкоштовні поїздки щодня"),
}
RECENICE, ZNACKE = (1, 66, 236), (140, 184, 230)                         # kad počne koja rečenica; kad je koja vožnja gotova
KRAJ_KARTICA, PROMJER = 306, 250


def slicica(K, i, v):
    """0 = pribadača (zemlja), 1 = brzi vlak (Interrail), 2 = raketa u krugu od 12 zvjezdica (Europa); kvadrat v x v"""
    S = 4; im = K.I.new("RGBA", (v * S, v * S), (0, 0, 0, 0)); d = K.D.Draw(im); q = v * S
    if i == 0:
        c, y, r = q / 2, q * 0.38, q * 0.25; d.polygon([(c - r * 0.93, y + r * 0.38), (c + r * 0.93, y + r * 0.38), (c, q * 0.9)], fill="#D9383A")
        d.ellipse((c - r, y - r, c + r, y + r), fill="#D9383A"); d.ellipse((c - r * 0.42, y - r * 0.42, c + r * 0.42, y + r * 0.42), fill="#FFFFFF")
    if i == 2:
        for k in range(12):
            a = k * math.pi / 6; cx, cy, r = q / 2 + math.sin(a) * q * 0.44, q / 2 - math.cos(a) * q * 0.44, q * 0.05
            d.polygon([(cx + math.sin(j * math.pi / 5) * r * (1 if j % 2 == 0 else 0.42), cy - math.cos(j * math.pi / 5) * r * (1 if j % 2 == 0 else 0.42)) for j in range(10)], fill=ON.ZUTA)
    im = im.resize((v, v), K.I.LANCZOS)
    if i: ic = K.vozilo(("schnellzug", "rakete")[i - 1], int(v * (0.92, 0.6)[i - 1])); im.alpha_composite(ic, ((v - ic.width) // 2, (v - ic.height) // 2))
    return im


def znacka(K, i, T, gotova):
    w, P = 316, PROMJER; h = P + 74; im = K.I.new("RGBA", (w, h), (0, 0, 0, 0)); x = (w - P) // 2
    im.alpha_composite(K.ploca(P, P, P // 2, ON.BIJELA, ON.ZELENA if gotova else ON.SIVA, 14 if gotova else 7), (x, 0))
    v = int(P * 0.72); s = slicica(K, i, v)
    if not gotova:                                                       # još nije odvožena: siva i blijeda
        a = s.getchannel("A").point(lambda z: int(z * 0.45)); s = s.convert("L").convert("RGBA"); s.putalpha(a)
    im.alpha_composite(s, (x + (P - v) // 2, (P - v) // 2))
    im.alpha_composite(K.ploca(w, 62, 31, ON.ZELENA if gotova else ON.SIVA), (0, h - 62)); t = "%d/3 %s" % (i + 1, T["znacke"][i])
    K.pisi(K.D.Draw(im), w / 2, h - 18, t, 700, K.stane(t, 700, 40, w - 36), "#FFFFFF", "m")
    if gotova:
        k = K.ploca(84, 84, 42, ON.ZELENA, "#FFFFFF", 6); K.D.Draw(k).line([(24, 43), (37, 56), (61, 30)], fill="#FFFFFF", width=10, joint="curve")
        im.alpha_composite(k, (w - 88, 0))
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 34
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 16
    hp = 124
    for j, r in enumerate(T["recenice"]):
        p = K.ploca(980, hp, 34, ON.BIJELA if j == 0 else ON.PLAVA); K.pisi(K.D.Draw(p), 490, 84, r, 700, K.stane(r, 700, 66, 900), ON.TAMNA if j == 0 else "#FFFFFF", "m")
        L.append((p, W / 2, y + hp / 2, sek(RECENICE[j]) - (0.5 if j == 0 else 0), sek(RECENICE[j + 1]) if j < 2 else kraj, True))
    y += hp + 22
    for i, f in enumerate(ZNACKE):
        for g in (False, True):
            z = znacka(K, i, T, g); L.append((z, W / 2 + (i - 1) * 332, y + z.height / 2, sek(f) if g else -0.5, kraj if g else sek(f) + 0.3, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + PROMJER + 74, 40 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP45", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
