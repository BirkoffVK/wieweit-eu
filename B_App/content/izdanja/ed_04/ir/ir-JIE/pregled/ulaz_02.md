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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0305_01 – Numește ceva ce fac de obicei pasagerii în timp ce călătoresc cu autobuzul, tramvaiul sau metroul din această regiune.
Granice: Activități obișnuite ale pasagerilor în vehicul; nu reguli, nu obiecte și nu activitățile șoferului sau controlorului.
Odgovori: Citește (ziar, carte); Vorbește la telefon; Se uită pe telefon; Ascultă muzică cu căștile; Doarme; Stă în picioare și se ține de bară; Cedează locul; Validează biletul; Se uită pe geam; Discută cu prietenii; Lucrează pe laptop 🚀; Mănâncă gustări; Ține sacoșe sau bagaje în brațe; Cumpără bilet de la controlor; Mănâncă semințe de floarea-soarelui 🚀

### K0401_01 – Numește un lac natural sau mare pe al cărui mal se află un oraș cunoscut din Europa de Sud-Est
Granice: Doar lacuri naturale sau mari cu un oraș numit pe mal; numele lacului contează, numele orașului nu.
Sumnjivo: malo odgovora (7)
Odgovori: Ohrid; Shkodra; Techirghiol 🚀; Pomorie; Kastoria; Pamvotida 🚀; Burgas

### K0401_02 – Numește un lac de acumulare artificial, creat de un baraj, din Europa de Sud-Est
Granice: Doar lacuri create artificial prin baraj; lacurile naturale nu contează.
Odgovori: Vidraru; Bicaz; Porțile de Fier; Iskar; Batak; Koprinka; Kremasta; Plastiras; Mornos; Dubăsari 🚀; Fierza; Koman 🚀

### K0402_02 – Numește o chei, un canion sau o peșteră naturală din Albania, Bulgaria, Grecia sau România, vizitată de turiști; tuneluri și mine construite de om nu contează.
Granice: 
Odgovori: Cheile Bicazului; Cheile Turzii; Cheile Nerei; Cheile Radesei; Samaria; Vikos; Scărișoara 🚀; Prohodna 🚀; Magura; Ledenika; Devetashka; Ialomicioara; Muierilor; Diros; Petralona; Pellumbas; Lengarica; Osum

### K0403_02 – Numește o peninsulă sau un cap din Europa de Sud-Est.
Granice: Peninsule, capuri și promontorii cu nume; insulele nu contează.
Odgovori: Peloponez; Halkidiki; Capul Sounion; Muntele Athos; Pilion; Mani; Kassandra; Capul Kaliakra 🚀; Capul Midia; Capul Emine; Karaburun; Capul Matapan 🚀

### K0404_01 – Numește o pădure sau o regiune împădurită mare din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Numele unei păduri, al unui codru sau al unei regiuni împădurite; nu contează copacii individuali, parcurile sau pădurile fără nume propriu.
Sumnjivo: malo odgovora (7)
Odgovori: Pădurea Băneasa; Pădurea Hoia-Baciu 🚀; Codrii Vlăsiei; Pădurea Letea; Pădurea Comana; Codrii 🚀; Pădurea Dadia

### K0405_02 – Numește o arie naturală protejată din regiune care nu este parc național.
Granice: Doar arii protejate cu nume propriu care nu sunt parcuri naționale, de exemplu parcuri naturale sau rezervații ale biosferei, situate în una dintre țările regiunii.
Odgovori: Delta Dunării; Porțile de Fier; Bucegi; Vitoșa; Codrii 🚀; Srebarna 🚀; Comana; Strandja; Psiloritis; Lura; Balta Mică a Brăilei

### K0406_01 – Numește un pod celebru peste un râu din regiune.
Granice: Doar poduri cu nume proprii peste râuri (inclusiv Dunărea); nu poduri peste mări, canale sau pasarele fără nume.
Sumnjivo: malo odgovora (6)
Odgovori: Podul Prieteniei; Podul Anghel Saligny; Podul lui Traian; Podul din Arta; Podul Plaka 🚀; Podul Kokkori 🚀

### K0406_02 – Numește o cascadă cu nume propriu din regiune.
Granice: Doar cascade cu nume propriu; nu fântâni, rapide sau cascade fără nume.
Sumnjivo: malo odgovora (5)
Odgovori: Cascada Bigăr; Krushuna; Skakavitsa; Kleptuza 🚀; Cascadele Edessei 🚀

### K0502_01 – Numește un oraș din Europa pe care oamenii din această regiune îl vizitează des într-un weekend.
Granice: Orașe din Europa în afara celor 5 țări ale regiunii (AL, BG, GR, MD, RO), vizitate pentru un city break de câteva zile; nu țări și nu capitalele țărilor din regiune.
Odgovori: Viena; Budapesta; Praga; Berlin; Paris; Roma; Veneția; Milano; Barcelona; Londra; Amsterdam; Cracovia 🚀; Varșovia; Belgrad; Florența; Munchen; Bratislava 🚀; Ljubljana; Zagreb

### K0601_01 – Numește o unealtă de grădină care se folosește manual (fără motor).
Granice: Unelte acționate manual, folosite în grădină sau pe câmp; fără unelte cu motor sau electrice.
Odgovori: Sapă; Greblă; Lopată; Târnăcop; Cazma; Furcă; Seceră; Coasă; Foarfecă de grădină; Foarfecă pentru gard viu 🚀; Stropitoare; Hârleț 🚀; Ferăstrău de grădină; Plantator

### K0602_02 – Numește o mașină sau un vehicul folosit la ferma agricolă.
Granice: Vehicule și mașini agricole pentru lucrările din fermă și de pe câmp; fără unelte de mână.
Odgovori: tractor; combină; plug; semănătoare; remorcă; pulverizator; grapă; cultivator; cositoare; mașină de muls; presă de balotat 🚀; motocultor 🚀

### K0603_01 – Numește un adeziv, un chit sau un sigilant folosit pentru lipit, umplut goluri sau etanșat în construcții și reparații.
Granice: Materiale (produse sau substanțe) pentru lipit, umplut sau etanșat; nu unelte precum spatula sau pistolul de silicon.
Odgovori: Silicon; Mortar; Spumă poliuretanică; Chit; Clei de lemn; Clei pentru tapet; Adeziv pentru gresie; Rășină epoxidică; Glet; Clei de oase 🚀; Clei de cazeină 🚀

### K0603_02 – Numește un material care izolează în construcții împotriva frigului, căldurii, zgomotului sau apei.
Granice: Materiale de izolare termică, fonică sau de impermeabilizare; nu ferestre, uși sau sisteme constructive întregi.
Odgovori: Vată minerală; Polistiren; Polistiren extrudat; Bitum; Folie de polietilenă; Membrană PVC; Gips-carton; Plută 🚀; Lână de oaie 🚀; Perlit; Vermiculit

### K0604_01 – Numește o piesă de feronerie pentru uși sau ferestre.
Granice: Piese mecanice montate pe ușă sau pe fereastră (balamale, broască, mâner, zăvor etc.); nu se acceptă ușa sau fereastra în sine, geamul, șuruburile sau diblurile.
Odgovori: Balama; Broască; Mâner; Zăvor; Clanță; Yală; Buton de ușă; Închizător de ușă; Cremonă 🚀; Opritor de ușă 🚀

### K0605_01 – Numește o construcție mare pentru drumuri sau infrastructură (pod, tunel, baraj, drum)
Granice: Doar construcții de infrastructură rutieră sau hidrotehnică; nu mașini de șantier, nu clădiri
Odgovori: pod; tunel; baraj; autostradă; șosea; viaduct; dig; pasaj; pasarelă; pasaj subteran; canal; drum expres; serpentină 🚀; stăvilar 🚀

### K0605_02 – Numește un fel de clădire după folosința ei (locuit, muncă, cult, școală)
Granice: Clădiri după folosință; nu materiale de construcție, nu stiluri arhitecturale, nu încăperi
Odgovori: casă; biserică; școală; spital; fabrică; magazin; hotel; bloc; gară; moschee; muzeu; teatru; sinagogă; cazarmă; depozit; închisoare; han 🚀; cramă 🚀

### K0606_01 – Numește un tip de lampă sau de corp de iluminat dintr-o locuință.
Granice: Lămpi și corpuri de iluminat montate sau așezate într-o casă sau un apartament (tavan, perete, masă, podea); nu becuri, nu lanterne, nu iluminat stradal.
Odgovori: lustră; lampă de masă; aplică; lampadar; spot; plafonieră 🚀; veioză; tub fluorescent; lampă cu petrol; girandolă 🚀

### K0606_02 – Numește un textil folosit pentru a decora o cameră.
Granice: Obiecte textile pentru amenajarea și decorarea camerelor (perdele, covoare, pernuțe, cuverturi, fețe de masă); nu haine, nu țesături de îmbrăcăminte și nu materiale de construcție.
Odgovori: perdea; covor; pernă; față de masă; cuvertură; stor; preș; mochetă; pled 🚀; tapiserie 🚀

### K0701_01 – Numește un meseriaș care vine acasă să repare sau să instaleze ceva.
Granice: Meserii care lucrează la domiciliu pentru reparații sau instalații. Nu sunt incluse meseriile de construcție a clădirilor noi și profesiile de birou.
Odgovori: Instalator; Electrician; Zugrav; Tâmplar; Lăcătuș; Geamgiu; Parchetar; Frigotehnist; Centralist; Antenist 🚀; Sobar 🚀