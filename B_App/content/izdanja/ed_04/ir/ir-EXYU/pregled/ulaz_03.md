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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0703_02 – Navedi zanat koji izrađuje, krpi ili ukrašava tkaninu, odjeću, pletivo, šešire ili tepihe.
Granice: Samo zanati koji rade s tkaninama, odjećom, pletivom, šeširima ili tepisima; ne vrijede trgovci tekstilom ni zanimanja u tvornicama.
Odgovori: krojač; tkalac; šivač; vezilja; pletilja; čipkarica; kožuhar; šeširdžija; tepihar; bojadžija 🚀; predilja 🚀; gajtandžija

### K0705_01 – Navedi način plaćanja ili novčanu uslugu koja se koristi u više zemalja bivše Jugoslavije.
Granice: Samo načini plaćanja ili usluge za upravljanje novcem (npr. gotovina, kartica, virman, online usluge). Ne zanimanja, ne same banke ni valute.
Odgovori: Gotovina; Platna kartica; Virman; Uplatnica; PayPal; Visa; Mastercard; Western Union 🚀; Revolut; Maestro; Ček 🚀; Apple Pay

### K0705_02 – Navedi poslovni dokument ili obrazac koji se koristi u firmama ili kod ljudi u cijeloj regiji.
Granice: Samo pisani dokumenti ili obrasci za poslovanje i novčane poslove (npr. račun, ugovor, potvrda). Ne zakoni, ne tvrtke ni digitalne aplikacije.
Odgovori: Račun; Ugovor; Predračun; Ponuda; Potvrda; Izvod; Punomoć; Narudžbenica; Otpremnica; Platni nalog; Specifikacija; Dostavnica; Zapisnik 🚀; Opomena 🚀; Priznanica

### K0706_02 – Navedi vrstu ili nastavak datoteke na računalu ili telefonu.
Granice: Ubrajaju se nastavci datoteka (npr. .pdf, .jpg) i vrste datoteka; ne ubrajaju se nazivi programa, mape ni sustava datoteka.
Odgovori: .pdf; .docx; .jpg; .png; .mp3; .mp4; .txt; .zip; .xlsx; .exe; .gif; .doc; .mov; .avi; .rar; .pptx; .bat 🚀; .ai 🚀

### K0801_01 – Name jela koja se peku u pećnici i poznata su u cijeloj bivšoj Jugoslaviji.
Granice: Samo gotova jela (slana ili slatka), ne pojedinačni sastojci; jelo mora biti pripremljeno pečenjem u pećnici.
Sumnjivo: preklapanje 0.31
Odgovori: Burek; Pizza; Musaka; Gibanica; Štrudla; Zeljanica; Sirnica; Krompiruša; Pečena janjetina; Pečena svinjetina; Pečeni krumpir; Tavče gravče 🚀; Štrukli 🚀

### K0801_02 – Name hrane i pića koje se mogu zagrijati ili kuhati u mikrovalnoj pećnici u cijeloj bivšoj Jugoslaviji.
Granice: Samo hrana i pića, ne kuhinjski predmeti i ne posude; mora se moći zagrijati ili pripremiti u mikrovalnoj pećnici.
Odgovori: Mlijeko; Kava; Čaj; Juha; Kokice 🚀; Jaje 🚀; Kaša; Palenta; Pasulj; Sarma; Ćevapi; Pljeskavica; Gulaš; Pire krumpir; Kroasan; Rižoto; Kukuruz; Smrznuto povrće; Čokolada

### K0802_01 – Navedi namirnicu koja se kuha ili krčka u vodi.
Granice: Samo jednostavne namirnice ili jela od jedne namirnice koja se kuhaju ili krčkaju u vodi; ne složeni recepti, juhe ni pečeno.
Odgovori: Jaje; Krumpir; Riža; Špageti; Makaroni; Grah; Leća; Njoki; Kukuruz; Mahune; Cvjetača; Kačamak 🚀; Ječam 🚀

### K0802_02 – Navedi namirnicu koju pripremaš u tavi.
Granice: Samo namirnice (ne cijela jela ni recepti) koje se obično prže ili peku u tavi; ne roštilj ni pećnica.
Odgovori: Jaje; Šnicla; Piletina; Krumpir; Palačinka; Tikvice 🚀; Patlidžan; Lignje; Slanina; Pljeskavica; Kačkavalj 🚀

### K0803_01 – Navedi povrće koje se često uzgaja u vrtu na području bivše Jugoslavije.
Granice: Samo jestivo povrće iz vrta; ne začinsko bilje (peršin, bosiljak, kopar) i ne voće.
Odgovori: rajčica; paprika; krastavac; krumpir; mrkva; luk; češnjak; kupus; kelj 🚀; cvekla; grah; grašak; tikvica; bundeva; salata; špinat; blitva; rotkvica; celer; poriluk; karfiol; brokula; patlidžan; bamija 🚀

### K0803_02 – Navedi voćku ili grm s jestivim plodovima koji se uzgaja u vrtu na području bivše Jugoslavije.
Granice: Samo biljke s jestivim plodovima (drveće, grmlje, vinova loza, jagoda); ne povrće, ne začinsko bilje i ne jednogodišnje biljke.
Odgovori: jabuka; kruška; šljiva; trešnja; višnja; breskva; marelica; orah; lješnjak; kesten; dud; dunja 🚀; smokva; kupina; malina; ribiz; borovnica; aronija 🚀; grožđe; jagoda

### K0804_01 – Name namještaj ili fiksni dio opreme kuhinje ili blagovaonice koji se nalazi u domovima na prostoru bivše Jugoslavije.
Granice: Samo namještaj i fiksni dijelovi kuhinje ili blagovaonice (stolovi, stolice, ormarići, sudoper, šarke); ne kuhinjski uređaji, posuđe, pribor ni tekstil.
Odgovori: Stol; Stolica; Kuhinjski ormarić; Kredenac; Vitrina; Sudoper; Polica; Radna ploča; Klupa; Ručka; Ugaona klupa 🚀; Šarka 🚀

### K0804_02 – Name dekorativni predmet koji se u domovima na prostoru bivše Jugoslavije vješa na zid ili stavlja kao ukras u prostoriju.
Granice: Samo dekorativni predmeti za ukrašavanje doma (slike, kilimi, ukrasni tanjiri, figurice); ne namještaj, svjetiljke, satovi ni ogledala, ne uporabni predmeti.
Odgovori: Slika; Kilim; Ikona; Figurica; Ukrasna vaza; Fotografija; Svijećnjak; Plakat 🚀; Ukrasni tanjir; Grafika; Vez 🚀

### K0805_01 – Name predmet koji se u kućanstvu baca u kantu za otpad ili reciklažu.
Granice: Samo konkretni predmeti koji se bacaju ili recikliraju; ne materijali (npr. plastika, papir), ne vrste otpada i ne mjesta odlaganja.
Odgovori: Staklena boca; Plastična boca; Limenka; Konzerva; Novine; Karton; Tetrapak; Baterija; Papirnata vrećica; Plastična vrećica; Staklenka; Pelene; Plastična čaša; Aluminijska folija; Plastični čep; Kutija za pizzu; Cigareta; Stari kišobran 🚀; Zubna četkica 🚀

### K0806_01 – Navedi sastojak koji se koristi za pečenje kolača u zemljama bivše Jugoslavije.
Granice: Samo namirnice, koje ulaze u tijesto ili krem za kolač; ne posuđe ni alati, ne gotovi kolači ni njihovi nazivi, ne robne marke.
Odgovori: Brašno; Šećer; Jaja; Maslac; Mlijeko; Ulje; Kvasac; Prašak za pecivo; Sol; Kakao; Čokolada; Orah; Limun; Jogurt; Lješnjak 🚀; Badem; Med; Kiselo vrhnje; Vrhnje za šlag; Mak; Džem; Suhe šljive; Rum; Skuta; Griz 🚀

### K0901_01 – Navedi hranu ili piće koje se tipično jede ili pije za doručak u zemljama bivše Jugoslavije.
Granice: Ne broje se sam kruh ni peciva kao vrste (njih pokriva drugo pitanje). Mora se tipično jesti ili piti za doručak, ne samo kao međuobrok.
Odgovori: Kajmak; Pekmez; Kačkavalj; Kajgana; Kuhano jaje; Turska kava; Čaj; Mlijeko; Jogurt; Med; Maslac; Ajvar; Čajna kobasica; Slanina; Sir; Pašteta; Žitne pahuljice; Rakija 🚀; Pršut 🚀

### K0901_02 – Navedi jelo koje se priprema tako da je kruh glavni sastojak, a ne samo vrsta kruha ili peciva.
Granice: Mora biti pripremljeno jelo ili užina s kruhom kao glavnim sastojkom. Ne broje se vrste kruha, peciva ni samo prilozi uz jelo.
Sumnjivo: malo odgovora (5)
Odgovori: Sendvič; Tost; Kruh u mlijeku 🚀; Kruhovi cmoki 🚀; Bruskete

### K0902_01 – Name dio goveđeg, svinjskog ili pilećeg mesa (rez) koji ima svoj naziv.
Granice: Samo nazivi dijelova i rezova mesa goveda, svinje ili peradi; ne kobasice, ne suhomesnati proizvodi, ne gotova jela.
Odgovori: file; pileća prsa; pileći batak; pileće krilo; kotlet; rebra; plećka; koljenica 🚀; slabina 🚀; buta; šnicla; biftek; ramstek; pečenica; karbonada; kare; lopatica; vrat; bedro; rebrca; trbušina

### K0903_01 – Navedi jelo ili grickalicu koje se kupuje na ulici, na štandu ili u brzoj prehrani.
Granice: Samo hrana koja se prodaje na štandovima, u pekarama za poneti ili u brzim restoranima; ne jela koja se kuhaju kod kuće.
Sumnjivo: preklapanje 0.36
Odgovori: ćevapi; burek; pljeskavica; kebab; pizza; pečeni kukuruz; sladoled; kokice 🚀; hot dog; zeljanica; kesten 🚀

### K0903_02 – Navedi jelo koje se jede za određeni blagdan ili proslavu.
Granice: Samo jela vezana uz blagdan ili slavlje (npr. Božić, Uskrs, Bajram, slava); ne obična svakodnevna jela, čak i ako se ponekad jedu na svečanostima.
Sumnjivo: preklapanje 0.45
Odgovori: sarma; česnica 🚀; fritule; povitica; baklava; pečenica 🚀; pinca; hurmašice; slavski kolač; tufahije; bakalar na bijelo

### K0905_01 – Name marku flaširane mineralne ili izvorske vode koja se prodaje na prostoru bivše Jugoslavije.
Granice: Samo nazivi marki flaširane vode; ne računaju se pojmovi kao „mineralna voda“ bez marke, gazirani sokovi ni pivo.
Sumnjivo: malo odgovora (8)
Odgovori: Jamnica; Radenska; Knjaz Miloš; Rogaška 🚀; Donat; Kiseljak; Cetinska; Pelister 🚀