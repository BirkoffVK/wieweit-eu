"use client";
// Sprint 79 (Kresimir 10. 12. 2026: „stvari za koje treba AI riješiti promptom koji ja kopiram u LLM i rezultat vratim nazad u čarobnjak“):
// zajednički korak čarobnjaka – paket iz baze → prompt (kopiraj u bilo koji LLM) → zalijepi odgovor → provjera po šiframa → spremi.
// Isti tijek kao Übersetzung › Einzeln (lib/uebersetzung.ts: pruefen; „?“ = model nije siguran).
import { useMemo, useState } from "react";
import { pruefen as pruefenStd, type Pruefung, type Zeile } from "@/lib/uebersetzung";
import { aktionFehler } from "./Protokoll";
import { fmtZahl, t, tn } from "@web/lib/texte";

type Props = {
  naslov: string;
  info?: string;
  /** 13. 12.: redak stanja ispod naslova (npr. „⚠️ hr: 15 / 176“) – koliko je još otvoreno */
  stand?: string;
  /** paket → prompt; null = ništa otvoreno */
  laden: () => Promise<{ text: string; codes: string[] } | null>;
  pruefen?: (antwort: string, codes: string[]) => Pruefung;
  /** prihvaćeni retci → broj spremljenih */
  spremi: (zeilen: Zeile[]) => Promise<number>;
  gotovo?: () => void | Promise<void>;
};

export default function PromptKorak({ naslov, info, stand, laden, pruefen, spremi, gotovo }: Props) {
  const [prompt, setPrompt] = useState<{ text: string; codes: string[] } | null>(null);
  const [antwort, setAntwort] = useState("");
  const [pr, setPr] = useState<Pruefung | null>(null);
  const [mitUnsicher, setMitUnsicher] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const tokens = useMemo(() => (prompt ? Math.round(prompt.text.length / 3.5) : 0), [prompt]);

  async function posao(f: () => Promise<void>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      await f();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const paket = () =>
    posao(async () => {
      setPr(null);
      setAntwort("");
      const p = await laden();
      setPrompt(p);
      if (!p) setMeldung({ text: t("admin.app_ue_nichts") });
    });
  const kopieren = async () => {
    if (!prompt) return;
    try {
      await navigator.clipboard.writeText(prompt.text);
      setMeldung({ text: t("admin.app_ue_kopiert") });
    } catch {
      setMeldung({ text: t("admin.app_ue_kopieren_fehler"), fehler: true });
    }
  };
  const uebernehmen = () =>
    posao(async () => {
      if (!pr) return;
      const n = await spremi([...pr.gut, ...(mitUnsicher ? pr.unsicher : [])]);
      setMeldung({ text: tn("admin.app_ue_gespeichert", n) });
      setPrompt(null);
      setPr(null);
      setAntwort("");
      await gotovo?.();
    });

  return (
    <section className="a-karte a-stapel">
      <h4 className="a-zwischentitel">{naslov}</h4>
      {stand && <p className="a-klein">{stand}</p>}
      {info &&<p className="a-leise a-klein">{info}</p>}
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <div className="a-zeile-rechts">
        <button type="button" className={prompt ? "a-knopf" : "a-knopf haupt"} disabled={laeuft} onClick={paket}>
          {t("admin.app_ue_laden")}
        </button>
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
          <div className="a-ki-feld">
            <textarea value={antwort} onChange={(e) => (setAntwort(e.target.value), setPr(null))} placeholder={t("admin.app_ue_einfuegen")} />
          </div>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf" disabled={!antwort.trim()} onClick={() => setPr((pruefen ?? ((a, c) => pruefenStd("netz", a, c)))(antwort, prompt.codes))}>
              {t("admin.app_ue_pruefen")}
            </button>
          </div>
        </>
      )}
      {prompt && pr && (
        <>
          <p className={pr.fehlen.length || pr.fremd.length || pr.doppelt.length || pr.leer.length || pr.ungueltig.length ? "a-meldung" : "a-hinweisbox gruen"}>
            {t("admin.app_ue_ergebnis", {
              gut: fmtZahl(pr.gut.length), unsicher: fmtZahl(pr.unsicher.length), fehlen: fmtZahl(pr.fehlen.length),
              fremd: fmtZahl(pr.fremd.length), doppelt: fmtZahl(pr.doppelt.length), leer: fmtZahl(pr.leer.length),
            })}
          </p>
          {pr.unsicher.length > 0 && (
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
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
  );
}
