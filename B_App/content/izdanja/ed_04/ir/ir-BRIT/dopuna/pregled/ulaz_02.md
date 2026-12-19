# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "British Isles" (countries: GB, IE). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: English.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D2302_01 – Name a historical weapon or piece of armour used in Great Britain or Ireland in past centuries.
Granice: Any weapon or protective gear used in Britain or Ireland before about 1900 counts; modern military equipment and 20th-century weapons do not count.
Odgovori: Longbow; Bow; Crossbow; Sword; Broadsword; Longsword; Claymore; Sabre; Rapier; Smallsword; Cutlass; Dagger; Dirk; Sgian dubh; Seax; Ballock dagger 🚀; Spear; Pike; Halberd; Glaive; Bill; Poleaxe; Battle axe; Danish axe; Mace; Flail; Morning star; Lance; Javelin; Sling; Pilum; Gladius; Musket; Matchlock; Flintlock; Arquebus; Blunderbuss; Pistol; Carbine; Rifle; Cannon; Congreve rocket 🚀; Trebuchet; Ballista; Shield; Buckler; Targe; Kite shield; Tower shield; Helmet; Great helm; Bascinet; Sallet; Kettle hat; Chainmail; Hauberk; Brigandine; Gambeson; Plate armour; Breastplate; Cuirass; Gauntlet; Greave; Gorget; Lorica segmentata

### D2303_01 – Name an official document or permit that a government authority issues in the UK or Ireland.
Granice: Counts: documents or permits issued by a public authority to a person, vehicle, business or property, current or historical. Does not count: private contracts, tickets, receipts, school or university certificates, and the authorities themselves.
Odgovori: Passport; Driving licence; Birth certificate; Marriage certificate; Death certificate; Visa; Residence permit; Work permit; Vehicle registration certificate; Pilot's licence; Planning permission; Rod licence; Firearm certificate; Certificate of naturalisation; Taxi licence; Premises licence; Tax disc 🚀; Ration book 🚀

### D2305_01 – Name a god or goddess of an ancient mythology.
Granice: Any deity worshipped in an ancient culture (Greek, Roman, Norse, Celtic, Egyptian, Mesopotamian, Mesoamerican etc.); not heroes, monsters, saints or gods from modern fiction.
Odgovori: Zeus; Hera; Poseidon; Athena; Apollo; Artemis; Aphrodite; Ares; Hermes; Hephaestus; Demeter; Dionysus; Hades; Persephone; Hestia; Eros; Nike; Pan; Gaia; Helios; Selene; Hecate; Cronus; Rhea; Jupiter; Juno; Neptune; Minerva; Mars; Venus; Mercury; Vulcan; Ceres; Diana; Vesta; Bacchus; Pluto; Cupid; Saturn; Janus 🚀; Fortuna; Odin; Thor; Frigg; Freya; Loki; Baldur; Tyr 🚀; Freyr; Njord; Heimdall; Idun; Hel; Skadi; Sif; Ra; Osiris; Isis; Horus; Anubis; Set; Thoth; Ptah; Amun; Hathor; Bastet; Sekhmet; Ma'at; Nut; Geb; Shu; Tefnut; Nephthys; Sobek; Khnum; Aten; Khonsu; Bes; Enlil; Anu; Inanna; Marduk; Enki; Shamash; Nergal; Ereshkigal; Tammuz; Lugh; Dagda; Brigid; Morrigan; Danu; Nuada; Ogma; Cernunnos; Epona; Belenus; Taranis; Quetzalcoatl; Tlaloc; Huitzilopochtli; Chac

### D2306_01 – Name a pop or rock band or artist that was popular in Britain or Ireland after 1960
Granice: Any pop, rock or related band or solo artist whose music was popular in Britain or Ireland after 1960, known across several countries of the region; no classical musicians and no single members or producers only
Odgovori: The Beatles; The Rolling Stones; The Who; Led Zeppelin; Pink Floyd; Queen; Black Sabbath; Deep Purple; Genesis; Yes; Dire Straits; The Kinks; The Animals; The Hollies; The Small Faces; Cream; Jethro Tull; Roxy Music; T. Rex; Slade; The Sweet; Status Quo; Bay City Rollers 🚀; Bucks Fizz 🚀; David Bowie; Elton John; Rod Stewart; Cliff Richard; Sex Pistols; The Clash; The Jam; The Specials; The Cure; The Smiths; Joy Division; New Order; Depeche Mode; Duran Duran; Spandau Ballet; Wham!; Culture Club; Eurythmics; Tears for Fears; The Police; Simple Minds; Iron Maiden; Def Leppard; Motörhead; Radiohead; Coldplay; Muse; Oasis; Blur; Pulp; Suede; The Verve; Gorillaz; Massive Attack; Portishead; The Prodigy; The Chemical Brothers; Stone Roses; Happy Mondays; Arctic Monkeys; Kaiser Chiefs; Franz Ferdinand; Kasabian; Keane; Snow Patrol; Stereophonics; Manic Street Preachers; Travis; Madness; Dexys Midnight Runners; Human League; Pet Shop Boys; Erasure; Take That; Spice Girls; One Direction; Little Mix; Girls Aloud; The Beatles' rival The Searchers; Westlife; Boyzone; Wet Wet Wet; The Proclaimers; Mumford & Sons; Adele; Amy Winehouse; Ed Sheeran; Robbie Williams; George Michael; Sting; Phil Collins; Elton John's partner Kiki Dee; Van Morrison; U2; The Cranberries; Sinéad O'Connor; Thin Lizzy; The Pogues; The Corrs; Boomtown Rats; The Undertones; Enya; Clannad; Westlife's Irish rival The Script; Hozier; Rory Gallagher; The Dubliners; Stiff Little Fingers