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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0102_02 – Numește un oraș din regiune cu un centru vechi (old town) celebru, care este o atracție cunoscută.
Granice: Doar orașe, nu sate. Centrul vechi trebuie să fie o atracție cunoscută (monument, zonă protejată UNESCO sau zonă turistică celebră).
Sumnjivo: preklapanje 0.46
Odgovori: Rodos; Brașov; Sibiu; Sighișoara; Plovdiv; Corfu; Chania; Veliko Târnovo; Nafplio; Gjirokastër; Berat 🚀; Nesebar 🚀; Rethymno

### K0103_01 – Numește o localitate din regiune al cărei nume conține numele unui sfânt sau cuvântul pentru „sfânt”
Granice: Doar orașe și sate; nu regiuni, insule, munți sau râuri. Numele trebuie să conțină numele unui sfânt sau cuvântul pentru sfânt (de exemplu Sfântu, Sveti, Agios, Sânt-, Shën).
Odgovori: Sfântu Gheorghe; Agios Nikolaos; Sveti Vlas; Sânpetru 🚀; Sânnicolau Mare 🚀; Agia Paraskevi; Agios Dimitrios; Sveti Konstantin; Shëngjin; Agios Georgios

### K0103_03 – Numește o localitate din regiune al cărei nume conține cuvântul pentru „nou”
Granice: Doar orașe și sate; nu regiuni, insule, munți sau râuri. Numele trebuie să conțină un cuvânt care înseamnă „nou” în orice limbă din regiune (de exemplu Nova, Nou, Nea, Neo, Novo, Nova).
Sumnjivo: malo odgovora (6)
Odgovori: Nova Zagora; Nea Ionia 🚀; Nea Smyrni; Neapoli 🚀; Novo Selo; Nova Cherna

### K0104_01 – Numește un vârf montan din regiune.
Granice: Doar vârfuri cu nume proprii, nu lanțuri montane; vârfuri celebre sau foarte înalte din Albania, Bulgaria, Grecia, Moldova sau România.
Odgovori: Musala; Olimp; Moldoveanu; Vihren; Maja Jezercë; Korab 🚀; Toaca; Smolikas; Negoiu; Omu; Kaimaktsalan; Athos 🚀

### K0104_02 – Numește un parc național din regiune.
Granice: Doar parcuri naționale oficial declarate; nu parcuri naturale, rezervații sau rezervații ale biosferei; din Albania, Bulgaria, Grecia, Moldova sau România.
Odgovori: Retezat; Pirin; Rila; Vitoșa; Olimp; Samaria; Butrint 🚀; Piatra Craiului; Ceahlău; Rodna; Călimani; Valbona; Central Balkan; Prespa; Orhei; Codrii; Munții Măcinului 🚀

### K0104_03 – Numește o regiune istorică sau o provincie tradițională din regiune.
Granice: Nume tradiționale de regiuni sau provincii din interiorul unei țări (de ex. Transilvania); nu țări întregi și nu doar unități administrative actuale; din Albania, Bulgaria, Grecia, Moldova sau România.
Odgovori: Transilvania; Banat; Bucovina; Dobrogea; Basarabia; Oltenia; Muntenia; Maramureș; Crișana; Epir; Tesalia; Tracia; Macedonia; Attica; Beoția 🚀; Ghegeria 🚀

### K0105_01 – Numește o stațiune de litoral sau de plajă din această regiune.
Granice: Localitate de coastă cunoscută ca destinație de plajă și vacanță de vară; nu insule și nu stațiuni cu ape termale sau minerale.
Odgovori: Mamaia; Varna; Sunny Beach; Nesebăr; Durrës; Sarandë; Mangalia; Costinești; Vlorë; Dhërmi 🚀; Vama Veche 🚀; Eforie Nord

### K0105_02 – Numește o stațiune de schi sau o zonă de sporturi de iarnă cunoscută turiștilor din această regiune.
Granice: Stațiune sau zonă de schi cunoscută turiștilor; nu orașe de munte fără pârtii amenajate.
Odgovori: Sinaia; Poiana Brașov; Bansko; Borovets; Predeal; Pamporovo; Parnassos; Kalavryta; Straja; Păltiniș; Malyovitsa 🚀; Rânca 🚀

### K0105_03 – Numește un mic sat sau orășel de pescari de pe litoral din această regiune.
Granice: Mic port sau sat de pescari pe coastă sau la gura Dunării; nu orașe mari și nu insule.
Sumnjivo: malo odgovora (7)
Odgovori: Sozopol; Sulina; Ahtopol; Shëngjin; Himarë; Galaxidi 🚀; Jurilovca 🚀

### K0106_01 – Numește un oraș industrial din această regiune.
Granice: Orașe cunoscute pentru industria grea (siderurgie, chimie, petrol, minerit sau energie din cărbune). Nu contează orașele cunoscute doar pentru industria ușoară, comerț sau turism.
Odgovori: Ploiești; Galați; Hunedoara; Elbasan; Stara Zagora; Pernik; Reșița; Craiova; Pitești; Brașov; Baia Mare; Petroșani; Onești; Câmpina; Slatina; Turda; Copșa Mică 🚀; Kozani; Ptolemaida; Megalopoli; Elefsina; Volos; Lavrio; Thessaloniki; Dimitrovgrad; Bobov Dol; Burgas; Ruse; Devnya; Vratsa; Fier; Ballsh; Kuçova; Bulqizë 🚀

### K0202_01 – Numește un pas montan (trecătoare sau drum peste un lanț montan) din această regiune.
Granice: Doar numele unui pas peste munți; nu munții, vârfurile, lacurile sau localitățile de lângă pas.
Odgovori: Termopile; Șipka; Predeal; Bran; Oituz; Bâlea; Katara 🚀; Troian 🚀; Turnu Roșu; Tihuța; Ghimeș

### K0202_03 – Numește un sat sau o localitate mică, situată în munți, cunoscută de turiști.
Granice: Doar sate sau localități mici la munte; nu orașe mari, stațiuni cu mii de locuitori sau pasuri și vârfuri.
Sumnjivo: malo odgovora (7)
Odgovori: Theth; Valbona; Bran; Koprivshtitsa; Zheravna 🚀; Papigo; Monodendri 🚀

### K0203_01 – Numește o capitală a unei țări situate complet în afara Europei.
Granice: Valabil doar pentru capitalele statelor suverane situate complet în afara Europei; nu se acceptă Ankara, Moscova, Baku, Tbilisi, Erevan, Nicosia și Ierusalim, nici orașe care nu sunt capitale.
Odgovori: Washington; Beijing; Tokyo; Seul; New Delhi; Cairo; Singapore; Bangkok; Riad; Teheran; Bagdad; Beirut; Amman; Kabul; Islamabad; Dhaka; Kathmandu; Hanoi; Jakarta; Manila; Kuala Lumpur; Abu Dhabi; Ottawa; Ciudad de México; Brasilia; Buenos Aires; Santiago de Chile; Lima; Bogotá; Caracas; Havana; Rabat; Tunis; Alger; Nairobi; Addis Abeba; Abuja; Dakar; Accra; Kinshasa; Pretoria; Canberra 🚀; Wellington 🚀; Tashkent; Astana; Ulan Bator; Pyongyang; Doha; Kuweit; Sanaa; Damasc; Panama; Guatemala; Montevideo; Quito

### K0301_01 – Name lucruri pe care le întâlnești pe o călătorie lungă pe autostradă
Granice: Obiecte, locuri sau situații de pe drum (nu orașe, nu mașini).
Odgovori: Casă de taxare; Zonă de servicii; Benzinărie; Vamă la frontieră; Lucrări rutiere; Radar; Ambuteiaj; Control de poliție; Accident rutier; Bandă de urgență; Parcare pentru camioane 🚀; Pod; Ceață sau ploaie puternică; Animale pe carosabil 🚀

### K0302_01 – Numește o profesie sau o funcție din personalul căilor ferate, care lucrează în gară sau în tren.
Granice: Doar profesii și funcții ale personalului feroviar (nu companii, nu instituții, nu locuri de muncă din afara căii ferate).
Odgovori: Mecanic de locomotivă; Conductor de tren; Șef de gară; Revizor; Casier; Însoțitor de tren; Semnalist; Dispecer 🚀; Manevrant 🚀; Impiegat de mișcare

### K0302_02 – Numește o linie feroviară panoramică sau de munte din regiune, populară printre turiști (inclusiv linii cu cremalieră sau linii istorice cu abur).
Granice: Trebuie să fie o linie de cale ferată din AL, BG, GR, MD sau RO, cu caracter turistic sau istoric. Nu se acceptă linii de metrou, tramvai sau linii obișnuite de transport fără atracție turistică.
Sumnjivo: malo odgovora (5)
Odgovori: Diakopto–Kalavryta; Trenul Pelionului 🚀; Mocănița de pe Valea Vaserului 🚀; Mocănița Mărginimii Sibiului; Linia Septemvri–Dobrinishte

### K0303_01 – Numește un tip de vehicul care circulă pe drum în Europa de Sud-Est
Granice: Doar vehicule rutiere; nu trenuri, tramvaie, nave sau avioane.
Odgovori: Autoturism; Autobuz; Autocar; Camion; Microbuz; Dubă; Motocicletă; Scuter; Tractor; Taxi; Ambulanță; Remorcă; Autocisternă; Autospecială; Trotinetă electrică; Autobasculantă; Tuk-tuk; Căruță 🚀; Troleibuz 🚀

### K0303_02 – Numește o greșeală de conducere pentru care un șofer poate primi amendă sau poate fi oprit de poliție în Europa de Sud-Est
Granice: Doar încălcări ale regulilor de circulație pe drum; nu accidente, furturi sau alte infracțiuni fără legătură cu traficul.
Odgovori: Exces de viteză; Conducere sub influența alcoolului; Trecerea pe semaforul roșu; Telefonul ținut în mână la volan; Nefolosirea centurii de siguranță; Depășire pe linie continuă; Neacordarea priorității; Parcare pe trotuar; Conducere pe sensul opus; Conducere fără permis; Lipsa asigurării RCA; Circulație cu farurile stinse; Lipsa rovinietei 🚀; Rularea pe banda de urgență 🚀

### K0304_01 – Numește o companie aeriană care zboară spre sau în interiorul regiunii Balcanilor de Sud-Est, inclusiv low-cost
Granice: Contează companiile care operează zboruri către sau între țările regiunii (AL, BG, GR, MD, RO), inclusiv low-cost; nu contează companiile care nu zboară în regiune.
Odgovori: TAROM; Wizz Air; Ryanair; Aegean Airlines; Lufthansa; easyJet; Turkish Airlines; Air Serbia 🚀; Pegasus Airlines; Austrian Airlines; Vueling; Eurowings; Air France; Sky Express 🚀

### K0304_02 – Numește o profesie din aviație, din zbor sau de la sol, care există în aviația civilă
Granice: Contează funcțiile din aviația civilă legate de echipajul de zbor, de personalul de sol sau de control; nu contează profesiile din alte domenii.
Odgovori: Pilot; Stewardesă; Controlor de trafic aerian; Comandant de bord; Copilot; Mecanic de aeronave; Agent de check-in; Agent de handling; Încărcător de bagaje; Dispecer de zbor 🚀; Meteorolog aeronautic 🚀