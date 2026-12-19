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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D32404_01 – Nämn ett typsnitt eller en typsnittsklass.
Granice: Namn på ett enskilt typsnitt (t.ex. Arial) eller en typsnittsklass (t.ex. antikva, grotesk); inte program, operativsystem eller filformat.
Odgovori: Arial; Times New Roman; Helvetica; Calibri; Verdana; Comic Sans; Georgia; Garamond; Futura; Courier New; Tahoma; Segoe UI; Roboto; Impact; Baskerville; Cambria; Palatino; Bodoni; Didot; Frutiger; Univers; Gill Sans; Franklin Gothic; Open Sans; Consolas; Papyrus 🚀; Wingdings 🚀; Antikva; Grotesk; Skrivstil; Fast bredd; Egyptienne; Fraktur

### D32405_01 – Nämn ett språk med ursprung i Asien, Afrika eller Amerika som många i Norden eller Baltikum känner till.
Granice: Språk som har sitt ursprung utanför Europa och som talas av många människor; europeiska språk som spanska, portugisiska och ryska räknas inte, inte heller små lokala språk.
Odgovori: Arabiska; Kinesiska; Japanska; Hindi; Koreanska; Hebreiska; Thailändska; Vietnamesiska; Persiska; Indonesiska; Swahili; Tagalog; Amhariska; Yoruba; Quechua 🚀; Hausa 🚀

### D32406_01 – Nämn bröllopsseder, steg eller föremål som är traditionella vid bröllop i Norden eller Baltikum.
Granice: Räknas seder, steg eller föremål som är en traditionell del av bröllop i minst ett land i regionen. Moderna påfund och allmänna saker utan särskild bröllopstradition räknas inte.
Sumnjivo: preklapanje 0.30
Odgovori: Vigselringar; Brudslöja; Brudbukett; Brudvals; Bunad; Brudkrona; Bröllopstårta; Skåltal; Morgongåva 🚀; Brudrov 🚀

### D30206_01 – Nämn ett land i Norden eller Baltikum som har en gemensam landgräns med ett annat land i regionen.
Granice: Räknas land som delar en landgräns över land med ett annat land i Norden eller Baltikum. Öar, havsgränser och grannar utanför regionen räknas inte.
Sumnjivo: kratak popis (6), preklapanje 0.50 sa D1901_01 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Sverige 🚀; Norge; Finland; Estland; Lettland 🚀; Litauen

### D31306_01 – Nämn en tv-serie som utspelar sig på en arbetsplats eller i en skola och som har visats i tv i något land i Norden eller Baltikum.
Granice: Serien ska huvudsakligen utspela sig på sjukhus, skola, kontor, polisstation eller restaurang och ha visats i tv i minst ett av länderna i regionen; filmer räknas inte.
Sumnjivo: kratak popis (7), preklapanje 0.71 sa 13.06.175 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Beck; Wallander; Broen; Forbrydelsen; Skam; Riget 🚀; Rejseholdet 🚀