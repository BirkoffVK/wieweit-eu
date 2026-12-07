"use client";
// Sprint 71-03 (Kresimir 7. 12. 2026): KI-pomoć u Editor › Katalog – isti tijek kao KI-provjera, bez API-ja:
// gumb SLOŽI prompt (pitanje, granice, skupina, popis odgovora) → „Kopiraj prompt“ → zalijepiti u LLM → odgovor u drugo polje →
// „Pregledaj“ (promjene redak po redak, s kvačicom) → „Primijeni“ preko admin_ed_* (svaka izmjena u dnevniku).
// Vrste: nedostajući odgovori · učestalost (razina A–F) · aliasi · sumnjivi odgovori (isključivanje samo uz kvačicu).
import { useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { fmtZahl, sprachName, t, tIn } from "@web/lib/texte";

export type KiAntwort = { code: string; name: string | null; aliase: string[]; pv: number | null; quelle: string | null; aktiv: boolean };
type Art = "fehlend" | "pv" | "alias" | "verdacht";
type Vorschlag = { art: Art; code?: string; name: string; aliase: string[]; stufe?: string; grund?: string; problem?: string; an: boolean };

export const RAZINE: [string, number][] = [["A", 20000], ["B", 6000], ["C", 2000], ["D", 600], ["E", 150], ["F", 40]];
const PROMPT: Record<Art, Parameters<typeof t>[0]> = { fehlend: "admin.ed_ki_p_fehlend", pv: "admin.ed_ki_p_pv", alias: "admin.ed_ki_p_alias", verdacht: "admin.ed_ki_p_verdacht" };
const KNOPF: Record<Art, Parameters<typeof t>[0]> = { fehlend: "admin.ed_ki_fehlend", pv: "admin.ed_ki_pv", alias: "admin.ed_ki_alias", verdacht: "admin.ed_ki_verdacht" };
const norm = (s: string) => s.trim().toLowerCase();
const kurz = (code: string) => code.slice(-3);

type Props = {
  zg: { id: string; name: string; sprache: string };
  edition: string;
  code: string;
  frage: string;
  grenzen: string;
  antworten: KiAntwort[];
  laeuft: boolean;
  setLaeuft: (x: boolean) => void;
  fertig: (text: string, fehler?: boolean) => void;
};

export default function EditorKi({ zg, edition, code, frage, grenzen, antworten, laeuft, setLaeuft, fertig }: Props) {
  const [art, setArt] = useState<Art | null>(null);
  const [prompt, setPrompt] = useState("");
  const [roh, setRoh] = useState("");
  const [vorschau, setVorschau] = useState<Vorschlag[] | null>(null);
  const [kopiert, setKopiert] = useState(false);
  const aktive = useMemo(() => antworten.filter((a) => a.aktiv), [antworten]);

  function bauen(a: Art) {
    const liste = aktive.map((x) => `${kurz(x.code)}: ${x.name ?? ""}${x.aliase.length ? " | " + x.aliase.join("; ") : ""}`).join("\n");
    // prompt na jeziku skupine ako postoji, inače njemački izvornik
    setPrompt(tIn(zg.id.endsWith("DACH") ? zg.sprache : zg.id, PROMPT[a], { skupina: `${zg.id} · ${zg.name}`, jezik: sprachName(zg.sprache), frage, grenzen: grenzen || "–", liste }));
    setArt(a);
    setRoh("");
    setVorschau(null);
    setKopiert(false);
  }

  function pruefen() {
    if (!art) return;
    const nachKurz = new Map(antworten.map((x) => [kurz(x.code), x]));
    const finde = (c: string) => nachKurz.get(c.trim().slice(-3).padStart(3, "0"));
    const vorhanden = new Map<string, string>();
    for (const x of aktive) for (const n of [x.name ?? "", ...x.aliase]) if (n.trim()) vorhanden.set(norm(n), x.code);
    const neueNamen = new Set<string>();
    const v: Vorschlag[] = [];
    for (const zeile of roh.split("\n")) {
      const z = zeile.trim();
      if (!z || z.startsWith("```") || !z.includes("|")) continue;
      const teile = z.split("|").map((x) => x.trim());
      if (art === "fehlend") {
        const name = teile[0];
        if (!name) continue;
        const aliase = (teile[1] ?? "").split(";").map((x) => x.trim()).filter(Boolean);
        let stufe = (teile[2] ?? "").toUpperCase();
        let problem: string | undefined;
        if (!RAZINE.some(([r]) => r === stufe)) (stufe = "C"), (problem = t("admin.ed_ki_pr_stufe"));
        if ([name, ...aliase].some((n) => vorhanden.has(norm(n)) || neueNamen.has(norm(n)))) problem = t("admin.ed_ki_pr_dupli");
        neueNamen.add(norm(name));
        v.push({ art, name, aliase, stufe, problem, an: !problem || problem === t("admin.ed_ki_pr_stufe") });
      } else {
        const a = finde(teile[0] ?? "");
        if (!a) {
          v.push({ art, name: teile[0] ?? "", aliase: [], problem: t("admin.ed_ki_pr_code"), an: false });
          continue;
        }
        if (art === "pv") {
          const stufe = (teile[1] ?? "").toUpperCase();
          const ok = RAZINE.some(([r]) => r === stufe);
          v.push({ art, code: a.code, name: a.name ?? "", aliase: a.aliase, stufe, problem: ok ? (!a.aktiv ? t("admin.ed_ki_pr_inaktiv") : undefined) : t("admin.ed_ki_pr_stufe"), an: ok && a.aktiv });
        } else if (art === "alias") {
          const neu = (teile[1] ?? "").split(";").map((x) => x.trim()).filter((x) => x && !a.aliase.some((y) => norm(y) === norm(x)) && norm(x) !== norm(a.name ?? ""));
          const kollision = neu.find((x) => vorhanden.has(norm(x)) && vorhanden.get(norm(x)) !== a.code);
          v.push({
            art, code: a.code, name: a.name ?? "", aliase: neu,
            problem: !neu.length ? t("admin.ed_ki_pr_nichts") : kollision ? t("admin.ed_ki_pr_kollision", { alias: kollision }) : undefined,
            an: neu.length > 0 && !kollision,
          });
        } else {
          // sumnjivi: isključivanje samo kad Kresimir označi (pravilo: samo očite greške)
          v.push({ art, code: a.code, name: a.name ?? "", aliase: [], grund: teile.slice(1).join(" | "), problem: !a.aktiv ? t("admin.ed_ki_pr_inaktiv") : undefined, an: false });
        }
      }
    }
    setVorschau(v);
  }

  async function anwenden() {
    if (!vorschau) return;
    setLaeuft(true);
    let ok = 0;
    const fehler: string[] = [];
    for (const x of vorschau.filter((y) => y.an)) {
      try {
        if (x.art === "fehlend") {
          await rpc("admin_ed_antwort_neu", {
            p_zielgruppe: zg.id, p_edition: edition, p_frage_code: code, p_name: x.name, p_aliase: x.aliase,
            p_pv: RAZINE.find(([r]) => r === x.stufe)?.[1] ?? 2000, p_quelle: "claude",
          });
        } else if (x.art === "pv" || x.art === "alias") {
          const a = antworten.find((y) => y.code === x.code)!;
          await rpc("admin_ed_antwort_speichern", {
            p_zielgruppe: zg.id, p_edition: edition, p_code: a.code, p_name: a.name ?? "",
            p_aliase: x.art === "alias" ? [...a.aliase, ...x.aliase] : a.aliase,
            p_pv: x.art === "pv" ? (RAZINE.find(([r]) => r === x.stufe)?.[1] ?? a.pv) : a.pv,
            p_quelle: x.art === "pv" ? "claude" : a.quelle,
          });
        } else {
          await rpc("admin_ed_antwort_aktiv", { p_zielgruppe: zg.id, p_edition: edition, p_code: x.code, p_aktiv: false });
        }
        ok++;
      } catch (e) {
        fehler.push(`${x.code ? kurz(x.code) : x.name}: ${e instanceof Error ? e.message : String(e)}`);
      }
    }
    setLaeuft(false);
    setVorschau(null);
    setRoh("");
    setPrompt("");
    setArt(null);
    fertig(t("admin.ed_ki_angewendet", { ok: fmtZahl(ok), fehler: fmtZahl(fehler.length) }) + (fehler.length ? " " + fehler.slice(0, 5).join(" · ") : ""), fehler.length > 0);
  }

  const gewaehlt = vorschau?.filter((x) => x.an).length ?? 0;
  const umschalten = (i: number) => setVorschau((v) => v && v.map((x, j) => (j === i ? { ...x, an: !x.an } : x)));

  return (
    <section className="a-karte a-stapel">
      <h3 className="a-zwischentitel">{t("admin.ed_ki_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.ed_ki_info")}</p>
      <div className="a-werkzeuge">
        {(Object.keys(KNOPF) as Art[]).map((a) => (
          <button key={a} type="button" className={art === a ? "a-knopf klein haupt" : "a-knopf klein"} disabled={laeuft} onClick={() => bauen(a)}>
            {t(KNOPF[a])}
          </button>
        ))}
      </div>
      {art && (
        <>
          <label className="a-ki-feld">
            <span className="a-leise a-klein">{t("admin.ed_ki_prompt")}</span>
            <textarea className="a-ki-roh" readOnly value={prompt} rows={8} />
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf klein" onClick={() => navigator.clipboard.writeText(prompt).then(() => setKopiert(true))}>
              {kopiert ? t("admin.ed_ki_kopiert") : t("admin.ed_ki_kopieren")}
            </button>
          </div>
          <label className="a-ki-feld">
            <span className="a-leise a-klein">{t("admin.ed_ki_antwort")}</span>
            <textarea value={roh} onChange={(e) => (setRoh(e.target.value), setVorschau(null))} rows={8} placeholder={t("admin.ed_ki_antwort_ph")} />
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf" disabled={laeuft || !roh.trim()} onClick={pruefen}>
              {t("admin.ed_ki_pruefen")}
            </button>
          </div>
        </>
      )}
      {vorschau && (
        <>
          <p className="a-leise a-klein">{t("admin.ed_ki_vorschau", { n: fmtZahl(vorschau.length), an: fmtZahl(gewaehlt) })}</p>
          <div className="a-tab-scroll">
            <table className="a-tab a-links a-umbruch">
              <thead>
                <tr>
                  <th />
                  <th>{t("admin.ed_sifra")}</th>
                  <th>{t("admin.ed_naziv")}</th>
                  <th>{t("admin.ed_ki_aenderung")}</th>
                  <th>{t("admin.ed_ki_hinweis")}</th>
                </tr>
              </thead>
              <tbody>
                {vorschau.map((x, i) => (
                  <tr key={i} className={x.problem && !x.an ? "a-zeile-fehler" : undefined}>
                    <td>
                      <input type="checkbox" checked={x.an} onChange={() => umschalten(i)} aria-label={t("admin.ed_ki_uebernehmen")} />
                    </td>
                    <td>{x.code ? kurz(x.code) : t("admin.ed_novo")}</td>
                    <td>{x.name}</td>
                    <td>
                      {x.art === "fehlend" && [x.stufe, x.aliase.length ? x.aliase.join("; ") : ""].filter(Boolean).join(" · ")}
                      {x.art === "pv" && t("admin.ed_ki_neu_stufe", { stufe: x.stufe ?? "–" })}
                      {x.art === "alias" && x.aliase.join("; ")}
                      {x.art === "verdacht" && t("admin.ed_ki_ausschalten")}
                    </td>
                    <td className="a-leise">{[x.grund, x.problem].filter(Boolean).join(" · ")}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setVorschau(null)}>
              {t("admin.pa_abbrechen")}
            </button>
            <button type="button" className="a-knopf haupt" disabled={laeuft || !gewaehlt} onClick={anwenden}>
              {t("admin.ed_ki_anwenden", { n: fmtZahl(gewaehlt) })}
            </button>
          </div>
        </>
      )}
    </section>
  );
}
