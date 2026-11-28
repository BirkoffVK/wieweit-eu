"use client";
// Sprint 37-10b (odluka Kresimira 27. 11. 2026): statistika po područjima u dva stupnja – 9 područja, dodir otvara podgrupe
// (grupe Kataloga / teme duela). Isti izgled u Duell → Statistik i Statistik → Wissen.
export type BaumZeile = { key: string; name: string; proz: number; wert: string; title?: string; unter?: BaumZeile[] };

function Balken({ z }: { z: BaumZeile }) {
  return (
    <>
      <span className="bb-name">{z.name}</span>
      <span className="bb-spur" aria-hidden>
        <i style={{ width: `${Math.max(2, Math.min(100, z.proz))}%` }} />
      </span>
      <b className="bb-wert">{z.wert}</b>
    </>
  );
}

export function BereichBaum({ zeilen }: { zeilen: BaumZeile[] }) {
  return (
    <ul className="bb">
      {zeilen.map((z) =>
        z.unter && z.unter.length > 0 ? (
          <li key={z.key}>
            <details>
              <summary className="bb-zeile" title={z.title}>
                <Balken z={z} />
                <span className="bb-pfeil" aria-hidden>
                  ▸
                </span>
              </summary>
              <ul className="bb-unter">
                {z.unter.map((u) => (
                  <li key={u.key} className="bb-zeile" title={u.title}>
                    <Balken z={u} />
                    <span className="bb-pfeil" aria-hidden />
                  </li>
                ))}
              </ul>
            </details>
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
