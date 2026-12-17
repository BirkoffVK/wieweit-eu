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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Nombra una cascada natural famosa de la península ibérica.
Granice: Solo cascadas naturales; no cuentan presas, fuentes ni saltos artificiales.
Sumnjivo: malo odgovora (6)
Odgovori: Cola de Caballo; Salto del Nervión; Chorros del Río Mundo; Cascata do Arado; Fervenza do Ézaro 🚀; Cascata da Fraga da Pena 🚀

### K0101_03 – Nombra un canal navegable o artificial de la península ibérica.
Granice: Canales artificiales o ríos canalizados para navegación o riego; no cuentan ríos naturales.
Sumnjivo: malo odgovora (8)
Odgovori: Canal de Castilla; Canal Imperial de Aragón; Canal de Urgell; Canal de Isabel II 🚀; Canal de Amposta; Canal Bajo del Guadalquivir; Canal de Navarra; Canal de Mira 🚀

### K0102_04 – Nombra una ciudad con un casco antiguo famoso.
Granice: Solo ciudades, no pueblos. El casco antiguo debe ser una atracción conocida; no cuentan barrios antiguos poco visitados.
Sumnjivo: preklapanje 0.43
Odgovori: Toledo; Granada; Lisboa; Sevilla; Salamanca; Córdoba; Santiago de Compostela; Oporto; Segovia; Ávila; Barcelona; Girona; Valencia; Coimbra; Évora; Tarragona; Cáceres; Cádiz; Alcalá de Henares; Cuenca 🚀; Guimarães 🚀

### K0103_01 – Nombra una localidad de la región cuyo nombre incluya un santo (San, Santa, Sant, Santo, São o similar); no calles, edificios ni accidentes geográficos.
Granice: 
Odgovori: Santiago de Compostela; San Sebastián; San Fernando; San Lorenzo de El Escorial; San Javier; San Vicente de la Barquera; Sant Cugat del Vallès; Sant Feliu de Llobregat; Sant Julià de Lòria; Santa Coloma 🚀; Santo Domingo de la Calzada 🚀; Santa Maria da Feira; São João da Madeira; São Pedro do Sul; Santiago do Cacém; São Brás de Alportel; São Martinho do Porto

### K0103_02 – Nombra una localidad de la región cuyo nombre contenga una palabra para «puente» (Puente, Ponte, Pont o similar); no puentes ni monumentos en sí.
Granice: 
Odgovori: Pontevedra; Puente la Reina; Ponte de Lima; Puente Genil; Pontedeume; Ponteareas; Ponte da Barca; Ponte de Sor; Puente del Arzobispo; Pont de Suert 🚀; Pont de Vilomara i Rocafort; Pontecesures 🚀

### K0103_03 – Nombra una localidad de la región cuyo nombre contenga una palabra para «monte», «montaña», «sierra», «puig» o «colina» en cualquier lengua local; no montañas ni sierras sin población.
Granice: 
Odgovori: Montblanc; Puigcerdà; Montalegre; Monte Gordo; Montemor-o-Novo; Montemor-o-Velho; Monte Real; Montoro; Montemayor; Monteagudo 🚀; Montcada i Reixac; Montmeló; Montalbán; Montijo 🚀; Montanejos; Montesa; Puigpelat

### K0104_01 – Nombra un pico o montaña concreta con nombre propio de la península ibérica o de sus islas (no una cordillera ni una sierra entera). Cuenta si es muy alto o muy conocido.
Granice: 
Odgovori: Teide; Aneto; Mulhacén; Veleta; Monte Perdido; Posets; Puigmal; Pedraforca; Almanzor; Peñalara; Moncayo; Naranjo de Bulnes 🚀; Coma Pedrosa; Pico da Estrela; Pico Ruivo; Pico 🚀; Peñón de Gibraltar; Montserrat

### K0104_02 – Nombra una región histórica o tradicional de la península ibérica o de sus islas, con nombre antiguo o regional (no un país entero). Cuentan también las comarcas tradicionales de una provincia.
Granice: 
Odgovori: Castilla; Andalucía; Galicia; Extremadura; Aragón; Navarra; Cataluña; Asturias; La Mancha; Algarve; Alentejo; Ribatejo; Trás-os-Montes; Entre-Douro-e-Minho; Bierzo; Vasconia; Maragatería 🚀; Sayago 🚀; Alcarria; La Rioja

### K0104_03 – Nombra un parque nacional oficialmente protegido de la península ibérica o de sus islas (no parques naturales, regionales ni reservas).
Granice: 
Odgovori: Doñana; Teide; Picos de Europa; Ordesa y Monte Perdido; Peneda-Gerês; Timanfaya 🚀; Sierra Nevada; Aigüestortes i Estany de Sant Maurici; Cabrera; Garajonay; Caldera de Taburiente; Monfragüe 🚀; Cabañeros; Tablas de Daimiel; Islas Atlánticas de Galicia; Sierra de Guadarrama

### K0105_01 – Nombra estaciones de esquí de la península ibérica
Granice: Estaciones de esquí o de nieve en España, Andorra o Portugal; no cuentan pueblos ni montañas sin pistas.
Odgovori: Baqueira-Beret; Sierra Nevada 🚀; Formigal; Grandvalira; La Molina; Candanchú; Astún; Navacerrada; Vallnord; Cerler; Boí Taüll; Panticosa; La Covatilla; Valdesquí; Alto Campoo; Penhas da Saúde 🚀; Ordino Arcalís; Valdelinares; Javalambre

### K0105_02 – Nombra localidades costeras de Iberia conocidas por sus playas y vacaciones de verano
Granice: Localidades o ciudades costeras de España o Portugal; no playas sueltas, no pueblos de pesca pequeños.
Odgovori: Benidorm; Marbella; Albufeira; Lloret de Mar; Salou; Torremolinos; Cascais; Sitges; Nerja; Cambrils; Portimão; Lagos; Vilamoura; Estoril; Torrevieja; Gandía; Peñíscola; Nazaré 🚀; Sant Antoni de Portmany 🚀; Costa da Caparica; Oropesa del Mar; Benicàssim; Roquetas de Mar; Quarteira; Calella; Estepona; Mojácar

### K0105_03 – Nombra pequeños pueblos pesqueros o puertos costeros de Iberia
Granice: Pueblos o puertos pequeños en la costa de España o Portugal; no ciudades grandes, no playas ni resorts turísticos grandes.
Odgovori: Cadaqués; Cudillero 🚀; Combarro 🚀; Olhão; Ericeira; Sesimbra; Carvoeiro; Lekeitio; Getaria; Mundaka; Muros; Garrucha; Peniche; Ferragudo; Ondarroa; Cedeira; Burgau

### K0105_04 – Nombra playas o calas famosas de Iberia
Granice: Playas, calas o bahías con nombre propio en España o Portugal; no ciudades ni pueblos enteros.
Odgovori: Playa de La Concha; Barceloneta; Praia da Rocha; Praia da Marinha; Playa de Las Catedrales; Playa de la Malvarrosa; Praia da Falésia; Benagil; Cala Comte; Es Trenc; Ses Illetes; Praia do Camilo 🚀; Playa de Rodas 🚀; Playa de Zurriola; Playa de Ondarreta; Playa de Los Lances; Playa de Bolonia; Playa de Samil; Playa de Matalascañas; Playa del Silencio; Playa de Mónsul

### K0106_01 – Nombra una ciudad o municipio de España o Portugal conocido sobre todo por su industria pesada (siderurgia, química, minería o astilleros).
Granice: Cuenta solo localidades con industria pesada reconocida. No cuentan las grandes ciudades por su peso general, ni la industria textil, alimentaria o ligera.
Sumnjivo: preklapanje 0.37
Odgovori: Gijón; Huelva; Tarragona; Vigo; Ferrol; Cartagena; Avilés; Sagunto; Puertollano; Ponferrada; Linares 🚀; Langreo; Mieres; Sestao; Barakaldo; Setúbal; Barreiro; Sines; Estarreja 🚀

### K0202_01 – Nombra un puerto de montaña de Iberia.
Granice: Solo pasos de montaña con nombre (puerto, collado, col) en España, Portugal o Andorra; no montañas, cordilleras, carreteras ni túneles.
Odgovori: Puerto de Navacerrada; Puerto de Somosierra; Puerto de Pajares; Puerto de Piedrafita; Puerto del Pico; Puerto de Somport; Puerto del Escudo; Puerto de Leitariegos; Puerto de la Morcuera; Puerto de Cotos; Puerto de Tornavacas; Puerto de Piqueras; Port d'Envalira 🚀; Port de la Bonaigua 🚀

### K0202_02 – Nombra un pueblo de montaña conocido por los turistas en Iberia.
Granice: Pueblos o aldeas situados en zonas de montaña (Pirineos, Picos de Europa, Sierra Nevada, Gredos, Serra da Estrela, Andorra, Serra de São Mamede…); no ciudades, no pueblos de costa; solo España, Portugal y Andorra.
Odgovori: Benasque; Torla; Vielha; Bielsa; Bulnes 🚀; Potes; Valldemossa; Monsanto 🚀; Piódão; Marvão; Capileira; Pampaneira; Sotres; Ordino; Canillo

### K0203_01 – Name una capital de un país fuera de Europa.
Granice: Vale cualquier capital de un país que esté por completo fuera de Europa. No cuentan ciudades que no son capital. No cuentan capitales de países europeos ni de países transcontinentales (p. ej. Ankara, Moscú, Nicosia, Tiflis, Bakú).
Odgovori: Washington D.C.; Ciudad de México; Buenos Aires; Brasilia; Lima; Bogotá; Santiago de Chile; Caracas; La Habana; Quito; La Paz; Sucre; Asunción; Montevideo; Panamá; San José; Managua; Tegucigalpa; San Salvador; Ciudad de Guatemala; Santo Domingo; Puerto Príncipe; Kingston; Ottawa; Canberra 🚀; Wellington 🚀; Tokio; Pekín; Seúl; Pyongyang; Taipéi; Ulán Bator; Manila; Yakarta; Kuala Lumpur; Singapur; Bangkok; Hanói; Phnom Penh; Vientián; Nueva Delhi; Katmandú; Daca; Colombo; Islamabad; Kabul; Teherán; Bagdad; Damasco; Beirut; Ammán; Riad; Abu Dabi; Doha; Kuwait; Astaná; Taskent; El Cairo; Argel; Túnez; Rabat; Trípoli; Jartum; Dakar; Acra; Abuya; Yamena; Addis Abeba; Nairobi; Kampala; Dodoma; Kinsasa; Luanda; Lusaka; Harare; Maputo; Pretoria; Ciudad del Cabo; Antananarivo; Mogadiscio; Port Moresby; Suva

### K0301_01 – Name marcas de combustible con gasolineras en las carreteras de España, Portugal, Andorra o Gibraltar.
Granice: Solo marcas con estaciones de servicio o surtidores en la región; no fabricantes sin gasolineras ni tiendas sin surtidores.
Odgovori: Repsol; Cepsa; BP; Shell; Galp; Esso; TotalEnergies; Avia; Q8 🚀; Carrefour; Ballenoil 🚀; Plenoil; Petronor; Alcampo; Disa

### K0301_02 – Name túneles de carretera con nombre propio por los que circulan coches en la península ibérica o en los Pirineos.
Granice: Solo túneles viarios con nombre propio en España, Portugal o Andorra; no ferroviarios ni de metro.
Sumnjivo: malo odgovora (8)
Odgovori: Guadarrama; Cadí; Vielha; Vallvidrera; Bielsa; Somport 🚀; Marão; Marquês 🚀

### K0302_01 – Nombra un oficio o puesto de trabajo en el ferrocarril, en estaciones, en la vía o a bordo de los trenes de España o Portugal.
Granice: Solo puestos de personal ferroviario (estaciones, vía, trenes); no empresas, no nombres de trenes, no trabajos fuera del ferrocarril.
Odgovori: Maquinista; Revisor; Interventor; Jefe de estación; Jefe de tren; Taquillero; Mozo de estación; Guardagujas 🚀; Jefe de circulación; Señalero; Peón de vía; Azafata 🚀