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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0302_02 – Nombra una línea ferroviaria de montaña o de paisaje bonito en España o Portugal que atraiga a turistas.
Granice: Líneas con nombre propio; incluye cremalleras y líneas históricas o turísticas; no vale una sola estación ni la alta velocidad.
Sumnjivo: malo odgovora (8)
Odgovori: Cremallera de Núria; Cremallera de Montserrat; Tren de Sóller; Tren de la Fresa; Ferrocarril de Canfranc; Línea del Duero; Línea del Tua 🚀; Tren de los Ojos Negros 🚀

### K0303_01 – Nombra tipos de vehículos que se ven en las carreteras de Iberia
Granice: Vehículos que circulan por carretera o calle; no trenes, tranvías ni barcos.
Odgovori: coche; camión; autobús; autocar; furgoneta; moto; ciclomotor; bicicleta; tractor; camioneta; taxi; remolque; caravana; quad; patinete; tuk-tuk; ambulancia; coche de policía; camión de bomberos; grúa; hormigonera; máquina barredora 🚀; carro tirado por burro 🚀

### K0303_02 – Nombra infracciones de tráfico por las que te pueden multar o parar la policía en Iberia
Granice: Faltas al volante o con el vehículo que pueden acarrear multa o control policial en España, Portugal, Andorra o Gibraltar.
Odgovori: exceso de velocidad; conducir bajo los efectos del alcohol; conducir bajo los efectos de drogas; usar el móvil al volante; no llevar cinturón de seguridad; saltarse un semáforo en rojo; no respetar una señal de stop; aparcar en doble fila; aparcar en un vado; conducir sin carné; conducir sin seguro; circular sin ITV; adelantar en línea continua; circular en sentido contrario; no respetar la distancia de seguridad; no llevar chaleco reflectante; aparcar en plaza de discapacitados; circular con neumáticos lisos 🚀; conducir con auriculares puestos 🚀

### K0304_01 – Nombra un lugar o un trámite del aeropuerto por el que pasa todo viajero.
Granice: Vale cualquier paso, zona o servicio dentro del aeropuerto (terminal, controles, embarque, llegada, aparcamiento); no valen aerolíneas, aviones, ciudades ni tipos de vuelo.
Odgovori: Facturación; Control de seguridad; Puerta de embarque; Sala de embarque; Control de pasaportes; Aduana; Consigna de equipaje; Cinta de equipajes; Sala de llegadas; Duty free; Tienda de souvenirs; Cafetería; Restaurante; Sala VIP; Mostrador de información; Mostrador de alquiler de coches; Oficina de objetos perdidos; Pasarela telescópica 🚀; Capilla 🚀; Baños; Cajero automático; Oficina de cambio; Farmacia; Quiosco; Aparcamiento; Escaleras mecánicas; Estación de tren; Oficina de reclamaciones de equipaje; Punto de encuentro

### K0305_01 – Nombra algo que la gente hace mientras viaja en autobús, tranvía o metro.
Granice: Actividades de los pasajeros durante el viaje en la región. No cuentan las acciones de conductores o personal ni lo que se hace en las paradas.
Odgovori: Leer el periódico; Leer un libro; Escuchar música; Mirar el móvil; Hablar por teléfono; Dormir; Mirar por la ventana; Comer; Validar el billete 🚀; Escribir mensajes; Trabajar con el portátil; Hacer crucigramas; Hacer ganchillo 🚀

### K0305_02 – Nombra un objeto que llevan consigo los pasajeros en el autobús o el tranvía.
Granice: Objetos que los pasajeros traen a bordo, no animales ni equipamiento del vehículo.
Odgovori: Mochila; Bolsa de la compra; Paraguas; Maleta; Bolso; Carrito de bebé; Bicicleta plegable 🚀; Auriculares; Botella de agua; Periódico; Cesta; Maceta; Contrabajo 🚀

### K0401_01 – Nombra un lago o laguna natural de la península ibérica (España, Portugal, Andorra o Gibraltar) con una localidad conocida a la orilla
Granice: Sólo lagos naturales o lagunas grandes con una localidad con nombre en la orilla; el nombre del lago cuenta; los embalses no cuentan
Sumnjivo: malo odgovora (9)
Odgovori: Laguna de la Albufera; Lago de Sanabria; Estany de Banyoles; Laguna de Óbidos; Laguna de las Sete Cidades 🚀; Laguna de Gallocanta 🚀; Laguna de Fuente de Piedra; Laguna das Furnas; Lagoa de Melides

### K0401_02 – Nombra un embalse o pantano artificial de la península ibérica (España, Portugal o Andorra) creado por una presa
Granice: Sólo lagos artificiales creados por una presa; los lagos naturales y las lagunas no cuentan
Odgovori: Embalse de Alqueva; Embalse de Buendía; Embalse de Entrepeñas; Embalse de Riaño 🚀; Embalse de Mequinenza 🚀; Embalse de La Serena; Embalse de Alcántara; Embalse de Castelo de Bode; Embalse de Contreras; Embalse de Ricobayo; Embalse de Sau; Embalse de Yesa; Embalse de Valdecañas

### K0402_02 – Nombra gargantas, cañones o cuevas naturales que visitan turistas en España, Portugal, Andorra o Gibraltar
Granice: Solo cuentan gargantas, cañones y cuevas naturales abiertos a visitas turísticas. No cuentan túneles, minas ni construcciones artificiales.
Odgovori: Cueva de Altamira; Desfiladero de los Gaitanes; Cuevas del Drach; Cueva de Nerja; St Michael's Cave; Cañón de Añisclo; Garganta del Cares; Cueva de El Soplao; Hoces del Duratón; Cañón del río Lobos; Cueva de Valporquero; Jameos del Agua 🚀; Passadiços do Paiva 🚀; Cuevas de Artà; Grutas de Mira de Aire; Cueva de los Verdes; Garganta de los Infiernos; Desfiladero de La Hermida; Gorham's Cave Complex; Hoces del Cabriel

### K0403_02 – Nombra una península o un cabo de Iberia.
Granice: Cuentan penínsulas y cabos o promontorios con nombre propio en España, Portugal o Gibraltar; no cuentan islas, ciudades ni regiones.
Odgovori: Península Ibérica; Cabo de Finisterre; Cabo de Gata; Cabo de San Vicente; Cabo da Roca; Cabo Trafalgar; Cabo Ortegal; Cap de Creus; Cabo de Palos; Cabo Espichel; Cabo de la Nao; Cabo de Peñas; Cap de Formentor; Península de Setúbal; Península de Troia 🚀; Punta Europa 🚀

### K0404_01 – Nombra un bosque, selva o zona forestal extensa con nombre propio de la región.
Granice: Bosques, selvas o zonas forestales con nombre propio; un árbol suelto o un parque no cuentan.
Odgovori: Selva de Irati; Los Alcornocales; Pinhal de Leiria; Mata Nacional do Buçaco; Bosque de Muniellos; Montes de Valsaín; Selva de Oza; Hayedo de Montejo; Hayedo de Tejera Negra; Monte del Pardo 🚀; Bosque de Oma 🚀

### K0404_02 – Nombra un valle con nombre propio de la región.
Granice: Valles de ríos o de montaña con nombre propio; regiones enteras y cordilleras no cuentan.
Odgovori: Valle del Duero; Valle del Ebro; Valle del Guadalquivir; Valle de Ordesa; Valle del Jerte; Valle de Arán 🚀; Valle del Baztán; Valle del Roncal; Valle de Lozoya; Valle del Tiétar; Valle del Côa; Valle del Mondego; Vall de Madriu-Perafita-Claror 🚀; Vall d'Incles

### K0405_01 – Nombra un animal salvaje en peligro de extinción o protegido en la región ibérica.
Granice: Solo animales salvajes que estén amenazados o protegidos por ley; no mascotas ni animales de granja, y no hace falta que vivan en un parque nacional.
Odgovori: Lince ibérico; Oso pardo; Lobo ibérico; Quebrantahuesos; Cigüeña negra; Águila imperial ibérica; Águila perdicera; Urogallo cantábrico; Desmán ibérico 🚀; Visón europeo 🚀; Avutarda; Tortuga boba; Nutria; Galápago europeo; Galápago leproso; Fartet; Mariposa isabelina

### K0405_02 – Nombra un espacio natural protegido de la región ibérica que no sea un parque nacional.
Granice: Parques naturales, reservas naturales o reservas de la biosfera con nombre propio; no parques nacionales. Vale en cualquier país de la región.
Odgovori: Sierra de Grazalema; Serra da Estrela; Montseny; Cabo de Gata-Níjar; Urdaibai; Ria Formosa; Sintra-Cascais; Arrábida; Sierras de Cazorla, Segura y Las Villas; Somiedo; Redes; Gorbeia; Los Alcornocales; Sierra de Aracena y Picos de Aroche; Albufera; Douro Internacional 🚀; Upper Rock 🚀; Alt Pirineu; Tejo Internacional

### K0502_01 – Nombra una ciudad europea a la que mucha gente de España, Portugal, Andorra o Gibraltar viaja de escapada de fin de semana.
Granice: Solo ciudades (no países ni regiones); vale cualquier ciudad de Europa, también de la propia región.
Odgovori: París; Londres; Roma; Ámsterdam; Praga; Berlín; Viena; Budapest; Lisboa; Oporto; Barcelona; Madrid; Sevilla; Granada; Málaga; Valencia; Florencia; Venecia; Milán; Nápoles; Múnich; Bruselas; Brujas 🚀; Dublín; Edimburgo; Atenas; Cracovia 🚀; Zúrich; Niza; Salzburgo; Estocolmo; Copenhague

### K0601_01 – Nombra una herramienta de mano para trabajar en el jardín o en el campo.
Granice: Solo herramientas manuales, sin motor ni eléctricas (no cortacésped, motosierra ni desbrozadora).
Odgovori: Azada; Pala; Rastrillo; Tijeras de podar; Regadera; Hoz; Horca; Pico; Guadaña; Serrucho de poda; Podón; Escardillo; Tijera de setos; Pulverizador de mano; Plantador 🚀; Legón 🚀

### K0602_02 – Nombra una máquina o vehículo que se usa en una explotación agrícola.
Granice: Vehículos y máquinas de la finca o de la granja; no herramientas manuales (azada, pala, tijeras).
Odgovori: tractor; cosechadora; arado; remolque agrícola; sembradora; cultivador; segadora; empacadora; pulverizador; grada; cargadora; ordeñadora; abonadora; trilladora 🚀; aventadora 🚀

### K0603_01 – Nombra un material con el que se cubre el tejado o la fachada exterior de un edificio.
Granice: Cuenta cualquier material usado como capa visible sobre un tejado o una fachada exterior. No cuenta el material interior de paredes, como pintura o papel pintado, ni los ladrillos o bloques de la estructura.
Odgovori: Teja; Pizarra; Fibrocemento; Zinc; Cobre; Chapa de acero galvanizado; Revoco; Azulejo 🚀; Lámina asfáltica 🚀; Policarbonato

### K0603_02 – Nombra un producto que se usa para pegar, rellenar huecos o sellar juntas en la construcción.
Granice: Cuenta cualquier pegamento, masilla, sellador o relleno usado en obra para unir piezas, tapar grietas u obturar juntas. No cuenta herramientas, clavos, tornillos ni pinturas.
Odgovori: Silicona; Pegamento; Cemento cola; Mortero; Espuma de poliuretano 🚀; Masilla; Cola de carpintero; Cola de contacto; Resina epoxi; Lechada de juntas; Cola de conejo 🚀; Sellador acrílico

### K0604_01 – Nombra una pieza de herraje de puerta o ventana.
Granice: Cuentan bisagras, cerraduras, manillas, pomos, pestillos, cerrojos y similares de puertas y ventanas; no cuentan el marco, el cristal ni la puerta o ventana en sí.
Odgovori: Bisagra; Cerradura; Manilla; Pomo; Cerrojo; Pestillo; Picaporte; Cierrapuertas; Bombín; Escudo; Resbalón; Falleba 🚀; Compás 🚀; Cremona; Bisagra continua