DATEI="lib/liga.ts"
R=[(124,'return Promise.reject(new Error(`Diese Liga gibt es nicht: ${id}`));','return Promise.reject(new Error(t("liga.gibt_es_nicht", { id })));'),
 (128,'throw new Error(`Liga konnte nicht geladen werden (${r.status}).`);','throw new Error(t("liga.laden_fehler", { status: r.status }));'),
 (144,'export const ligaName = (s: SpielInfo | undefined) => (!s ? "" : s.art === "regio" ? `Regio ${s.kurz || s.name}` : "Bundesliga");','export const ligaName = (s: SpielInfo | undefined) => (!s ? "" : s.art === "regio" ? t("liga.regio_name", { kurz: s.kurz || s.name }) : t("liga.bundesliga"));')]
K={"liga.gibt_es_nicht":"Diese Liga gibt es nicht: {id}","liga.laden_fehler":"Liga konnte nicht geladen werden ({status}).","liga.regio_name":"Regio {kurz}","liga.bundesliga":"Bundesliga"}
