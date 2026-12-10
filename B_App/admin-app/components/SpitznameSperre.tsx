"use client";
// 78-00k (Kresimir 10. 12. 2026: sadržaj bez builda): zabranjene riječi u nadimku igrača (baza spitzname_sperre) – Edge ih čita iz baze (60 s).
// reserviert = početak imena (službene uloge), irgendwo = bilo gdje (i spojeno), anfang = početak riječi (inače bi blokirale Marschall, Torpedo …).
// Baza: admin_spitzname_sperre / admin_spitzname_sperre_setzen (samo a–z, 0–9 – uspoređuje se s normaliziranim nadimkom).
import { useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { t, textDa } from "@web/lib/texte";

const ARTEN = ["reserviert", "irgendwo", "anfang"] as const;
type Art = (typeof ARTEN)[number];
type Liste = Partial<Record<Art, string[]>>;
const fehlerText = (e: unknown) => {
  const m = e instanceof Error ? e.message : String(e);
  const k: string = `admin.nk_fehler_${m}`;
  return textDa(k) ? t(k) : m;
};

export function SpitznameSperre() {
  const [liste, setListe] = useState<Liste | null>(null);
  const [neu, setNeu] = useState<Record<Art, string>>({ reserviert: "", irgendwo: "", anfang: "" });
  const [fehler, setFehler] = useState("");
  const [laeuft, setLaeuft] = useState(false);

  useEffect(() => {
    rpc<Liste>("admin_spitzname_sperre").then(setListe, (e) => setFehler(fehlerText(e)));
  }, []);

  async function setzen(art: Art, wort: string, weg: boolean) {
    setFehler("");
    setLaeuft(true);
    try {
      setListe(await rpc<Liste>("admin_spitzname_sperre_setzen", { p_wort: wort, p_art: art, p_weg: weg }));
      if (!weg) setNeu((n) => ({ ...n, [art]: "" }));
    } catch (e) {
      setFehler(fehlerText(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <section className="a-karte a-regeln" aria-labelledby="a-h-sperre">
      <h3 id="a-h-sperre">{t("admin.nk_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.nk_hinweis")}</p>
      {!liste && !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {liste &&
        ARTEN.map((art) => (
          <div key={art} className="a-sperre">
            <h4>{t(`admin.nk_art_${art}`)}</h4>
            <p className="a-sperre-woerter">
              {(liste[art] ?? []).map((w) => (
                <button key={w} type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setzen(art, w, true)} title={t("admin.nk_weg")}>
                  {w} ×
                </button>
              ))}
            </p>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                if (neu[art].trim()) setzen(art, neu[art], false);
              }}
            >
              <input value={neu[art]} onChange={(e) => setNeu((n) => ({ ...n, [art]: e.target.value }))} aria-label={t(`admin.nk_art_${art}`)} maxLength={30} />{" "}
              <button type="submit" className="a-knopf klein" disabled={laeuft || !neu[art].trim()}>
                {t("admin.nk_dodaj")}
              </button>
            </form>
          </div>
        ))}
      {fehler && <p className="a-meldung">{fehler}</p>}
    </section>
  );
}
