"use client";
// Sprint 107-14 (Kresimir 27. 12. 2026): Rad › Pretplate i povrati – poslovi oko igrača i novca izdvojeni iz Sustava: otkazi i odustanci,
// povrati novca, obitelji (Family Abo), rokovi brisanja. Broj uz karticu = otvoreni otkazi, odustanci i povrati (admin_abos_offen).
import { Erstattungen } from "./Erstattungen";
import { Familien } from "./Familien";
import { Gruppe } from "./Gruppe";
import { Loeschfristen } from "./Loeschfristen";
import { Tipp } from "./Tipp";
import { Vertraege } from "./Vertraege";
import { t } from "@web/lib/texte";

export default function Abos() {
  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.ab_tab")}</h2>
        <Tipp text={t("admin.ab_tipp")} label={t("tipp.was_ist", { name: t("admin.ab_tab") })} />
      </div>
      <Vertraege />
      <div id="povrati">
        <Erstattungen />
      </div>
      <div id="obitelji">
        <Familien />
      </div>
      <Loeschfristen />
    </Gruppe>
  );
}
