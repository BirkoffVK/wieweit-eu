"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { useEffect } from "react";
import { ZAHLEN_LINIE } from "@/lib/zahlen";
import { klang } from "@/lib/klang";
import { t, tn } from "@/lib/texte";
import { SAVLADANO, savladano, type LernDaten, type LernStand } from "@/lib/lernen";
import { stanicaIme, stationenDer, istFertig, KONFETTI, type VorFahrt } from "./konstanten";
import type { LernKartaIgra } from "./LernKartaFeld";

// dolazak: vlak se vozi po maloj traci do aktualne stanice; nova osvojena stanica = konfeti i zvuk
// 94-07: imena stanica s karte jezika (stanicaIme) – bez gradova i pozdrava grada
export function LernAnkunft({
  daten,
  stand,
  karta,
  vor,
  ergebnis,
  weiter,
}: {
  daten: LernDaten;
  stand: LernStand;
  karta: LernKartaIgra | null;
  vor: VorFahrt;
  ergebnis: { richtig: number; von: number };
  weiter: () => void;
}) {
  const liste = stationenDer(daten, vor.linie);
  const neu = liste.filter((s) => istFertig(daten, stand, s.id) && !vor.fertig.includes(s.id));
  // 96-04: vlak stoji na stanici koja se uči (prva neusvojena) – prije vožnje (vor.akt) i sada; sve usvojeno = zadnja stanica
  const naRedu = (fertig: (id: string) => boolean) => {
    const i = liste.findIndex((s) => !fertig(s.id));
    return i < 0 ? liste.length - 1 : i;
  };
  const vonIdx = vor.akt ? Math.max(0, liste.findIndex((s) => s.id === vor.akt)) : liste.length - 1;
  const aktIdx = naRedu((id) => istFertig(daten, stand, id));
  const vorwaerts = aktIdx > vonIdx;
  const gefeiert = neu[neu.length - 1];
  const proz = Math.round((ergebnis.richtig / Math.max(1, ergebnis.von)) * 100);
  useEffect(() => {
    klang(neu.length || proz >= 70 ? "erfolg" : "ziel");
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
  // mala traka: do 5 stanica oko puta od polazne do aktualne stanice
  const von = Math.max(0, Math.min(vonIdx, aktIdx) - 1);
  const bis = Math.min(liste.length, Math.max(von + 5, aktIdx + 2));
  const ausschnitt = liste.slice(von, bis);
  const pos = (i: number) => (ausschnitt.length > 1 ? (i / (ausschnitt.length - 1)) * 100 : 50);
  const aktS = liste[aktIdx];
  const offenAkt = aktS && !aktS.id.startsWith(`${ZAHLEN_LINIE}-`) ? daten.stationen.find((x) => x.id === aktS.id) : undefined;
  const fehlen = offenAkt ? offenAkt.kods.filter((k) => !savladano(stand, k)).length : 0;
  // ime vidljivo za osvojene i stanicu na redu (kao na karti)
  const name = (s?: { id: string; nr: number }) => (s ? stanicaIme(karta, s, istFertig(daten, stand, s.id) || s.id === liste[aktIdx]?.id) : "");
  return (
    <div className="lernen-ende">
      {/* mala proslava svake vožnje (odluka Kresimira 2. 12. 2026): postotak točnih; konfeti uz ≥ 70 % ili novu osvojenu stanicu */}
      {(neu.length > 0 || proz >= 70) && (
        <div className="lernen-konfetti" aria-hidden>
          {Array.from({ length: 24 }, (_, i) => (
            <i key={i} style={{ left: `${(i * 37) % 100}%`, background: KONFETTI[i % KONFETTI.length], animationDelay: `${(i % 6) * 0.08}s` }} />
          ))}
        </div>
      )}
      <h2>{gefeiert ? t("lernen.erobert", { ort: name(gefeiert) }) : vorwaerts ? t("lernen.angekommen_in", { ort: name(liste[aktIdx]) }) : t("lernen.angekommen")}</h2>
      <div className={proz >= 70 ? "lernen-prozent gut" : "lernen-prozent"}>
        <b>{proz} %</b>
        <span className="leise klein">{t(proz === 100 ? "lernen.lob_100" : proz >= 70 ? "lernen.lob_gut" : "lernen.lob_weiter")}</span>
      </div>
      <div className="lernen-mini" style={{ ["--von" as string]: `${pos(vonIdx - von)}%`, ["--bis" as string]: `${pos(aktIdx - von)}%` }}>
        <span className="lernen-mini-linie" />
        {ausschnitt.map((s, i) => (
          <span key={s.id} className={istFertig(daten, stand, s.id) ? "lernen-mini-halt fertig" : "lernen-mini-halt"} style={{ left: `${pos(i)}%` }}>
            <span className="leise klein">{name(s)}</span>
          </span>
        ))}
        <span className="lernen-mini-zug" aria-hidden>
          🚆
        </span>
      </div>
      <p>{tn("lernen.ergebnis", ergebnis.richtig, { von: ergebnis.von })}</p>
      {(() => {
        const geaendert = Object.entries(stand.w).filter(([k, w]) => w.k !== (vor.stufen[k] ?? -1));
        const hoch = geaendert.filter(([k, w]) => w.k > (vor.stufen[k] ?? -1)).length;
        const gelernt = geaendert.filter(([k, w]) => w.k >= SAVLADANO && (vor.stufen[k] ?? 0) < SAVLADANO).length;
        const runter = geaendert.filter(([k, w]) => w.k < (vor.stufen[k] ?? -1)).length;
        return (
          <p className="leise">
            {tn("lernen.stufen_hoch", hoch)}
            {gelernt > 0 && <> · {tn("lernen.stufen_gelernt", gelernt)}</>}
            {runter > 0 && <> · {tn("lernen.stufen_runter", runter)}</>}
          </p>
        );
      })()}
      {fehlen > 0 && aktS && <p className="leise">{tn("lernen.noch_woerter", fehlen, { ort: name(aktS) })}</p>}
      <button className="knopf haupt gross" onClick={weiter}>
        {t("lernen.zur_strecke")}
      </button>
    </div>
  );
}
