// Odluka Kresimira 26. 11. 2026: Impressum i Datenschutz kao vlastite stranice (poveznice u podnožju igre i stranica Workera).
// Zasad privremeni tekst; pravi tekst dolazi prije objave (Sprint 35). Sav tekst je u web/texte/de-DE.json (recht.*).
import { Fuss } from "./Teile";

import { t, type TextKey } from "@/lib/texte";
export function RechtSeite({ titel }: { titel: TextKey }) {
  return (
    <main className="seite ohne-karte recht-seite">
      <header className="kopf">
        <a className="marke" href="/" aria-label={t("kopf.zur_startseite")}>
          <img className="marke-logo" src="/wieweit-logo.svg" alt="" width={20} height={25} />
          <span className="marke-name">
            WieWeit<span className="gelb">?</span><span className="marke-quiz"> – Quiz</span>{/* texte:ignore – ime igre (marka) */}
          </span>
        </a>
      </header>
      <section className="karte-text">
        <h1 className="ansicht-titel">{t(titel)}</h1>
        <p className="leise">{t("recht.platzhalter")}</p>
        <p>{t("recht.blabla_1")}</p>
        <p>{t("recht.blabla_2")}</p>
        <p>
          <a className="knopf" href="/">
            {t("recht.zum_spiel")}
          </a>
        </p>
      </section>
      <Fuss />
    </main>
  );
}
