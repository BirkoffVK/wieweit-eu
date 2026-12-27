# Pregled nacionalnih pitanja izvan Europe (SAD, Kanada, Australija, Meksiko) – dopuna uz uputu na vrhu svakog paketa

Vrijedi uputa s vrha paketa, uz ove izmjene:
- **Blaži nacionalni test:** pitanje iz svakodnevice (hrana, kuća, škola, posao, trgovine) ostaje i kad bi slične odgovore dali i drugdje, ako odgovori stvarno odgovaraju životu te zemlje. Izbaci samo ono što nema nikakve veze s njom.
- **Kratka lista nije razlog za izbacivanje** (poslije se produljuje), ako točnih odgovora ima barem 15 ili ako je to dobra zatvorena kratka lista (6-12) koju svi znaju. Izbaci pitanje koje nikad ne može imati više od nekoliko poznatih odgovora, ili kojemu su odgovori rečenice umjesto kratkih naziva.
- **Pravi dvojnik** (isti odgovori kao drugo pitanje iste zemlje, i iz drugog paketa) – izbaci slabije.
- **"pitanje": {"<id>": "<novi tekst>"}** – popravi tekst kad je pitanje dugo, ukočeno ili traži više stvari odjednom: kratko, prirodno, jedan odgovor u jednini. Engleski „Name a / an / something …“ s točkom na kraju, Meksiko „Nombra un / una / algo …“ s točkom, meksički španjolski. Smisao ostaje isti, tako da postojeći odgovori i dalje vrijede.
- **"granice": {"<id>": "<nova rečenica>"}** – samo kad su nejasne ili ne odgovaraju pitanju. Jedna kratka rečenica na jeziku igre.
- **odgovori_van:** posebno pazi na osobe, klubove, filmove i mjesta: osoba mora stvarno biti iz te zemlje ili odgovarati pitanju. U dvojbi izbaci.

Izlaz po paketu je jedna datoteka `izlaz_NN.json` s ključevima "izbaci", "odgovori_van", "rakete", "pitanje", "granice" (prazni smiju biti {}). „pitanje“ i „granice“ upisuj samo za ono što mijenjaš.
Čitaj svaki paket cijeli i odlučuj sam, bez skripti koje odlučuju umjesto tebe, bez weba i bez drugih agenata. Nikad ne briši datoteke i ne diraj ništa drugo. Na kraju provjeri da je svaki JSON ispravan.

Javi kratko: zadržano / izbačeno po području, broj promijenjenih pitanja, u koja pitanja nisi siguran.
