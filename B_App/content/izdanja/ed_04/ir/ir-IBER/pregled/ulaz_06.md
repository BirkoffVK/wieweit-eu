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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1306_02 – Nombra una serie internacional de una plataforma de streaming vista en España o Portugal y estrenada en los últimos 15 años.
Granice: Cuentan series de plataformas de streaming (p. ej. Netflix, HBO Max, Disney+, Prime Video) estrenadas desde hace unos 15 años, de cualquier país. No cuentan películas, series de canales tradicionales ni series anteriores a esa fecha.
Odgovori: Stranger Things; La casa de papel; Squid Game; The Crown; Bridgerton; The Witcher; Narcos; Élite; Wednesday; The Last of Us; Dark 🚀; Sex Education 🚀; Ozark; The Mandalorian; Succession

### K1401_01 – Nombra una cantante solista famosa en la región ibérica.
Granice: Solo mujeres que cantan como solistas, no como miembros de un grupo; vale cualquier país y cualquier idioma, siempre que sean conocidas en España, Portugal o Andorra.
Odgovori: Rosalía; Shakira; Amaia; Aitana; Lola Índigo; Malú; Bebe; Paulina Rubio; Thalía; Christina Aguilera; Rocío Jurado; Rocío Dúrcal; Isabel Pantoja; Lola Flores; Marisol 🚀; Mónica Naranjo; Chenoa; Concha Buika 🚀; Jeanette; Julieta Venegas; Amália Rodrigues; Mariza; Carminho; Dulce Pontes; Sara Tavares; Ana Moura; Ana Belén; Massiel; Pastora Soler; Rosa López; Maria João

### K1402_01 – Nombra un instrumento de percusión que se golpee, agite o raspe y que se toque en orquestas, bandas o grupos musicales.
Granice: Vale cualquier instrumento de percusión, también las piezas de batería; no valen instrumentos de cuerda ni de viento.
Odgovori: Batería; Bombo; Timbal; Platillos; Triángulo; Xilófono; Marimba; Vibráfono; Glockenspiel; Caja; Tambor; Gong; Maracas; Güiro; Conga; Bongó; Látigo 🚀; Celesta 🚀

### K1403_01 – Nombra un estilo de baile conocido en España, Portugal, Andorra o Gibraltar: de salón, folclórico, de club o de escenario.
Granice: Cuenta cualquier estilo de baile con nombre propio que se conozca o se practique en la región. No cuentan canciones, instrumentos, pasos sueltos ni coreografías concretas.
Odgovori: Flamenco; Sevillanas; Paso doble; Tango; Vals; Salsa; Bachata; Ballet; Jota; Sardana; Bolero; Rumba; Chachachá; Merengue; Charlestón; Hip hop; Samba; Fandango; Muiñeira; Kizomba; Zapateado; Claqué; Swing; Seguidillas; Bulerías; Chotis 🚀; Malhão; Vira; Corridinho; Chula; Zortziko; Aurresku 🚀

### K1404_01 – Nombra un tipo de número de circo o de artista callejero que se pueda ver en España, Portugal, Andorra o Gibraltar.
Granice: Vale cada tipo de artista o número (p. ej. malabarista, payaso), no compañías, personas concretas ni lugares; cada tipo cuenta una sola vez.
Odgovori: payaso; malabarista; mimo; tragafuegos; equilibrista; funambulista; acróbata; trapecista; contorsionista; domador; zanquero; estatua humana; ventrílocuo; mago; tragasables 🚀; hombre orquesta 🚀

### K1405_01 – Nombra un cantante de ópera conocido en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta cantantes de ópera de cualquier época que nacieron allí o actuaron allí de forma destacada. No cuentan cantantes de zarzuela, musicales, flamenco o cantautores que no hayan hecho ópera.
Odgovori: Plácido Domingo; José Carreras; Montserrat Caballé; Victoria de los Ángeles; Alfredo Kraus; Teresa Berganza; Jaume Aragall 🚀; Pilar Lorengar; Miguel Fleta; Conchita Supervía 🚀; Luísa Todi

### K1406_01 – Nombra un álbum musical famoso en todo el mundo.
Granice: Solo títulos de álbumes (no canciones sueltas ni nombres de artistas); álbumes de estudio o en directo, de cualquier género y época.
Odgovori: Thriller; Abbey Road; The Dark Side of the Moon; Back in Black; Bad; Rumours; Nevermind; Sgt. Pepper's Lonely Hearts Club Band; Hotel California; Purple Rain; Appetite for Destruction; 21; The Wall; Back to Black; Like a Virgin; Born in the USA; The Joshua Tree; Off the Wall; Lemonade; Random Access Memories; Kind of Blue; What's Going On; Jagged Little Pill; Hybrid Theory; Viva la Vida; Divide; Tubular Bells 🚀; The Velvet Underground & Nico 🚀

### K1501_01 – Nombra un pintor famoso que se estudie en las clases de arte.
Granice: Cuenta cualquier pintor real de cualquier época o nacionalidad; no escultores ni arquitectos.
Odgovori: Pablo Picasso; Salvador Dalí; Francisco de Goya; Diego Velázquez; El Greco; Joan Miró; Vincent van Gogh; Leonardo da Vinci; Claude Monet; Rembrandt van Rijn; Johannes Vermeer; Frida Kahlo; Gustav Klimt; Edvard Munch; Henri Matisse; Paul Cézanne; Rafael; Joaquín Sorolla; Julio Romero de Torres; Bartolomé Esteban Murillo; Caravaggio; El Bosco; Pieter Bruegel; Wassily Kandinsky; Paul Gauguin; Georges Seurat; Andy Warhol; Edward Hopper; Édouard Manet; Pierre-Auguste Renoir; Edgar Degas; Eugène Delacroix; Sandro Botticelli; Tiziano; Peter Paul Rubens; René Magritte; Diego Rivera; Piet Mondrian; Amedeo Modigliani; Henri de Toulouse-Lautrec; Albrecht Dürer; Paula Rego 🚀; Josefa de Óbidos 🚀; Maria Helena Vieira da Silva; Columbano Bordalo Pinheiro; Amadeo de Souza-Cardoso

### K1502_01 – Nombra un material o herramienta que se usa en la clase de plástica del colegio.
Granice: Solo materiales y herramientas de clase de plástica o educación artística; no obras de arte ni materiales solo para adultos; no lápices ni rotuladores.
Odgovori: pincel; témpera; plastilina; acuarela; arcilla; esponja; bloc de dibujo; vaso de agua; trapo; caballete; paleta; lienzo; carboncillo; pastel; palillo de modelar 🚀; pintura de dedos 🚀

### K1502_02 – Nombra un objeto, distinto de material de escritura, que un alumno lleva en la mochila al colegio.
Granice: Objetos cotidianos que se llevan al colegio; no lápices, bolígrafos, cuadernos, rotuladores ni cosas del estuche; no libros.
Odgovori: botella de agua; bocadillo; fiambrera; móvil; auriculares; pañuelos de papel; bolsa de deporte; zapatillas de gimnasia; sudadera; llavero; monedero; tarjeta de transporte; cepillo de dientes; gorra; paraguas; coletero; peluche 🚀; amuleto de la suerte 🚀

### K1503_01 – Nombra un videojuego o una consola de los años 80 y 90 que jugaban los niños en España, Portugal, Andorra o Gibraltar.
Granice: Solo videojuegos o consolas clásicos (aprox. 1980–2000). No juegos de mesa ni de cartas, no juegos de móvil recientes ni de PC actual.
Odgovori: Super Mario Bros.; Tetris; Sonic; Pac-Man; PlayStation; Nintendo Entertainment System; Super Nintendo; Game Boy; Sega Mega Drive; Nintendo 64; Pokémon; Donkey Kong; Mario Kart; Zelda; Space Invaders; Pong; Sega Master System; ZX Spectrum; Street Fighter II; Mortal Kombat; Crash Bandicoot; Final Fantasy; Lemmings; Atari 2600; Snake 🚀; Abadía del Crimen 🚀

### K1503_02 – Nombra un juego de mesa conocido en toda la península ibérica.
Granice: Solo juegos que se juegan sobre un tablero. No juegos de cartas, no videojuegos, no juegos de dados sin tablero.
Odgovori: Monopoly; Parchís; Juego de la Oca; Ajedrez; Damas; Serpientes y escaleras; Trivial; Catán; Ludo; Backgammon; Cluedo; Risk; El juego de la vida; Stratego; Otelo 🚀; Quién es quién 🚀

### K1504_01 – Nombra un juguete electrónico o de pilas que tuvieron muchos niños en su infancia.
Granice: Cuentan juguetes con pilas o electrónica y aparatos de bolsillo para jugar; no cuentan consolas de sobremesa, ordenadores ni teléfonos móviles.
Odgovori: Game Boy; Tamagotchi; Game & Watch; Simon; Furby; Walkman; Walkie-talkie; Nintendo DS; Calculadora; Speak & Spell; PSP; Teddy Ruxpin 🚀; Mattel Electronics Football 🚀

### K1505_01 – Nombra una fruta o verdura que un niño suele llevar en la fiambrera al colegio.
Granice: Solo frutas y verduras frescas que se comen tal cual o listas para picar (también cherry y uvas). No cuentan platos cocinados, zumos, galletas, frutos secos ni conservas.
Odgovori: Manzana; Plátano; Naranja; Mandarina; Uva; Fresa; Pera; Melocotón; Albaricoque 🚀; Cereza; Kiwi; Melón; Sandía; Piña; Ciruela; Higo; Granada; Frambuesa; Arándano; Nectarina; Pomelo; Caqui; Chirimoya 🚀; Níspero; Tomate cherry; Zanahoria; Pepino; Pimiento; Apio; Brócoli; Calabacín; Lechuga; Maíz; Judía verde; Espárrago; Rábano; Guisante; Remolacha

### K1506_01 – Nombra un personaje de dibujos animados infantiles (años 70 a 2000) que se emitiera en la televisión de España o Portugal.
Granice: Cuentan personajes de series animadas para niños emitidas en España o Portugal entre los años 70 y 2000. No cuentan películas, cómics, series de imagen real ni personajes de series para adultos.
Odgovori: Tom y Jerry; Mickey Mouse; Pato Donald; Los Picapiedra; Scooby-Doo; Pikachu; Bugs Bunny; Los Pitufos; Heidi; Doraemon; Pippi Calzaslargas; Snoopy; Oso Yogi; La Pantera Rosa; Pinky y Cerebro 🚀; Thundercats 🚀; Bob Esponja

### K1601_01 – Nombra apps de pago móvil o de banca móvil usadas en España, Portugal, Andorra o Gibraltar
Granice: Solo nombres de apps de pago o de bancos; no webs, no tarjetas físicas, no cajeros
Sumnjivo: preklapanje 0.40
Odgovori: Bizum; MB WAY 🚀; Apple Pay; Google Pay; Samsung Pay; PayPal; Revolut; BBVA; CaixaBank; Santander; Sabadell; Bankinter; ING; Openbank; Millennium bcp; Novo Banco; Caixa Geral; Abanca; Unicaja; Ibercaja; Kutxabank; N26; Andbank 🚀; MoraBanc

### K1601_02 – Nombra marcas de teléfonos inteligentes vendidas en España, Portugal, Andorra o Gibraltar
Granice: Fabricantes de móviles actuales o antiguos; no modelos, no operadores, no tiendas
Sumnjivo: preklapanje 0.41
Odgovori: Samsung; Apple; Xiaomi; Huawei; Motorola; Sony; Nokia; OPPO; Realme; OnePlus; Google; Honor; BlackBerry 🚀; HTC; LG; Asus; vivo; Alcatel; Wiko; Microsoft; Lenovo; Fairphone 🚀

### K1603_01 – Nombra un videojuego de fútbol.
Granice: Cualquier época y plataforma; no cuentan jugadores, equipos ni personajes.
Odgovori: FIFA; Pro Evolution Soccer; eFootball; Football Manager; Winning Eleven; Super Mario Strikers; FIFA Street; Dream League Soccer; Champ Manager; Sensible Soccer 🚀; Kick Off 🚀

### K1604_01 – Nombra un programa informático que casi todo el mundo en España y Portugal haya usado alguna vez.
Granice: Sólo programas o aplicaciones de ordenador (también de escritorio); no valen marcas de ordenadores, sistemas operativos ni páginas web.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Adobe Acrobat Reader; Adobe Photoshop; Paint; Bloc de notas; VLC media player; Skype; Zoom; Microsoft Teams; Microsoft Outlook; Microsoft Office; Windows Media Player; Buscaminas 🚀; Spotify; Avast; WinRAR; 7-Zip 🚀; Opera; Adobe Flash Player

### K1605_01 – Nombra una serie de televisión conocida en España o Portugal, sea española, portuguesa o extranjera.
Granice: Solo títulos de series de TV con varias temporadas (ficción o comedia); no películas, no programas de variedades, no plataformas ni canales.
Sumnjivo: preklapanje 0.42
Odgovori: Cuéntame cómo pasó; La casa de papel; Los Simpson; Friends; Juego de tronos; Breaking Bad; Stranger Things; Aquí no hay quien viva; Los Serrano; El Ministerio del Tiempo; Verano azul; Aída; Los Soprano; Expediente X; Dr. House; Anatomía de Grey; Lost; Morangos com Açúcar; Los Hombres de Paco; Física o química; Mr. Bean; Médico de familia; Chaves 🚀; Doctor Who 🚀