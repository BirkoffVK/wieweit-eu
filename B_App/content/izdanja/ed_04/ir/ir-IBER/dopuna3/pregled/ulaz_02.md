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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-IBER\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31903_01 – Nombra una marca de ropa o material deportivo que se venda en la península ibérica.
Granice: Vale cualquier marca de ropa, calzado o equipamiento deportivo, internacional o local, que se venda en España, Portugal, Andorra o Gibraltar. No valen tiendas que no tengan marca propia, ni nombres de deportistas o equipos.
Sumnjivo: preklapanje 0.30
Odgovori: Nike; Adidas; Puma; Reebok; Under Armour; New Balance; Asics; Joma; Kelme 🚀; Umbro; Kappa; Fila; Lotto 🚀; Diadora; Mizuno; Salomon; The North Face; Decathlon; Quechua; Munich; Victoria; Hummel; Le Coq Sportif; Ellesse; Champion; Speedo; Arena; Head; Wilson; Babolat; Yonex; Spalding; Mikasa; Quiksilver; Billabong; Rip Curl; Columbia

### D31904_01 – Nombra un objeto que se usa en la piscina o en la playa.
Granice: Cuentan objetos que se usan en una piscina o en la playa para nadar, tomar el sol o estar cómodo; no cuentan lugares, deportes ni personas.
Sumnjivo: preklapanje 0.46
Odgovori: Gafas de natación; Gorro de baño; Toalla; Chanclas; Bañador; Sombrilla; Crema solar; Flotador; Tumbona; Manguitos; Tabla de natación; Colchoneta hinchable; Gafas de sol; Cubo; Tapones para los oídos; Pala de playa; Ducha; Pelota; Máscara de buceo; Tubo de snorkel; Nevera portátil; Torreta de socorrista; Corcheras 🚀; Pinzas para la nariz 🚀

### D31905_01 – Nombra un deporte que se practica en la playa o sobre la arena.
Granice: Vale cualquier deporte que se juegue habitualmente en la arena o en la playa; no valen el surf ni la vela, que se practican en el agua, ni el tenis playa o el pádel playa, que son deportes de raqueta.
Sumnjivo: malo odgovora (5)
Odgovori: Voleibol de playa; Fútbol playa; Balonmano playa; Rugby playa 🚀; Sandboard 🚀

### D32002_01 – Nombra una raza de perro grande o gigante.
Granice: Vale cualquier raza conocida por su tamaño grande o gigante; no valen mestizos ni un perro concreto.
Odgovori: San Bernardo; Gran Danés; Mastín; Terranova; Rottweiler; Bullmastiff; Bernés de la montaña; Mastín del Pirineo; Gran Pirineo; Lebrel irlandés 🚀; Leonberger; Mastín napolitano 🚀; Dogo argentino; Alano; Komondor; Dogo canario

### D32006_01 – Nombra un animal que se suele tener como mascota en casa.
Granice: Solo animales que la gente tiene habitualmente como mascota en casa; no animales de granja ni salvajes.
Odgovori: Perro; Gato; Conejo; Hámster; Cobaya; Canario; Periquito; Pez dorado; Loro; Tortuga; Hurón; Rata; Chinchilla 🚀; Iguana 🚀; Jerbo; Agapornis; Cacatúa

### D32203_01 – Nombra una ley, principio o efecto físico con nombre fijo que se enseña en el colegio o instituto.
Granice: Cuentan solo leyes, principios y efectos de la física con nombre fijo (normalmente el de su descubridor) que se estudian en secundaria o bachillerato; no cuentan unidades, instrumentos, fórmulas sueltas ni conceptos de química o biología.
Odgovori: Principio de Arquímedes; Efecto fotoeléctrico; Leyes de Newton; Ley de la gravitación universal; Efecto invernadero; Efecto Doppler; Ley de Ohm; Ley de Hooke; Ley de Coulomb; Principio de Pascal; Ley de Boyle-Mariotte; Ley de Snell; Ley de Faraday; Efecto Venturi; Efecto Magnus 🚀; Principio de incertidumbre de Heisenberg; Efecto Joule; Ley de Gay-Lussac; Ley de Charles; Ley de Lenz 🚀; Ley de Kirchhoff; Principio de Fermat; Principio de Bernoulli; Efecto Coriolis; Ciclo de Carnot

### D32406_01 – Nombra una costumbre o un objeto tradicional de una boda en la región ibérica (España, Portugal, Andorra, Gibraltar).
Granice: Cuentan costumbres, rituales y objetos típicos que se usan o se hacen durante la boda; no cuentan lugares, comidas en general ni personas como padrinos o invitados.
Sumnjivo: preklapanje 0.40
Odgovori: Arras 🚀; Lluvia de arroz; Ramo de la novia; Lanzamiento del ramo; Liga de la novia; Lazo; Tarta nupcial; Brindis; Primer baile; Latas atadas al coche 🚀; Alianzas; Velo; Vestido blanco; Corte de la tarta; Serenata