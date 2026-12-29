"use client";
// Sprint 77-09: Inhalte › Paketi – paketi pitanja po igri (pakete: jezik + izvor + izdanje, krug, 8 šifri; bez datuma).
// Popis: admin_pakete(jezik igre), samo izvori igre (igre.quellen); klik na paket → 8 pitanja (šifra + tekst na jeziku igre).
// „Složi pakete za igru“: admin_pakete_igra – jedan novi krug po izvoru igre (krug = svako pitanje jednom prije ponavljanja).
// 108-03 (Kresimir 27. 12. 2026): stranica je zbirni pregled (PaketiPregled: koliko dana svaka karta može složiti, jedan gumb za sve);
// popis paketa pojedine igre (dosadašnji način, raspored IR i nacionalnih igara ga još troši) otvara se tek na klik uz izabranu igru.
// 87-13: samo paketi razina igre (igra_razine); ostali paketi istog izvora (druga razina, zajednički plan) samo kao broj.
import { Fragment, useCallback, useEffect, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { igraTekst } from "@/lib/igre";
import { Gruppe } from "./Gruppe";
import PaketiPregled from "./PaketiPregled";
import { ebeneText } from "./EditorKatalog";
import { aktionFehler } from "./Protokoll";
import { imIzvoru } from "./Raspored";
import { Tipp } from "./Tipp";
import { fmtZahl, t } from "@web/lib/texte";

type Quelle = { quelle: string; izdanje: string };
type Igra = { kod: string; jezik: string; quellen: Quelle[] | null };
type Paket = { kod: string; quelle: string; izdanje: string; runde: number; nr: number; fragen: string[]; razine: string[] };
type Krug = { quelle: string; izdanje: string; pakete: number };
type Frage = { kat_id: string; code: string; bereich: string | null; text: string | null };
type Meldung = { text: string; fehler?: boolean };

// tekstovi 8 pitanja paketa: kat_id → (izvor, izdanje, šifra) → katalog_fragen_text na jeziku igre
async function fragenLaden(p: Paket, jezik: string): Promise<Frage[]> {
  const { data: kf, error } = await sb().from("katalog_fragen").select("kat_id, code, bereich").in("kat_id", p.fragen);
  if (error) throw new Error(error.message);
  const kodovi = (kf ?? []) as { kat_id: string; code: string; bereich: string | null }[];
  const { data: tx } = await sb()
    .from("katalog_fragen_text")
    .select("code, frage")
    .eq("zielgruppe", p.quelle)
    .eq("edition", p.izdanje)
    .eq("sprache", jezik)
    .in("code", kodovi.map((k) => k.code));
  const texte = new Map(((tx ?? []) as { code: string; frage: string }[]).map((x) => [x.code, x.frage]));
  return p.fragen.map((id) => {
    const k = kodovi.find((x) => x.kat_id === id);
    return { kat_id: id, code: k?.code ?? id, bereich: k?.bereich ?? null, text: k ? (texte.get(k.code) ?? null) : null };
  });
}

function PaketiIgra({ igra }: { igra: string }) {
  const [ig, setIg] = useState<Igra | null>(null);
  const [pakete, setPakete] = useState<Paket[] | null>(null);
  const [andere, setAndere] = useState(0);
  const [razine, setRazine] = useState<string[]>([]);
  const [krivo, setKrivo] = useState(0);
  const [offen, setOffen] = useState<string | null>(null);
  const [fragen, setFragen] = useState<Record<string, Frage[]>>({});
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);

  const laden = useCallback(async () => {
    try {
      const { data, error } = await sb().from("igre").select("kod, jezik, quellen").eq("kod", igra).maybeSingle();
      if (error) throw new Error(error.message);
      if (!data) throw new Error("igra:nicht_gefunden");
      const i = data as Igra;
      const [alle, r] = await Promise.all([rpc<Paket[]>("admin_pakete", { p_jezik: i.jezik }), rpc<string[]>("igra_razine", { p_igra: igra })]);
      const izIzvora = (alle ?? []).filter((p) => imIzvoru(p, i.quellen));
      const zaj = r?.length === 1 && r[0] === "ko"; // zajednička igra: paketi plana (krug 0)
      const eigene = izIzvora.filter((p) => (p.runde > 0 || zaj) && p.razine.every((x) => (r ?? []).includes(x)));
      setIg(i);
      setRazine(r ?? []);
      setPakete(eigene);
      setKrivo(izIzvora.length - eigene.length);
      setAndere((alle ?? []).length - izIzvora.length);
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
  }, [igra]);
  useEffect(() => void laden(), [laden]);

  async function zusammenstellen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rpc<{ krugovi: Krug[] }>("admin_pakete_igra", { p_igra: igra });
      const teile = (r?.krugovi ?? []).map((k) => t("admin.pkt_erg_quelle", { quelle: k.quelle, izdanje: k.izdanje, n: fmtZahl(k.pakete) }));
      setMeldung({ text: teile.length ? t("admin.pkt_erg", { liste: teile.join(" · ") }) : t("admin.pkt_keine_quellen") });
      await laden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  async function umschalten(p: Paket) {
    if (offen === p.kod) return setOffen(null);
    setOffen(p.kod);
    if (fragen[p.kod] || !ig) return;
    try {
      const f = await fragenLaden(p, ig.jezik);
      setFragen((alt) => ({ ...alt, [p.kod]: f }));
    } catch {
      // bez teksta: samo šifre
      setFragen((alt) => ({ ...alt, [p.kod]: p.fragen.map((id) => ({ kat_id: id, code: id, bereich: null, text: null })) }));
    }
  }

  if (!ig || !pakete) return meldung ? <p className="a-meldung">{meldung.text}</p> : <section className="a-karte"><p className="a-leise">{t("allgemein.laedt")}</p></section>;

  // zbroj po izvoru i krugu
  const gruppen = new Map<string, { quelle: string; izdanje: string; runden: Set<number>; n: number }>();
  for (const p of pakete) {
    const k = `${p.quelle}|${p.izdanje}`;
    const g = gruppen.get(k) ?? { quelle: p.quelle, izdanje: p.izdanje, runden: new Set<number>(), n: 0 };
    g.runden.add(p.runde);
    g.n++;
    gruppen.set(k, g);
  }

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.pkt_titel")}</h3>
        <Tipp text={t("admin.pkt_hinweis")} label={t("tipp.was_ist", { name: t("admin.pkt_titel") })} />
      </div>
      <p className="a-leise a-klein">
        {t("admin.pkt_igra", { igra: igraTekst(ig.kod), jezik: ig.jezik, quellen: (ig.quellen ?? []).map((q) => `${q.quelle} · ed_${q.izdanje}`).join(", ") || "–" })}
      </p>
      <p className="a-leise a-klein">{t("admin.pkt_razine", { razine: razine.map(ebeneText).join(", ") || "–" })}</p>
      {gruppen.size > 0 && (
        <div className="a-kacheln a-kacheln-2">
          {[...gruppen.values()].map((g) => (
            <div key={`${g.quelle}|${g.izdanje}`} className="a-kachel">
              <span className="a-leise">
                {g.quelle} · ed_{g.izdanje}
              </span>
              <b>{t("admin.pkt_n", { n: fmtZahl(g.n) })}</b>
              <span className="a-leise">{t("admin.pkt_runden", { n: fmtZahl(g.runden.size) })}</span>
            </div>
          ))}
        </div>
      )}

      <div className="a-zeile">
        <button type="button" className="a-knopf haupt" disabled={laeuft || !(ig.quellen ?? []).length} onClick={zusammenstellen}>
          {t("admin.pkt_knopf")}
        </button>
      </div>
      <p className="a-leise a-klein">{t("admin.pkt_info")}</p>
      {laeuft && <p className="a-hinweisbox">{t("allgemein.laedt")}</p>}
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!(ig.quellen ?? []).length && <p className="a-hinweisbox">{t("admin.pkt_keine_quellen")}</p>}

      {!pakete.length && <p className="a-hinweisbox">{t("admin.pkt_leer")}</p>}
      {pakete.length > 0 && (
        <div className="a-tab-scroll">
          <table className="a-tab a-links a-umbruch">
            <thead>
              <tr>
                <th>{t("admin.pkt_kod")}</th>
                <th>{t("admin.pkt_quelle")}</th>
                <th>{t("admin.pkt_runde")}</th>
                <th>{t("admin.pkt_fragen")}</th>
              </tr>
            </thead>
            <tbody>
              {pakete.map((p) => (
                <Fragment key={p.kod}>
                  <tr>
                    <td className="a-nw">
                      <button type="button" className="a-knopf klein" aria-expanded={offen === p.kod} onClick={() => umschalten(p)}>
                        {offen === p.kod ? "▾" : "▸"} {p.kod}
                      </button>
                    </td>
                    <td className="a-nw">
                      {p.quelle} · ed_{p.izdanje}
                    </td>
                    <td>{t("admin.pkt_runde_nr", { runde: fmtZahl(p.runde), nr: fmtZahl(p.nr) })}</td>
                    <td>{fmtZahl(p.fragen.length)}</td>
                  </tr>
                  {offen === p.kod && (
                    <tr>
                      <td colSpan={4}>
                        {!fragen[p.kod] ? (
                          <p className="a-leise">{t("allgemein.laedt")}</p>
                        ) : (
                          <ol className="a-stapel">
                            {fragen[p.kod].map((f) => (
                              <li key={f.kat_id}>
                                <span className="a-leise a-klein">
                                  {f.code}
                                  {f.bereich ? ` · ${f.bereich}` : ""}
                                </span>
                                {f.text && (
                                  <>
                                    <br />
                                    {f.text}
                                  </>
                                )}
                              </li>
                            ))}
                          </ol>
                        )}
                      </td>
                    </tr>
                  )}
                </Fragment>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {krivo > 0 && <p className="a-leise a-klein">{t("admin.pkt_krivo", { n: fmtZahl(krivo) })}</p>}
      {andere > 0 && <p className="a-leise a-klein">{t("admin.pkt_andere", { n: fmtZahl(andere), jezik: ig.jezik })}</p>}
    </section>
  );
}

export default function Paketi() {
  const { ich, spiel } = useAdmin();
  const igra = spiel || (ich.spiele.length === 1 ? ich.spiele[0].id : "");
  const [stari, setStari] = useState(false);
  return (
    <Gruppe bereich="inhalte">
      {/* pregled je uvijek zbirni (KO, IR i nacionalne), neovisno o igri izabranoj gore (Kresimir 27. 12. 2026) */}
      <PaketiPregled />
      {igra && (
        <>
          <div className="a-zeile">
            <button type="button" className="a-knopf klein" aria-expanded={stari} onClick={() => setStari((x) => !x)}>
              {stari ? "▾" : "▸"} {t("admin.pp_stari")}
            </button>
          </div>
          {stari && <PaketiIgra key={igra} igra={igra} />}
        </>
      )}
    </Gruppe>
  );
}
