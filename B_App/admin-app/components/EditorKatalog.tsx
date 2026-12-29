"use client";
// Sprint 71-02 (Kresimir 7. 12. 2026): Editor › Katalog – pitanja i odgovori po CILJNOJ SKUPINI (tekst na jeziku skupine).
// Gore postavke (skupina · izdanje · grupa · prikaz · traži) → popis pitanja (broj odgovora, bez pv, isključeni) → klik otvara pitanje:
// tekst, granice, K1 (geltung), K2 (antworten_art), odobrenje; ispod tablica odgovora: naziv, aliasi, razina A–F (pv), isključi/uključi,
// novi odgovor (šifra sama: sljedeći broj, nikad ponovno iskorištena). Svaka izmjena u dnevniku admina (admin_ed_*).
// 71-03: između pitanja i odgovora KI-pomoć (components/EditorKi.tsx).
// 71-04a: kvačice u popisu → premjesti u izdanje (npr. 5 od 7 za ed_02) / odobri / ukloni odobrenje.
// 71-04b: kopiraj u skupinu (bez odobrenja) / ukloni iz skupine (samo kopija koja nikad nije bila u igri ni u paketu).
// 72-09: otvoreno pitanje u adresi (?frage=izdanje:šifra – „natrag“ u pregledniku i izravna poveznica); odgovori se spremaju zajedno
// („Spremi izmjene (n)“, promijenjeni reci označeni); na mobitelu popis kao kartice.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { frage } from "./Dialog";
import EditorKi from "./EditorKi";
import { Gruppe } from "./Gruppe";
import { VoznjaBrojke } from "./PitanjaBrojke";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Zg = { id: string; name: string; sprache: string; fragen: number; izdanja: { edition: string; fragen: number }[] };
// 74-09: nazivi grupa po ciljnoj skupini (namen[skupina][kod]); bez naziva = „nedostaje“, nikad njemački
// 87-02: razine = ponuđene vrijednosti razine vožnje (zajednicko · ir:<IR-šifra> · nac:<ISO>)
type Optionen = { zielgruppen: Zg[]; editionen: { edition: string; name: string }[]; gruppen: { kod: string }[]; namen: Record<string, Record<string, string>>; razine: string[] };
type Zeile = {
  edition: string; code: string; gruppe: string; frage: string | null; geltung: string | null; art: string | null;
  freigabe: boolean; aktiv: boolean; antworten: number; inaktiv: number; ohne_pv: number; stufe: string | null; razina: string | null;
};
type Antwort = {
  code: string; name: string | null; aliase: string[]; pv: number | null; quelle: string | null; aktiv: boolean; neu: string | null; jackpot: boolean;
  kurz: string[] | null; kurz_rucno: boolean; // 92-08: razlikovne riječi (null = nije generirano), ručno = generator ne dira
};
type Frage = {
  zielgruppe: string; sprache: string; edition: string; code: string; kat_id: string; gruppe: string; frage: string | null; grenzen: string | null;
  geltung: string | null; art: string | null; status: string; freigabe: boolean; aktiv: boolean; stufe: string | null; razina: string | null; antworten: Antwort[];
};
type Meldung = { text: string; fehler?: boolean };

// 87-02: razina vožnje kratko (zajedničko · IR-DACH · nacionalno HR)
export const ebeneText = (r: string | null) =>
  !r ? "–" : r === "ko" ? t("admin.ed_ebene_zaj") : r.startsWith("ir:") ? r.slice(3) : `${t("admin.ed_ebene_nac")} ${r.slice(4)}`;

// razine učestalosti (dogovor 7. 12. 2026) – pv na mjesečnoj ljestvici kao Wikipedija
const RAZINE: [string, number][] = [["A", 20000], ["B", 6000], ["C", 2000], ["D", 600], ["E", 150], ["F", 40]];
// 73-10: razina izvedena iz broja (granica = geometrijska sredina susjednih razina), ne samo točna vrijednost – inače svuda „–“
const razinaVon = (pv: number | null) =>
  pv == null || !Number.isFinite(pv) ? "" : (RAZINE.find(([, w], i) => i === RAZINE.length - 1 || pv >= Math.sqrt(w * RAZINE[i + 1][1]))?.[0] ?? "");
const SPEICHER = "wieweit-admin:editor";
const ALIAS_TRENN = ";";

function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  const kod = /editor:(\w+)/.exec(m)?.[1];
  return kod && textDa(`admin.ed_fehler_${kod}`) ? t(`admin.ed_fehler_${kod}` as Parameters<typeof t>[0]) : aktionFehler(e);
}
const aliasListe = (s: string) => s.split(ALIAS_TRENN).map((x) => x.trim()).filter(Boolean);

// 72-09: otvoreno pitanje u adresi
type Offen = { edition: string; code: string };
function ausUrl(): Offen | null {
  const p = new URLSearchParams(window.location.search).get("frage");
  if (!p) return null;
  const i = p.indexOf(":");
  return i > 0 ? { edition: p.slice(0, i), code: p.slice(i + 1) } : null;
}

type Filter = { zg: string; edition: string; gruppe: string; status: string; suche: string; razina: string };
function filterLaden(): Filter {
  try {
    const f: Filter = { zg: "de-DE", edition: "", gruppe: "", status: "", suche: "", razina: "", ...JSON.parse(localStorage.getItem(SPEICHER) ?? "{}") };
    // 74-02: poveznica iz Inhalte › Izdanja (?zg=…&ed=…) – skupina i izdanje, ostali filtri prazni
    const u = new URLSearchParams(window.location.search);
    const zg = u.get("zg");
    if (zg) return { zg, edition: u.get("ed") ?? "", gruppe: "", status: "", suche: "", razina: "" };
    return f;
  } catch {
    return { zg: "de-DE", edition: "", gruppe: "", status: "", suche: "", razina: "" };
  }
}

export default function EditorKatalog() {
  const [opt, setOpt] = useState<Optionen | null>(null);
  const [f, setF] = useState<Filter>(filterLaden);
  const [suche, setSuche] = useState(f.suche);
  const [zeilen, setZeilen] = useState<Zeile[] | null>(null);
  const [offen, setOffen] = useState<Offen | null>(null);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [auswahl, setAuswahl] = useState<Set<string>>(new Set());
  const [vidi, setVidi] = useState(100); // 107-17: tablica po 100 pitanja
  useEffect(() => setVidi(100), [f]);
  const [ziel, setZiel] = useState("");
  const [zielZg, setZielZg] = useState("");
  const [laeuft, setLaeuft] = useState(false);

  const optLaden = useCallback(() => {
    rpc<Optionen>("admin_ed_optionen")
      .then(setOpt)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);
  useEffect(() => optLaden(), [optLaden]);
  useEffect(() => {
    try {
      localStorage.setItem(SPEICHER, JSON.stringify(f));
    } catch {}
  }, [f]);
  const listeLaden = useCallback(() => {
    setZeilen(null);
    setAuswahl(new Set());
    rpc<Zeile[]>("admin_ed_fragen", {
      p_zielgruppe: f.zg, p_edition: f.edition || null, p_gruppe: f.gruppe || null, p_suche: f.suche || null, p_status: f.status || null, p_razina: f.razina || null,
    })
      .then(setZeilen)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, [f]);
  useEffect(() => listeLaden(), [listeLaden]);
  // 72-09: pitanje iz adrese pri učitavanju i na „natrag“ / „naprijed“ u pregledniku
  const listeRef = useRef(listeLaden);
  listeRef.current = listeLaden;
  useEffect(() => {
    setOffen(ausUrl());
    const pop = () => {
      const o = ausUrl();
      setOffen(o);
      if (!o) listeRef.current();
    };
    window.addEventListener("popstate", pop);
    return () => window.removeEventListener("popstate", pop);
  }, []);
  const oeffnen = (o: Offen) => {
    window.history.pushState({ edFrage: true }, "", `?frage=${encodeURIComponent(`${o.edition}:${o.code}`)}`);
    setOffen(o);
    window.scrollTo({ top: 0 });
  };
  const schliessen = () => {
    if (window.history.state?.edFrage) return window.history.back(); // popstate zatvara i učitava popis
    window.history.replaceState(null, "", window.location.pathname);
    setOffen(null);
    listeLaden();
  };

  const zg = opt?.zielgruppen.find((z) => z.id === f.zg);
  const setze = (x: Partial<Filter>) => {
    if (offen) window.history.replaceState(null, "", window.location.pathname);
    setOffen(null);
    setF((alt) => ({ ...alt, ...x }));
  };
  const gruppeName = (k: string) => opt?.namen?.[f.zg]?.[k] ?? `– ${t("admin.gr_fehlt")} –`;
  const edName = (e: string) => opt?.editionen.find((x) => x.edition === e)?.name ?? e;

  // 71-04a: skupne radnje nad označenima (ključ izdanje|šifra; RPC po izdanju)
  const umschalten = (k: string) =>
    setAuswahl((alt) => {
      const neu = new Set(alt);
      if (!neu.delete(k)) neu.add(k);
      return neu;
    });
  const alleAn = !!zeilen?.length && zeilen.every((z) => auswahl.has(z.edition + "|" + z.code));
  async function skupno(radnja: "umzug" | "freigabe_an" | "freigabe_aus" | "kopie" | "entfernen") {
    if (!auswahl.size || !zg) return;
    if (radnja === "umzug" && (!ziel || !(await frage(t("admin.ed_sk_umzug_frage", { n: auswahl.size, ziel: edName(ziel) }))))) return;
    if (radnja === "kopie" && (!zielZg || !(await frage(t("admin.ed_sk_kopie_frage", { n: auswahl.size, ziel: zielZg }))))) return;
    if (radnja === "entfernen" && !(await frage(t("admin.ed_sk_entfernen_frage", { n: auswahl.size, zg: zg.id })))) return;
    const poIzdanju = new Map<string, string[]>();
    for (const k of auswahl) {
      const [e, c] = k.split("|");
      poIzdanju.set(e, [...(poIzdanju.get(e) ?? []), c]);
    }
    setLaeuft(true);
    setMeldung(null);
    try {
      let n = 0;
      let preskoceno = 0;
      for (const [e, codes] of poIzdanju) {
        const x = { p_zielgruppe: zg.id, p_edition: e, p_codes: codes };
        if (radnja === "umzug") n += await rpc<number>("admin_ed_umziehen", { ...x, p_ziel: ziel });
        else if (radnja === "entfernen") n += await rpc<number>("admin_ed_entfernen", x);
        else if (radnja === "kopie") {
          const r = await rpc<{ kopirano: number; preskoceno: number }>("admin_ed_kopieren", { ...x, p_ziel: zielZg });
          n += r.kopirano;
          preskoceno += r.preskoceno;
        } else n += await rpc<number>("admin_ed_freigabe", { ...x, p_freigabe: radnja === "freigabe_an" });
      }
      const MELDUNG = {
        umzug: () => t("admin.ed_sk_umzug_ok", { n: fmtZahl(n), ziel: edName(ziel) }),
        kopie: () => t("admin.ed_sk_kopie_ok", { n: fmtZahl(n), ziel: zielZg, preskoceno: fmtZahl(preskoceno) }),
        entfernen: () => t("admin.ed_sk_entfernen_ok", { n: fmtZahl(n) }),
        freigabe_an: () => t("admin.ed_sk_freigabe_ok", { n: fmtZahl(n) }),
        freigabe_aus: () => t("admin.ed_sk_freigabe_ok", { n: fmtZahl(n) }),
      };
      setMeldung({ text: MELDUNG[radnja]() });
      if (radnja === "umzug" || radnja === "kopie" || radnja === "entfernen") optLaden();
      listeLaden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <Gruppe bereich="editor">
      <section className="a-karte a-stapel">
        <div className="a-werkzeuge">
          <h2 className="a-zwischentitel">{t("admin.ed_titel")}</h2>
          <Tipp text={t("admin.ed_hinweis")} label={t("tipp.was_ist", { name: t("admin.ed_titel") })} />
        </div>
        {/* 73-10: dok je pitanje otvoreno filtar se ne prikazuje – pitanje počinje na prvom zaslonu („Natrag na popis“ ga vraća) */}
        {opt && !offen && (
          <form className="a-filter" onSubmit={(e) => (e.preventDefault(), setze({ suche: suche.trim() }))}>
            <label>
              <span>{t("admin.app_gen_pk_skupina")}</span>
              <select value={f.zg} onChange={(e) => setze({ zg: e.target.value, edition: "" })}>
                {abc(opt.zielgruppen, (z) => z.id).map((z) => (
                  <option key={z.id} value={z.id}>
                    {t("admin.app_gen_pk_skupina_opt", { id: z.id, name: z.name, n: fmtZahl(z.fragen) })}
                  </option>
                ))}
              </select>
            </label>
            <label>
              <span>{t("admin.ed_izdanje")}</span>
              <select value={f.edition} onChange={(e) => setze({ edition: e.target.value })}>
                <option value="">{t("admin.ed_sva")}</option>
                {(zg?.izdanja ?? []).map((e) => (
                  <option key={e.edition} value={e.edition}>
                    {t("admin.ed_izdanje_opt", { name: opt.editionen.find((x) => x.edition === e.edition)?.name ?? e.edition, n: fmtZahl(e.fragen) })}
                  </option>
                ))}
              </select>
            </label>
            <label>
              <span>{t("admin.ed_grupa")}</span>
              <select value={f.gruppe} onChange={(e) => setze({ gruppe: e.target.value })}>
                <option value="">{t("admin.ed_sve")}</option>
                {opt.gruppen.map((g) => (
                  <option key={g.kod} value={g.kod}>
                    {g.kod} {gruppeName(g.kod)}
                  </option>
                ))}
              </select>
            </label>
            <label>
              <span>{t("admin.ed_prikaz")}</span>
              <select value={f.status} onChange={(e) => setze({ status: e.target.value })}>
                <option value="">{t("admin.ed_st_sve")}</option>
                <option value="freigabe">{t("admin.ed_st_freigabe")}</option>
                <option value="ohne_freigabe">{t("admin.ed_st_ohne_freigabe")}</option>
                <option value="ohne_pv">{t("admin.ed_st_ohne_pv")}</option>
                <option value="wenige">{t("admin.ed_st_wenige")}</option>
              </select>
            </label>
            <label>
              <span>{t("admin.ed_ebene")}</span>
              <select value={f.razina} onChange={(e) => setze({ razina: e.target.value })}>
                <option value="">{t("admin.ed_ebene_alle")}</option>
                <option value="ko">{t("admin.ed_ebene_zaj")}</option>
                <option value="ir">{t("admin.ed_ebene_ir")}</option>
                <option value="nac">{t("admin.ed_ebene_nac")}</option>
              </select>
            </label>
            <label className="a-sp-feld">
              <span>{t("admin.ed_trazi")}</span>
              <input value={suche} onChange={(e) => setSuche(e.target.value)} placeholder={t("admin.ed_trazi_ph")} />
            </label>
            <div className="a-zeile-rechts">
              <button type="submit" className="a-knopf">
                {t("admin.ed_trazi_knopf")}
              </button>
            </div>
          </form>
        )}
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      </section>

      {offen && zg ? (
        <FrageEditor
          zg={zg}
          edition={offen.edition}
          code={offen.code}
          razine={opt?.razine ?? []}
          gruppeName={gruppeName}
          zurueck={schliessen}
        />
      ) : (
        <section className="a-karte a-stapel">
          {!zeilen ? (
            <p className="a-leise">{t("allgemein.laedt")}</p>
          ) : (
            <>
              <p className="a-leise a-klein">{t("admin.ed_treffer", { n: fmtZahl(zeilen.length) })}</p>
              {auswahl.size > 0 && (
                <div className="a-werkzeuge a-ed-skupno">
                  <strong>{t("admin.ed_sk_oznaceno", { n: fmtZahl(auswahl.size) })}</strong>
                  <label>
                    <span className="a-leise">{t("admin.ed_sk_u_izdanje")}</span>{" "}
                    <select value={ziel} disabled={laeuft} onChange={(e) => setZiel(e.target.value)}>
                      <option value="">–</option>
                      {opt?.editionen.map((e) => (
                        <option key={e.edition} value={e.edition}>
                          {e.edition} {e.name}
                        </option>
                      ))}
                    </select>
                  </label>
                  <button type="button" className="a-knopf" disabled={laeuft || !ziel} onClick={() => skupno("umzug")}>
                    {t("admin.ed_sk_premjesti")}
                  </button>
                  <button type="button" className="a-knopf" disabled={laeuft} onClick={() => skupno("freigabe_an")}>
                    {t("admin.ed_sk_odobri")}
                  </button>
                  <button type="button" className="a-knopf" disabled={laeuft} onClick={() => skupno("freigabe_aus")}>
                    {t("admin.ed_sk_bez_odobrenja")}
                  </button>
                  <label>
                    <span className="a-leise">{t("admin.ed_sk_u_skupinu")}</span>{" "}
                    <select value={zielZg} disabled={laeuft} onChange={(e) => setZielZg(e.target.value)}>
                      <option value="">–</option>
                      {abc(opt?.zielgruppen, (z) => z.id)
                        .filter((z) => z.id !== f.zg)
                        .map((z) => (
                          <option key={z.id} value={z.id}>
                            {z.id} {z.name}
                          </option>
                        ))}
                    </select>
                  </label>
                  <button type="button" className="a-knopf" disabled={laeuft || !zielZg} onClick={() => skupno("kopie")}>
                    {t("admin.ed_sk_kopiraj")}
                  </button>
                  <button type="button" className="a-knopf" disabled={laeuft} onClick={() => skupno("entfernen")}>
                    {t("admin.ed_sk_ukloni")}
                  </button>
                  <button type="button" className="a-link-knopf" disabled={laeuft} onClick={() => setAuswahl(new Set())}>
                    {t("admin.ed_sk_ponisti")}
                  </button>
                  <Tipp text={t("admin.ed_sk_info")} label={t("tipp.was_ist", { name: t("admin.ed_sk_premjesti") })} />
                </div>
              )}
              <div className="a-tab-scroll">
                <table className="a-tab a-ed-liste">
                  <thead>
                    <tr>
                      <th>
                        <input
                          type="checkbox"
                          checked={alleAn}
                          aria-label={t("admin.ed_sk_sve")}
                          onChange={() => setAuswahl(alleAn ? new Set() : new Set(zeilen.map((z) => z.edition + "|" + z.code)))}
                        />
                      </th>
                      <th>{t("admin.ed_sifra")}</th>
                      <th className="a-ed-frage">{t("admin.ed_pitanje")}</th>
                      <th className="a-ed-mob-aus">{t("admin.ed_izd")}</th>
                      <th className="a-ed-mob-aus">{t("admin.ed_tezina")}</th>
                      <th className="a-ed-mob-aus">{t("admin.ed_ebene")}</th>
                      <th>{t("admin.ed_odgovori")}</th>
                      <th>{t("admin.ed_bez_pv")}</th>
                      <th className="a-ed-mob-aus">{t("admin.ed_iskljuceni")}</th>
                      <th>{t("admin.ed_odobreno")}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {zeilen.slice(0, vidi).map((z) => (
                      <tr key={z.edition + z.code} className="a-klickbar" onClick={() => oeffnen({ edition: z.edition, code: z.code })}>
                        <td onClick={(e) => e.stopPropagation()}>
                          <input
                            type="checkbox"
                            checked={auswahl.has(z.edition + "|" + z.code)}
                            aria-label={z.code}
                            onChange={() => umschalten(z.edition + "|" + z.code)}
                          />
                        </td>
                        <td>
                          <button type="button" className="a-link-knopf">
                            {z.code}
                          </button>
                        </td>
                        <td className="a-ed-frage">{z.frage ?? <span className="a-leise">{t("admin.ed_ohne_text")}</span>}</td>
                        <td className="a-ed-mob-aus">{z.edition}</td>
                        <td className="a-ed-mob-aus">{z.stufe ? t(`admin.ed_stufe_${z.stufe}` as Parameters<typeof t>[0]) : "–"}</td>
                        <td className="a-ed-mob-aus">{ebeneText(z.razina)}</td>
                        {/* 72-09: na mobitelu kartica – brojevi s natpisom (data-label) */}
                        <td className={z.antworten < 25 ? "a-warn" : undefined} data-label={t("admin.ed_odgovori")}>{fmtZahl(z.antworten)}</td>
                        <td className={z.ohne_pv ? "a-warn" : undefined} data-label={t("admin.ed_bez_pv")}>{fmtZahl(z.ohne_pv)}</td>
                        <td className="a-ed-mob-aus">{fmtZahl(z.inaktiv)}</td>
                        <td data-label={t("admin.ed_odobreno")}>{z.freigabe ? "✓" : "–"}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              {zeilen.length > vidi && (
                <div className="a-zeile">
                  <button type="button" className="a-knopf klein" onClick={() => setVidi((n) => n + 100)}>
                    {t("admin.ui_mehr")}
                  </button>
                  <span className="a-leise a-klein">
                    {fmtZahl(vidi)} / {fmtZahl(zeilen.length)}
                  </span>
                </div>
              )}
            </>
          )}
        </section>
      )}
      {/* 108-04: brojke Vožnje po grupi (prije na kartici „Pitanja“) */}
      <VoznjaBrojke />
    </Gruppe>
  );
}

function FrageEditor({
  zg, edition, code, razine, gruppeName, zurueck,
}: { zg: Zg; edition: string; code: string; razine: string[]; gruppeName: (k: string) => string; zurueck: () => void }) {
  const [d, setD] = useState<Frage | null>(null);
  const [form, setForm] = useState({ frage: "", grenzen: "", geltung: "", art: "", freigabe: false, razina: "" });
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [zeige, setZeige] = useState<"aktiv" | "inaktiv" | "alle">("aktiv");
  const [suche, setSuche] = useState("");
  const [neu, setNeu] = useState({ name: "", aliase: "", razina: "C" });
  // 72-09: izmjene odgovora (šifra → upis) – spremaju se zajedno; ostaju i kad se popis iznova učita (npr. nakon „Isključi“)
  const [entwurf, setEntwurf] = useState<Record<string, Werte>>({});

  const laden = useCallback(() => {
    rpc<Frage>("admin_ed_frage", { p_zielgruppe: zg.id, p_edition: edition, p_code: code })
      .then((x) => {
        setD(x);
        setForm({ frage: x.frage ?? "", grenzen: x.grenzen ?? "", geltung: x.geltung ?? "", art: x.art ?? "", freigabe: x.freigabe, razina: x.razina ?? "" });
      })
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, [zg.id, edition, code]);
  useEffect(() => laden(), [laden]);

  async function tun(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setMeldung({ text: await f() });
      laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const frageSpeichern = () =>
    tun(async () => {
      await rpc("admin_ed_frage_speichern", {
        p_zielgruppe: zg.id, p_edition: edition, p_code: code, p_frage: form.frage, p_grenzen: form.grenzen,
        p_geltung: form.geltung, p_art: form.art, p_freigabe: form.freigabe, p_razina: form.razina || null,
      });
      return t("admin.ed_gespeichert");
    });
  const neuAnlegen = () =>
    tun(async () => {
      const pv = RAZINE.find(([r]) => r === neu.razina)?.[1] ?? 2000;
      const c = await rpc<string>("admin_ed_antwort_neu", {
        p_zielgruppe: zg.id, p_edition: edition, p_frage_code: code, p_name: neu.name, p_aliase: aliasListe(neu.aliase), p_pv: pv, p_quelle: "claude",
      });
      setNeu({ name: "", aliase: "", razina: neu.razina });
      return t("admin.ed_neu_ok", { code: c });
    });

  // upozorenja: isti naziv/alias kod dva aktivna odgovora
  const duplikate = useMemo(() => {
    const gesehen = new Map<string, string>();
    const dup = new Set<string>();
    for (const a of d?.antworten ?? []) {
      if (!a.aktiv) continue;
      for (const n of [a.name ?? "", ...a.aliase]) {
        const k = n.trim().toLowerCase();
        if (!k) continue;
        const prije = gesehen.get(k);
        if (prije && prije !== a.code) (dup.add(prije), dup.add(a.code));
        else gesehen.set(k, a.code);
      }
    }
    return dup;
  }, [d]);

  // 72-09: promijenjeni odgovori (upis različit od stanja u bazi)
  const geaendert = (d?.antworten ?? []).filter((a) => a.aktiv && entwurf[a.code] && !gleich(entwurf[a.code], werteVon(a)));
  const alleSpeichern = () =>
    tun(async () => {
      const liste = geaendert;
      const prazan = liste.find((a) => !entwurf[a.code].name.trim());
      if (prazan) throw new Error(t("admin.ed_naziv_prazan", { code: prazan.code }));
      for (const a of liste) {
        const w = entwurf[a.code];
        const alt = werteVon(a);
        const pv = w.pv.trim() === "" ? null : Math.max(0, Math.round(Number(w.pv) || 0));
        if (w.name !== alt.name || w.aliase !== alt.aliase || w.pv !== alt.pv)
          await rpc("admin_ed_antwort_speichern", {
            p_zielgruppe: zg.id, p_edition: edition, p_code: a.code, p_name: w.name, p_aliase: aliasListe(w.aliase), p_pv: pv,
            p_quelle: w.pv !== alt.pv ? "claude" : a.quelle,
          });
        // 92-08: ručna izmjena razlikovnih riječi (kurz_rucno – generator je više ne dira)
        if (w.kurz !== alt.kurz) await rpc("admin_ed_antwort_kurz", { p_zielgruppe: zg.id, p_edition: edition, p_code: a.code, p_kurz: aliasListe(w.kurz) });
        setEntwurf((alt) => {
          const rest = { ...alt };
          delete rest[a.code];
          return rest;
        });
      }
      return t("admin.ed_gespeichert_n", { n: fmtZahl(liste.length) });
    });

  if (!d) return <section className="a-karte">{meldung ? <p className="a-meldung">{meldung.text}</p> : <p className="a-leise">{t("allgemein.laedt")}</p>}</section>;

  const aktivN = d.antworten.filter((a) => a.aktiv).length;
  const ohnePv = d.antworten.filter((a) => a.aktiv && (a.pv == null || a.pv <= 1)).length;
  const q = suche.trim().toLowerCase();
  const liste = d.antworten.filter(
    (a) => (zeige === "alle" || (zeige === "aktiv") === a.aktiv) && (!q || a.code.includes(q) || (a.name ?? "").toLowerCase().includes(q) || a.aliase.some((x) => x.toLowerCase().includes(q))),
  );

  return (
    <>
      <section className="a-karte a-stapel">
        <div className="a-nav-zeile">
          <button type="button" className="a-knopf klein" onClick={zurueck}>
            {t("admin.ed_natrag")}
          </button>
          <span className="a-leise a-klein">
            {t("admin.ed_kopf", { code: d.code, zg: d.zielgruppe, edition: d.edition, gruppe: `${d.gruppe} ${gruppeName(d.gruppe)}`, kat: d.kat_id })}
          </span>
        </div>
        <div className="a-kacheln a-kacheln-3">
          <div className="a-kachel">
            <span className="a-leise">{t("admin.ed_odgovori")}</span>
            <b className={aktivN < 25 ? "a-warn" : undefined}>{fmtZahl(aktivN)}</b>
            <span className="a-leise">{t("admin.ed_kachel_iskljuceno", { n: fmtZahl(d.antworten.length - aktivN) })}</span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.ed_bez_pv")}</span>
            <b className={ohnePv ? "a-warn" : undefined}>{fmtZahl(ohnePv)}</b>
            <span className="a-leise">{t("admin.ed_kachel_dupli", { n: fmtZahl(duplikate.size) })}</span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.ed_tezina")}</span>
            <b>{d.stufe ? t(`admin.ed_stufe_${d.stufe}` as Parameters<typeof t>[0]) : "–"}</b>
            <span className="a-leise">{d.freigabe ? t("admin.ed_st_freigabe") : t("admin.ed_st_ohne_freigabe")}</span>
          </div>
        </div>

        <label className="a-ki-feld">
          <span className="a-leise a-klein">{t("admin.ed_pitanje_jezik", { sprache: d.sprache })}</span>
          <textarea value={form.frage} onChange={(e) => setForm({ ...form, frage: e.target.value })} rows={2} />
        </label>
        <label className="a-ki-feld">
          <span className="a-leise a-klein">{t("admin.ed_granice")}</span>
          <textarea value={form.grenzen} onChange={(e) => setForm({ ...form, grenzen: e.target.value })} rows={2} />
        </label>
        <div className="a-filter">
          <label>
            <span>{t("admin.ed_k1")}</span>
            <input value={form.geltung} onChange={(e) => setForm({ ...form, geltung: e.target.value })} placeholder="welt · kontinent:EU · region:DACH · land:DE" />
          </label>
          <label>
            <span>{t("admin.ed_k2")}</span>
            <select value={form.art} onChange={(e) => setForm({ ...form, art: e.target.value })}>
              <option value="">–</option>
              <option value="universal">{t("admin.ed_k2_universal")}</option>
              <option value="lokal">{t("admin.ed_k2_lokal")}</option>
            </select>
          </label>
          <label>
            <span>
              {t("admin.ed_ebene")} <Tipp text={t("admin.ed_ebene_info")} label={t("tipp.was_ist", { name: t("admin.ed_ebene") })} />
            </span>
            <select value={form.razina} onChange={(e) => setForm({ ...form, razina: e.target.value })}>
              {!form.razina && <option value="">–</option>}
              {[...new Set([...razine, ...(form.razina ? [form.razina] : [])])].map((r) => (
                <option key={r} value={r}>
                  {ebeneText(r)}
                </option>
              ))}
            </select>
          </label>
          <label className="a-zeile">
            <input type="checkbox" checked={form.freigabe} onChange={(e) => setForm({ ...form, freigabe: e.target.checked })} /> {t("admin.ed_odobreno_lang")}
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft || !form.frage.trim()} onClick={frageSpeichern}>
              {t("admin.ed_spremi")}
            </button>
          </div>
        </div>
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      </section>

      <EditorKi
        zg={zg}
        edition={edition}
        code={code}
        frage={form.frage}
        grenzen={form.grenzen}
        antworten={d.antworten}
        laeuft={laeuft}
        setLaeuft={setLaeuft}
        fertig={(text, fehler) => (setMeldung({ text, fehler }), laden(), window.scrollTo({ top: 0, behavior: "smooth" }))}
      />

      <section className="a-karte a-stapel">
        <h3 className="a-zwischentitel">{t("admin.ed_odgovori")}</h3>
        <div className="a-filter">
          <label className="a-sp-feld">
            <span>{t("admin.ed_novi")}</span>
            <input value={neu.name} onChange={(e) => setNeu({ ...neu, name: e.target.value })} placeholder={t("admin.ed_naziv")} />
          </label>
          <label className="a-sp-feld">
            <span>{t("admin.ed_aliasi")}</span>
            <input value={neu.aliase} onChange={(e) => setNeu({ ...neu, aliase: e.target.value })} placeholder={t("admin.ed_aliasi_ph")} />
          </label>
          <label>
            <span>{t("admin.ed_razina")}</span>
            <select value={neu.razina} onChange={(e) => setNeu({ ...neu, razina: e.target.value })}>
              {RAZINE.map(([r, w]) => (
                <option key={r} value={r}>
                  {r} · {fmtZahl(w)}
                </option>
              ))}
            </select>
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft || !neu.name.trim()} onClick={neuAnlegen}>
              {t("admin.ed_dodaj")}
            </button>
          </div>
        </div>
        <p className="a-leise a-klein">{t("admin.ed_razine_info")}</p>

        <div className="a-filter">
          <label>
            <span>{t("admin.ed_prikaz")}</span>
            <select value={zeige} onChange={(e) => setZeige(e.target.value as typeof zeige)}>
              <option value="aktiv">{t("admin.ed_z_aktiv")}</option>
              <option value="inaktiv">{t("admin.ed_z_inaktiv")}</option>
              <option value="alle">{t("admin.ed_z_alle")}</option>
            </select>
          </label>
          <label className="a-sp-feld">
            <span>{t("admin.ed_trazi")}</span>
            <input value={suche} onChange={(e) => setSuche(e.target.value)} />
          </label>
        </div>
        {/* 72-09: jedan gumb za sve izmjene odgovora (prije „Spremi“ u svakom retku) */}
        {geaendert.length > 0 && (
          <div className="a-werkzeuge a-ed-skupno">
            <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={alleSpeichern}>
              {t("admin.ed_spremi_izmjene", { n: fmtZahl(geaendert.length) })}
            </button>
            <button type="button" className="a-link-knopf" disabled={laeuft} onClick={() => setEntwurf({})}>
              {t("admin.ed_sk_ponisti")}
            </button>
          </div>
        )}
        <div className="a-tab-scroll">
          <table className="a-tab a-links a-ed-tab">
            <thead>
              <tr>
                <th>{t("admin.ed_sifra")}</th>
                <th>{t("admin.ed_naziv")}</th>
                <th>{t("admin.ed_aliasi")}</th>
                <th>
                  {t("admin.ed_kurz")} <Tipp text={t("admin.ed_kurz_tipp")} label={t("tipp.was_ist", { name: t("admin.ed_kurz") })} />
                </th>
                <th>{t("admin.ed_razina")}</th>
                <th>{t("admin.ed_pv")}</th>
                <th>{t("admin.ed_izvor")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {liste.map((a) => (
                <AntwortZeile
                  key={a.code}
                  a={a}
                  w={entwurf[a.code] ?? werteVon(a)}
                  setW={(w) => setEntwurf((alt) => ({ ...alt, [a.code]: w }))}
                  zg={zg.id}
                  edition={edition}
                  dupli={duplikate.has(a.code)}
                  laeuft={laeuft}
                  tun={tun}
                />
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </>
  );
}

type Werte = { name: string; aliase: string; pv: string; kurz: string };
const werteVon = (a: Antwort): Werte => ({
  name: a.name ?? "", aliase: a.aliase.join(ALIAS_TRENN + " "), pv: a.pv == null ? "" : String(a.pv), kurz: (a.kurz ?? []).join(ALIAS_TRENN + " "),
});
const gleich = (x: Werte, y: Werte) => x.name === y.name && x.aliase === y.aliase && x.pv === y.pv && x.kurz === y.kurz;

function AntwortZeile({
  a, w, setW, zg, edition, dupli, laeuft, tun,
}: { a: Antwort; w: Werte; setW: (w: Werte) => void; zg: string; edition: string; dupli: boolean; laeuft: boolean; tun: (f: () => Promise<string>) => void }) {
  const geaendert = a.aktiv && !gleich(w, werteVon(a));
  const umschalten = () =>
    tun(async () => {
      await rpc("admin_ed_antwort_aktiv", { p_zielgruppe: zg, p_edition: edition, p_code: a.code, p_aktiv: !a.aktiv });
      return t(a.aktiv ? "admin.ed_iskljuceno_kod" : "admin.ed_ukljuceno_kod", { code: a.code });
    });
  return (
    <tr className={[!a.aktiv ? "storniert" : dupli ? "a-zeile-fehler" : "", geaendert ? "a-ed-geaendert" : ""].join(" ").trim() || undefined}>
      <td>
        {a.code.slice(-3)}
        {a.neu === "editor" || a.neu === "ed02" ? <span className="a-ki-marke">{t("admin.ed_novo")}</span> : null}
      </td>
      <td>
        <input value={w.name} disabled={!a.aktiv} onChange={(e) => setW({ ...w, name: e.target.value })} aria-label={t("admin.ed_naziv")} placeholder={t("admin.ed_naziv")} />
      </td>
      <td>
        <input value={w.aliase} disabled={!a.aktiv} onChange={(e) => setW({ ...w, aliase: e.target.value })} aria-label={t("admin.ed_aliasi")} placeholder={t("admin.ed_aliasi")} />
      </td>
      <td data-label={t("admin.ed_kurz")}>
        {/* 92-08: razlikovne riječi; ✋ = ručno (generator ne dira), ↺ vraća generatoru */}
        <input value={w.kurz} disabled={!a.aktiv} onChange={(e) => setW({ ...w, kurz: e.target.value })} aria-label={t("admin.ed_kurz")} placeholder={a.kurz == null ? t("admin.ed_kurz_auto") : ""} />
        {a.kurz_rucno && (
          <>
            {" "}
            <span title={t("admin.ed_kurz_rucno")}>✋</span>{" "}
            <button type="button" className="a-link-knopf" disabled={laeuft} title={t("admin.ed_kurz_vrati")} aria-label={t("admin.ed_kurz_vrati")}
              onClick={() =>
                tun(async () => {
                  await rpc("admin_ed_antwort_kurz", { p_zielgruppe: zg, p_edition: edition, p_code: a.code, p_kurz: null });
                  return t("admin.ed_kurz_vraceno", { code: a.code });
                })
              }>
              ↺
            </button>
          </>
        )}
      </td>
      <td data-label={t("admin.ed_razina")}>
        <select value={razinaVon(w.pv === "" ? null : Number(w.pv))} disabled={!a.aktiv} onChange={(e) => e.target.value && setW({ ...w, pv: String(RAZINE.find(([r]) => r === e.target.value)?.[1]) })}>
          <option value="">–</option>
          {RAZINE.map(([r]) => (
            <option key={r} value={r}>
              {r}
            </option>
          ))}
        </select>
      </td>
      <td data-label={t("admin.ed_pv")}>
        <input className="a-schmal" inputMode="numeric" value={w.pv} disabled={!a.aktiv} onChange={(e) => setW({ ...w, pv: e.target.value.replace(/\D/g, "") })} />
      </td>
      <td className="a-leise" data-label={t("admin.ed_izvor")}>{a.quelle ?? "–"}</td>
      <td>
        <button type="button" className="a-knopf klein" disabled={laeuft} onClick={umschalten}>
          {a.aktiv ? t("admin.ed_iskljuci") : t("admin.ed_ukljuci")}
        </button>
      </td>
    </tr>
  );
}
