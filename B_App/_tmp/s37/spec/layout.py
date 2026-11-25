DATEI="app/layout.tsx"
IMPORT="t, aktuelleSprache"
R=[(5,'title: "Wie weit? – das tägliche Bahn-Quiz",','title: t("meta.titel"),'),
 (6,'description: "Eine Fahrt am Tag mit acht Fragen – Bundesliga und Regio-Ligen. Je seltener deine Antwort, desto weiter fährt dein Zug – und desto mehr Fläche eroberst du.",','description: t("meta.beschreibung"),'),
 (14,'locale: "de_DE",','locale: aktuelleSprache().replace("-", "_"), // Sprint 37: jezik glavne igre'),
 (15,'siteName: "Wie weit?",','siteName: t("meta.seitenname"),'),
 (16,'title: "Wie weit? – das tägliche Bahn-Quiz",','title: t("meta.titel"),'),
 (17,'description: "Eine Fahrt am Tag. Seltene Antworten bringen dich weiter.",','description: t("meta.og_beschreibung"),'),
 (18,'images: [{ url: "/og.png", width: 1200, height: 630, alt: "Wie weit? – das tägliche Bahn-Quiz" }],','images: [{ url: "/og.png", width: 1200, height: 630, alt: t("meta.titel") }],'),
 (42,'<html lang="de" data-theme="hell" suppressHydrationWarning>','<html lang={aktuelleSprache().slice(0, 2)} data-theme="hell" suppressHydrationWarning>'),
]
K={"meta.titel":"Wie weit? – das tägliche Bahn-Quiz","meta.beschreibung":"Eine Fahrt am Tag mit acht Fragen – Bundesliga und Regio-Ligen. Je seltener deine Antwort, desto weiter fährt dein Zug – und desto mehr Fläche eroberst du.",
"meta.seitenname":"Wie weit?","meta.og_beschreibung":"Eine Fahrt am Tag. Seltene Antworten bringen dich weiter."}
