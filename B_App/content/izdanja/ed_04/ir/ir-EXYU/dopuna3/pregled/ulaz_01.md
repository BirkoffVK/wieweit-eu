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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30203_01 – Navedi glavni grad neke azijske države.
Granice: Nacionalni glavni grad države koja se nalazi u Aziji; regionalni centri i gradovi koji nisu glavni grad ne računaju se, a Turska, Rusija, Gruzija, Izrael i Jeruzalem se ne računaju.
Odgovori: Tokio; Peking; Seul; Pjongjang; Delhi; Islamabad; Kabul; Teheran; Bagdad; Damask; Bejrut; Amman; Rijad; Kuvajt; Doha; Manama; Abu Dhabi; Maskat; Sana; Baku; Erevan; Taškent; Biškek; Dušanbe; Ašhabad; Astana; Ulan Bator; Hanoj; Vijentjan; Phnom Penh; Bangkok; Kuala Lumpur; Singapur; Džakarta; Manila; Tajpej; Dili; Katmandu; Thimphu; Dakka; Kolombo; Male; Naypyidaw 🚀; Bandar Seri Begawan 🚀

### D30204_01 – Navedi more, zaljev ili tjesnac u Europi ili Aziji.
Granice: Ubrajaju se nazivi mora, zaljeva, uvala i tjesnaca koji leže u Europi ili Aziji ili su njihov dio; ne ubrajaju se oceani, jezera, rijeke, otoci ni države.
Odgovori: Jadransko more; Crno more; Egejsko more; Jonsko more; Tirensko more; Baltičko more; Sjeverno more; Sredozemno more; Azovsko more 🚀; Mramorno more 🚀; Bospor; Dardaneli; Otrantska vrata; Gibraltarski tjesnac; Kvarner; Kotorski zaljev; Tršćanski zaljev; Venecijanski zaljev; Perzijski zaljev; Biskajski zaljev; Finski zaljev; Botnijski zaljev; Bijelo more; Barentsovo more

### D30205_01 – Navedi najdulje rijeke Azije.
Granice: Navode se nazivi rijeka koje većim dijelom teku u Aziji, uključujući i rijeke koje teku i kroz Europu (npr. Ural); ne broje se rijeke koje su u Aziji samo pritoke ili kratki dijelovi drugih rijeka.
Odgovori: Jangce; Ganges; Mekong; Eufrat; Tigris; Indus; Brahmaputra; Žuta rijeka; Lena; Amur; Jenisej; Ob; Irtiš; Irawadi; Ural 🚀; Amu Darja 🚀; Salven; Syr Darja; Kolyma; Tarim

### D30206_01 – Navedi države Bliskog istoka.
Granice: Samostalne države koje se uobičajeno ubrajaju u Bliski istok (zapadna Azija, uključujući Tursku, Iran, Izrael i arapske države, te Egipat); Maghreb i bivše jugoslavenske države se ne računaju.
Odgovori: Turska; Iran; Izrael; Irak; Saudijska Arabija; Egipat; Sirija; Libanon; Jordan; Ujedinjeni Arapski Emirati; Katar; Kuvajt 🚀; Bahrein 🚀; Oman; Jemen; Palestina

### D30301_01 – Navedi prometni znak ili oznaku na cesti, po značenju ili uobičajenom nazivu, koju vozači u cijeloj bivšoj Jugoslaviji vide na kolniku, uz cestu ili na semaforu.
Granice: Dopušten je svaki znak, crta na kolniku ili svjetlosni signal koji se koristi na cestama bivše Jugoslavije; ne računaju se marke vozila, registarske oznake ni pojedinačni propisi bez naziva ili oblika.
Odgovori: STOP; Ograničenje brzine; Pješački prijelaz; Semafor; Isprekidana linija; Puna linija; Kružni tok; Prednost prolaska; Radovi na cesti; Zabranjen ulaz; Jednosmjerna ulica; Oštra krivina; Klizav kolnik; Djeca na cesti; Zabrana trubljenja 🚀; Zaustavna linija 🚀

### D30302_01 – Navedi robu koju su teretni vlakovi prevozili na prugama bivše Jugoslavije.
Granice: Navode se vrste robe (npr. ugljen, žito), a ne pojedinačni proizvodi ili imena tvornica; vrijedi samo teret koji se stvarno prevozio željeznicom na području bivše Jugoslavije.
Odgovori: Ugljen; Željezna ruda; Drvo; Žito; Kukuruz; Cement; Šljunak; Nafta; Čelik; Automobili; Sol; Stoka 🚀; Koks 🚀; Boksit; Vapnenac; Gnojivo

### D30303_01 – Navedi dio ili pribor automobila, unutarnji ili vanjski.
Granice: Svaki sastavni dio ili oprema automobila, iznutra ili izvana; marke, modeli i cijela vozila se ne računaju.
Odgovori: Motor; Volan; Guma; Kočnica; Mjenjač; Akumulator; Far; Retrovizor; Brisač; Branik; Vrata; Prozor; Auspuh; Sigurnosni pojas; Zračni jastuk; Svjećica; Hladnjak; Amortizer; Felna; Vjetrobransko staklo; Kuka za vuču; Krovni nosač; Lanci za snijeg; Autoradio; Kvačilo; Sjedalo; Prtljažnik; Karoserija; Dizalica; Rezervni kotač; Pedala gasa; Maglenke 🚀; Suncobran 🚀; Rezervoar; Osigurač; Navigacija; Tempomat; Remen; Kvaka; Trokut

### D30502_01 – Navedi državu izvan Europe u koju ljudi iz ovog područja rado putuju na odmor.
Granice: Samo države izvan Europe; ne računaju se europske zemlje (uključujući Tursku), europski otoci i gradovi, te regije unutar država.
Sumnjivo: preklapanje 0.38
Odgovori: Egipat; Tunis; Maroko; Tajland; Dominikanska Republika; Kuba; Meksiko; Sjedinjene Američke Države; Ujedinjeni Arapski Emirati; Maldivi; Indija; Šri Lanka; Kenija; Tanzanija; Mauricijus; Sejšeli 🚀; Kostarika 🚀; Izrael; Jordan; Japan; Kina; Indonezija; Vijetnam; Malezija; Kanada; Jamajka; Bahami; Zelenortska Republika; Katar; Oman; Alžir

### D30504_01 – Navedi poznatu palaču, dvorac, citadelu ili tvrđavu u Europi ili Aziji.
Granice: Vrijede palače, dvorci, citadele i tvrđave u Europi i Aziji izvan prostora bivše Jugoslavije; ne vrijede gradovi, crkve, samostani ni muzeji bez zgrade.
Odgovori: Versailles; Buckinghamska palača; Kremlj; Alhambra; Topkapı; Neuschwanstein; Edinburški dvorac; Tower of London; Zimska palača; Schönbrunn; Hofburg; Hradčani; Wawel; Malbork; Bran; Zabranjeni grad; Windsor; Peterhof; Belvedere; Real Alcázar; Potala; Dolmabahçe; Himeji; Crveni fort; Chambord; Sintra; Carcassonne; Rodos; Castel Sant'Angelo 🚀; Kronborg 🚀; Osaka; Gyeongbokgung; Chenonceau; Hohenzollern; Eltz; Amer; Mysore

### D30702_01 – Navedi medicinski instrument ili uređaj koji liječnici ili medicinske sestre koriste pri radu s pacijentima.
Granice: Ubraja se samo predmet ili uređaj koji se koristi u bolnici ili ambulanti; ne ubrajaju se lijekovi, dijagnostički postupci ni nazivi pretraga (npr. EKG, ultrazvuk, rendgen).
Odgovori: Stetoskop; Štrcaljka; Termometar; Tlakomjer; Skalpel; Pinceta; Kirurške makaze; Igla; Inhalator; Kanila; Defibrilator; Pulsni oksimetar; Kateter; Respirator; Monitor; Špatula 🚀; Neurološki čekić 🚀; Otoskop; Oftalmoskop; Infuzijska pumpa; Autoklav

### D30706_01 – Navedi dio ili uređaj računala ili mobitela.
Granice: Računa se fizički dio ili uređaj koji je sastavni dio ili pribor računala ili mobitela (hardver). Ne računaju se programi, aplikacije, datoteke ni marke i modeli.
Odgovori: monitor; tipkovnica; miš; procesor; matična ploča; radna memorija; tvrdi disk; SSD disk; grafička kartica; baterija; punjač; zaslon na dodir; zvučnik; slušalice; kamera; mikrofon; pisač; skener; kućište; napajanje; ventilator 🚀; termalna pasta 🚀; hladnjak procesora; ruter; USB memorija; memorijska kartica; SIM kartica

### D30801_01 – Navedi marke kućanskih aparata koje se prodaju u cijeloj bivšoj Jugoslaviji.
Granice: Samo nazivi marki kućanskih aparata, ne trgovine, ne servisi i ne pojedini modeli.
Odgovori: Gorenje; Bosch; Siemens; Samsung; LG; Philips; Beko; Whirlpool; Indesit; Electrolux; Ariston; Tefal; Braun; Moulinex; Zanussi; Candy; Hisense; Sharp; Hotpoint; Liebherr; AEG; Miele; Kenwood; Rowenta; Delonghi; Haier; Obod 🚀; Iskra 🚀; Vestel; Teka; Zelmer; Krups

### D31002_01 – Navedi nazive modela obiteljskih automobila, karavana (limuzina s velikim prtljažnikom), kombija i minivanova (MPV) koji su bili poznati na području bivše Jugoslavije.
Granice: Navodi se samo naziv modela (ne proizvođač). Ne računaju se gradski automobili, sportski automobili, terenska vozila (SUV) ni kamioni.
Odgovori: Passat; Golf Variant; Octavia; Transit; Sprinter; Ducato; Kombi; Peugeot 504; Felicia; Renault Espace 🚀; Renault Kangoo; Opel Zafira; Ford Galaxy; Fiat Doblò; Berlingo; Logan MCV; Peugeot 406; Opel Vectra 🚀

### D31004_01 – Navedi naziv autokluba, servisa pomoći na cesti ili tvrtke za najam automobila koja radi u regiji.
Granice: Upisuje se naziv kluba, servisa ili tvrtke, a ne marka automobila. Vrijede organizacije i tvrtke koje rade u barem nekoliko zemalja regije ili su u njima poznate.
Sumnjivo: malo odgovora (9)
Odgovori: HAK; AMSS; AMZS; Hertz; Avis; Europcar; Sixt; Budget 🚀; Europ Assistance 🚀

### D31006_01 – Navedi marku slušalica ili zvučnika koja se prodaje u bivšoj Jugoslaviji.
Granice: Samo nazivi marki (proizvođača) slušalica i zvučnika; ne nazivi pojedinih modela, trgovina ili vrsta proizvoda.
Sumnjivo: preklapanje 0.40
Odgovori: JBL; Sony; Philips; Samsung; Panasonic; LG; Bose; Beats; Marshall; Logitech; Yamaha; Pioneer; Xiaomi; Huawei; Apple; Sharp; Toshiba; Sennheiser 🚀; Harman Kardon; AKG; Jabra; Creative; Technics; Kenwood; Grundig; Telefunken; Hitachi; Akai; Bang & Olufsen 🚀; Audio-Technica; Skullcandy; Klipsch; Edifier; Genius; Trust; Blaupunkt; Teufel

### D31202_01 – Navedi donje rublje i odjeću za spavanje koju nose ljudi u zemljama bivše Jugoslavije.
Granice: Ubrajaju se komadi odjeće koji se nose ispod vanjske odjeće ili za spavanje; ne ubrajaju se majice, gornji dijelovi odjeće ni sportska odjeća.
Odgovori: Pidžama; Gaće; Gaćice; Bokserice; Grudnjak; Spavaćica; Termo gaće; Tange; Steznik; Korzet; Podsuknja 🚀; Noćna kapa 🚀

### D31405_01 – Navedi operne pjevače i pjevačice s prostora bivše Jugoslavije.
Granice: Pjevač mora biti poznat po operi i rođen je ili je djelovao u BA, HR, ME, MK, RS, SI ili XK, iz bilo kojeg razdoblja; ne računaju se pjevači koji su se bavili samo popularnom glazbom.
Sumnjivo: malo odgovora (5)
Odgovori: Zinka Milanov 🚀; Milka Trnina 🚀; Radmila Bakočević; Ruža Pospiš-Baldani; Biserka Cvejić

### D31604_01 – Navedi internetsku ili tehnološku tvrtku osnovanu nakon 1975. koju poznaju ljudi u cijeloj regiji bivše Jugoslavije.
Granice: Računa se ime tvrtke ili poznate internetske usluge, aplikacije ili igre te tvrtke; osnovana mora biti nakon 1975.; proizvođači računala i prijenosnih računala ne računaju se.
Odgovori: Google; Facebook; Amazon; YouTube; Instagram; WhatsApp; Netflix; Twitter; TikTok; Spotify; Viber; Telegram 🚀; Booking.com; eBay; Yahoo; LinkedIn; Skype; Snapchat; Uber; Airbnb; Nvidia; Adobe; Oracle; Zoom; Dropbox; Infobip; Nordeus; Outfit7 🚀; Photomath

### D31704_01 – Navedi aktivnost kojom se ljudi uobičajeno bave na slobodan dan za vrijeme državnog praznika u zemljama bivše Jugoslavije.
Granice: Vrijede samo aktivnosti za slobodno vrijeme; ne vrijede nazivi praznika, mjesta ni poslovne obaveze.
Odgovori: roštiljanje; izlet u prirodu; odlazak na more; posjet rodbini; šetnja gradom; izlazak u kafić; planinarenje; ribolov; gledanje nogometa; vožnja biciklom; posjet muzeju; kupanje na jezeru; pranje auta 🚀; spavanje do podne 🚀

### D31706_01 – Navedi odjevni predmet ili dodatak koji se u jesen nosi kad je hladno ili kišovito.
Granice: Mogu se navesti samo predmeti koje čovjek nosi na sebi (odjeća, obuća, kape, rukavice, šalovi); kišobrani, torbe i ljetna odjeća ne vrijede.
Sumnjivo: preklapanje 0.33
Odgovori: jakna; kaput; kabanica; vjetrovka; bunda; šal; kapa; rukavice; čarape; čizme; gumenjaci; pulover; prsluk; kardigan; dolčevita 🚀; pelerina 🚀; gabardin; šešir