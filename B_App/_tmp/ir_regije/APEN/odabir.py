# APEN: pregled 14. 12. 2026 – VAN: jezična pitanja (-ano, Bagno/Terme, proverbi, punteggiatura, lingue romanze, canzoncine), samo Ticino/Malta, mali zatvoreni skupovi, duplikati; dopunjene kratke liste.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [1, 2, 6, 16, 17, 27, 47, 71, 72, 76, 106, 123, 126, 127, 159, 162, 165, 179, 180]
FRAGE = {}
GRENZEN = {}
IZBACI = {}
DOPUNA = {
    38: [('Tornitore del legno', [], 3), ('Restauratore di mobili', [], 3), ('Liutaio', [], 3), ('Intarsiatore', [], 2), ('Scultore del legno', ['Scultore ligneo'], 3), ('Carradore', [], 1), ('Zoccolaio', [], 1)],
    52: [('Pane carasau', [], 3), ('Piadina', [], 4), ('Michetta', ['Rosetta'], 3), ('Pane di Altamura', [], 3), ('Pane toscano', [], 3), ('Schiacciata', [], 3), ('Tigella', [], 2), ('Taralli', ['Tarallo'], 3), ('Ftira', [], 2), ('Hobza', ['Hobz'], 2), ('Pane casareccio', [], 3), ('Cornetto', [], 4), ('Pane nero', [], 2), ('Pizza bianca', [], 3)],
    55: [('Tortino di patate', [], 3), ('Patate arrosto', [], 4), ('Crocchette di patate', ['Crocchè'], 4), ('Patate lesse', [], 3), ('Pasta e patate', [], 3), ('Gattò di patate', [], 2), ('Patate saltate', [], 3), ('Pizza di patate', [], 2), ('Rösti', ['Roesti'], 3), ('Patate novelle', [], 2)],
    100: [('Tarocchi', [], 3), ('Tarocchini', [], 2), ('Bestia', [], 2), ('Cuori', ['Hearts'], 3), ('Jass', [], 2), ('Briscola chiamata', [], 3), ('Spades', ['Picche'], 2)],
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
