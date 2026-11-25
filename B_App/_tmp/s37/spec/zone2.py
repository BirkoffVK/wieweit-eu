DATEI="components/Fahrtenbuch.tsx"
IMPORT="aktuelleZone"
R=[(27,'const gestern = () => zonenDatum(Date.parse(`${zonenDatum(Date.now())}T12:00:00Z`) - 86400000);','const gestern = () => zonenDatum(Date.parse(`${zonenDatum(Date.now(), aktuelleZone())}T12:00:00Z`) - 86400000, aktuelleZone()); // Sprint 37: zona igre'),
   (83,'const heute = zonenDatum(Date.now());','const heute = zonenDatum(Date.now(), aktuelleZone());')]
