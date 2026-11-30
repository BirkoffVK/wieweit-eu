"use client";
// Sprint 45-01a: okvir grupe (naslov + kartice) i obavijest za kartice koje dolaze u kasnijem podsprintu (45-01b … 45-02).
import type { ReactNode } from "react";
import { useAdmin } from "@/lib/admin";
import { Reiter } from "./Shell";
import { t, type TextKey } from "@web/lib/texte";

const REITER: Record<"inhalte" | "spieler" | "betrieb", { href: string; text: TextKey }[]> = {
  inhalte: [
    { href: "/inhalte/antworten/", text: "admin.app_antworten" },
    { href: "/inhalte/bestand/", text: "admin.app_bestand" },
  ],
  spieler: [
    { href: "/spieler/", text: "admin.app_suche" },
    { href: "/spieler/namen/", text: "admin.app_namen" },
  ],
  betrieb: [
    { href: "/betrieb/partner/", text: "admin.app_partner" },
    { href: "/betrieb/zahlen/", text: "admin.app_zahlen" },
    { href: "/betrieb/regeln/", text: "admin.app_regeln" },
    { href: "/betrieb/system/", text: "admin.app_system" },
  ],
};
const TITEL: Record<keyof typeof REITER, TextKey> = { inhalte: "admin.app_inhalte", spieler: "admin.app_spieler", betrieb: "admin.app_betrieb" };

export function Gruppe({ bereich, children }: { bereich: keyof typeof REITER; children: ReactNode }) {
  const { offen } = useAdmin();
  return (
    <div className="a-seite">
      <div className="a-titel">
        <h1>{t(TITEL[bereich])}</h1>
        <Reiter eintraege={REITER[bereich].map((r) => (r.href === "/inhalte/antworten/" ? { ...r, zahl: offen } : r))} />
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
