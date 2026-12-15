"use client";
// Sprint 82-04 (Kresimir 12. 12. 2026): ikone kategorija – jedna po kategoriji (24 grupe + 9 starih područja), ista za sve jezike i skupine.
// Storage bucket „kategorien“ (<kod>.webp); nakon upisa admin_kategorie_ikona provjeri Storage i postavi ikona u bazi (igra je traži samo tada).
// Bez ikone igra pokazuje samo naziv – ovdje ⚠️, da se nedostatak vidi.
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { BildHochladen } from "./BildHochladen";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa } from "@web/lib/texte";

type Kat = { kod: string; art: "gruppe" | "bereich"; ikona: boolean };

const katName = (k: Kat) => {
  const kljuc = k.art === "gruppe" ? `duell.thema_${k.kod}` : `duell.bereich_${k.kod}`;
  return textDa(kljuc) ? t(kljuc as Parameters<typeof t>[0]) : k.kod;
};

export function KategorienIkonen() {
  const [kat, setKat] = useState<Kat[] | null>(null);
  const [fehler, setFehler] = useState("");
  const laden = useCallback(
    () =>
      rpc<Kat[]>("admin_kategorien")
        .then(setKat)
        .catch((e) => setFehler(aktionFehler(e))),
    [],
  );
  useEffect(() => {
    laden();
  }, [laden]);
  const nachher = (kod: string) => () =>
    rpc("admin_kategorie_ikona", { p_kod: kod })
      .then(laden)
      .catch((e) => setFehler(aktionFehler(e)));

  const mit = kat?.filter((k) => k.ikona).length ?? 0;
  const tabelle = (art: Kat["art"]) => (
    <table className="a-tab a-links a-izd-tab">
      <tbody>
        {kat!
          .filter((k) => k.art === art)
          .map((k) => (
            <tr key={k.kod}>
              <td>
                <b>{k.kod}</b>
              </td>
              <td>
                {katName(k)} {!k.ikona && <span className="a-leise">⚠️ {t("admin.kat_fehlt")}</span>}
              </td>
              <td>
                <BildHochladen bucket="kategorien" ime={k.kod} groesse={40} nachher={nachher(k.kod)} />
              </td>
            </tr>
          ))}
      </tbody>
    </table>
  );

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{kat ? t("admin.kat_ikone", { n: fmtZahl(mit), m: fmtZahl(kat.length) }) : t("allgemein.laedt")}</h2>
        <Tipp text={t("admin.kat_ikone_h")} label={t("tipp.was_ist", { name: t("admin.kat_ikone", { n: fmtZahl(mit), m: fmtZahl(kat?.length ?? 0) }) })} />
      </div>
      {fehler && <p className="a-meldung">{fehler}</p>}
      {kat && (
        <>
          <h3 className="a-zwischentitel">{t("admin.kat_gruppen")}</h3>
          {tabelle("gruppe")}
          <h3 className="a-zwischentitel">{t("admin.kat_bereiche")}</h3>
          {tabelle("bereich")}
        </>
      )}
    </section>
  );
}
