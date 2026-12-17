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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2405_01 – Navedi europski jezik iz kojeg potječe mnogo međunarodnih riječi, poput taksija, pizze ili hotela.
Granice: Jezik mora biti europski i iz njega mora potjecati više međunarodnih riječi koje se koriste u više jezika; ne računaju se pojedinačne riječi, jezici koji su samo posredovali riječi i neeuropski izvori (npr. arapski, perzijski).
Odgovori: Engleski; Talijanski; Francuski; Njemački; Latinski; Grčki; Španjolski; Ruski; Nizozemski 🚀; Portugalski; Mađarski; Turski 🚀

### K2406_01 – Name praznovjerje, amulet ili predmet koji se vezuje uz sreću ili nesreću
Granice: Narodna vjerovanja i predmeti sreće iz regije; ne ubrajaju se vjerski obredi ni opće poslovice.
Odgovori: Crna mačka; Potkova; Razbijeno ogledalo; Četiri lista djeteline; Broj 13; Kucanje u drvo; Prosuta sol; Nazar; Crveni konac; Fatimina ruka; Svrbljiva dlan 🚀; Pljunuti preko ramena 🚀; Sova

### K2406_02 – Name tradicionalni običaj ili predmet s vjenčanja
Granice: Tradicijski običaji, obredi i predmeti vezani uz vjenčanje u regiji; ne ubrajaju se zakonski postupci ni suvremene modne sitnice.
Sumnjivo: malo odgovora (9)
Odgovori: Vjenčani prsten; Nevjestin veo; Nošenje preko praga; Bacanje riže; Pogača; Kolo; Pucanje u zrak; Kićenje mlade novcem 🚀; Otkup mlade 🚀