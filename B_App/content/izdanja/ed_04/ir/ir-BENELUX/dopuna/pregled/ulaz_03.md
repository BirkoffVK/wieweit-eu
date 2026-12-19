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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\dopuna\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D2106_01 – Noem een bes die in het wild in bossen, heide, veen of duinen groeit.
Granice: Alleen bessen van planten die van nature in Nederland, België of Luxemburg in het wild groeien; geen gekweekte vruchten uit de supermarkt en geen vruchten van bomen als appel of peer.
Sumnjivo: preklapanje 0.38
Odgovori: Bosbes; Framboos; Braam; Lijsterbes; Vlierbes; Aalbes; Hondsroos; Sleedoorn; Kornoelje; Gelderse roos; Kruisbes; Duindoorn 🚀; Veenbes 🚀

### D2301_01 – Noem een adellijke of koninklijke titel die in België, Luxemburg of Nederland gebruikt wordt.
Granice: Telt: titels van vorsten en adel die in minstens één van de drie landen gebruikt worden. Telt niet: persoonsnamen, functies zoals minister of burgemeester, en titels die in het Benelux-gebied niet voorkomen.
Odgovori: Koning; Prins; Groothertog; Hertog; Graaf; Burggraaf 🚀; Baron; Vrijheer; Markies; Jonkheer 🚀; Ridder; Vorst

### D2306_01 – Noem een apparaat of technologie die sinds 1945 het dagelijks leven in huishoudens in België, Luxemburg en Nederland sterk heeft veranderd.
Granice: Alleen apparaten en technieken die in woningen gebruikt worden; geen auto's, geen apparaten die alleen in fabrieken of kantoren staan, en geen medische apparatuur.
Sumnjivo: preklapanje 0.38
Odgovori: Televisie; Koelkast; Wasmachine; Vaatwasser; Magnetron; Stofzuiger; Mobiele telefoon; Computer; Videorecorder; Cd-speler; Dvd-speler; Cassettedeck 🚀; Vriezer; Wasdroger; Wifi-router; Senseo 🚀