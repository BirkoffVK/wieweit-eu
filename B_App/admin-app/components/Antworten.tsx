"use client";
// Sprint 45-01b (maketa „Antworten“, odobrena 29. 11. 2026) + 45-01b2 (odluka Kresimira 29. 11.: KI je osnova):
// na vrhu KI-provjera (KiPruefung), ispod „Für dich“ – ručni pregled, JEDAN odgovor po kartici (ono što KI nije sigurno odlučio).
// Odluke kao u starom adminu (admin_decide: heute / dauerhaft / alias / falsch / pending = zurück), preračun odmah (fahrt → preracun).
// 65-04b2: moderacija po jeziku upisa – oznaka i filtar jezika, pitanje i popis na jeziku upisa, alias po šifri odgovora.
// Tipkovnica na računalu: 1–4 odluka, ← / → prethodni / sljedeći, Strg+Z poništi zadnju odluku. Poslije odluke „… · Rückgängig“.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { STATUS, VORSCHLAG, ligaName, ligenBauen, tag, zeit, type Art, type Eintrag, type Frage, type Liga, type Zeile } from "@/lib/antworten";
import { modulFuer } from "@web/lib/erkennen";
import { Gruppe } from "./Gruppe";
import KiPruefung from "./KiPruefung";
import { Tipp } from "./Tipp";
import { aktuelleZone, sprachName, t, textDa, tn, type TextKey } from "@web/lib/texte";

// „slično na popisu“: normalizacija kao u igri – 65-03d: modul jezika upisa (lib/erkennen) – + udaljenost uređivanja
function abstand(a: string, b: string): number {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++)
    for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
  return d[a.length][b.length];
}
function aehnlich(eingabe: string, liste: string[], sprache?: string): string[] {
  const norm = modulFuer(sprache ?? null).normalisieren;
  const e = norm(eingabe);
  return liste
    .map((n) => ({ n, d: abstand(e, norm(n)), teil: norm(n).includes(e) || e.includes(norm(n)) }))
    .filter((x) => x.teil || x.d <= Math.max(2, Math.floor(e.length / 4)))
    .sort((a, b) => a.d - b.d)
    .slice(0, 3)
    .map((x) => x.n);
}

// zadano „ab“: jučer po zoni izabrane igre (GGGG-MM-DD, kao u starom adminu)
const gesternIso = () => new Intl.DateTimeFormat("sv-SE", { timeZone: aktuelleZone() }).format(Date.now() - 86_400_000);

// 65-04a: razlozi odbijanja (isti popis kao moderation_grund_ok u bazi)
const GRUENDE_FALSCH = ["passt_nicht", "grenzen", "sachlich_falsch", "zu_allgemein", "unvollstaendig", "kein_begriff", "unangemessen"];

export default function Antworten() {
  const { spiel, ich, offenNeu, offen: offenGesamt } = useAdmin(); // 72-10: offen = značka u izborniku (sve otvoreno)
  const [status, setStatus] = useState<string>("pending");
  // 73-09: s „Danas“ (značka = sve otvoreno) dolazi se s ?alle=1 – bez datumskog filtra, da broj i popis budu isti
  const [ab, setAb] = useState<string>(() => (typeof window !== "undefined" && new URLSearchParams(window.location.search).has("alle") ? "" : gesternIso()));
  const [liga, setLiga] = useState(""); // "" = sve lige izabrane igre
  useEffect(() => setLiga(""), [spiel]);
  const [sprache, setSprache] = useState(""); // 65-04b2: jezik upisa ("" = svi)
  const [sprachen, setSprachen] = useState<string[]>([]); // jezici upisa u učitanom redu
  const [liste, setListe] = useState<Zeile[] | null>(null);
  const [i, setI] = useState(0);
  const [fragen, setFragen] = useState<Record<string, Frage>>({});
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean; undo?: { r: Zeile; index: number } } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [filterOffen, setFilterOffen] = useState(false);
  const [aliasOffen, setAliasOffen] = useState(false);
  const [grund, setGrund] = useState("passt_nicht"); // 65-04a
  const [name, setName] = useState("");
  // igre (public.spiele)
  const [ligen, setLigen] = useState<Liga[] | null>(null);
  useEffect(() => {
    // 45 (30. 11. 2026): preko funkcije – izravno čitanje tablice daje samo lige aktivne u igri, a prijave postoje i za ostale
    rpc<{ id: string; name: string; art: string; haupt: string | null }[]>("admin_ligen")
      .then((data) => setLigen(ligenBauen(data ?? [])))
      .catch((e) => setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true }));
  }, []);

  const laden = useCallback(async () => {
    try {
      // „Von KI entschieden“ (45-01b2) = riješeno putem KI-ja – za pregled i „zurück“
      const roh = await rpc<Zeile[]>("admin_queue", { p_status: status === "llm" ? "erledigt" : status || null, p_from: ab || null, p_limit: 300, p_spiel: spiel || null });
      const d = roh.filter((x) => (status !== "llm" || x.decided_via === "llm") && (!liga || x.spiel === liga) && (!sprache || x.sprache === sprache));
      setSprachen([...new Set(roh.map((x) => x.sprache).filter((x): x is string => !!x))].sort());
      setListe(d);
      setI((x) => Math.min(x, Math.max(d.length - 1, 0)));
    } catch (e) {
      setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
    }
  }, [status, ab, spiel, liga, sprache]);
  useEffect(() => {
    setListe(null);
    setI(0);
    laden();
  }, [laden]);

  // nakon odluke na zadnjoj kartici kazaljka ostaje unutar popisa
  useEffect(() => {
    if (liste && liste.length && i >= liste.length) setI(liste.length - 1);
  }, [liste, i]);
  const r = liste?.[i] ?? null;
  const fk = r ? `${r.daily_offer_id}|${r.question_id}|${r.sprache ?? ""}` : ""; // 65-04b2: popis ovisi o jeziku upisa
  const f = r ? fragen[fk] : undefined;
  useEffect(() => {
    if (!r || fragen[fk]) return;
    rpc<Frage>("admin_frage", { p_review: r.id })
      .then((x) => setFragen((alt) => ({ ...alt, [fk]: x })))
      .catch((e) => setFragen((alt) => ({ ...alt, [fk]: { frage: r.question_id, antworten: [], fehler: e instanceof Error ? e.message : String(e) } })));
  }, [r, fk, fragen]);
  // ime odgovora (za Heute gültig / Dauerhaft): odluka, prijedlog „neu“ / „heute“ ili upis
  useEffect(() => {
    if (r) setName(r.canonical || (r.status === "pending" && (r.vorschlag === "neu" || r.vorschlag === "heute") && r.vorschlag_antwort) || r.sample);
    setAliasOffen(false);
    // 65-04a: razlog odbijanja – prijedlog KI-ja ako je valjan kod, inače „passt_nicht“
    setGrund(r?.vorschlag === "falsch" && r.vorschlag_grund && GRUENDE_FALSCH.includes(r.vorschlag_grund) ? r.vorschlag_grund : "passt_nicht");
  }, [r]);

  const antworten = useMemo(() => f?.antworten ?? [], [f]);
  const eintraege = useMemo<Eintrag[]>(() => f?.liste ?? antworten.map((n) => ({ n })), [f, antworten]);
  const slicno = useMemo(() => (r ? aehnlich(r.sample, antworten, r.sprache) : []), [r, antworten]);

  const preracunen = useCallback(async (n: number): Promise<string> => {
    const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "preracun", limit: 100 } });
    if (error) return tn("admin.preracun_fehler", n, { grund: error.message });
    return t("admin.neu_berechnet", { n: data.obradjeno, fehler: data.greske ? t("admin.neu_berechnet_fehler", { n: data.greske }) : "" });
  }, []);

  const entscheiden = useCallback(
    async (zeile: Zeile, art: Art, canonical: string | null, index: number, kod: string | null = null) => {
      setLaeuft(true);
      try {
        const d = await rpc<{ preracun?: number }>("admin_decide", { p_review: zeile.id, p_action: art, p_canonical: canonical, p_reason: null, p_grund: art === "falsch" ? grund : null, p_kod: art === "alias" ? kod : null });
        let text = t("admin.entschieden", { text: zeile.sample, status: t(STATUS[art]) });
        if ((d?.preracun ?? 0) > 0) text += ` ${await preracunen(d.preracun!)}`;
        // u filtru „offen“ odluka miče karticu; inače se kartica osvježi
        setListe((l) => (l ? (status === "pending" && art !== "pending" ? l.filter((x) => x.id !== zeile.id) : l.map((x) => (x.id === zeile.id ? { ...x, status: art, canonical } : x))) : l));
        setMeldung({ text, undo: art === "pending" ? undefined : { r: zeile, index } });
        offenNeu();
      } catch (e) {
        setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
      } finally {
        setLaeuft(false);
      }
    },
    [status, offenNeu, preracunen],
  );

  const rueckgaengig = useCallback(async () => {
    const u = meldung?.undo;
    if (!u) return;
    setLaeuft(true);
    try {
      await rpc("admin_decide", { p_review: u.r.id, p_action: "pending", p_canonical: null, p_reason: null });
      setListe((l) => {
        if (!l) return l;
        if (l.some((x) => x.id === u.r.id)) return l.map((x) => (x.id === u.r.id ? u.r : x));
        const neu = [...l];
        neu.splice(Math.min(u.index, neu.length), 0, u.r);
        return neu;
      });
      setI(u.index);
      setMeldung({ text: t("admin.app_wieder_offen", { text: u.r.sample }) });
      offenNeu();
    } catch (e) {
      setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }, [meldung, offenNeu]);

  const aktion = useCallback(
    (art: Art) => {
      if (!r || laeuft) return;
      if (art === "alias") return setAliasOffen((o) => !o);
      const wert = name.trim();
      if ((art === "heute" || art === "dauerhaft") && !wert) return setMeldung({ text: t("admin.name_fehlt"), fehler: true });
      entscheiden(r, art, art === "falsch" || art === "pending" ? null : wert, i);
    },
    [r, laeuft, name, entscheiden, i],
  );

  // tipkovnica (samo kad se ne piše u polje)
  const tasten = useRef({ aktion, rueckgaengig, n: 0 });
  tasten.current = { aktion, rueckgaengig, n: liste?.length ?? 0 };
  useEffect(() => {
    const f = (e: KeyboardEvent) => {
      const el = e.target as HTMLElement | null;
      if (el && (el.tagName === "INPUT" || el.tagName === "TEXTAREA" || el.tagName === "SELECT")) return;
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") {
        e.preventDefault();
        return void tasten.current.rueckgaengig();
      }
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const art = ({ "1": "heute", "2": "dauerhaft", "3": "alias", "4": "falsch" } as Record<string, Art>)[e.key];
      if (art) {
        e.preventDefault();
        return tasten.current.aktion(art);
      }
      if (e.key === "ArrowRight") setI((x) => Math.min(x + 1, Math.max(tasten.current.n - 1, 0)));
      if (e.key === "ArrowLeft") setI((x) => Math.max(x - 1, 0));
    };
    window.addEventListener("keydown", f);
    return () => window.removeEventListener("keydown", f);
  }, []);

  const empfohlen: Art | null =
    r?.status === "pending" ? (r.vorschlag === "neu" ? "dauerhaft" : r.vorschlag === "heute" ? "heute" : (r.vorschlag as Art | null)) : null;
  const knoepfe: { art: Art; text: TextKey; titel: TextKey; taste: number; klasse?: string }[] = [
    { art: "heute", text: "admin.k_heute", titel: "admin.k_heute_titel", taste: 1 },
    { art: "dauerhaft", text: "admin.k_dauerhaft", titel: "admin.k_dauerhaft_titel", taste: 2 },
    { art: "alias", text: "admin.k_alias", titel: "admin.k_alias_titel", taste: 3 },
    { art: "falsch", text: "admin.k_falsch", titel: "admin.k_falsch", taste: 4, klasse: "gefahr" },
  ];

  return (
    <Gruppe bereich="inhalte">
      {/* 45-01b2 (odluka Kresimira 29. 11. 2026): KI-provjera je osnova – na vrhu, uvijek; ručno samo ono što KI nije sigurno odlučio */}
      <KiPruefung spiel={spiel} ich={ich} ligen={ligen} sprache={sprache} fragenLaden={(z) => rpc<Frage>("admin_frage", { p_review: z.id })} nachher={laden} preracunen={preracunen} offenNeu={offenNeu} />

      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t(status === "llm" ? "admin.app_von_ki" : "admin.app_fuer_dich")}</h2>
        <Tipp text={t("admin.app_tipp_antworten")} label={t("tipp.was_ist", { name: t("admin.app_antworten") })} />
        <span className="a-luecke" />
        <button type="button" className="a-knopf klein" aria-expanded={filterOffen} onClick={() => setFilterOffen((o) => !o)}>
          {t("admin.app_filter")}:{" "}
          {t(status === "pending" ? "admin.f_offen" : status === "erledigt" ? "admin.f_erledigt" : status === "llm" ? "admin.app_von_ki" : status ? STATUS[status as Art] : "bahnhof.alle")}
          {/* datum filtra je vidljiv i kad je filtar zatvoren (zadano: od jučer) */}
          {ab ? ` · ${t("admin.app_filter_ab", { datum: ab.split("-").reverse().join(".") })}` : ""}
        </button>
      </div>

      {filterOffen && (
        <div className="a-karte a-filter">
          <label>
            <span>{t("admin.app_status")}</span>
            <select value={status} onChange={(e) => setStatus(e.target.value)}>
              <option value="pending">{t("admin.f_offen")}</option>
              <option value="erledigt">{t("admin.f_erledigt")}</option>
              <option value="llm">{t("admin.app_von_ki")}</option>
              <option value="heute">{t("admin.k_heute")}</option>
              <option value="dauerhaft">{t("admin.k_dauerhaft")}</option>
              <option value="alias">{t("admin.v_alias")}</option>
              <option value="falsch">{t("admin.k_falsch")}</option>
              <option value="">{t("bahnhof.alle")}</option>
            </select>
          </label>
          {(ligen ?? []).filter((l) => !spiel || l.haupt === spiel).length > 1 && (
            <label>
              <span>{t("admin.app_liga")}</span>
              <select value={liga} onChange={(e) => setLiga(e.target.value)}>
                <option value="">{t("bahnhof.alle")}</option>
                {(ligen ?? [])
                  .filter((l) => !spiel || l.haupt === spiel)
                  .map((l) => (
                    <option key={l.id} value={l.id}>
                      {l.name}
                    </option>
                  ))}
              </select>
            </label>
          )}
          {sprachen.length > 1 && (
            <label>
              <span>{t("admin.app_sprache")}</span>
              <select value={sprache} onChange={(e) => setSprache(e.target.value)}>
                <option value="">{t("bahnhof.alle")}</option>
                {sprachen.map((s) => (
                  <option key={s} value={s}>
                    {sprachName(s)}
                  </option>
                ))}
              </select>
            </label>
          )}
          <label>
            <span>{t("admin.ab_datum")}</span>
            <input type="date" value={ab} onChange={(e) => setAb(e.target.value)} />
          </label>
          <button type="button" className="a-knopf klein" onClick={laden}>
            {t("fehler.neu_laden")}
          </button>
        </div>
      )}

      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
          {meldung.undo && (
            <button type="button" className="a-toast-knopf" onClick={rueckgaengig} disabled={laeuft}>
              {t("admin.app_rueckgaengig")}
            </button>
          )}
        </div>
      )}

      {!liste ? (
        <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : !r ? (
        <div className="a-karte">
          {/* 73-09: prazno zbog datumskog filtra, a otvorenih ima – reći koliko i ponuditi sve (prije „Nichts zu prüfen 🎉“ uz značku 994) */}
          {status === "pending" && ab && (offenGesamt ?? 0) > 0 ? (
            <>
              <p>{t("admin.app_keine_neuen_seit", { datum: ab.split("-").reverse().join("."), n: offenGesamt ?? 0 })}</p>
              <button type="button" className="a-knopf" onClick={() => setAb("")}>
                {t("admin.app_alle_offenen_zeigen")}
              </button>
            </>
          ) : (
            <p>{status === "pending" ? t("admin.nichts_zu_pruefen") : t("admin.keine_eintraege")}</p>
          )}
        </div>
      ) : (
        <>
          <div className="a-fortschritt">
            <div className="a-balken" aria-hidden="true">
              <div style={{ width: `${Math.round(((i + 1) / liste.length) * 100)}%` }} />
            </div>
            {/* 72-10: broj na kartici i značka u izborniku (sve otvoreno) na jednom mjestu, s filtrom */}
            <span className="a-leise">
              {t("admin.app_von", { i: i + 1, n: liste.length })}
              {status === "pending" && offenGesamt != null && offenGesamt !== liste.length ? ` · ${t("admin.app_offen_gesamt", { n: offenGesamt })}` : ""}
              {ab ? ` · ${t("admin.app_filter_ab", { datum: ab.split("-").reverse().join(".") })}` : ""}
            </span>
          </div>

          <article className="a-karte a-antwort" aria-labelledby="a-h-frage">
            <div className="a-etiketten">
              <span>{ligaName(ligen ?? [], r.spiel)}</span>
              {r.sprache && <span>{sprachName(r.sprache)}</span>}
              <span>{tag(r.game_date)}</span>
              {r.position ? <span>{t("admin.app_frage_nr", { n: r.position })}</span> : null}
              <span>{r.question_id}</span>
              {r.status !== "pending" && (
                <span className="a-etikett-status">
                  {t(STATUS[r.status])}
                  {r.canonical && r.status !== "falsch" ? ` → ${r.canonical}` : ""}
                  {r.decided_via === "llm" ? ` (${t("admin.vorschlag_llm")})` : ""}
                </span>
              )}
            </div>
            <div>
              <div className="a-leise a-klein">{t("admin.app_frage")}</div>
              <h2 id="a-h-frage">{f?.frage ?? "…"}</h2>
              {f?.grenzen && <div className="a-leise a-klein">{f.grenzen}</div>}
            </div>
            <div className="a-eingabe">
              <span className="a-eingabe-text">„{r.sample}“</span>
              <span className="a-leise">
                {t("admin.zeile_info", { n: r.anzahl, spieler: r.spieler, zeit: zeit(r.first_entered_at) })}
                {(r.varianten ?? []).filter((v) => v !== r.sample).length ? ` · ${t("admin.auch", { liste: (r.varianten ?? []).filter((v) => v !== r.sample).join(", ") })}` : ""}
              </span>
            </div>
            <div className="a-zwei">
              <div className="a-hinweisbox">
                <div className="a-leise a-klein">{t("admin.app_aehnlich")}</div>
                <b>{slicno.length ? slicno.join(" · ") : "–"}</b>
                <div className="a-leise a-klein">{t("admin.antworten_auf_liste", { n: antworten.length })}</div>
              </div>
              <div className={r.vorschlag && r.vorschlag_sicher ? "a-hinweisbox gruen" : "a-hinweisbox"}>
                <div className="a-leise a-klein">
                  {t("admin.app_vorschlag")} ({t("admin.llm")}
                  {r.vorschlag ? `, ${t(r.vorschlag_sicher ? "admin.sicher" : "admin.unsicher")}` : ""})
                </div>
                <b>{r.vorschlag ? `${t(VORSCHLAG[r.vorschlag])}${r.vorschlag_antwort && r.vorschlag !== "falsch" ? ` → ${r.vorschlag_antwort}` : ""}` : "–"}</b>
                {r.vorschlag_grund && (
                  <div className="a-leise a-klein">{textDa(`moderation.grund_${r.vorschlag_grund}`) ? t(`moderation.grund_${r.vorschlag_grund}` as TextKey) : r.vorschlag_grund}</div>
                )}
              </div>
            </div>
            <label className="a-als">
              <span className="a-leise a-klein">{t("admin.app_als")}</span>
              <input value={name} onChange={(e) => setName(e.target.value)} list={`a-dl-${fk}`} title={t("admin.name_titel")} />
              <datalist id={`a-dl-${fk}`}>
                {antworten.map((n) => (
                  <option key={n} value={n} />
                ))}
              </datalist>
            </label>
            {/* 65-04a: razlog odbijanja – izbor s popisa (igrač ga vidi na svom jeziku) */}
            <label className="a-als">
              <span className="a-leise a-klein">{t("admin.grund_falsch")}</span>
              <select value={grund} onChange={(e) => setGrund(e.target.value)}>
                {GRUENDE_FALSCH.map((g) => (
                  <option key={g} value={g}>
                    {t(`moderation.grund_${g}` as TextKey)}
                  </option>
                ))}
              </select>
            </label>
            {r.preracun > 0 && <div className="a-leise a-klein">{tn("admin.n_neu_berechnet", r.preracun)}</div>}

            <div className="a-entscheid">
              {knoepfe.map((k) => (
                <button
                  key={k.art}
                  type="button"
                  title={t(k.titel)}
                  disabled={laeuft}
                  className={`a-entscheid-knopf${empfohlen === k.art ? " empfohlen" : ""}${k.klasse ? ` ${k.klasse}` : ""}${k.art === "alias" && aliasOffen ? " offen" : ""}`}
                  onClick={() => aktion(k.art)}
                >
                  {t(k.text)}
                  <span className="a-taste">{t("admin.app_taste", { n: k.taste })}</span>
                </button>
              ))}
            </div>
            {aliasOffen && <AliasWahl r={r} liste={eintraege} disabled={laeuft} waehlen={(a) => entscheiden(r, "alias", a.n, i, a.k ?? null)} schliessen={() => setAliasOffen(false)} />}
            <div className="a-nav-zeile">
              <button type="button" className="a-link-knopf" onClick={() => setI((x) => Math.max(x - 1, 0))} disabled={i === 0}>
                ← {t("admin.app_zurueck_nav")}
              </button>
              {r.status !== "pending" && (
                <button type="button" className="a-link-knopf" title={t("admin.k_zurueck_titel")} onClick={() => aktion("pending")} disabled={laeuft}>
                  {t("admin.k_zurueck")}
                </button>
              )}
              <span className="a-leise a-klein a-nur-computer">{t("admin.app_tasten_hilfe")}</span>
              <button type="button" className="a-link-knopf" onClick={() => setI((x) => Math.min(x + 1, liste.length - 1))} disabled={i >= liste.length - 1}>
                {t("admin.app_weiter")} →
              </button>
            </div>
          </article>
        </>
      )}
    </Gruppe>
  );
}

// „Alias von …“: postojeći odgovor (pretraga + popis na jeziku upisa); Enter uzima prvi. 65-04b2: izbor nosi šifru odgovora
function AliasWahl({ r, liste, disabled, waehlen, schliessen }: { r: Zeile; liste: Eintrag[]; disabled: boolean; waehlen: (a: Eintrag) => void; schliessen: () => void }) {
  const [q, setQ] = useState(r.vorschlag === "alias" && r.vorschlag_antwort ? r.vorschlag_antwort : "");
  const treffer = liste.filter((a) => !q.trim() || a.n.toLowerCase().includes(q.trim().toLowerCase())).slice(0, 50);
  return (
    <div className="a-alias">
      <span className="a-leise a-klein">{t("admin.tippfehler_von", { text: r.sample })}</span>
      <input
        autoFocus
        value={q}
        placeholder={t("admin.antwort_suchen")}
        onChange={(e) => setQ(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter" && treffer[0]) waehlen(treffer[0]);
          if (e.key === "Escape") schliessen();
        }}
      />
      <div className="a-alias-liste">
        {treffer.map((a) => (
          <button key={a.k ?? a.n} type="button" className="a-knopf klein" disabled={disabled} onClick={() => waehlen(a)}>
            {a.n}
          </button>
        ))}
      </div>
      <button type="button" className="a-link-knopf" onClick={schliessen}>
        {t("allgemein.abbrechen")}
      </button>
    </div>
  );
}
