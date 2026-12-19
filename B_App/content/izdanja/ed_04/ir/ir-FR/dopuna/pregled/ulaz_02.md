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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1804_01 – Cite un attaquant qui a marqué au moins un but pour l'équipe nationale d'un pays voisin de la France ou de la Suisse.
Granice: Seuls les attaquants (avant-centre, ailier, deuxième attaquant) comptent, avec au moins un but en sélection de l'Allemagne, de l'Italie, de l'Espagne, de la Belgique, de l'Autriche, du Luxembourg, du Liechtenstein ou de l'Andorre ; les buts en club, les matchs sans but et les joueurs de milieu ou défenseurs ne comptent pas.
Odgovori: Roberto Baggio; Alessandro Del Piero; Paolo Rossi; Gigi Riva; Christian Vieri; Filippo Inzaghi; Luca Toni; Giuseppe Meazza; Sandro Mazzola; Silvio Piola; Gerd Müller; Miroslav Klose; Jürgen Klinsmann; Karl-Heinz Rummenigge; Rudi Völler; Uwe Seeler; Mario Gomez; Fernando Torres; David Villa; Raúl; Emilio Butragueño; Fernando Morientes; Telmo Zarra 🚀; Romelu Lukaku; Christian Benteke; Paul Van Himst; Hans Krankl; Toni Polster; Matthias Sindelar 🚀

### D1901_01 – Cite un médaillé olympique qui a représenté la France, la Suisse ou Monaco.
Granice: Athlète ayant remporté au moins une médaille aux Jeux olympiques (été ou hiver, tous sports, toutes époques) pour la France, la Suisse ou Monaco; le nom de famille suffit.
Odgovori: Teddy Riner; Marie-José Pérec; Laure Manaudou; Florent Manaudou; Renaud Lavillenie; Martin Fourcade; Laura Flessel; Jean-Claude Killy; Roger Federer; Dario Cologna; Yannick Agnel; Guy Drut; Alain Mimoun 🚀; Stan Wawrinka 🚀; Dominique Gisin

### D1903_01 – Cite une marque de vêtements ou d'équipements de sport connue en France, en Suisse et à Monaco.
Granice: Compte uniquement une marque réelle de vêtements ou d'équipements de sport ; ne comptent ni les magasins, ni les clubs, ni les fédérations.
Odgovori: Nike; Adidas; Puma; Asics; Under Armour; Reebok; New Balance; Salomon; Lotto; Kappa; Mizuno; Head; Babolat; Wilson; Rossignol; Fila; Diadora; Le Coq Sportif; Champion; Hummel; Millet; On; Scott 🚀; Odlo 🚀; Columbia; The North Face; Patagonia; Quechua; Kipsta; Joma; Umbro; Macron; Errea; Erima; Jako; Uhlsport; Hoka; Ellesse; Helly Hansen; Craft

### D1904_01 – Cite un type de lieu où l'on peut aller nager.
Granice: Compte uniquement une catégorie de lieu où l'on peut se baigner dans la région (CH, FR, MC), pas un nom propre de piscine, plage ou lac, ni un objet.
Odgovori: piscine; plage; lac; mer; rivière; fleuve 🚀; étang; océan; lido; calanque; gravière 🚀

### D1905_01 – Cite un sport d'équipe qui se joue avec un ballon ou une balle.
Granice: Compte tout sport collectif pratiqué par équipes avec un ballon ou une balle, organisé en compétition ou en loisir ; ne comptent pas les sports individuels, les sports de raquette ou de crosse, ni la pétanque et les autres jeux de boules.
Sumnjivo: preklapanje 0.36
Odgovori: Football; Rugby; Basketball; Handball; Volley-ball; Football américain; Rugby à XIII; Futsal; Water-polo; Beach-volley; Football gaélique; Balle au prisonnier 🚀; Korfball 🚀; Netball

### D2103_01 – Cite un champignon sauvage qui pousse en forêt et qui est toxique ou mortel pour l'homme.
Granice: Champignon sauvage de forêt, toxique ou mortel pour l'homme ; les champignons comestibles ou cultivés ne comptent pas.
Sumnjivo: malo odgovora (9)
Odgovori: Amanite phalloïde; Fausse oronge; Amanite panthère; Amanite vireuse 🚀; Amanite printanière; Bolet Satan; Galère marginée 🚀; Cortinaire orellan; Entolome livide