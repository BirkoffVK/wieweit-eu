"use client";
// Kresimir 13. 12. 2026: pri prvom pokretanju mali upitnik – zemlja i jezik, spremi i tako postavi igru; jezik ekrana = postavke uređaja
// (sučelje se već bira po uređaju); dva koraka kad zemlja ima više jezika; mora raditi na mobitelu i računalu.
// 1 zemlja (nacionalne igre, predložena zemlja uređaja / adrese na vrhu) → 2 jezik (samo ako ih zemlja ima više: Švicarska, Kanada …).
// Kraj: vlastita zemlja (wieweit:eigene_igra), jezik sučelja (kolačić + preglednik, profil se usklađuje pri učitavanju – uiNeu), adresa igre;
// tri vožnje (zajednička, Interrail, zemlja) slaže standardSpiele. Zatim vodič (Vodic.tsx čeka ovaj ekran).
// Vidi ga samo novi igrač (bez starog uvoda i bez vodiča); dialog (aria-modal) blokira tiho osvježavanje verzije.
import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { SPIEL_ID, alleSpiele, flagge, zemljaIgre } from "@/lib/liga";
import { landName } from "@/lib/regionen";
import { sprachName, t, uiNeuMerken, uiSprache, uiSpracheSetzen } from "@/lib/texte";
import { otvoren, oznaciVidjen } from "@/lib/carobnjaci";
import type { SpielInfo } from "@/lib/typen";
import { SERVER_AKTIV, rechtMerken } from "@/lib/server";
import { BedingungenSatz } from "./Bedingungen";

export const WILLKOMMEN = "wieweit:willkommen";
const INTRO = "wieweit:intro:gesehen";

/** novi igrač: nije vidio stari uvod ni vodič, nije prošao ovaj ekran */
export function willkommenOffen(): boolean {
  try {
    return otvoren("willkommen") && !localStorage.getItem(INTRO); // 88-07: viđeni čarobnjaci (preglednik + profil), admin uklj / isklj
  } catch {
    return false;
  }
}

type Izbor = { spiel: SpielInfo; ui: string };

export function Willkommen() {
  const [offen, setOffen] = useState(false);
  const [zemlja, setZemlja] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const prvi = useRef<HTMLButtonElement>(null);
  useEffect(() => setOffen(willkommenOffen()), []);
  // popis igara (igre.json) stiže nakon prvog prikaza – pričekaj ga
  const [igre, setIgre] = useState(0);
  useEffect(() => {
    if (!offen) return;
    const f = () => alleSpiele().length && (setIgre(alleSpiele().length), true);
    if (f()) return;
    const id = window.setInterval(() => f() && window.clearInterval(id), 300);
    return () => window.clearInterval(id);
  }, [offen]);
  useEffect(() => {
    if (offen) prvi.current?.focus();
  }, [offen, zemlja]);

  // zemlje = nacionalne igre; uz svaku jezici sučelja njezinih igara (igra + jezik)
  const zemlje = useMemo(() => {
    const m = new Map<string, Izbor[]>();
    for (const s of alleSpiele().filter((s) => (s.razina ?? "nac") === "nac" && zemljaIgre(s))) {
      const l = m.get(zemljaIgre(s)!) ?? [];
      for (const ui of s.sprachen?.length ? s.sprachen : [s.sprache ?? "de-DE"]) if (!l.some((x) => x.ui === ui)) l.push({ spiel: s, ui });
      m.set(zemljaIgre(s)!, l);
    }
    const jetzt = zemljaIgre(alleSpiele().find((s) => s.id === SPIEL_ID));
    return [...m.entries()]
      .map(([karta, izbori]) => ({ karta, izbori, naziv: landName(karta) }))
      .sort((a, b) => (a.karta === jetzt ? -1 : b.karta === jetzt ? 1 : a.naziv.localeCompare(b.naziv)));
  }, [offen, igre]); // eslint-disable-line react-hooks/exhaustive-deps

  // 105-06: uvjeti su prikazani na ovom ekranu – zapiši verziju, jezik i vrijeme
  const vidi = offen && zemlje.length > 0;
  useEffect(() => {
    if (vidi && SERVER_AKTIV) rechtMerken("gezeigt").catch(() => {});
  }, [vidi]);

  if (!offen || !zemlje.length) return null;
  const odabrana = zemlje.find((z) => z.karta === zemlja);

  function kreni(x: Izbor) {
    setLaeuft(true);
    try {
      localStorage.setItem(WILLKOMMEN, "1");
      oznaciVidjen("willkommen");
      localStorage.setItem("wieweit:eigene_igra", x.spiel.id); // vlastita zemlja (standardSpiele)
    } catch {}
    const ziel = x.spiel.pfad || "/";
    if (x.ui !== uiSprache()) {
      uiNeuMerken(true); // profil preuzima jezik pri sljedećem učitavanju (useProfilSprachen)
      uiSpracheSetzen(x.ui, ziel);
      return;
    }
    if (x.spiel.id !== SPIEL_ID) {
      window.location.assign(ziel);
      return;
    }
    setOffen(false);
    window.dispatchEvent(new Event("wieweit:carobnjak")); // vodič kreće (88-07: lib/carobnjaci)
  }
  const zemljaKlik = (z: (typeof zemlje)[number]) => (z.izbori.length === 1 ? kreni(z.izbori[0]) : setZemlja(z.karta));
  const znak = (s: SpielInfo, ui?: string) => flagge(ui ?? s.sprache);

  return createPortal(
    <div className="willkommen-sloj">
      <section className="willkommen kasten" role="dialog" aria-modal="true" aria-labelledby="wk-titel" aria-busy={laeuft}>
        <h2 id="wk-titel">{t("willkommen.titel")}</h2>
        {!odabrana ? (
          <>
            <p className="leise">{t("willkommen.zemlja")}</p>
            <div className="willkommen-liste">
              {zemlje.map((z, i) => (
                <button key={z.karta} ref={i === 0 ? prvi : undefined} type="button" className="willkommen-izbor" disabled={laeuft} onClick={() => zemljaKlik(z)}>
                  <span className="wk-znak" aria-hidden="true">
                    {znak(z.izbori[0].spiel)}
                  </span>
                  <span>{z.naziv}</span>
                </button>
              ))}
            </div>
          </>
        ) : (
          <>
            <p className="leise">{t("willkommen.jezik", { zemlja: odabrana.naziv })}</p>
            <div className="willkommen-liste">
              {odabrana.izbori.map((x, i) => (
                <button key={x.ui} ref={i === 0 ? prvi : undefined} type="button" className="willkommen-izbor" disabled={laeuft} onClick={() => kreni(x)}>
                  <span className="wk-znak" aria-hidden="true">
                    {znak(x.spiel, x.ui)}
                  </span>
                  <span>{sprachName(x.ui)}</span>
                </button>
              ))}
            </div>
            <button type="button" className="link-knopf" disabled={laeuft} onClick={() => setZemlja(null)}>
              {t("willkommen.natrag")}
            </button>
          </>
        )}
        <BedingungenSatz />
      </section>
    </div>,
    document.body
  );
}
