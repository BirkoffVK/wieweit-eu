"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { ZAHLEN_STATIONEN, ZAHL_FERTIG, type ZahlStation } from "@/lib/zahlen";
import { t } from "@/lib/texte";
import { PROBE_STATIONEN, type LernStand } from "@/lib/lernen";
import { ZAHLEN_FARBE, ZAHL_NAME, zahlFertig } from "./konstanten";

export function ZahlenStrecke({ stand, akt, abo }: { stand: LernStand; akt: ZahlStation | null; abo: boolean | null }) {
  return (
    <ol className="lernen-strecke" style={{ ["--lernen-farbe" as string]: ZAHLEN_FARBE }}>
      {ZAHLEN_STATIONEN.map((s) => {
        const z = stand.z?.[s.id] ?? { r: 0, x: 0 };
        const zu = s.nr > PROBE_STATIONEN && !abo;
        const status = zahlFertig(stand, s.id) ? "fertig" : s.id === akt?.id ? "aktuell" : zu ? "zu" : "";
        return (
          <li key={s.id} className={status}>
            <span className="lernen-punkt" aria-hidden>
              {status === "fertig" ? "✓" : status === "aktuell" ? "🚆" : zu ? "🔒" : ""}
            </span>
            <span>
              {t(ZAHL_NAME[s.id])} <span className="leise klein">{t("lernen.z_stand", { n: Math.min(z.r, ZAHL_FERTIG.richtig), von: ZAHL_FERTIG.richtig })}</span>
            </span>
          </li>
        );
      })}
    </ol>
  );
}
