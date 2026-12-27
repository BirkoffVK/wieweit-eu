"use client";
// Sprint 105-05: rokovi brisanja iz pravila privatnosti (Rad › Pretplate i povrati). Brisanje je isključeno dok ga Kresimir ne uključi, i to tek nakon popisa.
// Popis se čita na gumb jer prolazi kroz sve goste. Briše noćni posao u bazi (loeschfristen_lauf).
import { useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Art = "gast" | "sperre" | "zahlung";
type Frist = { art: Art; wert: number; versprochen: number; wert_min: number; wert_max: number; aktiv: boolean; letzter_lauf: string | null; letzte_anzahl: number; gesamt: number };
type Vorschau = Record<Art, { alle: number; faellig: number; naechste: string | null; liste: { name: string; ende: string; n: number }[] }>;
const tag = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" });
const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });

export function Loeschfristen() {
  const [fristen, setFristen] = useState<Frist[] | null>(null);
  const [vorschau, setVorschau] = useState<Vorschau | null>(null);
  const [neu, setNeu] = useState<Partial<Record<Art, string>>>({});
  const [fehler, setFehler] = useState("");
  const [laeuft, setLaeuft] = useState(false);

  useEffect(() => {
    rpc<Frist[]>("admin_loeschfristen")
      .then(setFristen)
      .catch((e) => setFehler(aktionFehler(e)));
  }, []);

  async function tun(was: () => Promise<void>) {
    setLaeuft(true);
    setFehler("");
    try {
      await was();
    } catch (e) {
      setFehler(aktionFehler(e));
    } finally {
      setLaeuft(false);
    }
  }
  const zeigen = () => tun(async () => setVorschau(await rpc<Vorschau>("admin_loeschfristen_vorschau")));
  const setzen = (f: Frist, wert: number, aktiv: boolean) =>
    tun(async () => {
      setFristen(await rpc<Frist[]>("admin_loeschfrist_setzen", { p_art: f.art, p_wert: wert, p_aktiv: aktiv }));
      setNeu((n) => ({ ...n, [f.art]: undefined }));
      if (wert !== f.wert) setVorschau(null); // drugi rok = drugi popis
    });
  async function schalten(f: Frist) {
    if (!f.aktiv && !(await frage(t("admin.lf_frage", { was: t(`admin.lf_${f.art}`), n: fmtZahl(vorschau?.[f.art].faellig ?? 0) }), t("admin.lf_einschalten")))) return;
    await setzen(f, f.wert, !f.aktiv);
  }

  return (
    <section className="a-karte" id="loeschfristen">
      <h3 className="a-zwischentitel">{t("admin.lf_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.lf_hinweis")}</p>
      {fehler && <p className="a-meldung">{fehler}</p>}
      {!fristen ? (
        !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => void zeigen()}>
            {t("admin.lf_liste")}
          </button>
          {fristen.map((f) => {
            const v = vorschau?.[f.art];
            const eingabe = neu[f.art] ?? String(f.wert);
            const wert = Number(eingabe);
            const gueltig = Number.isInteger(wert) && wert >= f.wert_min && wert <= f.wert_max;
            return (
              <div key={f.art}>
                <h4>{t(`admin.lf_${f.art}`)}</h4>
                <div className="a-zeile">
                  <input
                    type="number"
                    aria-label={`${t(`admin.lf_${f.art}`)}: ${t("admin.lf_frist")}`}
                    min={f.wert_min}
                    max={f.wert_max}
                    value={eingabe}
                    onChange={(e) => setNeu({ ...neu, [f.art]: e.target.value })}
                  />
                  <span>{t(`admin.lf_${f.art}_ab`)}</span>
                  {wert !== f.wert && (
                    <button type="button" className="a-knopf klein" disabled={laeuft || !gueltig} onClick={() => void setzen(f, wert, f.aktiv)}>
                      {t("allgemein.speichern")}
                    </button>
                  )}
                </div>
                {wert > f.versprochen && <p className="a-meldung a-klein">{t("admin.lf_laenger", { n: f.versprochen })}</p>}
                <div className="a-zeile">
                  <b>{t(f.aktiv ? "admin.lf_an" : "admin.lf_aus")}</b>
                  <button type="button" className="a-knopf klein" disabled={laeuft || (!f.aktiv && !v)} onClick={() => void schalten(f)}>
                    {t(f.aktiv ? "admin.lf_ausschalten" : "admin.lf_einschalten")}
                  </button>
                  {!f.aktiv && !v && <span className="a-leise a-klein">{t("admin.lf_zuerst")}</span>}
                </div>
                {f.letzter_lauf && (
                  <p className="a-leise a-klein">{t("admin.lf_lauf", { zeit: zeit(f.letzter_lauf), n: fmtZahl(f.letzte_anzahl), gesamt: fmtZahl(f.gesamt) })}</p>
                )}
                {v && (
                  <p className={v.faellig ? "a-meldung" : "a-leise"}>
                    {t("admin.lf_faellig", { n: fmtZahl(v.faellig), von: fmtZahl(v.alle) })}
                    {v.naechste && ` · ${t("admin.lf_naechste", { datum: tag(v.naechste) })}`}
                  </p>
                )}
                {v && v.liste.length > 0 && (
                  <div className="a-tab-scroll">
                    <table className="a-tab a-links">
                      <thead>
                        <tr>
                          <th>{t("admin.lf_wer")}</th>
                          <th>{t("admin.lf_ende")}</th>
                          <th>{t("admin.lf_n")}</th>
                        </tr>
                      </thead>
                      <tbody>
                        {v.liste.map((x, i) => (
                          <tr key={i}>
                            <td>{x.name}</td>
                            <td>{tag(x.ende)}</td>
                            <td>{fmtZahl(x.n)}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </div>
            );
          })}
        </>
      )}
    </section>
  );
}
