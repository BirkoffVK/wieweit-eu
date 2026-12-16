"use client";
// Sprint 78-09 (Č4 Novi jezik sučelja, do 49 jezika): 1 jezik (postojeći ili novi: admin_ui_sprache_neu) · 2 stanje (sučelje igre, Erfolgi,
// nazivi i tekstovi kolodvora PO KARTI – admin_ui_sprache_stand) · 3 prijevod (izvoz / povrat ili chat) · 4 provjera (nedostaje, zamjene {…}) ·
// 5 nazivi kolodvora: prijedlog iz Wikidate za SVE aktivne karte odjednom (kao NetzNamen: samo egzonimi, prazno = izvorni naziv) · 6 u izborniku.
// Tekstovi su u bazi – izbornik vrijedi bez builda (Worker /daten/texte/index.json).
import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { Gruppe } from "./Gruppe";
import PromptKorak from "./PromptKorak";
import { uiPromptBauen, uiPruefen, type UiPaket, type UiPruef } from "@/lib/uebersetzung";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, sprachName, t, textDa, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Karta = { karta: string; naziv: string; jezik: string; kolodvori: number; nazivi: number; tekstovi: number };
type Stand = { code: string; basis: string | null; im_menue: boolean; ui: { gesamt: number; n: number; zamjene: string[] }; erfolge: { gesamt: number; n: number }; karte: Karta[] };
type Vorschlag = Record<string, { id: string; name: string; neu: string }[]>; // po karti

const SCHRITTE: TextKey[] = ["admin.js_s_jezik", "admin.js_s_stanje", "admin.iz_s_prijevod", "admin.js_s_provjera", "admin.js_s_nazivi", "admin.js_s_izbornik"];
const WD_SPRACHE: Record<string, string> = { sr: "sr-el" }; // srpski u igri latinicom
const ohneKlammer = (x: string) => x.replace(/\s*\([^)]*\)\s*$/, "").trim();
const znak = (x: KorakStanje) => (x === "gotovo" ? "✅" : x === "nedostaje" ? "⚠️" : "");
const fehlerText = (e: unknown) => {
  const m = (e instanceof Error ? e.message : String(e)).replace(/^.*?sprache:(\w+).*$/, "$1");
  const k: string = `admin.js_fehler_${m}`;
  return textDa(k) ? t(k) : aktionFehler(e);
};

export default function JezikSucelja() {
  const [korak, setKorak] = useKorak(SCHRITTE.length);
  const [sprachen, setSprachen] = useState<{ code: string; im_menue: boolean }[]>([]);
  const [code, setCode] = useState("");
  const [stand, setStand] = useState<Stand | null>(null);
  const [neu, setNeu] = useState({ code: "", basis: "" });
  const [vorschlag, setVorschlag] = useState<Vorschlag | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const listeLaden = useCallback(async () => {
    const { data, error } = await sb().from("ui_sprachen").select("code, im_menue").eq("spiel", true).order("code");
    if (error) throw new Error(error.message);
    setSprachen((data ?? []) as { code: string; im_menue: boolean }[]);
  }, []);
  useEffect(() => {
    const c = new URLSearchParams(window.location.search).get("sprache");
    if (c) setCode(c);
    listeLaden().catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [listeLaden]);
  const standLaden = useCallback(async (c: string) => setStand(await rpc<Stand>("admin_ui_sprache_stand", { p_code: c })), []);
  useEffect(() => {
    if (!code) return;
    setStand(null);
    setVorschlag(null);
    standLaden(code).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [code, standLaden]);
  const s = stand?.code === code ? stand : null;
  const uiPruef = useRef<Record<string, UiPruef>>({});
  const l = code.slice(0, 2);
  // nazivi: karta na jeziku karte ima izvorne nazive (potpuno)
  const naziviOk = (k: Karta) => k.jezik === l || k.nazivi > 0;

  async function radnja(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const text = await f();
      await listeLaden();
      if (code) await standLaden(code);
      setMeldung({ text });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const spracheNeu = () =>
    radnja(async () => {
      const r = await rpc<{ code: string }>("admin_ui_sprache_neu", { p_code: neu.code.trim(), p_basis: neu.basis || null });
      setCode(r.code);
      setNeu({ code: "", basis: "" });
      return t("admin.js_neu_ok", { code: r.code });
    });
  // 5: Wikidata za sve aktivne karte (samo kolodvori bez naziva na ovom jeziku; egzonim samo kad se razlikuje od izvorne oznake)
  async function wikidata() {
    if (!s) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      const lang = WD_SPRACHE[l] ?? l;
      const out: Vorschlag = {};
      for (const k of s.karte.filter((x) => x.jezik !== l)) {
        const [o, tx] = await Promise.all([
          sb().from("netz_orte").select("id, name, wikidata").eq("karta", k.karta).eq("aktiv", true).range(0, 9999),
          sb().from("netz_texte").select("ort, name").eq("karta", k.karta).eq("sprache", l).range(0, 9999),
        ]);
        if (o.error) throw new Error(o.error.message);
        if (tx.error) throw new Error(tx.error.message);
        const ima = new Set(((tx.data ?? []) as { ort: string; name: string | null }[]).filter((x) => x.name).map((x) => x.ort));
        const orte = ((o.data ?? []) as { id: string; name: string; wikidata: string | null }[]).filter((x) => x.wikidata && !ima.has(x.id));
        const izvor = k.jezik; // oznaka na jeziku karte = izvorni naziv
        const labels: Record<string, { izv?: string; ziel?: string }> = {};
        for (let i = 0; i < orte.length; i += 50) {
          const qs = orte.slice(i, i + 50).map((x) => x.wikidata).join("|");
          const r = await fetch(`https://www.wikidata.org/w/api.php?action=wbgetentities&props=labels&languages=${izvor}|${lang}&format=json&origin=*&ids=${qs}`);
          if (!r.ok) throw new Error(t("admin.nz_namen_wd_fehler", { status: r.status }));
          const d = (await r.json()) as { entities: Record<string, { labels?: Record<string, { value: string }> }> };
          for (const [q, e] of Object.entries(d.entities)) labels[q] = { izv: e.labels?.[izvor]?.value, ziel: e.labels?.[lang]?.value };
        }
        out[k.karta] = orte
          .map((x) => {
            const lb = labels[x.wikidata!];
            const ziel = lb?.ziel ? ohneKlammer(lb.ziel) : "";
            return { id: x.id, name: x.name, neu: ziel && ziel !== ohneKlammer(lb?.izv ?? "") && ziel !== x.name ? ziel : "" };
          })
          .filter((x) => x.neu);
      }
      setVorschlag(out);
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const vorschlagSpeichern = () =>
    radnja(async () => {
      let n = 0;
      for (const [karta, l2] of Object.entries(vorschlag ?? {})) {
        if (!l2.length) continue;
        await rpc("admin_netz_namen_speichern", { p_spiel: karta, p_sprache: l, p_namen: Object.fromEntries(l2.map((x) => [x.id, x.neu])) });
        n += l2.length;
      }
      setVorschlag(null);
      return t("admin.js_nazivi_ok", { n: fmtZahl(n) });
    });
  const menue = (an: boolean) =>
    radnja(async () => {
      await rpc("admin_sprache_menue_setzen", { p_code: code, p_an: an });
      return t(an ? "admin.js_menue_an" : "admin.js_menue_aus");
    });

  const stanja: KorakStanje[] = s
    ? [
        "gotovo",
        s.ui.n >= s.ui.gesamt && s.erfolge.n >= s.erfolge.gesamt && s.karte.every((k) => k.tekstovi >= k.kolodvori) ? "gotovo" : "nedostaje",
        s.ui.n >= s.ui.gesamt ? "gotovo" : "nedostaje",
        s.ui.n >= s.ui.gesamt && !s.ui.zamjene.length ? "gotovo" : "nedostaje",
        s.karte.every(naziviOk) ? "gotovo" : "nedostaje",
        s.im_menue ? "gotovo" : "nedostaje",
      ]
    : [];

  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.js_titel")}</h2>
        <Tipp text={t("admin.js_tipp")} label={t("tipp.was_ist", { name: t("admin.js_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <Carobnjak
        koraci={SCHRITTE.map((k, i) => ({ naslov: t(k), stanje: stanja[i] ?? null }))}
        korak={korak}
        setKorak={setKorak}
        slobodno={!!s}
        laeuft={laeuft}
        izbor={korak > 1 && s ? <span><b>{t("admin.td_izabrano")}:</b> {sprachName(s.code)} ({s.code})</span> : undefined}
        dalje={{ ok: korak === 1 ? !!s : true }}
      >
        {korak === 1 && (
          <>
            <div className="a-filter">
              <label>
                <span>{t("admin.js_s_jezik")}</span>
                <select value={code} onChange={(e) => setCode(e.target.value)}>
                  <option value="">–</option>
                  {abc(sprachen, (x) => sprachName(x.code)).map((x) => (
                    <option key={x.code} value={x.code}>
                      {sprachName(x.code)} ({x.code}){x.im_menue ? " ✓" : ""}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            <h4 className="a-zwischentitel">{t("admin.js_neu_titel")}</h4>
            <div className="a-filter">
              <label>
                <span>{t("admin.js_f_code")}</span>
                <input className="a-schmal" value={neu.code} placeholder="uk-UA" onChange={(e) => setNeu({ ...neu, code: e.target.value })} />
              </label>
              <label>
                <span>{t("admin.js_f_basis")}</span>
                <select value={neu.basis} onChange={(e) => setNeu({ ...neu, basis: e.target.value })}>
                  <option value="">–</option>
                  {abc(sprachen, (x) => x.code).map((x) => (
                    <option key={x.code} value={x.code}>
                      {x.code}
                    </option>
                  ))}
                </select>
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft || !/^[a-z]{2,3}-[A-Z]{2}$/.test(neu.code.trim())} onClick={spracheNeu}>
                  {t("admin.js_neu_knopf")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.js_neu_h")}</p>
          </>
        )}

        {korak > 1 && !s && <p className="a-leise">{t("allgemein.laedt")}</p>}

        {korak === 2 && s && (
          <>
            <ul className="a-stapel a-klein">
              <li>{znak(s.ui.n >= s.ui.gesamt ? "gotovo" : "nedostaje")} {t("admin.js_ui", { n: fmtZahl(s.ui.n), von: fmtZahl(s.ui.gesamt) })}</li>
              <li>{znak(s.erfolge.n >= s.erfolge.gesamt ? "gotovo" : "nedostaje")} {t("admin.js_erfolge", { n: fmtZahl(s.erfolge.n), von: fmtZahl(s.erfolge.gesamt) })}</li>
            </ul>
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
                <thead>
                  <tr>
                    <th>{t("admin.nv_karte")}</th>
                    <th>{t("admin.js_k_nazivi")}</th>
                    <th>{t("admin.js_k_tekstovi")}</th>
                  </tr>
                </thead>
                <tbody>
                  {s.karte.map((k) => (
                    <tr key={k.karta}>
                      <td>
                        {k.naziv} ({k.karta})
                      </td>
                      <td>{k.jezik === l ? t("admin.js_k_izvorni") : `${znak(naziviOk(k) ? "gotovo" : "nedostaje")} ${fmtZahl(k.nazivi)} / ${fmtZahl(k.kolodvori)}`}</td>
                      <td className={k.tekstovi < k.kolodvori ? "a-warn" : undefined}>
                        {fmtZahl(k.tekstovi)} / {fmtZahl(k.kolodvori)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="a-leise a-klein">{t("admin.js_k_info")}</p>
          </>
        )}

        {korak === 3 && s && (
          <>
            <p className="a-leise a-klein">{t("admin.js_prijevod_h", { code: s.code })}</p>
            {/* 79-05: sučelje igre i Erfolgi promptom (isti prompt i provjera kao Übersetzung › Batch) */}
            {(["spiel", "erfolge"] as const).map((b) => {
              return (
                <PromptKorak
                  key={b + s.code}
                  naslov={t(b === "spiel" ? "admin.jsp_spiel" : "admin.jsp_erfolge", { code: s.code })}
                  laden={async () => {
                    const d = await rpc<UiPaket>("admin_ui_offen", { p_bereich: b, p_sprache: s.code, p_limit: 120, p_nach: null });
                    if (!d.length) return null;
                    const p = uiPromptBauen(s.code, d);
                    uiPruef.current[b] = p.pruef;
                    return p;
                  }}
                  pruefen={(a, codes) => uiPruefen(a, codes, uiPruef.current[b])}
                  spremi={async (zeilen) => (await rpc<{ gespeichert: number }>("admin_ui_uebersetzung_speichern", { p_bereich: b, p_sprache: s.code, p_zeilen: zeilen.map((z) => z.ui) })).gespeichert}
                  gotovo={() => standLaden(s.code)}
                />
              );
            })}
            <div className="a-zeile">
              <Link className="a-knopf klein" href="/uebersetzung/">
                {t("admin.app_ue_batch")}
              </Link>
              <Link className="a-knopf klein" href="/uebersetzung/oberflaeche/">
                {t("admin.ui_titel")}
              </Link>
            </div>
          </>
        )}

        {korak === 4 && s && (
          <>
            <ul className="a-stapel a-klein">
              <li>{znak(s.ui.n >= s.ui.gesamt ? "gotovo" : "nedostaje")} {t("admin.js_fehlt", { n: fmtZahl(s.ui.gesamt - s.ui.n) })}</li>
              <li>{znak(!s.ui.zamjene.length ? "gotovo" : "nedostaje")} {t("admin.js_zamjene", { n: fmtZahl(s.ui.zamjene.length) })}</li>
            </ul>
            {s.ui.zamjene.length > 0 && <p className="a-leise a-klein">{s.ui.zamjene.join(" · ")}</p>}
            <Link className="a-knopf klein" href="/uebersetzung/oberflaeche/">
              {t("admin.ui_titel")}
            </Link>
          </>
        )}

        {korak === 5 && s && (
          <>
            <p className="a-leise a-klein">{t("admin.js_nazivi_h")}</p>
            <div className="a-zeile">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={wikidata}>
                {laeuft ? t("allgemein.laedt") : t("admin.js_nazivi_knopf")}
              </button>
            </div>
            {vorschlag && (
              <>
                {Object.entries(vorschlag).map(([karta, l2]) => (
                  <div key={karta} className="a-stapel">
                    <h4 className="a-zwischentitel">
                      {karta} · {t("admin.js_nazivi_n", { n: fmtZahl(l2.length) })}
                    </h4>
                    {l2.length > 0 && <p className="a-leise a-klein">{l2.map((x) => `${x.name} → ${x.neu}`).join(" · ")}</p>}
                  </div>
                ))}
                <div className="a-zeile-rechts">
                  <button type="button" className="a-knopf haupt" disabled={laeuft || !Object.values(vorschlag).some((x) => x.length)} onClick={vorschlagSpeichern}>
                    {t("admin.js_nazivi_spremi")}
                  </button>
                </div>
              </>
            )}
            <p className="a-leise a-klein">{t("admin.js_nazivi_info")}</p>
          </>
        )}

        {korak === 6 && s && (
          <>
            <ul className="a-klein">
              <li>{znak(s.im_menue ? "gotovo" : "nedostaje")} {t(s.im_menue ? "admin.js_menue_ist" : "admin.js_menue_nicht")}</li>
            </ul>
            <div className="a-zeile">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => menue(!s.im_menue)}>
                {t(s.im_menue ? "admin.js_menue_aus_knopf" : "admin.js_menue_an_knopf")}
              </button>
            </div>
            {!s.im_menue && stanja.slice(1, 5).includes("nedostaje") && <p className="a-hinweisbox">{t("admin.js_menue_warn")}</p>}
          </>
        )}
      </Carobnjak>
    </Gruppe>
  );
}
