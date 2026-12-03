"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { t } from "@/lib/texte";
import { stufeVon, STUFEN, type LernDaten, type LernStand, type Sprache } from "@/lib/lernen";

// riječi stanice s pet točkica stupnja (●●●○○), riječ na jeziku koji se uči i značenje na materinjem
export function WortListe({ daten, stand, kods, mutter, ziel }: { daten: LernDaten; stand: LernStand; kods: string[]; mutter: Sprache; ziel: Sprache }) {
  const nachKod = new Map(daten.begriffe.map((b) => [b.kod, b]));
  return (
    <ul className="lernen-woerter">
      {kods.map((k) => {
        const b = nachKod.get(k);
        const st = stufeVon(stand, k);
        return (
          <li key={k}>
            <span className="lernen-punkte" aria-label={st > STUFEN ? t("lernen.stufe_gelernt") : t("lernen.stufe", { n: st, von: STUFEN })}>
              {Array.from({ length: STUFEN }, (_, i) => (
                <i key={i} className={stand.w[k] && i < Math.min(stand.w[k].k, STUFEN) ? "an" : ""} />
              ))}
            </span>
            <b>{b?.w[ziel]?.anzeige ?? k}</b>
            <span className="leise">{b?.w[mutter]?.anzeige}</span>
          </li>
        );
      })}
    </ul>
  );
}
