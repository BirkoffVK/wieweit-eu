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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0606_02 – Name ett sätt att bekläda eller dekorera en innervägg i en bostad.
Granice: Ytskikt, beklädnad eller väggdekoration på insidan av väggar. Inte färg, inte golv och inte möbler.
Odgovori: Tapet; Kakel; Puts; Kalkputs 🚀; Lerputs 🚀; Stuckatur; Panel; Glasfiberväv; Väggmålning; Tavla; Mosaik; Spegel

### K0701_01 – Name hantverkare som kommer hem till en person för att reparera eller installera något i bostaden.
Granice: Yrken som arbetar på plats i bostaden med reparation eller installation; inte butiksyrken och inte bud eller leverans av varor.
Odgovori: Rörmokare; Elektriker; Snickare; Målare; Låssmed; Murare; Takläggare; Golvläggare; Kakelsättare; Glasmästare 🚀; Sotare 🚀; Vitvarureparatör; Tapetserare; Fönstermontör; Hissmontör

### K0702_01 – Nämn en vanlig sjukdom eller åkomma.
Granice: Vanliga sjukdomar och besvär som många människor får i Norden och Baltikum; inga ovanliga syndrom, inga sjukhusavdelningar och inga undersökningar.
Odgovori: Förkylning; Influensa; Magsjuka; Diabetes; Högt blodtryck; Astma; Hjärtinfarkt; Stroke; Depression; Huvudvärk; Ryggvärk; Cancer; Migrän; Allergi; Hösnuva; Eksem; Lunginflammation; Urinvägsinfektion; Blindtarmsinflammation; Gikt; Vattkoppor; Ångest; Sömnlöshet; Karies; Akne; Bihåleinflammation; Bronkit; Ischias; Mässling; Kikhosta; Sjösjuka 🚀; Skörbjugg 🚀

### K0703_01 – Name ett yrke som var vanligt förr men i dag nästan har försvunnit.
Granice: Yrket ska ha varit vanligt förr och i dag vara sällsynt eller borta; nutida yrken och hantverk som fortfarande är vanliga räknas inte.
Sumnjivo: malo odgovora (8)
Odgovori: Telefonist; Lyktgubbe; Bödel; Dräng; Droskkusk; Kolportör; Vattenbärare 🚀; Lumpsamlare 🚀

### K0703_02 – Name ett hantverksyrke som tillverkar eller lagar tyg, kläder eller mattor.
Granice: Yrket ska göra eller reparera något av tyg, kläder, mattor eller filt; skor, läder och metall räknas inte.
Odgovori: Skräddare; Sömmerska; Vävare; Stickerska; Tapetserare; Hattmakare; Färgare; Mattvävare; Knypplerska 🚀; Filtmakare 🚀

### K0705_01 – Nämn ett sätt att betala eller sköta sina pengar som används i flera av länderna i regionen.
Granice: Betalsätt och betaltjänster (appar, kort, överföringar). Inte enskilda banker och inte valutor.
Odgovori: Swish; MobilePay; Vipps; Klarna; Kontanter; Bankkort; Kreditkort; Mastercard; Visa; Apple Pay; Google Pay; Faktura; Banköverföring; Revolut; Wise; PayPal; Autogiro; AvtaleGiro; Dankort 🚀; Siirto; Pangalink 🚀; Paysera

### K0705_02 – Nämn en avdelning eller befattning i ett företag.
Granice: Avdelningar och jobbtitlar i ett företag. Inte ekonomi-, redovisnings- eller löneroller (de finns redan).
Odgovori: Personalavdelning; Försäljning; Säljare; Marknadsföring; Kundtjänst; IT-avdelning; VD; Inköp; Logistik; Produktion; Forskning och utveckling; Juridik; Kommunikation; Lager; Projektledare; Receptionist; Ingenjör; Kvalitetssäkring; Vaktmästare 🚀; Platschef 🚀

### K0706_01 – Nämn ett kreativt yrke inom design, konst, musik eller fotografi.
Granice: Yrken där man skapar bilder, ljud, formgivning eller musik; inte skådespelare, författare eller rent tekniska IT-yrken.
Odgovori: Fotograf; Målare; Konstnär; Musiker; Sångare; Kompositör; Dirigent; Grafisk designer; Modedesigner; Industridesigner; Inredningsarkitekt; Illustratör; Tecknare; Animatör; Filmfotograf; Ljudtekniker; DJ; Skulptör; Keramiker; Textilkonstnär; Glasblåsare 🚀; Tatuerare 🚀

### K0706_02 – Nämn en filtyp som används på datorer eller mobiler.
Granice: Filformat eller filändelse, t.ex. bild, ljud, video, dokument eller program; inte mappar, webbadresser eller programnamn utan filformat.
Odgovori: PDF; JPG; PNG; GIF; MP3; MP4; WAV; FLAC; OGG; AAC; M4A; MOV; AVI; MKV; DOCX; DOC; XLSX; PPTX; TXT; RTF; ODT; CSV; HTML; XML; JSON; ZIP; RAR; 7Z; ISO; EXE; APK 🚀; ICS; GPX 🚀; EPUB

### K0801_01 – Name en rätt som bakas eller steks i ugn i Norden eller Baltikum.
Granice: Endast färdiga rätter som tillagas i ugn; inga enskilda ingredienser, inga redskap och inga rätter som huvudsakligen kokas eller stekas i panna.
Odgovori: Lasagne; Pizza; Janssons frestelse; Potatisgratäng; Fiskgratäng; Ugnsstekt kyckling; Flæskesteg; Karjalanpiirakka; Lanttulaatikko 🚀; Kohupiimakook 🚀; Pīrāgi; Ugnsbakad lax; Äppelpaj; Lammstek

### K0801_02 – Name en mat eller dryck som man kan värma eller tillaga i mikrovågsugn i Norden eller Baltikum.
Granice: Endast livsmedel och drycker; inga föremål, redskap eller apparater.
Odgovori: Popcorn; Soppa; Mjölk; Kaffe; Gröt; Ris; Potatis; Pasta; Kakao; Vatten; Kycklingbröst; Broccoli; Smör 🚀; Mugg-kaka 🚀

### K0802_01 – Name en mat som kokas eller sjuds i vatten.
Granice: Livsmedel som kokas eller sjuds i vatten; inte färdiga rätter med flera ingredienser, inte stekta, grillade eller bakade.
Odgovori: Potatis; Ägg; Ris; Spaghetti; Makaroner; Morot; Blomkål; Broccoli; Ärtor; Havregryn; Lax; Torsk; Bönor; Kräftor 🚀; Rödbetor 🚀; Kålrot; Vitkål

### K0802_02 – Name en mat som steks i stekpanna.
Granice: Livsmedel (inte färdiga rätter) som steks i stekpanna; inte soppor, gratänger, bakverk eller bakade rätter.
Odgovori: Ägg; Pannkaka; Köttbullar; Korv; Potatis; Fläsk; Lever; Kotlett; Pannbiff; Kyckling; Lök; Lax; Champinjoner; Räkor; Strömming 🚀; Sik 🚀; Abborre

### K0803_01 – Nämn en grönsak som man ofta odlar i en trädgård i Norden eller Baltikum.
Granice: Endast grönsaker i kulinarisk mening som odlas i en vanlig köksträdgård. Inte örter, bär, frukt eller nötter.
Odgovori: morot; potatis; lök; gurka; tomat; sallad; vitkål; rödkål; rödbeta; purjolök; brokoli; blomkål; spenat; ärta; böna; zucchini; kålrabbi 🚀; mangold 🚀; rädisa; palsternacka; kronärtskocka; majs; pumpa; selleri

### K0803_02 – Nämn en krukväxt eller balkongväxt som man har i Norden eller Baltikum.
Granice: Växter som odlas i krukor, lådor eller balkongkärl, inomhus eller utomhus. Inte trädgårdsväxter i rabatt, inte träd och inte örter.
Sumnjivo: preklapanje 0.30
Odgovori: orkidé; pelargon; julstjärna; kaktus; aloe vera; svärmorstunga; fikus; gummiträd; petunia; begonia; fuchsia; hortensia; palm; drakträd; amaryllis; monstera; tulpan; penséer; luftplanta 🚀; citronträd 🚀

### K0804_01 – Nämn ett möbel eller en fast del i ett kök eller matrum i ett hem i Norden eller Baltikum.
Granice: Möbler och fasta inredningsdelar i kök och matrum, till exempel bord, stolar, skåp, bänkar och bänkskivor. Inga hushållsapparater som spis eller kylskåp och inga textilier.
Odgovori: Matbord; Matstol; Diskbänk; Bänkskiva; Överskåp; Underskåp; Köksö; Barstol; Skänk 🚀; Hörnbänk 🚀; Skafferi; Kökslåda; Vitrinskåp; Kökskran

### K0804_02 – Nämn ett textilt inredningsföremål som mjukar upp eller dekorerar ett hem i Norden eller Baltikum.
Granice: Textilier för inredning av bostaden, till exempel gardiner, kuddar, mattor, plädar, dukar och löpare. Inga kläder, handdukar eller sängkläder.
Odgovori: Gardin; Kudde; Matta; Pläd; Duk; Bordslöpare 🚀; Kuddfodral; Sittdyna; Väggbonad; Ryamatta 🚀

### K0805_01 – Nämn en vanlig syssla i hemmet som man gör regelbundet, dagligen, veckovis eller säsongsvis.
Granice: Endast återkommande sysslor i hemmet. Inte engångsarbeten, renoveringar, jobb utanför hemmet eller namn på rengöringsmedel och verktyg.
Odgovori: Diska; Dammsuga; Damma av; Sopa; Moppa golvet; Torka golvet; Tvätta; Hänga tvätt; Vika tvätten; Stryka; Städa badrummet; Städa köket; Bädda sängen; Byta lakan; Laga mat; Plocka undan; Slänga soporna; Källsortera; Torka av bordet; Rengöra ugnen; Rensa kylen; Putsa fönster; Klippa gräsmattan; Kratta löv; Skotta snö; Vattna krukväxterna; Lufta sängen 🚀; Bära in ved 🚀

### K0901_02 – Nämn en maträtt där bröd är huvudingrediensen och som tillagas eller bereds.
Granice: Varmrätter, soppor, grytor eller desserter där bröd är den största ingrediensen; inga brödsorter, bakverk eller enkla smörgåsar.
Sumnjivo: malo odgovora (6)
Odgovori: Brödgröt; Brödpudding; Fransk toast; Fattiga riddare 🚀; Brödsoppa; Brødsuppe 🚀

### K0902_01 – Name ett köttstycke eller en styckningsdel av nöt, fläsk eller fågel som man kan köpa i butik i Norden eller Baltikum.
Granice: Endast namngivna stycken eller delar av nöt-, fläsk- eller fågelkött (t.ex. filé, karré). Inte korv, charkuteri, färdiga rätter, ben eller inälvor.
Odgovori: Entrecôte; Oxfilé; Fläskfilé; Fläskkotlett; Karré; Revben; Fläskbog 🚀; Fläskbuk; Ryggbiff; Rumpstek; Oxbringa; Oxsvans 🚀; Kycklingbröst; Kycklinglår; Kycklingklubba; Kycklingvinge; Kalkonbröst; Ankbröst; Gåsbröst