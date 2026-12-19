# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Iberia" (countries: AD, ES, GI, PT). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Español.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1804_01 – Nombra un país que haya disputado al menos una fase final de la Copa del Mundo masculina de la FIFA.
Granice: Cuentan todas las selecciones nacionales que hayan jugado un Mundial masculino, de cualquier continente, también las ya desaparecidas. No cuentan los Mundiales femeninos, las eliminatorias ni los amistosos.
Sumnjivo: preklapanje 0.47
Odgovori: Brasil; Argentina; Alemania; Italia; Francia; España; Portugal; Inglaterra; Países Bajos; Uruguay; México; Estados Unidos; Japón; Bélgica; Suecia; Suiza; Croacia; Polonia; Hungría; Dinamarca; Rusia; Turquía; Marruecos; Nigeria; Camerún; Sudáfrica; Corea del Sur; Irán; Arabia Saudí; Australia; Canadá; Chile; Colombia; República Checa; Rumanía; Bulgaria; Escocia; Noruega; Grecia; Austria; Serbia; Egipto; Argelia; Túnez; Ghana; Senegal; Costa de Marfil; Corea del Norte; Catar; China; Costa Rica; Ecuador; Perú; Paraguay; Unión Soviética; Checoslovaquia; Yugoslavia; Eslovenia; Eslovaquia; Bosnia y Herzegovina; Islandia; Gales; Irlanda del Norte; Irak; Nueva Zelanda; Honduras; El Salvador; Jamaica; Trinidad y Tobago; Panamá; Cuba; Bolivia; República Democrática del Congo; Haití 🚀; Indonesia 🚀; Kuwait

### D2103_01 – Nombra una seta silvestre de los bosques de la región que sea venenosa o mortal para las personas.
Granice: Cuentan setas que crecen de forma silvestre en bosques, matorrales o troncos de la región y que son tóxicas o mortales si se comen; no cuentan setas comestibles, setas de cultivo ni hongos de jardín.
Odgovori: Oronja verde; Mosca amanita; Ángel destructor 🚀; Boleto satánico; Amanita pantera; Amanita citrina; Seta del olivo 🚀; Seta de Paxillus; Entoloma lívido; Gírómitra; Galerina; Cortinario

### D2106_01 – Nombra una baya o fruto pequeño que crezca de forma silvestre en el monte o el campo.
Granice: Cuenta frutos pequeños y carnosos de plantas que crecen de forma silvestre en España, Portugal, Andorra o Gibraltar; no cuentan frutas que solo se cultivan en huertos, invernaderos o supermercados.
Odgovori: Mora; Fresa silvestre; Arándano; Madroño; Frambuesa silvestre 🚀; Endrino; Sauco; Escaramujo; Serbal; Grosella silvestre; Mirto 🚀

### D2203_01 – Nombra un físico o químico famoso nacido en España, Portugal, Andorra o Gibraltar.
Granice: Solo cuenta si la persona nació en uno de estos cuatro países; no cuentan médicos, matemáticos, ingenieros ni astrónomos, aunque hayan hecho descubrimientos científicos.
Sumnjivo: malo odgovora (8)
Odgovori: Blas Cabrera; Julio Palacios; Arturo Duperier; Enrique Moles; Miguel Catalán; Antonio Madinaveitia; Joan Oró 🚀; Carlos Fiolhais 🚀

### D2402_01 – Nombra periódicos o revistas de noticias conocidos en toda la península ibérica
Granice: Cuentan diarios, semanarios y revistas de actualidad o deportivas editados en España, Portugal, Andorra o Gibraltar; no cuentan emisoras de radio, canales de televisión ni webs sin edición en papel.
Odgovori: El País; El Mundo; ABC; La Vanguardia; Marca; AS; El Periódico; El Confidencial; Expansión; Cinco Días; La Razón; El Economista; Mundo Deportivo; Sport; Público; Expresso; Diário de Notícias; Jornal de Notícias; Correio da Manhã; Observador; Jornal de Negócios; O Jogo; A Bola; Record; Visão; Gibraltar Chronicle 🚀; Diari d'Andorra 🚀