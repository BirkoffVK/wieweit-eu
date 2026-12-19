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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D2103_01 – Navedi gljivu koja raste divlje u šumi i nije jestiva.
Granice: Računaju se gljive koje rastu divlje u šumi i koje su otrovne ili se ne smiju jesti; jestive gljive se ne računaju.
Sumnjivo: malo odgovora (5)
Odgovori: Mušnica; Zelena pupavka; Bijela pupavka; Sotonov vrganj 🚀; Lažna lisičarka 🚀

### D2105_01 – Navedi mahunarku ili uljaricu čije se sjeme ili zrno uzgaja za hranu ili ulje.
Granice: Vrijedi biljka čije se mahune, zrna ili sjemenke u ovoj regiji uzgajaju za hranu ili ulje; žitarice se ne broje, a začinske biljke također ne.
Sumnjivo: malo odgovora (9)
Odgovori: grah; leća; grašak; suncokret; soja; slanutak; bob; lan 🚀; uljana repica 🚀

### D2303_01 – Navedi službene dokumente, isprave i dozvole koje izdaju državna tijela, općine, upravne ili sudske institucije u zemljama bivše Jugoslavije.
Granice: Ubrajaju se dokumenti i dozvole koje izdaje neko državno tijelo ili javna ustanova; ne ubrajaju se diplome, ugovori među privatnim osobama, registarske tablice ni pojmovi koji nisu dokumenti.
Odgovori: Osobna iskaznica; Putovnica; Vozačka dozvola; Rodni list; Vjenčani list; Smrtovnica; Uvjerenje o nekažnjavanju; Saobraćajna dozvola; Viza; Boravišna dozvola; Radna dozvola; Radna knjižica; Zdravstvena iskaznica; Potvrda o prebivalištu; Posjedovni list 🚀; Građevinska dozvola; Izvadak iz sudskog registra; Oružni list 🚀; Obrtnica