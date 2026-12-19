# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Benelux" (countries: BE, LU, NL). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Nederlands.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30101_01 – Noem een stad in de Benelux die aan een grote rivier ligt.
Granice: Steden in België, Luxemburg of Nederland die direct aan een grote rivier liggen, zoals Rijn, Maas, Schelde of Waal; steden aan rivieren buiten de Benelux, zoals Donau, Wolga of Tigris, tellen niet.
Sumnjivo: preklapanje 0.48
Odgovori: Antwerpen; Rotterdam; Arnhem; Nijmegen; Maastricht; Luik; Gent; Namen; Venlo; Roermond; Dordrecht; Deventer; Zutphen; Kampen; Wageningen; Tiel; Gorinchem; Dinant; Huy 🚀; Doornik; Oudenaarde; Dendermonde; Vianen; Culemborg 🚀; Doesburg

### D30102_01 – Noem een stad in Europa of Azië met meer dan één miljoen inwoners.
Granice: Telt elke stad in Europa of Azië die zelf meer dan één miljoen inwoners heeft; alleen de stad zelf telt, niet het hele metropoolgebied of de provincie.
Sumnjivo: preklapanje 0.33
Odgovori: Londen; Parijs; Moskou; Istanbul; Berlijn; Madrid; Rome; Tokio; Peking; Shanghai; Seoel; Wenen; Hamburg; Barcelona; Sint-Petersburg; Kiev; Delhi; Bangkok; Warschau; Boedapest; Minsk; Charkov; Mumbai; Kolkata; Jakarta; Teheran; Bagdad; Ankara; Karachi; Osaka; Manilla; Hanoi; Ho Chi Minh-stad; Chongqing 🚀; Kazan 🚀

### D30103_01 – Noem een plaats in Benelux waarvan de naam het woord „water“, „meer“, „put“ of „born“ bevat.
Granice: Telt: plaatsnamen waarin een van deze woorden voorkomt als onderdeel van de naam, ook in samengestelde namen. Telt niet: straat-, wijk- of gebouwnamen en plaatsen die het woord alleen in een andere taal of als losse, niet-plaatsnaamdeel bevatten.
Odgovori: Waterloo; Oudewater; Meerssen; Putten; Meerlo; Meerkerk; Wateringen; Born; Bornem 🚀; Watermaal-Bosvoorde 🚀; Waterschei; Meerhout; Meerle

### D30105_01 – Noem een bergdorp of natuurplaats in de Ardennen, de Hoge Venen of het Limburgse heuvelland waar men in de zomer naartoe gaat voor frisse lucht en natuur.
Granice: Plaatsen in de Belgische en Luxemburgse Ardennen, de Hoge Venen of het Limburgse heuvelland (NL) die vooral om natuur en frisse lucht worden bezocht; geen kuuroorden met bronbaden en geen grote steden.
Odgovori: Malmedy; Vianden; Durbuy; Clervaux; Bouillon; Wiltz; Vaals 🚀; Valkenburg; Stavelot; Han-sur-Lesse; Houffalize; Bütgenbach 🚀; Robertville; Esch-sur-Sûre

### D30106_01 – Noem een stedelijk gebied of metropoolregio in de Benelux die uit meerdere gemeenten bestaat en onder één gezamenlijke naam bekendstaat.
Granice: Een stedelijk gebied of metropoolregio met meerdere gemeenten en een algemeen gebruikte naam; geen losse stad, geen provincie en geen land.
Odgovori: Randstad; Brainport Eindhoven; Metropoolregio Amsterdam; Stadsregio Rotterdam; Metropoolregio Utrecht; Vlaamse Ruit 🚀; Brabantstad 🚀; Zuidelijke Randstad; Haaglanden; Arnhem-Nijmegen

### D30201_01 – Noem een product dat via de Zijderoute uit Azië naar Europa kwam.
Granice: Alleen goederen die echt over de Zijderoute uit Azië naar Europa werden gebracht; geen landen, steden of plaatsen.
Sumnjivo: malo odgovora (7)
Odgovori: Zijde; Porselein; Thee; Peper; Papier 🚀; Kaneel; Kruidnagel 🚀

### D30202_01 – Noem een Zwitserse kantonshoofdstad.
Granice: Telt als antwoord de hoofdstad van een van de 26 Zwitserse kantons, ook als de naam in een andere taal of in een andere spelling is. Steden die geen kantonshoofdstad zijn, zoals Lugano of Montreux, tellen niet.
Odgovori: Zürich; Bern; Luzern; Basel; Genève; Lausanne; Fribourg; Sion; Neuchâtel; Chur; Sankt Gallen; Schaffhausen; Bellinzona; Zug; Schwyz 🚀; Solothurn; Aarau; Frauenfeld; Liestal; Appenzell; Stans; Glarus; Altdorf 🚀; Herisau; Sarnen; Delémont

### D30203_01 – Noem een hoofdstad van een Aziatisch land.
Granice: Telt: de hoofdstad van elk zelfstandig land in Azië, ook Midden-Oosten, Kaukasus en Centraal-Azië; geen provinciale of regionale hoofdsteden en geen steden die geen nationale hoofdstad zijn.
Sumnjivo: preklapanje 0.43
Odgovori: Peking; Tokio; New Delhi; Bangkok; Seoel; Jakarta; Hanoi; Manilla; Riyad; Teheran; Bagdad; Ankara; Kabul; Islamabad; Kathmandu; Doha; Singapore; Amman; Damascus; Beiroet; Taipei; Pyongyang; Tasjkent; Bakoe; Jerevan; Tbilisi; Astana; Bisjkek; Doesjanbe; Asjgabat; Ulaanbaatar; Vientiane; Phnom Penh; Dhaka; Koeweit-Stad; Muscat; Sanaa; Bandar Seri Begawan 🚀; Thimphu 🚀; Naypyidaw; Kuala Lumpur; Malé; Dili; Colombo; Abu Dhabi; Bahrein

### D30205_01 – Noem een rivier in Azië, ook als die door Europa en Azië stroomt.
Granice: Telt elke benoemde rivier in Azië, ook als die alleen grensoverschrijdend is; geen zijrivieren, geen meren en geen rivieren die alleen in Europa liggen.
Sumnjivo: preklapanje 0.31
Odgovori: Jangtsekiang; Ganges; Mekong; Indus; Tigris; Eufraat; Brahmaputra 🚀; Irrawaddy; Gele Rivier; Amoer; Lena; Jenisej; Ob 🚀

### D30205_02 – Noem een bergtop in de Alpen.
Granice: Telt elke benoemde afzonderlijke bergtop in de Alpen, in welk land ook; geen bergketens, passen of hele massieven zonder eigen topnaam.
Odgovori: Mont Blanc; Matterhorn; Jungfrau; Eiger; Großglockner; Mönch; Zugspitze; Ortler; Piz Bernina; Weisshorn; Gran Paradiso; Dachstein; Säntis; Pilatus 🚀; Triglav 🚀; Dom; Grand Combin; Großvenediger

### D30206_01 – Noem een land in het Midden-Oosten.
Granice: Een land dat gewoonlijk tot het Midden-Oosten wordt gerekend, ook als het deels in Europa of Afrika ligt; geen regio's of steden.
Odgovori: Iran; Irak; Syrië; Israël; Turkije; Saoedi-Arabië; Jordanië; Libanon; Jemen; Oman 🚀; Verenigde Arabische Emiraten; Koeweit; Bahrein 🚀; Qatar

### D30301_01 – Noem verkeersborden of wegmarkeringen die je op de wegen in België, Nederland en Luxemburg tegenkomt.
Granice: Telt elk verkeersbord of elke wegmarkering op de openbare weg, herkenbaar aan de betekenis of de gewone naam; niet: wegnummers, reclameborden of verkeerslichten.
Odgovori: Stopbord; Zebrapad; Doorgetrokken lijn; Onderbroken lijn; Snelheidsbord; Parkeerplaats; Voorrangsweg; Voorrang verlenen; Eenrichtingsverkeer; Inhaalverbod; Verboden toegang; Parkeerverbod; Gehandicaptenparkeerplaats; Fietspad 🚀; Autosnelweg; Haaientanden 🚀; Stopstreep; Waarschuwingsbord; Werk in uitvoering; Fietssuggestiestrook; Einde van alle verboden

### D30402_01 – Noem gletsjers in Europa.
Granice: Telt elke benoemde gletsjer in een Europees land, ook in IJsland, Noorwegen en de Alpen. Namen van bergen, meren of dalen tellen niet.
Odgovori: Aletschgletsjer; Vatnajökull 🚀; Mer de Glace; Jostedalsbreen; Pasterze; Morteratschgletsjer; Rhônegletsjer; Gornergletsjer; Argentièregletsjer; Briksdalsbreen; Nigardsbreen; Langjökull; Mýrdalsjökull; Breiðamerkurjökull; Marmolada; Svartisen 🚀; Storglaciären

### D30504_01 – Noem een beroemd paleis, kasteel, citadel of fort in Europa of Azië.
Granice: Telt mee: een benoemd paleis, kasteel, citadel of fort in een Europees of Aziatisch land (ook Turkije, Rusland en Iran); niet mee: ruïnes zonder naam, gewone huizen, kerken, kloosters en graven.
Odgovori: Versailles; Buckingham Palace; Tower of London; Kremlin; Verboden Stad; Alhambra; Neuschwanstein; Topkapı; Hofburg; Schönbrunn; Hermitage; Kasteel van Windsor; Edinburgh Castle; Pragerburcht; Heidelberger Schloss; Dogenpaleis; Palace of Westminster; Rode Fort; Potalapaleis; Kronborg 🚀; Bran 🚀; Chambord; Malbork; Sanssouci; Peterhof; Citadel van Namen

### D30603_01 – Noem een materiaal waarmee het dak of de buitengevel van een gebouw in België, Nederland of Luxemburg wordt bedekt.
Granice: Telt: materialen die als zichtbare buitenlaag het dak of de buitenmuur afwerken, zoals dakbedekking of gevelbekleding. Telt niet: isolatie, dakfolie en andere afdichtingslagen, houten gevelbekleding en losse natuurlijke grondstoffen.
Odgovori: Dakpannen; Baksteen; Leien; Betonpannen; Riet 🚀; Stro; Zink; Koper; Golfplaten; Gevelpleister; Dakshingles; Sedumdak 🚀

### D30606_01 – Noem een textielproduct waarmee je een woning sfeer en kleur geeft.
Granice: Textiel voor het aankleden van ruimtes in huis, zoals raam-, bank-, bed- en tafeltextiel of wandkleden. Geen vloerbedekkingen zoals tapijt of vloerkleed en geen wandafwerkingen zoals behang.
Odgovori: Gordijn; Vitrage; Rolgordijn; Plaid; Sierkussen; Kussenhoes; Tafelkleed; Tafelloper; Lambrekijn 🚀; Wandkleed 🚀; Bedsprei; Tafelset; Theedoek; Douchegordijn; Kussen

### D30901_01 – Noem een ontbijtproduct of drankje dat mensen in België, Luxemburg en Nederland vaak 's ochtends eten of drinken.
Granice: Alles wat in alle drie landen vaak bij het ontbijt hoort, ook dranken, beleg en zoet; geen broodsoorten en geen gerechten die alleen in één land gegeten worden.
Sumnjivo: preklapanje 0.30
Odgovori: Koffie; Thee; Melk; Chocolademelk; Sinaasappelsap; Yoghurt; Kwark; Havermout; Muesli; Cornflakes; Hagelslag; Kaas; Ham; Jam; Pindakaas; Stroop 🚀; Speculoospasta 🚀; Gekookt ei; Ontbijtkoek; Croissant; Chocoladebroodje; Fruit; Cappuccino

### D31001_01 – Noem een merk van autoradio's, autoluidsprekers of versterkers voor in de auto.
Granice: Alleen merken die speciaal voor auto-audio worden verkocht; geen hifi-merken voor thuis en geen automerken.
Odgovori: Pioneer; Sony; JBL; Kenwood; Alpine; JVC; Blaupunkt; Focal; Hertz; Infinity; Rockford Fosgate; Clarion; Mac Audio; Crunch; Helix; Becker 🚀; Audison 🚀

### D31002_01 – Noem een automerk dat is opgericht in België, Luxemburg of Nederland.
Granice: Telt alle automerken die in een van deze drie landen zijn opgericht, ook historische en verdwenen merken; het land van productie of het hoofdkantoor van nu is niet van belang.
Odgovori: DAF; Spyker; Donkervoort; FN; Minerva; Excelsior; Imperia; Pipe; Métallurgique; Lightyear; Mosa; Vivinus 🚀; Nagant 🚀

### D31003_01 – Noem een merk van motorolie of brandstof dat je bij een tankstation kunt kopen.
Granice: Telt: merken van benzine, diesel, motorolie of smeermiddelen die bij tankstations verkocht worden. Telt niet: automerken en bandenmerken.
Odgovori: Shell; BP; Esso; TotalEnergies; Texaco; Castrol; Q8; Mobil; Avia; Fina 🚀; Gulf 🚀; Valvoline