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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0605_01 – Nombra una obra de infraestructura vial o hidráulica, como un puente, un túnel, una presa o una carretera.
Granice: Solo grandes obras de ingeniería civil (puentes, túneles, presas, vías y sus elementos); no edificios, no vehículos y no máquinas de obra.
Odgovori: puente; túnel; presa; carretera; autopista; autovía; viaducto; acueducto; rotonda; paso elevado; paso subterráneo; paso a nivel; pasarela; dique; vía férrea; calzada; esclusa 🚀; azud 🚀

### K0605_02 – Nombra una parte estructural o un elemento constructivo de una casa, como el tejado, una pared o una viga.
Granice: Solo elementos fijos del edificio (estructura, cerramientos, cubierta, accesos); no muebles, no instalaciones (agua, luz, gas) y no habitaciones.
Odgovori: tejado; pared; viga; pilar; columna; cimientos; suelo; fachada; ventana; puerta; escalera; chimenea; balcón; teja; canalón; bóveda; azotea; sótano; tabique; peldaño; dintel; alféizar; forjado; bajante; umbral; cumbrera; jamba; alero 🚀; zócalo 🚀

### K0606_01 – Nombra un tipo de lámpara o luminaria para una vivienda.
Granice: Lámparas y luminarias de techo, pared, suelo o mesa dentro de casa; no bombillas, no marcas, no interruptores ni enchufes.
Odgovori: Lámpara de techo; Lámpara de pie; Lámpara de sobremesa; Araña; Aplique; Lámpara colgante; Flexo; Foco empotrado; Tira LED; Lámpara de noche; Lámpara de lectura; Lámpara de lava 🚀; Foco de carril; Lámpara de pinza; Quinqué; Candil 🚀

### K0606_02 – Nombra un revestimiento o acabado decorativo para paredes interiores.
Granice: Papeles, enlucidos, pinturas, revestimientos y decoraciones de pared, incluido el arte mural; no suelos, no techos y no marcas comerciales.
Odgovori: Papel pintado; Azulejo; Gotelé; Pintura plástica; Yeso; Pladur; Mosaico; Ladrillo visto; Mural; Grafiti; Enlucido; Estuco veneciano; Microcemento; Encalado; Gresite; Friso; Corcho; Piedra natural; Fresco; Tapiz; Pintura de pizarra 🚀; Pintura al silicato; Estarcido; Esgrafiado 🚀

### K0701_01 – Name un oficio que viene a casa a reparar o instalar algo.
Granice: Solo oficios que acuden a la casa del cliente para reparar o instalar algo; no tiendas, talleres ni empresas sin visita a domicilio.
Odgovori: fontanero; electricista; cerrajero; carpintero; pintor; albañil; técnico de aire acondicionado; técnico de calefacción; técnico de electrodomésticos; cristalero; exterminador de plagas; antenista; tejador; instalador de persianas; deshollinador 🚀; afinador de pianos 🚀

### K0702_01 – Nombra una enfermedad o dolencia frecuente que casi todo el mundo conoce.
Granice: Enfermedades y dolencias habituales; no síndromes ni enfermedades raras de especialistas, y no síntomas sueltos como fiebre o tos.
Odgovori: gripe; resfriado; migraña; alergia; diabetes; hipertensión; varicela; sarampión; paperas; gastroenteritis; asma; bronquitis; neumonía; otitis; faringitis; conjuntivitis; sinusitis; lumbalgia; anemia; artrosis; osteoporosis; cistitis; herpes labial; tortícolis; acné; cálculos renales; hepatitis; dermatitis; orzuelo 🚀; pie de atleta 🚀

### K0702_02 – Nombra un tipo de médico según su especialidad, que casi todo el mundo conoce.
Granice: Médicos por área de especialización conocidos en toda la región; no enfermeros, técnicos ni otros profesionales sanitarios sin título de médico.
Odgovori: cardiólogo; dermatólogo; pediatra; ginecólogo; psiquiatra; oftalmólogo; otorrinolaringólogo; traumatólogo; neurólogo; urólogo; oncólogo; cirujano; médico de familia; endocrinólogo; reumatólogo; neumólogo; gastroenterólogo; geriatra; alergólogo; anestesista; radiólogo; nefrólogo; hematólogo; internista; podólogo 🚀; proctólogo 🚀

### K0703_01 – Nombra un oficio tradicional que hoy casi ha desaparecido.
Granice: Debe ser una profesión que fue común en el pasado en España o Portugal y que hoy es rara o ya no existe. No valen oficios modernos ni los que siguen siendo habituales.
Odgovori: aguador; lavandera; farolero; sereno; afilador; pregonero; lechero; hielero 🚀; carbonero; telefonista; limpiabotas; cerillero 🚀; esquilador

### K0703_02 – Nombra un oficio artesanal que fabrica, teje o repara tejidos, ropa o alfombras.
Granice: Debe ser un oficio artesanal relacionado con hacer, reparar o decorar tela, prendas o alfombras. No valen oficios que trabajan con madera, metal o cuero.
Odgovori: sastre; costurera; tejedor; bordador; modista; tapicero; hilandero; encajero 🚀; sombrerero; zurcidora; calcetero 🚀; colchonero; alfombrero

### K0705_01 – Nombra un documento de uso diario en empresas o entre particulares, como una factura o un contrato.
Granice: Documentos de uso diario en empresas o entre particulares. No valen documentos de identidad, libros ni cartas.
Sumnjivo: malo odgovora (8)
Odgovori: Factura; Contrato; Recibo; Presupuesto; Nómina; Pagaré; Albarán 🚀; Letra de cambio 🚀

### K0705_02 – Nombra una forma de pago o un servicio para mover dinero que se use en la región.
Granice: Medios de pago y servicios de dinero de uso común. No valen bancos concretos, monedas ni cajeros.
Odgovori: Tarjeta de crédito; Tarjeta de débito; Efectivo; Transferencia bancaria; Cheque; Bizum; PayPal; Apple Pay; MB Way; Google Pay; Domiciliación bancaria; Pago sin contacto; Revolut; Western Union 🚀; Paysafecard 🚀

### K0706_01 – Nombra una pieza o un dispositivo de un ordenador o de un teléfono móvil.
Granice: Solo hardware (piezas físicas o aparatos del ordenador o del teléfono); no programas, no aplicaciones, no marcas comerciales.
Odgovori: Procesador; Placa base; Memoria RAM; Disco duro; Disco SSD 🚀; Tarjeta gráfica; Batería; Pantalla; Teclado; Ratón; Altavoz; Micrófono; Cámara; Ventilador; Fuente de alimentación; Puerto USB; Tarjeta SIM; Antena; Lector de huellas; Sensor de proximidad 🚀

### K0706_02 – Nombra un tipo de archivo informático, identificado por su extensión.
Granice: Archivos de datos (documento, imagen, audio, vídeo, comprimido, programa); no carpetas, no programas concretos, no nombres de sistemas operativos.
Odgovori: PDF; Word (DOCX); Excel (XLSX); PowerPoint (PPTX); JPG; PNG; GIF; MP3; MP4; WAV; ZIP; RAR; TXT; CSV; HTML; SVG; ISO; EXE; TTF 🚀; ICS 🚀

### K0801_01 – Name un plato que se hornea o asa en el horno y que se conoce en toda la región.
Granice: Solo platos completos (no ingredientes sueltos ni aparatos). Debe ser conocido en varios países de la región.
Odgovori: Cochinillo asado; Cordero asado; Pastel de nata; Pollo asado; Lasaña; Pizza; Bacalao al horno; Empanada; Pescado a la sal 🚀; Arroz al horno 🚀

### K0801_02 – Name una marca de electrodomésticos que se vende en toda la región.
Granice: Solo nombres de marcas de electrodomésticos (fabricantes), no tiendas ni productos individuales. Debe venderse en varios países de la región.
Odgovori: Bosch; Siemens; Philips; Moulinex; Tefal; Rowenta; Taurus; Balay 🚀; Teka; Samsung; LG; Whirlpool; Electrolux; Zanussi; Beko; Candy; Hoover; Smeg; Kenwood; Braun; De'Longhi; Jata 🚀; Orbegozo; Cecotec

### K0802_01 – Nombra un alimento que se cocina en sartén.
Granice: Solo alimentos o ingredientes sueltos, no platos completos ni recetas; cuenta cada alimento una sola vez.
Odgovori: Huevo; Cebolla; Pollo; Carne de ternera; Filete; Pimiento; Chorizo; Salchicha; Hamburguesa; Gamba; Calamar; Champiñón; Patata; Berenjena; Calabacín; Bacalao; Morcilla; Panceta; Lomo de cerdo; Tomate; Hígado 🚀; Sepia 🚀

### K0802_02 – Nombra un alimento que se cuece en agua hirviendo o a fuego lento.
Granice: Solo alimentos que se hierven o cuecen en agua o caldo, no platos completos como cocidos o sopas; cuenta cada alimento una sola vez.
Odgovori: Patata; Huevo; Arroz; Pasta; Garbanzo; Alubia; Lenteja; Pulpo; Bacalao; Coliflor; Brócoli; Zanahoria; Judía verde; Calabacín; Espárrago; Maíz; Gamba; Bogavante; Mejillón; Lengua 🚀; Castaña 🚀

### K0803_01 – Nombra un animal pequeño o un insecto que vive en un jardín o aparece en él en la península ibérica.
Granice: Cuentan insectos, arácnidos, moluscos, reptiles, anfibios y pequeños mamíferos que viven en jardines o los visitan; no cuentan mascotas, animales de granja ni plantas.
Sumnjivo: preklapanje 0.33
Odgovori: mariquita; abeja; mariposa; hormiga; caracol; lombriz; araña; lagartija; babosa; erizo; topo; rana; sapo; escarabajo; grillo; libélula; avispa; ratón; cigarra; abejorro; pulgón; cochinilla; luciérnaga; mantis religiosa; musaraña; salamanquesa 🚀; tijereta 🚀

### K0803_02 – Nombra una flor que se cultiva en jardines o macetas en la península ibérica.
Granice: Cuentan flores ornamentales que se cultivan en jardines o macetas; no cuentan árboles, arbustos, hortalizas, hierbas aromáticas ni césped.
Odgovori: rosa; margarita; clavel; tulipán; geranio; girasol; azucena; violeta; pensamiento; narciso; crisantemo; petunia; begonia; dalia; amapola; hortensia; lirio; caléndula; cala; jacinto; gladiolo; camelia; prímula; agapanto; áster; capuchina 🚀; dedalera 🚀

### K0804_01 – Nombra un mueble o una pieza de ropa de cama que se encuentre en un dormitorio
Granice: Solo muebles y ropa de cama del dormitorio; no cuarto de baño, salón ni cocina
Odgovori: Cama; Colchón; Almohada; Sábana; Manta; Edredón; Armario; Mesilla de noche; Cómoda; Tocador 🚀; Cabecero; Somier; Colcha; Funda de almohada; Cojín; Espejo; Baúl; Chifonier 🚀