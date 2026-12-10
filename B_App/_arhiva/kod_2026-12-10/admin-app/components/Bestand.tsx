"use client";
// Sprint 45-02d: Inhalte › Bestand – kratak sažetak po igri, samo čitanje. Iz baze (admin_bestand): plan dana, broj duel-pitanja,
// trajne odluke o odgovorima. 62-01: pitanja po jeziku i grupi → Inhalte › Fragen; generator → Inhalte › Spielplan.
// 63-08 (Supabase = jedini izvor istine): i rezerva Kataloga iz baze (admin_bestand → katalog: spremna pitanja, paketi, slobodni paketi).
import { useEffect, useState } from "react";
import { useOrtNamen } from "@/lib/orte";
import { rpc, useAdmin } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn, textDa } from "@web/lib/texte";

type SpielBestand = {
  id: string;
  name: string;
  art: string;
  aktiv: boolean;
  plan_bis: string | null;
  tage_voraus: number;
  entwuerfe: number;
  tage_gesamt: number;
  naechste: { datum: string; tag: number; stationen: string[]; status: string }[];
  duell: { bereich: string; aktiv: number; test: number; nie: number }[];
  katalog: { gesamt: number; bereit: number; je_stufe: Record<string, number>; pakete: number; pakete_frei: number };
};
type BestandDaten = { heute: string; spiele: SpielBestand[]; regeln: Record<string, number> };

const tag = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { weekday: "short", day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const statusName = (s: string) => (textDa(`admin.app_bs_status_${s}`) ? t(`admin.app_bs_status_${s}` as Parameters<typeof t>[0]) : s);

export default function Bestand() {
  const { spiel } = useAdmin();
  const ortName = useOrtNamen(spiel); // 72-11: nazivi iz mreže u bazi, ne šifre
  const [d, setD] = useState<BestandDaten | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);

  useEffect(() => {
    let weg = false;
    setD(null);
    rpc<BestandDaten>("admin_bestand", { p_spiel: spiel || null })
      .then((x) => !weg && setD(x))
      .catch((e) => !weg && setFehler(e instanceof Error ? e.message : String(e)));
    return () => {
      weg = true;
    };
  }, [spiel]);

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_bestand")}</h2>
        <Tipp text={t("admin.app_tipp_bestand")} label={t("tipp.was_ist", { name: t("admin.app_bestand") })} />
      </div>
      {fehler && <p className="a-meldung">{fehler}</p>}
      {!d ? (
        !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          {d.spiele.map((s) => {
            const k = s.katalog;
            const tageBis = s.plan_bis ? Math.round((Date.parse(`${s.plan_bis}T12:00:00Z`) - Date.parse(`${d.heute}T12:00:00Z`)) / 86_400_000) : -1;
            const duellAktiv = s.duell.reduce((n, x) => n + Number(x.aktiv), 0);
            return (
              <section key={s.id} className="a-karte">
                <h3 className="a-zwischentitel">
                  {s.name}
                  {s.aktiv === false ? <span className="a-leise a-klein"> · {t("admin.app_bs_nicht_aktiv")}</span> : null}
                </h3>
                <div className="a-kacheln a-kacheln-3">
                  <div className="a-kachel">
                    <span className="a-leise">{t("admin.app_bs_plan")}</span>
                    <b className={tageBis < 14 ? "a-warn" : undefined}>{tageBis < 0 ? "–" : tn("admin.app_bs_tage", tageBis)}</b>
                    <span className="a-leise">
                      {[s.plan_bis ? t("admin.app_bs_plan_bis", { datum: tag(s.plan_bis) }) : t("admin.app_bs_plan_leer"), Number(s.entwuerfe) > 0 ? tn("admin.app_bs_entwuerfe", Number(s.entwuerfe)) : ""]
                        .filter(Boolean)
                        .join(" · ")}
                    </span>
                  </div>
                  <div className="a-kachel">
                    <span className="a-leise">{t("admin.app_bs_katalog")}</span>
                    <b className={k.pakete_frei < 14 ? "a-warn" : undefined}>{tn("admin.app_bs_tage", k.pakete_frei)}</b>
                    <span className="a-leise">
                      {t("admin.app_bs_katalog_u", { frei: fmtZahl(k.pakete_frei), pakete: fmtZahl(k.pakete), bereit: fmtZahl(k.bereit) })} ·{" "}
                      {t("admin.app_bs_katalog_stufen", { l: fmtZahl(k.je_stufe.leicht ?? 0), m: fmtZahl(k.je_stufe.mittel ?? 0), s: fmtZahl(k.je_stufe.schwer ?? 0) })}
                    </span>
                  </div>
                  <div className="a-kachel">
                    <span className="a-leise">{t("admin.app_bs_duell")}</span>
                    <b>{fmtZahl(duellAktiv)}</b>
                    <span className="a-leise">{t("admin.app_bs_duell_u", { n: fmtZahl(s.duell.reduce((n, x) => n + Number(x.nie), 0)), test: fmtZahl(s.duell.reduce((n, x) => n + Number(x.test), 0)) })}</span>
                  </div>
                </div>

                <h4 className="a-zwischentitel">{t("admin.app_bs_naechste")}</h4>
                {s.naechste.length === 0 ? (
                  <p className="a-meldung">{t("admin.app_bs_plan_leer")}</p>
                ) : (
                  <div className="a-tab-scroll">
                    <table className="a-tab a-links">
                      <tbody>
                        {s.naechste.map((x) => (
                          <tr key={x.datum}>
                            <td>{tag(x.datum)}</td>
                            <td>{t("admin.app_bs_tag", { n: x.tag })}</td>
                            <td>{x.stationen.map(ortName).join(" · ")}</td>
                            <td>{statusName(x.status)}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}

                <p className="a-leise a-klein">{t("admin.app_bs_mehr")}</p>
              </section>
            );
          })}

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_bs_regeln")}</h3>
            <p className="a-leise">
              {t("admin.app_bs_regeln_u", { d: fmtZahl(d.regeln.dauerhaft ?? 0), a: fmtZahl(d.regeln.alias ?? 0), f: fmtZahl(d.regeln.falsch ?? 0) })}
            </p>
          </section>

          <p className="a-leise a-klein">{t("admin.app_bs_hinweis")}</p>
        </>
      )}
    </Gruppe>
  );
}
