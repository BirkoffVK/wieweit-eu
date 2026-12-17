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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Name poznate prirodne vodopade (slapove) na području bivše Jugoslavije.
Granice: Zählt: Samo prirodni slapovi u cijeloj regiji. Ne zählt: brane, hidroelektrane, fontane ni umjetne kaskade.
Sumnjivo: malo odgovora (6)
Odgovori: Veliki slap; Skradinski buk; Štrbački buk 🚀; Kravice; Savica; Peričnik 🚀

### K0103_01 – Navedi mjesto na prostoru bivše Jugoslavije u čijem je nazivu „planina“, „brdo“, „gora“ ili „vrh“.
Granice: Računaju se naselja, gradovi i općine čiji naziv sadrži riječ za planinu, brdo, goru ili vrh (uključujući oblike poput Podgorica). Ne računaju se planine i brda kao zemljopisni objekti bez naselja.
Sumnjivo: malo odgovora (7)
Odgovori: Podgorica; Nova Gorica; Velika Gorica; Podgora; Vrhovine; Brdo pri Kranju 🚀; Brdovec 🚀

### K0103_02 – Navedi mjesto na prostoru bivše Jugoslavije u čijem je nazivu svetac (Sveti, Sveta, Sv., Šent-, Sankt ili San).
Granice: Računaju se naselja i gradovi čiji naziv sadrži ime sveca ili oblik Sveti/Sveta/Šent. Ne računaju se naselja koja se zovu samo po blagdanu ili danu (npr. Sveta Nedelja).
Sumnjivo: malo odgovora (8)
Odgovori: Sveti Stefan; Sveti Ivan Zelina; Šentjur 🚀; Sveti Martin na Muri; Sveti Filip i Jakov; Šentvid; Sveti Rok; Sveti Nikole 🚀

### K0103_04 – Navedi mjesto na prostoru bivše Jugoslavije u čijem je nazivu „novi“, „nova“ ili „novo“.
Granice: Računaju se gradovi, općine i naselja čiji naziv sadrži pridjev novi/nova/novo (npr. Novi Sad, Novo Mesto). Ne računaju se nazivi u kojima „nov“ nije pridjev „novi“ u značenju „nov“.
Odgovori: Novi Sad; Novo Mesto; Novi Pazar; Nova Gorica; Novi Beograd; Nova Gradiška; Novigrad; Novi Travnik; Novi Marof; Novi Vinodolski; Novo Sarajevo; Novi Grad; Nova Varoš; Novo Brdo 🚀; Novi Bečej 🚀

### K0104_01 – Navedi poznati ili visoki planinski vrh na prostoru bivše Jugoslavije.
Granice: Samo pojedinačni, imenovani vrh; ne cijeli planinski lanac, ne planina kao cjelina, ne naselje ni nacionalni park.
Odgovori: Triglav; Dinara; Maglić; Bjelašnica; Mangart; Đeravica; Bobotov kuk; Zla kolata; Golem Korab; Titov vrh 🚀; Midžor 🚀; Visoki Visitor; Škrlatica; Grintovec; Sveti Jure; Pančićev vrh; Ljuboten; Vaganski vrh; Zelena glava

### K0104_02 – Navedi povijesnu pokrajinu ili tradicionalno imenovano regiju na prostoru bivše Jugoslavije.
Granice: Samo tradicionalna, povijesna ili zemljopisna imena regija i pokrajina; ne cijeli države, ne republike, ne gradovi ni općine, ne upravne jedinice novijeg datuma.
Sumnjivo: preklapanje 0.40
Odgovori: Istra; Dalmacija; Slavonija; Vojvodina; Lika; Banat; Srem; Međimurje; Hercegovina; Šumadija; Hrvatsko zagorje; Bačka; Baranja; Gorski kotar; Kordun; Podravina; Posavina; Dalmatinska Zagora; Bosanska krajina; Sandžak; Kranjska; Štajerska; Koroška; Primorska; Boka kotorska; Metohija; Dolenjska; Gorenjska; Prekmurje; Pomoravlje; Zeta; Bela krajina 🚀; Polimlje 🚀

### K0104_03 – Navedi nacionalni park na prostoru bivše Jugoslavije.
Granice: Samo službeno proglašeni nacionalni parkovi; ne parkovi prirode, regionalni parkovi, krajobrazni parkovi ni zaštićena područja nižeg statusa.
Sumnjivo: preklapanje 0.35
Odgovori: Plitvička jezera; Krka; Triglav; Durmitor; Lovćen; Kornati; Mljet; Paklenica; Đerdap; Tara; Brijuni; Biogradska gora; Sutjeska; Una; Prokletije; Fruška gora; Kopaonik; Risnjak; Sjeverni Velebit; Šar planina; Pelister; Mavrovo; Sharr; Galičica; Kozara 🚀; Skadarsko jezero 🚀

### K0105_02 – Navedi skijaško ili zimskosportsko središte u regiji.
Granice: Skijaška središta sa žičarama i stazama, poznata turistima; ne sama planina bez skijališta.
Sumnjivo: preklapanje 0.31
Odgovori: Kopaonik; Kranjska Gora; Jahorina; Bjelašnica; Zlatibor; Krvavec; Vlašić 🚀; Mavrovo; Sljeme; Vogel; Rogla; Mariborsko Pohorje; Golte 🚀; Bjelolasica; Platak; Divčibare

### K0105_03 – Navedi malo obalno ribarsko mjesto ili luku.
Granice: Male obalne ribarske luke i mjesta s ribarskom tradicijom; ne veliki gradovi i ne otoci.
Odgovori: Piran; Perast; Izola; Rabac; Primošten; Orebić; Lovran; Mali Ston 🚀; Mošćenička Draga 🚀; Vrsar; Karlobag; Čavtat; Bigova; Prčanj

### K0106_01 – Name industrijske gradove na području bivše Jugoslavije.
Granice: Gradovi poznati po teškoj industriji, metalurgiji, rudarstvu ili brodogradnji; ne računaju se gradovi koji su samo luke, sveučilišta ili turistička mjesta.
Odgovori: Zenica; Tuzla; Kakanj; Banovići; Breza; Lukavac; Mostar; Sisak; Kutina; Pula; Split; Rijeka; Velenje; Trbovlje; Hrastnik; Zagorje ob Savi; Jesenice; Ravne na Koroškem; Bor; Majdanpek; Smederevo; Pančevo; Kragujevac; Lazarevac 🚀; Obrenovac; Kostolac; Pljevlja 🚀; Nikšić; Kosovska Mitrovica; Obilić

### K0201_03 – Navedi prvu razinu upravne podjele (županiju, pokrajinu, entitet ili distrikt) jedne od država regije.
Granice: Imenovana jedinica prve razine upravne podjele jedne od država regije (npr. županija u Hrvatskoj, pokrajina u Srbiji, entitet u BiH, distrikt). Općine, gradovi i druge niže jedinice se ne računaju.
Sumnjivo: malo odgovora (8)
Odgovori: Vojvodina; Republika Srpska; Federacija Bosne i Hercegovine; Istarska županija; Splitsko-dalmatinska županija; Osječko-baranjska županija; Međimurska županija 🚀; Brčko distrikt 🚀

### K0202_02 – Navedi planinski prijevoj (sedlo) na prostoru bivše Jugoslavije, poznat po cesti ili planinskom putu.
Granice: Imenovani prijevoji i sedla cesta ili planinskih staza; ne planine, ne vrhovi i ne tuneli.
Sumnjivo: malo odgovora (9)
Odgovori: Vršič; Ljubelj; Vratnik; Ivan sedlo; Predel 🚀; Veliki Alan 🚀; Mali Alan; Kapela; Sozina

### K0202_03 – Navedi planinsko selo ili naselje na prostoru bivše Jugoslavije, poznato turistima.
Granice: Sela i planinska naselja u gorama ili na planinskim visoravnima; ne gradovi, ne nacionalni parkovi i ne ski-centri bez naselja.
Odgovori: Kranjska Gora; Trenta; Ribčev Laz; Stara Fužina; Solčava; Zlatibor; Mavrovo; Galičnik 🚀; Lukomir 🚀; Brezovica; Kolašin

### K0203_01 – Name eine Hauptstadt eines Landes außerhalb Europas.
Granice: Nur Hauptstädte souveräner Staaten außerhalb Europas; keine Regionalhauptstädte, keine Städte, die nicht Hauptstadt sind; Türkei, Georgien, Armenien, Aserbaidschan und Israel-Jerusalem zählen nicht.
Odgovori: Washington; Mexiko-Stadt; Ottawa; Brasília; Buenos Aires; Lima; Santiago de Chile; Bogotá; Caracas; Havanna; Quito; La Paz; Montevideo; Asunción; Ciudad de Panamá; Kingston; San José; Managua; Tegucigalpa; San Salvador; Guatemala-Stadt; Belmopan; Santo Domingo; Port-au-Prince; Kairo; Tripolis; Tunis; Algier; Rabat; Dakar; Nairobi; Addis Abeba; Kampala; Kigali; Daressalam; Lusaka; Harare; Maputo; Pretoria; Windhuk; Luanda; Kinshasa; Brazzaville; Jaunde; Abuja; Accra; Bamako; Niamey; Khartum; Juba; Nuakschott; Ouagadougou 🚀; Antananarivo; Gaborone; Maseru; Mbabane; Yamoussoukro; Tokio; Peking; Seoul; Pjöngjang; Taipeh; Manila; Hanoi; Bangkok; Vientiane; Phnom Penh; Kuala Lumpur; Singapur; Jakarta; Dili; Naypyidaw; Yangon; Neu-Delhi; Islamabad; Kabul; Teheran; Bagdad; Riad; Damaskus; Beirut; Amman; Kuwait-Stadt; Doha; Abu Dhabi; Dubai; Manama; Maskat; Sanaa; Astana; Taschkent; Bischkek; Duschanbe; Aschgabat; Ulan Bator; Kathmandu; Thimphu 🚀; Dhaka; Colombo; Malé; Canberra; Wellington; Port Moresby; Suva; Apia; Nukuʻalofa; Honiara; Port Vila; Tarawa; Majuro; Palikir; Funafuti; Yaren; Ngerulmud

### K0301_01 – Name nešto što vozači na dugom putovanju autocestom u bivšoj Jugoslaviji vide ili susreću na cesti.
Granice: Računaju se objekti, mjesta i situacije na autocesti ili uz nju (npr. naplatna postaja, odmorište). Ne računaju se gradovi, tuneli ni nazivi tvrtki.
Odgovori: naplatna postaja; odmorište; benzinska crpka; granični prijelaz; policijska kontrola; radovi na cesti; prometna gužva; prometna nesreća; brzinska kamera; ležeći policajac; most; restoran uz cestu; motel; servis za vozila; stoka na cesti 🚀; prodavači voća uz cestu 🚀

### K0301_02 – Name poznate cestovne tunele u bivšoj Jugoslaviji koje koriste automobili.
Granice: Računaju se imenovani cestovni tuneli kroz planine, brda ili ispod njih na području bivše Jugoslavije. Ne računaju se željeznički tuneli, pothodnici ni tuneli u gradovima bez posebnog imena.
Sumnjivo: malo odgovora (7)
Odgovori: Učka; Karavanke; Ljubelj; Mala Kapela; Sveti Rok; Sozina 🚀; Vrmac 🚀

### K0302_01 – Name dijelove ili opremu vagona i lokomotive, unutrašnje ili vanjske.
Granice: Vrijedi bilo koji dio ili oprema vagona ili lokomotive, unutra ili vani. Ne vrijede cijeli vlakovi, tračnice, kolodvori ni signali uz prugu.
Odgovori: pantograf; kotač; prozor; vrata; sjedalo; odbojnik; kvačilo; kabina strojovođe; reflektor; zahod; bogi 🚀; klima-uređaj; pepeljara 🚀

### K0303_01 – Name marku osobnih automobila koja se prodaje ili proizvodi u Europi.
Granice: Samo marke osobnih automobila (ne kamioni, motocikli, autobusi ni modeli kao nazivi); marka mora biti stvarno prisutna na europskom tržištu ili proizvedena u Europi.
Odgovori: Volkswagen; Mercedes-Benz; BMW; Audi; Opel; Renault; Peugeot; Citroën; Fiat; Škoda; Zastava; Ford; Toyota; Hyundai; Kia; Dacia; Seat; Lada; Tesla; Volvo; Mazda; Honda; Nissan; Suzuki; Mitsubishi; Subaru; Porsche; Ferrari; Lamborghini; Jaguar; Land Rover; Alfa Romeo; Lancia; Mini; Smart; Chevrolet; Cadillac; Jeep; Dodge; Chrysler; Lexus; BYD; MG; Saab; Bugatti; Lotus; McLaren; Aston Martin; Maserati; Bentley; Rolls-Royce; Ssangyong; Daewoo; Cupra; Polestar; Infiniti; Genesis; Chery; Abarth; Alpine; DS; Trabant 🚀; Tatra 🚀

### K0303_02 – Name prekršaj u vožnji zbog kojeg vozača može zaustaviti ili kazniti policija.
Granice: Samo ponašanje vozača tijekom vožnje (ne parkiranje, ne prometne nesreće, ne dokumenti i ne tehnički pregled); radnja mora biti kažnjiva u većini zemalja regije.
Odgovori: prekoračenje dopuštene brzine; vožnja pod utjecajem alkohola; vožnja bez vezanja sigurnosnog pojasa; korištenje mobitela za vrijeme vožnje; vožnja na crveno svjetlo; vožnja pod utjecajem droga; vožnja bez vozačke dozvole; nepropisno preticanje; nepoštivanje znaka STOP; nepoštivanje prednosti prolaska; vožnja bez obvezne osiguranja; vožnja preblizu vozilu ispred; vožnja u suprotnom smjeru; bijeg s mjesta prometne nesreće; nepravilno osiguravanje djeteta u autu; vožnja s neupaljenim svjetlima po lošem vidljivosti; prekomjerno dimljenje ispušnih plinova 🚀; vožnja unatrag na autocesti 🚀

### K0304_01 – Navedi nešto što se radi ili nalazi u putničkom terminalu zračne luke.
Granice: Koraci putovanja i mjesta u terminalu (šalteri, kontrole, izlazi, prodajni i uslužni sadržaji); ne nazivi zračnih luka, aviokompanija, zrakoplova ni gradova.
Odgovori: check-in; sigurnosna kontrola; putovnička kontrola; carinska kontrola; ukrcaj; izlaz za ukrcaj; traka za prtljagu; šalter za prtljagu; duty free; čekaonica; informacije; mjenjačnica; bankomat; kafić; restoran; toalet; ljekarna; kolica za prtljagu; odlasci i dolasci; taksi stajalište; molitvena soba 🚀; vaga za prtljagu 🚀