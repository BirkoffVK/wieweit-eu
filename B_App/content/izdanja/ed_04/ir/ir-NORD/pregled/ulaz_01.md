# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Nordics and Baltics" (countries: DK, EE, FI, FO, IS, LT, LV, NO, SE). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Svenska.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Name naturliga vattenfall i Norden och Baltikum.
Granice: Bara naturliga vattenfall. Inga dammar, fontäner, kanaler eller forsar utan tydligt fall.
Odgovori: Gullfoss; Dettifoss; Seljalandsfoss; Skógafoss; Goðafoss; Svartifoss; Njupeskär; Vettisfossen; Kjosfossen; Låtefossen; Ventas rumba; Háifoss; Hraunfossar; Ristafallet; Tännforsen; Jägala juga; Keila-Joa 🚀; Múlafossur 🚀

### K0101_03 – Name kanaler och farleder i Norden och Baltikum som är konstgjorda eller kanaliserade.
Granice: Bara konstgjorda kanaler eller kanaliserade farleder. Inga naturliga floder, sund eller fjordar.
Sumnjivo: malo odgovora (9)
Odgovori: Göta kanal; Telemarkskanalen; Saimaa-kanalen; Trollhätte kanal; Södertälje kanal; Strömsholms kanal; Hjälmare kanal; Dalslands kanal 🚀; Christianshavns Kanal 🚀

### K0103_01 – Nämn en ort i regionen vars namn innehåller ett ord för bro på något språk, t.ex. bro, bru eller sild.
Granice: Namnet ska innehålla ett ord för bro på ett språk i regionen; inte bara broar, vattendrag eller personnamn.
Sumnjivo: malo odgovora (6)
Odgovori: Bro; Bromölla; Broby; Broager; Brovst 🚀; Brumunddal 🚀

### K0103_02 – Nämn en ort i regionen vars namn innehåller ett ord för berg, kulle eller fjäll på något lokalt språk.
Granice: Namnet ska innehålla ett ord för berg, kulle, fjäll, backe eller topp på ett språk i regionen; inte bara bergskedjor eller berg som ingår i ett personnamn.
Sumnjivo: malo odgovora (8)
Odgovori: Bergen; Haugesund 🚀; Himmelbjerget 🚀; Bergsjön; Bergshamra; Fjallabyggð; Fjellhamar; Kalnciems

### K0103_04 – Nämn en ort i regionen vars namn betyder ny, t.ex. genom Ny-, Nye-, Nové-, Jaun- eller Uus-.
Granice: Namnet ska betyda ny på ett språk i regionen; inte bara att ordet ny förekommer i ett personnamn eller i en ortnamnsdel som betyder något annat.
Odgovori: Nyköping; Nyborg; Nynäshamn; Nykøbing; Nybro; Nystad 🚀; Nykvarn; Nykarleby; Nyslott 🚀; Naujoji Vilnia; Naujoji Akmenė; Jaunjelgava; Jaunpils

### K0104_01 – Name ett berg eller en bergstopp i Norden eller Baltikum.
Granice: Ett enskilt namngivet berg eller bergstopp som är känt eller högt. Inte bergskedjor, fjällområden eller glaciärer.
Odgovori: Kebnekaise; Galdhøpiggen; Snøhetta; Glittertind; Store Skagastølstind; Halti; Hvannadalshnúkur; Bárðarbunga; Hekla; Newtontoppen; Slættaratindur; Møllehøj 🚀; Suur Munamägi 🚀; Gaiziņkalns; Aukštojas

### K0104_02 – Name ett historiskt landskap, en landsdel eller en provins i Norden eller Baltikum.
Granice: Ett traditionellt, historiskt namngivet landskap, landsdel eller provins. Inte ett helt land, inte en nuvarande kommun eller stad.
Odgovori: Skåne; Jylland; Lappland; Gotland; Österbotten; Karelen; Kurland; Telemark 🚀; Savolax 🚀; Västerbotten; Livland; Semgallen; Samogitien

### K0104_03 – Name en officiellt skyddad nationalpark i Norden eller Baltikum.
Granice: Endast formellt utsedda nationalparker. Inte naturreservat, andra skyddsområden eller nationalparker utanför regionen.
Odgovori: Jotunheimen; Hardangervidda; Abisko; Sarek; Þingvellir; Vatnajökull; Lahemaa; Gauja; Lemmenjoki; Thy; Vadehavet; Gotska Sandön 🚀; Soomaa 🚀

### K0105_01 – Nämn en vintersportort eller skidort i Norden eller Baltikum.
Granice: Orter med skidbackar eller snösportanläggningar som turister åker till. Inte bara berg eller städer utan vintersportsanknytning.
Odgovori: Åre; Lillehammer; Hemsedal; Sälen; Levi; Trysil; Geilo; Hafjell; Voss; Ruka; Kuusamo; Vuokatti; Ylläs; Saariselkä; Idre Fjäll; Sigulda 🚀; Beitostølen; Riksgränsen; Bláfjöll; Hlíðarfjall; Pyhä; Vemdalen; Otepää 🚀; Gaustablikk

### K0105_03 – Nämn en känd strand eller vik i Norden eller Baltikum.
Granice: En namngiven strand, vik eller sandstrand. Inte hela städer, öar eller hamnar.
Odgovori: Reynisfjara; Diamond Beach 🚀; Grenen 🚀; Sandhammaren; Tylösand; Pärnu rand; Palanga strand; Sola strand; Apelviken; Vecāķi; Løkken Strand; Hietaniemi; Tjørnuvík

### K0106_01 – Name en industristad eller gruvstad i Norden eller Baltikum, det vill säga en stad som främst är känd för tung industri eller gruvdrift.
Granice: Staden ska vara känd för stål, metaller, gruvor, kemi, olja, varv, cement eller aluminium. Storstadsregioner och allmänna städer utan tydlig industriprofil räknas inte.
Odgovori: Kiruna; Narvik; Aalborg; Odense; Sandviken; Borlänge; Falun; Mo i Rana; Skellefteå; Trollhättan; Oulu; Kemi; Narva; Liepāja; Ventspils; Akranes; Oxelösund; Västerås; Kokkola; Raahe; Outokumpu; Porsgrunn; Odda; Boliden; Jonava; Mažeikiai; Kohtla-Järve; Rjukan 🚀; Sillamäe 🚀; Reyðarfjörður

### K0201_02 – Name ett län, fylke eller annan enhet på första nivån i ett land i regionen.
Granice: Enheter på första administrativa nivån i länder i regionen (län, fylke, regioner, maakond, apskritis, landsdelar). Kommuner, städer och stadsdelar räknas inte.
Odgovori: Stockholms län; Skåne län; Västra Götalands län 🚀; Gotlands län 🚀; Norrbottens län; Dalarnas län; Lappi; Uusimaa; Pirkanmaa; Østfold; Nordland; Rogaland; Region Hovedstaden; Region Nordjylland; Vidzeme; Kurzeme; Latgale; Vilniaus apskritis; Kauno apskritis; Klaipėdos apskritis; Harjumaa; Tartumaa; Pärnumaa; Ida-Virumaa

### K0202_01 – Nämn ett bergspass i regionen, som en väg eller led går över.
Granice: Namngivet bergspass eller fjällpass som vägen eller leden går över. Inte berg, toppar, platåer eller dalar.
Sumnjivo: malo odgovora (8)
Odgovori: Sognefjellet; Filefjell 🚀; Haukelifjell; Gaularfjellet 🚀; Kjölur; Holtavörðuheiði; Lapporten; Tjäktjapasset

### K0202_03 – Nämn en huvudort för ett län, fylke, landskap eller region i regionen.
Granice: Administrativt centrum (residensort) för ett län, fylke, maakunta, maakond, apskritis eller region. Inte rikets huvudstad, t.ex. inte Stockholm, Oslo, Helsingfors, Tallinn, Riga eller Vilnius.
Sumnjivo: preklapanje 0.37
Odgovori: Uppsala; Trondheim; Stavanger; Tromsø; Umeå; Visby; Kristiansand; Bodø; Åbo; Tammerfors; Rovaniemi; Kuopio; Vasa; Tartu; Pärnu; Kaunas; Klaipėda; Aalborg; Uleåborg 🚀; Jyväskylä; Mariehamn 🚀; Hamar; Molde; Kuressaare; Šiauliai; Västerås; Örebro; Linköping; Jönköping; Karlstad; Halmstad; Östersund; Gävle; Luleå; Kalmar; Liepāja; Jelgava; Lahti; Viborg

### K0203_01 – Name en huvudstad i ett land utanför Europa som resenärer från Norden och Baltikum kan tänka sig att besöka.
Granice: Huvudstad (nationell huvudstad) i ett land i Asien, Afrika, Nordamerika, Sydamerika eller Oceanien. Inte delstats- eller provinshuvudstäder, inte största städer som inte är huvudstad (t.ex. New York, Sydney, Rio de Janeiro) och inte länder som tillhör Europa.
Odgovori: Washington D.C.; Ottawa; Mexico City; Buenos Aires; Brasília 🚀; Lima; Santiago; Bogotá; Havanna; Tokyo; Peking; Seoul; New Delhi; Bangkok; Hanoi; Manila; Jakarta; Kuala Lumpur; Singapore; Kathmandu; Teheran; Riyadh; Abu Dhabi; Kairo; Nairobi; Addis Abeba; Pretoria; Abuja; Kapstaden; Canberra 🚀; Wellington

### K0301_01 – Name något man kan stöta på längs en lång motorvägsresa i Norden eller Baltikum
Granice: Fysiska objekt, platser eller situationer på eller vid vägen (t.ex. rastplats, bomstation). Inte vägnummer, bilmärken eller städer.
Odgovori: Rastplats; Bensinstation; Vägarbete; Kö; Älgskylt; Bomstation; Rondell; Färja; Hastighetskamera; Tunnel; Trafikljus; Parkering; Fartgupp; Gränskontroll; Renar på vägen 🚀; Vägkrog 🚀

### K0301_02 – Name en namngiven vägtunnel i Norden eller Baltikum
Granice: Tunnel för bilar i ett av regionens länder, även under havet eller berg. Inte järnvägs- eller tunnelbanetunnlar och inte broar.
Odgovori: Lærdalstunneln; Oslofjordtunnelen; Ryfylketunnelen; Hvalfjarðargöng; Tingstadstunneln; Drogdentunneln; Vágatunnilin; Frøyatunnelen 🚀; Eiksundtunnelen 🚀; Vaðlaheiðargöng; Ólafsfjarðargöng; Héðinsfjarðargöng; Eysturoyartunnilin; Norðoyatunnilin; Sandoyartunnilin

### K0302_01 – Nenne eine Ware, die in der Region Nordeuropa und Baltikum mit Güterzügen auf der Schiene transportiert wird.
Granice: Nur Güter, die tatsächlich per Güterzug auf der Schiene in der Region befördert werden (z. B. Erze, Holz, Container), keine einzelnen Züge, Firmen oder Strecken.
Odgovori: Malm; Timmer; Containrar; Papper; Pappersmassa; Cement; Stål; Sand; Spannmål; Träflis; Olja; Oljeskiffer 🚀; Torv 🚀

### K0303_01 – Name ett bilmärke som säljs eller tillverkas i Europa.
Granice: Personbilsmärken, inga modellnamn, lastbilar eller motorcyklar. Märket ska säljas eller ha tillverkats i Europa.
Odgovori: Volvo; Volkswagen; BMW; Mercedes-Benz; Audi; Toyota; Ford; Opel; Renault; Peugeot; Citroën; Škoda; SEAT; Fiat; Kia; Hyundai; Dacia; Tesla; Porsche; Saab; Lada; Mazda; Honda; Nissan; Suzuki; Mitsubishi; Subaru; Jaguar; Land Rover; Mini; Smart; Alfa Romeo; Lancia; Abarth; Ferrari; Lamborghini; Maserati; Bentley; Rolls-Royce; Aston Martin; Lotus; McLaren; Bugatti; Polestar; Cupra; Chevrolet; MG; BYD; DS; SsangYong; Genesis; Rover; Wartburg; Moskvitch; Zastava; Trabant 🚀; Koenigsegg 🚀

### K0303_02 – Nämn ett trafikbrott eller körfel som kan ge böter eller att polisen stoppar föraren.
Granice: Brott och körfel av föraren själv som kan leda till böter, anmälan eller att bilen stoppas. Inga straffbelopp, inga påföljder och inga fel av cyklister eller fotgängare.
Odgovori: Hastighetsöverträdelse; Rattfylleri; Användning av mobiltelefon under körning; Att inte använda säkerhetsbälte; Att köra mot rött ljus; Felparkering; Att köra utan körkort; Att inte stanna vid stopplikt; Brott mot väjningsplikt; Att köra fel väg på enkelriktad gata; Olaglig omkörning; Att köra för nära bilen framför; Att köra med släckta eller trasiga lampor; Körning under narkotikapåverkan; Att låta barn åka utan bilbarnstol; Att inte blinka vid körfältsbyte; Att köra över heldragen linje; Att köra utan giltig besiktning; Att köra utan trafikförsäkring; Att ha bildskärm synlig för föraren 🚀; Överlast eller för många passagerare 🚀