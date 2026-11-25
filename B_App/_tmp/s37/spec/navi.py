DATEI="components/Navi.tsx"
IMPORT="t, tn, type TextKey"
R=[(32,'const ANZEIGE: Record<string, { icon: React.ReactNode; name: string }> = {','const ANZEIGE: Record<string, { icon: React.ReactNode; name: TextKey }> = {'),
   (33,'name: "Heute"','name: "navi.heute"'),(34,'name: "Freunde"','name: "navi.freunde"'),(35,'name: "Duell"','name: "navi.duell"'),
   (36,'name: "Reisen"','name: "navi.reisen"'),(37,'name: "Mehr"','name: "navi.mehr"'),
   (53,'aria-label="Navigation"','aria-label={t("navi.aria")}'),
   (63,'{a.name}','{t(a.name)}'),
   (64,'<span className="sr">, du bist in {zahl} {zahl === 1 ? "Duell" : "Duellen"} dran</span>','<span className="sr">{tn("navi.sr_dran", zahl)}</span>')]
K={"navi.heute":"Heute","navi.freunde":"Freunde","navi.duell":"Duell","navi.reisen":"Reisen","navi.mehr":"Mehr","navi.aria":"Navigation",
   "navi.sr_dran":{"one":", du bist in {n} Duell dran","other":", du bist in {n} Duellen dran"}}
