# FR: pregled 14. 12. 2026 – VAN: pitanja o riječima (-bourg, Aix/Bains), samo Francuska (kanali, mediteranske rijeke, pasmine pasa podrijetlom iz FR), duplikat polara (170), obskuran mali skup (180); dopune kratkih lista iz cijele regije.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [1, 2, 164, 165, 170, 174, 180]
FRAGE = {175: 'Cite une race de chien de compagnie très populaire en France ou en Suisse romande.'}
GRENZEN = {}
IZBACI = {}
DOPUNA = {
    10: [('Saint-Gingolph', [], 2), ('Cerbère', [], 2), ('Le Perthus', [], 2), ('Vallorbe', [], 2), ('Les Verrières', [], 1),
         ('Forbach', [], 3), ('Wissembourg', [], 2), ('Lauterbourg', [], 1), ('Maubeuge', [], 1), ('Givet', [], 1),
         ('Longwy', [], 2), ('Beausoleil', [], 3), ('Cap-d\'Ail', [], 2), ('Thonex', [], 2), ('Chancy', [], 1),
         ('Divonne-les-Bains', [], 2), ('Ferney-Voltaire', [], 3), ('Saint-Julien-en-Genevois', [], 2)],
    14: [('Pont Lafayette', [], 2), ('Pont Morand', [], 2), ('Pont Wilson', [], 2), ('Pont Gallieni', [], 2),
         ('Pont de la Mulatière', [], 2), ('Pont Churchill', [], 1), ('Pont Pasteur', [], 1), ("Pont de l'Île", [], 2),
         ('Pont Butin', [], 2), ('Pont Daladier', [], 2)],
    16: [('Lac de Tignes', [], 3), ('Lac du Chevril', [], 2), ('Lac de Joux', [], 3), ("Lac d'Émosson", ['Lac Émosson'], 3),
         ('Lac de Mauvoisin', [], 2), ('Lac Blanc', [], 2), ("Lac d'Allos", [], 2), ('Lac Noir', [], 2),
         ('Lac de Salanfe', [], 1), ('Lac de la Gruyère', [], 2), ('Lac du Chambon', [], 2)],
    47: [('Fly', [], 3), ('Habitat', [], 3), ('Pfister', ['Meubles Pfister'], 3), ('Micasa', [], 2), ('Interio', [], 2),
         ('Mobilia', [], 2), ('Atlas', ['Atlas Meubles'], 2), ('Mobalpa', [], 2), ('Cuisinella', [], 2), ('Schmidt', [], 2),
         ('Gautier', [], 2), ('Monsieur Meuble', [], 2), ('Mobilier de France', [], 3)],
    48: [('balai-brosse', [], 2), ('balayette', [], 2), ('brosse', [], 2), ('aspirateur à main', ['aspirobatteur'], 2),
         ('balai vapeur', [], 2), ('tête de loup', [], 2), ('balai éponge', [], 1), ('Dyson', [], 3), ('lingette', [], 2)],
    100: [('Euchre', [], 1), ('Hearts', ['Dame de pique'], 2), ('Pinochle', [], 1), ('Skat', [], 1), ('Bourré', [], 2),
          ('Belote contrée', [], 3)],
    117: [('Cholet', [], 2), ('Chalon-sur-Saône', [], 2), ('Fribourg', [], 3), ('Sion', [], 2), ('Martigny', [], 2),
          ('Lausanne', [], 2), ('Saint-Maurice', [], 1), ('Menton', [], 2)],
    118: [('Lundi de Pentecôte', ['Pentecôte'], 4), ('Pâques', ['Dimanche de Pâques'], 4), ('Fête-Dieu', [], 2),
          ('Immaculée Conception', [], 2), ('Saint-Étienne', ['Lendemain de Noël'], 2), ('Vendredi saint', [], 2)],
    123: [('Altrad Stadium', ['Stade de la Mosson'], 3), ('Stade Marcel-Michelin', [], 3), ('Decathlon Arena', ['Stade Pierre-Mauroy'], 2),
          ('Parc OL', ['Parc Olympique Lyonnais'], 3), ('Kindarena', [], 1)],
    161: [('Beausoleil', [], 3), ("Cap-d'Ail", [], 2), ('Roquebrune-Cap-Martin', [], 3), ('Gaillard', [], 2), ('Ambilly', [], 1),
          ('Divonne-les-Bains', [], 2), ('Saint-Gingolph', [], 1), ('Thonex', [], 2), ('Saint-Louis', [], 2), ('Huningue', [], 1)],
    169: [('Commissaire Moulin', [], 3), ('Nicolas Le Floch', [], 3), ('Commissaire Cordier', [], 3),
          ('Commissaire Laviolette', [], 2), ('Inspecteur Lavardin', [], 2), ('Commissaire Magellan', [], 2),
          ('Camille Verhoeven', [], 2), ('Commissaire Bourrel', [], 2)],
    179: [('Administration cantonale des impôts', ['ACI Vaud'], 2), ('Administration fiscale cantonale', ['AFC Genève'], 2),
          ('Direction des Services Fiscaux', [], 2), ('Service cantonal des contributions', [], 2), ('Fisc', ['Impôts'], 4),
          ('Trésor public', [], 3)],
}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
