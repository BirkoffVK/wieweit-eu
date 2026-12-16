"use client";
// Sprint 64-03b (Kresimir 5. 12. 2026: „sav sadržaj mora moći biti na jeziku igrača“): Inhalte › Netz › „Nazivi po jeziku“.
// Prijedlog naziva iz Wikidate (oznaka mjesta na tom jeziku, u pregledniku – wbgetentities, origin=*): sprema se samo kad se razlikuje od
// njemačke oznake (egzonim: Köln → Cologne / Colonia); dodatak u zagradi se uklanja. Admin pregleda, ispravi i spremi (admin_netz_namen_speichern).
// Prazno = vrijedi izvorni naziv. Popis jezika = ciljevi Übersetzunga (lib/uebersetzung.ts ZIELE).
import { useEffect, useMemo, useState } from "react";
import { ZIELE, zielName } from "@/lib/uebersetzung";
import { fmtZahl, t } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Ort = { id: string; name: string; wikidata?: string | null };
type Texte = Record<string, Record<string, { name?: string | null }>>;

// jezik u Wikidati: srpski u igri je latinicom
const WD_SPRACHE: Record<string, string> = { sr: "sr-el" };
const ohneKlammer = (s: string) => s.replace(/\s*\([^)]*\)\s*$/, "").trim();

export function NetzNamen(p: { orte: Ort[]; texte: Texte; laeuft: boolean; speichern: (sprache: string, namen: Record<string, string | null>) => Promise<unknown> }) {
  const sprachen = useMemo(() => [...new Set(ZIELE.map((z) => z.slice(0, 2)))], []);
  const [sprache, setSprache] = useState(sprachen[0]);
  const gespeichert = useMemo(() => Object.fromEntries(p.orte.map((o) => [o.id, p.texte[o.id]?.[sprache]?.name ?? ""])), [p.orte, p.texte, sprache]);
  const [entwurf, setEntwurf] = useState<Record<string, string>>(gespeichert);
  const [wd, setWd] = useState<Record<string, string>>({});
  const [laedt, setLaedt] = useState(false);
  const [fehler, setFehler] = useState("");
  useEffect(() => {
    setEntwurf(gespeichert);
    setWd({});
  }, [gespeichert]);

  async function vorschlag() {
    setLaedt(true);
    setFehler("");
    try {
      const qs = p.orte.map((o) => o.wikidata).filter((q): q is string => !!q);
      const lang = WD_SPRACHE[sprache] ?? sprache;
      const labels: Record<string, { de?: string; ziel?: string }> = {};
      for (let i = 0; i < qs.length; i += 50) {
        const url = `https://www.wikidata.org/w/api.php?action=wbgetentities&props=labels&languages=de|${lang}&format=json&origin=*&ids=${qs.slice(i, i + 50).join("|")}`;
        const r = await fetch(url);
        if (!r.ok) throw new Error(t("admin.nz_namen_wd_fehler", { status: r.status }));
        const d = (await r.json()) as { entities: Record<string, { labels?: Record<string, { value: string }> }> };
        for (const [q, e] of Object.entries(d.entities)) labels[q] = { de: e.labels?.de?.value, ziel: e.labels?.[lang]?.value };
      }
      const roh: Record<string, string> = {};
      const neu: Record<string, string> = { ...entwurf };
      for (const o of p.orte) {
        const l = o.wikidata ? labels[o.wikidata] : undefined;
        if (!l?.ziel) continue;
        roh[o.id] = l.ziel;
        const ziel = ohneKlammer(l.ziel);
        // egzonim samo kad se razlikuje od njemačke oznake i od naziva u igri; inače izvorni naziv (prazno)
        const exonym = ziel !== ohneKlammer(l.de ?? "") && ziel !== o.name;
        if (!gespeichert[o.id]) neu[o.id] = exonym ? ziel : "";
      }
      setWd(roh);
      setEntwurf(neu);
    } catch (e) {
      setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      setLaedt(false);
    }
  }

  const aenderungen = p.orte.filter((o) => (entwurf[o.id] ?? "").trim() !== (gespeichert[o.id] ?? ""));
  const anzahl = p.orte.filter((o) => (entwurf[o.id] ?? "").trim()).length;

  return (
    <section className="a-karte a-stapel" aria-labelledby="a-h-nz-namen">
      <h3 id="a-h-nz-namen" className="a-zwischentitel">
        {t("admin.nz_namen_titel")}
      </h3>
      <p className="a-leise a-klein">{t("admin.nz_namen_hinweis")}</p>
      <div className="a-filter">
        <label>
          {t("admin.nz_text_sprache")}
          <select value={sprache} onChange={(e) => setSprache(e.target.value)}>
            {abc(sprachen, (s) => zielName(ZIELE.find((z) => z.startsWith(s)) ?? s)).map((s) => (
              <option key={s} value={s}>
                {zielName(ZIELE.find((z) => z.startsWith(s)) ?? s)}
              </option>
            ))}
          </select>
        </label>
        <button type="button" className="a-knopf" onClick={vorschlag} disabled={laedt || p.laeuft}>
          {laedt ? t("allgemein.laedt") : t("admin.nz_namen_wikidata")}
        </button>
        <span className="a-leise a-klein">{t("admin.nz_namen_stand", { n: fmtZahl(anzahl), alle: fmtZahl(p.orte.length) })}</span>
      </div>
      {fehler && <div className="a-meldung">{fehler}</div>}
      <div className="a-tab-scroll">
        <table className="a-tab a-links a-rg-tab">
          <thead>
            <tr>
              <th>{t("admin.nz_f_name")}</th>
              <th>{t("admin.nz_namen_wd")}</th>
              <th>{t("admin.nz_namen_name", { sprache })}</th>
            </tr>
          </thead>
          <tbody>
            {p.orte.map((o) => (
              <tr key={o.id}>
                <td>
                  {o.name} <span className="a-leise a-klein">{o.wikidata ?? "–"}</span>
                </td>
                <td className="a-leise">{wd[o.id] ?? ""}</td>
                <td>
                  <input
                    className="a-nz-text"
                    value={entwurf[o.id] ?? ""}
                    placeholder={o.name}
                    onChange={(e) => setEntwurf({ ...entwurf, [o.id]: e.target.value })}
                    aria-label={t("admin.nz_namen_name", { sprache })}
                  />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {aenderungen.length > 0 && (
        <div className="a-rg-leiste">
          <b>{t("admin.nz_namen_aenderungen", { n: fmtZahl(aenderungen.length) })}</b>
          <div className="a-regeln-knoepfe">
            <button type="button" className="a-knopf" onClick={() => setEntwurf(gespeichert)} disabled={p.laeuft}>
              {t("admin.app_verwerfen")}
            </button>
            <button
              type="button"
              className="a-knopf haupt"
              disabled={p.laeuft}
              onClick={() => p.speichern(sprache, Object.fromEntries(aenderungen.map((o) => [o.id, (entwurf[o.id] ?? "").trim() || null])))}
            >
              {t("admin.es_speichern")}
            </button>
          </div>
        </div>
      )}
    </section>
  );
}
