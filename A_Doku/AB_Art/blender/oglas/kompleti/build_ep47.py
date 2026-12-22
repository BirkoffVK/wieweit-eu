# build_ep47.py (22. 12. 2026.) - natpisi za EP47 "Kočenje u busu" (Učenje); alat i naredbe: oglas_natpisi.py
# Raspored: logo, kartica s riječju (linija 7, par jezika, odgovor se tipka i zapne kad bus zakoči, pa postane zelen), ispod traka linije
# sa zonama A1-B2 na kojoj vlakić nakon točnog odgovora ode TOČNO jednu stanicu dalje. Riječ: baza W-07-0152 (raskrižje = die Kreuzung).
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(par="HR → DE", linija="Grad i priroda", rijec="raskrižje", odgovor="die Kreuzung", prije="Točan odgovor = stanicu dalje", poslije="Stanicu dalje!",
        naslov="Uči riječi usput - bez gramatike", podnaslov="Više od 5.000 riječi - prve lekcije besplatne"),
    "de": dict(par="DE → EN", linija="Stadt & Natur", rijec="die Kreuzung", odgovor="junction", prije="Richtige Antwort = eine Station weiter", poslije="Eine Station weiter!",
        naslov="Lerne Wörter unterwegs - ohne Grammatik", podnaslov="Über 5.000 Wörter - erste Lektionen kostenlos"),
    "az": dict(par="AZ → DE", linija="Şəhər və təbiət", rijec="qovşaq", odgovor="die Kreuzung", prije="Düzgün cavab = bir stansiya irəli", poslije="Bir stansiya irəli!",
        naslov="Yolda söz öyrən - qrammatikasız", podnaslov="5000-dən çox söz - ilk dərslər pulsuz"),
    "bg": dict(par="BG → DE", linija="Град и природа", rijec="кръстовище", odgovor="die Kreuzung", prije="Верен отговор = една станция напред", poslije="Една станция напред!",
        naslov="Учи думи по пътя - без граматика", podnaslov="Над 5000 думи - първите уроци са безплатни"),
    "bs": dict(par="BS → DE", linija="Grad i priroda", rijec="raskrsnica", odgovor="die Kreuzung", prije="Tačan odgovor = stanicu dalje", poslije="Stanicu dalje!",
        naslov="Uči riječi usput - bez gramatike", podnaslov="Više od 5.000 riječi - prve lekcije besplatne"),
    "ca": dict(par="CA → DE", linija="Ciutat i natura", rijec="el creuament", odgovor="die Kreuzung", prije="Resposta correcta = una estació més", poslije="Una estació més!",
        naslov="Aprèn paraules pel camí - sense gramàtica", podnaslov="Més de 5.000 paraules - primeres lliçons gratis"),
    "cs": dict(par="CS → DE", linija="Město & příroda", rijec="křižovatka", odgovor="die Kreuzung", prije="Správná odpověď = o stanici dál", poslije="O stanici dál!",
        naslov="Uč se slovíčka cestou - bez gramatiky", podnaslov="Přes 5 000 slovíček - první lekce zdarma"),
    "da": dict(par="DA → DE", linija="By & natur", rijec="et kryds", odgovor="die Kreuzung", prije="Rigtigt svar = én station videre", poslije="Én station videre!",
        naslov="Lær ord undervejs - uden grammatik", podnaslov="Over 5.000 ord - de første lektioner er gratis"),
    "de-CH": dict(par="DE → EN", linija="Stadt & Natur", rijec="die Kreuzung", odgovor="junction", prije="Richtige Antwort = eine Station weiter", poslije="Eine Station weiter!",
        naslov="Lerne Wörter unterwegs - ohne Grammatik", podnaslov="Über 5’000 Wörter - erste Lektionen kostenlos"),
    "el": dict(par="EL → DE", linija="Πόλη & φύση", rijec="η διασταύρωση", odgovor="die Kreuzung", prije="Σωστή απάντηση = έναν σταθμό παραπέρα", poslije="Έναν σταθμό παραπέρα!",
        naslov="Μάθε λέξεις στον δρόμο - χωρίς γραμματική", podnaslov="Πάνω από 5.000 λέξεις - πρώτα μαθήματα δωρεάν"),
    "en": dict(par="EN → DE", linija="Town & nature", rijec="junction", odgovor="die Kreuzung", prije="Right answer = one station further", poslije="One station further!",
        naslov="Learn words on the go - no grammar", podnaslov="Over 5,000 words - first lessons free"),
    "es": dict(par="ES → DE", linija="Ciudad y naturaleza", rijec="el cruce", odgovor="die Kreuzung", prije="Respuesta correcta = una estación más", poslije="¡Una estación más!",
        naslov="Aprende palabras de camino - sin gramática", podnaslov="Más de 5000 palabras - primeras lecciones gratis"),
    "es-AR": dict(par="ES → DE", linija="Ciudad y naturaleza", rijec="el cruce", odgovor="die Kreuzung", prije="Respuesta correcta = una estación más", poslije="¡Una estación más!",
        naslov="Aprendé palabras en el viaje - sin gramática", podnaslov="Más de 5.000 palabras - primeras lecciones gratis"),
    "et": dict(par="ET → DE", linija="Linn & loodus", rijec="ristmik", odgovor="die Kreuzung", prije="Õige vastus = üks jaam edasi", poslije="Üks jaam edasi!",
        naslov="Õpi sõnu teel olles - ilma grammatikata", podnaslov="Üle 5000 sõna - esimesed tunnid tasuta"),
    "fi": dict(par="FI → DE", linija="Kaupunki ja luonto", rijec="risteys", odgovor="die Kreuzung", prije="Oikea vastaus = yksi asema eteenpäin", poslije="Yksi asema eteenpäin!",
        naslov="Opi sanoja matkalla - ilman kielioppia", podnaslov="Yli 5 000 sanaa - ensimmäiset oppitunnit ilmaisia"),
    "fr": dict(par="FR → DE", linija="Ville & nature", rijec="le carrefour", odgovor="die Kreuzung", prije="Bonne réponse = une station de plus", poslije="Une station de plus !",
        naslov="Apprends des mots en route - sans grammaire", podnaslov="Plus de 5 000 mots - premières leçons gratuites"),
    "ga": dict(par="GA → DE", linija="Cathair & dúlra", rijec="an crosbhealach", odgovor="die Kreuzung", prije="Freagra ceart = stáisiún amháin ar aghaidh", poslije="Stáisiún amháin ar aghaidh!",
        naslov="Focail ar an mbealach - gan ghramadach", podnaslov="5,000+ focal - na chéad cheachtanna saor in aisce"),
    "hu": dict(par="HU → DE", linija="Város & természet", rijec="kereszteződés", odgovor="die Kreuzung", prije="Helyes válasz = egy állomással tovább", poslije="Egy állomással tovább!",
        naslov="Tanulj szavakat útközben - nyelvtan nélkül", podnaslov="Több mint 5000 szó - az első leckék ingyenesek"),
    "hy": dict(par="HY → DE", linija="Քաղաք և բնություն", rijec="խաչմերուկ", odgovor="die Kreuzung", prije="Ճիշտ պատասխան = մեկ կայարան առաջ", poslije="Մեկ կայարան առա՜ջ",
        naslov="Բառեր ճանապարհին - առանց քերականության", podnaslov="5000-ից ավելի բառ - առաջին դասերն անվճար են"),
    "is": dict(par="IS → DE", linija="Borg & náttúra", rijec="gatnamót", odgovor="die Kreuzung", prije="Rétt svar = einni stöð lengra", poslije="Einni stöð lengra!",
        naslov="Lærðu orð á ferðinni - án málfræði", podnaslov="Yfir 5.000 orð - fyrstu kennslustundir ókeypis"),
    "it": dict(par="IT → DE", linija="Città & natura", rijec="l’incrocio", odgovor="die Kreuzung", prije="Risposta giusta = una fermata avanti", poslije="Una fermata avanti!",
        naslov="Impara parole in viaggio - senza grammatica", podnaslov="Oltre 5.000 parole - prime lezioni gratis"),
    "ka": dict(par="KA → DE", linija="ქალაქი და ბუნება", rijec="გზაჯვარედინი", odgovor="die Kreuzung", prije="სწორი პასუხი = ერთი სადგურით წინ", poslije="ერთი სადგურით წინ!",
        naslov="სიტყვები გზაში - გრამატიკის გარეშე", podnaslov="5000+ სიტყვა - პირველი გაკვეთილები უფასოა"),
    "lb": dict(par="LB → EN", linija="Stad & Natur", rijec="d’Kräizung", odgovor="junction", prije="Richteg Äntwert = eng Statioun weider", poslije="Eng Statioun weider!",
        naslov="Léier Wierder ënnerwee - ouni Grammatik", podnaslov="Iwwer 5.000 Wierder - éischt Lektioune gratis"),
    "lt": dict(par="LT → DE", linija="Miestas ir gamta", rijec="sankryža", odgovor="die Kreuzung", prije="Teisingas atsakymas = viena stotimi toliau", poslije="Viena stotimi toliau!",
        naslov="Mokykis žodžių pakeliui - be gramatikos", podnaslov="5000+ žodžių - pirmosios pamokos nemokamos"),
    "lv": dict(par="LV → DE", linija="Pilsēta un daba", rijec="krustojums", odgovor="die Kreuzung", prije="Pareiza atbilde = par vienu staciju tālāk", poslije="Par vienu staciju tālāk!",
        naslov="Mācies vārdus pa ceļam - bez gramatikas", podnaslov="5000+ vārdu - pirmās nodarbības bez maksas"),
    "mk": dict(par="MK → DE", linija="Град и природа", rijec="раскрсница", odgovor="die Kreuzung", prije="Точен одговор = една станица понатаму", poslije="Една станица понатаму!",
        naslov="Учи зборови попат - без граматика", podnaslov="Над 5.000 зборови - првите лекции се бесплатни"),
    "mt": dict(par="MT → DE", linija="Belt & natura", rijec="salib it-toroq", odgovor="die Kreuzung", prije="Risposta tajba = stazzjon ’il quddiem", poslije="Stazzjon ’il quddiem!",
        naslov="Tgħallem kliem fit-triq - bla grammatika", podnaslov="Aktar minn 5,000 kelma - l-ewwel lezzjonijiet b’xejn"),
    "nb": dict(par="NO → DE", linija="By & natur", rijec="et kryss", odgovor="die Kreuzung", prije="Riktig svar = én stasjon videre", poslije="Én stasjon videre!",
        naslov="Lær ord på veien - uten grammatikk", podnaslov="Over 5000 ord - de første leksjonene er gratis"),
    "nl": dict(par="NL → DE", linija="Stad & natuur", rijec="het kruispunt", odgovor="die Kreuzung", prije="Goed antwoord = één station verder", poslije="Eén station verder!",
        naslov="Leer woorden onderweg - zonder grammatica", podnaslov="Meer dan 5.000 woorden - eerste lessen gratis"),
    "pl": dict(par="PL → DE", linija="Miasto & natura", rijec="skrzyżowanie", odgovor="die Kreuzung", prije="Dobra odpowiedź = o stację dalej", poslije="O stację dalej!",
        naslov="Ucz się słówek w drodze - bez gramatyki", podnaslov="Ponad 5000 słówek - pierwsze lekcje za darmo"),
    "pt-BR": dict(par="PT → DE", linija="Cidade e natureza", rijec="o cruzamento", odgovor="die Kreuzung", prije="Resposta certa = uma estação à frente", poslije="Uma estação à frente!",
        naslov="Aprenda palavras no caminho - sem gramática", podnaslov="Mais de 5.000 palavras - primeiras lições grátis"),
    "pt-PT": dict(par="PT → DE", linija="Cidade & natureza", rijec="o cruzamento", odgovor="die Kreuzung", prije="Resposta certa = uma estação à frente", poslije="Uma estação à frente!",
        naslov="Aprende palavras no caminho - sem gramática", podnaslov="Mais de 5000 palavras - primeiras lições grátis"),
    "ro": dict(par="RO → DE", linija="Oraș și natură", rijec="intersecție", odgovor="die Kreuzung", prije="Răspuns corect = o stație mai departe", poslije="O stație mai departe!",
        naslov="Învață cuvinte pe drum - fără gramatică", podnaslov="Peste 5.000 de cuvinte - primele lecții gratuite"),
    "ru": dict(par="RU → DE", linija="Город и природа", rijec="перекрёсток", odgovor="die Kreuzung", prije="Верный ответ = на станцию дальше", poslije="На станцию дальше!",
        naslov="Учи слова в пути - без грамматики", podnaslov="Более 5000 слов - первые уроки бесплатно"),
    "sk": dict(par="SK → DE", linija="Mesto a príroda", rijec="križovatka", odgovor="die Kreuzung", prije="Správna odpoveď = o stanicu ďalej", poslije="O stanicu ďalej!",
        naslov="Uč sa slovíčka cestou - bez gramatiky", podnaslov="Vyše 5 000 slovíčok - prvé lekcie zadarmo"),
    "sl": dict(par="SL → DE", linija="Mesto in narava", rijec="križišče", odgovor="die Kreuzung", prije="Pravilen odgovor = postajo dlje", poslije="Postajo dlje!",
        naslov="Uči se besed spotoma - brez slovnice", podnaslov="Več kot 5.000 besed - prve lekcije brezplačne"),
    "sq": dict(par="SQ → DE", linija="Qyteti & natyra", rijec="kryqëzim", odgovor="die Kreuzung", prije="Përgjigje e saktë = një stacion më tej", poslije="Një stacion më tej!",
        naslov="Mëso fjalë rrugës - pa gramatikë", podnaslov="Mbi 5.000 fjalë - mësimet e para falas"),
    "sr": dict(par="SR → DE", linija="Grad & priroda", rijec="raskrsnica", odgovor="die Kreuzung", prije="Tačan odgovor = stanicu dalje", poslije="Stanicu dalje!",
        naslov="Uči reči usput - bez gramatike", podnaslov="Više od 5.000 reči - prve lekcije besplatne"),
    "sr-ME": dict(par="ME → DE", linija="Grad & priroda", rijec="raskrsnica", odgovor="die Kreuzung", prije="Tačan odgovor = stanicu dalje", poslije="Stanicu dalje!",
        naslov="Uči riječi usput - bez gramatike", podnaslov="Više od 5.000 riječi - prve lekcije besplatne"),
    "sv": dict(par="SV → DE", linija="Stad & natur", rijec="en korsning", odgovor="die Kreuzung", prije="Rätt svar = en station vidare", poslije="En station vidare!",
        naslov="Lär dig ord på vägen - utan grammatik", podnaslov="Över 5 000 ord - de första lektionerna gratis"),
    "tr": dict(par="TR → DE", linija="Şehir ve doğa", rijec="kavşak", odgovor="die Kreuzung", prije="Doğru cevap = bir durak ileri", poslije="Bir durak ileri!",
        naslov="Yolda kelime öğren - gramer yok", podnaslov="5.000’den fazla kelime - ilk dersler ücretsiz"),
    "uk": dict(par="UA → DE", linija="Місто й природа", rijec="перехрестя", odgovor="die Kreuzung", prije="Правильна відповідь = на станцію далі", poslije="На станцію далі!",
        naslov="Вчи слова дорогою - без граматики", podnaslov="Понад 5000 слів - перші уроки безкоштовно"),
}
LINIJA, BOJA_LINIJE = "7", "#00968f"
TIPKA, TOCNO, VLAK = (26, 60), 152, (178, 200)                           # tipkanje; odgovor pozeleni; vlakić vozi
KRAJ_KARTICA, STANICA, OD_ST = 306, 8, 2                                 # 8 stanica, po dvije u zoni; vlakić kreće s prve u A2
sek = lambda f: (f - 1) / ON.FPS


def kartica(K, T, upisano, tocno):
    w, h = 980, 254; im = K.ploca(w, h, 40, ON.BIJELA, ON.ZELENA if tocno else BOJA_LINIJE, 12 if tocno else 7); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(64, 64, 32, BOJA_LINIJE), (36, 26)); K.pisi(d, 68, 73, LINIJA, 700, 42, "#FFFFFF", "m")
    wp = int(K.sirina(T["par"], 700, 38)) + 52; im.alpha_composite(K.ploca(wp, 64, 32, ON.PLAVA), (w - 36 - wp, 26)); K.pisi(d, w - 36 - wp / 2, 72, T["par"], 700, 38, "#FFFFFF", "m")
    K.pisi(d, 118, 73, T["linija"], 600, K.stane(T["linija"], 600, 44, w - 36 - wp - 24 - 118), ON.TAMNA)
    K.pisi(d, 40, 192, T["rijec"], 700, K.stane(T["rijec"], 700, 66, 372), ON.TAMNA)
    px, pw = 440, 504; im.alpha_composite(K.ploca(pw, 112, 28, ON.ZELENA if tocno else (236, 241, 242, 255), None if tocno else ON.SIVA, 0 if tocno else 4), (px, 118))
    v = K.stane(T["odgovor"], 700, 62, pw - (130 if tocno else 60)); K.pisi(d, px + 28, 194, upisano, 700, v, "#FFFFFF" if tocno else ON.TAMNA)
    if tocno: d.line([(px + pw - 88, 176), (px + pw - 66, 200), (px + pw - 26, 150)], fill="#FFFFFF", width=13, joint="curve")
    else: x = px + 32 + K.sirina(upisano, 700, v); d.rectangle((x, 144, x + 5, 204), fill=ON.PLAVA)
    return im


X_ST = lambda i: 50 + 70 + i * (980 - 140) / (STANICA - 1)               # x stanice u kadru


def linija(K, T, gotova):
    w, h = 980, 244; im = K.ploca(w, h, 40, ON.BIJELA); d = K.D.Draw(im); y = 172; n = OD_ST + (1 if gotova else 0); x = lambda i: X_ST(i) - 50
    t = T["poslije" if gotova else "prije"]; K.pisi(d, w / 2, 54, t, 700, K.stane(t, 700, 44 if gotova else 40, w - 80), ON.ZELENA if gotova else ON.TAMNA, "m")
    d.line((x(0), y, x(STANICA - 1), y), fill="#C9D2D5", width=12); d.line((x(0), y, x(n), y), fill=BOJA_LINIJE, width=16)
    S = 3
    for i in range(STANICA):
        r = 17; q = K.ploca(2 * r * 1, 2 * r, r, BOJA_LINIJE if i <= n else "#FFFFFF", BOJA_LINIJE if i <= n else "#9AA8AD", 6); im.alpha_composite(q, (int(x(i)) - r, y - r))
    for j, z in enumerate(("A1", "A2", "B1", "B2")): K.pisi(d, (x(2 * j) + x(2 * j + 1)) / 2, y + 54, z, 700, 34, ON.TAMNA if j <= 1 else ON.SIVA, "m")
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 34
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 16
    o = T["odgovor"]; m = max(1, len(o) - 3); kor = [(1, "")] + [(TIPKA[0] + (TIPKA[1] - TIPKA[0]) * i / m, o[:i + 1]) for i in range(m)]     # zapne na zadnja tri slova
    for i, (f, u) in enumerate(kor):
        k = kartica(K, T, u, False); do = sek(kor[i + 1][0]) if i + 1 < len(kor) else sek(TOCNO); L.append((k, W / 2, y + k.height / 2, sek(f) - 0.5, do + 0.5, False))
    k = kartica(K, T, o, True); L.append((k, W / 2, y + k.height / 2, sek(TOCNO), kraj, True)); y += k.height + 16
    for g in (False, True):
        k = linija(K, T, g); L.append((k, W / 2, y + k.height / 2, sek(VLAK[1]) if g else -0.5, kraj if g else sek(VLAK[1]) + 0.5, False))
    v = K.vozilo("zug", 88); a, b = X_ST(OD_ST), X_ST(OD_ST + 1)
    def xv(t): u = min(1.0, max(0.0, (t - sek(VLAK[0])) / (sek(VLAK[1]) - sek(VLAK[0])))); return a + (b - a) * u * u * (3 - 2 * u)
    L.append((v, xv, y + 172 - 8 - v.height / 2, -0.5, kraj, False))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 244, 40 + k.height)); return KV, L


_nalijepi = ON.__dict__.get("_nalijepi_osnovni") or ON.nalijepi; ON._nalijepi_osnovni = _nalijepi


def nalijepi(kadar, L, t):
    """x smije biti funkcija vremena (vlakić); kartice istog mjesta: vrijedi samo zadnja koja je počela (inače bi se tipkanje udvojilo)"""
    zadnja = {}
    for i, l in enumerate(L):
        if not callable(l[1]) and l[3] is not None and t >= l[3] + (0.5 if not l[5] and l[3] != 0.0 else 0.0): zadnja[round(l[2])] = i
    aktivni = [l for i, l in enumerate(L) if callable(l[1]) or zadnja.get(round(l[2])) == i or (l[5] and t >= l[3])]
    return _nalijepi(kadar, [(k, x(t) if callable(x) else x, y, t0, t1, s) for k, x, y, t0, t1, s in aktivni], t)


ON.pripremi = pripremi; ON.nalijepi = nalijepi                           # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP47", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
