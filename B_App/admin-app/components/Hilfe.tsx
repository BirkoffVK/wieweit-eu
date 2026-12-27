"use client";
// Sprint 45 (Kresimir 28. 11.: „i ja to zaboravim“): Hilfe u aplikaciji – kratko o svakoj grupi; dopunjuje se u svakom podsprintu.
// 107-16 (Kresimir 27. 12. 2026): gore „Gdje se što mijenja“ – kazalo pojam → stranica (lib/kazalo.ts, isto pretražuje polje u zaglavlju).
// Ista uputa kao dokument: admin-app/ANLEITUNG.md.
import Link from "next/link";
import { useState } from "react";
import { abc } from "@/lib/abc";
import { pojmovi, trazi } from "@/lib/kazalo";
import { springeZu } from "@/lib/sprung";
import { GRUPPEN } from "./Shell";
import { t } from "@web/lib/texte";

export default function Hilfe() {
  const [q, setQ] = useState("");
  const sve = pojmovi();
  const l = q.trim() ? trazi(sve, q) : abc(sve, (p) => p.naziv);
  return (
    <div className="a-seite">
      <div className="a-titel">
        <h1>{t("admin.app_hilfe")}</h1>
      </div>
      <p className="a-leise">{t("admin.app_hilfe_intro")}</p>
      <section className="a-karte a-stapel" aria-labelledby="a-h-kazalo">
        <h2 id="a-h-kazalo" className="a-zwischentitel">
          {t("admin.hk_titel")}
        </h2>
        <p className="a-leise a-klein">{t("admin.hk_h")}</p>
        <div className="a-filter">
          <label>
            <span>{t("admin.su_label")}</span>
            <input type="search" value={q} onChange={(e) => setQ(e.target.value)} />
          </label>
        </div>
        {l.length ? (
          <div className="a-tab-scroll">
            <table className="a-tab a-links a-umbruch">
              <thead>
                <tr>
                  <th>{t("admin.hk_sto")}</th>
                  <th>{t("admin.hk_gdje")}</th>
                </tr>
              </thead>
              <tbody>
                {l.map((p) => (
                  <tr key={p.id}>
                    <td>{p.naziv}</td>
                    <td>
                      <Link href={p.href} onClick={() => springeZu(p.href.split("#")[1] ?? "")}>
                        {p.put}
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="a-leise">{t("admin.su_nista")}</p>
        )}
      </section>
      {GRUPPEN.map((g) => (
        <section key={g.key} className="a-karte a-hilfe" aria-labelledby={`a-h-${g.key}`}>
          <h2 id={`a-h-${g.key}`}>
            <Link href={g.href}>{t(g.text)}</Link>
          </h2>
          <p>{t(g.hilfe)}</p>
          {g.reiter.length > 1 && (
            <p className="a-klein">
              {g.reiter.map((r, i) => (
                <span key={r.href}>
                  {i > 0 && " · "}
                  <Link href={r.href}>{t(r.text)}</Link>
                </span>
              ))}
            </p>
          )}
        </section>
      ))}
    </div>
  );
}
