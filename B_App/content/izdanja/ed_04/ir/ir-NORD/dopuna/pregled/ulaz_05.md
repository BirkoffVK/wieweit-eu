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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D2404_01 – Nämn ett tecken eller en bokstav med egen tangent på ett tangentbord i Norden eller Baltikum.
Granice: Räknas: tecken och bokstäver med egen tangent, t.ex. skiljetecken, symboler och nationella bokstäver. Räknas inte: funktionstangenter som Enter, Shift, Tab och piltangenter.
Sumnjivo: malo odgovora (9)
Odgovori: +; Å; Ö; Æ; Ø; #; _; Š 🚀; Ž 🚀

### D2405_01 – Nämn ett språk som talas i Norden eller Baltikum och inte tillhör de indoeuropeiska språken.
Granice: Språk som talas av folk i regionen, även minoritetsspråk, och som tillhör en annan språkfamilj än de indoeuropeiska språken. Dialekter och varieteter räknas inte som egna språk, men närbesläktade språk räknas var för sig.
Sumnjivo: preklapanje 0.38
Odgovori: finska; estniska; samiska; nordsamiska; sydsamiska; lulesamiska; meänkieli 🚀; karelska; kvänska; livonska 🚀; võro; setu; votiska

### D2406_01 – Nämn djur som spelar huvudrollen i fabler från Norden och Baltikum.
Granice: Räknas djur som förekommer i fabler med en moral, oavsett om fabeln är skriven i Norden, Baltikum eller är en allmän Aesopisk fabel som berättas där; inte människor, mytiska väsen eller djur som bara förekommer i andra sammanhang.
Sumnjivo: preklapanje 0.37
Odgovori: Räv; Varg; Björn; Hare; Myra; Gräshoppa; Mus; Lejon; Kråka; Åsna; Uggla; Lamm; Hund; Sköldpadda 🚀; Tupp 🚀; Get; Oxe; Häst; Hjort