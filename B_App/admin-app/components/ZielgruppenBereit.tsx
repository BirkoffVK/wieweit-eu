"use client";
// Sprint 75-05 (Kresimir 9. 12. 2026: indikatori jezika / „ne idemo van dok njemački, hrvatski, YU i engleski ne budu gotovi“):
// spremnost po CILJNOJ SKUPINI – iznad postojeće tablice „Jezici u igri“ (po kodu sučelja, ostaje kakva jest).
// Baza: admin_zielgruppen_bereit (sučelje, Vožnja: gotova izdanja i dani do, nazivi grupa, duel / kolodvori / Erfolgi / Lernen na jeziku skupine).
// „U igri“ = zielgruppen.aktiv (postavlja čarobnjak Plan pitanja) – ovdje samo prikaz.
import { useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Zeile = {
  id: string; name: string; sprache: string; aktiv: boolean; haupt: boolean; ui_code: string | null; ui: number;
  izdanja: string[]; plan_bis: string | null; gruppen_namen: number; duell: number; netz: number; erfolge: number; lernen: number;
};
type Stand = { gesamt: { ui: number; duell: number; netz: number; erfolge: number; gruppen: number }; gruppen: Zeile[] };

const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "2-digit", timeZone: "UTC" });

// postotak; puno = ✓, ništa = –
function Wert({ n, von }: { n: number; von: number }) {
  if (!von || !n) return <td className="a-warn">–</td>;
  if (n >= von) return <td>✓</td>;
  return <td className="a-warn">{fmtZahl(Math.floor((n / von) * 100))} %</td>;
}

export default function ZielgruppenBereit() {
  const [s, setS] = useState<Stand | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    rpc<Stand>("admin_zielgruppen_bereit")
      .then(setS)
      .catch((e) => setFehler(aktionFehler(e)));
  }, []);

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.zb_titel")}</h3>
        <Tipp text={t("admin.zb_hinweis")} label={t("tipp.was_ist", { name: t("admin.zb_titel") })} />
      </div>
      {fehler && <p className="a-meldung">{fehler}</p>}
      {!s && !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {s && (
        <div className="a-tab-scroll">
          <table className="a-tab a-izd-tab">
            <thead>
              <tr>
                <th>{t("admin.app_gen_pk_skupina")}</th>
                <th>{t("admin.zb_im_spiel")}</th>
                <th>{t("admin.zb_ui")}</th>
                <th>{t("admin.zb_fahren")}</th>
                <th>{t("admin.gr_titel")}</th>
                <th>{t("admin.zb_duell")}</th>
                <th>{t("admin.zb_netz")}</th>
                <th>{t("admin.zb_erfolge")}</th>
                <th>{t("admin.zb_lernen")}</th>
              </tr>
            </thead>
            <tbody>
              {s.gruppen.map((z) => (
                <tr key={z.id}>
                  <td>
                    <b>{z.id}</b> <span className="a-leise a-klein">{z.name}</span>
                  </td>
                  <td>{z.aktiv ? "✓" : "–"}</td>
                  <td title={z.ui_code ?? undefined}>{z.ui_code ? <Wert n={z.ui} von={s.gesamt.ui} /> : "–"}</td>
                  <td className={z.izdanja.length && z.plan_bis ? undefined : "a-warn"}>
                    {z.izdanja.length ? z.izdanja.map((e) => `ed_${e}`).join(", ") : "–"}
                    {z.plan_bis && <div className="a-leise a-klein">{t("admin.zb_bis", { datum: kurz(z.plan_bis) })}</div>}
                  </td>
                  <Wert n={z.gruppen_namen} von={s.gesamt.gruppen} />
                  <Wert n={z.duell} von={s.gesamt.duell} />
                  <Wert n={z.netz} von={s.gesamt.netz} />
                  <Wert n={z.erfolge} von={s.gesamt.erfolge} />
                  <td className={z.lernen ? undefined : "a-warn"}>{z.lernen ? fmtZahl(z.lernen) : "–"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
