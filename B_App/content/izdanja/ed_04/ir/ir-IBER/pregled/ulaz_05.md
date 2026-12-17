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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1101_02 – Name una marca de comprimidos, cremas o geles de farmacia que se vende en varios países de la región.
Granice: Marcas muy conocidas de comprimidos, cremas y geles que se venden en España, Portugal o Andorra; no principios activos genéricos, no jarabes y no marcas de un solo país.
Odgovori: Aspirina; Nurofen; Voltaren; Bepanthen; Betadine; Ben-u-ron; Eucerin; Frenadol; Gaviscon; Canesten 🚀; Rennie 🚀; Lamisil

### K1104_01 – Nombra una actividad con la que la gente en España, Portugal o Andorra se relaja y reduce el estrés.
Granice: Actividad de calma o descanso practicada habitualmente; no cuentan medicamentos, alcohol ni drogas, ni deportes intensos.
Odgovori: Siesta; Masaje; Yoga; Leer un libro; Dar un paseo; Meditación; Baño termal; Sauna; Baño en el mar; Tomar el sol; Sobremesa; Tai chi; Tejer 🚀; Contemplar el atardecer 🚀; Tocar la guitarra

### K1105_01 – Nombra un equipo de protección que se lleva puesto al practicar deporte para cuidar una parte del cuerpo.
Granice: Solo equipo que se pone encima o alrededor del cuerpo para protegerlo durante el deporte; no cuentan la ropa normal, las zapatillas ni los balones.
Odgovori: Casco; Rodilleras; Espinilleras; Protector bucal; Guantes de portero; Gafas de protección; Chaleco salvavidas; Muñequeras; Coderas; Hombreras; Tobilleras; Coquilla 🚀; Protector dorsal 🚀; Peto

### K1105_02 – Nombra un ejercicio de estiramiento o de fuerza con nombre propio que se hace en el gimnasio, en casa o en clase.
Granice: Solo ejercicios con nombre concreto de estiramiento, fuerza o gimnasia; no cuentan máquinas con marca propia, deportes ni tipos de entrenamiento en general.
Odgovori: Plancha; Sentadilla; Flexiones; Abdominales; Zancada; Burpee; Puente de glúteos; Saludo al sol; Jumping jack; Dominadas; Curl de bíceps; Peso muerto; Gato-vaca; Perro boca abajo; Escalador; Elevación de talones; Postura del niño 🚀; Superman 🚀

### K1106_01 – Nombra un producto de maquillaje o cosmética que se aplique en la cara.
Granice: Solo productos para el rostro (piel, ojos, cejas, labios); no cuerpo, cabello, uñas ni perfumes.
Odgovori: base de maquillaje; corrector; polvos compactos; colorete; sombra de ojos; máscara de pestañas; lápiz de ojos; labial; brillo de labios; bálsamo labial; iluminador; primer; fijador de maquillaje; crema hidratante facial; crema de noche; sérum facial; tónico facial; limpiador facial; agua micelar 🚀; desmaquillante; mascarilla facial; crema de contorno de ojos; protector solar facial; base en cojín 🚀

### K1201_01 – Nombra un tipo de abrigo o chaqueta para protegerse del frío.
Granice: Solo prendas de abrigo o chaquetas (exteriores). No cuentan tejidos, calzado, gorros, guantes ni otras prendas.
Odgovori: abrigo; chaqueta; chaquetón; cazadora; anorak; parka; plumífero; gabardina; trinchera; impermeable; chubasquero; cortavientos; forro polar; bomber; sobretodo; capote; duffel coat; pelliza 🚀; montgomery 🚀

### K1202_01 – Name una prenda de baño o una cosa que se lleva a la playa o a la piscina
Granice: Solo objetos que se ponen o se llevan a la playa o a la piscina (no comida, no bebida, no juguetes de bebé)
Odgovori: Bañador; Bikini; Toalla; Sombrilla; Chanclas; Gafas de sol; Protector solar; Gorra; Sandalias; Gorro de baño; Gafas de natación; Pelota de playa; Cubo y pala 🚀; Tabla de surf; Flotador; Colchoneta 🚀; Pareo; Hamaca; Aletas

### K1202_02 – Name una prenda de vestir para la parte de arriba del cuerpo
Granice: Solo prendas para el torso y los brazos (sin chaquetas ni abrigos, sin vestidos y sin pantalones)
Odgovori: Camiseta; Camisa; Polo; Blusa; Sudadera; Top; Jersey; Camiseta de tirantes; Cárdigan; Chaleco; Camiseta térmica; Guayabera 🚀; Rebeca 🚀

### K1203_01 – Nombra una marca de calzado conocida en España, Portugal, Andorra o Gibraltar.
Granice: Marcas o fabricantes de zapatos y botas, con venta o presencia en la región. No cuentan tiendas de ropa generalistas ni cadenas de moda que vendan zapatos solo como parte de su surtido, ni tipos de calzado.
Odgovori: Nike; Adidas; Puma; Converse; Vans; Skechers; New Balance; Reebok; Asics 🚀; Fila; Lotto; Timberland; Dr. Martens; Clarks; Geox; Ecco; Camper; Pikolinos; Panama Jack; Callaghan; Martinelli; Hispanitas; Fluchos; Chiruca; Kelme 🚀

### K1204_01 – Name una marca de ropa o calzado de moda de España o Portugal.
Granice: Marcas o diseñadores de moda (ropa, calzado o accesorios) de España o Portugal; no tiendas sin marca propia ni marcas de otros países.
Odgovori: Zara; Mango; Bershka; Pull&Bear; Massimo Dutti; Stradivarius; Oysho; Desigual; Springfield; Lefties; Adolfo Domínguez; Loewe; Custo Barcelona; Scalpers; Tous; Salsa; Women'secret; Mayoral; Lois; Cortefiel; Ana Salazar 🚀; Dielmar 🚀; Hoss Intropia; Purificación García

### K1204_02 – Name un estampado o dibujo típico de telas y prendas.
Granice: Dibujos o patrones de tela (rayas, cuadros, lunares, flores, animales, camuflaje); no colores lisos, no tipos de tejido (algodón, lana) y no nombres de prendas.
Odgovori: Rayas; Cuadros; Lunares; Flores; Leopardo; Cebra; Escocés; Príncipe de Gales; Pata de gallo; Cachemir; Vichy 🚀; Camuflaje; Espiga 🚀; Zigzag; Pepita; Corazones

### K1205_01 – Nombra una maleta, bolsa o mochila que se use para viajar.
Granice: Equipaje y bolsas de viaje (maletas, mochilas, neceseres, bolsas de deporte para viajar). No cuentan bolsos de mano, carteras ni bolsos de hombro para la ciudad.
Sumnjivo: preklapanje 0.36
Odgovori: maleta; mochila; trolley; bolsa de viaje; neceser; maleta de cabina; bolsa de deporte; petate 🚀; funda para trajes; baúl 🚀; macuto

### K1301_01 – Nombra un objeto o una pista que un detective encuentra, usa o sigue en la escena de un crimen en una novela, serie o película de España, Portugal, Andorra o Gibraltar.
Granice: Cuenta un objeto o indicio concreto de la trama de un relato de crimen; no cuentan cargos policiales, nombres de personajes ni de ciudades.
Odgovori: Huella dactilar; Pistola; Cuchillo; Carta anónima; Móvil; Fotografía; Llave; Colilla 🚀; Pendiente perdido 🚀; Casquillo; Mechón de pelo; Reloj parado; Pañuelo; Guante; Billete de tren; Cinta de vídeo; Diario; Recibo

### K1302_01 – Nombra un ser mágico o una criatura de los cuentos y leyendas tradicionales contados en España, Portugal, Andorra o Gibraltar.
Granice: Valen brujas, hadas, duendes, gigantes, ogros, sirenas, dragones, hombres lobo y seres parecidos de la tradición oral o de leyendas. No valen personajes concretos con nombre propio de un cuento o libro (como Caperucita o Blancanieves) ni criaturas inventadas para películas o series.
Odgovori: Bruja; Hada; Duende; Gigante; Ogro; Sirena; Dragón; Hombre lobo; Trasgo; Coco; Bicho-papão; Meiga; Mora encantada; Xana; Lamia; Anjana 🚀; Basajaun 🚀; Mairu; Jentil

### K1303_02 – Nombra un programa de cocina, repostería o reforma de casas emitido en televisión en España o Portugal (título o presentador).
Granice: Programa dedicado a cocinar, hornear o reformar viviendas; vale el título o el nombre del presentador; no concursos de juegos generales ni programas de viajes.
Sumnjivo: malo odgovora (5)
Odgovori: Karlos Arguiñano; Cocina abierta de Karlos Arguiñano 🚀; Alberto Chicote; Pesadilla en la cocina; Gordon Ramsay 🚀

### K1304_01 – Nombra una saga de películas con al menos tres películas (por ejemplo, de la misma historia o personajes), conocida en España o Portugal.
Granice: No cuentan películas sueltas, series de televisión, ni sagas de libros con una sola adaptación.
Odgovori: Star Wars; Harry Potter; El señor de los anillos; Indiana Jones; Jurassic Park; James Bond; Toy Story; Spider-Man; Regreso al futuro; Piratas del Caribe; Misión: Imposible; Rápido y furioso; Shrek; Los Vengadores; Batman; Matrix; Alien; Terminator; Rocky; Jungla de cristal; Solo en casa; El padrino; Los juegos del hambre; Transformers; Torrente; Crepúsculo; Mad Max; Madagascar; La era del hielo; Mi villano favorito; Men in Black; Ocean's 🚀; Kung Fu Panda; Cars; REC 🚀

### K1304_02 – Nombra un monstruo o un villano de una película de terror.
Granice: No cuentan monstruos de series, cómics, videojuegos ni de películas que no sean de terror o suspense.
Odgovori: Freddy Krueger; Jason Voorhees; Michael Myers; Drácula; Frankenstein; El hombre lobo; La momia; Chucky; Pennywise; Hannibal Lecter; Leatherface; Ghostface; Jigsaw; Samara; Candyman; Nosferatu; Gremlins 🚀; Regan; Pinhead; Kayako 🚀; Annabelle; La Llorona

### K1305_01 – Nombra una canción de una banda sonora de película que se haya hecho famosa gracias a esa película.
Granice: Cuenta solo canciones que se volvieron conocidas por una película (en la banda sonora o en una escena) y no los éxitos que ya eran famosos antes del film.
Odgovori: My Heart Will Go On; Eye of the Tiger; Stayin' Alive; Somewhere Over the Rainbow; Moon River; Singin' in the Rain; Take My Breath Away; Ghostbusters; I Will Always Love You; Footloose; (I've Had) The Time of My Life; Unchained Melody; Hakuna Matata; Gonna Fly Now 🚀; Cups (When I'm Gone) 🚀

### K1305_02 – Nombra un humorista o cómico famoso en España y Portugal y en otros países de la región.
Granice: Cuenta solo a personas conocidas por el humor en el escenario, la televisión o el cine, de cualquier país de la región y no a presentadores sin humor.
Odgovori: Charlie Chaplin; Mr. Bean; Chiquito de la Calzada; Laurel y Hardy; Buster Keaton; Groucho Marx; Woody Allen; Jim Carrey; Eddie Murphy; Herman José; El Gran Wyoming; Andreu Buenafuente; Raul Solnado; Gila 🚀; Eugenio 🚀

### K1306_01 – Nombra una serie infantil o de dibujos animados que se haya emitido en España o Portugal, de cualquier década.
Granice: Cuentan series o dibujos animados pensados para niños y emitidos en España o Portugal. No cuentan películas, series para adultos ni programas que no se emitieron en la región.
Odgovori: Dragon Ball; Pokémon; Bob Esponja; Peppa Pig; Heidi; Los Caballeros del Zodiaco; Dora la exploradora; Doraemon; Marco; Oliver y Benji 🚀; Caillou 🚀