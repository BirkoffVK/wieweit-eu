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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2104_01 – Navedi kaktus ili sukulentnu biljku koju se uzgaja kao sobnu biljku u stanu.
Granice: Biljke s mesnatim, zadebljalim listovima ili stabljikama koje se drže u kući ili stanu; ne vrijede vrtne biljke koje rastu vani ni rodovi bez sukulentnih osobina.
Odgovori: Aloja; Bodljikava kruška; Agava 🚀; Šlumbergera; Kalanhoja; Zmijski jezik; Debeljača; Ehеverija; Haworthia; Zlatna bačva; Mamilarija; Krunski trn; Živi kamenčići 🚀

### K2106_01 – Name grmove koji se sade kao živica ili ukrasni grm u vrtu.
Granice: Samo grmovi koji se u vrtu ili uz kuću sade kao živica ili ukras; ne drveće, ne voće koje se bere, ne zeljaste biljke.
Odgovori: Ruža; Šimšir; Oleander; Jorgovan; Hortenzija; Glog; Forzicija; Lovorika; Kamelija; Bazga; Svib; Kotoneaster; Spiraea; Berberis; Mirta 🚀; Tamariks 🚀

### K2203_01 – Navedi mjerni uređaj ili instrument koji se koristi u kući, školi, autu ili laboratoriju.
Granice: Samo uređaji i instrumenti za mjerenje; ne mjerne jedinice (npr. metar, litra) i ne sami pojmovi mjera.
Odgovori: Termometar; Vaga; Brzinomjer; Ravnalo; Sat; Štoperica; Vodomjer; Plinomjer; Barometar; Multimetar; Alkotest; Pipeta; Mjerna traka; Električno brojilo; Libela; Higrometar; Kutomjer; Menzura; Manometar; Ampermetar; Voltmetar; Tlakomjer; Šubler 🚀; Pedometar 🚀; Areometar; Tahometar

### K2204_01 – Name dobitnika Nobelove nagrade koje poznaju ljudi u regiji.
Granice: Ime osobe koja je dobila Nobelovu nagradu u bilo kojem području i iz bilo koje države, a koju ljudi u regiji poznaju; ne računaju se laureati koje ovdje gotovo nitko ne poznaje.
Odgovori: Ivo Andrić; Majka Tereza; Albert Einstein; Marie Curie; Nelson Mandela; Barack Obama; Bob Dylan; Ernest Hemingway; Rabindranath Tagore; Gabriel García Márquez; Pablo Neruda; Albert Camus; Malala Yousafzai; Peter Handke; Martti Ahtisaari; Lavoslav Ružička 🚀; Vladimir Prelog 🚀

### K2205_01 – Name prirodnu katastrofu koja se pamti na području bivše Jugoslavije.
Granice: Nazivi konkretnih događaja ili vrste prirodnih katastrofa (potres, poplava itd.) s područja bivše Jugoslavije; ne računaju se ratovi, epidemije ni tehnološke nesreće.
Odgovori: Potres u Skopju 1963; Zagrebački potres 2020; Petrinjski potres 2020; Banjalučki potres 1969; Crnogorski potres 1979; Dubrovački potres 1667 🚀; Poplave na Savi 2014; Poplave u Sloveniji 2023; Potres; Poplava; Suša; Šumski požar; Klizište; Bujica; Toplinski val; Tuča; Lavina 🚀

### K2205_02 – Name vjetar ili olujni vjetar koji je karakterističan za područje bivše Jugoslavije.
Granice: Regionalni nazivi vjetrova s područja bivše Jugoslavije ili poznati nazivi vjetrova iz ovog područja; ne računaju se opći pojmovi kao vjetar, oluja ili uragan.
Odgovori: Bura; Jugo; Košava 🚀; Maestral; Vardarac; Gregal; Tramontana; Levant; Ponente; Lebić 🚀

### K2206_01 – Navedi ravni geometrijski lik.
Granice: Samo dvodimenzionalni likovi u ravnini; ne tijela, ne pojmovi iz računa, ne mjerne jedinice.
Odgovori: trokut; kvadrat; krug; pravokutnik; kružnica; romb; paralelogram; trapez; elipsa; polukrug; peterokut; šesterokut; osmerokut; sedmerokut; deseterokut; zvijezda; srce 🚀; deltoid 🚀

### K2301_01 – Name političku stranku iz bilo koje zemlje bivše Jugoslavije, aktualnu ili nekadašnju.
Granice: Ne vrijede koalicije, pokreti bez stranačkog statusa ni pojedinačni političari; ne vrijede ni stranke iz drugih država.
Odgovori: HDZ; SDP; HSS; HSP; HNS; HSLS; HDSSB; SKH; Dosta je bilo 🚀; SDA; SDP BiH; SDS (BiH); SNSD; Most; Naša stranka; DPS; SNP; Demokratska Crna Gora; ZBCG; DF; Evropa sad 🚀; VMRO-DPMNE; SDSM; DUI; LDP; SNS; DS; SPS; SRS; DSS; SPO; G17 Plus; LSV; SKJ; LDK; PDK; Vetëvendosje; AAK; Srpska lista; SDS (Slovenija); LDS; NSi; SLS; Gibanje Svoboda; SD; Lista Marjana Šarca; Zares

### K2302_01 – Name historično oružje ili oklop koji su se koristili na području bivše Jugoslavije u prošlim stoljećima.
Granice: Vojno oružje i zaštitna oprema iz prošlih stoljeća (npr. mačevi, sablje, koplja, štitovi, oklopi, samostreli, topovi, puške); ne vrijede moderna vatrena oružja 20. i 21. stoljeća ni suvremena vojna oprema.
Odgovori: Mač; Sablja; Handžar; Jatagan; Buzdovan; Koplje; Štit; Luk; Samostrel; Sjekira; Helebarda 🚀; Puška; Mušketa; Kremenjača; Kubura 🚀; Pištolj; Bodež; Top; Oklop; Pancir; Kaciga

### K2303_02 – Name vojne činove, rodove vojske ili nazive vojnih postrojbi iz vojski bivše Jugoslavije.
Granice: Činovi od vojnika do generala, rodovi vojske i nazivi postrojbi (npr. brigada, divizija); ne nazivi vojnih škola, ne ratovi i ne pojedine vojne jedinice s imenom.
Odgovori: General; Pukovnik; Bojnik; Kapetan; Natporučnik 🚀; Poručnik; Narednik; Vodnik 🚀; Kaplar; Vojnik; Pješaštvo; Artiljerija; Oklopne jedinice; Mornarica; Ratno zrakoplovstvo i PVO; Vojna policija; Brigada; Divizija; Bataljon; Korpus

### K2305_01 – Name boga ili božicu iz drevnih mitologija (grčke, rimske, egipatske, nordijske, mezopotamske ili perzijske).
Granice: Samo bogovi i božice drevnih kultura; ne heroji, ne smrtnici, ne demoni i ne kasniji kršćanski ili srednjovjekovni likovi.
Odgovori: Zeus; Hera; Posejdon; Hades; Atena; Apolon; Artemida; Afrodita; Ares; Hermes; Dionis; Hefest; Demetra; Hestija; Gaja; Kronos; Eros; Nike; Priap 🚀; Jupiter; Junona; Neptun; Pluton; Minerva; Mars; Venera; Merkur; Vulkan; Ceres; Diana; Vesta; Bakho; Kupido; Janus; Saturn; Flora; Ra; Izida; Oziris; Anubis; Tot; Set; Ptah; Amon; Hator; Bastet; Bes 🚀; Sobek; Odin; Thor; Loki; Freyja; Frigga; Freyr; Baldr; Tyr; Heimdall; Marduk; Ištar; Enlil; Šamaš; Ahura Mazda; Mitra

### K2305_02 – Name izum ili građevinu iz antike (do oko 500. god. n. e.) koji su prvi put napravljeni ili izgrađeni u drevnim civilizacijama.
Granice: Samo stvari koje su prvi put napravljene ili izgrađene u antici (npr. Egipat, Mezopotamija, Grčka, Rim); ne srednji vijek, ne novo doba i ne osobe.
Odgovori: Kotač; Piramida; Papirus; Olimpijske igre; Kolosej; Panteon; Pulska arena; Dioklecijanova palača; Felix Romuliana; Rimski akvadukt; Via Egnatia; Rimske terme; Kovani novac; Sunčani sat; Klepsidra; Antikitera mehanizam 🚀; Eratostenovo mjerenje Zemlje 🚀; Kolos s Rodosa; Aleksandrijski svjetionik; Puhano staklo; Klinasto pismo; Hijeroglifi; Egipatski kalendar; Arhimedov vijak; Rimski luk; Rimski beton

### K2306_01 – Name igračku, društvenu igru ili dječju manију iz bivše Jugoslavije od 1960-ih
Granice: Igračke, društvene igre i dječje modne hitove koje su djeca u bivšoj Jugoslaviji imala; ne računaju se računala, konzole ni mobiteli.
Odgovori: Čovječe, ne ljuti se; Rubikova kocka; Monopol; Stolni nogomet; Klikeri 🚀; Pištolj na kapiće; Hula obruč; Jo-jo; Frizbi; Sličice; Matchbox autići; Tamagotchi 🚀; Pikado; Leteći zmaj; Barbie; Pokemon karte

### K2401_01 – Name filozofa ili mislioca koje poznaju ljudi u bivšoj Jugoslaviji.
Granice: Filozofi i eseisti iz bilo kojeg razdoblja i zemlje; političari i znanstvenici bez filozofskog djela se ne broje.
Odgovori: Platon; Aristotel; Sokrat; Kant; Nietzsche; Marx; Hegel; Descartes; Rousseau; Voltaire; Sartre; Camus; Konfucije; Montaigne; Kierkegaard; Heidegger; Spinoza; Pascal; Russell; Engels; Erich Fromm; Diogen 🚀; Wittgenstein 🚀; Mihailo Marković; Gajo Petrović; Milan Kangrga; Danko Grlić

### K2401_02 – Name pjesnika čije se pjesme čitaju u bivšoj Jugoslaviji.
Granice: Pjesnici iz bilo koje zemlje i razdoblja, uključujući domaće; pisci koji su prvenstveno romanopisci ili dramatičari se ne broje.
Odgovori: Njegoš; Prešeren; Zmaj; Goethe; Shakespeare; Puškin; Dante; Petrarca; Byron; Neruda; Rilke; Heine; Ujević; Cesarić; Šimić; Gundulić; Preradović; Kranjčević; Radičević; Desanka Maksimović; Vasko Popa; Vesna Parun; Mak Dizdar 🚀; Omar Hajam 🚀; Lorca; Majakovski; Esenjin; Ritsos

### K2402_01 – Name novine ili časopise koji su poznati u više zemalja bivše Jugoslavije.
Granice: Naslovi dnevnih novina, tjednika i časopisa iz regije; ne TV kanali, ne radio postaje, ne samo internetski portali.
Odgovori: Večernji list; Jutarnji list; Politika; Blic; Oslobođenje; Dnevni avaz; Delo; Slovenske novice; Kurir; Sportske novosti; Slobodna Dalmacija; Večernje novosti; Vjesnik; Vreme; NIN; Mladina; Vijesti; Nacional; Dan; Pobjeda; Utrinski vesnik; Koha Ditore; Nezavisne novine; Fokus; Slobodna Bosna; Nova Makedonija; Večer; Ilustrovana Politika 🚀; Borba 🚀

### K2402_02 – Name regionalne dijalekte ili jezike manjina koji se govore na području bivše Jugoslavije.
Granice: Nazivi lokalnih govora i jezika manjina koji se govore u regiji; ne službeni jezici država, ne jezici iseljenika izvan regije.
Odgovori: Mađarski; Albanski; Turski; Romski; Talijanski; Čakavski; Kajkavski; Štokavski; Slovački; Rumunjski; Češki; Ukrajinski; Torlački; Šokački; Bunjevački; Prekmurski; Rusinski; Aromunski; Šopski; Goranski 🚀; Istroromunski 🚀

### K2403_01 – Name vrste knjiga i publikacija (npr. atlas, kuharica, enciklopedija, strip i slične vrste).
Granice: Samo vrste (tipovi) knjiga i tiskanih publikacija; ne pojedinačni naslovi, ne autori i ne književni žanrovi poput bajke ili pjesme.
Odgovori: Enciklopedija; Atlas; Kuharica; Rječnik; Strip; Udžbenik; Roman; Časopis; Novine; Lektira; Zbirka pjesama; Antologija; Biografija; Vodič; Katalog; Brošura; Slikovnica; Priručnik; Leksikon; Zbornik; Memoari; Kalendar; Zbirka zadataka; Telefonski imenik 🚀; Almanah 🚀; Bibliografija; Kronika

### K2403_02 – Name naslove knjiga (romana, pripovijedaka, bajki, priča za djecu) koje su snimljene kao film ili TV-serija poznata u regiji.
Granice: Samo naslovi knjiga koje su bile predložak za film ili seriju; ne samo naslov filma bez knjige i ne samo ime autora.
Odgovori: Winnetou 🚀; Kekec; Doktor Živago; Harry Potter; Gospodar prstenova; Pinokio; Heidi; Tom Sawyer; Prohujalo s vihorom; Mary Poppins; Bambi; Na Drini ćuprija; Povratak Filipa Latinovicza; Ana Karenjina; Zločin i kazna; Mali princ; Šegrt Hlapić 🚀

### K2404_01 – Navedi pisaći ili likovni pribor (predmet kojim se piše ili crta).
Granice: Samo predmeti kojima se piše ili crta; ne papir, ne ljepilo, ne računala i ne uredski materijal.
Sumnjivo: preklapanje 0.42
Odgovori: Olovka; Kemijska olovka; Flomaster; Bojice; Kreda; Marker; Kist; Šestar; Pisaća mašina; Nalivpero; Voštanka; Tinta; Pastelne boje; Vodene boje; Tempera; Tuš; Tintarnica; Ugljen 🚀; Pero od trske 🚀