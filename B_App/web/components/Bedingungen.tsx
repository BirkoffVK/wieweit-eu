"use client";
// Sprint 105-06 (Kresimir 25. 12. 2026): što igrač vidi o uvjetima – rečenica na prvom ekranu, potvrda 16+ i obavijest o novoj verziji uvjeta.
// Baza pamti koju je verziju igrač vidio, na kojem jeziku i kada (recht_bestaetigung); vrijedi i za goste. Provjera je najviše jednom dnevno.
import { useEffect, useState } from "react";
import { SERVER_AKTIV, rechtHinweis, rechtMerken, type RechtHinweisDaten } from "@/lib/server";
import { aktuelleSprache, fmtDatum, t, tx } from "@/lib/texte";
import { willkommenOffen } from "./Willkommen";

const adresse = (seite: "terms" | "privacy", verzija?: number) => `/${seite}/?sprache=${encodeURIComponent(aktuelleSprache())}${verzija ? `&verzija=${verzija}` : ""}`;

/** „Wenn du spielst, gelten: Nutzungsbedingungen · Datenschutz“ */
export function BedingungenSatz() {
  const link = (s: "terms" | "privacy", text: string) => (
    <a key={s} href={adresse(s)} target="_blank" rel="noopener">
      {text}
    </a>
  );
  return <p className="leise klein">{tx("recht.mitspielen", { nutzung: link("terms", t("fuss.nutzung")), datenschutz: link("privacy", t("fuss.datenschutz")) })}</p>;
}

/** Potvrda 16+: otvaranje računa (Konto.tsx) i pristupanje obitelji (Familie.tsx). Gumb uz nju je isključen dok nije označena. */
export function Ab16({ an, setzen, gast = false }: { an: boolean; setzen: (an: boolean) => void; gast?: boolean }) {
  return (
    <div className="ab16">
      <label>
        <input type="checkbox" checked={an} onChange={(e) => setzen(e.target.checked)} />
        <span>{t("recht.ab16")}</span>
      </label>
      {gast && <p className="leise klein">{t("recht.ab16_gast")}</p>}
    </div>
  );
}

/** Obavijest pri otvaranju igre: novi uvjeti (najmanje 30 dana prije) ili uvjeti koje igrač još nije vidio. Novi igrač ih vidi na prvom ekranu. */
export function BedingungenHinweis() {
  const [h, setH] = useState<RechtHinweisDaten | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    if (!SERVER_AKTIV || willkommenOffen()) return;
    let weg = false;
    void rechtHinweis().then((x) => !weg && setH(x));
    return () => {
      weg = true;
    };
  }, []);
  if (!h) return null;
  async function antwort(art: "gezeigt" | "zustimmung" | "ablehnung") {
    setLaeuft(true);
    setFehler(null);
    try {
      await rechtMerken(art, h!.verzija);
      setH(null);
    } catch (e) {
      // pristanak mora stići u bazu; samo „viđeno“ smije pričekati sljedeći put
      if (art === "gezeigt") setH(null);
      else setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }
  const datum = fmtDatum(`${h.vrijedi_od}T12:00:00`, { day: "numeric", month: "long", year: "numeric" });
  return (
    <div className="konto-hinweis-hg" role="dialog" aria-modal="true" aria-labelledby="bedingungen-titel">
      <div className="konto-hinweis">
        {h.aenderung ? (
          <>
            <h2 id="bedingungen-titel">{t("recht.neu_ab", { datum })}</h2>
            <p>
              <a href={adresse("terms", h.verzija)} target="_blank" rel="noopener">
                {t("recht.neu_lesen")}
              </a>
            </p>
            {h.pristanak && <p>{t("recht.neu_zustimmen_text")}</p>}
          </>
        ) : (
          <div id="bedingungen-titel">
            <BedingungenSatz />
          </div>
        )}
        {fehler && <p className="meldung">{fehler}</p>}
        {h.pristanak ? (
          <>
            <button className="knopf haupt" disabled={laeuft} onClick={() => void antwort("zustimmung")}>
              {t("recht.zustimmen")}
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => void antwort("ablehnung")}>
              {t("recht.ablehnen")}
            </button>
          </>
        ) : (
          <button className="knopf haupt" disabled={laeuft} onClick={() => void antwort("gezeigt")} autoFocus>
            {t("allgemein.ok")}
          </button>
        )}
      </div>
    </div>
  );
}
