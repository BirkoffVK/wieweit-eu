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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0702_02 – Numește un instrument sau aparat medical folosit de medici sau asistente.
Granice: Un obiect concret din îngrijirea medicală; fără medicamente, fără analize sau examinări, fără secțiile spitalului.
Odgovori: stetoscop; termometru; tensiometru; seringă; bisturiu; ac; defibrilator; ventilator; branulă; cateter; glucometru; foarfece chirurgicale; pensă chirurgicală; incubator; targă; mască de oxigen; pulsoximetru; monitor de funcții vitale; perfuzor; nebulizator; sondă; masă de operație; oftalmoscop; otoscop; dermatoscop; speculum 🚀; ciocan reflex 🚀

### K0703_01 – Numește o meserie veche care a dispărut sau este aproape dispărută în Balcani.
Granice: Meserii care erau comune cândva și astăzi sunt rare sau au dispărut; nu meserii moderne și nu meserii legate de țesut sau îmbrăcăminte.
Sumnjivo: malo odgovora (9)
Odgovori: Vizitiu; Telegrafist; Lampagiu 🚀; Liftier; Argat; Telefonist 🚀; Lumânărar; Cărăuș; Pisar

### K0703_02 – Numește o meserie care produce, repară sau prelucrează țesături, haine sau covoare.
Granice: Meserii legate de cusut, țesut, tricotat, broderie sau covoare; nu magazine de haine și nu meserii care lucrează cu lemnul sau metalul.
Odgovori: Croitor; Țesător; Cojocar 🚀; Covorar 🚀; Tricoteză; Broder; Blănar; Modistă; Dantelar; Spinător

### K0705_01 – Numește un departament sau o funcție dintr-o firmă.
Granice: Departamente (ex. resurse umane) și titluri de post dintr-o companie; nu profesii a căror sarcină principală sunt banii, cifrele sau facturile.
Odgovori: Resurse umane; Marketing; Vânzări; Director general; Manager; IT; Logistică; Achiziții; Juridic; Relații publice; Secretară; Recepționer; Asistent manager; Relații cu clienții; Cercetare și dezvoltare; Producție; Protecția muncii 🚀; Responsabil cu conformitatea 🚀

### K0705_02 – Numește un document folosit de firme sau de persoane în afaceri și în administrație.
Granice: Documente scrise (ex. factură, contract); nu obiecte, sisteme sau nume de instituții.
Odgovori: Factură; Contract; Chitanță; CV; Ofertă; Comandă; Extras de cont; Declarație pe propria răspundere; Ordin de plată; Scrisoare de intenție; Aviz de expediție; Proces-verbal 🚀; Procură 🚀

### K0706_02 – Numește un tip de fișier folosit pe calculator.
Granice: Extensii sau formate de fișiere obișnuite pe calculator (documente, imagini, muzică, filme, arhive, programe); nu nume de programe, nu sisteme de operare, nu foldere.
Odgovori: PDF; DOCX; TXT; XLSX; PPTX; JPG; PNG; GIF; MP3; MP4; AVI; MKV; WAV; ZIP; RAR; 7Z; EXE; CSV; HTML; SVG; ISO 🚀; DJVU 🚀

### K0801_01 – Numește mâncăruri coapte sau fripte la cuptor, cunoscute în mai multe țări din Europa de Sud-Est.
Granice: Doar preparate gata făcute (de ex. musaca), nu ingrediente și nu băuturi.
Sumnjivo: malo odgovora (9)
Odgovori: Musaca; Burek; Banița; Pastitsio; Gemista; Kleftiko 🚀; Gjuvec 🚀; Pizza; Lasagna

### K0801_02 – Numește mărci de electrocasnice vândute în mai multe țări din Europa de Sud-Est.
Granice: Doar numele mărcilor de aparate (frigidere, mașini de spălat, cuptoare, aparate de bucătărie etc.), nu magazine și nu modele.
Odgovori: Bosch; Samsung; LG; Philips; Beko; Electrolux; Whirlpool; Tefal; Braun; Gorenje; Ariston; Arçelik; Zanussi; Miele; Candy; Indesit; Hisense; Vestel 🚀; Smeg 🚀

### K0802_01 – Numește un aliment care se fierbe în apă clocotită.
Granice: Alimente (nu rețete întregi) care se fierb sau se gătesc în apă, de exemplu legume, cereale sau paste; nu se iau în calcul prăjiturile și preparatele cu mai multe componente.
Odgovori: Cartofi; Orez; Fasole; Mămăligă; Paste; Ouă; Linte; Năut; Porumb 🚀; Varză; Grâu; Burtă 🚀

### K0802_02 – Numește un aliment pe care îl prăjești în tigaie.
Granice: Doar alimente (nu rețete întregi, nu mâncăruri gata făcute), care se prăjesc într-o tigaie cu ulei sau unt; nu se iau în calcul alimentele care se coc la grătar sau la cuptor.
Odgovori: Ou; Cartof; Ceapă; Pui; Pește; Vinetă; Ciuperci; Cașcaval; Slănină; Dovlecel 🚀; Pâine; Ficat 🚀

### K0803_01 – Numește o legumă pe care oamenii o cultivă în grădina de acasă.
Granice: Doar legume (inclusiv roșii, ardei, vinete, cartofi); nu ierburi aromatice, nu fructe, nu pomi fructiferi.
Odgovori: Roșie; Castravete; Ardei gras; Vânătă; Ceapă; Usturoi; Morcov; Cartof; Varză; Salată; Spanac; Fasole; Mazăre; Dovlecel; Dovleac; Sfeclă roșie; Ridiche; Conopidă; Broccoli; Praz; Țelină; Porumb dulce; Sparanghel; Păstârnac; Varză de Bruxelles; Anghinare; Gulie 🚀; Bame 🚀

### K0803_02 – Numește o plantă de interior sau de balcon, cultivată în ghiveci.
Granice: Doar plante de ghiveci, de pervaz sau de balcon; nu plante de grădină care cresc în pământ, nu flori tăiate, nu ierburi aromatice.
Odgovori: Cactus; Aloe vera; Ficus; Orhidee; Violetă africană; Muşcată; Petunie; Begonie; Crizantemă; Palmier pitic; Sansevieria 🚀; Yucca; Spathiphyllum; Iederă; Clorofit; Monstera; Dracena; Fuchsia; Ferigă; Hortensie; Zamioculcas 🚀; Anthurium; Bambus de interior; Calathea

### K0804_01 – Numește un obiect de mobilier sau o piesă fixă din bucătărie sau sufragerie
Granice: Mobilier și piese fixe din bucătării sau sufragerii; fără aparate electrocasnice și fără textile.
Odgovori: Masă; Scaun; Dulap; Bufet; Chiuvetă; Blat; Sertar; Taburet; Vitrină; Raft; Insulă; Hotă 🚀; Colțar 🚀

### K0804_02 – Numește un obiect decorativ care se agață pe perete sau se pune în casă ca decor
Granice: Doar obiecte decorative din locuințe, pe perete sau pe mobilier; fără mobilă, textile, plante și aparate.
Sumnjivo: preklapanje 0.33
Odgovori: Icoană; Tablou; Oglindă; Vază; Ceas de perete; Fotografie înrămată; Cruce; Statuetă; Farfurie decorativă; Gravură; Ou pictat 🚀; Icoană pe sticlă 🚀

### K0805_01 – Numește o treabă casnică recurentă, pe care oamenii din Balcani o fac acasă în mod regulat.
Granice: Doar treburi casnice care se repetă în locuință (de ex. spălat, călcat, gătit vase, aruncat gunoiul). Nu sunt produse sau unelte de curățat, reparații ocazionale și nici activități în afara casei.
Odgovori: spălatul vaselor; spălatul rufelor; scoaterea gunoiului; făcutul patului; călcatul; aspiratul; spălatul podelei; ștergerea prafului; udatul plantelor; schimbatul lenjeriei de pat 🚀; spălatul geamurilor; uscatul vaselor; împăturitul rufelor; hrănitul animalelor de companie 🚀

### K0806_01 – Numește un ingredient de bază pentru o prăjitură făcută acasă.
Granice: Doar ingrediente care intră în aluat sau cremă; nu unelte, aparate sau rețete întregi. Nu condimente de Crăciun și nu condimente uscate.
Odgovori: făină; zahăr; ouă; unt; lapte; ciocolată; ulei; drojdie; smântână; iaurt; miere; cacao; nucă; lămâie; sare; praf de copt; stafide; mac; margarină; amidon; brânză de vaci 🚀; bicarbonat de sodiu; oțet 🚀

### K0901_01 – Numește un ingredient de pizza (topping) care este popular în această regiune.
Granice: Doar ingrediente puse pe pizză (topping-uri). Nu sortimente de pizza, nu sosuri și nu aluaturi.
Odgovori: Mozzarella; Șuncă; Ciuperci; Măsline; Roșii; Ardei; Ceapă; Porumb; Salam; Ton; Brânză feta; Anșoa; Ardei iute; Vinete 🚀; Ananas 🚀

### K0901_02 – Numește un fel de mâncare preparat în principal din pâine, popular în această regiune.
Granice: Pâinea trebuie să fie ingredientul principal al felului de mâncare. Nu tipuri de pâine, nu produse de panificație simple și nu carne sau pește servite doar cu pâine.
Sumnjivo: malo odgovora (9)
Odgovori: Sandviș; Hot dog; Gyros în pită; Șaorma; Pâine cu usturoi; Bruschetta 🚀; Budincă de pâine; Pâine prăjită în ou 🚀; Kebab în lipie

### K0902_01 – Numește un fel de mâncare din ouă, cunoscut în mai multe țări din această regiune.
Granice: Doar preparate în care oul este ingredientul principal (de ex. omletă, ouă ochiuri). Nu prăjituri, supe, sosuri sau aluaturi în care oul e doar un ingredient.
Sumnjivo: malo odgovora (8)
Odgovori: Omletă; Ouă ochiuri; Ouă umplute; Ouă cu slănină; Menemen; Vezë me domate; Strapațadă 🚀; Ouă po panagiurski 🚀

### K0904_01 – Numește un fruct tropical sau exotic care se găsește în magazinele din regiune.
Granice: Fructe din climă caldă (tropicală sau subtropicală), chiar dacă sunt importate; nu fructe tipice zonei temperate, precum mere, pere, prune, struguri, căpșuni sau pepene.
Odgovori: Banană; Ananas; Mango; Avocado 🚀; Kiwi; Papaya; Curmală; Cocos; Portocală; Lămâie; Grapefruit; Mandarină; Litchi; Fructul pasiunii; Pitaya; Carambola 🚀; Guava; Feijoa; Kumquat; Physalis; Rambutan