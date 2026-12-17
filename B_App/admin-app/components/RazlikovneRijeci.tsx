"use client";
// Sprint 92-07 (Kresimir 15. 12. 2026): razlikovne riječi (`kurz`) po skupini i jeziku sadržaja – stanje i „Generiraj“.
// Računa Edge `fahrt` radnja `razlikovne` istim kodom kao igra, dio po dio (40 pitanja po pozivu); upisuje samo promijenjene retke,
// ručno uređene (kurz_rucno, 92-08) ne dira. Pokrenuti nakon svake dopune odgovora (uputa 92-10).
// 16. 12. 2026: stanje iz snimke (admin_stanje); nakon „Generiraj“ snima se samo ta skupina i jezik.
import { useState } from "react";
import { rpc, sb } from "@/lib/admin";
import type { KurzStand, Snimka } from "@/lib/stanje";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t } from "@web/lib/texte";

type Dio = { fragen: number; antworten: number; geaendert: number; weiter: string; kraj: boolean };

export default function RazlikovneRijeci(p: {
  zielgruppe: string;
  jezici: string[];
  stand: Record<string, KurzStand | undefined>;
  onSnimka: (s: Snimka) => void;
}) {
  const [laeuft, setLaeuft] = useState<string | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  async function generiraj(sprache: string) {
    setLaeuft(sprache);
    setMeldung(null);
    let od = "", fragen = 0, antworten = 0, geaendert = 0;
    try {
      for (;;) {
        const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "razlikovne", zielgruppe: p.zielgruppe, sprache, od, limit: 40 } });
        if (error) throw error;
        const d = data as Dio;
        fragen += d.fragen;
        antworten += d.antworten;
        geaendert += d.geaendert;
        setMeldung({ text: t("admin.rr_laeuft", { sprache, fragen: fmtZahl(fragen), geaendert: fmtZahl(geaendert) }) });
        if (d.kraj || d.weiter === od) break;
        od = d.weiter;
      }
      setMeldung({ text: t("admin.rr_ok", { sprache, fragen: fmtZahl(fragen), antworten: fmtZahl(antworten), geaendert: fmtZahl(geaendert) }) });
      p.onSnimka(await rpc<Snimka>("admin_stanje_snimi_izvor", { p_zielgruppe: p.zielgruppe, p_sprache: sprache }));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
    setLaeuft(null);
  }

  if (!p.jezici.length) return null;
  return (
    <div className="a-stapel">
      <div className="a-werkzeuge">
        <span className="a-klein">
          <b>{t("admin.rr_titel")}</b>
        </span>
        <Tipp text={t("admin.rr_hinweis")} label={t("tipp.was_ist", { name: t("admin.rr_titel") })} />
        {p.jezici.map((j) => {
          const s = p.stand[j];
          return (
            <span key={j} className="a-klein">
              {s
                ? t("admin.rr_stand", { sprache: j, gen: fmtZahl(s.generirano), n: fmtZahl(s.odgovora), mit: fmtZahl(s.s_rijecima), rucno: fmtZahl(s.rucno) })
                : `${j}: ${t("admin.st_nema")}`}{" "}
              <button type="button" className="a-knopf klein" disabled={laeuft !== null} onClick={() => generiraj(j)}>
                {t("admin.rr_knopf")}
              </button>
            </span>
          );
        })}
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise a-klein"}>{meldung.text}</p>}
    </div>
  );
}
