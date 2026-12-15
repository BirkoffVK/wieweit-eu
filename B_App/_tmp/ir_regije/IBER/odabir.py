# IBER: pregled 14. 12. 2026 - VAN: duplikati (termas, otoci, dvorci, embutidos, gradovi), mali zatvoreni skupovi i pitanja vezana uz jedan jezik/zemlju;
# DOPUNA: dugi rep s naglaskom na Portugal (+ Andora, otoci); IZBACI: netocni odgovori.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [0, 3, 4, 6, 7, 10, 13, 14, 23, 45, 49, 51, 61, 62, 104, 116, 121, 124, 125, 146, 160, 161, 162, 177]
FRAGE = {}
GRENZEN = {}
IZBACI = {
    82: ['José Saramago'],
    120: ['SL Benfica'],
}


def L(*xs, b=3):
    return [(x, [], b) for x in xs]


DOPUNA = {
    # termas
    1: L('São Pedro do Sul', 'Caldas do Gerês', 'Caldas das Taipas', 'Monção', 'Lanjarón', 'Alange', 'La Toja', 'Caldes de Boí', 'Baños de Montemayor', 'Fortuna', 'Cestona', 'Ledesma', 'Sant Hilari Sacalm'),
    # vino
    2: L('Trás-os-Montes', 'Lisboa', 'Távora-Varosa', 'Lafões', 'Palmela', 'Bucelas', 'Carcavelos', 'Algarve', 'Beira Interior', 'Açores', 'Óbidos', 'Biscoitos', 'Lagoa', 'Tavira', 'Lagos', 'Portimão', 'Encostas d\'Aire', 'Txakoli', 'Calatayud', 'Terra Alta', 'Alella', 'Pla de Bages', 'Almansa', 'Manchuela', 'Yecla', 'Bullas', 'Manzanilla-Sanlúcar de Barrameda', 'Valdeorras', 'Ribeira Sacra', 'Méntrida', 'Cigales', 'Arlanza', 'Ribera del Guadiana', 'Valle de la Orotava', 'El Hierro', 'La Palma', 'Abona', 'Ycoden-Daute-Isora', 'Valencia', 'Vinos de Madrid', 'Uclés', 'Ribera del Júcar', 'Tarragona'),
    # ciudad junto a un rio
    5: L('Tomar', 'Amarante', 'Peso da Régua', 'Mértola', 'Silves', 'Portimão', 'Constância', 'Aranjuez', 'Talavera de la Reina', 'Haro', 'Calahorra', 'Tudela', 'Miranda de Ebro', 'Aranda de Duero', 'Palencia', 'Lleida', 'Ponte de Lima', 'Barcelos', 'Alcalá de Henares', 'Caminha', 'Valença'),
    # frontera
    8: L('Elvas', 'Chaves', 'Bragança', 'Vilar Formoso', 'Caminha', 'Monção', 'Melgaço', 'Ayamonte', 'Badajoz', 'Verín', 'A Guarda', 'Puigcerdà', 'Portbou', 'Olivenza', 'Fuentes de Oñoro', 'Valencia de Alcántara', 'Miranda do Douro', 'Castro Marim', 'Campo Maior', 'Pas de la Casa', 'Sant Julià de Lòria'),
    # aeropuertos
    9: L('Santander', 'Asturias', 'Vigo', 'A Coruña', 'Vitoria', 'Pamplona', 'Almería', 'Jerez', 'Granada', 'Murcia', 'Zaragoza', 'Valladolid', 'San Sebastián', 'La Palma', 'El Hierro', 'La Gomera', 'Melilla', 'Badajoz', 'Salamanca', 'Córdoba', 'Castellón', 'Porto Santo', 'Horta', 'Santa Maria', 'Terceira', 'Flores', 'Pico', 'São Jorge', 'Corvo', 'Tenerife Norte', 'León', 'Beja', 'Bragança', 'Vila Real', 'Cascais', 'Burgos', 'Albacete'),
    # puertos
    11: L('Peniche', 'Matosinhos', 'Lagos', 'Portimão', 'Faro', 'Horta', 'Angra do Heroísmo', 'Santa Cruz de la Palma', 'Vilagarcía de Arousa', 'Pasaia', 'Marín', 'Motril', 'Melilla', 'Ceuta', 'Arrecife', 'Tavira', 'Olhão', 'Sesimbra'),
    # puentes
    12: L('Ponte da Arrábida', 'Ponte Infante Dom Henrique', 'Ponte de Lima', 'Puente de Vizcaya', 'Puente de Alcántara', 'Puente de Piedra de Zaragoza', 'Puente del Alamillo', 'Puente de la Barqueta', 'Puente de Isabel II', 'Puente del Milenio', 'Ponte Maria Pia', 'Puente de Segovia', 'Puente de Toledo', 'Puente de Rande', 'Puente Romano de Mérida', 'Ponte de Barca'),
    # sierras
    16: L('Serra do Marão', 'Serra da Arrábida', 'Serra de Sintra', 'Serra do Caramulo', 'Serra de Montemuro', 'Serra de São Mamede', 'Serra do Alvão', 'Serra da Lousã', 'Serra de Aire e Candeeiros', 'Serra do Açor', 'Serra da Peneda', 'Serra do Soajo', 'Serra de Grândola', 'Serra do Caldeirão', 'Sierra de Gredos', 'Sierra de Albarracín', 'Sierra de Cazorla', 'Sierra de Aracena', 'Sierra de Grazalema', 'Sierra de Segura', 'Sierra de Ayllón', 'Montes de León', 'Sierra de Francia', 'Sierra de Béjar', 'Sierra de Mágina', 'Sierra de Espadán', 'Sierra de Cameros', 'Sierra de Gata'),
    # arboles
    17: L('Roble', 'Haya', 'Castaño', 'Abedul', 'Fresno', 'Chopo', 'Olmo', 'Eucalipto', 'Acebo', 'Tejo', 'Abeto', 'Madroño', 'Quejigo', 'Pino marítimo', 'Pino canario', 'Drago', 'Sauce', 'Aliso', 'Algarrobo', 'Acebuche', 'Rebollo', 'Arce', 'Tilo', 'Avellano', 'Sabina', 'Enebro'),
    # animales parque nacional
    18: L('Gamo', 'Ciervo rojo', 'Corzo', 'Gineta', 'Meloncillo', 'Gato montés', 'Nutria', 'Águila imperial ibérica', 'Quebrantahuesos', 'Buitre negro', 'Grulla común', 'Tejón', 'Rebeco', 'Cabra montés', 'Muflón', 'Garduña', 'Desmán ibérico', 'Garza real', 'Águila perdicera', 'Avutarda', 'Garrano', 'Cavalo selvagem do Gerês'),
    # lluvia
    19: L('Chubasquero', 'Capa de lluvia', 'Gorro impermeable', 'Pantalón impermeable', 'Cubrezapatos', 'Gabardina', 'Anorak', 'Chaqueta impermeable', 'Parka'),
    # paises de vacaciones
    20: L('Brasil', 'Cuba', 'México', 'Croacia', 'Turquía', 'Egipto', 'Túnez', 'Argentina', 'Países Bajos', 'Alemania', 'Austria', 'Suiza', 'República Dominicana', 'Cabo Verde', 'Tailandia', 'Japón', 'Irlanda', 'Malta', 'Suecia', 'Noruega', 'Polonia', 'República Checa', 'Hungría', 'Bélgica'),
    # camping
    22: L('Churrasco', 'Chuletón', 'Panceta', 'Morcilla', 'Salchichas', 'Pinchos morunos', 'Espetada', 'Pollo asado', 'Costillas', 'Verduras a la parrilla', 'Pimientos asados', 'Calçots', 'Mazorca de maíz', 'Patatas asadas', 'Chouriço assado', 'Lentejas', 'Pasta'),
    # patata
    53: L('Papas arrugadas', 'Patatas a lo pobre', 'Patatas a la importancia', 'Marmitako', 'Bacalhau à Gomes de Sá', 'Bacalhau com natas', 'Batatas a murro', 'Pastel de bacalhau', 'Croquetas de patata', 'Patatas con chorizo', 'Patatas al ajillo', 'Patatas panadera', 'Patatas revolconas', 'Papas con mojo', 'Patatas a la riojana'),
    # cafe
    56: L('Capuchino', 'Espresso', 'Café latte', 'Café vienés', 'Café irlandés', 'Macchiato', 'Abatanado', 'Italiana', 'Café com cheirinho', 'Café frappé', 'Lungo'),
    # cerveza
    57: L('Ámbar', 'Estrella Damm Inedit', 'Alhambra Reserva 1925', 'Sagres Bohemia', 'Cristal', 'Tagus', 'Cintra', 'Skol', 'Dorada', 'Tropical', 'Victoria', 'Águila', 'Turia', 'Mahou Cinco Estrellas', 'San Miguel 0,0', 'Estrella Galicia 0,0', 'Letra', 'Ambar Export', 'Cerveza Alhambra', 'Damm Lemon', 'Cerveza Moritz', 'Cerveja Coral'),
    # dulce
    58: L('Pão de ló', 'Bolo-rei', 'Queijada', 'Palmier', 'Ensaimada', 'Napolitana', 'Donut', 'Brioche', 'Travesseiro', 'Torta de Azeitão', 'Sonhos', 'Rosquilla', 'Bizcocho', 'Mantecado', 'Polvorón', 'Pastel de Belém', 'Pão de Deus'),
    # chocolate
    59: L('Ferrero Rocher', 'Toblerone', 'Lindt', 'Oreo', 'Smarties', 'M&M\'s', 'Ritter Sport', 'Galaxy', 'Cadbury', 'Lacasitos', 'Conguitos', 'Maltesers', 'Kinder Bueno', 'Trento', 'Lion', 'Nestlé Crunch', 'Valor', 'Nutella'),
    # coche
    63: L('Linterna', 'Botiquín', 'Extintor', 'Cables de arranque', 'Cable de remolque', 'Bombilla de repuesto', 'Cinta aislante', 'Guantes', 'Manta', 'Agua', 'Líquido refrigerante', 'Aceite'),
    # bolso
    78: L('Bolso de mano', 'Cartera', 'Riñonera', 'Bandolera', 'Portafolios', 'Mala de mão', 'Capazo', 'Cesta', 'Bolsa de tela', 'Estuche'),
    # juego de cartas bazas
    98: L('Sueca', 'Bisca', 'Whist', 'Manilha', 'Truque', 'Copas', 'Pocha', 'Pinacle', 'Mus', 'Tute cabrón', 'Cabra', 'Bezique', 'Tarot', 'Cinquillo'),
    # juguete madera
    99: L('Aro', 'Caballito de madera', 'Muñeca de trapo', 'Casita de madera', 'Trompo', 'Barco de madera', 'Dominó', 'Damas', 'Tangram', 'Soldaditos de madera', 'Pião', 'Carro de bois de brinquedo', 'Marionetas', 'Títeres'),
    # golosinas
    103: L('Chupa Chups', 'Gominolas', 'Regaliz', 'Pirulí', 'Caramelos', 'Nubes', 'Pica Pica', 'Sugus', 'Peta Zetas', 'Pastillas de goma', 'Chicle', 'Tic Tac', 'Lacasitos', 'Conguitos', 'Pastilhas Gabriela', 'Pastilha elástica', 'Chiclets', 'Frigo', 'Fresquito'),
    # figuras navidad
    114: L('Nacimiento', 'Pesebre', 'Árbol de Navidad', 'Reyes Magos', 'Pastorcillos', 'Santa Claus', 'Pai Natal', 'Presépio', 'Corona de Adviento', 'Muérdago', 'Acebo', 'Ángel', 'Calcetín'),
    # carnaval
    115: L('Ovar', 'Torres Vedras', 'Loulé', 'Mataró', 'Águilas', 'Solsona', 'Vilanova i la Geltrú', 'Verín', 'Laza', 'Xinzo de Limia', 'Podence', 'Lazarim', 'Ciudad Rodrigo', 'Mazarrón', 'Isla Cristina', 'Sesimbra', 'Nazaré', 'Alcoy', 'Gáldar', 'Teguise', 'Badajoz', 'Santoña', 'Vigo'),
    # boda
    118: L('Vals nupcial', 'Ramo de novia', 'Padrino', 'Liga', 'Tarta nupcial', 'Corte de la tarta', 'Despedida de soltera', 'Primer beso', 'Entrada de los novios', 'Velo', 'Arras', 'Dinheiro na saia', 'Corte da gravata', 'Confeti', 'Banquete', 'Luna de miel'),
    # otono
    119: L('Boniatos', 'Higos', 'Uvas', 'Caqui', 'Magosto', 'Castanhas assadas', 'Abóbora', 'Marmelo', 'Romã', 'Nozes', 'Huesos de santo', 'Buñuelos', 'Panellets', 'Níscalos', 'Fabada', 'Caldo gallego', 'Sopa de calabaza', 'Pão por Deus', 'Bolo de Todos os Santos', 'Mosto'),
    # setas
    139: L('Seta de cardo', 'Macrolepiota', 'Senderuela', 'Trufa', 'Seta de ostra', 'Pie de rata', 'Boleto de pino', 'Cogumelo-do-pinhal', 'Tortulho', 'Trompeta de los muertos', 'Cuerno de la abundancia', 'Perretxiko', 'Rossinyol', 'Rovelló', 'Amanita de los Césares'),
    # cereal
    142: L('Mijo', 'Sorgo', 'Triticale', 'Espelta', 'Quinoa', 'Alforfón', 'Escanda', 'Milho', 'Centeio'),
    # inventos
    151: L('Péndulo', 'Peine', 'Mopa', 'Fregona', 'Calculadora', 'Multibanco', 'Via Verde', 'Escafandra', 'Tren Talgo', 'Cigarrillo', 'Balanza'),
    # actores
    168: L('Joaquim de Almeida', 'Maribel Verdú', 'Jordi Mollà', 'Eduardo Noriega', 'Carmen Maura', 'Victoria Abril', 'Sergi López', 'Álex González', 'Quim Gutiérrez', 'Miguel Ángel Silvestre', 'Maria de Medeiros', 'Daniela Ruah', 'Nuno Lopes', 'Soraia Chaves', 'Diogo Morgado', 'Alba Baptista', 'Álvaro Morte', 'Mario Casas', 'Ana de Armas', 'Rossy de Palma'),
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
