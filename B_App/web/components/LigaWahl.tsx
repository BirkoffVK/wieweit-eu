"use client";
// Sprint 12 – izbor lige (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige).
// Odluka Kresimira 26. 11. 2026 (18:48): izbornik u zaglavlju otpada – na Heute red tipki samo s danas otvorenim ligama
// (glavne igre igrača), ✓ = danas odvoženo. Stari izbornik: B_App/_tmp/liga_wahl_alt/LigaWahl.tsx.
// Odabir šalje LIGA_EVENT – Spiel.tsx učita ligu i iznova složi igru (bez ponovnog učitavanja stranice).
import { useEffect, useState } from "react";
import { LIGA_EVENT, LIGEN, SPIEL_ID, igraKratko, ligaInfo, ligaName, meineSpiele } from "@/lib/liga";
import { fahrgastOeffnen } from "./Konto";
import { SpielZnak } from "./SpielZnak";
import { prozText } from "@/lib/spieldaten";
import { HEUTE_EVENT, heutigerTagFuer, speicherKeyFuer } from "./spiel/allgemein";
import { SERVER_AKTIV, meineFahrten } from "@/lib/server";
import { heuteDatum } from "@/lib/speicher";

import { t } from "@/lib/texte";
function heuteGespielt(id: string, start: string | undefined): boolean {
  try {
    return !!localStorage.getItem(speicherKeyFuer(id, heutigerTagFuer(start)));
  } catch {
    return false;
  }
}

// Sprint 37-05 (dopuna, odluke Kresimira 26. 11. 2026): lige koje su danas otvorene, bez trenutne – za gumbe u Tagesbilanzu;
// fertig = danas već odvežena (lokalno ili na serveru) → gumb ostaje kao „✓ …“ i vodi na Tagesbilanz te lige
// 90-08: samo MOJE igre (meineSpiele), redom – Tagesbilanz iz njih uzima „Sljedeću vožnju“
export function useOffeneLigenHeute(aktiv = true): { liga: (typeof LIGEN)[number]; fertig: boolean }[] {
  // 23. 12. 2026 (Kresimir: „jednom zauvijek sinkronizirati“): kad server odgovori, vrijedi samo server; lokalno samo bez veze
  const [server, setServer] = useState<{ ok: boolean; s: Set<string> } | null>(SERVER_AKTIV ? null : { ok: false, s: new Set() });
  useEffect(() => {
    if (!aktiv || !SERVER_AKTIV) return;
    meineFahrten()
      .then((f) => setServer({ ok: true, s: new Set(f.filter((x) => x.datum === heuteDatum() && !x.superseded_at).map((x) => x.spiel)) }))
      .catch(() => setServer({ ok: false, s: new Set() }));
  }, [aktiv]);
  if (!aktiv || !server) return [];
  return meineSpiele()
    .filter((s) => s.id !== SPIEL_ID)
    .map((s) => ({ liga: s, fertig: server.ok ? server.s.has(s.id) : heuteGespielt(s.id, s.start) }));
}

// 90-07 (Sprint 90, Kresimir 12. 12. 2026): na Heute tri kartice vožnji umjesto reda gumba – znak igre, kratki naziv, stanje dana
// („–“ ili „83 % ✓“), izabrana kartica istaknuta; dodir = LIGA_EVENT. Izvor meineSpiele(); trenutna igra izvan mojih → četvrta kartica.
// Stanje dana: server (meineFahrten – današnja vožnja, hin_result.proz) ili lokalno (ergebnisse igre za današnji dan; spremljena vožnja bez % → „✓“).
// Priprema za 87-09: neobvezno info.razina (zajednicko | ir | nac) – kartice tim redom i s nazivom razine.
const RAZINE = ["ko", "ir", "nac"] as const;
function lokalProz(id: string, start: string | undefined): number | null {
  try {
    const e = JSON.parse(localStorage.getItem(`wieweit:${id}:ergebnisse`) ?? "{}") as Record<string, { proz?: number }>;
    const p = e[`tag-${heutigerTagFuer(start)}`]?.proz;
    return typeof p === "number" ? p : null;
  } catch {
    return null;
  }
}
export function LigaLeiste({ titel = false }: { titel?: boolean }) {
  const meine = meineSpiele();
  const offen = meine.some((s) => s.id === SPIEL_ID) ? meine : [...meine, ...LIGEN.filter((s) => s.id === SPIEL_ID)];
  // naziv razine samo kad se razine kartica razlikuju (danas su sve igre „nac“ – bez natpisa)
  const mitRazina = new Set(offen.map((s) => s.razina ?? "nac")).size > 1;
  const karten = mitRazina ? [...offen].sort((a, b) => RAZINE.indexOf(a.razina ?? "nac") - RAZINE.indexOf(b.razina ?? "nac")) : offen;
  // 23. 12. 2026 (Kresimir: „jednom zauvijek sinkronizirati“): kad server odgovori, vrijedi samo server (baza je izvor istine);
  // lokalna kopija samo dok server nije dostupan. Nakon vožnje (HEUTE_EVENT / vidljivost) stanje se iznova čita.
  const [server, setServer] = useState<Map<string, number | null> | null>(null);
  const [neu, setNeu] = useState(0);
  useEffect(() => {
    const f = () => document.visibilityState === "visible" && setNeu((n) => n + 1);
    window.addEventListener(HEUTE_EVENT, f);
    document.addEventListener("visibilitychange", f);
    return () => {
      window.removeEventListener(HEUTE_EVENT, f);
      document.removeEventListener("visibilitychange", f);
    };
  }, []);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    meineFahrten()
      .then((f) => setServer(new Map(f.filter((x) => x.datum === heuteDatum() && !x.superseded_at).map((x) => [x.spiel, x.hin_result?.proz ?? null]))))
      .catch(() => setServer(null));
  }, [offen.length, neu]);
  const stand = (id: string, start: string | undefined): { fertig: boolean; proz: number | null } => {
    if (server) return { fertig: server.has(id), proz: server.get(id) ?? null };
    const proz = lokalProz(id, start);
    return { fertig: proz != null || heuteGespielt(id, start), proz };
  };
  const razinaText = { ko: t("razina.zajednicko"), ir: t("razina.ir"), nac: t("razina.nac") };
  const gefahren = meine.filter((s) => stand(s.id, s.start).fertig).length;
  return (
    <div className="liga-leiste">
      {titel && <h2 className="sr">{ligaName(ligaInfo(SPIEL_ID))}</h2>}
      <p className="fk-stand">{t("liga.heute_stand", { n: gefahren, m: meine.length })}</p>
      <div className="fahrt-karten" data-vodic="karten" role="group" aria-label={t("liga.wahl_aria")}>
        {karten.map((s) => {
          const an = s.id === SPIEL_ID;
          const st = stand(s.id, s.start);
          const name = igraKratko(s);
          return (
            <button
              key={s.id}
              type="button"
              className={an ? "fahrt-karte an" : "fahrt-karte"}
              aria-pressed={an}
              title={ligaName(s)}
              onClick={() => !an && window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }))}
            >
              {mitRazina && s.razina && <span className="fk-razina">{razinaText[s.razina]}</span>}
              <span className="fk-znak" aria-hidden="true">
                <SpielZnak s={s} groesse={28} />
              </span>
              <span className="fk-name">{name}</span>
              <span className={st.fertig ? "fk-dan da" : "fk-dan"} aria-label={st.fertig ? t("liga.heute_gefahren") : undefined}>
                {st.fertig ? (st.proz != null ? `${prozText(st.proz)} ✓` : "✓") : "–"}
              </span>
            </button>
          );
        })}
      </div>
      <button data-vodic="igre-dodaj" type="button" className="link-knopf klein liga-waehlen" onClick={() => fahrgastOeffnen("sprache")}>
        {t("liga.spiele_waehlen")}
      </button>
    </div>
  );
}
