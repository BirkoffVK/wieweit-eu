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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0804_02 – Nombra un tipo de lámpara o de luz para una casa
Granice: Solo lámparas, luminarias y fuentes de luz para el hogar; no faros de coche, linternas de bolsillo ni semáforos
Sumnjivo: preklapanje 0.44
Odgovori: Lámpara de techo; Plafón 🚀; Lámpara de pie; Lámpara de mesa; Flexo; Aplique; Araña de cristal; Lámpara colgante; Bombilla; Foco; Tubo fluorescente; Downlight; Vela; Tira LED; Candelabro; Quinqué 🚀

### K0805_01 – Nombra un objeto que se tire a la basura de casa o se recicle en los contenedores domésticos.
Granice: Solo objetos concretos que se desechan o reciclan en casa. No productos de limpieza ni herramientas, y no tipos de residuos generales como "plástico" o "papel".
Odgovori: Botella de plástico; Lata; Periódico; Caja de cartón; Botella de vidrio; Tarro de vidrio; Bolsa de plástico; Revista; Pañal usado; Envase de yogur; Brik de leche; Juguete de plástico roto; Cáscara de plátano; Ropa vieja; Tubo de cartón del papel higiénico 🚀; Cáscara de huevo 🚀

### K0806_02 – Name una forma o nombre de pasta que se venda en los supermercados de la región.
Granice: Solo formas o nombres de pasta seca o fresca; no salsas, no marcas, no pan ni arroz.
Odgovori: espaguetis; macarrones; fideos; lasaña; canelones; tallarines; penne; fusilli; pajarita; tortellini; ravioli; ñoquis; rigatoni; tagliatelle; conchiglie; cabello de ángel; linguini; orecchiette 🚀; estrellitas 🚀

### K0901_02 – Nombra un plato hecho con pan como ingrediente principal en España o Portugal.
Granice: Solo comidas o preparaciones cocinadas o preparadas en las que el pan es la base principal (sopas, postres, desayunos, bocadillos, tostadas); no nombres de tipos de pan ni panes sin preparar.
Odgovori: Migas; Torrijas; Sopa de ajo; Pan con tomate; Rabanadas; Bocadillo; Tostada; Pudin de pan; Sopas de leche; Gazpacho manchego 🚀; Açorda 🚀; Sopa alentejana; Pan con chocolate; Francesinha; Bifana

### K0902_01 – Nombra un plato en el que el huevo sea el ingrediente principal.
Granice: Solo platos donde el huevo es lo principal; no platos con huevo como ingrediente secundario (pasta, bizcochos, mayonesa, rebozados).
Odgovori: Tortilla de patatas; Huevos rotos; Huevos fritos; Revuelto; Tortilla francesa; Flan; Tortilla de bacalao 🚀; Tortilla de camarones 🚀; Huevos a la flamenca; Ovos moles; Ovos a cavalo; Papos de anjo; Tigelada

### K0902_02 – Nombra un corte de carne de ternera, cerdo o ave.
Granice: Solo nombres de cortes concretos de vacuno, cerdo o ave; no animales enteros, embutidos, fiambres ni platos.
Odgovori: Pechuga; Muslo; Alas; Contramuslo; Sobrecoxa; Coxa; Solomillo; Lomo; Chuleta; Costilla; Chuletón; Entrecot; Filete; Falda; Panceta; Morcillo; Aguja; Jarrete; Rabo; Tapa; Redondo; Presa; Paletilla; Codillo; Carrillera; Costillar; Entrecosto; Pernil; Alcatra; Babilla; Pluma 🚀; Secreto 🚀

### K0904_01 – Nombra una fruta tropical o exótica que se venda en España, Portugal, Andorra o Gibraltar.
Granice: Frutas de clima cálido o importadas que se venden en la región (p. ej. mango, piña). No cuentan manzana, pera, uva u otras frutas de clima templado.
Odgovori: Plátano; Mango; Piña; Aguacate; Papaya; Kiwi; Coco; Dátil; Maracuyá 🚀; Litchi; Chirimoya; Guayaba; Pitahaya; Higo chumbo; Caqui; Carambola 🚀

### K0905_01 – Nombra un tipo de té o de infusión (de hierbas, flores o frutas) que se tome en España, Portugal, Andorra o Gibraltar.
Granice: Solo tipos de té e infusiones con su sabor o ingrediente principal; no marcas, no preparaciones (p. ej. con leche o hielo) y no café.
Odgovori: Manzanilla; Menta; Té verde; Té negro; Té de tilo; Té Earl Grey; Té de jazmín; Hibisco; Rooibos; Té blanco; Té chai; Té de jengibre; Poleo; Hierba luisa; Anís en infusión; Té de canela; Tomillo en infusión; Cola de caballo 🚀; Azahar 🚀

### K0906_01 – Nombra una marca de galletas que se venda en al menos dos países de la región.
Granice: Solo nombres de marca de galletas (no tipos de galleta, no chocolatinas ni bollería); la marca debe venderse en al menos dos de los países de la región.
Sumnjivo: malo odgovora (7)
Odgovori: Oreo; Chips Ahoy!; Lotus 🚀; McVitie's; LU; Tuc 🚀; Ritz

### K1001_01 – Nombra algo que la gente suele guardar en la guantera del coche.
Granice: Solo objetos físicos que se guardan habitualmente en la guantera; no detalles legales de documentos.
Odgovori: Mapa de carreteras; Gafas de sol; Pañuelos de papel; Chicles; Bolígrafo; Cargador de móvil; Encendedor; Linterna; Chaleco reflectante; Monedas; Toallitas húmedas; Gel hidroalcohólico; Mando de la puerta del garaje 🚀; Peluche 🚀

### K1001_02 – Nombra un accesorio para el interior del coche que se venda en tiendas de recambios o grandes superficies de Iberia.
Granice: Solo artículos que se colocan o se añaden dentro del coche; no recambios del motor ni accesorios exteriores.
Odgovori: Alfombrillas; Ambientador; Funda de asiento; Cubrevolante; Soporte para móvil; Cargador USB; Parasol; Organizador de maletero; Cubremaletero; Cojín lumbar; Posavasos; Cámara de salpicadero; Espejo para bebé; Protector de asiento para perros 🚀; Cortinilla lateral 🚀

### K1002_01 – Nombra un modelo de coche pequeño de ciudad conocido en toda Iberia.
Granice: Solo nombres de modelos de coches compactos urbanos (marca y modelo); una respuesta por modelo; no vale solo la marca ni modelos grandes o SUV.
Odgovori: Fiat 500; Fiat Panda; Renault Twingo; Renault Clio; Seat Ibiza; Opel Corsa; Ford Fiesta; Volkswagen up!; Toyota Aygo; Toyota Yaris; Kia Picanto; Hyundai i10; Ford Ka; Dacia Sandero; Mini Cooper; Fiat Punto; Smart Fortwo 🚀; Seat Mii; Peugeot 108; Citroën C1; Nissan Micra; Suzuki Swift; Peugeot 206; Renault Zoe 🚀

### K1002_02 – Nombra una marca de coches vendida en Iberia.
Granice: Fabricantes de coches (marcas), actuales o antiguas, que se vendieron o se venden en España, Portugal, Andorra o Gibraltar; no modelos sueltos.
Odgovori: SEAT; Renault; Peugeot; Citroën; Fiat; Opel; Ford; Volkswagen; Toyota; Mercedes-Benz; BMW; Audi; Škoda; Hyundai; Kia; Dacia; Nissan; Volvo; Tesla; Porsche; Alfa Romeo; Jaguar; Honda; Mazda; Mini; Jeep; Land Rover; Lexus; Suzuki; Mitsubishi; Chevrolet; DS Automobiles; MG; BYD; Subaru; Daewoo; Saab; Rover; Lancia; Ssangyong; Lada 🚀; Talbot 🚀

### K1003_01 – Name piezas del coche que se desgastan y hay que cambiar
Granice: Piezas mecánicas con vida útil limitada que se sustituyen de vez en cuando; no líquidos (aceite, refrigerante, líquido de frenos), no carrocería ni accesorios.
Odgovori: Neumáticos; Pastillas de freno; Discos de freno; Batería; Amortiguadores; Bujías; Correa de distribución; Escobillas del limpiaparabrisas; Filtro de aire; Filtro de aceite; Filtro de combustible; Filtro de habitáculo; Embrague; Bombillas; Rótulas; Correa de accesorios; Silentblocks 🚀; Pila de la llave del coche 🚀

### K1003_02 – Name marcas de gasolina o de aceite de motor que se venden en Iberia
Granice: Marcas de combustible o aceite de motor que se venden en estaciones de servicio o tiendas de España, Portugal, Andorra o Gibraltar; no fabricantes de coches ni otros productos.
Sumnjivo: preklapanje 0.40
Odgovori: Repsol; Shell; BP; Cepsa; Galp; Castrol; Mobil; Total; Valvoline; Elf; Motul; Liqui Moly; Fuchs; Q8 🚀; Petronas 🚀

### K1004_01 – Nombra algo que solemos guardar en el maletero del coche para el uso diario (compra, ocio, deporte, niños, mascotas), no equipo de emergencia como triángulo, chaleco, gato o rueda de repuesto.
Granice: Cuentan objetos guardados de forma habitual en el maletero; no cuentan equipo de avería o emergencia, ni cosas que solo se llevan en el coche de forma excepcional.
Odgovori: Bolsas de la compra; Paraguas; Manta; Mochila; Cochecito de bebé; Nevera portátil; Sillas plegables; Balón; Cubo; Pala de playa; Tabla de surf 🚀; Patinete plegable 🚀; Transportín para perro; Botas de agua; Chanclas de playa; Ropa de repuesto; Neceser; Bolsa de deporte; Maleta; Nombra herramientas de mano o eléctricas que suelen encontrarse en un garaje o taller doméstico, sin contar piezas de coche ni herramientas específicas del automóvil.; Martillo; Destornillador; Alicates; Taladro; Sierra; Llave inglesa; Flexómetro; Nivel de burbuja; Lijadora; Sierra de calar; Pistola de silicona; Berbiquí; Sargento; Escuadra; Cincel; Soldador; Atornillador; Tenazas

### K1005_01 – Name un aparato de casa que se carga o funciona con un cable USB
Granice: Aparatos domésticos que se cargan o alimentan por cable USB; no valen el cargador en sí ni aparatos sin USB
Odgovori: Teléfono móvil; Tablet; Auriculares inalámbricos; Reloj inteligente; Batería externa; Altavoz portátil; E-reader; Cámara de acción; Ratón inalámbrico; Afeitadora eléctrica; Cepillo de dientes eléctrico 🚀; Ventilador USB 🚀; Linterna; Lámpara de escritorio

### K1005_02 – Name un aparato de casa que se enchufa a la red eléctrica
Granice: Aparatos domésticos que se conectan a un enchufe de la red eléctrica; no valen aparatos solo con pilas o batería ni los de coche
Sumnjivo: preklapanje 0.37
Odgovori: Nevera; Lavadora; Lavavajillas; Horno; Microondas; Secadora; Secador de pelo; Plancha; Aspiradora; Televisor; Ordenador; Cafetera eléctrica; Hervidor de agua; Tostadora; Batidora; Aire acondicionado; Termo eléctrico 🚀; Radiador de aceite 🚀; Congelador

### K1006_01 – Nombra una marca de televisores, equipos de audio o electrónica de consumo para el hogar.
Granice: Solo nombres de fabricantes o marcas (no modelos ni tiendas); marcas que se venden en España, Portugal o Andorra; no marcas de electrodomésticos de cocina.
Sumnjivo: preklapanje 0.33
Odgovori: Samsung; LG; Sony; Philips; Panasonic; Bose; Sharp; Hisense; TCL; Toshiba; JBL; Yamaha; Sonos; Xiaomi; Pioneer; Denon; Grundig; Thomson; Bang & Olufsen; Harman Kardon; Marantz 🚀; Vestel 🚀; Onkyo; Technics

### K1006_02 – Nombra un aparato electrónico típico de un salón o sala de estar.
Granice: Aparatos electrónicos o eléctricos que suelen estar en un salón o sala de estar en España o Portugal; no muebles, no electrodomésticos de cocina ni de baño, no sistemas de calefacción.
Sumnjivo: preklapanje 0.31
Odgovori: Televisor; Consola de videojuegos; Altavoz inteligente; Barra de sonido; Router wifi; Decodificador; Reproductor Blu-ray; Equipo de música; Ordenador portátil; Tableta; Reproductor multimedia en streaming; Proyector; Tocadiscos 🚀; Robot aspirador 🚀; Lámpara inteligente; Enchufe inteligente