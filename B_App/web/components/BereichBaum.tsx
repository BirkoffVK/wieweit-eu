"use client";
import { useState } from "react";
import { KategorieIkona } from "./KategorieIkona";
// Sprint 37-10b (odluka Kresimira 27. 11. 2026): statistika po područjima u dva stupnja – 9 područja, dodir otvara podgrupe
// (grupe Kataloga / teme duela). Isti izgled u Duell → Statistik i Statistik → Wissen. 82-03: key = šifra kategorije → ikona uz naziv.
export type BaumZeile = { key: string; name: string; proz: number; wert: string; title?: string; unter?: BaumZeile[] };

function Balken({ z }: { z: BaumZeile }) {
  return (
    <>
      <span className="bb-name">
        <KategorieIkona kod={z.key} groesse={24} />
        {z.name}
      </span>
      <span className="bb-spur" aria-hidden>
        <i style={{ width: `${Math.max(2, Math.min(100, z.proz))}%` }} />
      </span>
      <b className="bb-wert">{z.wert}</b>
    </>
  );
}

// 27. 11. 2026 (Kresimir): na iPhoneu se <details> s rešetkom u <summary> nije otvarao – sada gumb sa stanjem (aria-expanded)
export function BereichBaum({ zeilen }: { zeilen: BaumZeile[] }) {
  const [offen, setOffen] = useState<Record<string, boolean>>({});
  return (
    <ul className="bb">
      {zeilen.map((z) =>
        z.unter && z.unter.length > 0 ? (
          <li key={z.key} className={offen[z.key] ? "bb-auf" : undefined}>
            <button
              type="button"
              className="bb-zeile bb-knopf"
              title={z.title}
              aria-expanded={!!offen[z.key]}
              onClick={() => setOffen((o) => ({ ...o, [z.key]: !o[z.key] }))}
            >
              <Balken z={z} />
              <span className="bb-pfeil" aria-hidden>
                ▸
              </span>
            </button>
            {offen[z.key] && (
              <ul className="bb-unter">
                {z.unter.map((u) => (
                  <li key={u.key} className="bb-zeile" title={u.title}>
                    <Balken z={u} />
                    <span className="bb-pfeil" aria-hidden />
                  </li>
                ))}
              </ul>
            )}
          </li>
        ) : (
          <li key={z.key} className="bb-zeile" title={z.title}>
            <Balken z={z} />
            <span className="bb-pfeil" aria-hidden />
          </li>
        )
      )}
    </ul>
  );
}
