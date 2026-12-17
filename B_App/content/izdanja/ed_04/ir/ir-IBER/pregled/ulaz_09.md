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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2205_02 – Nombra un viento o una tormenta con nombre propio que haya soplado o azotado España o Portugal
Granice: Vientos con nombre regional tradicional y tormentas con nombre oficial que hayan afectado a España o Portugal; no cuentan vientos genéricos como "viento fuerte" ni huracanes de otras cuencas oceánicas
Odgovori: Cierzo; Tramontana; Levante; Poniente; Mistral; Siroco; Terral; Solano; Nortada; Galerna; Gloria; Filomena; Xynthia; Klaus; Garbí; Gregal; Lebeche 🚀; Ábrego; Leslie 🚀

### K2301_01 – Nombra un partido político que haya tenido diputados en el Congreso, la Asamblea de la República, el Consell General de Andorra o el Parlamento de Gibraltar.
Granice: Cuentan partidos actuales o históricos con escaños nacionales de España, Portugal, Andorra o Gibraltar. No cuentan coaliciones, sindicatos ni partidos sin escaños.
Odgovori: PSOE; PP; Vox; Podemos; Ciudadanos; IU; PCE; ERC; Junts; PNV; BNG; UPyD; UCD; AP 🚀; CDS; PS; PSD; CDS-PP; PCP; BE; Chega; Iniciativa Liberal; Livre; PAN 🚀; Democràcia Andorrana; Partit Socialdemòcrata; GSLP; GSD

### K2302_01 – Nombra una guerra o batalla con nombre propio que se libró en Andorra, España, Gibraltar o Portugal, o que afectó directamente a estos territorios.
Granice: Cuentan guerras y batallas con nombre propio que tuvieron lugar en Andorra, España, Gibraltar o Portugal, o que les afectaron directamente (también en el mar cercano o en ultramar). No cuentan combates sin nombre ni conflictos de otros países sin afectación directa de la región.
Odgovori: Guerra de la Independencia; Guerra Civil Española; Batalla de Trafalgar; Guerra de Sucesión Española; Reconquista; Batalla de Covadonga; Batalla de Las Navas de Tolosa; Batalla del Ebro; Gran Asedio de Gibraltar; Sitios de Zaragoza; Guerras Carlistas; Batalla de Aljubarrota; Batalla de Bailén; Batalla de Vitoria; Batalla de Salamanca; Guerra de Restauración portuguesa; Guerra Hispano-Estadounidense; Batalla de Ourique; Batalla de Brunete; Batalla del Jarama; Batalla de Teruel; Batalla de Almansa; Guerra de Numancia; Segunda Guerra Púnica; Batalla de Alcazarquivir 🚀; Guerra de las Naranjas 🚀; Batalla de Guadalete; Batalla de Toro; Batalla de Nájera; Guerras Cántabras; Batalla de Guadalajara; Batalla de Cabo de San Vicente; Batalla de Albuera; Batalla de Alarcos; Batalla de Montes Claros; Guerra de la Convención; Guerras Liberales portuguesas; Sitio de Gerona

### K2303_01 – Nombra un puesto de trabajo pagado por el Estado, una región o un municipio.
Granice: Profesión u oficio remunerado por una administración pública (de España, Portugal, Andorra o Gibraltar); no cuentan empresas privadas, ministerios ni instituciones concretas.
Odgovori: Policía; Bombero; Guardia civil; Maestro de escuela pública; Profesor de instituto público; Médico de centro de salud; Enfermero del sistema público de salud; Juez; Fiscal; Militar; Diplomático; Barrendero; Socorrista municipal; Aduanero; Inspector de Hacienda; Controlador aéreo; Bibliotecario; Trabajador social; Jardinero municipal; Conserje de colegio público; Sepulturero municipal 🚀; Inspector de pesas y medidas 🚀; Secretario judicial

### K2304_01 – Nombra una persona (no monarca) que impulsó un gran cambio político o social en España, Portugal, Andorra o Gibraltar.
Granice: Cuentan reformadores, revolucionarios, políticos y pensadores que cambiaron leyes, el sistema político o la sociedad. No cuentan monarcas ni personas que solo escribieron sin influir en el cambio.
Odgovori: Marqués de Pombal; Adolfo Suárez; Mário Soares; Manuel Azaña; Pablo Iglesias; Juan Prim; Bartolomé de las Casas; Gaspar Melchor de Jovellanos; Juan Álvarez Mendizábal; Rafael del Riego; Emilio Castelar; Francisco Giner de los Ríos; Joaquín Costa; Francisco Ferrer i Guardia; Francisco Largo Caballero; Afonso Costa; Sá da Bandeira 🚀; Otelo Saraiva de Carvalho 🚀; Alexandre Herculano; Pi i Margall; Julián Besteiro; Manuel de Arriaga; Álvaro Cunhal

### K2305_01 – Nombra una divinidad de una mitología antigua (griega, romana, nórdica, egipcia, celta u otra)
Granice: Dioses y diosas de culturas antiguas, también de pueblos de la península (p. ej. ibéricos o lusitanos); no héroes, semidioses ni dioses de religiones actuales
Odgovori: Zeus; Júpiter; Hera; Juno; Atenea; Minerva; Afrodita; Venus; Apolo; Ares; Marte; Poseidón; Neptuno; Hades; Plutón; Hermes; Mercurio; Artemisa; Diana; Dioniso; Baco; Hefesto; Vulcano; Deméter; Ceres; Perséfone; Proserpina; Eros; Cupido; Hécate; Cronos; Saturno; Urano; Odín; Thor; Freyja; Loki; Frigg; Balder; Ra; Isis; Osiris; Horus; Anubis; Set; Thot; Hathor; Bastet; Ptah; Amón; Endovélico 🚀; Ataecina 🚀

### K2305_02 – Nombra un objeto que se haya hallado en excavaciones arqueológicas de la península ibérica
Granice: Objetos muebles encontrados en excavaciones (cerámica, monedas, herramientas, armas, joyas); no edificios, yacimientos ni restos humanos
Odgovori: Ánfora; Denario; Sestercio; Fíbula; Falcata 🚀; Terra sigillata; Cerámica campaniense; Hacha de sílex; Punta de flecha; Punta de lanza; Pesa de telar 🚀; Vaso campaniforme; Moneda de bronce; Lucerna; Kalathos; Torques; Dado; Espejo de bronce; Cuchillo de sílex; Estatuilla

### K2306_01 – Nombra juguetes, juegos o modas infantiles que triunfaron en España, Portugal, Andorra o Gibraltar desde 1960.
Granice: Cuentan los juguetes, juegos y modas infantiles conocidos en varios países de la región desde 1960; no cuentan los de otras épocas ni los productos solo para adultos.
Odgovori: Cubo de Rubik; Cromos Panini; Barbie; Lego; Playmobil; Scalextric; Hot Wheels; Peonza; Hula hoop; Pokémon; Tamagotchi 🚀; Chapas 🚀

### K2306_02 – Nombra series de televisión conocidas en varios países de la región desde 1960.
Granice: Cuentan series de ficción, dibujos animados o anime emitidas en al menos dos países de la región desde 1960; no cuentan películas, concursos ni programas de noticias.
Sumnjivo: preklapanje 0.31
Odgovori: Los Simpson 🚀; Dallas; Falcon Crest; Friends; Juego de tronos; Star Trek; Bonanza; El equipo A; Expediente X; Barrio Sésamo; Los Pitufos; Dragon Ball; Mazinger Z 🚀

### K2401_01 – Nombra un filósofo o ensayista conocido en la península ibérica.
Granice: Filósofos y ensayistas de cualquier época y país. No cuentan poetas ni novelistas, salvo que también sean conocidos como filósofos.
Odgovori: Platón; Aristóteles; Sócrates; Séneca; Marco Aurelio; Averroes 🚀; Maimónides; Ramon Llull 🚀; René Descartes; David Hume; John Locke; Jean-Jacques Rousseau; Voltaire; Michel de Montaigne; Blaise Pascal; Baruch Spinoza; Immanuel Kant; Georg Wilhelm Friedrich Hegel; Friedrich Nietzsche; Karl Marx; Søren Kierkegaard; Martin Heidegger; Ludwig Wittgenstein; Jean-Paul Sartre; Albert Camus; Simone de Beauvoir; Bertrand Russell; Miguel de Unamuno; José Ortega y Gasset; María Zambrano; Fernando Savater

### K2401_02 – Nombra un poeta conocido en la península ibérica.
Granice: Poetas de cualquier época y país. No cuentan dramaturgos ni novelistas que no sean conocidos sobre todo como poetas.
Odgovori: Federico García Lorca; Antonio Machado; Pablo Neruda; Fernando Pessoa; Gustavo Adolfo Bécquer; Jorge Luis Borges; Dante Alighieri; Homero; Juan Ramón Jiménez; Miguel Hernández; Francesco Petrarca; Luís de Camões; Charles Baudelaire; Arthur Rimbaud; Walt Whitman; Emily Dickinson; Gabriela Mistral; Rubén Darío; Francisco de Quevedo; San Juan de la Cruz; Virgilio; Johann Wolfgang von Goethe; Luis de Góngora; Garcilaso de la Vega; Rainer Maria Rilke; Octavio Paz; Rosalía de Castro; Luis Cernuda; Vicente Aleixandre; Gloria Fuertes; Ausiàs March 🚀; Eugénio de Andrade 🚀

### K2402_01 – Nombra gestos con la mano o el cuerpo que se usan a diario en la península ibérica y que tienen un significado claro
Granice: Solo gestos con las manos o el cuerpo de la vida cotidiana; no lengua de signos, no gestos deportivos ni de árbitros y no insultos groseros
Odgovori: Pulgar hacia arriba; Encogerse de hombros; Dedo índice sobre los labios; Dar dos besos; Saludar con la mano; Dedos en V; Cruzar los dedos; Tocarse la sien con el dedo índice; Parar con la palma abierta; Frotar el pulgar con los dedos; Hacer señas con el dedo índice; Tocar madera; Apuntar con los labios 🚀; Tocarse la nariz 🚀

### K2403_01 – Name un tipo de libro o publicación (p. ej. atlas, libro de cocina, enciclopedia, cómic)
Granice: Solo la clase o tipo de publicación impresa, no un título concreto ni un autor; no vale una categoría de tema sin formato propio (p. ej. «historia»)
Odgovori: Atlas; Libro de cocina; Enciclopedia; Cómic; Novela; Diccionario; Revista; Periódico; Libro de texto; Poemario; Guía de viaje; Manual; Biografía; Autobiografía; Ensayo; Libro de cuentos; Libro infantil; Diario personal; Catálogo; Antología; Anuario; Almanaque; Novela gráfica; Agenda; Libro de bolsillo; Libro de ejercicios; Libro de pasatiempos 🚀; Guía telefónica 🚀

### K2403_02 – Name un libro (novela u obra literaria) que se haya llevado al cine
Granice: Solo el título del libro, no el título de la película; la obra debe haber tenido una adaptación cinematográfica conocida
Odgovori: El señor de los anillos; Harry Potter y la piedra filosofal; Los juegos del hambre; Crepúsculo; Cincuenta sombras de Grey; El padrino; Jurassic Park; Drácula; Frankenstein; Los miserables; El nombre de la rosa; El silencio de los corderos; Matar a un ruiseñor; Lo que el viento se llevó; Orgullo y prejuicio; Alicia en el país de las maravillas; Charlie y la fábrica de chocolate; Peter Pan; Heidi; Mary Poppins; El león, la bruja y el armario; Robinson Crusoe; La isla del tesoro; Pinocho; Canción de Navidad; Doctor Zhivago; La vida de Pi; Misery; Carrie; Trainspotting; Ardiente paciencia; Ensayo sobre la ceguera; Psicosis 🚀; Marcelino pan y vino 🚀; La colmena

### K2404_01 – Nombra una tecla o un signo impreso en los teclados de uso habitual en España, Portugal, Andorra o Gibraltar.
Granice: Cuentan teclas, letras especiales y signos que están impresos en el teclado; no valen atajos de teclado, nombres de programas ni funciones del ordenador.
Odgovori: Ñ; Ç; #; ª 🚀; º; _; +; Intro; Mayús; Tab; Esc; Ctrl; Alt; Alt Gr; Supr; Retroceso; Espacio; Bloq Mayús; Bloq Despl 🚀; Impr Pant; Inicio; Fin; Re Pág; Av Pág; Tecla Windows

### K2405_01 – Nombra una palabra internacional que se usa casi igual en las lenguas de Iberia y en otros países.
Granice: Vale cualquier palabra de origen extranjero que se escribe igual o casi igual en español, portugués, catalán e inglés; no valen nombres propios ni palabras que cambian de forma de una lengua a otra.
Odgovori: taxi; hotel; pizza; café; metro; radio; chocolate 🚀; sofá 🚀; piano; jazz; problema; turismo; bar; vídeo

### K2406_01 – Nombra una creencia o un objeto de buena o mala suerte que se conozca en la región ibérica (España, Portugal, Andorra, Gibraltar).
Granice: Creencias y objetos ligados a la suerte o a la mala suerte, conocidos en varios países de la región; no refranes ni dichos.
Odgovori: Herradura; Trébol de cuatro hojas; Gato negro; Viernes 13; Romper un espejo; Cruzar los dedos; Mal de ojo; Pata de conejo; Tocar madera; Pasar por debajo de una escalera; Mano de Fátima; Figa; Tirar sal por encima del hombro 🚀; Oír cantar a la lechuza; Azabache 🚀

### K2406_02 – Nombra un dios o un héroe de la mitología conocido en la región ibérica.
Granice: Figuras mitológicas de cualquier cultura que aparecen en leyendas, cultos o lugares de España, Portugal, Andorra o Gibraltar; no santos ni personajes de novelas.
Sumnjivo: preklapanje 0.47
Odgovori: Hércules; Ulises; Medusa; Pegaso; Cupido; Venus; Júpiter; Neptuno; Diana; Mercurio; Atenea; Gerión 🚀; Endovélico 🚀; Ataecina; Lug