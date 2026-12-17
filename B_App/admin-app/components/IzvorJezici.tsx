"use client";
// Sprint 81-06 (Kresimir 11. 12. 2026): stanje prijevoda dodatnih jezika izvora (igra s više jezika, npr. de-CH: chf, chi) po izdanju
// (Vožnja: pitanja, odgovori; Duel; nazivi grupa). 16. 12. 2026: samo prikaz snimke (admin_stanje, gumb „Snimi stanje“ u Izdanjima) –
// brojanje pri otvaranju stranice pucalo je na statement_timeout. Bez dodatnih jezika ništa.
import type { IzvorRed } from "@/lib/stanje";
import { fmtZahl, t } from "@web/lib/texte";

export default function IzvorJezici(p: { dodatni: string[]; stand: Record<string, IzvorRed[] | undefined> }) {
  if (!p.dodatni.length) return null;
  return (
    <>
      <p className="a-klein">
        <b>{t("admin.iz_jezici_stand")}</b>
      </p>
      <ul className="a-klein">
        {p.dodatni.flatMap((j) => {
          const redovi = p.stand[j];
          if (!redovi)
            return [
              <li key={j} className="a-warn">
                {j}: {t("admin.st_nema")}
              </li>,
            ];
          return redovi.map((r) => (
            <li
              key={j + r.edition}
              className={r.fragen_text >= r.fragen && r.antworten_text >= r.antworten && r.duel_text >= r.duel && r.grupe_text >= r.grupe ? undefined : "a-warn"}
            >
              {t("admin.iz_jezici_zeile", {
                sprache: j,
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
          ));
        })}
      </ul>
    </>
  );
}
