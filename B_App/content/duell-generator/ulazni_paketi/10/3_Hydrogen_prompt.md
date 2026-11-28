Erstelle für JEDES Element in `items` (`[begriff_code, katalog_code, begriff]`) der angehängten JSON-Datei genau 1 deutsche Duellfrage im lockeren Alltagsdeutsch.

REGELN:

1. Antworte NUR mit einem gültigen JSON-Array (kein Markdown-Text davor/danach).
2. Exakte Reihenfolge und Anzahl wie `items`.
3. `begriff` ist die EINZIGE richtige Antwort. Wähle 3 plausible falsche Alternativen bevorzugt aus `pools[katalog_code].terms` (gleiche Kategorie, keine Synonyme).
4. `typ`: überwiegend `"dazu"`, gelegentlich `"nicht_dazu"` (Verneinung immer groß: `NICHT`, `KEIN`, `KEINE`).
5. `frage`: 1 flüssige Frage (60–120 Zeichen), OHNE `begriff` oder verräterische Wortteile zu nennen. Keine unbeständigen Zahlen/Rekorde.
6. Erklärungen: je 1 kurze, konkrete, faktisch korrekte Alltagssatz-Erklärung (80–140 Zeichen) für die richtige und die 3 falschen Antworten.
7. `schwierigkeit`: `"leicht"`, `"mittel"` oder `"schwer"`.
8. `wiki`: passender deutscher Wikipedia-Artikel-Slug (z.B. `"Hamburg"` oder `"Freiburg_im_Breisgau"`).

FORMAT PRO ELEMENT (kompaktes Array mit 7 Feldern):
["begriff_code", "typ", "schwierigkeit", "frage", "erklaerung_richtig", [["falsch1", "erklaerung1"], ["falsch2", "erklaerung2"], ["falsch3", "erklaerung3"]], "wiki_slug"]

BEISPIEL:
[
  ["01.03.02_001", "dazu", "leicht", "Welche Stadt auf „-burg“ ist mit über 1,8 Millionen Einwohnern die zweitgrößte Stadt Deutschlands?", "Die Freie und Hansestadt Hamburg ist nach Berlin die größte Stadt des Landes.", [["Duisburg", "Duisburg hat rund 500.000 Einwohner und ist deutlich kleiner."], ["Augsburg", "Augsburg liegt bei etwa 300.000 Einwohnern."], ["Magdeburg", "Magdeburg hat knapp 240.000 Einwohner."]], "Hamburg"]
]
