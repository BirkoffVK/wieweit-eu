"use client";
// Sprint 85-04 (Kresimir 12. 12. 2026): Skretnica (Weiche) – koliko duel-pitanja ide u Skretnicu po jeziku (tvrdnje = 4 po pitanju) i koliko je
// izostavljeno (verweis = pitanje se poziva na ponuđene odgovore, nicht_dazu). „Osvježi“ nakon promjene izdanja duela (weiche_fragen_auffrischen).
// 16. 12. 2026: stanje iz snimke (admin_stanje, „Snimi stanje“ u Izdanjima) – admin_weiche_stand nad cijelom tablicom pucao je na statement_timeout;
// „Osvježi“ nakon svakog jezika snimi taj jezik.
import { useState } from "react";
import { rpc } from "@/lib/admin";
import type { Snimka, WeicheRed } from "@/lib/stanje";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t } from "@web/lib/texte";

export function WeicheStand(p: { stand: { jezik: string; red: WeicheRed }[]; onSnimka: (s: Snimka) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  async function auffrischen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      // 85-05: jezik po jezik (cijelo osvježavanje je dulje od granice admin poziva)
      let n = 0;
      for (const j of await rpc<string[]>("admin_weiche_jezici")) {
        n += (await rpc<{ fragen: number }>("admin_weiche_auffrischen", { p_jezik: j })).fragen;
        p.onSnimka(await rpc<Snimka>("admin_stanje_snimi_weiche", { p_jezik: j }));
      }
      setMeldung({ text: t("admin.wei_ok", { n: fmtZahl(n) }) });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.wei_titel")}</h2>
        <Tipp text={t("admin.wei_h")} label={t("tipp.was_ist", { name: t("admin.wei_titel") })} />
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf" disabled={laeuft} onClick={auffrischen}>
            {laeuft ? t("allgemein.laedt") : t("admin.wei_auffrischen")}
          </button>
        </div>
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!p.stand.length && <p className="a-leise a-klein">{t("admin.st_nema")}</p>}
      {p.stand.length > 0 && (
        <table className="a-tab a-izd-tab">
          <thead>
            <tr>
              <th>{t("admin.wei_jezik")}</th>
              <th>{t("admin.wei_fragen")}</th>
              <th>{t("admin.wei_aussagen")}</th>
              <th>{t("admin.wei_verweis")}</th>
              <th>{t("admin.wei_nicht_dazu")}</th>
            </tr>
          </thead>
          <tbody>
            {p.stand.map(({ jezik, red: x }) => (
              <tr key={jezik}>
                <td>{jezik}</td>
                <td>{fmtZahl(x.fragen)}</td>
                <td>{fmtZahl(x.aussagen)}</td>
                <td>{fmtZahl(x.verweis)}</td>
                <td>{fmtZahl(x.nicht_dazu)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
