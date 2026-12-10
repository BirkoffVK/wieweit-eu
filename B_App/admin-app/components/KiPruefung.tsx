"use client";
// Sprint 45-01b2 (odluka Kresimira 29. 11. 2026): KI-provjera je OSNOVA moderacije – poluautomatski, bez API-ja. Tijek (45-01b6, Kresimir 29. 11.):
// 1. klik na paket (po igri: Fragen 1–2 … 7–8) SLOŽI prompt (najviše LLM_MAX upisa) u vidljivo polje;
// (45-P3: brojevi paketa iz admin_ki_pakete, redci kliknutog paketa iz admin_ki_paket – cijeli red za pregled se ne povlači)
// 2. tek gumb „Prompt kopieren“ ispod polja kopira u međuspremnik → zalijepiti u KI; 3. odgovor KI-ja u JEDNO polje → „Anwenden“ (admin_vorschlaege).
// Nakon „Anwenden“ brojevi se osvježe i polje s promptom se isprazni – ponovni klik na paket složi sljedeći prompt.
// Sigurne odluke (alias, falsch, heute, neu = dauerhaft) baza primjenjuje odmah; nesigurno ostaje u „Für dich“. Svaki jezik (igra) posebno.
// 65-04b2: upisi po jeziku upisa – blok po pitanju i jeziku, popis odgovora na jeziku upisa sa šiframa (KI za alias vraća šifru); filtar jezika iz Antworten.
import { useCallback, useEffect, useMemo, useState } from "react";
import { rpc, type AdminIch } from "@/lib/admin";
import { LLM_GRENZE, LLM_MAX, LLM_MIN, antwortLesen, paketFragen, paketTitel, paketeBauen, type Frage, type KiZeile, type Liga, type Paket } from "@/lib/antworten";
import { Tipp } from "./Tipp";
import { spracheLaden, sprachName, t, tIn } from "@web/lib/texte";

const ANZAHL_SPEICHER = "wieweit-admin:ki_anzahl";
const ZU_SPEICHER = "wieweit-admin:ki_zu"; // 72-10
const KI_TEIL = 20; // redaka odgovora KI-ja po pozivu baze (45-01b2: 150 odjednom prekoračilo vrijeme baze)

type Props = {
  spiel: string;
  ich: AdminIch;
  ligen: Liga[] | null;
  sprache: string; // 65-04b2: jezik upisa ("" = svi)
  fragenLaden: (z: { id: number }) => Promise<Frage>;
  nachher: () => void;
  preracunen: (n: number) => Promise<string>;
  offenNeu: () => void;
};

export default function KiPruefung({ spiel, ich, ligen, sprache, fragenLaden, nachher, preracunen, offenNeu }: Props) {
  // jedan jezik po krugu: s više igara treba izabrati igru u zaglavlju
  const igra = spiel ? ich.spiele.find((s) => s.id === spiel) : ich.spiele.length === 1 ? ich.spiele[0] : undefined;
  // paketi te igre
  const pakete = useMemo(() => (igra && ligen ? paketeBauen(ligen.filter((l) => l.haupt === igra.id)) : []), [igra, ligen]);
  const [offen, setOffen] = useState<Map<string, number> | null>(null); // paket → broj otvorenih bez KI-prijedloga
  const [zu, setZu] = useState(() => {
    try {
      return localStorage.getItem(ZU_SPEICHER) === "1";
    } catch {
      return false;
    }
  });
  const zuSetzen = (x: boolean) => {
    setZu(x);
    try {
      localStorage.setItem(ZU_SPEICHER, x ? "1" : "0");
    } catch {}
  };
  const [prompt, setPrompt] = useState<{ key: string; titel: string; text: string } | null>(null);
  const [erstellt, setErstellt] = useState(""); // ključ paketa čiji se prompt upravo slaže
  const [antwort, setAntwort] = useState("");
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  // koliko upisa ide u jedan prompt (Kresimir 29. 11. 2026): bira admin, pamti se u pregledniku; zadano LLM_MAX
  const [proPrompt, setProPrompt] = useState(LLM_MAX);
  useEffect(() => {
    try {
      const v = Number(localStorage.getItem(ANZAHL_SPEICHER));
      if (v >= LLM_MIN && v <= LLM_GRENZE) setProPrompt(v);
    } catch {}
  }, []);
  const anzahl = Math.min(LLM_GRENZE, Math.max(LLM_MIN, Math.round(proPrompt) || LLM_MAX));
  const anzahlSetzen = (v: number) => {
    setProPrompt(v);
    try {
      if (v >= LLM_MIN && v <= LLM_GRENZE) localStorage.setItem(ANZAHL_SPEICHER, String(Math.round(v)));
    } catch {}
  };

  const laden = useCallback(async () => {
    if (!igra || !pakete.length) return setOffen(null);
    // 45-P3: samo brojevi po ligi i pitanju (admin_ki_pakete) – ne cijeli red za pregled
    const d = await rpc<{ spiel: string; pos: number; n: number }[]>("admin_ki_pakete", { p_spiel: igra.id, p_sprache: sprache || null });
    const m = new Map(pakete.map((x) => [x.key, 0]));
    for (const r of d) {
      const x = pakete.find((y) => y.liga.id === r.spiel && r.pos >= y.von && r.pos <= y.bis);
      if (x) m.set(x.key, (m.get(x.key) ?? 0) + r.n);
    }
    setOffen(m);
  }, [igra, pakete, sprache]);
  useEffect(() => {
    laden().catch((e) => setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true }));
  }, [laden]);
  // 65-04b2: drugi jezik upisa = drugi upisi – složeni prompt više ne vrijedi
  useEffect(() => setPrompt(null), [sprache]);

  // prompt ide KI-ju, ne adminu: U POTPUNOSTI na jeziku igre (upute, natpisi, datum, naziv jezika) – nikad na jeziku sučelja (odluka Kresimira 29. 11. 2026)
  async function promptBauen(zeilen: KiZeile[], sp: string): Promise<string> {
    const proFrage = new Map<string, { r: KiZeile; upisi: KiZeile[] }>();
    for (const r of zeilen) {
      const k = `${r.daily_offer_id}|${r.question_id}|${r.sprache ?? ""}`;
      if (!proFrage.has(k)) proFrage.set(k, { r, upisi: [] });
      proFrage.get(k)!.upisi.push(r);
    }
    await spracheLaden(sp);
    // naziv jezika upisa na jeziku igre (npr. „Kroatisch“)
    const sprachIn = (x: string) => {
      try {
        return new Intl.DisplayNames([sp], { type: "language" }).of(x) ?? x;
      } catch {
        return x;
      }
    };
    const datum = (d: string) => new Intl.DateTimeFormat(sp, { weekday: "short", day: "2-digit", month: "2-digit", timeZone: "UTC" }).format(new Date(`${d}T12:00:00Z`));
    // pitanja paketa učitavaju se usporedno (ne jedno po jedno)
    const bloecke = await Promise.all(
      [...proFrage.values()].map(async ({ r, upisi }) => {
        const f = await fragenLaden(r).catch((): Frage => ({ frage: r.question_id, antworten: [] }));
        return [
          tIn(sp, "admin.p_frage", { id: r.question_id, datum: datum(r.game_date), frage: f.frage || r.question_id }),
          f.grenzen ? tIn(sp, "admin.p_grenzen", { grenzen: f.grenzen }) : null,
          r.sprache ? tIn(sp, "admin.p_sprache", { sprache: sprachIn(r.sprache) }) : null,
          // 65-04b2: „Code: Name“ – KI za alias vraća šifru
          f.liste
            ? tIn(sp, "admin.p_liste_kod", { n: f.liste.length, liste: f.liste.map((a) => (a.k ? `${a.k}: ${a.n}` : a.n)).join("; ") })
            : tIn(sp, "admin.p_liste", { n: (f.antworten || []).length, liste: (f.antworten || []).join("; ") }),
          tIn(sp, "admin.p_eingaben"),
          ...upisi.map((u) => {
            const v = (u.varianten || []).filter((w) => w !== u.sample);
            return `${u.id}|${u.sample}${v.length ? ` (${tIn(sp, "admin.auch", { liste: v.join(", ") })})` : ""} – ${tIn(sp, "admin.p_spieler", { n: u.spieler })}`;
          }),
        ]
          .filter(Boolean)
          .join("\n");
      }),
    );
    // upute iz datoteke jezika igre (format ID|art|… i riječi alias/neu/heute/falsch/sicher – ne mijenjati u prijevodu)
    return [...tIn(sp, "admin.llm_prompt_sprache", { spiel: sprachName(sp) }) /* 65-04a: razlog = kod; 65-04b2: jezik upisa, alias = šifra */.split("\n"), ...bloecke.flatMap((b) => [b, ""])].join("\n");
  }

  // korak 1: klik na paket složi prompt u polje (najprije upisi s najviše igrača)
  async function erstellen(x: Paket) {
    if (!igra) return;
    const alle = offen?.get(x.key) ?? 0;
    if (!alle) return setMeldung({ text: t("admin.nichts_offen", { gruppe: paketTitel(x) }) });
    setErstellt(x.key);
    setMeldung(null);
    try {
      // 45-P3: baza vraća samo retke ovog paketa (najviše `anzahl`, najprije s najviše igrača)
      const zeilen = await rpc<KiZeile[]>("admin_ki_paket", { p_liga: x.liga.id, p_von: x.von, p_bis: x.bis, p_limit: anzahl, p_sprache: sprache || null });
      if (!zeilen.length) {
        await laden();
        return setMeldung({ text: t("admin.nichts_offen", { gruppe: paketTitel(x) }) });
      }
      const text = await promptBauen(zeilen, igra.sprache);
      const rest = alle > zeilen.length ? t("admin.prompt_rest", { n: alle - zeilen.length }) : "";
      setPrompt({ key: x.key, titel: t("admin.app_ki_prompt_titel", { gruppe: paketTitel(x), n: zeilen.length, rest }), text });
    } catch (e) {
      setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
    } finally {
      setErstellt("");
    }
  }

  // korak 2: kopiranje izravno na klik gumba (preglednik to dopušta); polje se ne označava samo (Edge bi otvorio Copilot)
  async function kopieren() {
    if (!prompt) return;
    try {
      await navigator.clipboard.writeText(prompt.text);
      setMeldung({ text: t("admin.app_ki_kopiert") });
    } catch {
      setMeldung({ text: t("admin.app_ki_kopieren_fehler"), fehler: true });
    }
  }

  // korak 3: odgovor KI-ja ide u bazu u dijelovima (KI_TEIL redaka po pozivu): svaki dio je zasebna transakcija – nema prekoračenja
  // vremena baze, a što je primijenjeno, ostaje i ako kasniji dio ne uspije.
  async function anwenden() {
    const vorschlaege = antwortLesen(antwort);
    if (!vorschlaege.length) return setMeldung({ text: t("admin.keine_zeilen", { gruppe: t("admin.app_ki_titel") }), fehler: true });
    setLaeuft(true);
    const summe = { angewendet: 0, fuer_dich: 0, preracun: 0, fehler: [] as { id: string; grund: string }[] };
    let abbruch = "";
    for (let i = 0; i < vorschlaege.length; i += KI_TEIL) {
      setMeldung({ text: t("admin.app_ki_laeuft", { i: Math.min(i + KI_TEIL, vorschlaege.length), n: vorschlaege.length }) });
      try {
        const d = await rpc<{ angewendet: number; fuer_dich: number; fehler?: { id: string; grund: string }[]; preracun?: number }>("admin_vorschlaege", {
          p: vorschlaege.slice(i, i + KI_TEIL),
        });
        summe.angewendet += d.angewendet;
        summe.fuer_dich += d.fuer_dich;
        summe.preracun += d.preracun ?? 0;
        summe.fehler.push(...(d.fehler ?? []));
      } catch (e) {
        abbruch = t("admin.app_ki_abbruch", { i: i + 1, grund: e instanceof Error ? e.message : String(e) });
        break;
      }
    }
    let text = t("admin.app_ki_angewendet", { n: summe.angewendet, dich: summe.fuer_dich });
    if (summe.fehler.length)
      text += `, ${t("admin.uebersprungen", { n: summe.fehler.length })} (${summe.fehler.slice(0, 3).map((e) => `${e.id}: ${e.grund}`).join("; ")}${summe.fehler.length > 3 ? " …" : ""})`;
    text += ".";
    if (abbruch) text += ` ${abbruch}`;
    try {
      if (summe.preracun > 0) text += ` ${await preracunen(summe.preracun)}`;
      // bez prekida: oba polja se prazne, brojevi se osvježe – sljedeći klik na paket složi sljedeći prompt;
      // s prekidom odgovor ostaje (ponovno „Anwenden“ preskače već odlučene – „schon entschieden“)
      if (!abbruch) {
        setAntwort("");
        setPrompt(null);
      }
      setMeldung({ text: abbruch ? text : `${text} ${t("admin.app_ki_weiter")}`, fehler: !!abbruch });
      await laden();
      nachher();
      offenNeu();
    } catch (e) {
      setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // 72-10 (odluka Kresimira 8. 12. 2026): blok ostaje na vrhu, ali se može sklopiti u jedan redak (stanje u pregledniku)
  const offenSumme = offen ? [...offen.values()].reduce((a, b) => a + b, 0) : null;
  return (
    <section className={zu ? "a-karte a-ki a-ki-zu" : "a-karte a-ki"} aria-labelledby="a-h-ki">
      <h2 id="a-h-ki">
        {t("admin.app_ki_titel")}
        {igra ? <span className="a-leise a-klein a-ki-sprache">· {sprachName(igra.sprache)}</span> : null}
        <Tipp text={t("admin.app_tipp_ki")} label={t("tipp.was_ist", { name: t("admin.app_ki_titel") })} />
        <span className="a-luecke" />
        {zu && offenSumme != null && <span className="a-leise a-klein">{t("admin.n_offen", { n: offenSumme })}</span>}
        <button type="button" className="a-link-knopf a-klein" aria-expanded={!zu} onClick={() => zuSetzen(!zu)}>
          {zu ? t("admin.app_ki_aufklappen") : t("admin.app_ki_zuklappen")}
        </button>
      </h2>
      {zu ? null : !igra ? (
        <p className="a-leise">{t("admin.app_ki_spiel_waehlen")}</p>
      ) : (
        <>
          <p className="a-leise a-klein">{t("admin.app_ki_schritte", { n: anzahl })}</p>
          <label className="a-ki-anzahl">
            <span className="a-leise a-klein">{t("admin.app_ki_anzahl")}</span>
            <input
              type="number"
              inputMode="numeric"
              min={LLM_MIN}
              max={LLM_GRENZE}
              step={10}
              value={proPrompt || ""}
              onChange={(e) => anzahlSetzen(Number(e.target.value))}
              onBlur={() => setProPrompt(anzahl)}
            />
            <span className="a-leise a-klein">{t("admin.app_ki_anzahl_bereich", { von: LLM_MIN, bis: LLM_GRENZE })}</span>
          </label>
          {/* po igri jedan red: 4 paketa (po 2 pitanja) */}
          {ligen?.filter((l) => l.haupt === igra.id).map((l) => (
            <div key={l.id} className="a-liga-pakete">
              <span className="a-liga-name">{l.name}</span>
              <div className="a-pakete">
                {pakete
                  .filter((x) => x.liga.id === l.id)
                  .map((x) => {
                    const n = offen?.get(x.key) ?? 0;
                    return (
                      <button
                        key={x.key}
                        type="button"
                        className={prompt?.key === x.key ? "a-paket aktiv" : "a-paket"}
                        aria-pressed={prompt?.key === x.key}
                        disabled={!offen || !n || !!erstellt || laeuft}
                        onClick={() => erstellen(x)}
                        title={t("admin.app_ki_erstellen")}
                      >
                        <b>{paketFragen(x)}</b>
                        <span className="a-leise a-klein">{erstellt === x.key ? t("allgemein.laedt") : offen ? (n ? t("admin.n_offen", { n }) : t("admin.leer_ok")) : "…"}</span>
                      </button>
                    );
                  })}
              </div>
            </div>
          ))}

          {prompt && (
            <>
              <label className="a-ki-feld">
                <span className="a-leise a-klein">{prompt.titel}</span>
                <textarea className="a-ki-roh" readOnly value={prompt.text} rows={8} />
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" onClick={kopieren}>
                  {t("admin.prompt_kopieren")}
                </button>
              </div>
            </>
          )}

          <label className="a-ki-feld">
            <span className="a-leise a-klein">{t("admin.llm_antwort_platzhalter")}</span>
            <textarea value={antwort} onChange={(e) => setAntwort(e.target.value)} rows={5} />
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft || !antwort.trim()} onClick={anwenden}>
              {t("admin.anwenden")}
            </button>
          </div>
        </>
      )}
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}
    </section>
  );
}
