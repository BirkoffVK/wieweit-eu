"use client";
// Sprint 74-06e (Kresimir 9. 12. 2026: „promijeni otvori prozor sa kartom gdje se može kliknuti na start i cilj“): prozor promjene rute
// jednog dana. Karta = obris igre (web/data/karte_<igra>.json, Natural Earth – stalna geometrija) + kolodvori i veze iz baze (admin_netz),
// projekcija kao build igre (build-data.mjs). Prvi klik = polazište, drugi = cilj (treći počinje iznova); ispod isti izbor iz popisa.
// Prijedlog / Drugi prijedlog / Spremi rutu zove roditelj (Rute.tsx → Edge fahrt trasse_aendern); prijedlog se iscrta na karti.
import { useEffect, useMemo, useRef, useState } from "react";
import type { Netz } from "@/lib/orte";
import { fmtZahl, t } from "@web/lib/texte";

export type Vorschlag = { von: string; ziel: string; trasse: { ids: string[]; km: number } };
export type Aendern = { datum: string; von: string; ziel: string; seed: string; alt: string[]; vorschlag: Vorschlag | null };

type Pfad = { d: string };
type KarteDaten = { w: number; h: number; proj: { lon0: number; lat0: number; top: number; k: number }; laender: Pfad[]; nachbarn: Pfad[]; seen: Pfad[] };
// 57-05: karte svih glavnih igara (obris + regije; kolodvori i veze iz baze)
const KARTEN: Record<string, () => Promise<{ default: unknown }>> = {
  de: () => import("@web/data/karte_de.json"),
  hr: () => import("@web/data/karte_hr.json"),
  gb: () => import("@web/data/karte_gb.json"),
};

const FARBE_VON = "#2e7d32";
const FARBE_ZIEL = "#c0392b";

export default function RutenKarte(props: {
  spiel: string;
  netz: Netz;
  a: Aendern;
  datumText: string;
  laeuft: boolean;
  fehler: string | null;
  ort: (id: string) => string;
  setA: (a: Aendern) => void;
  vorschlagen: (a: Aendern) => void;
  speichern: (a: Aendern) => void;
  schliessen: () => void;
}) {
  const { spiel, netz, a, laeuft, ort, setA } = props;
  const ref = useRef<HTMLDialogElement>(null);
  const [karte, setKarte] = useState<KarteDaten | null>(null);
  useEffect(() => {
    if (ref.current && !ref.current.open) ref.current.showModal();
    KARTEN[spiel]?.()
      .then((m) => setKarte(m.default as KarteDaten))
      .catch(() => setKarte(null));
  }, [spiel]);

  // kolodvori na karti (projekcija kao web/scripts/build-data.mjs)
  const xy = useMemo(() => {
    if (!karte) return {} as Record<string, [number, number]>;
    const { lon0, lat0, top, k } = karte.proj;
    const C = Math.cos((lat0 * Math.PI) / 180);
    return Object.fromEntries(netz.orte.map((o) => [o.id, [(o.lon - lon0) * C * k, (top - o.lat) * k] as [number, number]]));
  }, [karte, netz.orte]);

  const route = a.vorschlag?.trasse.ids ?? a.alt;
  const naRuti = new Set(route);
  const klik = (id: string) => {
    if (!a.von || (a.von && a.ziel)) setA({ ...a, von: id, ziel: "", vorschlag: null });
    else if (id === a.von) setA({ ...a, von: "", vorschlag: null });
    else setA({ ...a, ziel: id, vorschlag: null });
  };
  const sortiert = [...netz.orte].sort((x, y) => x.name.localeCompare(y.name));
  const punkte = (ids: string[]) => ids.map((id) => xy[id]).filter(Boolean).map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");

  return (
    <dialog ref={ref} className="a-dialog a-karte-dialog" aria-modal="true" onCancel={(e) => (e.preventDefault(), props.schliessen())}>
      <div className="a-stapel">
        <div className="a-werkzeuge">
          <h3 className="a-zwischentitel">{t("admin.rt_karte_titel", { datum: props.datumText })}</h3>
        </div>
        <p className="a-leise a-klein">{t("admin.rt_karte_hinweis")}</p>

        {karte ? (
          <svg className="a-rk" viewBox={`0 0 ${karte.w} ${karte.h}`} role="img" aria-label={t("admin.rt_karte_titel", { datum: props.datumText })}>
            {karte.nachbarn.map((p, i) => (
              <path key={`n${i}`} d={p.d} className="a-rk-nachbar" />
            ))}
            {karte.laender.map((p, i) => (
              <path key={`l${i}`} d={p.d} className="a-rk-land" />
            ))}
            {karte.seen.map((p, i) => (
              <path key={`s${i}`} d={p.d} className="a-rk-see" />
            ))}
            {netz.kanten.map(([x, y]) =>
              xy[x] && xy[y] ? <line key={`${x}|${y}`} x1={xy[x][0]} y1={xy[x][1]} x2={xy[y][0]} y2={xy[y][1]} className="a-rk-kante" /> : null
            )}
            {route.length > 1 && <polyline points={punkte(route)} className={a.vorschlag ? "a-rk-route neu" : "a-rk-route"} />}
            {netz.orte.map((o) => {
              const p = xy[o.id];
              if (!p) return null;
              const farbe = o.id === a.von ? FARBE_VON : o.id === a.ziel ? FARBE_ZIEL : naRuti.has(o.id) ? "var(--tinte)" : "var(--flaeche)";
              const gross = o.id === a.von || o.id === a.ziel;
              return (
                <g key={o.id} className="a-rk-ort" onClick={() => klik(o.id)}>
                  <title>{o.name}</title>
                  <circle cx={p[0]} cy={p[1]} r={14} fill="transparent" />
                  <circle cx={p[0]} cy={p[1]} r={gross ? 8 : o.endpunkt ? 5 : 4} fill={farbe} stroke="var(--tinte)" strokeWidth={1.5} />
                  {gross && (
                    <text x={p[0] + 11} y={p[1] + 5} className="a-rk-text">
                      {o.name}
                    </text>
                  )}
                </g>
              );
            })}
          </svg>
        ) : (
          <p className="a-leise">{t("allgemein.laedt")}</p>
        )}

        <div className="a-filter">
          {(["von", "ziel"] as const).map((feld) => (
            <label key={feld}>
              <span style={{ color: feld === "von" ? FARBE_VON : FARBE_ZIEL }}>{t(feld === "von" ? "admin.rt_von" : "admin.rt_ziel")}</span>
              <select value={a[feld]} onChange={(e) => setA({ ...a, [feld]: e.target.value, vorschlag: null })}>
                <option value="">{t("admin.rt_egal")}</option>
                {sortiert.map((o) => (
                  <option key={o.id} value={o.id}>
                    {o.name}
                  </option>
                ))}
              </select>
            </label>
          ))}
        </div>
        <p className="a-leise a-klein">{t("admin.rt_aendern_hinweis")}</p>
        {props.fehler && <p className="a-meldung">{props.fehler}</p>}
        {a.vorschlag && (
          <div className="a-hinweisbox">
            <span>
              <b>
                {ort(a.vorschlag.von)} → {ort(a.vorschlag.ziel)}
              </b>{" "}
              · {fmtZahl(a.vorschlag.trasse.km)} {t("admin.rt_km")}
            </span>
            <span className="a-leise a-klein">{a.vorschlag.trasse.ids.map(ort).join(" · ")}</span>
          </div>
        )}
        <div className="a-zeile a-dialog-knoepfe">
          <button type="button" className="a-knopf" disabled={laeuft} onClick={props.schliessen}>
            {t("allgemein.abbrechen")}
          </button>
          {a.vorschlag ? (
            <>
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => props.vorschlagen({ ...a, seed: String(Date.now() % 100000) })}>
                {t("admin.rt_anderer")}
              </button>
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => props.speichern(a)}>
                {t("admin.rt_speichern")}
              </button>
            </>
          ) : (
            <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => props.vorschlagen({ ...a, seed: "" })}>
              {t("admin.rt_vorschlag")}
            </button>
          )}
        </div>
      </div>
    </dialog>
  );
}
