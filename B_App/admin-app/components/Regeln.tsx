"use client";
// Sprint 45-01c (maketa „Regeln“, odobrena 29. 11. 2026): Betrieb › Regeln – sve postavke igre u skupinama.
// Uz svaku postavku jedna rečenica i „Standard: …“; promijenjena vrijednost je istaknuta, „zurücksetzen“ vraća standard.
// Ništa se ne sprema dok admin ne potvrdi u traci na dnu („Wirkt sofort für alle“ + popis staro → novo · Verwerfen / Speichern);
// postavke karata idu odjednom (admin_einstellungen_setzen – sve ili ništa), nakon spremanja „… · Rückgängig“.
// 45-01c2: u istoj stranici i brojke Bahnpunkte / Stufen / Tausch (fortschritt_konfig, admin_bp_setzen – ista traka) te Erfolgi
// (RegelnErfolge.tsx). Promjene Erfolga i Bahnpunkte vrijede za buduće događaje (odluka Kresimira 29. 11. 2026).
// 64-01a: na vrhu pravila igre iz baze (RegelnSpiel.tsx – vozila, vrijeme, cilj, radar; prije content/regeln.yaml), s vlastitim spremanjem.
import { useCallback, useEffect, useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { zeit } from "@/lib/antworten";
import { Gruppe } from "./Gruppe";
import { ErfolgeKarten, type ErfolgeDaten } from "./RegelnErfolge";
import { RegelnSpiel } from "./RegelnSpiel";
import { RegelnKazalo } from "./RegelnKazalo";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa, tn } from "@web/lib/texte";
import { SpitznameSperre } from "./SpitznameSperre";
import { RegelnCarobnjaci } from "./RegelnCarobnjaci";

type Einst = {
  schluessel: string;
  wert: string;
  typ: "zahl" | "zeit" | "text" | "emails";
  bereich: string;
  hinweis: string | null;
  geaendert: string | null;
  standard: string | null;
};
// jedan redak stranice: postavka karata ili brojka Bahnpunkte (ključ u nacrtu: „bp:<ključ>“)
type Zeile = { key: string; name: string; text: string; wert: string; typ: Einst["typ"] | "dezimal"; standard: string | null; geaendert: string | null };

// redoslijed skupina kao u maketi (nazivi: admin.es_bereich_<ključ>)
// 78-01: „betrieb“ – e-poruka o odgovorima (prag, vrijeme)
const BEREICHE = ["frei", "fenster", "abo", "paket", "gruppe", "duell", "probe", "test", "laender", "betrieb"]; // 91-01: „duell“ (Skretnica, teme, red čekanja)
// brojke Bahnpunkte redom kao u starom adminu (opisi: admin.eb_h_<ključ>)
const BP = ["fahrt_km_teiler", "ziel", "serie_7", "rakete", "antwort_anerkannt", "duell_sieg", "duell_remis", "duell_niederlage",
  "liga_tagessieg", "gruppe_gespielt", "gruppe_sieg", "gruppe_min_fertig", "gruppe_max_tag", "min_fahrten_tag",
  "stufe_basis", "stufe_exponent", "tausch_fahrschein", "tausch_gruppe"];

// tekst iz datoteke jezika po ključu iz baze (opis postavke, naziv skupine, greška); bez teksta – zamjena
const tOder = (key: string, ersatz: string) => (textDa(key) ? t(key) : ersatz);
const fehlerText = (e: unknown) => {
  const m = e instanceof Error ? e.message : String(e);
  return tOder(`admin.es_fehler_${m}`, tOder(`admin.ef_fehler_${m}`, m));
};

export default function Regeln() {
  const [liste, setListe] = useState<Einst[] | null>(null);
  const [erfolge, setErfolge] = useState<ErfolgeDaten | null>(null);
  const [entwurf, setEntwurf] = useState<Record<string, string>>({}); // samo vrijednosti koje se razlikuju od spremljenih
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean; zurueck?: () => void } | null>(null);
  const [laeuft, setLaeuft] = useState(false);

  useEffect(() => {
    rpc<Einst[]>("admin_einstellungen")
      .then(setListe)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
    rpc<ErfolgeDaten>("admin_erfolge")
      .then(setErfolge)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);

  const zeilenEinst = useCallback(
    (b: string): Zeile[] =>
      (liste ?? [])
        .filter((x) => x.bereich === b)
        .map((x) => ({ key: x.schluessel, name: x.schluessel, text: tOder(`admin.es_h_${x.schluessel}`, x.hinweis || x.schluessel), wert: x.wert, typ: x.typ, standard: x.standard, geaendert: x.geaendert })),
    [liste],
  );
  const zeilenBp = useMemo<Zeile[]>(
    () =>
      BP.filter((s) => erfolge && s in erfolge.konfig).map((s) => ({
        key: `bp:${s}`,
        name: s,
        text: tOder(`admin.eb_h_${s}`, s),
        wert: String(erfolge!.konfig[s]),
        typ: s === "stufe_exponent" ? "dezimal" : "zahl",
        standard: null,
        geaendert: null,
      })),
    [erfolge],
  );
  const alle = useMemo(() => [...BEREICHE.flatMap(zeilenEinst), ...zeilenBp], [zeilenEinst, zeilenBp]);

  const setzen = (z: Zeile, wert: string) =>
    setEntwurf((alt) => {
      const neu = { ...alt };
      if (wert === z.wert) delete neu[z.key];
      else neu[z.key] = wert;
      return neu;
    });

  // što se mijenja: staro → novo (za traku prije spremanja)
  const aenderungen = useMemo(() => alle.filter((z) => z.key in entwurf).map((z) => ({ z, alt: z.wert, neu: entwurf[z.key] })), [alle, entwurf]);
  const zeigen = (w: string) => (w === "" ? t("admin.app_leer") : w);

  // postavke karata: jedna transakcija; brojke Bahnpunkte: jedna po jedna (admin_bp_setzen)
  async function schreiben(werte: Record<string, string>, vorher?: Record<string, string>) {
    setLaeuft(true);
    try {
      const einst = Object.fromEntries(Object.entries(werte).filter(([k]) => !k.startsWith("bp:")));
      if (Object.keys(einst).length) {
        setListe(await rpc<Einst[]>("admin_einstellungen_setzen", { p: einst }));
        setEntwurf((alt) => Object.fromEntries(Object.entries(alt).filter(([x]) => !(x in einst))));
      }
      for (const [k, v] of Object.entries(werte)) {
        if (!k.startsWith("bp:")) continue;
        setErfolge(await rpc<ErfolgeDaten>("admin_bp_setzen", { p_schluessel: k.slice(3), p_wert: Number(v.replace(",", ".")) }));
        setEntwurf((alt) => Object.fromEntries(Object.entries(alt).filter(([x]) => x !== k)));
      }
      setEntwurf({});
      setMeldung(vorher ? { text: tn("admin.app_regeln_gespeichert", Object.keys(werte).length), zurueck: () => schreiben(vorher) } : { text: t("admin.app_regeln_zurueck") });
    } catch (e) {
      // što je do greške spremljeno, ostaje spremljeno (brojke Bahnpunkte idu jedna po jedna) – nacrt zadržava ostatak
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const speichern = () => schreiben(entwurf, Object.fromEntries(aenderungen.map((a) => [a.z.key, a.alt])));

  const zeileZeigen = (z: Zeile) => {
    const wert = entwurf[z.key] ?? z.wert;
    const breit = z.typ === "text" || z.typ === "emails";
    const zahl = z.typ === "zahl" || z.typ === "dezimal";
    return (
      <div key={z.key} className={`a-regel${z.key in entwurf ? " geaendert" : ""}${breit ? " breit" : ""}`}>
        <label htmlFor={`a-regel-${z.key}`}>
          <span>{z.text}</span>
          <span className="a-leise a-klein">
            {z.standard !== null ? t("admin.app_standard", { wert: zeigen(z.standard) }) : null}
            {z.standard !== null && z.geaendert ? " · " : null}
            {z.geaendert ? t("admin.app_geaendert_am", { zeit: zeit(z.geaendert) }) : null}
          </span>
        </label>
        <div className="a-regel-wert">
          <input
            id={`a-regel-${z.key}`}
            type={zahl ? "number" : z.typ === "zeit" ? "time" : "text"}
            inputMode={z.typ === "zahl" ? "numeric" : z.typ === "dezimal" ? "decimal" : undefined}
            min={zahl ? 0 : undefined}
            step={z.typ === "zahl" ? 1 : z.typ === "dezimal" ? 0.05 : undefined}
            value={wert}
            onChange={(e) => setzen(z, e.target.value)}
          />
          {z.standard !== null && wert !== z.standard && (
            <button type="button" className="a-link-knopf a-klein" onClick={() => setzen(z, z.standard!)}>
              {t("admin.app_zuruecksetzen")}
            </button>
          )}
        </div>
      </div>
    );
  };

  return (
    <Gruppe bereich="betrieb">
      {/* 107-13: kazalo sa strane, sadržaj desno od njega */}
      <div className="a-mit-kazalo">
      <RegelnKazalo />
      <div className="a-seite">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_regeln")}</h2>
        <Tipp text={t("admin.app_tipp_regeln")} label={t("tipp.was_ist", { name: t("admin.app_regeln") })} />
      </div>

      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
          {meldung.zurueck && (
            <button type="button" className="a-toast-knopf" onClick={meldung.zurueck} disabled={laeuft}>
              {t("admin.app_rueckgaengig")}
            </button>
          )}
        </div>
      )}

      <RegelnSpiel />

      {!liste && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {liste &&
        BEREICHE.map((b) => {
          const zeilen = zeilenEinst(b);
          if (!zeilen.length) return null;
          return (
            <section key={b} className="a-karte a-regeln" aria-labelledby={`a-h-regeln-${b}`}>
              <h3 id={`a-h-regeln-${b}`}>{tOder(`admin.es_bereich_${b}`, b)}</h3>
              {zeilen.map(zeileZeigen)}
            </section>
          );
        })}
      {liste && <SpitznameSperre />}
      {liste && <RegelnCarobnjaci melden={setMeldung} />}

      {erfolge && (
        <>
          <div className="a-werkzeuge">
            <h2 id="regeln-erfolge" className="a-zwischentitel">{t("admin.app_regeln_erfolge")}</h2>
            <Tipp text={t("admin.ef_kuenftig")} label={t("tipp.was_ist", { name: t("admin.app_regeln_erfolge") })} />
            <span className="a-leise a-klein">{t("admin.ef_spieler", { n: fmtZahl(erfolge.spieler) })}</span>
          </div>
          <section className="a-karte a-regeln" aria-labelledby="a-h-regeln-bp">
            <h3 id="a-h-regeln-bp">{t("admin.ef_quellen")}</h3>
            {zeilenBp.map(zeileZeigen)}
            <p className="a-leise a-klein">{(erfolge.stufen_beispiel ?? []).map((x) => t("admin.ef_stufe_bsp", { nr: x.nr, ab: fmtZahl(x.ab) })).join(" · ")}</p>
          </section>
          <ErfolgeKarten daten={erfolge} setDaten={setErfolge} melden={setMeldung} />
        </>
      )}

      {aenderungen.length > 0 && (
        <div className="a-regeln-leiste" role="region" aria-label={t("admin.es_speichern")}>
          <div className="a-regeln-liste">
            <b>
              {tn("admin.app_aenderungen", aenderungen.length)} · {t("admin.app_wirkt")}
            </b>
            <ul>
              {aenderungen.map((a) => (
                <li key={a.z.key}>
                  {a.z.text}: {zeigen(a.alt)} → <b>{zeigen(a.neu)}</b>
                </li>
              ))}
            </ul>
          </div>
          <div className="a-regeln-knoepfe">
            <button type="button" className="a-knopf" onClick={() => setEntwurf({})} disabled={laeuft}>
              {t("admin.app_verwerfen")}
            </button>
            <button type="button" className="a-knopf haupt" onClick={speichern} disabled={laeuft}>
              {t("admin.es_speichern")}
            </button>
          </div>
        </div>
      )}
      </div>
      </div>
    </Gruppe>
  );
}
