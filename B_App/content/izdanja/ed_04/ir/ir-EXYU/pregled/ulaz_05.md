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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1202_01 – Name vrste majica i gornjih dijelova odjeće.
Granice: Gornji dio odjeće za tijelo; ne hlače, ne haljine, ne obuća.
Odgovori: majica; košulja; polo majica; bluza; top; potkošulja; tunika; pulover; kardigan; majica bez rukava; crop top; prsluk 🚀; dolčevita 🚀

### K1202_02 – Name sportsku odjeću koju ljudi nose za trening ili sport.
Granice: Odjevni predmeti za sport i fitness; ne obuća i ne oprema (lopta, reket, utezi).
Sumnjivo: malo odgovora (9)
Odgovori: trenirka; dres; kratke hlače; tajice; sportski grudnjak; sportska majica; vjetrovka 🚀; sportske čarape; štucne 🚀

### K1203_01 – Navedi proizvođače obuće ili marke obuće s područja bivše Jugoslavije.
Granice: Samo nazivi tvrtki ili marki koje proizvode obuću; ne vrste obuće, ne trgovine i ne strane marke bez proizvodnje u regiji.
Sumnjivo: malo odgovora (5)
Odgovori: Bata; Borovo; Alpina; Peko 🚀; Planika 🚀

### K1204_01 – Navedi tekstilni predmet za kućnu upotrebu (npr. ručnik, plahta).
Granice: Samo predmeti od tkanine za dom (ručnici, posteljina, zavjese, prostirke); ne odjeća, ne obuća, ne sama tkanina ili materijal.
Odgovori: ručnik; plahta; zavjesa; deka; tepih; stolnjak; jastučnica; salveta; prostirka; krpa za suđe; jorgan 🚀; sedžada 🚀

### K1204_02 – Navedi uzorak na tkanini ili odjeći (npr. pruge, kockice).
Granice: Samo nazivi uzoraka (pruge, kockice, cvjetni, točkice itd.); ne boje, ne vrste tkanine, ne krojevi odjeće.
Odgovori: pruge; kockice; cvjetni uzorak; točkice; leopard; kamuflaža; zvjezdice; srca; romb; ševron; riblja kost 🚀; paisley 🚀

### K1205_01 – Navedi prtljagu ili torbu koju ljudi nose na putovanje, npr. kofer, ruksak ili trolej. Ne računaju se ženske torbe ni torbice za svakodnevno nošenje u ruci.
Granice: 
Sumnjivo: malo odgovora (7)
Odgovori: Kofer; Ruksak; Trolej; Putna torba; Sportska torba; Neseser 🚀; Kovčeg 🚀

### K1301_01 – Name naslov špijunskog ili agentskog filma ili serije, u kojima je glavni lik tajni agent ili špijun.
Granice: Samo nazivi filmova i serija o špijunima ili tajnim agentima. Sama imena likova (npr. James Bond, Ethan Hunt) ne računaju. Krimi filmovi i serije s policajcima ili detektivima ne računaju.
Odgovori: Misija nemoguća; Goldfinger; Skyfall; Casino Royale; Spectre; Dr. No; Operacija Grom; Iz Rusije s ljubavlju; Moonraker; GoldenEye; Bourne identitet; Bourneov ultimatum; Kingsman: Tajna služba; Most špijuna; Špijun koji je došao s hladnoće; Lov na Crveni oktobar; Homeland; Nikita; Alias; MI-5; Get Smart; Mata Hari; Austin Powers 🚀; Johnny English 🚀

### K1302_01 – Navedi magično biće ili čudovište iz bajki ili narodnih predaja s prostora bivše Jugoslavije.
Granice: Vile, vještice, zmajevi, divovi, patuljci, vukodlaci, vampiri, bauci i slična bića iz bajki i predaja. Ne vrijede ljudi, obične životinje bez magičnih moći ni likovi iz modernih književnih djela bez folklorne osnove.
Odgovori: Vila; Vještica; Zmaj; Patuljak; Div; Vukodlak; Vampir; Đavao; Bauk; Vilenjak; Samovila; Vrkolak; Štriga; Vodenjak; Mora 🚀; Karakondžula 🚀

### K1303_02 – Name sapunicu, telenovelu ili dugotrajnu dramsku seriju koja se prikazivala na televiziji na prostoru bivše Jugoslavije.
Granice: Samo serije s nastavcima (dnevne ili tjedne); ne filmovi, ne humoristične serije i ne pojedinačne miniserije.
Sumnjivo: malo odgovora (5)
Odgovori: Dinastija; Dallas; Santa Barbara 🚀; Esmeralda 🚀; Sulejman Veličanstveni

### K1304_01 – Navedi horor čudovište ili negativca iz horor filma.
Granice: Lik iz horor filma (čudovište, ubojica, vampir, duh, lutka); ne vrijede glumci, redatelji ni filmovi; ne vrijede likovi koji nisu iz horor filma.
Odgovori: Drakula; Frankenstein; Mumija; Freddy Krueger; Jason Voorhees; Michael Myers; Chucky; Pennywise; Vukodlak; Nosferatu; Sadako; Leatherface; Ghostface; Samara; Pinhead 🚀; Gremlini 🚀

### K1304_02 – Navedi filmski serijal s najmanje tri nastavka.
Granice: Ime cijelog serijala (ne pojedinačnog filma); serijal mora imati najmanje tri filma; ne vrijede pojedinačni filmovi bez nastavaka.
Odgovori: Harry Potter; Gospodar prstenova; Ratovi zvijezda; James Bond; Indiana Jones; Jurassic Park; Terminator; Matrix; Brzi i žestoki; Misija nemoguća; Rocky; Pirati s Kariba; Shrek; Doba leda; Madagaskar; Umri muški; Smrtonosno oružje; Rambo; Transformers; Muškarci u crnom; Vrisak; Noć vještica; Ružičasti panter 🚀; Austin Powers 🚀

### K1305_02 – Name komičara ili humorista iz zemalja regije koji je poznat po komediji na sceni, na televiziji ili u filmu.
Granice: Samo ljudi čija je poznatost prvenstveno vezana uz komediju i humor; ne broje se dramski glumci bez komične uloge u javnosti.
Sumnjivo: malo odgovora (7)
Odgovori: Branislav Lečić; Nikola Kojo; Pavle Vujisić 🚀; Mija Aleksić 🚀; Paško Vukasović; Ivo Gregurević; Radoš Bajić

### K1306_01 – Navedi dječju seriju ili crtić iz djetinjstva koji su se gledali u bivšoj Jugoslaviji.
Granice: Naslovi serija i crtića namijenjenih djeci, iz bilo kojeg desetljeća i zemlje; ne računaju se filmovi, pojedinačne epizode ni stripovi.
Sumnjivo: malo odgovora (9)
Odgovori: Tom i Jerry; Smurfovi; Heidi; Nindža kornjače; Looney Tunes; Ježeva kućica; Pokemoni; Pipi Duga Čarapa 🚀; Mala sirena 🚀

### K1306_02 – Navedi stranu seriju s platforme za streaming koju se gledalo u bivšoj Jugoslaviji.
Granice: Strane serije (ne domaće ni regionalne) s prvom emisijom u posljednjih 15 godina, najčešće na Netflixu, HBO-u, Disney+ ili Amazon Prime Videu; ne računaju se filmovi.
Odgovori: Igra lignjom; Kuća od papira; Stranger Things; Igra prijestolja; Kruna; Vještac; Wednesday; Bridgerton; Emily u Parizu; Peaky Blinders; Narcos; Seks edukacija; Mandalorijan; Ozark; Dark; Kuća zmaja; Ted Lasso 🚀; Lupin 🚀

### K1401_01 – Navedi njemačku, austrijsku ili švicarsku solo pjevačicu koja je bila poznata i u bivšoj Jugoslaviji.
Granice: Samo solo pjevačice iz Njemačke, Austrije ili Švicarske, čiji su hitovi ili nastupi bili poznati u barem nekoliko zemalja bivše Jugoslavije. Ne računaju se bendovi, muški pjevači ni pjevačice iz drugih zemalja.
Sumnjivo: malo odgovora (8)
Odgovori: Nicole; Nena; Sandra 🚀; Helene Fischer; Nina Hagen 🚀; Gitte Haenning; Marianne Rosenberg; Katja Ebstein

### K1402_01 – Navedi instrumentalista iz bivše Jugoslavije (violinist, pijanist, gitarist i sl.) koji je poznat u svijetu.
Granice: Samo glazbenici koji sami sviraju instrument. Ne računaju se pjevači bez instrumenta, dirigenti ni skladatelji koji javno ne sviraju.
Sumnjivo: malo odgovora (8)
Odgovori: Ivo Pogorelić; Stjepan Hauser 🚀; Luka Šulić; Ana Vidović; Momčilo Bajagić; Gordan Nikolić; Vlatko Stefanovski; Dubravka Tomšič Srebotnjak 🚀

### K1403_01 – Navedi ples koji je bio poznat u cijeloj bivšoj Jugoslaviji.
Granice: Plesovi s plesnjaka, narodni, klupski i scenski plesovi; ne glazbeni žanrovi ni plesni pokreti bez naziva.
Odgovori: kolo; valcer; tango; foxtrot; rock and roll; twist; cha-cha-cha; rumba; samba; polka; makarena; mambo; salsa; disco; breakdance; zumba; lambada; polonez; menuet; čardaš; oro; čoček 🚀; bugi-vugi 🚀; gangnam style

### K1404_01 – Navedi vrstu cirkuskog ili uličnog izvođača koju možeš vidjeti na prostoru bivše Jugoslavije.
Granice: Samo vrste izvođača iz cirkusa, varijeteta ili ulične zabave, ne glazbenici, pjevači ni imena pojedinih cirkusa ili umjetnika.
Odgovori: žongler; klaun; akrobat; pantomimičar; gutač vatre; mađioničar; hodač na štulama; hodač po žici; živi kip; krotitelj zvijeri; trbuhozborac 🚀; progutač mačeva 🚀; kontorzionist; cirkuski jahač

### K1405_01 – Navedi operu koja je poznata na prostoru bivše Jugoslavije.
Granice: Samo naziv cijele opere (ne balet, ne operete, ne skladatelj, ne pojedina arija ili pjesma); opere bilo koje zemlje, ako su poznate u regiji.
Odgovori: Carmen; La Traviata; Aida; Nabucco; Rigoletto; Tosca; Madama Butterfly; Don Giovanni; Figarov pir; Čarobna frula; Seviljski brijač; Eugen Onjegin; Turandot; Cavalleria rusticana; Pagliacci; Lucia di Lammermoor; Ero s onoga svijeta 🚀; Nikola Šubić Zrinjski; Koštana 🚀; Faust; Hansel i Gretel; Prodana nevjesta; Boris Godunov; Lohengrin; Tannhäuser; Rusalka; Orfej i Euridika; Porgy and Bess

### K1501_01 – Navedi slikara čija se djela obrađuju na satu likovne kulture ili povijesti umjetnosti.
Granice: Samo slikari (ne kipari ni arhitekti), bilo koje epohe i narodnosti; ne računaju se ilustratori ni fotografi.
Odgovori: Leonardo da Vinci; Vincent van Gogh; Pablo Picasso; Claude Monet; Rembrandt van Rijn; Salvador Dalí; Vlaho Bukovac; Paja Jovanović; Ivan Generalić 🚀; Sava Šumanović 🚀; Johannes Vermeer; Gustav Klimt; Edvard Munch; Frida Kahlo; Raffaello Sanzio; Sandro Botticelli; Francisco Goya; Pierre-Auguste Renoir; Andy Warhol; Edgar Degas; Paul Cézanne; Paul Gauguin; Henri Matisse; Wassily Kandinsky; Piet Mondrian; Hieronymus Bosch; Pieter Bruegel Stariji; Albrecht Dürer; Caravaggio; Peter Paul Rubens; Diego Velázquez; Katsushika Hokusai; Edouard Manet; Ivana Kobilca; Ivan Grohar; Rihard Jakopič; Nadežda Petrović; Uroš Predić; Miroslav Kraljević; Krsto Hegedušić; Eugène Delacroix; Jacques-Louis David; Milena Pavlović-Barili