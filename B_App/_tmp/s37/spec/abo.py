DATEI="lib/abo.ts"
IMPORT="t, aktuelleSprache"
R=[(39,'nein(new Error("Paddle konnte nicht geladen werden."))','nein(new Error(t("abo.paddle_fehler")))'),
 (54,'nein(new Error("Paddle konnte nicht geladen werden. Bitte später noch einmal."))','nein(new Error(t("abo.paddle_fehler_spaeter")))'),
 (65,'throw new Error("Der Kauf wird gerade eingerichtet.");','throw new Error(t("abo.kauf_eingerichtet"));'),
 (74,'locale: "de",','locale: aktuelleSprache().slice(0, 2), // Sprint 37: jezik igre (Paddle: kratka oznaka jezika)')]
K={"abo.paddle_fehler":"Paddle konnte nicht geladen werden.","abo.paddle_fehler_spaeter":"Paddle konnte nicht geladen werden. Bitte später noch einmal.","abo.kauf_eingerichtet":"Der Kauf wird gerade eingerichtet."}
