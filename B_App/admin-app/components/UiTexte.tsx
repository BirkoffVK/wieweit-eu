"use client";
// Sprint 65-00b (Kresimir 5. 12. 2026: tekstovi sučelja igre i admina u bazi, „sve jednako“): Übersetzung › Sučelje.
// Pregled po jeziku (koliko ima, nedostaje, zastarjelo, KI), pretraga, uređivanje teksta – i njemačkog izvora (tada svi prijevodi tog ključa
// postaju „zastarjeli“). Množina: polje za svaki oblik jezika (Intl.PluralRules). Zamjene {…} provjerava baza (admin_ui_text_speichern).
// Igrač promjenu vidi nakon sljedećeg builda (build piše datoteke jezika iz baze – web/scripts/texte-sync.mjs).
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Wert = string | Record<string, string>;
type Bereich = "spiel" | "admin";
type Stand = { gesamt: number; fertig: number; veraltet: number; ki: number };
type Sprache = { code: string; basis: string | null; spiel: boolean; admin: boolean; stand: Partial<Record<Bereich, Stand>> | null };
type Zeile = { schluessel: string; quelle: Wert; wert: Wert | null; qa: string | null; veraltet: boolean; geaendert: string | null };

const FILTER = ["alle", "fehlt", "veraltet", "ki"] as const;
const SEITE = 100;

// oblici množine jezika (de: one/other, hr: one/few/other, ar …)
const formen = (code: string) => {
  try {
    return new Intl.PluralRules(code).resolvedOptions().pluralCategories as string[];
  } catch {
    return ["one", "other"];
  }
};
const zeigen = (w: Wert | null) => (w == null ? "" : typeof w === "string" ? w : Object.entries(w).map(([k, v]) => `${k}: ${v}`).join(" · "));

export default function UiTexte() {
  const [sprachen, setSprachen] = useState<Sprache[] | null>(null);
  const [bereich, setBereich] = useState<Bereich>("spiel");
  const [sprache, setSprache] = useState("hr-HR");
  const [filter, setFilter] = useState<(typeof FILTER)[number]>("alle");
  const [suche, setSuche] = useState("");
  const [zeilen, setZeilen] = useState<Zeile[] | null>(null);
  const [mehr, setMehr] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const standLaden = useCallback(() => {
    rpc<Sprache[]>("admin_ui_stand")
      .then(setSprachen)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, []);
  useEffect(standLaden, [standLaden]);

  const laden = useCallback(
    async (nach: string | null) => {
      try {
        const d = await rpc<Zeile[]>("admin_ui_texte", { p_bereich: bereich, p_sprache: sprache, p_filter: filter, p_suche: suche || null, p_limit: SEITE, p_nach: nach });
        setZeilen((alt) => (nach ? [...(alt ?? []), ...d] : d));
        setMehr(d.length === SEITE);
      } catch (e) {
        setMeldung({ text: aktionFehler(e), fehler: true });
      }
    },
    [bereich, sprache, filter, suche],
  );
  useEffect(() => {
    const id = setTimeout(() => void laden(null), 250); // pretraga: kratko čekanje dok se tipka
    return () => clearTimeout(id);
  }, [laden]);

  async function speichern(z: Zeile, wert: Wert | null) {
    try {
      await rpc("admin_ui_text_speichern", { p_bereich: bereich, p_schluessel: z.schluessel, p_sprache: sprache, p_wert: wert });
      setZeilen((alt) => (alt ?? []).map((x) => (x.schluessel === z.schluessel ? { ...x, wert, qa: sprache === "de-DE" ? "quelle" : "mensch", veraltet: false, quelle: sprache === "de-DE" && wert ? wert : x.quelle } : x)));
      setMeldung({ text: t("admin.ui_gespeichert") });
      standLaden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
  }

  const liste = (sprachen ?? []).filter((s) => s[bereich]);
  const akt = liste.find((s) => s.code === sprache);
  const st = akt?.stand?.[bereich];

  return (
    <Gruppe bereich="uebersetzung">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.ui_titel")}</h2>
        <Tipp text={t("admin.ui_tipp")} label={t("tipp.was_ist", { name: t("admin.ui_titel") })} />
      </div>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}
      <section className="a-karte a-stapel">
        <div className="a-filter">
          <label>
            {t("admin.ui_bereich")}
            <select value={bereich} onChange={(e) => setBereich(e.target.value as Bereich)}>
              <option value="spiel">{t("admin.ui_bereich_spiel")}</option>
              <option value="admin">{t("admin.ui_bereich_admin")}</option>
            </select>
          </label>
          <label>
            {t("admin.nz_text_sprache")}
            <select value={sprache} onChange={(e) => setSprache(e.target.value)}>
              {abc(liste, (s) => s.code).map((s) => (
                <option key={s.code} value={s.code}>
                  {s.code}
                  {s.basis ? ` ← ${s.basis}` : ""}
                  {s.code === "de-DE" ? ` · ${t("admin.nz_text_basis")}` : ""}
                </option>
              ))}
            </select>
          </label>
          <label>
            {t("admin.ui_filter")}
            <select value={filter} onChange={(e) => setFilter(e.target.value as (typeof FILTER)[number])}>
              {FILTER.map((f) => (
                <option key={f} value={f}>
                  {t(`admin.ui_filter_${f}` as TextKey)}
                </option>
              ))}
            </select>
          </label>
          <label>
            {t("admin.ui_suche")}
            <input value={suche} onChange={(e) => setSuche(e.target.value)} />
          </label>
        </div>
        {st && (
          <p className="a-leise a-klein">
            {t("admin.ui_stand", { fertig: fmtZahl(st.fertig), gesamt: fmtZahl(st.gesamt), veraltet: fmtZahl(st.veraltet), ki: fmtZahl(st.ki) })}
            {akt?.basis ? ` · ${t("admin.ui_basis", { basis: akt.basis })}` : ""}
          </p>
        )}
        <p className="a-leise a-klein">{t("admin.ui_hinweis")}</p>
      </section>

      {zeilen && (
        <section className="a-karte a-stapel">
          {zeilen.length === 0 && <p className="a-leise">{t("admin.ui_leer")}</p>}
          {zeilen.map((z) => (
            <UiZeile key={z.schluessel} z={z} sprache={sprache} speichern={(w) => speichern(z, w)} />
          ))}
          {mehr && (
            <button type="button" className="a-knopf" onClick={() => void laden(zeilen[zeilen.length - 1]?.schluessel ?? null)}>
              {t("admin.ui_mehr")}
            </button>
          )}
        </section>
      )}
    </Gruppe>
  );
}

function UiZeile(p: { z: Zeile; sprache: string; speichern: (w: Wert | null) => Promise<void> }) {
  const { z } = p;
  const mehrzahl = typeof z.quelle === "object";
  const leer = (): Wert => (mehrzahl ? Object.fromEntries(formen(p.sprache).map((f) => [f, ""])) : "");
  const [wert, setWert] = useState<Wert>(z.wert ?? leer());
  const [laeuft, setLaeuft] = useState(false);
  useEffect(() => setWert(z.wert ?? leer()), [z.wert, p.sprache]); // eslint-disable-line react-hooks/exhaustive-deps
  const geaendert = JSON.stringify(wert) !== JSON.stringify(z.wert ?? leer());
  const istDe = p.sprache === "de-DE";

  async function los(w: Wert | null) {
    setLaeuft(true);
    await p.speichern(w);
    setLaeuft(false);
  }
  // prazni oblici množine se ne spremaju; potpuno prazno = brisanje prijevoda (vrijedi osnova / izvor)
  const fertig = (): Wert | null => {
    if (typeof wert === "string") return wert.trim() ? wert : null;
    const o = Object.fromEntries(Object.entries(wert).filter(([, v]) => v.trim()));
    return Object.keys(o).length ? o : null;
  };

  return (
    <div className="a-ui-zeile">
      <div className="a-ui-kopf">
        <code className="a-klein">{z.schluessel}</code>
        {z.qa === "ki" && <span className="a-ki-marke">KI</span>}
        {z.veraltet && <span className="a-ki-marke a-ui-alt">{t("admin.ui_veraltet")}</span>}
        {!z.wert && !istDe && <span className="a-ki-marke">{t("admin.ui_fehlt")}</span>}
      </div>
      {!istDe && <p className="a-leise a-klein">{zeigen(z.quelle)}</p>}
      {typeof wert === "string" ? (
        <textarea className="a-nz-textfeld" rows={wert.length > 90 ? 3 : 1} value={wert} onChange={(e) => setWert(e.target.value)} aria-label={z.schluessel} />
      ) : (
        <div className="a-ui-formen">
          {[...new Set([...formen(p.sprache), ...Object.keys(wert)])].map((f) => (
            <label key={f} className="a-klein">
              {f}
              <input className="a-nz-text" value={wert[f] ?? ""} onChange={(e) => setWert({ ...wert, [f]: e.target.value })} />
            </label>
          ))}
        </div>
      )}
      {geaendert && (
        <div className="a-regeln-knoepfe">
          <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setWert(z.wert ?? leer())}>
            {t("admin.app_verwerfen")}
          </button>
          <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void los(fertig())}>
            {t("admin.es_speichern")}
          </button>
        </div>
      )}
    </div>
  );
}
