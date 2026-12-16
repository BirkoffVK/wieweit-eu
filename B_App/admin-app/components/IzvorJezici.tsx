"use client";
// Sprint 81-06 (Kresimir 11. 12. 2026): dodatni jezici izvora pitanja (igra s više jezika, npr. de-CH: chf, chi) i stanje prijevoda po jeziku
// i izdanju (Vožnja: pitanja, odgovori; Duel). Izbor jezika: admin_izvor_dodatni_setzen; stanje: admin_izvor_jezici.
// samoStanje = samo stanje (Izdanja), bez izbora; bez dodatnih jezika tada ništa.
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Red = {
  sprache: string; edition: string; fragen: number; fragen_text: number; antworten: number; antworten_text: number; duel: number; duel_text: number;
  grupe: number; grupe_text: number; // 81-12: nazivi grupa i tema
};
type Daten = { sprache: string; dodatni: string[]; moguci: { kod: string; naziv: string }[]; stand: Red[] };

const fehlerText = (e: unknown) => {
  const m = (e instanceof Error ? e.message : String(e)).replace(/^.*?(izvor:\w+).*$/, "$1");
  const k = `admin.iz_fehler_${m.replace(":", "_")}`;
  return textDa(k) ? t(k) : aktionFehler(e);
};

export default function IzvorJezici(p: { izvor: string; samoStanje?: boolean }) {
  const [d, setD] = useState<Daten | null>(null);
  const [izbor, setIzbor] = useState<string[]>([]);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const laden = useCallback(async () => {
    const x = await rpc<Daten>("admin_izvor_jezici", { p_id: p.izvor });
    setD(x);
    setIzbor(x.dodatni);
  }, [p.izvor]);
  useEffect(() => {
    laden().catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, [laden]);

  if (!d) return meldung ? <div className="a-meldung">{meldung.text}</div> : null;
  if (p.samoStanje && !d.dodatni.length) return null;
  const geaendert = [...izbor].sort().join(",") !== [...d.dodatni].sort().join(",");

  async function spremi() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const v = await rpc<string[]>("admin_izvor_dodatni_setzen", { p_id: p.izvor, p_jezici: izbor });
      setMeldung({ text: t("admin.iz_dodatni_ok", { jezici: v.join(", ") || "–" }) });
      await laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    }
    setLaeuft(false);
  }

  return (
    <div className="a-stapel">
      {!p.samoStanje && (
        <>
          <div className="a-werkzeuge">
            <h4 className="a-zwischentitel">{t("admin.iz_dodatni")}</h4>
            <Tipp text={t("admin.iz_dodatni_h")} label={t("tipp.was_ist", { name: t("admin.iz_dodatni") })} />
          </div>
          {/* 15. 12. 2026: ≈ 50 jezika – stupci po abecedi umjesto jednog reda preko ruba */}
          <div className="a-kvacice">
            {abc(d.moguci, (j) => j.kod).map((j) => (
              <label key={j.kod} className="a-klein">
                <input
                  type="checkbox"
                  checked={izbor.includes(j.kod)}
                  disabled={laeuft}
                  onChange={(e) => setIzbor(e.target.checked ? [...izbor, j.kod] : izbor.filter((x) => x !== j.kod))}
                />{" "}
                {j.kod} · {j.naziv}
              </label>
            ))}
          </div>
          {geaendert && (
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void spremi()}>
                {t("admin.iz_dodatni_spremi")}
              </button>
            </div>
          )}
          {meldung && (
            <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
              <span>{meldung.text}</span>
            </div>
          )}
        </>
      )}
      {d.stand.length > 0 && (
        <>
          <p className="a-klein">
            <b>{t("admin.iz_jezici_stand")}</b>
          </p>
          <ul className="a-klein">
            {d.stand.map((r) => (
              <li
                key={r.sprache + r.edition}
                className={r.fragen_text >= r.fragen && r.antworten_text >= r.antworten && r.duel_text >= r.duel && r.grupe_text >= r.grupe ? undefined : "a-warn"}
              >
                {t("admin.iz_jezici_zeile", {
                  sprache: r.sprache,
                  ed: r.edition,
                  f: fmtZahl(r.fragen_text),
                  fv: fmtZahl(r.fragen),
                  a: fmtZahl(r.antworten_text),
                  av: fmtZahl(r.antworten),
                  d: fmtZahl(r.duel_text),
                  dv: fmtZahl(r.duel),
                })}
                {" · "}
                {t("admin.iz_jezici_grupe", { g: fmtZahl(r.grupe_text), gv: fmtZahl(r.grupe) })}
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}
