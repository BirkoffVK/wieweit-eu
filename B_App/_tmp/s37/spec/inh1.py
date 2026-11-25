DATEI="components/Erfolge.tsx"
IMPORT="tId"
R=[(52,'<span title={t("bp.stufe_titel", { name: stufe.name })} aria-label={t("bp.stufe_aria", { name: stufe.name })}>','<span title={t("bp.stufe_titel", { name: tId("stufe.", stufe.id, stufe.name) })} aria-label={t("bp.stufe_aria", { name: tId("stufe.", stufe.id, stufe.name) })}>'),
 (199,'<h4>{g}</h4>','<h4>{tId("erfolg_gruppe.", gruppeKey(g), g)}</h4>'),
 (218,'{e.name}','{tId("erfolg.", `${e.id}.name`, e.name)}'),
 (221,'<span className="erfolg-text">{e.text}</span>','<span className="erfolg-text">{tId("erfolg.", `${e.id}.text`, e.text)}</span>'),
 (252,'${namen[b.erfolg]?.name ?? t("bp.quelle_erfolg")}','${tId("erfolg.", `${b.erfolg}.name`, namen[b.erfolg]?.name ?? t("bp.quelle_erfolg"))}'),
 (298,'stufe: p.stufe.name','stufe: tId("stufe.", p.stufe.id, p.stufe.name)'),
 (307,'<b key="n">{e.name}</b>','<b key="n">{tId("erfolg.", `${e.id}.name`, e.name)}</b>'),
 (382,'<b key="s">{f.stufe.name}</b>','<b key="s">{tId("stufe.", f.stufe.id, f.stufe.name)}</b>'),
 (388,'name: n.name','name: tId("stufe.", n.id, n.name)'),
 (31,'const text = (e: unknown) => (e instanceof Error ? e.message : String(e));','const text = (e: unknown) => (e instanceof Error ? e.message : String(e));\n// Sprint 37: ključ skupine Erfolga (naziv iz erfolge.yaml → erfolg_gruppe.<ključ> u texte/)\nconst gruppeKey = (g: string) => g.toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss").replace(/&/g, "und").replace(/ /g, "_");'),
]
