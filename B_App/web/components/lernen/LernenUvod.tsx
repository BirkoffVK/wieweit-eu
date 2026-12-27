"use client";
// Kresimir 13. 12. 2026: „onboarding wizard za Lernen i omogućiti restart tutoriala“ – pri prvom ulasku u Lernen tri koraka:
// 1 materinji jezik (zadano: jezik sučelja) → 2 jezik koji učim (bez materinjeg) → 3 kako se uči (linije, stanice, vožnja, kontrola) → Kreni.
// Izbor ide u postojeće postavke Lernena (mutterWaehlen, zielSetzen – isto kao par jezika u pregledu). Ponovno: „Uvod u Lernen“ u pregledu Lernena.
// 96-06 (Kresimir 17. 12. 2026): još dva koraka – 4 karta (zone, „?“, pan i zoom, 🚆) i 5 odgovaranje (klik / 1 2 3 4 / A B C D, Enter,
// na dva jezika, traka napretka); korak 3 i stupnjevi stanice 1/5 → 5/5 u bojama semafora.
import { useEffect, useRef, useState } from "react";
import { aktivanSetzen, otvoren, oznaciVidjen } from "@/lib/carobnjaci";
import { flagge } from "@/lib/liga";
import { sprachName, t } from "@/lib/texte";
import type { Sprache } from "@/lib/lernen";

export const LERNEN_UVOD = "wieweit:lernen_uvod";
export function lernenUvodOffen(): boolean {
  try {
    return otvoren("lernen"); // 88-07: viđeni čarobnjaci (stari ključ LERNEN_UVOD se preuzima), admin uklj / isklj
  } catch {
    return false;
  }
}
export function lernenUvodGotov() {
  try {
    localStorage.setItem(LERNEN_UVOD, "1");
  } catch {}
  oznaciVidjen("lernen");
  aktivanSetzen({ id: "hilfe", k: 0 }); // kraj svakog čarobnjaka pokazuje ❓
}

export function LernenUvod({
  sprachen,
  uiVon,
  mutter,
  ziel,
  mutterWaehlen,
  zielSetzen,
  fertig,
}: {
  sprachen: Sprache[];
  uiVon: Record<string, string>;
  mutter: Sprache;
  ziel: Sprache;
  mutterWaehlen: (m: string) => void;
  zielSetzen: (z: Sprache) => void;
  fertig: () => void;
}) {
  const [korak, setKorak] = useState(1);
  const ZADNJI = 5;
  const naslov = useRef<HTMLHeadingElement>(null);
  useEffect(() => naslov.current?.focus(), [korak]);
  const name = (s: Sprache) => sprachName(uiVon[s] ?? s); // 106-03: izvorni naziv iz baze; oznaka skupine (chi, cls) → jezik sučelja (it-CH, es-CL)
  const izbor = (s: Sprache, an: boolean, klik: () => void) => (
    <button key={s} type="button" className={an ? "willkommen-izbor an" : "willkommen-izbor"} aria-pressed={an} onClick={klik}>
      <span className="wk-znak" aria-hidden="true">
        {uiVon[s] ? flagge(uiVon[s]) : ""}
      </span>
      <span>{name(s)}</span>
    </button>
  );
  return (
    <section className="kasten lernen-uvod" aria-labelledby="lu-titel">
      <p className="leise klein">{t("vodic.schritt", { i: korak, n: ZADNJI })}</p>
      <h2 id="lu-titel" ref={naslov} tabIndex={-1}>
        {t(
          korak === 1 ? "lernen_uvod.mutter" : korak === 2 ? "lernen_uvod.ziel" : korak === 3 ? "lernen_uvod.wie" : korak === 4 ? "lernen_uvod.karte" : "lernen_uvod.antworten"
        )}
      </h2>
      {korak === 1 && (
        <div className="willkommen-liste">
          {sprachen.map((s) =>
            izbor(s, s === mutter, () => {
              mutterWaehlen(s);
              setKorak(2);
            })
          )}
        </div>
      )}
      {korak === 2 && (
        <div className="willkommen-liste">
          {sprachen
            .filter((s) => s !== mutter)
            .map((s) =>
              izbor(s, s === ziel, () => {
                zielSetzen(s);
                setKorak(3);
              })
            )}
        </div>
      )}
      {korak === 3 && (
        <ol className="lernen-uvod-tocke">
          <li>
            <span aria-hidden>🚆</span> {t("lernen_uvod.t1")}
          </li>
          <li>
            <span aria-hidden>📍</span> {t("lernen_uvod.t2")}
          </li>
          <li>
            <span aria-hidden>🚦</span>
            <span>
              {t("lernen_uvod.t4")}{" "}
              {[1, 2, 3, 4, 5].map((n) => (
                <span key={n} className={`lernen-stupanj s${n}`}>
                  {n}/5
                </span>
              ))}
            </span>
          </li>
          <li>
            <span aria-hidden>✅</span> {t("lernen_uvod.t3")}
          </li>
        </ol>
      )}
      {korak === 4 && (
        <ol className="lernen-uvod-tocke">
          <li>
            <span aria-hidden>🎯</span> {t("lernen_uvod.k1")}
          </li>
          <li>
            <span aria-hidden>❓</span> {t("lernen_uvod.k2")}
          </li>
          <li>
            <span aria-hidden>🔍</span> {t("lernen_uvod.k3")}
          </li>
        </ol>
      )}
      {korak === 5 && (
        <ol className="lernen-uvod-tocke">
          <li>
            <span aria-hidden>👆</span> {t("lernen_uvod.a1")}
          </li>
          <li>
            <span aria-hidden>⏎</span> {t("lernen_uvod.a2")}
          </li>
          <li>
            <span aria-hidden>●○</span> {t("lernen_uvod.a3")}
          </li>
        </ol>
      )}
      <div className="vodic-zeile">
        {korak > 1 && (
          <button type="button" className="link-knopf" onClick={() => setKorak((k) => Math.max(1, k - 1))}>
            {t("willkommen.natrag")}
          </button>
        )}
        {korak === ZADNJI ? (
          <button
            type="button"
            className="knopf haupt"
            onClick={() => {
              lernenUvodGotov();
              fertig();
            }}
          >
            {t("vodic.fertig")}
          </button>
        ) : (
          <button type="button" className="knopf" onClick={() => setKorak((k) => Math.min(ZADNJI, k + 1))}>
            {t("vodic.dalje")}
          </button>
        )}
      </div>
    </section>
  );
}
