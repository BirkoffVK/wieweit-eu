"use client";
// Sprint 45-01a: okvir grupe (naslov + kartice) i obavijest za kartice koje dolaze u kasnijem podsprintu (45-01b … 45-02).
import { useEffect, type ReactNode } from "react";
import { usePathname } from "next/navigation";
import { useAdmin } from "@/lib/admin";
import { gruppeVon, Reiter } from "./Shell";
import { t } from "@web/lib/texte";

// 78-05: grupa i kartice po adresi stranice (GRUPPEN u Shell.tsx); `bereich` ostaje samo radi starih poziva
export function Gruppe({ children }: { bereich?: string; children: ReactNode }) {
  const { offen, abosOffen } = useAdmin();
  // 72-08: naslov kartice preglednika po stranici („Odgovori · Sadržaj · WieWeit? – kviz · Admin“)
  const pfad = (usePathname() ?? "/").replace(/\/+$/, "");
  useEffect(() => {
    const gr = gruppeVon(pfad || "/");
    const reiter = gr?.reiter.find((x) => x.href.replace(/\/+$/, "") === pfad);
    document.title = [reiter ? t(reiter.text) : null, gr ? t(gr.text) : null, t("admin.titel")].filter(Boolean).join(" · ");
  }, [pfad]);
  const g = gruppeVon(pfad || "/");
  return (
    <div className="a-seite">
      <div className="a-titel">
        <h1>{g ? t(g.text) : null}</h1>
        {g && g.reiter.length > 1 && <Reiter eintraege={g.reiter.map((x) => (x.href === "/inhalte/antworten/" ? { ...x, zahl: offen } : x.href === "/betrieb/abos/" ? { ...x, zahl: abosOffen } : x))} />}
      </div>
      {children}
    </div>
  );
}

export function Kommt({ sprint }: { sprint: string }) {
  return (
    <div className="a-karte a-kommt">
      <p>{t("admin.app_kommt", { sprint })}</p>
    </div>
  );
}
