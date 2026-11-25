DATEI="components/Spiel.tsx"
IMPORT="t, type TextKey"
R=[(28,'const PFAD_NAME: Record<Ansicht, string> = {','const PFAD_NAME: Record<Ansicht, TextKey> = {'),
 (29,'"Heute"','"navi.heute"'),(30,'"Freunde"','"navi.freunde"'),(31,'"Duell"','"navi.duell"'),(32,'"Mehr"','"navi.mehr"'),
 (33,'"Fahrgast"','"pfad.fahrgast"'),(34,'"So funktioniert\'s"','"hilfe.so_funktionierts"'),(35,'"Deine Karte"','"pfad.deine_karte"'),(36,'"Erfolge"','"pfad.erfolge"'),
 (141,'Zur Bundesliga','{t("spiel.zur_bundesliga")}'),
 (149,'Lädt …','{t("allgemein.laedt")}'),(276,'Lädt …','{t("allgemein.laedt")}'),(320,'Lädt …','{t("allgemein.laedt")}'),
 (284,'text: PFAD_NAME[a]','text: t(PFAD_NAME[a])'),
 (303,'Tag {tagNr}','{t("spiel.tag_nr", { n: tagNr })}'),
 (305,'{D.tage[tagNr - 1] ? `Der Fahrplan für diesen Tag ist nicht gültig (${planFehler}).` : "Für diesen Tag gibt es noch keinen Fahrplan."}','{D.tage[tagNr - 1] ? t("spiel.fahrplan_ungueltig", { fehler: planFehler }) : t("spiel.kein_fahrplan")}'),
 (306,'{D.tage.length ? `Vorbereitet sind die Tage 1–${D.tage.length}.` : ""}','{D.tage.length ? t("spiel.vorbereitet_tage", { n: D.tage.length }) : ""}'),
]
K={"pfad.fahrgast":"Fahrgast","pfad.deine_karte":"Deine Karte","pfad.erfolge":"Erfolge","spiel.zur_bundesliga":"Zur Bundesliga","allgemein.laedt":"Lädt …",
"spiel.tag_nr":"Tag {n}","spiel.fahrplan_ungueltig":"Der Fahrplan für diesen Tag ist nicht gültig ({fehler}).","spiel.kein_fahrplan":"Für diesen Tag gibt es noch keinen Fahrplan.",
"spiel.vorbereitet_tage":"Vorbereitet sind die Tage 1–{n}."}
