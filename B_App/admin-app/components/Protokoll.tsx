"use client";
// Sprint 45-02c1: dnevnik radnji admina (admin_protokoll_liste) – na kartici igrača (samo njegove radnje) i u Betrieb › System (sve).
// Dnevnik se samo čita; zapis nastaje u bazi zajedno s radnjom. `stand` = brojač koji se poveća nakon radnje (ponovno učitavanje).
import { useEffect, useState } from "react";
import { rpc, zeitFehler } from "@/lib/admin";
import { fmtDatum, fmtZahl, t, textDa, tn } from "@web/lib/texte";
import { cent } from "./Erstattungen";

type Eintrag = { id: number; am: string; admin: string | null; aktion: string; user: string | null; ziel: string | null; daten: Record<string, unknown> };

const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });
const aktionName = (a: string) => (textDa(`admin.app_pk_${a}`) ? t(`admin.app_pk_${a}` as Parameters<typeof t>[0]) : a);
// greška baze „admin:<kod>“ → tekst (admin.app_fehler_<kod>)
export function aktionFehler(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  if (zeitFehler(m)) return t("admin.fehler_zeit"); // 107-07: i upiti mimo rpc()
  const kod = /admin:(\w+)/.exec(m)?.[1];
  return kod && textDa(`admin.app_fehler_${kod}`) ? t(`admin.app_fehler_${kod}` as Parameters<typeof t>[0]) : m;
}
function einzelheiten(e: Eintrag): string {
  const d = e.daten ?? {};
  const teile: string[] = [];
  if (e.aktion === "fahrscheine") teile.push(t(d.gruppe ? "admin.app_pk_d_gruppe" : "admin.app_pk_d_fahrscheine", { n: fmtZahl(Number(d.menge ?? 0)) }));
  if (e.aktion === "sperre")
    teile.push(
      t("admin.app_pk_d_sperre", {
        stufe: t(d.stufe === "hart" ? "admin.app_sr_stufe_hart" : "admin.app_sr_stufe_still"),
        grund: textDa(`admin.app_sr_grund_${String(d.grund)}`) ? t(`admin.app_sr_grund_${String(d.grund)}` as Parameters<typeof t>[0]) : String(d.grund ?? "–"),
        dauer: d.tage == null ? t("admin.app_sr_dauerhaft") : tn("admin.app_sr_tage", Number(d.tage)),
      }),
    );
  if (e.aktion === "konto_geloescht" && typeof d.grund === "string") teile.push(t(d.grund === "verstoss" ? "admin.app_pk_d_grund_verstoss" : "admin.app_pk_d_grund_wunsch"));
  if (typeof d.erstattung_cent === "number") teile.push(t("admin.app_pk_d_erstattung", { betrag: cent(d.erstattung_cent, typeof d.waehrung === "string" ? d.waehrung : null) }));
  if (typeof d.ref === "string" && d.ref) teile.push(d.ref);
  if (typeof d.alt === "string" || typeof d.neu === "string") teile.push(t("admin.app_pk_d_name", { alt: String(d.alt ?? "–"), neu: String(d.neu ?? "–") }));
  if (typeof d.notiz === "string" && d.notiz) teile.push(d.notiz);
  return teile.join(" · ") || "–";
}

export function Protokoll({ user, stand = 0, limit = 50 }: { user?: string; stand?: number; limit?: number }) {
  const [liste, setListe] = useState<Eintrag[] | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    let weg = false;
    rpc<Eintrag[]>("admin_protokoll_liste", { p_user: user ?? null, p_limit: limit })
      .then((x) => !weg && setListe(x))
      .catch((e) => !weg && setFehler(e instanceof Error ? e.message : String(e)));
    return () => {
      weg = true;
    };
  }, [user, stand, limit]);

  return (
    <section className="a-karte">
      <h3 className="a-zwischentitel">{t(user ? "admin.app_pk_titel_spieler" : "admin.app_pk_titel")}</h3>
      {fehler ? (
        <p className="a-meldung">{fehler}</p>
      ) : !liste ? (
        <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : liste.length === 0 ? (
        <p className="a-leise">{t("admin.app_pk_leer")}</p>
      ) : (
        <div className="a-tab-scroll">
          <table className="a-tab a-links a-umbruch">
            <thead>
              <tr>
                <th>{t("admin.app_sys_zeit")}</th>
                <th>{t("admin.app_pk_wer")}</th>
                <th>{t("admin.app_pk_aktion")}</th>
                {!user && <th>{t("admin.app_pk_ziel")}</th>}
                <th>{t("admin.app_pk_einzelheiten")}</th>
              </tr>
            </thead>
            <tbody>
              {liste.map((e) => (
                <tr key={e.id}>
                  <td>{zeit(e.am)}</td>
                  <td>{e.admin ?? "–"}</td>
                  <td>{aktionName(e.aktion)}</td>
                  {!user && <td>{e.ziel ?? "–"}</td>}
                  <td>{einzelheiten(e)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
