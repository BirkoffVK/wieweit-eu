"use client";
// Sprint 63-06 (odluke Kresimira 4./5. 12. 2026): Übersetzung › Einzeln – KORAK 2: prijevod sadržaja na ciljni jezik (kopiranje u chat).
// 63-06c: logika prompta i provjere u lib/uebersetzung.ts (dijeli je s Übersetzung › Batch).
// Tijek: ciljni jezik + vrsta → „Paket laden“ (admin_uebersetzen_offen: stavke bez teksta na ciljnom jeziku, izvor de/hr/en) →
// prompt (jezično neutralan, upute na engleskom) → „Prompt kopieren“ → prijevod u KI → odgovor zalijepiti → „Prüfen“
// (svaka šifra točno jednom, nema stranih šifri ni praznih prijevoda; „?“ = model nije siguran) → „Übernehmen“ (admin_uebersetzung_speichern).
// Pravila prompta: A_Doku/AC_Sprint/ZZ_kasnije/63_Sprint_Jedinstvene_sifre_sadrzaja.md › „Pravila prompta za prijevod“ – bez aliasa, bez Wikipedije.
// Lernen ima vlastiti paket (W/S/F) – 63-06b.
import { useCallback, useEffect, useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, sprachNameIn, t, tn } from "@web/lib/texte";
import { ARTEN, PAKET, SPEICHER, ZIELE, promptBauen, pruefen, type Art, type Pruefung, type Stand } from "@/lib/uebersetzung";
import { abc } from "@/lib/abc";

// 73-09: zaokruživanje nadolje na jednu decimalu – „100 %“ samo kad je sve prevedeno (prije 136.208 / 136.294 = „100 %“)
const prozAbgerundet = (fertig: number, gesamt: number) => `${fmtZahl(Math.floor((1000 * fertig) / gesamt) / 10, { maximumFractionDigits: 1 })} %`;

export default function Uebersetzen() {
  const [ziel, setZiel] = useState<string>(() => {
    try {
      return localStorage.getItem(SPEICHER) || "hr-HR";
    } catch {
      return "hr-HR";
    }
  });
  const [art, setArt] = useState<Art>("katalog_antwort");
  const [anzahl, setAnzahl] = useState(PAKET.katalog_antwort);
  const [stand, setStand] = useState<Stand | null>(null);
  const [prompt, setPrompt] = useState<{ text: string; codes: string[]; art: Art; ziel: string } | null>(null);
  const [antwort, setAntwort] = useState("");
  const [pr, setPr] = useState<Pruefung | null>(null);
  const [mitUnsicher, setMitUnsicher] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const sprache = ziel.slice(0, 2);

  const ladenStand = useCallback(() => {
    rpc<Stand>("admin_uebersetzen_stand", { p_sprache: sprache })
      .then(setStand)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [sprache]);
  useEffect(() => {
    ladenStand();
    try {
      localStorage.setItem(SPEICHER, ziel);
    } catch {}
  }, [ladenStand, ziel]);

  async function paketLaden() {
    setLaeuft(true);
    setMeldung(null);
    setPr(null);
    setAntwort("");
    try {
      const d = await rpc<unknown[]>("admin_uebersetzen_offen", { p_art: art, p_sprache: sprache, p_limit: anzahl });
      if (!d.length) {
        setPrompt(null);
        setMeldung({ text: t("admin.app_ue_nichts") });
      } else setPrompt({ ...promptBauen(art, ziel, d), art, ziel });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  async function kopieren() {
    if (!prompt) return;
    try {
      await navigator.clipboard.writeText(prompt.text);
      setMeldung({ text: t("admin.app_ue_kopiert") });
    } catch {
      setMeldung({ text: t("admin.app_ue_kopieren_fehler"), fehler: true });
    }
  }
  async function uebernehmen() {
    if (!prompt || !pr) return;
    const zeilen = [...pr.gut, ...(mitUnsicher ? pr.unsicher : [])].map((z) => ({ code: z.code, text: z.text, erklaerung: z.erklaerung ?? null }));
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rpc<{ gespeichert: number }>("admin_uebersetzung_speichern", { p_art: prompt.art, p_sprache: prompt.ziel.slice(0, 2), p_zeilen: zeilen });
      setMeldung({ text: tn("admin.app_ue_gespeichert", r.gespeichert) });
      setPrompt(null);
      setPr(null);
      setAntwort("");
      ladenStand();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const tokens = useMemo(() => (prompt ? Math.round(prompt.text.length / 3.5) : 0), [prompt]);
  return (
    <Gruppe bereich="uebersetzung">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_uebersetzen")}</h2>
        <Tipp text={t("admin.app_ue_tipp")} label={t("tipp.was_ist", { name: t("admin.app_uebersetzen") })} />
      </div>

      <div className="a-filter">
        <label>
          <span>{t("admin.app_ue_ziel")}</span>
          <select value={ziel} onChange={(e) => (setZiel(e.target.value), setPrompt(null), setPr(null))}>
            {abc(ZIELE, sprachNameIn).map((z) => (
              <option key={z} value={z}>
                {sprachNameIn(z)} ({z}){/* 73-09: na jeziku admina, kao Batch (zielName ostaje engleski – za prompt) */}
              </option>
            ))}
          </select>
        </label>
      </div>

      {stand && (
        <div className="a-kacheln a-kacheln-3">
          {ARTEN.map((a) => (
            <button key={a} type="button" className={a === art ? "a-kachel a-kachel-an" : "a-kachel"} onClick={() => (setArt(a), setAnzahl(PAKET[a]), setPrompt(null), setPr(null))}>
              <span className="a-leise">{t(`admin.app_ue_art_${a}` as Parameters<typeof t>[0])}</span>
              <b>{stand[a].gesamt ? prozAbgerundet(stand[a].fertig, stand[a].gesamt) : "–"}</b>
              <span className="a-leise">{t("admin.app_ue_fertig", { n: fmtZahl(stand[a].fertig), von: fmtZahl(stand[a].gesamt) })}</span>
            </button>
          ))}
        </div>
      )}

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}

      <section className="a-karte a-stapel">
        <h3 className="a-zwischentitel">{t("admin.app_ue_schritt1", { art: t(`admin.app_ue_art_${art}` as Parameters<typeof t>[0]) })}</h3>
        <div className="a-filter">
          <label>
            <span>{t(art === "katalog_antwort" ? "admin.app_ue_anzahl_antworten" : "admin.app_ue_anzahl_fragen")}</span>
            <input className="a-schmal" type="number" min={1} max={art === "duell" ? 200 : 1000} value={anzahl} onChange={(e) => setAnzahl(Math.max(1, Number(e.target.value) || 1))} />
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={paketLaden}>
              {t("admin.app_ue_laden")}
            </button>
          </div>
        </div>
        {prompt && (
          <>
            <div className="a-ki-feld">
              <span className="a-leise a-klein">{t("admin.app_ue_prompt_info", { n: fmtZahl(prompt.codes.length), tokens: fmtZahl(tokens) })}</span>
              <textarea className="a-ki-roh" readOnly value={prompt.text} />
            </div>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" onClick={kopieren}>
                {t("admin.app_ue_kopieren")}
              </button>
            </div>
          </>
        )}
      </section>

      {prompt && (
        <section className="a-karte a-stapel">
          <h3 className="a-zwischentitel">{t("admin.app_ue_schritt2")}</h3>
          <div className="a-ki-feld">
            <textarea value={antwort} onChange={(e) => (setAntwort(e.target.value), setPr(null))} placeholder={t("admin.app_ue_einfuegen")} />
          </div>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf" disabled={!antwort.trim()} onClick={() => setPr(pruefen(prompt.art, antwort, prompt.codes))}>
              {t("admin.app_ue_pruefen")}
            </button>
          </div>
          {pr && (
            <>
              <p className={pr.fehlen.length || pr.fremd.length || pr.doppelt.length || pr.leer.length ? "a-meldung" : "a-hinweisbox gruen"}>
                {t("admin.app_ue_ergebnis", {
                  gut: fmtZahl(pr.gut.length), unsicher: fmtZahl(pr.unsicher.length), fehlen: fmtZahl(pr.fehlen.length),
                  fremd: fmtZahl(pr.fremd.length), doppelt: fmtZahl(pr.doppelt.length), leer: fmtZahl(pr.leer.length),
                })}
              </p>
              {pr.unsicher.length > 0 && (
                <div className="a-tab-scroll">
                  <table className="a-tab a-links">
                    <thead>
                      <tr>
                        <th>{t("admin.app_ue_code")}</th>
                        <th>{t("admin.app_ue_uebersetzung")}</th>
                      </tr>
                    </thead>
                    <tbody>
                      {pr.unsicher.map((z) => (
                        <tr key={z.code}>
                          <td>{z.code}</td>
                          <td>{z.text}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
              {pr.fehlen.length > 0 && <p className="a-leise a-klein">{t("admin.app_ue_fehlen", { codes: pr.fehlen.slice(0, 20).join(", ") + (pr.fehlen.length > 20 ? " …" : "") })}</p>}
              <div className="a-nav-zeile">
                <label className="a-zeile">
                  <input type="checkbox" checked={mitUnsicher} onChange={(e) => setMitUnsicher(e.target.checked)} /> {t("admin.app_ue_mit_unsicher")}
                </label>
                <button type="button" className="a-knopf haupt" disabled={laeuft || !(pr.gut.length || (mitUnsicher && pr.unsicher.length))} onClick={uebernehmen}>
                  {tn("admin.app_ue_uebernehmen", pr.gut.length + (mitUnsicher ? pr.unsicher.length : 0))}
                </button>
              </div>
            </>
          )}
        </section>
      )}
      <p className="a-leise a-klein">{t("admin.app_ue_hinweis")}</p>
    </Gruppe>
  );
}
