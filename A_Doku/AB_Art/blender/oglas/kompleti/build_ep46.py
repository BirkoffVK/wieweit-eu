# build_ep46.py (22. 12. 2026.) - natpisi za EP46 "Mozak prije i poslije prve kave"; alat i naredbe: oglas_natpisi.py
# Mijenjaju se samo TEKST i CONFIG; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
#   python build_ep46.py --jezik de          -> njemačka verzija (bez --jezik: hr); novi jezik = novi blok u TEKST
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje i odgovori: napisao Claude (Kresimir 22. 12.: smije); isti put od oko 500 km -> pješice +7 km, raketa +87 km (V-46, dio B)
# nazivi vozila i rečenica o rijetkosti kao u aplikaciji (ui_texte: fahrzeug.zu_fuss, fahrzeug.rakete, worker.heute_text)
TEKST = dict(
    hr=dict(pitanje="Nabroji topli napitak.", prije="Prije kave", kava="Kava", pjesice="pješice", traka="Što rjeđi odgovor, to dalje stigneš.",
            poslije="Poslije kave", rijetko="Mate čaj", raketa="raketa", naslov="Jutarnji trening za mozak", podnaslov="3 besplatne vožnje svaki dan"),
    de=dict(pitanje="Nenne ein Heißgetränk.", prije="Vor dem Kaffee", kava="Kaffee", pjesice="zu Fuß", traka="Je seltener die Antwort, desto weiter kommst du.",
            poslije="Nach dem Kaffee", rijetko="Mate-Tee", raketa="Rakete", naslov="Morgentraining fürs Gehirn", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
)

# --- ostali jezici (22. 12. 2026.): kod = jezik, a gdje su dvije zemlje puni kod; en-US, en-CA, fr-CA i es-MX koriste osnovni jezik
# es-AR, pt-BR i pl: salep umjesto matea (ondje je mate čest)
TEKST.update({
    "az": dict(pitanje="Bir isti içki adı çək.", prije="Qəhvədən əvvəl", kava="Qəhvə", pjesice="piyada", traka="Cavab nə qədər nadirdirsə, bir o qədər uzağa gedirsən.",
        poslije="Qəhvədən sonra", rijetko="Mate çayı", raketa="raket", naslov="Beyin üçün səhər məşqi", podnaslov="Hər gün 3 pulsuz səfər"),
    "bg": dict(pitanje="Назови топла напитка.", prije="Преди кафето", kava="Кафе", pjesice="пеша", traka="Колкото по-рядък е отговорът, толкова по-далеч стигаш.",
        poslije="След кафето", rijetko="Чай мате", raketa="ракета", naslov="Сутрешна тренировка за мозъка", podnaslov="3 безплатни пътувания всеки ден"),
    "bs": dict(pitanje="Navedi topli napitak.", prije="Prije kafe", kava="Kafa", pjesice="pješke", traka="Što rjeđi odgovor, to dalje stigneš.",
        poslije="Poslije kafe", rijetko="Mate čaj", raketa="raketa", naslov="Jutarnji trening za mozak", podnaslov="3 besplatne vožnje svaki dan"),
    "ca": dict(pitanje="Digues una beguda calenta.", prije="Abans del cafè", kava="Cafè", pjesice="a peu", traka="Com més rara és la resposta, més lluny arribes.",
        poslije="Després del cafè", rijetko="Mate", raketa="coet", naslov="Entrenament matinal per al cervell", podnaslov="3 trajectes gratis cada dia"),
    "cs": dict(pitanje="Jmenuj teplý nápoj.", prije="Před kávou", kava="Káva", pjesice="pěšky", traka="Čím vzácnější odpověď, tím dál se dostaneš.",
        poslije="Po kávě", rijetko="Čaj maté", raketa="raketa", naslov="Ranní trénink pro mozek", podnaslov="3 jízdy zdarma každý den"),
    "da": dict(pitanje="Nævn en varm drik.", prije="Før kaffen", kava="Kaffe", pjesice="til fods", traka="Jo sjældnere svar, desto længere kommer du.",
        poslije="Efter kaffen", rijetko="Mate-te", raketa="raket", naslov="Morgentræning for hjernen", podnaslov="3 gratis ture hver dag"),
    "de-CH": dict(pitanje="Nenne ein Heissgetränk.", prije="Vor dem Kaffee", kava="Kaffee", pjesice="zu Fuss", traka="Je seltener die Antwort, desto weiter kommst du.",
        poslije="Nach dem Kaffee", rijetko="Mate-Tee", raketa="Rakete", naslov="Morgentraining fürs Gehirn", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
    "el": dict(pitanje="Πες ένα ζεστό ρόφημα.", prije="Πριν τον καφέ", kava="Καφές", pjesice="με τα πόδια", traka="Όσο πιο σπάνια η απάντηση, τόσο πιο μακριά φτάνεις.",
        poslije="Μετά τον καφέ", rijetko="Τσάι μάτε", raketa="ρουκέτα", naslov="Πρωινή προπόνηση για το μυαλό", podnaslov="3 δωρεάν ταξίδια κάθε μέρα"),
    "en": dict(pitanje="Name a hot drink.", prije="Before coffee", kava="Coffee", pjesice="on foot", traka="The rarer the answer, the further you get.",
        poslije="After coffee", rijetko="Yerba mate", raketa="rocket", naslov="Morning workout for your brain", podnaslov="3 free rides every day"),
    "es": dict(pitanje="Di una bebida caliente.", prije="Antes del café", kava="Café", pjesice="a pie", traka="Cuanto más rara la respuesta, más lejos llegas.",
        poslije="Después del café", rijetko="Mate", raketa="cohete", naslov="Gimnasia mental matutina", podnaslov="3 viajes gratis cada día"),
    "es-AR": dict(pitanje="Decí una bebida caliente.", prije="Antes del café", kava="Café", pjesice="a pie", traka="Cuanto más rara la respuesta, más lejos llegás.",
        poslije="Después del café", rijetko="Salep", raketa="cohete", naslov="Gimnasia mental matutina", podnaslov="3 viajes gratis por día"),
    "et": dict(pitanje="Nimeta kuum jook.", prije="Enne kohvi", kava="Kohv", pjesice="jalgsi", traka="Mida harvem vastus, seda kaugemale jõuad.",
        poslije="Pärast kohvi", rijetko="Matetee", raketa="rakett", naslov="Hommikutrenn ajule", podnaslov="3 tasuta sõitu iga päev"),
    "fi": dict(pitanje="Nimeä kuuma juoma.", prije="Ennen kahvia", kava="Kahvi", pjesice="jalan", traka="Mitä harvinaisempi vastaus, sitä pidemmälle pääset.",
        poslije="Kahvin jälkeen", rijetko="Matetee", raketa="raketti", naslov="Aamutreeni aivoille", podnaslov="3 ilmaista matkaa joka päivä"),
    "fr": dict(pitanje="Cite une boisson chaude.", prije="Avant le café", kava="Café", pjesice="à pied", traka="Plus la réponse est rare, plus tu vas loin.",
        poslije="Après le café", rijetko="Maté", raketa="fusée", naslov="Gym matinale pour le cerveau", podnaslov="3 trajets gratuits chaque jour"),
    "ga": dict(pitanje="Ainmnigh deoch the.", prije="Roimh an gcaife", kava="Caife", pjesice="de shiúl na gcos", traka="Dá annaimhe an freagra, is ea is faide a théann tú.",
        poslije="Tar éis an chaife", rijetko="Tae maté", raketa="roicéad", naslov="Traenáil maidine don inchinn", podnaslov="3 thuras saor in aisce gach lá"),
    "hu": dict(pitanje="Mondj egy forró italt.", prije="Kávé előtt", kava="Kávé", pjesice="gyalog", traka="Minél ritkább a válasz, annál messzebb jutsz.",
        poslije="Kávé után", rijetko="Matétea", raketa="rakéta", naslov="Reggeli edzés az agynak", podnaslov="Naponta 3 ingyenes utazás"),
    "hy": dict(pitanje="Նշիր մի տաք ըմպելիք։", prije="Սուրճից առաջ", kava="Սուրճ", pjesice="ոտքով", traka="Որքան հազվագյուտ է պատասխանը, այնքան ավելի հեռու կհասնես։",
        poslije="Սուրճից հետո", rijetko="Մատե թեյ", raketa="հրթիռ", naslov="Առավոտյան մարզանք ուղեղի համար", podnaslov="Ամեն օր 3 անվճար ուղևորություն"),
    "is": dict(pitanje="Nefndu heitan drykk.", prije="Fyrir kaffi", kava="Kaffi", pjesice="fótgangandi", traka="Því sjaldgæfara svar, því lengra kemstu.",
        poslije="Eftir kaffi", rijetko="Mate-te", raketa="eldflaug", naslov="Morgunæfing fyrir heilann", podnaslov="3 ókeypis ferðir á hverjum degi"),
    "it": dict(pitanje="Nomina una bevanda calda.", prije="Prima del caffè", kava="Caffè", pjesice="a piedi", traka="Più rara la risposta, più lontano arrivi.",
        poslije="Dopo il caffè", rijetko="Mate", raketa="razzo", naslov="Ginnastica mentale mattutina", podnaslov="3 viaggi gratis ogni giorno"),
    "ka": dict(pitanje="დაასახელე ცხელი სასმელი.", prije="ყავამდე", kava="ყავა", pjesice="ფეხით", traka="რაც უფრო იშვიათია პასუხი, მით უფრო შორს მიდიხარ.",
        poslije="ყავის შემდეგ", rijetko="მატეს ჩაი", raketa="რაკეტა", naslov="დილის ვარჯიში ტვინისთვის", podnaslov="ყოველდღე 3 უფასო მგზავრობა"),
    "la": dict(pitanje="Nomina potionem calidam.", prije="Ante caffeam", kava="Caffea", pjesice="pedibus", traka="Quo rarius responsum, eo longius progrederis.",
        poslije="Post caffeam", rijetko="Thea mate", raketa="rocheta", naslov="Exercitatio matutina cerebri", podnaslov="Cotidie 3 itinera gratuita"),
    "lb": dict(pitanje="Nenn e waarmt Gedrénks.", prije="Virum Kaffi", kava="Kaffi", pjesice="zu Fouss", traka="Wat méi rar d’Äntwert, wat méi wäit kënns du.",
        poslije="Nom Kaffi", rijetko="Mate-Téi", raketa="Rakéit", naslov="Moiestraining fir d’Gehir", podnaslov="All Dag 3 Fahrte gratis"),
    "lt": dict(pitanje="Įvardyk karštą gėrimą.", prije="Prieš kavą", kava="Kava", pjesice="pėsčiomis", traka="Kuo retesnis atsakymas, tuo toliau nuvažiuosi.",
        poslije="Po kavos", rijetko="Matės arbata", raketa="raketa", naslov="Rytinė mankšta smegenims", podnaslov="Kasdien 3 nemokamos kelionės"),
    "lv": dict(pitanje="Nosauc karstu dzērienu.", prije="Pirms kafijas", kava="Kafija", pjesice="kājām", traka="Jo retāka atbilde, jo tālāk tiksi.",
        poslije="Pēc kafijas", rijetko="Mate tēja", raketa="raķete", naslov="Rīta treniņš smadzenēm", podnaslov="3 bezmaksas braucieni katru dienu"),
    "mk": dict(pitanje="Наведи топол пијалак.", prije="Пред кафето", kava="Кафе", pjesice="пешки", traka="Колку е поредок одговорот, толку подалеку стигнуваш.",
        poslije="По кафето", rijetko="Мате-чај", raketa="ракета", naslov="Утрински тренинг за мозокот", podnaslov="3 бесплатни вожњи секој ден"),
    "mt": dict(pitanje="Semmi xarba sħuna.", prije="Qabel il-kafè", kava="Kafè", pjesice="bil-mixi", traka="Iktar ma t-tweġiba tkun rari, iktar tasal ’il bogħod.",
        poslije="Wara l-kafè", rijetko="Te mate", raketa="rokit", naslov="Taħriġ ta’ filgħodu għall-moħħ", podnaslov="3 vjaġġi b’xejn kuljum"),
    "nb": dict(pitanje="Nevn en varm drikk.", prije="Før kaffen", kava="Kaffe", pjesice="til fots", traka="Jo sjeldnere svar, desto lenger kommer du.",
        poslije="Etter kaffen", rijetko="Mate-te", raketa="rakett", naslov="Morgentrening for hjernen", podnaslov="3 gratis turer hver dag"),
    "nl": dict(pitanje="Noem een warme drank.", prije="Voor de koffie", kava="Koffie", pjesice="te voet", traka="Hoe zeldzamer het antwoord, hoe verder je komt.",
        poslije="Na de koffie", rijetko="Matethee", raketa="raket", naslov="Ochtendtraining voor je brein", podnaslov="Elke dag 3 gratis ritten"),
    "pl": dict(pitanje="Wymień gorący napój.", prije="Przed kawą", kava="Kawa", pjesice="pieszo", traka="Im rzadsza odpowiedź, tym dalej dojedziesz.",
        poslije="Po kawie", rijetko="Salep", raketa="rakieta", naslov="Poranny trening dla mózgu", podnaslov="Codziennie 3 jazdy za darmo"),
    "pt-BR": dict(pitanje="Diga uma bebida quente.", prije="Antes do café", kava="Café", pjesice="a pé", traka="Quanto mais rara a resposta, mais longe você chega.",
        poslije="Depois do café", rijetko="Salep", raketa="foguete", naslov="Treino matinal para o cérebro", podnaslov="3 viagens grátis todo dia"),
    "pt-PT": dict(pitanje="Diz uma bebida quente.", prije="Antes do café", kava="Café", pjesice="a pé", traka="Quanto mais rara a resposta, mais longe chegas.",
        poslije="Depois do café", rijetko="Chá mate", raketa="foguete", naslov="Treino matinal para o cérebro", podnaslov="3 viagens grátis todos os dias"),
    "ro": dict(pitanje="Numește o băutură caldă.", prije="Înainte de cafea", kava="Cafea", pjesice="pe jos", traka="Cu cât răspunsul e mai rar, cu atât ajungi mai departe.",
        poslije="După cafea", rijetko="Ceai mate", raketa="rachetă", naslov="Antrenament matinal pentru creier", podnaslov="3 călătorii gratuite în fiecare zi"),
    "ru": dict(pitanje="Назови горячий напиток.", prije="До кофе", kava="Кофе", pjesice="пешком", traka="Чем реже ответ, тем дальше ты доедешь.",
        poslije="После кофе", rijetko="Чай мате", raketa="ракета", naslov="Утренняя тренировка для мозга", podnaslov="3 бесплатные поездки каждый день"),
    "sk": dict(pitanje="Povedz jeden teplý nápoj.", prije="Pred kávou", kava="Káva", pjesice="pešo", traka="Čím zriedkavejšia odpoveď, tým ďalej sa dostaneš.",
        poslije="Po káve", rijetko="Čaj maté", raketa="raketa", naslov="Ranný tréning pre mozog", podnaslov="3 jazdy zadarmo každý deň"),
    "sl": dict(pitanje="Povej en topel napitek.", prije="Pred kavo", kava="Kava", pjesice="peš", traka="Čim redkejši je odgovor, tem dlje prideš.",
        poslije="Po kavi", rijetko="Čaj mate", raketa="raketa", naslov="Jutranji trening za možgane", podnaslov="3 brezplačne vožnje vsak dan"),
    "sq": dict(pitanje="Thuaj një pije të nxehtë.", prije="Para kafes", kava="Kafe", pjesice="në këmbë", traka="Sa më e rrallë përgjigjja, aq më larg shkon.",
        poslije="Pas kafes", rijetko="Çaj mate", raketa="raketë", naslov="Stërvitje mëngjesi për trurin", podnaslov="3 udhëtime falas çdo ditë"),
    "sr": dict(pitanje="Navedi topli napitak.", prije="Pre kafe", kava="Kafa", pjesice="peške", traka="Što ređi odgovor, to dalje stižeš.",
        poslije="Posle kafe", rijetko="Mate čaj", raketa="raketa", naslov="Jutarnji trening za mozak", podnaslov="3 besplatne vožnje svakog dana"),
    "sr-ME": dict(pitanje="Navedi topli napitak.", prije="Prije kafe", kava="Kafa", pjesice="pješke", traka="Što rjeđi odgovor, to dalje stižeš.",
        poslije="Poslije kafe", rijetko="Mate čaj", raketa="raketa", naslov="Jutarnji trening za mozak", podnaslov="3 besplatne vožnje svakog dana"),
    "sv": dict(pitanje="Nämn en varm dryck.", prije="Före kaffet", kava="Kaffe", pjesice="till fots", traka="Ju ovanligare svar, desto längre kommer du.",
        poslije="Efter kaffet", rijetko="Mate-te", raketa="raket", naslov="Morgonträning för hjärnan", podnaslov="3 gratis resor varje dag"),
    "tr": dict(pitanje="Sıcak bir içecek söyle.", prije="Kahveden önce", kava="Kahve", pjesice="yaya", traka="Cevap ne kadar nadirse, o kadar uzağa gidersin.",
        poslije="Kahveden sonra", rijetko="Mate çayı", raketa="roket", naslov="Beyin için sabah antrenmanı", podnaslov="Her gün 3 ücretsiz yolculuk"),
    "uk": dict(pitanje="Назви гарячий напій.", prije="До кави", kava="Кава", pjesice="пішки", traka="Чим рідша відповідь, тим далі заїдеш.",
        poslije="Після кави", rijetko="Чай мате", raketa="ракета", naslov="Ранкове тренування для мозку", podnaslov="3 безкоштовні поїздки щодня"),
})
# --- kraj ostalih jezika


def config(jezik):
    T = TEKST[jezik]
    return dict(
        ep="EP46", jezik=jezik, slicica=408,
        pitanje=dict(tekst=T["pitanje"], od=1, do=326),
        kartice=[
            dict(oznaka=T["prije"], odgovor=T["kava"], vozilo="zu_fuss", naziv=T["pjesice"], km="+7 km", od=54, do=190),
            dict(traka=T["traka"], od=200, do=260),
            dict(oznaka=T["poslije"], odgovor=T["rijetko"], vozilo="rakete", naziv=T["raketa"], km="+87 km", jak=True, od=264, do=326),
        ],
        poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=328),
    )


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
