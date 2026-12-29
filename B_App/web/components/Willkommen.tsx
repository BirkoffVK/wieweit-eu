"use client";
// Kresimir 13. 12. 2026: pri prvom pokretanju mali upitnik – zemlja i jezik, spremi i tako postavi igru; jezik ekrana = postavke uređaja
// (sučelje se već bira po uređaju); dva koraka kad zemlja ima više jezika; mora raditi na mobitelu i računalu.
// 1 zemlja (nacionalne igre, predložena zemlja uređaja / adrese na vrhu) → 2 jezik (samo ako ih zemlja ima više: Švicarska, Kanada …).
// Kraj: vlastita zemlja (wieweit:eigene_igra), jezik sučelja (kolačić + preglednik, profil se usklađuje pri učitavanju – uiNeu), adresa igre;
// tri vožnje (zajednička, Interrail, zemlja) slaže standardSpiele. Zatim vodič (Vodic.tsx čeka ovaj ekran).
// Sprint 106-05 (P3, Kresimir 27. 12. 2026: „prvo i igrač bira uvijek i prvo nacionalnu ligu“): na „/“ (i na adresi KO / IR igre bez izabrane
// zemlje) ovaj ekran dolazi PRIJE ijedne igre (prop ulaz, Spiel.tsx). Treći korak: Interrail regija, samo kad ih zemlja ima više (Njemačka:
// DACH i Simplon). Kontinent i jedina IR regija dodjeljuju se same. Nazivi zemalja i jezika na njihovu jeziku (106-03), zastava zemlje (106-04).
// Vidi ga samo novi igrač (bez starog uvoda i bez vodiča); dialog (aria-modal) blokira tiho osvježavanje verzije.
import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { SPIEL_ID, alleSpiele, igraKratko, igraZaZemlju, irIgre, meineSpieleSetzen, zastavaZemlje, zemljaIgre, zemljaIzabrana } from "@/lib/liga";
import { landNameIzvorno } from "@/lib/regionen";
import { sprachKurzName, t, uiNeuMerken, uiSprache, uiSpracheSetzen } from "@/lib/texte";
import { otvoren, oznaciVidjen } from "@/lib/carobnjaci";
import type { SpielInfo } from "@/lib/typen";
import { SERVER_AKTIV, rechtMerken, rechtVormerken } from "@/lib/server";
import { BedingungenSatz } from "./Bedingungen";
import { SpielZnak } from "./SpielZnak";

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

/** ulaz: nijedna igra još nije učitana; ziel = KO / IR igra iz poveznice (otvara se ako joj izabrana zemlja pripada); predlozena = prva na popisu */
export function Willkommen({ ulaz, ziel: zielSpiel, predlozena }: { ulaz?: boolean; ziel?: SpielInfo; predlozena?: SpielInfo } = {}) {
  const [offen, setOffen] = useState(false);
  const [zemlja, setZemlja] = useState<string | null>(null);
  const [jezik, setJezik] = useState<Izbor | null>(null); // izabrana zemlja i jezik – čeka se Interrail regija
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
  }, [offen, zemlja, jezik]);

  // zemlje = nacionalne igre; uz svaku jezici sučelja njezinih igara (igra + jezik)
  const zemlje = useMemo(() => {
    const m = new Map<string, Izbor[]>();
    for (const s of alleSpiele().filter((s) => (s.razina ?? "nac") === "nac" && zemljaIgre(s))) {
      const l = m.get(zemljaIgre(s)!) ?? [];
      for (const ui of s.sprachen?.length ? s.sprachen : [s.sprache ?? "de-DE"]) if (!l.some((x) => x.ui === ui)) l.push({ spiel: s, ui });
      m.set(zemljaIgre(s)!, l);
    }
    const jetzt = zemljaIgre(ulaz ? predlozena : alleSpiele().find((s) => s.id === SPIEL_ID));
    return [...m.entries()]
      .map(([karta, izbori]) => ({ karta, izbori, naziv: [...new Set(izbori.map((x) => landNameIzvorno(karta, x.ui)))].join(" - ") }))
      .sort((a, b) => (a.karta === jetzt ? -1 : b.karta === jetzt ? 1 : a.naziv.localeCompare(b.naziv)));
  }, [offen, igre]); // eslint-disable-line react-hooks/exhaustive-deps

  // 105-06: uvjeti su prikazani na ovom ekranu – zapiši verziju, jezik i vrijeme (109-05: na ulazu tek pri izboru zemlje, kreni())
  const vidi = offen && zemlje.length > 0;
  useEffect(() => {
    if (vidi && !ulaz && SERVER_AKTIV) rechtMerken("gezeigt").catch(() => {});
  }, [vidi, ulaz]);

  if (!offen || !zemlje.length) return null;
  const odabrana = zemlje.find((z) => z.karta === zemlja);

  // 106-05: zemlja u više Interrail regija → još taj izbor, inače odmah igra
  function dalje(x: Izbor) {
    const ir = irIgre(x.spiel, x.ui);
    if (ir.length > 1) setJezik(x);
    else kreni(x);
  }
  function kreni(x: Izbor, ir?: SpielInfo) {
    setLaeuft(true);
    try {
      localStorage.setItem(WILLKOMMEN, "1");
      oznaciVidjen("willkommen");
    } catch {}
    if (ulaz && SERVER_AKTIV) rechtVormerken();
    zemljaIzabrana(x.spiel, ir); // vlastita zemlja i IR regija (standardSpiele)
    const cilj = zielSpiel && igraZaZemlju(zielSpiel, x.spiel) ? zielSpiel : x.spiel;
    const ziel = `${cilj.pfad || "/"}${ulaz ? window.location.search + window.location.hash : ""}`; // ?einladung=, ?duell= ostaju
    if (x.ui !== uiSprache()) {
      uiNeuMerken(true); // profil preuzima jezik pri sljedećem učitavanju (useProfilSprachen)
      uiSpracheSetzen(x.ui, ziel);
      return;
    }
    if (ulaz || x.spiel.id !== SPIEL_ID) {
      // 109-05: ista adresa s # se s assign ne učitava iznova
      if (new URL(ziel, window.location.href).href === window.location.href) window.location.reload();
      else window.location.assign(ziel);
      return;
    }
    meineSpieleSetzen(null); // zastavice i kartice s novom IR igrom (profil je kod novog igrača prazan)
    setOffen(false);
    window.dispatchEvent(new Event("wieweit:carobnjak")); // vodič kreće (88-07: lib/carobnjaci)
  }
  const zemljaKlik = (z: (typeof zemlje)[number]) => (z.izbori.length === 1 ? dalje(z.izbori[0]) : setZemlja(z.karta));

  return createPortal(
    <div className="willkommen-sloj">
      <section className="willkommen kasten" role="dialog" aria-modal="true" aria-labelledby="wk-titel" aria-busy={laeuft}>
        <h2 id="wk-titel">{t("willkommen.titel")}</h2>
        {jezik ? (
          <>
            <p className="leise">{t("willkommen.ir")}</p>
            <div className="willkommen-liste">
              {irIgre(jezik.spiel, jezik.ui).map((s, i) => (
                <button key={s.id} ref={i === 0 ? prvi : undefined} type="button" className="willkommen-izbor" disabled={laeuft} onClick={() => kreni(jezik, s)}>
                  <span className="wk-znak" aria-hidden="true">
                    <SpielZnak s={s} groesse={28} />
                  </span>
                  <span className="wk-ir">
                    <b>{igraKratko(s)}</b>
                    {/* zemlje regije: same zastave, naziv za čitač ekrana */}
                    <span role="img" aria-label={(s.laender ?? []).map((l) => landNameIzvorno(l)).join(", ")}>
                      {(s.laender ?? []).map(zastavaZemlje).join(" ")}
                    </span>
                  </span>
                </button>
              ))}
            </div>
            <button type="button" className="link-knopf" disabled={laeuft} onClick={() => setJezik(null)}>
              {t("willkommen.natrag")}
            </button>
          </>
        ) : !odabrana ? (
          <>
            <p className="leise">{t("willkommen.zemlja")}</p>
            <div className="willkommen-liste">
              {zemlje.map((z, i) => (
                <button key={z.karta} ref={i === 0 ? prvi : undefined} type="button" className="willkommen-izbor" disabled={laeuft} onClick={() => zemljaKlik(z)}>
                  <span className="wk-znak" aria-hidden="true">
                    {zastavaZemlje(z.karta)}
                  </span>
                  <span lang={z.izbori[0].ui}>{z.naziv}</span>
                </button>
              ))}
            </div>
          </>
        ) : (
          <>
            <p className="leise">{t("willkommen.jezik", { zemlja: odabrana.naziv })}</p>
            <div className="willkommen-liste">
              {odabrana.izbori.map((x, i) => (
                <button key={x.ui} ref={i === 0 ? prvi : undefined} type="button" className="willkommen-izbor" disabled={laeuft} onClick={() => dalje(x)}>
                  <span className="wk-znak" aria-hidden="true">
                    {zastavaZemlje(odabrana.karta)}
                  </span>
                  <span lang={x.ui}>{sprachKurzName(x.ui)}</span>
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
