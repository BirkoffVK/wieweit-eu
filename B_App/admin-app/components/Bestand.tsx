"use client";
// Sprint 45-02d: Inhalte › Bestand – stanje sadržaja po igri, samo čitanje. Iz baze (admin_bestand): plan dana, duel-pitanja po području,
// trajne odluke o odgovorima. Rezerva Kataloga dolazi iz datoteke /daten/bestand.json (scripts/vorbereiten.mjs je slaže iz content/katalog
// pri pokretanju / buildu admina – zato uz nju stoji vrijeme nastanka). Uređivanje sadržaja ostaje u editoru (Sprint 46).
import { useEffect, useState } from "react";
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
};
type BestandDaten = { heute: string; spiele: SpielBestand[]; regeln: Record<string, number> };
// public/daten/bestand.json
type Katalog = { gesamt: number; status: Record<string, number>; reserve: number; je_bereich: Record<string, number>; je_stufe: Record<string, number>; reicht_tage: number };
type KatalogDatei = { stand: string; fehler?: string; spiele: Record<string, Katalog> };

const tag = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { weekday: "short", day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });
const bereichName = (b: string) => (textDa(`duell.bereich_${b}`) ? t(`duell.bereich_${b}` as Parameters<typeof t>[0]) : b);
const ortName = (id: string) => (textDa(`ort.${id}`) ? t(`ort.${id}` as Parameters<typeof t>[0]) : id);
const statusName = (s: string) => (textDa(`admin.app_bs_status_${s}`) ? t(`admin.app_bs_status_${s}` as Parameters<typeof t>[0]) : s);

export default function Bestand() {
  const { spiel } = useAdmin();
  const [d, setD] = useState<BestandDaten | null>(null);
  const [kat, setKat] = useState<KatalogDatei | null>(null);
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
  // rezerva Kataloga: statična datoteka (nema je → odjeljak kaže da nedostaje)
  useEffect(() => {
    let weg = false;
    fetch("/daten/bestand.json", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : null))
      .then((x) => !weg && setKat(x))
      .catch(() => !weg && setKat(null));
    return () => {
      weg = true;
    };
  }, []);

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
            const k = kat?.spiele?.[s.id] ?? null;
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
                    <b>{k ? fmtZahl(k.reserve) : "–"}</b>
                    <span className="a-leise">{k ? t("admin.app_bs_katalog_u", { tage: fmtZahl(k.reicht_tage), gesamt: fmtZahl(k.gesamt) }) : t("admin.app_bs_katalog_fehlt")}</span>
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

                {k && (
                  <>
                    <h4 className="a-zwischentitel">{t("admin.app_bs_katalog_bereiche")}</h4>
                    <div className="a-tab-scroll">
                      <table className="a-tab">
                        <thead>
                          <tr>
                            <th>{t("admin.app_bs_bereich")}</th>
                            <th>{t("admin.app_bs_bereit")}</th>
                          </tr>
                        </thead>
                        <tbody>
                          {Object.entries(k.je_bereich)
                            .sort((a, b) => a[1] - b[1])
                            .map(([b, n]) => (
                              <tr key={b}>
                                <td>{bereichName(b)}</td>
                                <td>{fmtZahl(n)}</td>
                              </tr>
                            ))}
                        </tbody>
                      </table>
                    </div>
                    <p className="a-leise a-klein">
                      {t("admin.app_bs_katalog_stufen", { l: fmtZahl(k.je_stufe.leicht ?? 0), m: fmtZahl(k.je_stufe.mittel ?? 0), s: fmtZahl(k.je_stufe.schwer ?? 0) })}
                      {" · "}
                      {Object.entries(k.status)
                        .map(([st, n]) => t("admin.app_bs_katalog_status", { status: st, n: fmtZahl(n) }))
                        .join(" · ")}
                    </p>
                  </>
                )}

                {s.duell.length > 0 && (
                  <>
                    <h4 className="a-zwischentitel">{t("admin.app_bs_duell_bereiche")}</h4>
                    <div className="a-tab-scroll">
                      <table className="a-tab">
                        <thead>
                          <tr>
                            <th>{t("admin.app_bs_bereich")}</th>
                            <th>{t("admin.app_bs_d_aktiv")}</th>
                            <th>{t("admin.app_bs_d_nie")}</th>
                            <th>{t("admin.app_bs_d_test")}</th>
                          </tr>
                        </thead>
                        <tbody>
                          {s.duell.map((x) => (
                            <tr key={x.bereich}>
                              <td>{bereichName(x.bereich)}</td>
                              <td>{fmtZahl(x.aktiv)}</td>
                              <td>{fmtZahl(x.nie)}</td>
                              <td>{fmtZahl(x.test)}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  </>
                )}
              </section>
            );
          })}

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_bs_regeln")}</h3>
            <p className="a-leise">
              {t("admin.app_bs_regeln_u", { d: fmtZahl(d.regeln.dauerhaft ?? 0), a: fmtZahl(d.regeln.alias ?? 0), f: fmtZahl(d.regeln.falsch ?? 0) })}
            </p>
          </section>

          <p className="a-leise a-klein">
            {kat ? (kat.fehler ? t("admin.app_bs_katalog_fehler", { text: kat.fehler }) : t("admin.app_bs_katalog_stand", { zeit: zeit(kat.stand) })) : t("admin.app_bs_katalog_fehlt")}{" "}
            {t("admin.app_bs_hinweis")}
          </p>
        </>
      )}
    </Gruppe>
  );
}
