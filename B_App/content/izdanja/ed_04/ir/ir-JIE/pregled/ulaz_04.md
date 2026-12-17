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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0905_01 – Numește un cocteil sau o băutură mixtă cu alcool, pe care o poți comanda la un bar din regiune.
Granice: Doar băuturi cu alcool, amestecate în pahar de barman; nu contează berea, vinul, cafeaua sau băuturile alcoolice servite pure.
Odgovori: Mojito; Aperol Spritz; Gin Tonic; Margarita; Martini; Cuba Libre; Negroni; Caipirinha; Daiquiri; Bloody Mary; Moscow Mule; Pina Colada; Whiskey Sour; Old Fashioned; Mimosa; Bellini; Sex on the Beach 🚀; Long Island Iced Tea 🚀; Kir Royal; Tom Collins

### K1001_01 – Numește un obiect fizic pe care oamenii îl păstrează des în torpedoul mașinii din Europa de Sud-Est; nu se numără documentele și detaliile lor juridice.
Granice: Doar obiecte fizice, care sunt păstrate în mod obișnuit în torpedou; nu documente, nu alimente.
Odgovori: Șervețele; Ochelari de soare; Hartă rutieră; Trusă de prim ajutor; Triunghi de avarie; Vestă reflectorizantă; Lanternă; Pix; Cablu de încărcare; Monede; Gumă de mestecat; Baterie externă; Manometru pentru cauciucuri 🚀; Racletă de gheață 🚀

### K1001_02 – Numește un accesoriu pentru interiorul mașinii, care se cumpără din magazine din Europa de Sud-Est și se montează sau se adaugă în mașină; nu piese de schimb ale motorului.
Granice: Accesorii de interior, montate sau adăugate în mașină; nu piese de motor, nu piese de schimb.
Odgovori: Covorașe auto; Huse de scaun; Odorizant auto; Suport pentru telefon; Încărcător USB auto; Parasolar; Cameră auto; Husă de volan; Scaun auto pentru copii; Navigație GPS portabilă; Organizator pentru portbagaj; Covoraș pentru portbagaj; Perdeluțe laterale; Suport lombar; Scrumieră; Bandă LED de ambianță 🚀; Pernă de gât 🚀

### K1002_01 – Numește un model de mașină mică de oraș.
Granice: Modele compacte pentru oraș (segmentele A și B), un singur răspuns per model; nu mărci, nu modele mari, SUV-uri sau monovolume.
Odgovori: Dacia Sandero; Renault Clio; Fiat 500; Fiat Panda; VW Polo; Opel Corsa; Ford Fiesta; Renault Twingo; Skoda Fabia; Seat Ibiza; Suzuki Swift; Hyundai i10; Kia Picanto; Toyota Aygo 🚀; Peugeot 206; Ford Ka; Daewoo Matiz; Dacia Spring; Smart Fortwo; Zastava 101 🚀

### K1002_02 – Numește o marcă de automobile vândută în Europa de Sud-Est.
Granice: Producători de automobile, actuali sau dispăruți, vânduți în regiune; nu modele individuale și nu piese.
Odgovori: Dacia; Renault; Skoda; Volkswagen; Opel; Ford; Fiat; Toyota; Hyundai; Kia; Suzuki; Peugeot; Citroën; Seat; Mercedes-Benz; BMW; Audi; Volvo; Lada; Zastava 🚀; Daewoo 🚀

### K1003_01 – Numește o marcă de carburant sau ulei de motor vândută la benzinării
Granice: Mărci de benzină, motorină sau ulei de motor, vândute în benzinării sau magazine auto din regiune; nu mărci de mașini
Odgovori: Petrom; OMV; Lukoil; Rompetrol; Shell; BP; Mobil; Castrol; TotalEnergies; Eko 🚀; Avia; Motul 🚀; Liqui Moly; Fuchs; Valvoline

### K1003_02 – Numește o piesă a motorului pe care șoferii din regiune o cunosc după nume
Granice: Piese din interiorul motorului sau montate direct pe el; nu piese de caroserie, nu accesorii și nu piese de la transmisie sau frânare
Odgovori: Piston; Bujie; Curea de distribuție; Turbo; Injector; Alternator; Demaror; Chiulasă; Bielă; Supapă; Filtru de ulei; Pompă de apă; Carburator; Bloc motor; Arbore cotit; Termostat; Carter 🚀; Volant 🚀; Sonda lambda; Clapetă de accelerație; Ax cu came; Lanț de distribuție; Garnitură de chiulasă; Colector de admisie; Pompă de injecție

### K1004_01 – Name ceva ce găsești de obicei în portbagajul unei mașini.
Granice: Obiecte pe care oamenii le țin de obicei în portbagaj; nu piese auto, nu unelte și nu echipament pentru pană.
Odgovori: Pungi de cumpărături; Umbrelă; Pătură; Sticle cu apă; Cărucior pentru copii; Jucării; Geantă de sport; Rucsac; Prosop; Haine de schimb; Lopată pentru zăpadă; Sac de dormit; Cort; Scaun pliant; Saltea gonflabilă; Șervețele umede; Pungă de gunoi; Cutie frigorifică portabilă 🚀; Bax cu bere 🚀

### K1004_02 – Name o unealtă pe care o găsești de obicei într-un garaj sau atelier acasă.
Granice: Unelte de mână sau electrice pentru reparații și bricolaj; nu piese auto și nu consumabile.
Odgovori: Ciocan; Șurubelniță; Cleşte; Fierăstrău; Bormașină; Polizor; Cheie fixă; Cheie reglabilă; Menghină; Pilă; Nivelă; Ruletă; Daltă; Șmirghel; Letcon; Rindea; Șubler; Mașină de șlefuit; Compresor; Ferăstrău circular; Cleşte de tăiat; Ciocan de lipit 🚀; Foarfecă de tablă 🚀

### K1005_01 – Numește un aparat electric pe care îl conectezi la priza din casă
Granice: Aparate și dispozitive care funcționează cu curent de la priza din locuință; nu prizele, cablurile, prelungitoarele sau aparatele care merg doar pe baterii.
Sumnjivo: preklapanje 0.33
Odgovori: frigider; mașină de spălat; televizor; aspirator; cuptor cu microunde; lampă; computer; laptop; fier de călcat; fierbător electric; cafetieră; uscător de păr; mixer; prăjitor de pâine; mașină de spălat vase; aer condiționat; ventilator; boiler; aragaz; robot de bucătărie; radiator electric; router; pompă de acvariu 🚀; pătură electrică 🚀

### K1005_02 – Numește un dispozitiv care se încarcă sau funcționează prin USB în gospodărie
Granice: Dispozitive care se încarcă sau funcționează prin cablu USB ori port USB; nu cablul, adaptorul sau încărcătorul în sine.
Odgovori: telefon mobil; tabletă; căști wireless; boxă portabilă; power bank; mouse; ceas inteligent; lanternă LED; cititor de cărți electronice; cameră foto digitală; tastatură; aparat de ras; periuță de dinți electrică 🚀; ventilator portabil 🚀

### K1006_02 – Numește un aparat electronic obișnuit dintr-o sufragerie tipică din Sud-Estul Europei.
Granice: Aparat electronic care se află de obicei într-o sufragerie. Nu contează bucătăria, dormitorul, mobila sau accesoriile (cabluri, baterii).
Odgovori: Televizor; Boxe; Sistem audio; Consolă de jocuri; Telecomandă; Laptop; Tabletă; Radio; Soundbar; Player DVD; Player Blu-ray; Set-top box; Router Wi-Fi; Proiector; Amplificator audio; Subwoofer; Pian electric 🚀; Ochelari de realitate virtuală 🚀

### K1101_01 – Numește o boală obișnuită, cunoscută de aproape toți oamenii din regiune
Granice: Boli frecvente, cunoscute de toată lumea; nu boli rare, nu simptome (durere, febră, tuse) și nu medicamente
Odgovori: gripă; răceală; angină; pneumonie; bronșită; sinuzită; otită; diabet; hipertensiune; astm; migrenă; gastrită; ulcer; varicelă; pojar; rubeolă; oreion; hepatită; tuberculoză; anemie; artroză; reumatism; cancer; infarct; alergie; cistită; guta 🚀; piciorul de atlet 🚀

### K1101_02 – Numește un medicament sau o marcă de farmacie (tablete, cremă sau pulbere), vândut în mai multe țări din regiune
Granice: Doar mărci și nume de medicamente cunoscute în mai multe țări din regiune; nu substanțe generice (paracetamol, ibuprofen), nu farmacii și nu produse locale necunoscute în afara țării lor
Odgovori: Aspirină; Nurofen; Panadol; Voltaren; Strepsils; Otrivin; Vicks VapoRub; Bepanthen 🚀; Imodium; Theraflu; No-Spa; Smecta 🚀

### K1103_01 – Numește o operație chirurgicală pe care o cunosc oamenii din România, Republica Moldova, Bulgaria, Grecia sau Albania.
Granice: Doar intervenții chirurgicale (operații) care se fac cu bisturiul, laparoscopic sau cu transplant. Nu sunt incluse specialități, părți ale corpului, medicamente, boli sau tratamente fără operație.
Odgovori: Cezariană; Apendicectomie; Amigdalectomie; Colecistectomie; Hernioplastie; Pontaj aortocoronarian; Rinoplastie; Liposucție; Operație de cataractă; Transplant de rinichi; Histerectomie; Prostatectomie; Mastectomie; Artroplastie de șold; By-pass gastric; Vasectomie 🚀; Ligatură de trompe 🚀; Tiroidectomie; Hemoroidectomie; Operație de varice; Artroscopie de genunchi; Transplant de ficat; Blefaroplastie; Keratoplastie

### K1104_01 – Numește o activitate prin care oamenii din această regiune se relaxează sau își reduc stresul.
Granice: Activități obișnuite de relaxare, realizate de oameni din Albania, Bulgaria, Grecia, Moldova sau România; nu sunt acceptate sporturi de performanță sau competiții.
Odgovori: Plimbare; Cafea la terasă; Siestă; Baie termală; Înot; Grădinărit; Citit; Ascultat muzică; Jocul de table; Șah; Pescuit; Dans 🚀; Meditație; Mers cu bicicleta; Tricotat; Băi de nămol 🚀

### K1105_01 – Numește un exercițiu de fitness sau de întindere, cunoscut în sportul din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Doar numele exercițiului (de ex. flotări), nu partea corpului, nu aparatele de sală și nu sportul în general.
Odgovori: Flotări; Genuflexiuni; Abdominale; Scândură; Fandări; Burpee; Sărituri cu coarda; Jumping jack; Alpinistul 🚀; Fluturele 🚀; Întinderea pisicii; Poza copilului; Câinele cu fața în jos

### K1105_02 – Numește un echipament de protecție purtat la sport, care apără o parte a corpului.
Granice: Doar echipament de protecție (nu îmbrăcăminte obișnuită și nu încălțăminte); nu medicamente și nu bandaje.
Odgovori: Cască; Genunchiere; Mănuși de box; Cotiere; Jambiere; Mască de scrimă; Apărătoare bucală; Vestă de protecție; Ochelari de protecție; Plastron 🚀; Cupă sportivă 🚀

### K1106_01 – Numește un produs cosmetic pentru față, aplicat direct pe ten.
Granice: Doar produse pentru față și ten (cremă, fond de ten, pudră, fard, mască etc.); nu produse pentru ochi, buze, păr, unghii sau corp.
Odgovori: Cremă de zi; Cremă de noapte; Fond de ten; Pudră; Fard de obraz; Corector; Bronzer; Cremă BB; Primer; Iluminator; Ser facial; Mască de față; Mască cu cărbune 🚀; Tonic facial; Demachiant; Peeling facial; Spray fixator; Cremă cu extract de melc 🚀

### K1106_02 – Numește o marcă de parfumuri sau apă de parfum vândută în Europa de Sud-Est.
Granice: Doar numele mărcilor (casele de parfumuri și branduri de modă cu linie de parfumuri); nu denumirile unor parfumuri concrete și nu produse de drogherie.
Odgovori: Chanel; Dior; Versace; Armani; Avon; Gucci; Calvin Klein; Hugo Boss; Lacoste; Lancôme; Davidoff; Oriflame; Yves Saint Laurent; Dolce & Gabbana; Paco Rabanne; Jean Paul Gaultier; Guerlain; Givenchy; Hermès; Burberry; Bvlgari; Kenzo; Mexx; Cartier; Montblanc; Ferrari 🚀; Playboy 🚀