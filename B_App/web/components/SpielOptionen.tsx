"use client";
// Sprint 90-11: nigdje više „sve igre u jednom redu“ – izbornik igara po skupinama Moje - Zajedničke - Interrail - Zemlje (po info.razina;
// bez polja sve su Zemlje), unutar skupine abecedno po nazivu na jeziku sučelja. Prazne skupine se ne pokazuju.
import { meineSpiele } from "@/lib/liga";
import { t } from "@/lib/texte";
import type { SpielInfo } from "@/lib/typen";
import { spielZnakText } from "./SpielZnak";

/** skupine igara (Moje - Zajedničke - Interrail - Zemlje), bez praznih – za <select> (SpielOptionen) i izbornik sa znakovima (SpieleMenue) */
export function spielGruppen(liste: SpielInfo[], name: (s: SpielInfo) => string): [string, SpielInfo[]][] {
  const meine = new Set(meineSpiele().map((s) => s.id));
  const abc = (l: SpielInfo[]) => [...l].sort((a, b) => name(a).localeCompare(name(b)));
  const gruppen: [string, SpielInfo[]][] = [
    [t("liga.gruppe_meine"), liste.filter((s) => meine.has(s.id))],
    [t("razina.zajednicko"), abc(liste.filter((s) => !meine.has(s.id) && s.razina === "ko"))],
    [t("razina.ir"), abc(liste.filter((s) => !meine.has(s.id) && s.razina === "ir"))],
    [t("liga.gruppe_laender"), abc(liste.filter((s) => !meine.has(s.id) && (s.razina ?? "nac") === "nac"))],
  ];
  return gruppen.filter(([, l]) => l.length);
}

export function SpielOptionen({ liste, name, aus }: { liste: SpielInfo[]; name: (s: SpielInfo) => string; aus?: (s: SpielInfo) => boolean }) {
  return (
    <>
      {spielGruppen(liste, name)
        .map(([titel, l]) => (
          <optgroup key={titel} label={titel}>
            {l.map((s) => (
              <option key={s.id} value={s.id} disabled={aus?.(s)}>
                {`${spielZnakText(s)} ${name(s)}`.trim()}
              </option>
            ))}
          </optgroup>
        ))}
    </>
  );
}
