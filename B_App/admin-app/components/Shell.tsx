"use client";
// Sprint 45-01a (makete odobrene 29. 11. 2026): ljuska admina – zaglavlje i 4 grupe (Heute · Inhalte · Spieler · Betrieb),
// na računalu lijevo, na mobitelu dolje (kao navigacija igre). Izbor igre i jezika sučelja odvojeno (44-06) – vidljivo tek kad ih ima više.
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState, type ReactNode } from "react";
import { rpc, useAdmin } from "@/lib/admin";
import { DialogWurzel } from "./Dialog";
import { sprachGruppen, sprachName, t, uiSprache, uiSpracheSetzen, type TextKey } from "@web/lib/texte";

const pfadNorm = (p: string | null) => (p ?? "/").replace(/\/+$/, "") || "/";

export const GRUPPEN: { key: "heute" | "inhalte" | "editor" | "spieler" | "betrieb" | "uebersetzung"; href: string; text: TextKey; basis: string }[] = [
  { key: "heute", href: "/", text: "admin.app_heute", basis: "/" },
  { key: "inhalte", href: "/inhalte/antworten/", text: "admin.app_inhalte", basis: "/inhalte" },
  { key: "editor", href: "/editor/katalog/", text: "admin.app_editor", basis: "/editor" }, // 71-02: uređivanje sadržaja po ciljnoj skupini
  { key: "spieler", href: "/spieler/", text: "admin.app_spieler", basis: "/spieler" },
  { key: "uebersetzung", href: "/uebersetzung/", text: "admin.app_uebersetzung", basis: "/uebersetzung" }, // 63-06c
  { key: "betrieb", href: "/betrieb/partner/", text: "admin.app_betrieb", basis: "/betrieb" },
];

function Symbol({ art }: { art: string }) {
  const p = { width: 22, height: 22, viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", strokeWidth: 2, strokeLinecap: "round" as const, "aria-hidden": true };
  if (art === "heute")
    return (
      <svg {...p}>
        <circle cx="12" cy="12" r="4" />
        <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
      </svg>
    );
  if (art === "inhalte")
    return (
      <svg {...p}>
        <path d="M4 5h16M4 12h16M4 19h10" />
      </svg>
    );
  if (art === "spieler")
    return (
      <svg {...p}>
        <circle cx="12" cy="8" r="4" />
        <path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6" />
      </svg>
    );
  if (art === "editor")
    return (
      <svg {...p}>
        <path d="M4 20h4L19 9l-4-4L4 16v4z" />
        <path d="M14 6l4 4" />
      </svg>
    );
  if (art === "uebersetzung")
    return (
      <svg {...p}>
        <path d="M4 5h8M8 3v2M5.5 5c.8 3 3 5.5 6 7M10.5 5c-.8 3-3 5.5-6 7" />
        <path d="M13 21l4-9 4 9M14.5 18h5" />
      </svg>
    );
  // 72-12: Rad (betrieb) – ključ za vijke; prije zadana ikona slična suncu kod „Danas“
  if (art === "betrieb")
    return (
      <svg {...p}>
        <path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.4-.6-.6-2.4z" />
      </svg>
    );
  if (art === "hilfe")
    return (
      <svg {...p}>
        <circle cx="12" cy="12" r="9" />
        <path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.7M12 17h.01" />
      </svg>
    );
  return (
    <svg {...p}>
      <circle cx="12" cy="12" r="3" />
      <path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2" />
    </svg>
  );
}

export default function Shell({ children }: { children: ReactNode }) {
  const { ich, email, spiel, spielSetzen, offen, abmelden } = useAdmin();
  const pfad = pfadNorm(usePathname());
  const [sprachen, setSprachen] = useState<string[]>(["de-DE"]);
  useEffect(() => {
    fetch("/daten/texte-admin/index.json") // 45-03j: samo jezici admina (web/texte-admin/), ne svi jezici igre
      .then((r) => (r.ok ? r.json() : null))
      .then((j) => Array.isArray(j) && j.length && setSprachen(j))
      .catch(() => {});
  }, []);
  const aktiv = (basis: string) => (basis === "/" ? pfad === "/" : pfad.startsWith(basis));
  const [menue, setMenue] = useState(false);
  useEffect(() => setMenue(false), [pfad]);
  // 72-08: naslov kartice preglednika (metadata u layoutu nastaje bez tekstova admina → „admin.titel“); stranice grupa ga postavljaju u Gruppe
  useEffect(() => {
    if (pfad === "/") document.title = `${t("admin.app_heute")} · ${t("admin.titel")}`;
    else if (pfad.startsWith("/hilfe")) document.title = `${t("admin.app_hilfe")} · ${t("admin.titel")}`;
  }, [pfad]);

  async function spracheWaehlen(v: string) {
    await rpc("admin_ui_sprache_setzen", { p_ui: v === "de-DE" ? null : v }).catch(() => {});
    uiSpracheSetzen(v === "de-DE" ? "" : v); // aplikacija se iznova učita na novom jeziku
  }

  return (
    <div className="a-app">
      <header className="a-kopf">
        <Link href="/" className="a-marke" aria-label={t("admin.app_heute")}>
          <img src="/wieweit-logo.svg" alt="" width={20} height={25} />
          <span>
            WieWeit<span className="gelb">?</span>
            {/* texte:ignore – ime igre (marka) */}
          </span>
          <span className="a-marke-admin">{t("admin.admin")}</span>
        </Link>
        {/* 72-12: na mobitelu igra, jezik i odjava iza jednog gumba (zaglavlje u jednom retku); na računalu uvijek vidljivi */}
        <Link href="/hilfe/" className="a-knopf klein a-nur-mobil" aria-label={t("admin.app_hilfe")} title={t("admin.app_hilfe")}>
          ?
        </Link>
        <button type="button" className="a-knopf klein a-kopf-menue-knopf" aria-expanded={menue} aria-controls="a-kopf-rechts" aria-label={t("admin.app_menue")} onClick={() => setMenue((m) => !m)}>
          ☰
        </button>
        <div id="a-kopf-rechts" className={menue ? "a-kopf-rechts offen" : "a-kopf-rechts"}>
          {ich.spiele.length > 1 && (
            <label className="a-wahl">
              <span>{t("admin.app_spiel")}</span>
              <select value={spiel} onChange={(e) => spielSetzen(e.target.value)}>
                <option value="">{t("admin.spiel_alle")}</option>
                {ich.spiele.map((s) => (
                  <option key={s.id} value={s.id}>
                    {s.name}
                  </option>
                ))}
              </select>
            </label>
          )}
          {sprachen.length > 1 && (
            <label className="a-wahl">
              <span>{t("admin.app_sprache")}</span>
              <select value={uiSprache() || "de-DE"} onChange={(e) => spracheWaehlen(e.target.value)}>
                {sprachGruppen(sprachen).map((g) => (
                  <optgroup key={g.titel} label={g.titel}>
                    {g.sprachen.map((c) => (
                      <option key={c} value={c}>
                        {sprachName(c)}
                      </option>
                    ))}
                  </optgroup>
                ))}
              </select>
            </label>
          )}
          <Link href="/hilfe/" className="a-knopf klein a-nur-computer" aria-label={t("admin.app_hilfe")} title={t("admin.app_hilfe")}>
            ?
          </Link>
          <span className="a-leise a-email">{email}</span>
          <button type="button" className="a-knopf klein" onClick={abmelden}>
            {t("konto.abmelden")}
          </button>
        </div>
      </header>

      <div className="a-rumpf">
        <nav className="a-navi" aria-label={t("admin.app_navi_aria")}>
          {GRUPPEN.map((g) => (
            <Link key={g.key} href={g.href} className={aktiv(g.basis) ? "a-navi-punkt an" : "a-navi-punkt"} aria-current={aktiv(g.basis) ? "page" : undefined} aria-label={t(g.text)}>
              <Symbol art={g.key} />
              <span className="a-navi-text">{t(g.text)}</span>
              {g.key === "inhalte" && offen ? <span className="a-zahl">{offen}</span> : null}
            </Link>
          ))}
          <Link href="/hilfe/" className={aktiv("/hilfe") ? "a-navi-punkt a-navi-hilfe an" : "a-navi-punkt a-navi-hilfe"} aria-label={t("admin.app_hilfe")}>
            <Symbol art="hilfe" />
            <span className="a-navi-text">{t("admin.app_hilfe")}</span>
          </Link>
        </nav>
        <main className="a-inhalt">{children}</main>
      </div>
      <DialogWurzel />
    </div>
  );
}

// kartice unutar grupe (Inhalte: Antworten · Bestand; Spieler: Suche · Namen & Ligen; Betrieb: Partner · Zahlen · Regeln · System)
export function Reiter({ eintraege }: { eintraege: { href: string; text: TextKey; zahl?: number | null }[] }) {
  const pfad = pfadNorm(usePathname());
  return (
    <div className="a-reiter">
      {eintraege.map((e) => {
        const an = pfad === pfadNorm(e.href);
        return (
          <Link key={e.href} href={e.href} className={an ? "a-reiter-punkt an" : "a-reiter-punkt"} aria-current={an ? "page" : undefined}>
            {t(e.text)}
            {e.zahl ? ` ${e.zahl}` : ""}
          </Link>
        );
      })}
    </div>
  );
}
