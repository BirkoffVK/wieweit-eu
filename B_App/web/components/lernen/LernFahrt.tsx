"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { EnterTaste } from "../ui/EnterTaste";
import { useRef, useState } from "react";
import { Tipp } from "../Tipp";
import { AbcdAntworten } from "../ui/AbcdAntworten";
import { klang } from "@/lib/klang";
import { t } from "@/lib/texte";
import { STUFEN, type LernFrage, type LernStand } from "@/lib/lernen";
import { TYP_TEXT } from "./konstanten";

const PARALLEL_KLJUC = "wieweit:lernen:zweisprachig";

export function LernFahrt({
  fragen,
  stand,
  onAntwort,
  onEnde,
  onRichtig,
  onAbbrechen,
}: {
  fragen: LernFrage[];
  stand: LernStand;
  onAntwort: (kod: string, richtig: boolean) => void;
  onEnde: (richtig: number) => void;
  onRichtig?: (pos: number) => void; // položaj vlaka na liniji: točno = stanica naprijed, krivo = stanica natrag (ne ispod 0)
  onAbbrechen?: () => void; // 72-07: „✕ Prekini“
}) {
  // prekidač „Zweisprachig“ je stalno vidljiv kad bilo koje pitanje vožnje ima drugi jezik (ispravak 2. 12., Kresimir)
  const zweiMoeglich = fragen.some((q) => q.parallel);
  const [i, setI] = useState(0);
  const [gewaehlt, setGewaehlt] = useState<number | null>(null);
  const [richtigZahl, setRichtigZahl] = useState(0);
  const posRef = useRef(0);
  const [zweisprachig, setZweisprachig] = useState(() => {
    try {
      return localStorage.getItem(PARALLEL_KLJUC) === "1";
    } catch {
      return false;
    }
  });
  const zweiSetzen = (an: boolean) => {
    setZweisprachig(an);
    try {
      localStorage.setItem(PARALLEL_KLJUC, an ? "1" : "0");
    } catch {}
  };
  if (!fragen.length)
    return (
      <>
        <p className="leise">{t("lernen.nichts_faellig")}</p>
        <button className="knopf gross" onClick={() => onEnde(0)}>
          {t("lernen.zur_strecke")}
        </button>
      </>
    );
  if (i >= fragen.length) return null;
  const f = fragen[i];
  const beantwortet = gewaehlt !== null;
  const weiterKlick = () => {
    setGewaehlt(null);
    if (i + 1 >= fragen.length) onEnde(richtigZahl);
    setI((n) => n + 1);
  };
  const waehlen = (k: number) => {
    if (beantwortet) return;
    const ok = k === f.richtige;
    setGewaehlt(k);
    if (ok) setRichtigZahl((n) => n + 1);
    posRef.current = Math.max(0, posRef.current + (ok ? 1 : -1));
    onRichtig?.(posRef.current);
    klang(ok ? "duell_richtig" : "duell_falsch");
    onAntwort(f.kod, ok);
  };
  return (
    <div className="duell-frage lernen-frage">
      <div className="lernen-fortschritt" role="progressbar" aria-valuemin={0} aria-valuemax={fragen.length} aria-valuenow={i}>
        <span style={{ width: `${(i / fragen.length) * 100}%` }} />
      </div>
      <p className="leise klein lernen-frage-kopf">
        {onAbbrechen && (
          <button type="button" className="knopf-pille lernen-abbrechen" onClick={onAbbrechen}>
            ✕ {t("allgemein.abbrechen")}
          </button>
        )}
        {/* 73-08: tekst u vlastitom bloku (lomi se unutra) – „✕ Abbrechen“ ostaje u istom redu, desno */}
        <span className="lernen-frage-kopf-text">
          {t("lernen.frage_nr", { n: i + 1, von: fragen.length })} · {t(TYP_TEXT[f.typ])}
          {f.stufe != null && (
            <span className="lernen-stufe">
              {f.stufe > STUFEN ? t("lernen.wiederholung") : t("lernen.stufe", { n: f.stufe, von: STUFEN })}
            </span>
          )}
        </span>
      </p>
      <h3 className="duell-frage-text">
        {f.frage}
        {f.hinweis && (
          <>
            {" "}
            <Tipp text={f.hinweis} label={t("lernen.hinweis_aria")} />
          </>
        )}
      </h3>
      <EnterTaste onEnter={beantwortet ? weiterKlick : undefined} onWahl={beantwortet ? undefined : waehlen} />
      {zweiMoeglich && (
        <label className="lernen-zwei">
          <input type="checkbox" checked={zweisprachig} onChange={(e) => zweiSetzen(e.target.checked)} /> {t("lernen.zweisprachig")}
        </label>
      )}
      <AbcdAntworten
        optionen={f.optionen}
        richtige={beantwortet ? f.richtige : null}
        gewaehlt={gewaehlt}
        gesperrt={beantwortet}
        onWaehlen={waehlen}
      />
      {f.parallel && zweisprachig && (
        <div className="lernen-parallel" aria-label={t("lernen.parallel_aria")}>
          <p className="lernen-parallel-frage">{f.parallel.frage}</p>
          <ul className="lernen-parallel-opt">
            {f.parallel.optionen.map((o, k) => (
              <li key={k} className={beantwortet && k === f.parallel!.richtige ? "richtig" : ""}>
                {o}
              </li>
            ))}
          </ul>
        </div>
      )}
      <div aria-live="assertive">
        {beantwortet && (
          <p className={`duell-urteil ${gewaehlt === f.richtige ? "ok" : "meldung"}`}>
            {gewaehlt === f.richtige ? t("lernen.richtig") : t("lernen.falsch", { richtig: f.optionen[f.richtige] })}
            {f.stufe != null && (
              <span className="lernen-stufe-neu">
                {gewaehlt === f.richtige
                  ? f.stufe >= STUFEN
                    ? ` ${t("lernen.stufe_gelernt")}`
                    : ` ↑ ${t("lernen.stufe", { n: f.stufe + 1, von: STUFEN })}`
                  : f.stufe > 2
                    ? ` ↓ ${t("lernen.stufe", { n: 2, von: STUFEN })}`
                    : ""}
              </span>
            )}
          </p>
        )}
      </div>
      {beantwortet && (
        <button
          className="knopf haupt gross"
          onClick={weiterKlick}
        >
          {i + 1 < fragen.length ? t("lernen.weiter") : t("lernen.ankommen")}
        </button>
      )}
    </div>
  );
}
