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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1904_01 – Nombra un lugar donde la gente va a nadar
Granice: Tipos de lugar (por ejemplo piscina o playa); no nombres propios de piscinas, playas, lagos o ríos concretos.
Odgovori: piscina; playa; mar; río; lago; embalse 🚀; balneario; cala; polideportivo; ría; poza; piscina natural; laguna; albufera; ibón 🚀

### K1904_02 – Nombra un nadador o una nadadora de competición
Granice: Deportistas que nadan o nadaban en competiciones en España, Portugal, Andorra o Gibraltar; no nadadores de otros países ni nadadores aficionados.
Sumnjivo: malo odgovora (6)
Odgovori: Mireia Belmonte; Hugo González; Jessica Vall 🚀; Melani Costa; Gemma Mengual; Martín López-Zubero 🚀

### K1905_01 – Nombra un jugador o jugadora de baloncesto conocido en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta cualquier jugador o jugadora de baloncesto, de cualquier liga o nacionalidad. No cuentan equipos ni clubes, ni entrenadores.
Odgovori: Pau Gasol; Marc Gasol; Ricky Rubio; Rudy Fernández; Juan Carlos Navarro; José Manuel Calderón; Sergio Llull; Nikola Mirotić; Fernando Martín 🚀; Luka Dončić; Dražen Petrović 🚀; Michael Jordan; Kobe Bryant; LeBron James; Stephen Curry; Larry Bird; Magic Johnson; Kareem Abdul-Jabbar; Shaquille O'Neal; Dirk Nowitzki; Hakeem Olajuwon; Giannis Antetokounmpo; Nikola Jokić; Arvydas Sabonis; Vlade Divac; Jorge Garbajosa; Sergio Rodríguez; Alex Abrines; Willy Hernangómez

### K1906_01 – Nombra un campeón del mundo de motociclismo de velocidad que no sea español ni portugués.
Granice: Cuenta cualquier título mundial de Grand Prix (125, 250, 350 o 500 cc, o MotoGP). No cuentan campeonatos como WSBK ni pilotos sin título mundial, ni pilotos españoles o portugueses.
Odgovori: Valentino Rossi; Giacomo Agostini; Mick Doohan; Casey Stoner; Wayne Rainey 🚀; Kevin Schwantz; Wayne Gardner; Eddie Lawson; Freddie Spencer; Kenny Roberts; Barry Sheene; Nicky Hayden; Fabio Quartararo; Francesco Bagnaia; Phil Read 🚀

### K2001_01 – Nombra un mamífero salvaje pequeño que se pueda ver en jardines o parques de la región.
Granice: Solo mamíferos salvajes pequeños (roedores, insectívoros, quirópteros, carnívoros pequeños, conejos); no aves, no animales domésticos, no mamíferos grandes.
Sumnjivo: preklapanje 0.31
Odgovori: Erizo común; Conejo común; Ardilla roja; Gineta; Garduña; Musaraña común; Rata de agua; Topo ibérico 🚀; Lirón careto 🚀; Ratón de campo; Murciélago enano; Erizo moruno; Comadreja

### K2001_02 – Nombra un pez que viva en libertad en los ríos, lagos o el mar de la región.
Granice: Solo peces que viven de forma salvaje en la naturaleza de la región; peces de acuario y especies criadas solo en piscifactorías no cuentan.
Odgovori: Trucha común; Sardina; Boquerón; Merluza; Lubina; Dorada; Carpa; Atún rojo; Salmón; Bacalao; Caballa; Jurel; Lucio; Pez espada; Barbo; Black-bass; Pintarroja; Caballito de mar 🚀; Pez luna 🚀; Cacho

### K2003_01 – Nombra un ave que viva de forma habitual en agua dulce (lagos, ríos, lagunas o humedales) en la región.
Granice: Cuentan aves que viven en lagos, ríos, lagunas y humedales de agua dulce, como patos, cisnes, gansos, garzas y otras aves acuáticas. No cuentan aves marinas ni de costa, ni aves que solo pasan por el agua sin depender de ella.
Odgovori: Ánade real; Cisne vulgar; Garza real; Focha común; Gallineta; Porrón europeo; Somormujo lavanco; Zampullín común; Martín pescador; Cerceta común; Ánade friso; Cuchara común; Pato colorado; Ánsar común; Martinete; Garza imperial; Calamón común 🚀; Avetoro común 🚀

### K2003_02 – Nombra un ave de costas o del mar que se vea habitualmente en la región.
Granice: Cuentan aves de costas, playas, estuarios, marismas costeras y mar abierto, como gaviotas, charranes, cormoranes y limícolas. No cuentan aves de agua dulce (lagos, ríos, humedales interiores) ni aves rapaces.
Odgovori: Gaviota patiamarilla; Gaviota reidora 🚀; Charrán común; Cormorán grande; Flamenco común; Avoceta común; Archibebe común; Ostrero euroasiático; Chorlitejo patinegro; Correlimos común; Zarapito real; Vuelvepiedras; Gaviota sombría; Charrán patinegro; Pardela cenicienta; Alcatraz atlántico 🚀; Cormorán moñudo; Págalo pomarino; Pardela balear; Paíño europeo

### K2004_01 – Nombra un mono o simio que se pueda ver en un zoo de la región ibérica.
Granice: Cuenta cualquier especie de mono o simio que se exhiba en un zoo de la región. No cuentan lémures, otros animales ni humanos.
Odgovori: Chimpancé; Gorila; Orangután; Macaco de Berbería; Babuino; Capuchino; Gibón; Siamang; Mandril; Mono ardilla; Mono araña; Macaco rhesus; Mono aullador; Cercopiteco; Tamarino; Colobo; Mangabey; Narigudo 🚀; Macaco japonés 🚀

### K2005_01 – Nombra un escarabajo que se pueda encontrar en España, Portugal, Andorra o Gibraltar.
Granice: Cualquier especie o tipo de escarabajo (coleóptero), también los comunes en jardines y casas. No cuentan otros insectos, como mariposas, moscas o cucarachas, ni las larvas.
Odgovori: Mariquita; Escarabajo pelotero; Ciervo volante; Luciérnaga 🚀; Escarabajo de la patata; Gorgojo; Escarabajo rinoceronte 🚀; Cetonia dorada; Dítisco; Escarabajo tigre; Capricornio

### K2006_01 – Nombra una raza de caballo o de poni.
Granice: Vale cualquier raza reconocida de caballo o poni; no valen cruces, tipos genéricos ni nombres de ejemplares concretos.
Odgovori: Pura Raza Española; Lusitano; Árabe; Pura Sangre Inglés; Shetland; Poni de Gales; Appaloosa; Cuarto de milla; Frisón; Holsteiner; Haflinger; Islandés; Connemara; Lipizzano; Percherón; Bretón; Pottok; Mallorquín; Garrano 🚀; Asturcón 🚀; Sorraia

### K2101_01 – Nombra un árbol frutal que crezca en la península ibérica y dé fruto comestible.
Granice: Cuentan los árboles cuyo fruto se come, también conservado o procesado (p. ej. aceitunas). No cuentan arbustos, frutos de baya ni árboles de frutos secos como almendro, nogal o castaño.
Sumnjivo: preklapanje 0.37
Odgovori: manzano; peral; cerezo; guindo; ciruelo; melocotonero; albaricoquero; higuera; olivo; naranjo; limonero; mandarino; granado; membrillero; níspero; algarrobo 🚀; caqui; palmera datilera 🚀; morera

### K2102_01 – Nombra una planta silvestre que crezca sola en campos de cultivo, cunetas o jardines de la región.
Granice: Solo plantas que aparecen sin haber sido sembradas ni plantadas (malas hierbas y plantas de bordes de caminos). No cuentan cultivos, árboles, arbustos ni flores de jardinería comprada.
Sumnjivo: preklapanje 0.33
Odgovori: Amapola; Diente de león; Ortiga; Cardo; Malva; Correhuela; Cerraja; Verdolaga 🚀; Mostaza silvestre; Jaramago; Cenizo 🚀; Hierba mora

### K2104_01 – Nombra un cactus o una planta suculenta que se cultive en maceta como planta de interior en casa.
Granice: Cuenta cualquier cactus o suculenta (planta de hojas o tallos carnosos que acumula agua) que se tenga en maceta dentro de casa; no cuentan plantas de jardín o de campo que nunca se cultivan en casa.
Odgovori: Aloe vera; Lengua de suegra; Kalanchoe; Árbol de jade; Echeveria; Cactus de Navidad; Corona de Cristo; Siempreviva; Haworthia; Aeonium; Mammillaria; Cadena de corazones; Rosario de cuentas; Piedras vivas 🚀; Asiento de suegra 🚀; Orejas de conejo; Gasteria; Rosa del desierto

### K2106_01 – Nombra una baya que se come fresca o en mermelada.
Granice: Fruto pequeño y blando (baya) que se come crudo o se hace mermelada; no vale fruto seco ni fruta de hueso como cereza o melocotón.
Sumnjivo: malo odgovora (9)
Odgovori: fresa; frambuesa; mora; arándano; grosella; uva; kiwi; madroño 🚀; agracejo 🚀

### K2106_02 – Nombra un arbusto que se planta como seto o como planta de jardín.
Granice: Arbusto (no árbol) que se planta en fila como seto o como planta ornamental en jardines, parques o calles; no vale planta trepadora ni flor de temporada.
Sumnjivo: malo odgovora (9)
Odgovori: laurel-cerezo; aligustre; boj; lavanda; adelfa; hortensia; durillo; piracanto 🚀; lentisco 🚀

### K2202_01 – Nombra a una persona famosa por la astronomía o por viajar al espacio como astronauta.
Granice: Cuentan astrónomos, científicos de la astronomía y astronautas reales; no cuentan personajes de ficción, naves ni misiones.
Sumnjivo: malo odgovora (8)
Odgovori: Pedro Duque; Alfonso X el Sabio; Miguel López-Alegría; Pedro Nunes; Jorge Juan 🚀; Antonio de Ulloa; Azarquiel 🚀; Josep Comas i Solà

### K2203_01 – Nombra un instrumento de medida que se usa en la región (en casa, en el colegio, en el coche o en un laboratorio).
Granice: Vale cualquier aparato para medir una magnitud (longitud, peso, temperatura, tiempo, presión, velocidad…); no valen las unidades de medida ni las medidas en sí.
Odgovori: Termómetro; Báscula; Regla; Cinta métrica; Cronómetro; Reloj; Probeta; Pipeta; Barómetro; Higrómetro; Pluviómetro; Anemómetro; Brújula; Sextante 🚀; Velocímetro; Cuentakilómetros; Tensiómetro; Glucómetro; Alcoholímetro; Pie de rey; Manómetro; Multímetro; Voltímetro; Amperímetro; Dinamómetro; Vaso medidor; Sonómetro; Contador Geiger; Podómetro 🚀

### K2204_01 – Nombra una persona premiada con el Premio Nobel que sea conocida en la península ibérica.
Granice: Solo personas físicas premiadas con el Nobel, de cualquier categoría y país; no cuentan instituciones, otros premios ni personas que solo se conozcan fuera de la región.
Odgovori: Albert Einstein; Marie Curie; Santiago Ramón y Cajal; Pablo Neruda; Gabriel García Márquez; Mario Vargas Llosa; José Saramago; Ernest Hemingway; Barack Obama; Nelson Mandela; Martin Luther King; Madre Teresa de Calcuta; Malala Yousafzai; Bob Dylan; Alexander Fleming; Camilo José Cela; Albert Camus; Juan Ramón Jiménez; Winston Churchill 🚀; Jacinto Benavente; Vicente Aleixandre; Gabriela Mistral; Severo Ochoa; Iván Pávlov; José Echegaray; António Egas Moniz 🚀; Mario Molina

### K2205_01 – Nombra un desastre natural ocurrido en España, Portugal, Andorra o Gibraltar que todavía se recuerde por su nombre o su fecha
Granice: Terremotos, riadas, incendios forestales, olas de calor o tsunamis con nombre o fecha reconocibles; no cuentan accidentes técnicos ni conflictos armados
Sumnjivo: malo odgovora (9)
Odgovori: Terremoto de Lisboa; DANA de Valencia 2024; Inundaciones de Valencia 1957; Terremoto de Lorca 2011; Incendio de Pedrógão Grande 2017; Ola de calor de 2003; Riada de Biescas 1996 🚀; Incendio de Doñana 2004 🚀; Terremoto de Andalucía 1884