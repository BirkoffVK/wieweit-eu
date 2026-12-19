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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0101_01 – Numește un râu care se varsă direct într-o mare în Europa de Sud-Est.
Granice: Se acceptă râuri care ajung direct la o mare (Marea Neagră, Marea Adriatică, Marea Egee, Marea Ionică). Afluenții care se varsă într-un alt râu nu se acceptă. Denumirile pot fi în orice limbă din regiune.
Odgovori: Dunărea; Nistru; Maritsa; Struma; Vardar; Mesta; Acheloos; Drin; Vjosa 🚀; Kamchia; Nistru (variantă) 🚀

### D0205_01 – Numește un râu european care face parte dintre cele mai lungi din Europa.
Granice: Orice râu din Europa care se numără printre cele mai lungi; Volga și Dunărea sunt incluse; afluenții nu contează separat.
Odgovori: Volga; Dunărea; Rinul; Nistru; Nipru; Ural; Loara; Don; Kama; Vistula; Sava 🚀; Oka; Pecora 🚀

### D0402_01 – Numește un ghețar din Europa
Granice: Orice ghețar cu nume dintr-o țară europeană (inclusiv Islanda, Norvegia, Svalbard); nu contează ghețarii de peșteră, zăpada veșnică fără nume și ghețarii din afara Europei.
Odgovori: Aletschgletscher; Mer de Glace; Vatnajökull; Pasterze; Rhonegletscher; Morteratsch; Langjökull; Jostedalsbreen 🚀; Svínafellsjökull 🚀; Hintereisferner; Gornergletscher; Nigardsbreen; Miage

### D0501_01 – Numește ceva ce pui în valiza ta pentru o vacanță la mare.
Granice: Obiecte și haine pe care le împachetezi pentru vacanța la mare; nu alimente și băuturi, nu documente.
Sumnjivo: preklapanje 0.42
Odgovori: Costum de baie; Ochelari de soare; Cremă de protecție solară; Prosop de plajă; Papuci de plajă; Șort; Tricou; Pălărie de soare; Șapcă; Sandale; Umbrelă de soare; Trusă de toaletă; Periuță de dinți; Încărcător de telefon; Aparat foto; Lenjerie de corp; Minge de plajă; Geantă de plajă; Cremă după plajă; Mască de snorkeling; Carte; Rochie de vară; Pantaloni lungi; Pulover subțire; Saltea gonflabilă 🚀; Mini-ventilator portabil 🚀

### D0504_01 – Numește un turn celebru din sud-estul Europei.
Granice: Orice turn cu nume (biserică, cetate, ceas, turn de televiziune sau de observație) din Albania, Bulgaria, Grecia, Moldova sau România; turnuri din alte țări nu contează.
Sumnjivo: malo odgovora (8)
Odgovori: Turnul Alb; Turnul Sfatului; Turnul cu Ceas; Turnul Chindiei; Turnul Vânturilor; Turnul Colței; Heptapyrgion 🚀; Farul Venețian 🚀

### D0505_01 – Numește un sport sau o activitate acvatică practicată la mare în vacanță.
Granice: Sporturi și activități făcute în apă sau pe apă, la mare; nu contează sporturile de plajă pe nisip și nici cele care se practică doar în piscină.
Odgovori: Înot; Surf; Windsurfing; Kitesurfing; Scufundări; Snorkeling; Caiac; Canoe; Paddleboard; Jet ski; Parasailing; Banana boat 🚀; Schi nautic; Wakeboarding; Pescuit subacvatic 🚀; Pedalo; Navigație cu velă; Canotaj; Apnee

### D0506_01 – Numește un aeroport mare din Europa, după nume sau după orașul în care se află.
Granice: Se acceptă aeroporturi internaționale mari din Europa, inclusiv din regiune; aeroporturile mici sau regionale nu contează.
Odgovori: Frankfurt; Istanbul; Londra Heathrow; Paris Charles de Gaulle; București Otopeni; Atena Eleftherios Venizelos; München; Amsterdam Schiphol 🚀; Madrid Barajas; Roma Fiumicino; Viena Schwechat; Zürich; Londra Gatwick; Barcelona El Prat; Berlin BER; Sofia; Budapesta Ferenc Liszt; Praga Václav Havel; Varșovia Chopin; Milano Malpensa; Lisabona Humberto Delgado; Londra Stansted; Dublin; Copenhaga Kastrup; Stockholm Arlanda; Bruxelles Zaventem 🚀; Oslo Gardermoen; Helsinki-Vantaa

### D1703_01 – Numește un animal tânăr pe care îl vezi primăvara în sud-estul Europei
Granice: Animale tinere (pui, miei, viței etc.) din fermă sau din natură; nu adulte, nu ouă, nu nume generale de grupe de animale.
Odgovori: Miel; Vițel; Purcel; Pui; Pisoi; Cățeluș; Ied; Rățușcă; Mânz; Iepuraș; Ursuleț; Mistrețel; Pui de căprioară; Mormoloc 🚀; Cioroi 🚀; Lupișor; Vulpiță

### D1901_01 – Numește un oraș care a găzduit Jocurile Olimpice de vară sau de iarnă.
Granice: Orice oraș care a fost gazdă a unei ediții a Jocurilor Olimpice de vară sau de iarnă, din orice perioadă; contează orașul, nu țara. Orașele care doar au candidat fără să organizeze nu contează.
Sumnjivo: preklapanje 0.30
Odgovori: Atena; Paris; Londra; Los Angeles; Barcelona; Roma; Tokio; Beijing; Rio de Janeiro; Sydney; Moscova; Seul; Atlanta; Berlin; Munchen; Mexic; Montreal; Soci; Vancouver; Helsinki; Melbourne; Stockholm; Amsterdam; Torino; Salt Lake City; Innsbruck; Chamonix; Cortina d'Ampezzo; Sarajevo; Milano; Sankt Moritz 🚀; Anvers 🚀; Lillehammer; Nagano; Sapporo; Calgary; Oslo; Grenoble; Garmisch-Partenkirchen; Lake Placid; Albertville; St. Louis

### D1903_01 – Numește o marcă de îmbrăcăminte sau echipament sportiv, cunoscută în toată Europa de Sud-Est.
Granice: Se acceptă doar mărci de îmbrăcăminte, încălțăminte sau echipament sportiv (de exemplu mingi, rachete, costume de baie); nu se acceptă magazine, cluburi, echipe sau sportivi.
Sumnjivo: preklapanje 0.32
Odgovori: Nike; Adidas; Puma; Reebok; Under Armour; ASICS; Fila; Kappa; Joma; Lotto; Diadora; Umbro; Wilson; Head; Speedo; Champion; Mizuno; Babolat; Mikasa; Macron; Hummel 🚀; Erima 🚀

### D2103_01 – Numește o ciupercă otrăvitoare care crește în pădurile din regiune.
Granice: Ciuperci din pădurile regiunii care sunt otrăvitoare sau mortale dacă sunt consumate; ciupercile comestibile nu contează.
Sumnjivo: malo odgovora (6)
Odgovori: Pălăria-morții; Îngerul distrugător 🚀; Ciuperca-muscă; Pantera; Hribul satanei; Gyromitra 🚀

### D2301_01 – Numește un titlu regal sau nobiliar folosit în Albania, Bulgaria, Grecia, Republica Moldova sau România.
Granice: Contează titlurile care au fost purtate de membri ai familiilor regale sau nobiliare din aceste țări, fie în prezent, fie istoric; titlurile pur onorifice sau străine, fără legătură cu aceste țări, nu contează.
Odgovori: Rege; Regină; Țar; Prinț; Prințesă; Duce; Conte 🚀; Baron; Boier; Domn; Voievod 🚀; Cneaz