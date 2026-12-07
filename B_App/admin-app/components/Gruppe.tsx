"use client";
// Sprint 45-01a: okvir grupe (naslov + kartice) i obavijest za kartice koje dolaze u kasnijem podsprintu (45-01b … 45-02).
import type { ReactNode } from "react";
import { useAdmin } from "@/lib/admin";
import { Reiter } from "./Shell";
import { t, type TextKey } from "@web/lib/texte";

const REITER: Record<"inhalte" | "editor" | "spieler" | "betrieb" | "uebersetzung", { href: string; text: TextKey }[]> = {
  inhalte: [
    { href: "/inhalte/antworten/", text: "admin.app_antworten" },
    { href: "/inhalte/tagesantworten/", text: "admin.ta_titel" }, // 67-02: odgovori dana s brojevima
    { href: "/inhalte/fragen/", text: "admin.app_fragen" }, // 62-01: sadržaj po jeziku i grupama
    { href: "/inhalte/spielplan/", text: "admin.app_spielplan" }, // 62-01: generator izdvojen iz Bestanda
    { href: "/inhalte/bestand/", text: "admin.app_bestand" },
    { href: "/inhalte/netz/", text: "admin.app_netz" }, // 64-02c: mreža i postavke igre
  ],
  // 71-02: editor sadržaja (Katalog; Duel i Weiche dolaze kasnije)
  editor: [{ href: "/editor/katalog/", text: "admin.ed_katalog" }],
  spieler: [
    { href: "/spieler/", text: "admin.app_suche" },
    { href: "/spieler/namen/", text: "admin.app_namen" },
  ],
  // 63-06c (odluka Kresimira 5. 12. 2026): prijevod kao zasebna opcija izbornika
  uebersetzung: [
    { href: "/uebersetzung/", text: "admin.app_ue_batch" },
    { href: "/uebersetzung/einzeln/", text: "admin.app_ue_einzeln" },
    { href: "/uebersetzung/oberflaeche/", text: "admin.ui_titel" }, // 65-00b: tekstovi sučelja
    { href: "/uebersetzung/sprachen/", text: "admin.sp_titel" }, // 66-01: jezici u igri (stanje + izbornik)
  ],
  betrieb: [
    { href: "/betrieb/partner/", text: "admin.app_partner" },
    { href: "/betrieb/zahlen/", text: "admin.app_zahlen" },
    { href: "/betrieb/regeln/", text: "admin.app_regeln" },
    { href: "/betrieb/system/", text: "admin.app_system" },
    { href: "/betrieb/testdaten/", text: "admin.app_testdaten" }, // 61-06
  ],
};
const TITEL: Record<keyof typeof REITER, TextKey> = { inhalte: "admin.app_inhalte", editor: "admin.app_editor", spieler: "admin.app_spieler", betrieb: "admin.app_betrieb", uebersetzung: "admin.app_uebersetzung" };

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
