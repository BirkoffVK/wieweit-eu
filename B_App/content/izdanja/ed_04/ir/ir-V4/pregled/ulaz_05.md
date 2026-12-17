# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Central Europe and Ukraine" (countries: CZ, HU, PL, SK, UA). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Polski.

Pregledaj svako pitanje i odluči. Izbaci pitanje ako:
- nije u opsegu igre (KO: vezano uz jednu zemlju ili jezik; IR: samo jedna zemlja regije ili vezano uz jezik; nac: ne pripada toj zemlji ili bi
  Nijemac / Francuz / Amerikanac dao iste odgovore);
- je mali zatvoreni skup (manje od ~15 mogućih odgovora) a nije dobra kratka lista;
- je isto pitanje kao postojeće ili kao drugo u paketu (redak „Sumnjivo“) – dvojbeno se izbacuje, rezerva to pokriva;
- granice nisu jasne ili je pitanje stručno / zbunjujuće.

Za zadržana pitanja:
- **odgovori_van**: netočni odgovori, izmišljeni nazivi, odgovori izvan pitanja ili izvan opsega, duplikati pod drugim imenom.
  Ne izbacuj pojmove samo zato što su iz drugog dijela svijeta (odgovori vrijede za Europu i obje Amerike) – mjerilo je pogled igrača.
- **rakete**: točno 2 odgovora (točni, poznati, ali neočekivani ili duhoviti) – samo ako trenutne (🚀) nisu dobre.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1105_02 – Name nazwane ćwiczenie rozciągające lub kondycyjne, które wykonuje się na treningu lub w rozgrzewce.
Granice: Liczy się konkretna nazwa ćwiczenia. Nie liczą się ogólne określenia, np. rozciąganie, bieg, trening siłowy czy rozgrzewka.
Odgovori: Przysiad; Pompka; Brzuszki; Deska; Wykrok; Pajacyki; Podciąganie; Skłon w przód; Burpees; Mostek; Wspięcia na palce; Przysiad bułgarski; Pozycja dziecka 🚀; Kot-krowa 🚀

### K1106_01 – Wymień kosmetyk do makijażu twarzy.
Granice: Liczy się każdy produkt do makijażu na twarzy, także oczu i ust (np. podkład, puder, szminka, tusz). Nie liczą się kosmetyki do włosów, paznokci i ciała ani narzędzia, jak pędzle czy gąbki.
Odgovori: Podkład; Puder; Szminka; Tusz do rzęs; Korektor; Róż; Cień do powiek; Eyeliner; Błyszczyk; Rozświetlacz; Bronzer; Baza pod makijaż; Krem BB; Kredka do brwi; Cień do brwi; Mgiełka utrwalająca 🚀; Konturówka do ust 🚀

### K1106_02 – Podaj markę perfum.
Granice: Liczy się nazwa marki (firmy) produkującej perfumy lub wody toaletowe. Nie liczą się nazwy konkretnych zapachów ani marki kosmetyków bez zapachów.
Odgovori: Chanel; Dior; Gucci; Versace; Hugo Boss; Calvin Klein; Armani; Dolce & Gabbana; Yves Saint Laurent; Lancôme; Prada; Ralph Lauren; Estée Lauder; Burberry; Lacoste; Avon; Paco Rabanne; Davidoff 🚀; Adidas 🚀; Givenchy; Guerlain; Hermès; Kenzo; Carolina Herrera; Bvlgari; Tom Ford; Jean Paul Gaultier; Valentino; Escada; Azzaro; Lalique; Nina Ricci; Mugler; Armaf; Montale; Initio

### K1201_01 – Wymień rodzaj kurtki lub płaszcza, który nosi się zimą.
Granice: Tylko nazwy rodzajów kurtek i płaszczy; nie marki, nie materiały i nie ogólne określenia typu „ciepła kurtka”.
Odgovori: Kurtka puchowa; Parka; Anorak; Kurtka narciarska; Kożuch; Futro; Płaszcz zimowy; Kufajka 🚀; Pikówka 🚀; Softshell

### K1202_01 – Name ubrania lub obuwie do uprawiania sportu i ćwiczeń fitness.
Granice: Liczy się odzież i obuwie sportowe; nie liczy się sprzęt (piłka, rakieta, hantle) ani zwykłe ubrania na co dzień.
Odgovori: Dres; Spodenki sportowe; Koszulka sportowa; Legginsy; Bluza sportowa; Adidasy; Stanik sportowy; Skarpety sportowe 🚀; Kurtka wiatrówka; Trykot; Opaska na pot 🚀

### K1202_02 – Name stroje i przedmioty zabierane na plażę lub basen.
Granice: Liczy się to, co nosi się lub zabiera na plażę albo basen; nie liczą się zwykłe ubrania letnie ani sprzęt sportowy typu piłka do piłki nożnej.
Odgovori: Kostium kąpielowy; Kąpielówki; Bikini; Klapki; Ręcznik plażowy; Krem do opalania; Okulary przeciwsłoneczne; Parasol plażowy; Leżak; Pareo; Kapelusz słomkowy; Piłka plażowa; Materac dmuchany; Koło do pływania; Rękawki do pływania; Makaron do pływania 🚀; Parawan plażowy 🚀

### K1203_01 – Wymień markę obuwia, która jest znana w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwa marki lub producenta obuwia (także sportowego); nie liczą się rodzaje butów, sklepy obuwnicze ani sieci handlowe.
Odgovori: Bata; Adidas; Nike; Puma; Crocs; Converse; Vans; Reebok; New Balance; Skechers; Timberland; Dr. Martens; Clarks; Geox; Ecco; Birkenstock; Asics; Fila; Ugg; Salamander; Lasocki; Gino Rossi; Tommy Hilfiger; Mustang; Lotto; Botas 66 🚀; Kazar 🚀

### K1204_01 – Wymień markę lub firmę produkującą ubrania, znaną w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie.
Granice: Liczy się nazwa marki lub producenta odzieży, nie sklep wielobranżowy, nie nazwa kolekcji ani materiał.
Odgovori: Zara; H&M; Adidas; Nike; Puma; Levi's; Tommy Hilfiger; Calvin Klein; Guess; Diesel; Benetton; Bershka; Reserved; Lacoste 🚀; Lee 🚀; Wrangler; Tom Tailor; Bonprix; Cropp; Kappa; Hugo Boss; Gant; Pull&Bear; Stradivarius; Massimo Dutti

### K1204_02 – Wymień wzór na tkaninie lub ubraniu, np. w paski albo w kratkę.
Granice: Liczy się nazwa wzoru powtarzającego się na materiale lub ubraniu, nie kolor, nie nazwa tkaniny ani sam krój.
Odgovori: Paski; Kratka; Kwiaty; Groszki; Kropki; Cętki; Panterka; Moro; Pepitka; Jodełka; Szachownica; Serduszka; Gwiazdki; Zebra; Tartan 🚀; Paisley 🚀; Ornament ludowy

### K1301_01 – Wymień przedmiot lub ślad, który detektyw znajduje, używa albo śledzi na miejscu zbrodni w kryminale lub filmie z Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Liczy się rzecz z fabuły (ślad, narzędzie, dokument, przedmiot), nie postać i nie prawdziwa praca policji. Musi pojawiać się w takiej historii, nie tylko w podręczniku kryminalistyki.
Odgovori: odcisk palca; krew; łuska; klucz; list pożegnalny; ślad buta; zegarek; rękawiczka; odcisk szminki na kieliszku 🚀; zapałki z obcej kawiarni 🚀

### K1302_01 – Wymień magiczną istotę z baśni lub legend opowiadanych w Polsce, Czechach, na Słowacji, na Węgrzech albo na Ukrainie.
Granice: Liczy się rodzaj istoty (np. wiedźma, krasnal), nie konkretna postać z jednej książki, filmu ani serialu; nie liczą się postacie historyczne ani religijne (np. święci, anioły).
Odgovori: czarownica; krasnal; wróżka; wilkołak; smok; olbrzym; wampir; syrena; Baba Jaga; rusałka; skrzat; upiór; wodnik; tündér; jezibaba; leszy; utopiec; boginka; boszorkány; táltos 🚀; mavka; kikimora 🚀

### K1303_01 – Wymień długo emitowany serial codzienny, tygodniowy lub telenowelę, która była pokazywana w telewizji w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się serial o życiu rodziny lub mieszkańców jednej okolicy, emitowany przez lata. Nie liczą się pojedyncze filmy, miniseriale ani seriale kryminalne.
Sumnjivo: preklapanje 0.30
Odgovori: Dallas; Dynastia; Klan; M jak miłość; Na Wspólnej; Ulice; Ordinace v růžové zahradě; Barátok közt; Szomszédok 🚀; Niewolnica Isaura 🚀

### K1303_02 – Wymień serial komediowy (sitcom), który był znany w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się serial z humorem, z podobnymi bohaterami i sytuacjami w kolejnych odcinkach. Nie liczą się dramaty, seriale kryminalne, wiadomości ani programy rozrywkowe z quizem.
Odgovori: Przyjaciele; Simpsonowie; Mr. Bean; Teoria wielkiego podrywu; Frasier; Seinfeld; Świat według Kiepskich; Dwóch i pół; Miodowe lata 🚀; Sługa narodu 🚀

### K1304_01 – Wymień potwora, demona, ducha lub czarny charakter z filmu grozy, którego znasz.
Granice: Liczą się postacie z filmów grozy i horrorów; nie liczą się bohaterowie z innych gatunków ani postacie z książek czy gier, które nie pojawiły się w filmie.
Odgovori: Drakula; Frankenstein; Zombie; Wampir; Wilkołak; Mumia; Freddy Krueger; Jason Voorhees; Michael Myers; Laleczka Chucky; Pennywise; Ghostface; Leatherface; Nosferatu; Sadako; Jigsaw; Gremliny 🚀; Potwór z Czarnej Laguny 🚀; Zakonnica; Cenobita

### K1304_02 – Wymień serię filmową z co najmniej trzema częściami, znanymi w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie.
Granice: Liczy się seria filmów z co najmniej trzema częściami (kontynuacje lub sequele o tych samych bohaterach lub świecie); pojedyncze filmy i tytuły bez kontynuacji się nie liczą.
Odgovori: Gwiezdne wojny; Harry Potter; Władca Pierścieni; James Bond; Piraci z Karaibów; Szybcy i wściekli; Mission: Impossible; Matrix; Indiana Jones; Jurassic Park; Terminator; Rocky; Rambo; Shrek; Toy Story; Avengers; Obcy; Król Lew; Epoka lodowcowa; Piła; Kac Vegas 🚀; Mad Max 🚀

### K1305_01 – Name piosenkę z filmu, która stała się przebojem dzięki temu filmowi.
Granice: Liczy się utwór, który stał się znany głównie dzięki filmowi (w tym jego ścieżce dźwiękowej). Nie liczą się piosenki znane przede wszystkim z radia, ani filmy nazwane od własnego tytułu piosenki.
Odgovori: My Heart Will Go On; Let It Go; Eye of the Tiger; Unchained Melody; Take My Breath Away; (I've Had) The Time of My Life; Footloose; Purple Rain; Stand by Me; Hakuna Matata; Ghostbusters; Mamma Mia; Axel F 🚀; Lambada 🚀; Danger Zone

### K1305_02 – Name supermodelkę lub ikonę stylu, znaną na całym świecie.
Granice: Liczą się modelki i ikony stylu, których sława wykracza poza jeden kraj. Nie liczą się projektanci mody ani aktorki znane wyłącznie z ról.
Odgovori: Naomi Campbell; Kate Moss; Cindy Crawford; Heidi Klum; Audrey Hepburn; Claudia Schiffer; Tyra Banks; Gisele Bündchen; Twiggy; Adriana Lima; Kendall Jenner; Gigi Hadid; Linda Evangelista 🚀; Christy Turlington; Iman; Eva Herzigová; Anja Rubik; Karlie Kloss; Bella Hadid; Jerry Hall; Milla Jovovich 🚀; Lauren Hutton; Helena Christensen

### K1306_01 – Wymień serial lub kreskówkę dla dzieci z Czech, Polski, Słowacji, Węgier lub Ukrainy, którą pamięta się z dzieciństwa.
Granice: Tylko tytuły seriali, kreskówek i serii lalkowych przeznaczonych dla dzieci, z dowolnej dekady, zrealizowanych w jednym z tych krajów (także koprodukcje). Nie liczą się filmy kinowe ani zagraniczne produkcje bez udziału tych krajów.
Sumnjivo: preklapanje 0.35
Odgovori: Krecik; Miś Uszatek; Bolek i Lolek; Reksio; Pan Kleks; Koziołek Matołek; Rumcajs; Pan Tau; Hurvínek; Pan Samochodzik 🚀; Zaczarowany ołówek; Ferda Mrówka; Czworolistek; Bob i Bobek; Mach i Sebestová; Bajki z mchu i paproci; Gusztáv 🚀

### K1401_01 – Name solistkę (wokalistkę śpiewającą solo), która jest znana w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Tylko kobiety śpiewające solo, nie zespoły ani duety; wykonawczyni może pochodzić z dowolnego kraju, ale musi być znana w co najmniej jednym kraju regionu.
Odgovori: Madonna; Beyoncé; Shakira; Adele; Rihanna; Lady Gaga; Britney Spears; Whitney Houston; Céline Dion; Mariah Carey; Dua Lipa; Taylor Swift; Katy Perry; Ariana Grande; Rita Ora; Lana Del Rey; Maryla Rodowicz; Edyta Górniak; Kasia Kowalska; Ewa Farna; Lucie Bílá; Helena Vondráčková; Hana Zagorová; Marta Kubišová; Ruslana; Jamala; Tina Karol; Alyosha 🚀; Dara Rolins 🚀; Justyna Steczkowska; Doda

### K1402_01 – Wymień znanego na świecie instrumentalistę (skrzypka, pianistę, gitarzystę lub innego muzyka grającego na instrumencie), który pochodzi z Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Liczy się tylko wykonawca grający na instrumencie; nie liczą się dyrygenci, kompozytorzy bez gry ani wokaliści. Muzyk musi urodzić się w jednym z pięciu krajów lub być z nim wyraźnie związany.
Odgovori: Fryderyk Chopin; Franz Liszt; Artur Rubinstein; Ignacy Jan Paderewski; Władimir Horowic; Krystian Zimerman; Henryk Wieniawski; David Oistrakh; Sviatoslav Richter; Rafał Blechacz; Krzysztof Komeda; Tomasz Stańko; Béla Bartók; Jenő Hubay; Leopold Auer; Joseph Szigeti; Jan Kubelík; Josef Suk; Bronisław Huberman; Zbigniew Seifert; Michał Urbaniak; Adam Makowicz; Emil Gilels; Ivan Moravec; Gábor Szabó 🚀; Ida Haendel 🚀