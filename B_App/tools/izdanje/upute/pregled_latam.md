# Pregled nacionalnih pitanja – Latinska Amerika i Novi Zeland (dopuna uz uputu na vrhu svakog paketa)

Vrijedi uputa s vrha paketa, uz ove izmjene:
- **Blaži nacionalni test:** pitanje iz svakodnevice (hrana, kuća, škola, posao, trgovine) ostaje i kad bi slične odgovore dali i u susjednoj zemlji, ako odgovori stvarno odgovaraju životu te zemlje. Izbaci samo ono što nema nikakve veze s njom.
- **Mala zemlja nije razlog za izbacivanje.** Bolivija, Paragvaj, Urugvaj, Kuba, zemlje Srednje Amerike i Novi Zeland imaju manje poznatih imena; pitanje ostaje ako ima barem 12 stvarnih odgovora koje ljudi u toj zemlji znaju.
- **Kratka lista nije razlog za izbacivanje** (poslije se produljuje), ako točnih odgovora ima barem 12 ili ako je to dobra zatvorena kratka lista (6-12) koju svi znaju. Izbaci pitanje koje nikad ne može imati više od nekoliko poznatih odgovora, ili kojemu su odgovori rečenice umjesto kratkih naziva.
- **Pravi dvojnik** (isti odgovori kao drugo pitanje iste zemlje, i iz drugog paketa) – izbaci slabije.
- **Pitanje koje ne pristaje zemlji** (npr. skijališta u zemlji bez snijega, more u zemlji bez obale, željeznica gdje je nema) – izbaci.
- **"pitanje": {"<id>": "<novi tekst>"}** – popravi tekst kad je pitanje dugo, ukočeno ili traži više stvari odjednom: kratko, prirodno, jedan odgovor u jednini. Španjolski: „Nombra un / una / algo …“ s točkom na kraju, na španjolskom te zemlje (nikad španjolski iz Španjolske: bez „vosotros“, „ordenador“, „coche“ gdje se kaže „auto“ ili „carro“). Novi Zeland: „Name a / an / something …“ s točkom, novozelandski engleski. Smisao ostaje isti, tako da postojeći odgovori i dalje vrijede.
- **"granice": {"<id>": "<nova rečenica>"}** – samo kad su nejasne ili ne odgovaraju pitanju. Jedna kratka rečenica na jeziku igre.
- **odgovori_van:** posebno pazi na osobe, klubove, filmove, marke i mjesta: osoba mora stvarno biti iz te zemlje ili odgovarati pitanju; mjesto mora biti u toj zemlji; marka ili lanac mora stvarno raditi u toj zemlji. Makni i odgovore na krivom jeziku ili s objašnjenjem u zagradi. U dvojbi izbaci.

Izlaz po paketu je jedna datoteka `izlaz_NN.json` (isti broj kao `ulaz_NN.md`, u istoj mapi) s ključevima "izbaci", "odgovori_van", "rakete", "pitanje", "granice" (prazni smiju biti {}). „pitanje“ i „granice“ upisuj samo za ono što mijenjaš.
Čitaj svaki paket cijeli i odlučuj sam, bez skripti koje odlučuju umjesto tebe, bez weba i bez drugih agenata. Nikad ne briši datoteke i ne diraj ništa drugo. Na kraju provjeri da je svaki JSON ispravan.

Javi kratko: zadržano / izbačeno, broj promijenjenih pitanja, u koja pitanja nisi siguran.
