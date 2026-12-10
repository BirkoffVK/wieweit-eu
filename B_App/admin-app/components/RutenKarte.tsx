"use client";
// Sprint 74-06e (Kresimir 9. 12. 2026: „promijeni otvori prozor sa kartom gdje se može kliknuti na start i cilj“): prozor s kartom rute.
// Karta = obris karte (78-00e: karte.obris u bazi – bez builda za novu kartu) + kolodvori i veze iz baze
// (admin_netz(karta)), projekcija kao build igre (build-data.mjs). Prvi klik = polazište, drugi = cilj (treći počinje iznova); ispod isti izbor.
// 77-09: rute bez datuma – „Nova ruta“ (Rute.tsx → Edge fahrt ruta_neu: prijedlog / spremanje) ili samo prikaz postojeće rute (bez vorschlagen).
import { useEffect, useMemo, useRef, useState } from "react";
import type { Netz } from "@/lib/orte";
import { sb } from "@/lib/admin";
import { fmtZahl, t } from "@web/lib/texte";

export type Vorschlag = { von: string; ziel: string; trasse: { ueber?: string[]; ids: string[]; km: number } };
export type RutenWahl = { von: string; ziel: string; seed: string; alt: string[]; vorschlag: Vorschlag | null };

type Pfad = { d: string };
type KarteDaten = { w: number; h: number; proj: { lon0: number; lat0: number; top: number; k: number }; laender: Pfad[]; nachbarn: Pfad[]; seen: Pfad[] };

const FARBE_VON = "#2e7d32";
const FARBE_ZIEL = "#c0392b";

export default function RutenKarte(props: {
  karta: string; // 'DE' | 'HR' | 'GB'
  netz: Netz;
  a: RutenWahl;
  titel: string;
  laeuft: boolean;
  fehler: string | null;
  ort: (id: string) => string;
  // bez vorschlagen = samo prikaz rute (77-09: klik na rutu u popisu)
  setA?: (a: RutenWahl) => void;
  vorschlagen?: (a: RutenWahl) => void;
  speichern?: (a: RutenWahl) => void;
  schliessen: () => void;
}) {
  const { karta, netz, a, laeuft, ort } = props;
  const nurAnsicht = !props.vorschlagen;
  const setA = (x: RutenWahl) => props.setA?.(x);
  const ref = useRef<HTMLDialogElement>(null);
  const [karte, setKarte] = useState<KarteDaten | null>(null);
  const [ohneObris, setOhneObris] = useState(false);
  useEffect(() => {
    if (ref.current && !ref.current.open) ref.current.showModal();
    // 78-00e: obris iz baze; karta bez obrisa – izbor ostaje kroz popis ispod
    void sb()
      .from("karte")
      .select("obris")
      .eq("kod", karta.toUpperCase())
      .maybeSingle()
      .then(({ data }) => (data?.obris ? setKarte(data.obris as KarteDaten) : setOhneObris(true)), () => setOhneObris(true));
  }, [karta]);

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
    if (nurAnsicht) return;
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
          <h3 className="a-zwischentitel">{props.titel}</h3>
        </div>
        {!nurAnsicht && <p className="a-leise a-klein">{t("admin.rt_karte_hinweis")}</p>}

        {karte ? (
          <svg className="a-rk" viewBox={`0 0 ${karte.w} ${karte.h}`} role="img" aria-label={props.titel}>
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
        ) : ohneObris ? (
          <p className="a-leise a-klein">{t("admin.rt_ohne_obris")}</p>
        ) : (
          <p className="a-leise">{t("allgemein.laedt")}</p>
        )}

        {nurAnsicht ? (
          <p className="a-leise a-klein">
            <b>
              {ort(a.von)} → {ort(a.ziel)}
            </b>{" "}
            · {a.alt.map(ort).join(" · ")}
          </p>
        ) : (
          <>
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
            <p className="a-leise a-klein">{t("admin.rt_neu_hinweis")}</p>
          </>
        )}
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
            {t(nurAnsicht ? "allgemein.schliessen" : "allgemein.abbrechen")}
          </button>
          {nurAnsicht ? null : a.vorschlag ? (
            <>
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => props.vorschlagen?.({ ...a, seed: String(Date.now() % 100000) })}>
                {t("admin.rt_anderer")}
              </button>
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => props.speichern?.(a)}>
                {t("admin.rt_speichern")}
              </button>
            </>
          ) : (
            <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => props.vorschlagen?.({ ...a, seed: "" })}>
              {t("admin.rt_vorschlag")}
            </button>
          )}
        </div>
      </div>
    </dialog>
  );
}
