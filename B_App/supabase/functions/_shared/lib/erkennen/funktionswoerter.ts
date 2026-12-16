// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 92-02 (odluke Kresimira 15. 12. 2026, O4/O6): članovi na početku i veznici u sredini – igrač ih ne mora pisati.
//   „il Cid“ = „Cid“, „Lago di Garda“ = „Lago Garda“, „Pasta alla Norma“ = „Pasta Norma“
// Jedna lista po jeziku, ovdje i nigdje drugdje. Liste iz mjerenja 92-01 (_tmp/razlikovna/README.md: najčešće kratke riječi u nazivima).
// Riječi su zapisane kako ih vraća normalisieren modula (mala slova, bez dijakritike, apostrof = razmak: l'Aquila → l aquila).
// Član na početku pada samo ako ostaje barem jedna riječ; u sredini padaju i veznici i članovi (ne prva ni zadnja riječ).
// Ključ moderacije (`normalized` u answer_rules / answer_reviews / journey_answers) ostaje stari – `schluessel` modula ili njegov normalisieren.
// Njemački se ne mijenja (de nema listu). da/nb/sv bez „de“ na početku: ondje je to dio stranog prezimena (De Rossi, de Gaulle).
import type { SprachModul } from "./modul.ts";

type Liste = { artikel: string[]; binde: string[] };

const IT_ART = ["il", "lo", "la", "i", "gli", "le", "l", "un", "uno", "una"];
const ES_ART = ["el", "la", "los", "las", "un", "una"];
const PT_ART = ["o", "a", "os", "as", "um", "uma"];
const FR_ART = ["le", "la", "les", "l", "un", "une"];

export const FUNKTIONSWOERTER: Record<string, Liste> = {
  it: { artikel: IT_ART, binde: ["di", "d", "del", "dello", "della", "dei", "degli", "delle", "dell", "da", "dal", "dallo", "dalla", "dai", "dagli", "dalle", "dall", "a", "al", "allo", "alla", "ai", "agli", "alle", "all", "in", "nel", "nello", "nella", "nei", "negli", "nelle", "nell", "e", "ed"] },
  es: { artikel: ES_ART, binde: ["de", "del", "a", "al", "en", "y", "e"] },
  ca: { artikel: ["el", "la", "els", "les", "l", "un", "una"], binde: ["de", "d", "del", "dels", "a", "al", "als", "en", "i"] },
  pt: { artikel: PT_ART, binde: ["de", "do", "da", "dos", "das", "ao", "aos", "em", "no", "na", "nos", "nas", "e"] },
  fr: { artikel: FR_ART, binde: ["de", "d", "du", "des", "a", "au", "aux", "en", "et"] },
  ro: { artikel: [], binde: ["de", "din", "la", "lui", "a", "al", "ai", "ale", "si"] },
  mt: { artikel: ["il", "l", "ic", "id", "in", "ir", "is", "it", "ix", "iz"], binde: ["ta", "tal", "tac", "tad", "tan", "tar", "tas", "tat", "tax", "taz", "u"] },
  sq: { artikel: [], binde: ["e", "i", "te", "se", "dhe"] },
  ga: { artikel: ["an", "na"], binde: ["de", "agus"] },
  el: { artikel: ["ο", "η", "το", "οι", "τα"], binde: ["του", "της", "των", "τον", "την", "τη", "και"] },
  bg: { artikel: [], binde: ["на", "и"] },
  mk: { artikel: [], binde: ["на", "и"] },
  nl: { artikel: ["de", "het", "een", "t"], binde: ["van", "der", "den", "en"] },
  lb: { artikel: ["de", "d", "den", "dei"], binde: ["vu", "vum", "a"] },
  da: { artikel: ["den", "det"], binde: ["og", "af"] },
  nb: { artikel: ["den", "det"], binde: ["og", "av"] },
  sv: { artikel: ["den", "det"], binde: ["och", "av"] },
  is: { artikel: [], binde: ["og"] },
  fi: { artikel: [], binde: ["ja"] },
  et: { artikel: [], binde: ["ja"] },
  hu: { artikel: ["a", "az"], binde: ["es"] },
  lv: { artikel: [], binde: ["un"] },
  lt: { artikel: [], binde: ["ir"] },
  pl: { artikel: [], binde: ["i"] },
  cs: { artikel: [], binde: ["a"] },
  sk: { artikel: [], binde: ["a"] },
  tr: { artikel: [], binde: ["ve"] },
  az: { artikel: [], binde: ["və"] },
  hy: { artikel: [], binde: ["և"] },
  ka: { artikel: [], binde: ["და"] },
  en: { artikel: [], binde: ["of", "and"] }, // the / a / an već skida en.ts
};

export function mitFunktionswoertern(M: SprachModul, l: Liste): SprachModul {
  const art = new Set(l.artikel), mitte = new Set([...l.artikel, ...l.binde]);
  function ohne(s: string): string {
    let w = M.normalisieren(s).split(" ");
    if (w.length > 1 && art.has(w[0])) w = w.slice(1);
    if (w.length > 2) w = [w[0], ...w.slice(1, -1).filter((x) => !mitte.has(x)), w[w.length - 1]];
    return w.join(" ");
  }
  // normalisieren modula je idempotentan: ostatak se smije opet provući kroz leicht / skelett / klang modula
  return {
    ...M,
    normalisieren: ohne,
    leicht: (s) => M.leicht(ohne(s)),
    skelett: (s) => M.skelett(ohne(s)),
    klang: (s) => M.klang(ohne(s)),
    schluessel: M.schluessel ?? M.normalisieren,
  };
}
