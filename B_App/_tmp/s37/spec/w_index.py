DATEI="index.ts"
JSON="../../web/texte/de-DE.json"
R=[('seiteNichtGefunden(u, pfad, "Diesen Bahnhof gibt es bei Wie weit? nicht.")','seiteNichtGefunden(u, pfad, T("worker.bahnhof_fehlt"))',2),
 ('seiteNichtGefunden(u, pfad, "Ein Tag erscheint hier, sobald er vorbei ist – kurz nach Mitternacht.")','seiteNichtGefunden(u, pfad, T("worker.tag_kommt"))'),
 ('seiteNichtGefunden(u, pfad, "Diese Seite gibt es nicht.")','seiteNichtGefunden(u, pfad, T("worker.seite_fehlt"))'),
 ('seiteNichtGefunden(uR, pfad, "Wie weit? Regio – diese Region kommt bald.")','seiteNichtGefunden(uR, pfad, T("worker.region_bald"))'),
 ('return new Response("Die Reisen sind gerade nicht erreichbar – bitte später noch einmal versuchen.", {','return new Response(T("worker.nicht_erreichbar"), {'),
 ('} from "./seiten";','} from "./seiten";\nimport { t as T } from "./texte";'),
]
K={"worker.bahnhof_fehlt":"Diesen Bahnhof gibt es bei Wie weit? nicht.","worker.tag_kommt":"Ein Tag erscheint hier, sobald er vorbei ist – kurz nach Mitternacht.",
"worker.seite_fehlt":"Diese Seite gibt es nicht.","worker.region_bald":"Wie weit? Regio – diese Region kommt bald.","worker.nicht_erreichbar":"Die Reisen sind gerade nicht erreichbar – bitte später noch einmal versuchen."}
