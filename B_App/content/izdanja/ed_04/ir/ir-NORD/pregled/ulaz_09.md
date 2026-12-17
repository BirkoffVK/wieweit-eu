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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2305_02 – Name ett föremål som hittats vid arkeologiska utgrävningar i Norden eller Baltikum.
Granice: Vanliga fynd från utgrävningar i Norden eller Baltikum, till exempel redskap, vapen, smycken, mynt och keramik; inte byggnader, gravar som helhet eller enskilda människoben.
Odgovori: Svärd; Krukskärvor; Stenyxa; Bronsyxa; Brosch; Silvermynt; Kniv; Pilspets; Spjutspets; Glaspärlor; Kam; Thors hammare; Bärnsten 🚀; Flintyxa; Sköldbuckla; Skära; Dirhamer 🚀; Romerskt glas

### K2306_01 – Nämn en leksak, ett spel eller en barnmodetrend som var populär bland barn i flera länder i Norden eller Baltikum sedan 1960.
Granice: Leksaker, lekar, spel och modefenomen för barn. Måste ha nått flera länder i regionen. Inte sportgrenar, tv-program eller böcker.
Odgovori: Lego; Rubiks kub; Barbie; Playmobil; Yo-yo; Hula hoop; Tamagotchi; Pokémonkort; Fidget spinner; Furby; Hama-pärlor; Mölkky 🚀; Trolldockor 🚀

### K2306_02 – Nämn en social rörelse, reform eller kulturell förändring som spridit sig till flera länder i Norden eller Baltikum sedan 1945.
Granice: Namngivna rörelser, reformer eller kulturskiften. Måste ha nått flera länder i regionen. Inte enskilda lagar i ett enda land och inte politiska partier.
Odgovori: Kvinnorörelsen; Miljörörelsen; Fredsrörelsen; Studentrevolten 1968; Hippierörelsen; Baltiska vägen; HBT-rörelsen; Antikärnkraftsrörelsen 🚀; Sångrevolutionen 🚀; Sexuella revolutionen; Punkrörelsen; Ekologisk livsstil

### K2401_01 – Name science fiction- eller fantasyförfattare
Granice: Författare som skrivit science fiction eller fantasy, från vilket land och vilken tid som helst.
Odgovori: J.R.R. Tolkien; J.K. Rowling; George R.R. Martin; C.S. Lewis; Lewis Carroll; H.G. Wells; Jules Verne; Mary Shelley; Isaac Asimov; Ray Bradbury; Terry Pratchett; Douglas Adams 🚀; Michael Ende 🚀; Astrid Lindgren; Arthur C. Clarke; Philip K. Dick; Frank Herbert; Ursula K. Le Guin; Stanisław Lem; Robert A. Heinlein; Kurt Vonnegut; Neil Gaiman; Philip Pullman; Andrzej Sapkowski; Brandon Sanderson; Anne McCaffrey; Margaret Atwood; William Gibson; Octavia Butler; Liu Cixin

### K2401_02 – Name kända poeter
Granice: Poeter från vilket land och vilken tid som helst, levande eller döda; författare som bara skrivit prosa eller dramer räknas inte.
Odgovori: Homeros; Dante Alighieri; William Shakespeare; Johann Wolfgang von Goethe; Friedrich Schiller; Edgar Allan Poe; Heinrich Heine; Rainer Maria Rilke; Pablo Neruda; Federico García Lorca; Walt Whitman; Emily Dickinson; Lord Byron; John Keats; Robert Burns; Charles Baudelaire; Arthur Rimbaud; Aleksandr Pusjkin; Matsuo Bashō; Rumi; Omar Khayyám; Vergilius; Ovidius; Wisława Szymborska; Anna Achmatova; Tomas Tranströmer; Esaias Tegnér; Karin Boye; Johan Ludvig Runeberg; Edith Södergran; Henrik Wergeland; Jónas Hallgrímsson; Lydia Koidula; Rainis; Maironis; Eino Leino; Hafez; Sappho; Edward Lear 🚀; Ogden Nash 🚀

### K2402_01 – Name en tidning eller tidskrift som är välkänd i flera länder i Norden eller Baltikum.
Granice: Tryckta eller digitala nyhetstidningar och tidskrifter med titel. Inte TV-kanaler, radio, enskilda journalister eller tidningar som bara är kända i ett enda land.
Odgovori: Aftenposten; Aftonbladet; Expressen; Dagens Nyheter; Svenska Dagbladet; Helsingin Sanomat; Jyllands-Posten; Politiken; Ekstra Bladet; VG; Dagbladet; Postimees; Ilta-Sanomat; Morgunblaðið 🚀; Metro; Donald Duck & Co 🚀; Delfi; Lietuvos rytas; Latvijas Avīze

### K2402_02 – Name en regional dialekt eller ett minoritetsspråk som talas i Norden eller Baltikum.
Granice: Namngivna språk eller dialekter som talas av en region eller minoritet i ett av länderna. Inte nationalspråken, inte hela språkfamiljer (t.ex. "finsk-ugriska") och inte enskilda ord.
Odgovori: Samiska; Skånska; Dalmål; Finlandssvenska 🚀; Meänkieli; Romani; Jiddisch; Estniska Võro; Latgaliska; Samogitiska; Kvänska; Gutniska; Jyske; Sønderjysk; Bornholmska; Seto; Trøndersk; Lulesamiska; Liviska 🚀

### K2403_01 – Name en bok som har blivit film
Granice: Boktiteln på en roman, barnbok eller bokserie som har filmatiserats; bara boktiteln, inte filmtiteln, och inte filmer som inte bygger på en bok.
Odgovori: Ringenes herre; Harry Potter; Män som hatar kvinnor; En man som heter Ove; Hundraåringen som smet från notan 🚀; Mio, min Mio; Ronja Rövardotter; Bröderna Lejonhjärta; Emil i Lönneberga; Utvandrarna; Nils Holgerssons underbara resa; Populärmusik från Vittula; Tuntematon sotilas; Snømannen; Frøken Smillas fornemmelse for sne; Sult 🚀

### K2403_02 – Name en typ av bok eller tryckt publikation
Granice: Ett slag av bok eller tryckt skrift (form eller genre), inte en enskild titel; språk och land spelar ingen roll.
Odgovori: Atlas; Kokbok; Lexikon; Ordbok; Serietidning; Tidning; Tidskrift; Dagbok; Bilderbok; Deckare; Lärobok; Pocketbok; Reseguide; Handbok; Sångbok 🚀; Almanacka; Årsbok; Ljudbok; Telefonkatalog 🚀

### K2404_01 – Nämn skrivdon eller material som används för att skriva eller rita.
Granice: Föremål för att skriva eller rita på papper eller tavla. Inte papper, skrivmaskin eller dator.
Sumnjivo: preklapanje 0.31
Odgovori: Blyertspenna; Kulspetspenna; Bläckpenna; Färgpenna; Tuschpenna; Märkpenna; Vaxkrita; Tavelkrita; Pensel; Gåspenna 🚀; Griffel 🚀; Kol; Pastellkrita

### K2404_02 – Nämn en känd emoji eller emoticon, till exempel en ansiktstyp eller symbol.
Granice: Namn på en emoji (bild) eller emoticon (textsymbol). Inte hela meningar, flera emoji i kombination eller vanliga tecken i text.
Odgovori: Smiley; Tumme upp; Hjärta; Tumme ner; Skrattande ansikte med tårar; Ledsen smiley; Blinkande ansikte 🚀; Eld; Raket; Enhörning; Ansikte med solglasögon; Ansikte med tungan ute; Bajs 🚀

### K2406_01 – Name en gud, hjälte eller annan mytisk gestalt från mytologi, folktro eller sagor.
Granice: Gäller alla kulturer och alla språk; gestalten ska vara känd i Norden eller Baltikum. Inte vidskepelse, objekt eller platser.
Sumnjivo: preklapanje 0.36
Odgovori: Oden; Tor; Loke; Freja; Balder; Frej; Heimdall; Njord; Tyr; Hel; Sif; Idun; Zeus; Poseidon; Athena; Apollon; Afrodite; Hermes; Herkules; Odysseus; Achilles; Perseus; Medusa; Beowulf; Sigurd; Väinämöinen; Ilmarinen; Lemminkäinen 🚀; Vanemuine 🚀; Perkunas; Laima; Taara

### K2406_02 – Name en vidskepelse, ett lyckobringande föremål eller ett tecken på lycka eller otur från Norden eller Baltikum.
Granice: Tro, sed, ritual eller föremål som anses ge lycka eller otur; inte religiösa gestalter och inte bara ett enda lands seder.
Odgovori: Fyrklöver; Hästsko; Svart katt; Knacka i trä; Hålla tummarna; Gå under en stege; Fredag den trettonde; Skorstensfejare; Spegel som går sönder; Salt som spills; Gökens rop 🚀; Midsommarblommor under kudden 🚀