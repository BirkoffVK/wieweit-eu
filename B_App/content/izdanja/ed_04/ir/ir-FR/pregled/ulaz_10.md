# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "France and Monaco" (countries: CH, FR, MC). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Français.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_10.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2404_01 – Cite un émoji ou un émoticône couramment utilisé en France ou à Monaco.
Granice: Nom usuel d'un type connu d'émoji ou d'émoticône (ex. smiley, cœur). Pas un signe de ponctuation seul, pas un mot ni une phrase.
Odgovori: Smiley; Cœur; Pouce levé; Visage riant aux larmes; Clin d'œil; Visage qui pleure; Pouce baissé; Visage aux yeux en cœur; Visage qui réfléchit; Grand sourire; Visage avec la langue tirée; Visage avec lunettes de soleil; Visage en colère; Applaudissements; Mains jointes; Étoile; Feu; Fusée 🚀; Crotte 🚀; Facepalm; Haussement d'épaules; Fantôme; Pizza; Chat

### K2405_01 – Cite une langue étrangère que les élèves apprennent à l'école en France ou à Monaco comme deuxième langue.
Granice: Langues vivantes étudiées comme langue seconde à l'école ; ni langue maternelle, ni langue régionale, ni langue ancienne comme le latin.
Odgovori: anglais; espagnol; allemand; italien; arabe; chinois; portugais; russe; japonais; néerlandais; polonais; grec moderne; turc 🚀; coréen 🚀

### K2406_01 – Name une superstition ou un objet porte-bonheur en France, en Suisse ou à Monaco.
Granice: Croyances et objets liés à la chance ou à la malchance ; pas de religion ni de fêtes en elles-mêmes.
Odgovori: Trèfle à quatre feuilles; Fer à cheval; Chat noir; Miroir brisé; Passer sous une échelle; Renverser le sel; Vendredi 13; Toucher du bois; Croiser les doigts; Muguet le 1er mai; Ouvrir un parapluie à l'intérieur; Pied de lapin; Ramoneur; Cochon porte-bonheur; Main de Fatma; Trois sur une allumette 🚀; Pain posé à l'envers 🚀; Gui; Coccinelle; Croiser les couteaux