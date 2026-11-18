// Tagesdreieck (Sprint 01, 17. 11. 2026): 3 stanice dana, svaka je polazište s točno 2 cilja (preostale dvije).
// Runtime provjera učitanog dana – ne vjerovati samo tipu (ista pravila kao scripts/dreieck.mjs).
import type { Tag } from "./typen";

export const DREIECK_FORMAT = 2;

export const zieleVon = (tag: Tag, von: string): string[] => tag.stationen.filter((s) => s !== von);

export function tagFehler(tag: Tag | undefined): string | null {
  if (!tag) return "kein Fahrplan";
  if (tag.format !== DREIECK_FORMAT) return `alter Fahrplan (Format ${tag.format ?? "–"})`;
  const st = tag.stationen;
  if (!Array.isArray(st) || st.length !== 3 || new Set(st).size !== 3) return "Tagesdreieck braucht genau 3 verschiedene Bahnhöfe";
  for (const v of st)
    for (const n of zieleVon(tag, v)) {
      const t = tag.trassen?.[`${v}>${n}`];
      if (!t || t.ids[0] !== v || t.ids[t.ids.length - 1] !== n) return `Strecke ${v} → ${n} fehlt`;
    }
  return null;
}
