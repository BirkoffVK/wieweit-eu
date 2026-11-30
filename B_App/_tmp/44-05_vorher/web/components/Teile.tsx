"use client";
// Dijelovi stranice koje dijele igra i ostali prikazi (Karte, Statistik, Mehr …).
import ThemeSchalter from "./ThemeSchalter";
import KlangSchalter from "./KlangSchalter";
import { ANSICHT_EVENT, HilfeKnopf, KontoKnopf } from "./Konto";
import { D } from "@/lib/spieldaten";

import { t } from "@/lib/texte";
// marka igre: stari Dabrory logo (točke i linije = mreža pruga) postaje znak „Wie weit?“ (odluka 18. 11. 2026)
// Logo i naziv vode na „Heute“ (18. 11. 2026, odluka Kresimira) – bez ponovnog učitavanja, igra dana ostaje
export function Marke() {
  return (
    <button
      type="button"
      className="marke"
      aria-label={t("kopf.zur_startseite")}
      onClick={() => {
        window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }));
        window.scrollTo(0, 0);
      }}
    >
      <img className="marke-logo" src="/wieweit-logo.svg" alt="" width={20} height={25} />
      <span className="marke-name">
        {/* 44-01 (odluka Kresimira 28. 11. 2026): naziv „WieWeit? – Quiz“ svugdje isti; „– Quiz“ samo gdje u zaglavlju ima mjesta (kopf.css) */}
        WieWeit<span className="gelb">?</span><span className="marke-quiz"> – Quiz</span>{/* texte:ignore – ime igre (marka) */}
      </span>
    </button>
  );
}

// zaglavlje: marka, navigacija (na računalu ovdje, na mobitelu traka dolje), dodatak desno, tema (izbor lige je na Heute – 26. 11.)
export function Kopf({ nav, rechts }: { nav?: React.ReactNode; rechts?: React.ReactNode }) {
  return (
    <header className="kopf">
      <Marke />
      {nav}
      <div className="kopf-info">
        {rechts}
        <HilfeKnopf />
        <KontoKnopf />
        <KlangSchalter />
        <ThemeSchalter />
      </div>
    </header>
  );
}

export function TestTag({
  tagNr,
  wechsleTag,
  zuruecksetzen,
}: {
  tagNr: number;
  wechsleTag: (n: number) => void;
  zuruecksetzen?: () => void;
}) {
  return (
    <div className="test-tag">
      <span>{t("test.testmodus_tag")}</span>
      <select value={tagNr} onChange={(e) => wechsleTag(parseInt(e.target.value, 10))}>
        {D.tage.map((t) => (
          <option key={t.tag} value={t.tag}>
            {t.tag}
          </option>
        ))}
      </select>
      {zuruecksetzen && (
        <button className="test-reset" onClick={zuruecksetzen}>
          {t("test.tag_zuruecksetzen")}
        </button>
      )}
    </div>
  );
}

export function Fuss() {
  return (
    <footer className="fuss">
      <img src="/dabrory-d.svg" alt="" width={26} height={21} /> {/* novi Dabrory „D“ (studio) */}
      <span>{t("fuss.ein_spiel_von")}</span>
      <span className="quellen">{t("fuss.quellen")}</span>
      {/* 26. 11. 2026 (odluka Kresimira): Impressum i Datenschutz u podnožju (zasad stranice s privremenim tekstom) */}
      <span className="fuss-recht">
        <a href="/impressum/">{t("fuss.impressum")}</a> · <a href="/datenschutz/">{t("fuss.datenschutz")}</a>
      </span>
    </footer>
  );
}
