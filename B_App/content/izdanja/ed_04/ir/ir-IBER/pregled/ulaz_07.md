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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1605_02 – Nombra un canal de televisión de España, Portugal, Andorra o Gibraltar.
Granice: Solo nombres de canales de televisión (públicos, privados o de pago) de estos países; no emisoras de radio, no plataformas de streaming, no programas concretos.
Odgovori: TVE; Antena 3; Telecinco; RTP1; SIC; TVI; La 2; Cuatro; laSexta; TV3; RTP2; Canal Sur; ETB; Neox; Boing; SIC Notícias; CNN Portugal; Benfica TV; Sporting TV; Porto Canal; TVI24; Nova; Clan; Mega; Energy; Divinity; CMTV; RTP Memória; Andorra Televisió 🚀; GBC 🚀

### K1606_01 – Nombra un tipo de estafa o ataque informático que exista en Iberia.
Granice: Nombre técnico o usual de una clase de estafa o ataque (p. ej. phishing). No cuenta un mensaje concreto, una marca de antivirus ni un consejo de seguridad.
Odgovori: Phishing; Smishing; Vishing; Ransomware; Malware; Spyware; Troyano; Virus informático; Gusano informático; Keylogger; Pharming 🚀; Ataque DDoS; Hombre en el medio; Estafa nigeriana; Estafa sentimental; Estafa del falso nieto 🚀; Estafa del soporte técnico; Fraude del falso director; Estafa de la lotería premiada; Estafa de inversiones falsas; Fuerza bruta

### K1701_01 – Nombra una canción o villancico que se cante en Navidad, Nochevieja o Reyes en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta el título de una canción de Navidad, en cualquier idioma de la región; no cuentan canciones de otras fiestas ni nombres de intérpretes.
Odgovori: Noche de paz; Feliz Navidad; Jingle Bells; Campana sobre campana; Blanca Navidad; All I Want for Christmas Is You; Last Christmas; Rodolfo, el reno de la nariz roja; El tamborilero; Adeste Fideles; Santa Claus is Coming to Town; Los peces en el río 🚀; El cant dels ocells 🚀

### K1702_01 – Nombra un juego, concurso o puesto típico de una fiesta popular de pueblo en España, Portugal, Andorra o Gibraltar.
Granice: Vale cualquier juego de feria, concurso popular o puesto de fiesta de pueblo, también de fiestas patronales. No vale el tipo de fiesta, las atracciones mecánicas grandes (norias, montañas rusas) ni los puestos de comida o bebida.
Odgovori: Carrera de sacos; Palo ensebado; Tiro al blanco; Tómbola; Rifa; Pesca de patos; Tiro de cuerda; Tiro al plato; Bingo; Dardos; Lanzamiento de aros; Hinchables; Bolos; Concurso de tortillas; Concurso de paellas; Gincana 🚀; Concurso de disfraces; Lanzamiento de herraduras; Tiro con carabina de aire; Ruleta de la fortuna; Jogo da malha 🚀

### K1703_01 – Nombra un dulce o bollo de Semana Santa o Pascua típico de España, Portugal, Andorra o Gibraltar.
Granice: Dulces y bollería que se preparan o se venden sobre todo en Semana Santa o Pascua; no platos salados, no bebidas.
Sumnjivo: malo odgovora (8)
Odgovori: Torrijas; Mona de Pascua; Folar da Páscoa; Hornazo 🚀; Pestiños; Rosquillas de Pascua 🚀; Coca de Pascua; Huevos de Pascua de chocolate

### K1703_02 – Nombra una tarea de huerto, jardín o finca que se hace en primavera.
Granice: Trabajos al aire libre en huerto, jardín o campo que se hacen sobre todo de marzo a mayo; no tareas de la casa ni cosechas de verano.
Odgovori: Sembrar; Plantar; Trasplantar; Cortar el césped; Abonar; Podar; Desherbar; Labrar la tierra; Regar; Desbrozar; Tratar contra plagas; Esquilar ovejas 🚀; Injertar; Entutorar; Acolchar; Encalar troncos 🚀

### K1704_01 – Name una comida o bebida típica para un picnic o una barbacoa en España, Portugal, Andorra o Gibraltar
Granice: Solo comidas y bebidas que se llevan o se preparan al aire libre (picnic, barbacoa, merienda campestre). No cuentan platos de restaurante, utensilios ni recetas sin nombre propio.
Sumnjivo: preklapanje 0.36
Odgovori: Chorizo; Tortilla de patatas; Sangría; Cerveza; Salchichas; Costillas; Pollo asado; Sardinas asadas; Ensaladilla rusa; Empanada; Jamón; Croquetas; Gazpacho; Paella; Calçots 🚀; Espetada 🚀; Morcilla; Pan con tomate; Queso manchego; Pimientos asados; Bifanas; Churrasco; Pastel de nata; Butifarra; Fuet

### K1704_02 – Name una fiesta religiosa celebrada en España, Portugal, Andorra o Gibraltar
Granice: Solo días festivos o fiestas religiosas con nombre propio de cualquier religión (cristiana, judía, musulmana u otra). No cuentan procesiones sueltas, romerías locales sin festividad religiosa ni periodos como el Adviento o la Cuaresma.
Odgovori: Navidad; Semana Santa; Reyes Magos; Pascua de Resurrección; Viernes Santo; Todos los Santos; Inmaculada Concepción; Asunción de la Virgen; San Juan; San Fermín; Corpus Christi; Domingo de Ramos; Pentecostés; Ascensión; Día de los Difuntos; Santiago Apóstol; Miércoles de Ceniza; Santo Antonio; Yom Kipur; Pésaj; Eid al-Fitr; Eid al-Adha; Janucá; Rosh Hashaná; Candelaria 🚀; Sukkot 🚀

### K1705_01 – Nombra un regalo típico que se hace a una pareja de novios en España, Portugal, Andorra o Gibraltar.
Granice: Objetos o productos que se regalan a los novios. No cuentan el dinero, los sobres, los viajes, la lista de bodas ni los lugares.
Odgovori: Vajilla; Cristalería; Cubertería; Batería de cocina; Cafetera; Batidora; Juego de sábanas; Toallas; Mantelería; Edredón; Manta; Botella de cava; Jamonero; Figura de porcelana 🚀; Azulejos 🚀; Marco de fotos; Reloj de pared; Lámpara; Jarrón; Cuadro; Cerámica de Talavera; Aspiradora; Juego de cuchillos; Centro de mesa

### K1706_01 – Nombra un cultivo de campos o huertos que se cosecha en verano u otoño en la península ibérica.
Granice: Planta cultivada como alimento o forraje y cosechada en verano u otoño en España, Portugal, Andorra o Gibraltar; no cuentan las plantas silvestres ni las cosechas de primavera o invierno.
Sumnjivo: preklapanje 0.33
Odgovori: Maíz; Trigo; Cebada; Avena; Centeno; Arroz; Girasol; Sorgo; Uva; Aceituna; Almendra; Nuez; Castaña; Higo; Granada; Membrillo; Melocotón; Manzana; Pera; Caqui; Patata; Tomate; Melón; Sandía; Calabaza; Remolacha azucarera; Garbanzo; Lenteja; Alfalfa; Algodón; Algarroba 🚀; Chufa 🚀

### K1801_01 – Name clubes de fútbol que juegan con camiseta roja.
Granice: Cuenta el clubes de cualquier país cuya camiseta de juego principal es roja. Rayas o mezclas en las que otro color es el principal no cuentan. Selecciones nacionales y otros deportes no cuentan.
Sumnjivo: malo odgovora (9)
Odgovori: Benfica; Liverpool; Manchester United; Bayern de Múnich; Nottingham Forest; 1. FC Kaiserslautern; CSKA Moscú; Standard de Lieja 🚀; FC Twente 🚀

### K1801_02 – Name clubes de fútbol de otro país en los que jugaron futbolistas famosos de España, Portugal, Andorra o Gibraltar.
Granice: El club debe estar en un país distinto al del jugador. El jugador debe ser de España, Portugal, Andorra o Gibraltar. Solo cuentan clubes, no selecciones.
Sumnjivo: preklapanje 0.33
Odgovori: Real Madrid; Manchester United; Juventus; Liverpool; Chelsea; Arsenal; Barcelona; Al-Nassr; Inter de Milán; AC Milan; Manchester City; Bayern de Múnich; Fiorentina; Schalke 04 🚀; Inter Miami 🚀

### K1802_01 – Nombra una competición de fútbol de clubes (liga o copa) que se dispute en España, Portugal, Andorra o Gibraltar.
Granice: Solo ligas y copas nacionales de clubes de estos cuatro países; no cuentan competiciones europeas o mundiales, selecciones ni amistosos.
Odgovori: LaLiga; Copa del Rey; Supercopa de España; Segunda División; Primeira Liga; Taça de Portugal; Taça da Liga; Supertaça Cândido de Oliveira; Campeonato de Portugal; Primera Federación; Copa Federación; Primera División de Andorra; Copa Constitució 🚀; Gibraltar Premier Division; Rock Cup 🚀

### K1803_02 – Nombra un objeto o elemento físico que se ve en un estadio de fútbol en España, Portugal, Andorra o Gibraltar.
Granice: Cuenta cosas fijas o móviles del recinto (instalaciones, objetos, decoración del estadio); no cuenta personas, jugadores, árbitros ni equipos.
Odgovori: Césped; Portería; Marcador; Gradas; Asientos; Banderín de córner; Pantalla gigante; Vallas publicitarias; Focos; Banquillo; Vestuarios; Bufanda; Torniquetes; Túnel de vestuarios; Palcos; Cubierta; Cabina de prensa 🚀; Cuadro de sustituciones 🚀

### K1805_01 – Name un entrenador o director técnico que haya dirigido a un club o a una selección de la región Iberia.
Granice: Solo entrenadores reales de clubes o selecciones que hayan dirigido en la región (ES, PT, AD, GI) o en sus equipos; no cuentan jugadores ni directores deportivos sin banquillo.
Odgovori: Pep Guardiola; José Mourinho; Vicente del Bosque; Johan Cruyff; Luis Aragonés; Luis Enrique; Carlo Ancelotti; Rafael Benítez; Diego Simeone; Fabio Capello; Fernando Santos; Carlos Queiroz; Julen Lopetegui; Unai Emery; Jorge Jesus; Bobby Robson 🚀; Javier Clemente; Helenio Herrera 🚀

### K1805_02 – Name un defensa o centrocampista de fútbol que haya jugado en un club o con una selección de la región Iberia.
Granice: Solo jugadores reales de defensa o mediocampo que hayan jugado en un club o con una selección de la región; no cuentan delanteros, porteros ni entrenadores.
Sumnjivo: preklapanje 0.36
Odgovori: Sergio Ramos; Iniesta; Xavi; Carles Puyol; Luka Modrić; Figo; Sergio Busquets; Cesc Fàbregas; Pepe; Fernando Hierro; Ricardo Carvalho; Rúben Dias; Deco; Nacho Fernández; Gaizka Mendieta; Fernando Redondo; Rúi Costa; José Fonte; Bruno Alves; Joan Capdevila; Rafael Márquez 🚀; Javier Mascherano 🚀

### K1806_01 – Nombra un regate o truco con el balón que hacen los futbolistas.
Granice: Movimientos con el balón en los pies que tienen nombre propio, para regatear o engañar al rival; no cuentan posiciones, reglas ni jugadas de equipo.
Odgovori: Regate; Caño; Elástico; Sombrero; Tijera 🚀; Taconazo; Ruleta; Cruyff; Giro de Marsella; Rabona 🚀; Vaselina; Chilena; Recorte; Paradinha

### K1901_01 – Nombra un deportista de España o Portugal que haya ganado una medalla olímpica.
Granice: Vale cualquier deporte y cualquier época, siempre que la medalla fuera para España o Portugal. No valen medallas para otro país, ni Paralímpicos. Andorra y Gibraltar no cuentan porque no tienen medallas olímpicas propias.
Sumnjivo: malo odgovora (8)
Odgovori: Rafael Nadal; Miguel Induráin; Pau Gasol; Rosa Mota; Carlos Lopes 🚀; Fermín Cacho 🚀; Nelson Évora; Mireia Belmonte

### K1902_01 – Name una actividad de invierno en la nieve o el frío que no sea un deporte
Granice: Solo actividades de ocio o juegos en la nieve o el frío; no vale esquiar, patinar, hacer raquetas ni otros deportes.
Sumnjivo: malo odgovora (9)
Odgovori: Tobogán o trineo; Hacer un muñeco de nieve; Batalla de bolas de nieve; Hacer ángeles en la nieve; Construir un fuerte de nieve; Tubing 🚀; Paseo en trineo tirado por perros 🚀; Paseo en motonieve; Esculpir figuras de nieve

### K1903_01 – Nombra una prenda o accesorio de ropa que se lleva puesto para hacer deporte.
Granice: Solo prendas o complementos textiles que se llevan puestos al practicar deporte. No cuentan el calzado, los aparatos ni las protecciones rígidas (casco, espinilleras).
Odgovori: Camiseta; Pantalón corto; Chándal; Sudadera; Sujetador deportivo; Mallas; Calcetines; Gorra; Maillot de ciclismo; Guantes; Bañador; Chaqueta deportiva; Cortavientos; Forro polar; Culotte; Gorro de natación; Visera; Polo; Calentadores; Mallas de compresión; Cinta para el pelo; Muñequeras; Riñonera 🚀; Braga de cuello 🚀