"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { useEffect } from "react";
import { klang } from "@/lib/klang";
import { t, tn } from "@/lib/texte";
import { KONTROLLE } from "@/lib/lernen";
import { KONFETTI } from "./konstanten";

// rezultat Kontrolnog kolodvora: pečat uz ≥ 80 %
export function KontrolleErgebnis({ zone, richtig, von, weiter }: { linie: string; zone: string; richtig: number; von: number; weiter: () => void }) {
  const p = Math.round((richtig / Math.max(1, von)) * 100);
  const ok = p >= KONTROLLE.quote * 100;
  useEffect(() => {
    klang(ok ? "erfolg" : "ziel");
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <div className="lernen-ende">
      {ok && (
        <div className="lernen-konfetti" aria-hidden>
          {Array.from({ length: 24 }, (_, i) => (
            <i key={i} style={{ left: `${(i * 37) % 100}%`, background: KONFETTI[i % KONFETTI.length], animationDelay: `${(i % 6) * 0.08}s` }} />
          ))}
        </div>
      )}
      <h2>{t("lernen.kontrolle", { zone })}</h2>
      <div className={ok ? "lernen-stempel ok" : "lernen-stempel"}>{ok ? t("lernen.stempel_ok", { zone }) : `${p} %`}</div>
      <p>{tn("lernen.ergebnis", richtig, { von })}</p>
      <p className="leise">{ok ? t("lernen.kontrolle_bestanden", { p }) : t("lernen.kontrolle_nochmal", { p, q: KONTROLLE.quote * 100 })}</p>
      <button className="knopf haupt gross" onClick={weiter}>
        {t("lernen.zur_strecke")}
      </button>
    </div>
  );
}
