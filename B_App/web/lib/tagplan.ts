// Sprint 60 (odluke Kresimira 4. 12. 2026): vožnja dana – jedna trasa Von → cilj, uvijek jedan smjer.
// Runtime provjera učitanog dana – ne vjerovati samo tipu (ista pravila kao scripts/plan.mjs).
import type { Tag } from "./typen";

export const TAG_FORMAT = 3;

export function tagFehler(tag: Tag | undefined): string | null {
  if (!tag) return "kein Fahrplan";
  if (tag.format !== TAG_FORMAT) return `alter Fahrplan (Format ${tag.format ?? "–"})`;
  const t = tag.trasse;
  if (!tag.von || !tag.ziel || tag.von === tag.ziel) return "Fahrt braucht Start und Ziel";
  if (!t || t.ids[0] !== tag.von || t.ids[t.ids.length - 1] !== tag.ziel) return `Strecke ${tag.von} → ${tag.ziel} fehlt`;
  if (!Array.isArray(tag.fragen) || !tag.fragen.length) return "keine Fragen";
  // Sprint 102: igra nema mrežu karte – bez koridora rute (baza: tage_koridori) dan se ne može voziti
  const o = new Set((tag.koridor?.o ?? []).map((x) => x[0]));
  if (!t.ids.every((id) => o.has(id))) return `Strecke ${tag.von} → ${tag.ziel}: Korridor fehlt`;
  return null;
}
