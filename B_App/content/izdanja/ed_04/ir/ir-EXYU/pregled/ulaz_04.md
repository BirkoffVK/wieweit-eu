# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Former Yugoslavia" (countries: BA, HR, ME, MK, RS, SI, XK). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Hrvatski.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0906_01 – Navedi slani grickalicu, čips ili orašasti grickalicu koja se prodaje na prostoru bivše Jugoslavije.
Granice: Samo slani grickalice (čips, štapići, kokice, pereci, kikiriki, sjemenke); ne slatke grickalice, keksi i čokolada.
Odgovori: Čips; Smoki; Lay's; Pringles; Cheetos; Doritos; Kikiriki; Pereci; Slane kokice; Pržene suncokretove sjemenke; Pistacije 🚀; Bučine koštice 🚀

### K1001_01 – Name dodatak za automobil koji se može kupiti u trgovini i ugraditi ili postaviti u unutrašnjost automobila.
Granice: Samo predmeti za unutrašnjost ili opremu kabine i prtljažnika; ne rezervni dijelovi motora, ne dijelovi karoserije, ne gume.
Odgovori: Navlake za sjedala; Auto prostirke; Držač za mobitel; Osvježivač zraka; Dječja sjedalica; Navlaka za volan; Suncobran za prozor; Punjač za auto; Pepeljara; Kamera za vožnju; Organizator za prtljažnik; Mreža za prtljažnik; Pokrivač za prtljažnik; Držač za čaše; Auto ogledalo za bebu; LED svjetlo za unutrašnjost; Kukice za torbe; Sigurnosni pojas za psa 🚀; Vješalica za odjeću 🚀

### K1001_02 – Name predmet koji ljudi često čuvaju u guanteri (pretincu ispred suvozača) u automobilu.
Granice: Samo fizički predmeti koje vozači uobičajeno drže u pretincu; ne pravni detalji dokumenata (npr. broj, datum isteka).
Odgovori: Vlažne maramice; Papirnate maramice; Bombone; Sunčane naočale; Karta; Rezervni ključ; Punjač za mobitel; Saobraćajna dozvola; Žvakaće gume; Čokolada; Upaljač; Šibice; Baterijska lampa; Rukavice; Zelena karta; Plastična boca s vodom; Tablete za glavobolju; Sredstvo za čišćenje stakla; Vrećica za smeće; Olovka; Krema za ruke; Sredstvo protiv komaraca; Parfem; Džepni nož; Kišobran; Rezervna žarulja; Bilježnica; Bočica rakije 🚀; Češalj 🚀

### K1002_02 – Name male gradske automobile (nazive modela malih, kompaktnih automobila) poznate na području bivše Jugoslavije.
Granice: Samo nazivi modela malih i kompaktnih automobila, jedan odgovor po modelu; nazivi marki (npr. samo „Fiat“) se ne priznaju.
Odgovori: Zastava 126; Fiat 500; Fiat Panda; Fiat Punto; Renault Clio; Renault Twingo; Peugeot 106; Peugeot 206; Citroën 2CV 🚀; Citroën C1; VW Polo; Opel Corsa; Ford Fiesta; Smart Fortwo; Suzuki Swift; Mini; Zastava Koral; Kia Picanto; Hyundai i10; Škoda Fabia; Seat Ibiza; Toyota Aygo; Daewoo Matiz 🚀

### K1003_01 – Navedi dijelove motora automobila.
Granice: Dijelovi unutar motora ili izravno na njemu; ne karoserijski dijelovi i ne tekućine.
Odgovori: Svjećica; Klip; Ventil; Razvodni remen; Radilica; Glava motora; Blok motora; Karburator; Turbina; Injektor; Filter ulja; Bregasta osovina; Klipnjača; Razvodni lanac; Pumpa za vodu; Termostat; Alternator; Zamajac 🚀; Prigušnica 🚀; Klipni prsten; Usisna grana; Ispušna grana

### K1003_02 – Navedi dijelove automobila koji se troše i moraju se mijenjati.
Granice: Dijelovi s ograničenim vijekom trajanja koji se redovito mijenjaju; ne tekućine, ne gume i ne svjećice.
Odgovori: Kočione pločice; Kočioni diskovi; Amortizeri; Akumulator; Metlice brisača; Žarulje; Kvačilo; Filter zraka; Ležaj kotača; Remen agregata; Kočione papuče; Homokinetički zglob; Kuglični zglob; Silentblok 🚀; Gumena manšeta 🚀; Kočione cijevi

### K1004_01 – Name alat koji se nalazi u domaćoj garaži ili radionici.
Granice: Ručni i električni alati; ne dijelovi automobila, ne materijali (vijci, boje, lijepila), ne vrtni strojevi.
Odgovori: čekić; odvijač; kliješta; ključ; ručna pila; bušilica; mjerna traka; brusilica; turpija; sjekira; stega; kružna pila; dlijeto 🚀; libela; nivelir; kompresor; imbus ključ; stolna bušilica 🚀; glodalica

### K1004_02 – Name nešto što ljudi obično drže u prtljažniku auta.
Granice: Predmeti za svakodnevnu upotrebu; ne oprema za kvar (trokut, dizalica, rezervni kotač, prva pomoć), ne dijelovi automobila.
Odgovori: kišobran; deka; ručnik; vreća za smeće; platnena vrećica; sportska torba; kolica; kišna odjeća; suncobran; kanta za vodu; gumene čizme; pelene 🚀; hladnjak 🚀; bicikl; kavez za kućnog ljubimca

### K1005_01 – Name uređaje koje se u kućanstvu pune ili napajaju putem USB-a.
Granice: Uređaj se računa ako se puni ili radi preko USB priključka (kabelom ili USB punjačem). Ne računaju se punjači i uređaji koji rade samo na struju iz utičnice bez USB-a.
Odgovori: mobitel; tablet; prijenosno računalo; power banka; bežične slušalice; pametni sat; Bluetooth zvučnik; e-čitač; fitness narukvica; električna četkica za zube; električni brijač; LED svjetiljka; USB grijač za ruke 🚀; USB mini hladnjak 🚀

### K1005_02 – Name uređaje koje se u kućanstvu priključuju na strujnu utičnicu.
Granice: Uređaj se računa ako se radi na struju iz zidne utičnice pomoću kabela s utikačem. Ne računaju se trajno ugrađeni elementi (sklopke, ugrađeni bojler, luster) ni uređaji koji rade samo na baterije ili samo na USB.
Sumnjivo: preklapanje 0.38
Odgovori: hladnjak; perilica rublja; perilica posuđa; mikrovalna pećnica; električni kuhalo za vodu; usisavač; glačalo; fen; toster; aparat za kavu; mikser; blender; televizor; stolno računalo; pisač; sušilica za rublje; klima uređaj; stolna lampa; radio; aparat za sladoled 🚀; masažna fotelja 🚀

### K1006_01 – Navedi marku kućne elektronike ili bijele tehnike iz bivše Jugoslavije (televizori, audio, kućanski aparati).
Granice: Samo marke koje su proizvodile u bivšoj Jugoslaviji; ne računaju se današnje svjetske marke bez domaće proizvodnje (npr. Samsung, Sony, Bosch).
Sumnjivo: malo odgovora (7)
Odgovori: Gorenje; Vox; Iskra; Jugoton; Obod 🚀; EI Niš; Rudi Čajavec 🚀

### K1006_02 – Navedi električni uređaj koji se tipično nalazi u dnevnoj sobi u bivšoj Jugoslaviji.
Granice: Ne računaju se uređaji iz kuhinje i aparati za njegu kose; ne računa se samo utičnica ili kabel.
Odgovori: Televizor; Radio; Lampa; Telefon; Gramofon; Kasetofon; Videorekorder; Zvučnici; Grijalica; Usisavač; Pojačalo; DVD player; Ventilator; Satelitski prijemnik; Električni kamin 🚀; Električne orgulje 🚀

### K1101_02 – Navedi poznat lijek (tabletu ili kremu) koji se prodaje u ljekarnama širom bivše Jugoslavije.
Granice: Samo poznati zaštićeni nazivi tableta i krema, ne sirupi, ne injekcije, ne čajevi i ljekovite biljke; ne generički nazivi koji nisu marka.
Odgovori: Aspirin; Brufen; Panadol; Nurofen; Voltaren; Bepanthen; Zovirax; Canesten; Lamisil; Fluimucil; Gaviscon 🚀; Rutinoscorbin 🚀; Gripex; Zyrtec; Valium; Xanax; Dulcolax

### K1103_01 – Navedi operaciju ili kirurški zahvat koji se u bolnicama često radi.
Granice: Samo kirurški zahvati na ljudima (operacije u bolnici ili ambulanti); ne dijagnostički pregledi, ne lijekovi, ne fizikalna terapija.
Odgovori: Apendektomija; Carski rez; Operacija kile; Vađenje krajnika; Operacija mrene; Premosnica srca; Uklanjanje žučnog mjehura; Ugradnja umjetnog kuka; Ugradnja umjetnog koljena; Transplantacija bubrega; Transplantacija jetre; Uklanjanje maternice; Uklanjanje dojke; Amputacija; Ugradnja pejsmejkera; Plastika nosa; Operacija rascjepa usne 🚀; Vazektomija 🚀; Operacija hemoroida; Uklanjanje prostate; Uklanjanje štitnjače; Rekonstrukcija križnog ligamenta; Operacija karpalnog kanala; Laserska operacija oka; Vađenje umnjaka; Angioplastika; Otvorena operacija srca; Podvezivanje jajovoda

### K1104_01 – Navedi aktivnost kojom se ljudi u bivšoj Jugoslaviji opuštaju i smanjuju stres.
Granice: Samo radnje koje ljudi rade za opuštanje (ne biljke, lijekovi ni čajevi); jedna aktivnost po odgovoru.
Odgovori: Šetnja; Kafa u kafiću; Kupanje u moru; Roštilj s prijateljima; Ribolov; Čitanje knjiga; Kuhanje; Ležanje na suncu; Dremanje poslije ručka; Vrtlarenje; Planinarenje; Joga; Sauna; Kupanje u termama; Masaža; Igranje šaha; Igranje belota; Gledanje zalaska sunca; Igranje tavle 🚀; Pjevanje u klapi 🚀

### K1105_01 – Navedi zaštitnu opremu koja se koristi u sportu i štiti tijelo.
Granice: Oprema koja štiti dio tijela pri sportu (npr. kaciga, štitnici, rukavice, zaštitne naočale). Ne računaju se sportski rekviziti bez zaštitne funkcije (lopta, reket, koplje).
Odgovori: kaciga; štitnici za potkoljenice; boksačke rukavice; zaštitne rukavice; zaštitne naočale; zubni štitnik; hokejaška maska; štitnici za ramena; jahaća kaciga 🚀; suspenzor 🚀

### K1105_02 – Navedi imenovanu vježbu za istezanje ili kondiciju.
Granice: Samo nazvane vježbe (npr. sklekovi, trbušnjaci, čučnjevi). Ne računaju se opći pojmovi (zagrijavanje, istezanje, kardio) ni sportovi.
Odgovori: sklekovi; trbušnjaci; čučnjevi; zgibovi; iskorak; daska; pretklon; mačka-deva; burpee; skakanje užeta; žabice 🚀; hodanje na rukama 🚀

### K1106_01 – Name nazvane frizure i rezove koji su bili ili jesu popularni na prostoru bivše Jugoslavije.
Granice: Samo nazvane frizure i rezovi (npr. bob, pixie); ne opisi poput „kratka kosa“ ili „duga kosa“, ne boje kose i ne frizerski saloni.
Odgovori: Bob; Pixie; Mullet; Pudlica 🚀; Afro; Punđa 🚀; Konjski rep; Undercut; Fade; Buzz cut; Bubikopf; Pompadour; Mohawk; Dredlokovi; Pageboy

### K1106_02 – Name marke parfema i mirisa koje se prodaju u cijeloj regiji bivše Jugoslavije.
Granice: Samo nazivi marki (kuća ili linija) parfema i toaletne vode; ne nazivi pojedinih mirisa, ne deodoranti, kreme ni trgovine.
Odgovori: Chanel; Dior; Gucci; Versace; Giorgio Armani; Hugo Boss; Calvin Klein; Dolce & Gabbana; Yves Saint Laurent; Lancôme; Givenchy; Paco Rabanne; Hermès; Davidoff 🚀; Azzaro; Avon; Oriflame; Nina Ricci; Burberry; Jean Paul Gaultier; Elizabeth Arden; Adidas 🚀; Lacoste; Tommy Hilfiger; Ralph Lauren; Montblanc; Kenzo; Guerlain; Carolina Herrera

### K1201_01 – Navedi vrstu kaputa ili jakne koju možeš nositi zimi.
Granice: Samo nazivi vrsta kaputa i jakni (npr. parka, anorak). Ne računaju se materijali (vuna, perje), dijelovi odjeće, marke ni opći pojmovi poput "odjeća".
Odgovori: Parka; Anorak; Pernata jakna; Vjetrovka; Kaput; Kožuh; Bunda; Kabanica; Bombarder; Gabardin; Duffle coat; Skijaška jakna; Sako; Blejzer; Ogrtač; Šinjel 🚀; Pelerina 🚀