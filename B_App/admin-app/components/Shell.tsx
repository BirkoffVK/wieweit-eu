"use client";
// Sprint 45-01a (makete odobrene 29. 11. 2026): ljuska admina – zaglavlje i grupe (78-05: 9 grupa po poslovima),
// na računalu lijevo, na mobitelu dolje (kao navigacija igre). Izbor igre i jezika sučelja odvojeno (44-06) – vidljivo tek kad ih ima više.
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Fragment, useEffect, useMemo, useState, type ReactNode } from "react";
import { rpc, useAdmin, ZEIT_EREIGNIS } from "@/lib/admin";
import { igraTekst, igreRedom, RAZINE_RED, kartaIgre, razinaKarte } from "@/lib/igre";
import { springeZu } from "@/lib/sprung";
import { Suche } from "./Suche";
import { DialogWurzel } from "./Dialog";
import { sprachGruppen, sprachName, t, uiSprache, uiSpracheSetzen, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";

const pfadNorm = (p: string | null) => (p ?? "/").replace(/\/+$/, "") || "/";

// 78-05 (Kresimir 10. 12. 2026: admin po POSLOVIMA, ne po tablicama): 9 grupa s karticama. Adrese stranica ostaju iste (poveznice ne pucaju);
// grupu određuje adresa (kartica pripada točno jednoj grupi).
export type GruppeKey = "heute" | "carobnjaci" | "igre" | "sadrzaj" | "karte" | "jezici" | "lernen" | "moderacija" | "igraci" | "rad"; // 94-03: Lernen
export type ReiterEintrag = { href: string; text: TextKey };
export const GRUPPEN: { key: GruppeKey; href: string; text: TextKey; hilfe: TextKey; reiter: ReiterEintrag[] }[] = [
  { key: "heute", href: "/", text: "admin.app_heute", hilfe: "admin.app_hilfe_heute", reiter: [] },
  {
    key: "carobnjaci", href: "/carobnjaci/ko/", text: "admin.nv_carobnjaci", hilfe: "admin.nv_hilfe_carobnjaci",
    reiter: [
      { href: "/carobnjaci/pustanje/", text: "admin.kal_tab" }, // 108-08: izdanje od datuma za sve igre
      { href: "/carobnjaci/ko/", text: "admin.lg_ko_tab" }, // 93-02: KO liga (kontinent)
      { href: "/carobnjaci/ir/", text: "admin.lg_ir_tab" }, // 93-03: IR lige
      { href: "/carobnjaci/nac/", text: "admin.lg_nac_tab" }, // 93-04: nacionalne lige (Č1 Pokretanje u _arhiva/admin_2026-12-16/)
      { href: "/carobnjaci/duel/", text: "admin.dj_tab" }, // 16. 12.: duel i Skretnica po jeziku
      { href: "/carobnjaci/karta/", text: "admin.ka_tab" }, // Č2 Nova karta
      // 16. 12. 2026 (Kresimir): Č3 Novi izvor i Č5 Novo izdanje uklonjeni (samo ed_03; izvore i prijevode radi Claude) – _arhiva/admin_2026-12-16/;
      // Č4 jezik sučelja → Jezici, Č8 testni podaci → Rad, Č9 zakup → Igre
      { href: "/inhalte/spielplan/", text: "admin.rsp_tab" }, // Č6 Raspored
    ],
  },
  {
    key: "igre", href: "/igre/", text: "admin.nv_igre", hilfe: "admin.nv_hilfe_igre",
    reiter: [
      { href: "/igre/", text: "admin.igp_tab" }, // kartica igre: stanje svih koraka po igri
      { href: "/inhalte/igre/", text: "admin.ig_titel" }, // igre, karte, jezici (matični podaci)
      { href: "/igre/interrail/", text: "admin.ir_tab" }, // 87-03: Interrail regije (razina 2 Vožnje)
      { href: "/betrieb/partner/", text: "admin.app_partner" }, // zakupi po igri
      { href: "/igre/zakup/", text: "admin.zk_tab" }, // Č9 Novi zakup partnera
    ],
  },
  {
    key: "sadrzaj", href: "/editor/katalog/", text: "admin.nv_sadrzaj", hilfe: "admin.nv_hilfe_sadrzaj",
    reiter: [
      { href: "/editor/katalog/", text: "admin.ed_katalog" },
      { href: "/inhalte/fragen/", text: "admin.app_fragen" },
      { href: "/inhalte/izdanja/", text: "admin.izd_titel" },
      { href: "/editor/gruppen/", text: "admin.gr_titel" },
      { href: "/inhalte/pakete/", text: "admin.pkt_tab" },
    ],
  },
  {
    key: "karte", href: "/inhalte/netz/", text: "admin.nv_karte", hilfe: "admin.nv_hilfe_karte",
    reiter: [
      { href: "/inhalte/netz/", text: "admin.app_netz" },
      { href: "/inhalte/rute/", text: "admin.app_gen_strecken_titel" },
      { href: "/inhalte/regije/", text: "admin.sr_tab" }, // 96-12: kolodvor IR karte → službena regija (statistika)
    ],
  },
  {
    key: "jezici", href: "/uebersetzung/sprachen/", text: "admin.nv_jezici", hilfe: "admin.nv_hilfe_jezici",
    reiter: [
      { href: "/uebersetzung/sprachen/", text: "admin.sp_titel" },
      { href: "/uebersetzung/oberflaeche/", text: "admin.ui_titel" },
      { href: "/uebersetzung/jezik/", text: "admin.js_tab" }, // Č4 jezik sučelja (bez prijevoda – prijevod radi Claude)
    ],
  },
  // 94-03 (Kresimir 16. 12. 2026): Lernen – čarobnjaci za kartu linija po jeziku (Sprint 94)
  { key: "lernen", href: "/lernen/karta/", text: "admin.nv_lernen", hilfe: "admin.nv_hilfe_lernen", reiter: [{ href: "/lernen/karta/", text: "admin.lk_tab" }] },
  {
    key: "moderacija", href: "/inhalte/antworten/", text: "admin.nv_moderacija", hilfe: "admin.nv_hilfe_moderacija",
    reiter: [
      { href: "/inhalte/antworten/", text: "admin.app_antworten" },
      { href: "/inhalte/tagesantworten/", text: "admin.ta_titel" },
      { href: "/spieler/namen/", text: "admin.app_namen" },
    ],
  },
  { key: "igraci", href: "/spieler/", text: "admin.app_spieler", hilfe: "admin.app_hilfe_spieler", reiter: [{ href: "/spieler/", text: "admin.app_suche" }] },
  {
    key: "rad", href: "/betrieb/zahlen/", text: "admin.app_betrieb", hilfe: "admin.nv_hilfe_rad",
    reiter: [
      { href: "/betrieb/zahlen/", text: "admin.app_zahlen" },
      { href: "/betrieb/regeln/", text: "admin.app_regeln" },
      { href: "/betrieb/abos/", text: "admin.ab_tab" }, // 107-14: otkazi, povrati, obitelji, rokovi brisanja
      { href: "/betrieb/recht/", text: "admin.re_tab" }, // 105-01: pravne stranice
      { href: "/betrieb/system/", text: "admin.app_system" },
      { href: "/betrieb/testdaten/", text: "admin.app_testdaten" }, // Č8 Testni podaci
    ],
  },
];
/** grupa stranice (po adresi) */
export const gruppeVon = (pfad: string) => GRUPPEN.find((g) => (g.key === "heute" ? pfad === "/" : g.reiter.some((x) => pfadNorm(x.href) === pfad)));

function Symbol({ art }: { art: string }) {
  const p = { width: 22, height: 22, viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", strokeWidth: 2, strokeLinecap: "round" as const, "aria-hidden": true };
  if (art === "heute")
    return (
      <svg {...p}>
        <circle cx="12" cy="12" r="4" />
        <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
      </svg>
    );
  if (art === "carobnjaci")
    return (
      <svg {...p}>
        <path d="M4 20L15 9M13 4l1 3 3 1-3 1-1 3-1-3-3-1 3-1zM19 13l.6 1.4L21 15l-1.4.6L19 17l-.6-1.4L17 15l1.4-.6z" />
      </svg>
    );
  if (art === "igre")
    return (
      <svg {...p}>
        <path d="M5 21V4M5 4h11l-2 4 2 4H5" />
      </svg>
    );
  if (art === "karte")
    return (
      <svg {...p}>
        <path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3zM9 3v15M15 6v15" />
      </svg>
    );
  if (art === "moderacija")
    return (
      <svg {...p}>
        <path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z" />
        <path d="M8.5 12l2.5 2.5 4.5-5" />
      </svg>
    );
  if (art === "sadrzaj")
    return (
      <svg {...p}>
        <path d="M4 5h16M4 12h16M4 19h10" />
      </svg>
    );
  if (art === "igraci")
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
  if (art === "jezici")
    return (
      <svg {...p}>
        <path d="M4 5h8M8 3v2M5.5 5c.8 3 3 5.5 6 7M10.5 5c-.8 3-3 5.5-6 7" />
        <path d="M13 21l4-9 4 9M14.5 18h5" />
      </svg>
    );
  // 94-03: Lernen – otvorena knjiga
  if (art === "lernen")
    return (
      <svg {...p}>
        <path d="M12 6c-2-1.5-5-2-8-1.5V19c3-.5 6 0 8 1.5M12 6c2-1.5 5-2 8-1.5V19c-3-.5-6 0-8 1.5M12 6v14.5" />
      </svg>
    );
  // 72-12: Rad (betrieb) – ključ za vijke; prije zadana ikona slična suncu kod „Danas“
  if (art === "rad")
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
  const { ich, email, spiel, spielSetzen, offen, abosOffen, abmelden } = useAdmin();
  const pfad = pfadNorm(usePathname());
  const [sprachen, setSprachen] = useState<string[]>(["de-DE"]);
  useEffect(() => {
    // 45-03j / 78-00d: samo jezici admina, iz baze (bez builda)
    rpc<string[]>("admin_ui_sprachen")
      .then((j) => Array.isArray(j) && j.length && setSprachen(j))
      .catch(() => {});
  }, []);
  const gruppe = gruppeVon(pfad)?.key;
  const aktivHilfe = pfad.startsWith("/hilfe");
  const [menue, setMenue] = useState(false);
  useEffect(() => setMenue(false), [pfad]);
  // 107-16: poveznica na odjeljak (#id) – stranica se slaže tek kad stignu podaci
  useEffect(() => {
    if (window.location.hash) springeZu(decodeURIComponent(window.location.hash.slice(1)));
  }, [pfad]);
  const stranice = useMemo(
    () => GRUPPEN.flatMap((g) => (g.reiter.length ? g.reiter.map((r) => ({ naziv: t(r.text), put: t(g.text), href: r.href })) : [{ naziv: t(g.text), put: "", href: g.href }])),
    [],
  );
  // 107-07: baza je prekinula upit (granica 8 s) – jedna poruka za sve stranice; „Pokušaj ponovno“ iznova otvori stranicu
  const [zeit, setZeit] = useState(false);
  const [pokusaj, setPokusaj] = useState(0);
  useEffect(() => setZeit(false), [pfad]);
  useEffect(() => {
    const an = () => setZeit(true);
    window.addEventListener(ZEIT_EREIGNIS, an);
    return () => window.removeEventListener(ZEIT_EREIGNIS, an);
  }, []);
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
          <Suche stranice={stranice} />
          {ich.spiele.length > 1 && (
            <label className="a-wahl">
              <span>{t("admin.app_spiel")}</span>
              <select value={spiel} onChange={(e) => spielSetzen(e.target.value)}>
                <option value="">{t("admin.spiel_alle")}</option>
                {/* 107-08: KO, IR, nacionalne – svaka skupina po nazivu */}
                {RAZINE_RED.map((r) => {
                  const l = igreRedom(ich.spiele, (s) => s.id, (s) => s.name).filter((s) => razinaKarte(kartaIgre(s.id)) === r);
                  return l.length ? (
                    <optgroup key={r} label={t(`admin.vr_razina_${r}`)}>
                      {l.map((s) => (
                        <option key={s.id} value={s.id}>
                          {igraTekst(s.id, s.name)}
                        </option>
                      ))}
                    </optgroup>
                  ) : null;
                })}
              </select>
            </label>
          )}
          {sprachen.length > 1 && (
            <label className="a-wahl">
              <span>{t("admin.app_sprache")}</span>
              <select value={uiSprache() || "de-DE"} onChange={(e) => spracheWaehlen(e.target.value)}>
                {sprachGruppen(sprachen).map((g) => (
                  <optgroup key={g.titel} label={g.titel}>
                    {abc(g.sprachen, sprachName).map((c) => (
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
            <Link key={g.key} href={g.href} className={gruppe === g.key ? "a-navi-punkt an" : "a-navi-punkt"} aria-current={gruppe === g.key ? "page" : undefined} aria-label={t(g.text)}>
              <Symbol art={g.key} />
              <span className="a-navi-text">{t(g.text)}</span>
              {g.key === "moderacija" && offen ? <span className="a-zahl">{offen}</span> : null}
              {g.key === "rad" && abosOffen ? <span className="a-zahl">{abosOffen}</span> : null}
            </Link>
          ))}
          <Link href="/hilfe/" className={aktivHilfe ? "a-navi-punkt a-navi-hilfe an" : "a-navi-punkt a-navi-hilfe"} aria-label={t("admin.app_hilfe")}>
            <Symbol art="hilfe" />
            <span className="a-navi-text">{t("admin.app_hilfe")}</span>
          </Link>
        </nav>
        <main className="a-inhalt">
          {zeit && (
            <div className="a-meldung a-werkzeuge" role="alert">
              <span>{t("admin.fehler_zeit")}</span>
              <button type="button" className="a-knopf klein" onClick={() => (setZeit(false), setPokusaj((n) => n + 1))}>
                {t("admin.pokusaj_ponovno")}
              </button>
            </div>
          )}
          <Fragment key={pokusaj}>{children}</Fragment>
        </main>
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
