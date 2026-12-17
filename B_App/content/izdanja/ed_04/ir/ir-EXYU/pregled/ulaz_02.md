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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0304_02 – Navedi proizvođača ili poznati model putničkog zrakoplova.
Granice: Proizvođači i poznati modeli putničkih zrakoplova (avioni za prijevoz putnika); ne nazivi aviokompanija, zračnih luka ni vojnih aviona.
Odgovori: Airbus; Boeing; Embraer; ATR; Bombardier; Fokker; Tupolev; Iljušin; Antonov; Jakovljev; Sukhoi Superjet; Airbus A320; Boeing 737; Boeing 747; Boeing 777; Boeing 787; Airbus A380; Airbus A330; Boeing 727; Concorde; Antonov An-2 🚀; Douglas DC-9 🚀

### K0305_01 – Navedi nešto što putnici najčešće rade dok se voze autobusom, tramvajem ili metroom.
Granice: Radnje putnika tijekom vožnje (ne kupnja karte, ne ponašanje vozača i ne radnje na stajalištu).
Odgovori: Gledati kroz prozor; Gledati u mobitel; Slušati glazbu; Razgovarati; Čitati knjigu; Čitati novine; Spavati; Pisati poruke; Igrati igrice na mobitelu; Gledati film ili seriju; Držati se za rukohvat; Stajati uz vrata; Ustupiti mjesto; Jesti; Nositi kupovinu; Gledati na sat; Pratiti najave stanica; Učiti za ispit; Plesti 🚀; Brijati se 🚀

### K0401_01 – Navedi umjetno jezero nastalo izgradnjom brane na rijeci u bivšoj Jugoslaviji.
Granice: Samo jezera nastala branom (akumulacije); prirodna jezera se ne računaju.
Sumnjivo: preklapanje 0.31
Odgovori: Jablaničko jezero; Bilećko jezero; Modrac; Ramsko jezero; Peručko jezero; Vlasinsko jezero; Perućačko jezero; Gazivode 🚀; Batlava; Mavrovo 🚀; Tikveš; Kozjak; Vogršček

### K0402_02 – Navedi klisure, kanjone ili špilje u bivšoj Jugoslaviji koje posjećuju turisti.
Granice: Vrijede imenovane prirodne klisure, kanjoni i špilje; umjetni tuneli i rudnici ne vrijede.
Odgovori: Postojnska jama; Vintgar; Đerdap; Škocjanske jame; Paklenica; Matka; Tara; Piva; Vjetrenica; Veternica; Resavska pećina; Lazarev kanjon; Zrmanja; Morača; Baredine; Stopića pećina; Ćehotina; Treska; Lipska pećina 🚀; Tolminska korita 🚀

### K0403_02 – Name poluotok ili rt na području bivše Jugoslavije.
Granice: Samo imenovani poluotoci, rtovi i uvale s vlastitim imenom. Otoci se ne ubrajaju.
Sumnjivo: malo odgovora (8)
Odgovori: Istra; Pelješac; Luštica; Savudrija; Kamenjak; Prevlaka 🚀; Strunjan 🚀; Debeli rtič

### K0404_02 – Navedi dolinu rijeke ili nazvanu dolinu na prostoru bivše Jugoslavije.
Granice: Nazvane doline; cijele regije i planinski lanci se ne računaju.
Odgovori: Neretva; Vardar; Morava; Soča; Savinja; Ibar; Zeta 🚀; Mirna 🚀; Nišava; Kupa

### K0405_01 – Navedi divlju životinju koja je u regiji ugrožena ili zaštićena.
Granice: Samo divlje životinje, poznate kao ugrožene ili zaštićene vrste; ne kućni ljubimci ni domaće životinje.
Odgovori: Mrki medvjed; Euroazijski ris; Vuk; Vidra; Divlja mačka; Glavata želva; Dobri dupin; Europska jegulja; Čovječja ribica 🚀; Bjeloglavi sup; Orao krstaš; Dalmatinski pelikan; Moruna 🚀

### K0405_02 – Navedi zaštićeno područje u regiji koje je park prirode, krajinski park, posebni rezervat prirode ili biosferni rezervat, a nije nacionalni park.
Granice: Samo imenovana zaštićena područja s ovim nazivima; nacionalni parkovi se ne broje.
Odgovori: Kopački rit; Lonjsko polje; Medvednica; Papuk; Učka; Vransko jezero; Žumberak – Samoborsko gorje; Hutovo Blato; Blidinje; Sečoveljske soline 🚀; Logarska dolina; Golija-Studenica; Uvac 🚀; Carska bara

### K0502_01 – Navedi europski grad izvan bivše Jugoslavije u koji ljudi iz regije rado idu na vikend-izlet.
Granice: Samo gradovi u Europi izvan bivše Jugoslavije, ne države; gradovi iz regije ne računaju.
Odgovori: Beč; Budimpešta; Venecija; Prag; Rim; Pariz; Berlin; London; Amsterdam; Barcelona; Milano; Firenca; Salzburg; Graz; Bratislava; Krakov; Madrid; München; Trst 🚀; Brugge 🚀

### K0601_01 – Navedi ručni alat za rad u vrtu ili na polju.
Granice: Samo alati koji se koriste rukom u vrtu, na gredici ili u polju; bez motornih strojeva (npr. motorna kosilica, motorna pila, motokultivator).
Odgovori: lopata; grablje; motika; vile; kosa; srp; vrtlarske škare; lopatica; ašov; ručna pila; kramp; okopavač 🚀; čapa 🚀

### K0602_01 – Navedi poljoprivredno vozilo ili stroj koji se koristi na farmi.
Granice: Traktori, priključni strojevi i vozila za rad na poljoprivrednom gospodarstvu; ručni alati ne ubrajaju se.
Odgovori: Traktor; Kombajn; Plug; Prikolica; Sijačica; Prskalica; Drljača; Kultivator; Balirka; Tanjurača; Sadilica; Utovarivač; Greblica 🚀; Muzilica 🚀

### K0603_02 – Navedi ljepilo, masu za popunjavanje ili brtvilo koje se koristi u gradnji ili popravcima kuće.
Granice: Samo materijal ili vrsta proizvoda za lijepljenje, popunjavanje ili brtvljenje; ne alat, ne boja i ne sama građevina.
Odgovori: silikon; poliuretanska pjena; kit; glet; epoksi; kontaktno ljepilo; ljepilo za pločice; ljepilo za drvo; akril; bitumenska masa 🚀; mastiks; ljepilo za tapete 🚀

### K0604_01 – Navedi dio ili okov vrata ili prozora, koji se koristi u svakodnevnom životu u cijeloj regiji.
Granice: Dijelovi i okovi vrata i prozora (šarke, brave, kvake, zasuni, okviri, pragovi, kapci); ne ključevi, ne tiple, vijci ni staklo.
Odgovori: šarka; brava; kvaka; ručka; zasun; cilindar; dovratnik; prag; okvir; krilo; štok 🚀; špijunka 🚀; stoper; kapak; okov

### K0605_01 – Name dio zgrade ili kuće, konstrukcijski dio ili element.
Granice: Samo konstrukcijski dijelovi i elementi samog objekta (zgrade ili kuće); ne uređaji, ne prostorije, ne materijali.
Odgovori: Krov; Zid; Temelj; Strop; Greda; Stup; Pod; Prozor; Vrata; Stepenice; Balkon; Dimnjak; Fasada; Ograda 🚀; Oluk; Sljeme; Pregrada; Parapet; Krovni rog; Zabat; Nadvoj 🚀

### K0605_02 – Name veliku građevinu za promet ili vodu.
Granice: Velike građevine kao što su mostovi, tuneli, brane, ceste i kanali; ne vozila, ne stanice, ne kuće, ne mjesta po imenu.
Odgovori: Most; Tunel; Cesta; Autocesta; Brana; Stari most; Brankov most; Gazela; Pelješki most; Đerdapska brana; Karavanke; Viadukt; Nadvožnjak; Podvožnjak; Obilaznica; Kanal; Višegradska ćuprija 🚀; Nasip 🚀

### K0606_01 – Name vrste svjetiljki i rasvjetnih tijela koja se koriste u domu.
Granice: Broje se svjetiljke i rasvjetna tijela za stan ili kuću; ne broje se žarulje, prekidači i javna rasvjeta na ulicama.
Odgovori: luster; stolna lampa; podna lampa; zidna svjetiljka; plafonjera; spot; noćna lampica; LED traka; neonska cijev; lampion 🚀; lampa od himalajske soli 🚀

### K0606_02 – Name vrste zidnih obloga, tapeta, žbuka i zidnih ukrasa za unutarnje zidove stana ili kuće.
Granice: Broje se zidne obloge, tapete, žbuke i zidni ukrasi za unutarnje zidove; ne broje se boje i podne obloge.
Odgovori: tapeta; vinilna tapeta; flizelin tapeta; žbuka; gipsana žbuka; venecijanski štuk; keramičke pločice; gipskartonska ploča; drvena lamperija; mural; freska; tapiserija; zidni tepih 🚀; pluto tapeta 🚀

### K0701_01 – Navedi handwerkliche Berufe, deren Vertreter zu Kundinnen und Kunden nach Hause kommen, um etwas zu reparieren oder einzubauen. Nicht gezählt werden Berufe, die nur in Werkstätten, Fabriken oder auf Baustellen arbeiten.
Granice: 
Odgovori: Vodoinstalater; Električar; Majstor; Bravar; Dimnjačar 🚀; Moler; Keramičar; Staklar; Krovopokrivač; Serviser bijele tehnike; Plinski instalater; Klempar 🚀; Stolar

### K0702_01 – Navedi česту bolest ili tegobu koju ljudi u regiji često imaju.
Granice: Samo česte i poznate bolesti; ne stručni nazivi rijetkih sindroma, ne pojedinačni simptomi kao kašalj ili glavobolja.
Odgovori: prehlada; gripa; angina; upala pluća; bronhitis; astma; alergija; dijabetes; visoki tlak; migrena; žgaravica; čir na želucu; bubrežni kamenac; upala mokraćnog mjehura; hemoroidi; kila; reuma; artroza; osteoporoza; infarkt; moždani udar; rak; ospice; vodene kozice; zauške; šarlah; hepatitis; anemija; upala uha; sinusitis; karijes; išijas; štucavica 🚀; mamurluk 🚀

### K0703_01 – Navedi zanimanje koje je nekada bilo često, a danas je rijetko ili nestalo.
Granice: Samo zanimanja koja su danas nestala ili gotovo nestala; ne vrijede današnja uobičajena zanimanja, zanati iz obrade drva i metala te tekstilni zanati.
Sumnjivo: malo odgovora (9)
Odgovori: kočijaš; vodonoša; telefonist; paljač 🚀; pisar; kiridžija; lađar; mjenjač 🚀; telegrafist