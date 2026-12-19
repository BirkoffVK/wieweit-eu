# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Southeast Europe" (countries: AL, BG, GR, MD, RO). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Română.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31303_01 – Numește o telenovelă sau o soap opera (serial dramatic de lungă durată, difuzat zilnic sau săptămânal), care a fost difuzată în această regiune.
Granice: Contează serialele dramatice de lungă durată difuzate la televiziune în regiune. Nu contează sitcom-urile și emisiunile de divertisment.
Sumnjivo: malo odgovora (6)
Odgovori: Dallas; Santa Barbara; Dinastia; Rubí; Marimar 🚀; Esmeralda 🚀

### D31305_01 – Numește un cântec care a devenit celebru datorită unui film.
Granice: Se acceptă melodii scrise special pentru un film sau făcute celebre în lume prin coloana sonoră a unui film; nu se acceptă cântece care erau deja celebre înainte de film.
Odgovori: Hakuna Matata; Let It Go; My Heart Will Go On; Over the Rainbow; Eye of the Tiger; Moon River; Take My Breath Away; Singin' in the Rain; Gonna Fly Now; Flashdance... What a Feeling; (I've Had) The Time of My Life; Unchained Melody; Shallow; Never on Sunday 🚀; Zorba's Dance 🚀

### D31502_01 – Numește materiale și instrumente folosite la ora de arte plastice în școală.
Granice: Contează obiecte și materiale concrete folosite la desen, pictură, modelaj sau lucrări manuale; nu contează opere de artă, artiști, tehnici sau mărci comerciale.
Odgovori: creion colorat; acuarele; pensulă; paletă; guașă; hârtie de desen; carioca; lipici; foarfecă; plastilină; argilă; cărbune 🚀; șablon 🚀; creion de grafit; gumă de șters; cretă pastelată; carton; hârtie crepp; hârtie origami; șevalet; burete de pictură

### D31701_01 – Numește o activitate sau un sport de iarnă practicat afară, în zăpadă sau pe ger, în această regiune.
Granice: Contează activități și sporturi făcute în aer liber pe timp rece sau în zăpadă sau gheață; nu contează activitățile de interior și nu contează simpla plimbare fără niciun echipament sau scop special.
Odgovori: Schi; Snowboard; Patinaj; Hochei pe gheață; Sanie; Schi de fond; Biatlon; Bob; Bătălie cu bulgări de zăpadă; Om de zăpadă; Îngeri în zăpadă 🚀; Escaladă pe cascade de gheață 🚀

### D31702_01 – Numește un costum sau un personaj pe care îl poartă oamenii la carnaval sau la un bal mascat în această regiune.
Granice: Contează orice costum sau personaj purtat la carnaval, la un bal mascat sau la obiceiurile de iarnă (de Anul Nou, de Crăciun); nu contează orașe, sărbători fără costum sau măști ca atare.
Odgovori: Pirat; Vrăjitoare; Zână; Prințesă; Clovn; Supererou; Om-Păianjen; Dracula; Scufița Roșie; Cowboy; Ursul; Capra 🚀; Kukeri 🚀

### D31704_01 – Numește un fel de mâncare pe care oamenii îl pregătesc sau îl duc cu ei la grătar ori la picnic în țările regiunii.
Granice: Se acceptă un preparat sau aliment concret, tipic pentru grătar sau picnic; nu se acceptă băuturi, nume generale precum „carne” sau „grătar”.
Sumnjivo: preklapanje 0.33
Odgovori: Mici; Souvlaki; Pui la grătar; Cârnați la grătar; Ceafă de porc la grătar; Kebapche; Frigărui; Tzatziki; Zacuscă; Salată de vinete; Salată shopska; Porumb fiert; Burek; Qofte; Ajvar; Pastramă 🚀; Lukanka 🚀; Kokoretsi

### D31706_01 – Numește o plantă cultivată pe câmp sau în livadă, care se recoltează vara sau toamna în această regiune.
Granice: Contează plantele alimentare sau furajere cultivate pe câmp, în livadă sau în vie și recoltate vara ori toamna; nu contează buruienile, plantele de interior, produsele gata făcute și felurile de mâncare.
Sumnjivo: preklapanje 0.30
Odgovori: porumb; grâu; orz; ovăz; secară; floarea-soarelui; cartof; sfeclă de zahăr; rapiță; soia; fasole; mazăre; tomate; ardei; vinete; pepene verde; pepene galben; dovleac; varză; ceapă; usturoi; morcov; sfeclă roșie; sorg 🚀; tutun 🚀; cânepă; in; lucernă; măr; păr; prun; cireș; cais; piersic; viță de vie

### D31801_01 – Numește cluburi de fotbal cunoscute pentru tricourile lor cu dungi
Granice: Cluburi de orice țară al căror echipament principal are dungi colorate (verticale sau orizontale); nu contează culoarea dungilor, nu se acceptă echipele cu carouri și nici cele care au doar o dungă pe mâneci.
Sumnjivo: preklapanje 0.40
Odgovori: Juventus; AC Milan; Newcastle United; Ajax Amsterdam; Atlético Madrid; Celtic; Sporting Lisabona; Partizan Belgrad; Steaua Roșie Belgrad; Athletic Bilbao; Sunderland; Blackburn Rovers; Southampton; Genoa 🚀; Sheffield Wednesday 🚀

### D31901_01 – Numește un sportiv din Albania, Bulgaria, Grecia, Republica Moldova sau România care a câștigat o medalie olimpică.
Granice: Contează orice sportiv care a câștigat aur, argint sau bronz la Jocurile Olimpice pentru una dintre aceste țări, în orice sport și din orice epocă; nu contează medaliile paralimpice, antrenorii sau sportivii care au câștigat pentru alte țări.
Odgovori: Nadia Comăneci; Spyridon Louis; Elisabeta Lipă; Ivan Patzaichin; Iolanda Balaș; Lia Manoliu; Kostas Kenteris; Pyrros Dimas; Naim Süleymanoğlu 🚀; Nikolaos Andriakopoulos 🚀

### D31906_01 – Numește un constructor sau o echipă de curse auto (Formula 1, raliu, turism, GT) cunoscut în Europa de Sud-Est.
Granice: Contează mărcile de automobile și echipele oficiale care participă la competiții de motorsport, indiferent de țară. Nu contează piloții, circuitele, competițiile sau mărcile care doar vând mașini fără participare la curse.
Sumnjivo: preklapanje 0.41
Odgovori: Ferrari; Mercedes; Red Bull Racing; McLaren; Renault; BMW; Audi; Porsche; Toyota; Ford; Peugeot; Subaru; Honda; Williams; Aston Martin; Lancia; Alpine; Lamborghini; Hyundai; Skoda; Citroën; Dacia 🚀; Opel; Jaguar; Alfa Romeo; Sauber; Haas; Maserati; Dallara 🚀

### D32006_01 – Numește un animal de companie.
Granice: Animale ținute în casă sau în apartament pentru companie și plăcere; nu contează animalele de fermă, animalele sălbatice sau cele folosite la muncă.
Odgovori: Câine; Pisică; Hamster; Papagal; Iepure pitic; Pește de acvariu; Broască țestoasă; Canar; Cobai; Șobolan 🚀; Arici; Gecko; Furet 🚀; Porumbel

### D32103_01 – Numește o ciupercă sălbatică din pădurile regiunii care este otrăvitoare și poate fi periculoasă de mâncat.
Granice: Valid sunt doar specii sălbatice toxice sau mortale pentru om; nu contează ciupercile comestibile, cele de cultură și nici otrăvurile care nu sunt ciuperci.
Odgovori: Pălăria-morții; Înger distrugător; Amanita pantherina; Amanita muscaria; Burete satanic; Galerina marginata 🚀; Gyromitra; Omphalotus olearius 🚀; Inocybe; Cortinarius orellanus

### D32301_01 – Numește un palat, castel sau cetate care a fost reședința unui rege, țar, domnitor sau prinț în România, Bulgaria, Grecia sau Albania.
Granice: Se acceptă clădiri care au fost reședința oficială sau de vară a unui monarh sau domnitor; nu se acceptă clădiri vizitate doar pentru scurt timp sau fără nicio legătură cu o domnie.
Odgovori: Peleș; Bran; Cotroceni; Palatul Regal București; Curtea Veche; Mogoșoaia; Iași; Palatul Regal din Atena; Tatoi; Vrana; Țarevets 🚀; Euxinograd 🚀

### D32302_01 – Numește o armă sau o piesă de armură folosită în trecut de războinicii din Balcani și Europa de Sud-Est.
Granice: Arme albe, arme de foc vechi sau piese de protecție din secolele trecute, folosite în regiune; nu arme moderne din secolul XX, nu tunuri și nu vehicule.
Odgovori: Sabie; Paloș; Iatagan; Hangiar; Buzdugan; Arc; Arbaletă; Suliță; Scut; Pavăză; Zale; Coif; Platoșă; Pumnal; Halebardă; Topor de luptă; Muschetă; Falx 🚀; Cnemidă 🚀

### D32402_01 – Numește un ziar sau o revistă, cunoscut(ă) în mai multe țări din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Titlul trebuie să apară în cel puțin două dintre aceste țări, ca ediție locală sau ca publicație cunoscută acolo; titluri care există doar într-o singură țară nu se acceptă.
Sumnjivo: malo odgovora (7)
Odgovori: National Geographic; Cosmopolitan; Playboy 🚀; Reader's Digest 🚀; Elle; Glamour; Men's Health

### D32404_01 – Numește un instrument sau un material pentru scris ori desenat.
Granice: Se acceptă obiecte concrete folosite pentru a scrie sau a desena (de exemplu creion, pix, hârtie). Nu se acceptă verbe, locuri, programe de calculator sau persoane.
Sumnjivo: preklapanje 0.38
Odgovori: creion; pix; stilou; cerneală; hârtie; caiet; radieră; cretă; tablă; pensulă; vopsea; acuarelă; cărbune; creioane colorate; marker; pastel; ceară; tuș; peniță; pană de gâscă 🚀; tăbliță de ardezie 🚀