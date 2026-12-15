"use client";
// Sprint 37-05 – grupni izazov u Freundeslizi (odluke Kresimira 26. 11. 2026, A_Doku/AC_Sprint/37-05_Sprint_Gruppenfahrscheine_Zeitfenster.md):
// - izazivač bira članove lige i 2 teme (po 5 pitanja), plaća ⌈n / 5⌉ Gruppenfahrscheina (bez povrata) i odmah igra;
//   izazov stiže ostalima tek kad je izazivač gotov; svi igraju ista pitanja (20 s kao u duelu), rok 24 h (postavka)
// - Elo se ne računa; rezultat: pogoci, pa vrijeme; tuđi odgovori tek kad si i sam gotov (ili odbio / istekao)
// - kartica „Gruppe“ u Freundeslizi: popis izazova i statistika (Konto 30 dana, Abo/proba sve) – isti izgled kao duel
// Sva pravila provodi baza (funkcije gruppe_*, liga_gruppen*); ovdje je samo prikaz.
import { useCallback, useEffect, useRef, useState } from "react";
import {
  gruppeAblehnen,
  gruppeAngebot,
  gruppeAntworten,
  gruppeDetail,
  gruppeErstellen,
  gruppeFrage,
  ligaGruppen,
  ligaGruppenStatistik,
  type GruppeAngebot,
  type GruppeAntwort,
  type GruppeDetail,
  type GruppeFrage,
  type GruppeStatistik,
  type GruppeZeile,
} from "@/lib/server";
import { klang, klangVorladen } from "@/lib/klang";
import { BereichMitIkona, bereichText, fristText } from "./Duell";
import { fahrgastOeffnen } from "./Konto";
import { Tipp } from "./Tipp";

import { fmtZahl, t, tn } from "@/lib/texte";
import { useVersionSperre } from "@/lib/version";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));

type Sicht = { art: "liste" } | { art: "neu" } | { art: "spiel"; id: string } | { art: "detail"; id: string };

/** Kartica „Gruppe“ u Freundeslizi. */
export function GruppenTab({ ligaId, angemeldet }: { ligaId: string; angemeldet: boolean }) {
  const [sicht, setSicht] = useState<Sicht>({ art: "liste" });
  const [unter, setUnter] = useState<"liste" | "statistik">("liste");
  const zurueck = () => setSicht({ art: "liste" });

  if (sicht.art === "neu") return <GruppeNeu ligaId={ligaId} abbrechen={zurueck} los={(id) => setSicht({ art: "spiel", id })} />;
  if (sicht.art === "spiel") return <GruppeSpiel id={sicht.id} zurueck={zurueck} />;
  if (sicht.art === "detail")
    return <GruppeDetailAnsicht id={sicht.id} zurueck={zurueck} spielen={() => setSicht({ art: "spiel", id: sicht.id })} />;

  return (
    <div className="gruppe-tab">
      {angemeldet ? (
        <button className="knopf haupt" onClick={() => setSicht({ art: "neu" })}>
          {t("gruppe.herausfordern")}
        </button>
      ) : (
        <p className="leise klein">
          {t("gruppe.konto")}{" "}
          <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
            {t("konto.anmelden")}
          </button>
        </p>
      )}
      <div className="duell-tabs" role="tablist" aria-label={t("gruppe.tab")}>
        {(["liste", "statistik"] as const).map((k) => (
          <button key={k} role="tab" aria-selected={unter === k} className={unter === k ? "an" : ""} onClick={() => setUnter(k)}>
            {t(k === "liste" ? "gruppe.tab_liste" : "gruppe.tab_statistik")}
          </button>
        ))}
      </div>
      {unter === "liste" ? (
        <GruppenListe ligaId={ligaId} oeffnen={(z) => setSicht(z.dran ? { art: "spiel", id: z.id } : { art: "detail", id: z.id })} />
      ) : (
        <GruppenStatistik ligaId={ligaId} />
      )}
    </div>
  );
}

const themenText = (themen: string[]) => themen.map((x) => bereichText(x)).join(" · ");

function zeileStatus(z: GruppeZeile): string {
  if (z.mein_status === "fertig") {
    const ergebnis = t("gruppe.z_fertig", { p: z.meine_punkte ?? 0, total: z.total, platz: z.mein_platz ?? "–" });
    return z.status === "laeuft" ? `${ergebnis} · ${t("gruppe.z_laeuft", { fertig: z.fertig_n, n: z.n })}` : ergebnis;
  }
  if (z.mein_status === "offen" || z.mein_status === "spielt") return t("gruppe.z_dran", { frist: fristText(z.meine_frist) });
  if (z.mein_status === "wartet") return t("gruppe.z_wartet", { name: z.von });
  return t(z.mein_status === "abgelehnt" ? "gruppe.status_abgelehnt" : "gruppe.status_abgelaufen");
}

function GruppenListe({ ligaId, oeffnen }: { ligaId: string; oeffnen: (z: GruppeZeile) => void }) {
  const [liste, setListe] = useState<GruppeZeile[] | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    ligaGruppen(ligaId)
      .then((r) => setListe(r.liste))
      .catch((e) => setFehler(text(e)));
  }, [ligaId]);
  if (fehler) return <p className="meldung klein">{fehler}</p>;
  if (!liste) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (!liste.length) return <p className="leise klein">{t("gruppe.leer")}</p>;
  return (
    <ul className="duell-liste">
      {liste.map((z) => (
        <li key={z.id}>
          <button className={z.dran ? "dran" : ""} onClick={() => oeffnen(z)}>
            <span className="duell-liste-name">
              <b>{z.ich_herausforderer ? t("gruppe.von_dir", { n: z.n - 1 }) : t("gruppe.von", { name: z.von })}</b>
              <span className="leise klein">{themenText(z.themen)}</span>
              <span className="leise klein">{zeileStatus(z)}</span>
            </span>
            <span />
            <span aria-hidden>›</span>
          </button>
        </li>
      ))}
    </ul>
  );
}

// ───────────────────────── novi izazov ─────────────────────────
function GruppeNeu({ ligaId, abbrechen, los }: { ligaId: string; abbrechen: () => void; los: (id: string) => void }) {
  const [a, setA] = useState<GruppeAngebot | null>(null);
  const [wer, setWer] = useState<string[]>([]);
  const [themen, setThemen] = useState<string[]>([]);
  const [fehler, setFehler] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  useVersionSperre(true); // Sprint 40: nespremljen izbor protivnika i tema
  useEffect(() => {
    gruppeAngebot(ligaId)
      .then((x) => {
        setA(x);
        setWer(x.mitglieder.map((m) => m.user)); // zadano: cijela liga
      })
      .catch((e) => setFehler(text(e)));
  }, [ligaId]);
  if (fehler && !a) return <p className="meldung klein">{fehler}</p>;
  if (!a) return <p className="leise">{t("allgemein.laedt")}</p>;
  const kosten = wer.length ? Math.ceil(wer.length / a.pro_karte) : 0;
  const genug = kosten > 0 && kosten <= a.gruppenfahrscheine;
  const bereit = genug && themen.length === a.anzahl_themen;
  const alle = wer.length === a.mitglieder.length;

  function themaKlick(x: string) {
    setThemen((v) => (v.includes(x) ? v.filter((y) => y !== x) : v.length < a!.anzahl_themen ? [...v, x] : [...v.slice(1), x]));
  }
  async function starten() {
    setFehler(null);
    setLaeuft(true);
    try {
      los(await gruppeErstellen(ligaId, wer, themen));
    } catch (e) {
      setFehler(text(e));
      setLaeuft(false);
    }
  }

  return (
    <div className="gruppe-neu">
      <button className="link-knopf klein" onClick={abbrechen}>
        ‹ {t("allgemein.zurueck")}
      </button>
      <h3>
        {t("gruppe.herausfordern")}
        <Tipp text={t("tipp.gruppe", { n: a.anzahl_themen * a.fragen_pro_thema, h: a.frist_h })} label={t("tipp.was_ist", { name: t("gruppe.herausfordern") })} />
      </h3>
      {!a.mitglieder.length ? (
        <p className="leise klein">{t("gruppe.niemand_da")}</p>
      ) : (
        <>
          <div className="gruppe-kopfzeile">
            <b>{t("gruppe.wer")}</b>
            <button className="link-knopf klein" onClick={() => setWer(alle ? [] : a.mitglieder.map((m) => m.user))}>
              {t(alle ? "gruppe.keine" : "gruppe.alle")}
            </button>
          </div>
          <ul className="gruppe-wer">
            {a.mitglieder.map((m) => (
              <li key={m.user}>
                <label>
                  <input
                    type="checkbox"
                    checked={wer.includes(m.user)}
                    onChange={(e) => setWer((v) => (e.target.checked ? [...v, m.user] : v.filter((x) => x !== m.user)))}
                  />{" "}
                  {m.name}
                </label>
              </li>
            ))}
          </ul>
          <p className="gruppe-kopfzeile">
            <b>{t("gruppe.themen_waehlen", { n: a.anzahl_themen })}</b>
          </p>
          <div className="chips gruppe-themen" role="group" aria-label={t("gruppe.themen_waehlen", { n: a.anzahl_themen })}>
            {a.themen.map((x) => (
              <button key={x} className={themen.includes(x) ? "an" : ""} aria-pressed={themen.includes(x)} onClick={() => themaKlick(x)}>
                <BereichMitIkona b={x} />
              </button>
            ))}
          </div>
          <p className={genug || !kosten ? "leise klein" : "fs-hinweis klein leer"}>
            {kosten ? tn("gruppe.kosten", kosten, { n: fmtZahl(kosten) }) : t("gruppe.niemand_gewaehlt")} ·{" "}
            {t("gruppe.du_hast", { n: fmtZahl(a.gruppenfahrscheine) })}
            <Tipp text={t("tipp.gruppe_kosten", { n: a.pro_karte })} label={t("tipp.was_ist", { name: t("fahrscheine.gruppe_titel") })} />
          </p>
          <button className="knopf haupt gross" disabled={!bereit || laeuft} onClick={starten}>
            {t("gruppe.los")}
          </button>
        </>
      )}
      {fehler && <p className="meldung klein">{fehler}</p>}
    </div>
  );
}

// ───────────────────────── igranje ─────────────────────────
function GruppeSpiel({ id, zurueck }: { id: string; zurueck: () => void }) {
  const [f, setF] = useState<GruppeFrage | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useVersionSperre(true); // Sprint 40: ne usred grupnog izazova
  const laden = useCallback(() => {
    setFehler(null);
    gruppeFrage(id)
      .then(setF)
      .catch((e) => setFehler(text(e)));
  }, [id]);
  useEffect(() => {
    laden();
  }, [laden]);
  if (fehler)
    return (
      <div>
        <button className="link-knopf klein" onClick={zurueck}>
          ‹ {t("allgemein.zurueck")}
        </button>
        <p className="meldung">{fehler}</p>
      </div>
    );
  if (!f) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (f.fertig) return <GruppeErgebnis d={f.gruppe} zurueck={zurueck} />;
  return <GruppeFrageBox key={f.pos} id={id} frage={f} weiter={setF} />;
}

function GruppeFrageBox({ id, frage, weiter }: { id: string; frage: Extract<GruppeFrage, { fertig: false }>; weiter: (f: GruppeFrage) => void }) {
  const ohneZeit = frage.sekunden == null;
  const ende = useRef(Date.now() + (frage.sekunden ?? 0) * 1000);
  const [rest, setRest] = useState(frage.sekunden ?? 0);
  const [antwort, setAntwort] = useState<GruppeAntwort | null>(null);
  const [gewaehlt, setGewaehlt] = useState<number | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const gesendet = useRef(false);
  const tick = useRef(0);

  const senden = useCallback(
    async (a: number | null) => {
      if (gesendet.current) return;
      gesendet.current = true;
      setGewaehlt(a);
      try {
        const r = await gruppeAntworten(id, frage.pos, a);
        klang(r.richtig ? "duell_richtig" : "duell_falsch");
        setAntwort(r);
      } catch (e) {
        setFehler(text(e));
      }
    },
    [id, frage.pos]
  );
  useEffect(() => {
    klangVorladen(["duell_tick", "duell_richtig", "duell_falsch"]);
  }, []);
  useEffect(() => {
    if (antwort || ohneZeit) return;
    const iv = window.setInterval(() => {
      const r = Math.max(0, (ende.current - Date.now()) / 1000);
      setRest(r);
      const s = Math.ceil(r);
      if (s > 0 && s <= 5 && s !== tick.current) {
        tick.current = s;
        klang("duell_tick");
      }
      if (r <= 0) senden(null);
    }, 200);
    return () => window.clearInterval(iv);
  }, [antwort, senden, ohneZeit]);
  useEffect(() => {
    document.body.classList.add("duell-frage-an");
    return () => document.body.classList.remove("duell-frage-an");
  }, []);

  async function naechste() {
    try {
      weiter(await gruppeFrage(id));
    } catch (e) {
      setFehler(text(e));
    }
  }
  return (
    <div className="duell-frage">
      <p className="leise klein">
        {t("gruppe.meta", { p: frage.pos, t: frage.total })} <BereichMitIkona b={frage.thema} />
      </p>
      {!ohneZeit && (
        <div className="duell-zeit" role="timer" aria-label={t("duell.sekunden_aria", { n: Math.ceil(rest) })}>
          <span style={{ width: `${(antwort ? 0 : rest / 20) * 100}%` }} className={rest < 5 ? "knapp" : ""} />
          <b>{antwort ? "" : t("einheit.sekunden", { n: Math.ceil(rest) })}</b>
        </div>
      )}
      <h3 className="duell-frage-text">{frage.frage}</h3>
      <ol className={antwort ? "duell-antworten beantwortet" : "duell-antworten"}>
        {frage.antworten.map((antw, i) => {
          const richtig = antwort && antwort.richtige === i;
          const falsch = antwort && gewaehlt === i && !richtig;
          return (
            <li key={i}>
              <button className={richtig ? "richtig" : falsch ? "falsch" : gewaehlt === i ? "gewaehlt" : ""} disabled={gesendet.current} onClick={() => senden(i)}>
                <span className="duell-marke" aria-hidden>
                  {richtig ? "✓" : falsch ? "✗" : ""}
                </span>
                <span>
                  {antw}
                  {richtig && <span className="sr">{t("duell.sr_richtig")}</span>}
                  {falsch && <span className="sr">{t("duell.sr_falsch")}</span>}
                </span>
              </button>
            </li>
          );
        })}
      </ol>
      <div aria-live="assertive">
        {antwort && (
          <p className={`duell-urteil ${antwort.richtig ? "ok" : "meldung"}`}>
            {antwort.richtig ? t("duell.richtig") : antwort.zu_spaet || antwort.deine == null ? t("duell.zeit_um") : t("duell.falsch")}
          </p>
        )}
      </div>
      {fehler && <p className="meldung">{fehler}</p>}
      {(antwort || fehler) && (
        <button className="knopf haupt gross" onClick={naechste}>
          {antwort?.fertig || !antwort ? t("allgemein.weiter") : t("frage.naechste")}
        </button>
      )}
      {antwort?.erklaerungen && (
        <div className="duell-erklaerungen">
          {frage.antworten.map((antw, i) =>
            antwort.erklaerungen?.[i] && (antwort.richtige === i || gewaehlt === i) ? (
              <p key={i} className="duell-erklaerung klein">
                <b>
                  {antwort.richtige === i ? "✓ " : "✗ "}
                  {antw}:
                </b>{" "}
                {antwort.erklaerungen[i]}
              </p>
            ) : null
          )}
        </div>
      )}
    </div>
  );
}

// ───────────────────────── detalji i rezultat ─────────────────────────
function GruppeDetailAnsicht({ id, zurueck, spielen }: { id: string; zurueck: () => void; spielen: () => void }) {
  const [d, setD] = useState<GruppeDetail | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const laden = useCallback(() => {
    gruppeDetail(id)
      .then(setD)
      .catch((e) => setFehler(text(e)));
  }, [id]);
  useEffect(() => {
    laden();
  }, [laden]);
  if (fehler) return <p className="meldung">{fehler}</p>;
  if (!d) return <p className="leise">{t("allgemein.laedt")}</p>;
  return <GruppeErgebnis d={d} zurueck={zurueck} spielen={spielen} neuLaden={laden} />;
}

const statusText = (s: GruppeDetail["teilnehmer"][number]["status"]) =>
  t(
    s === "offen"
      ? "gruppe.status_offen"
      : s === "spielt"
        ? "gruppe.status_spielt"
        : s === "wartet"
          ? "gruppe.status_wartet"
          : s === "abgelehnt"
            ? "gruppe.status_abgelehnt"
            : "gruppe.status_abgelaufen"
  );

function GruppeErgebnis({ d, zurueck, spielen, neuLaden }: { d: GruppeDetail; zurueck: () => void; spielen?: () => void; neuLaden?: () => void }) {
  const [fehler, setFehler] = useState<string | null>(null);
  const [offen, setOffen] = useState(false);
  const dran = d.mein_status === "offen" || d.mein_status === "spielt";
  const gaeste = d.teilnehmer.filter((x) => x.rolle === "gast").length;
  async function ablehnen() {
    setFehler(null);
    try {
      await gruppeAblehnen(d.id);
      neuLaden?.();
    } catch (e) {
      setFehler(text(e));
    }
  }
  return (
    <div className="gruppe-ergebnis">
      <button className="link-knopf klein" onClick={zurueck}>
        ‹ {t("allgemein.zurueck")}
      </button>
      <h3>{d.ich_herausforderer ? t("gruppe.von_dir", { n: gaeste }) : t("gruppe.von", { name: d.von })}</h3>
      <p className="leise klein">{themenText(d.themen)}</p>
      {d.ich_herausforderer && d.mein_status === "fertig" && d.status === "laeuft" && <p className="ok klein">{tn("gruppe.verschickt", gaeste, { n: gaeste })}</p>}
      {dran && spielen && (
        <div className="knopf-reihe">
          <button className="knopf haupt" onClick={spielen}>
            {t("gruppe.spielen")}
          </button>
          {!d.ich_herausforderer && d.beantwortet === 0 && (
            <button className="knopf" onClick={ablehnen}>
              {t("gruppe.ablehnen")}
            </button>
          )}
          <span className="leise klein">{fristText(d.meine_frist)}</span>
        </div>
      )}
      <ol className="gruppe-tabelle">
        {d.teilnehmer.map((x) => (
          <li key={x.user} className={x.ich ? "ich" : ""}>
            <span className="gruppe-platz">{x.platz ? t("gruppe.platz", { n: x.platz }) : ""}</span>
            <span className="gruppe-name">{x.name}</span>
            <span className="gruppe-wert">
              {x.punkte != null
                ? `${t("gruppe.punkte", { p: x.punkte, t: d.total })}${x.zeit_ms != null ? ` · ${t("gruppe.zeit_s", { n: fmtZahl(Math.round(x.zeit_ms / 100) / 10) })}` : ""}`
                : x.status === "fertig"
                  ? "✓"
                  : statusText(x.status)}
            </span>
          </li>
        ))}
      </ol>
      {d.fragen && d.fragen.length > 0 && (
        <>
          <button className="link-knopf klein" aria-expanded={offen} onClick={() => setOffen(!offen)}>
            {t(offen ? "gruppe.fragen_zu" : "gruppe.fragen")}
          </button>
          {offen && (
            <ol className="gruppe-fragen">
              {d.fragen.map((q) => {
                const r = q.ergebnisse.filter((e) => e.richtig).length;
                return (
                  <li key={q.pos}>
                    <p className="leise klein">
                      <BereichMitIkona b={q.thema} />
                    </p>
                    <b>{q.frage}</b>
                    <p className="klein">
                      {t("gruppe.loesung", { a: q.richtige })}
                      {q.meine != null && q.meine !== q.richtige && <span className="meldung"> · {t("gruppe.deine", { a: q.meine })}</span>}
                    </p>
                    <p className="leise klein">{t("gruppe.richtig_von", { r, n: q.ergebnisse.length })}</p>
                  </li>
                );
              })}
            </ol>
          )}
        </>
      )}
      {fehler && <p className="meldung klein">{fehler}</p>}
    </div>
  );
}

// ───────────────────────── statistika lige ─────────────────────────
function GruppenStatistik({ ligaId }: { ligaId: string }) {
  const [s, setS] = useState<GruppeStatistik | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    ligaGruppenStatistik(ligaId)
      .then(setS)
      .catch((e) => setFehler(text(e)));
  }, [ligaId]);
  if (fehler) return <p className="meldung klein">{fehler}</p>;
  if (!s) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (!s.zeilen.length) return <p className="leise klein">{t("gruppe.st_leer")}</p>;
  const maxSiege = s.zeilen.reduce((a, m) => (m.siege > a.siege ? m : a), s.zeilen[0]);
  const besteTreffer = s.zeilen.reduce((a, m) => ((m.treffer ?? -1) > (a.treffer ?? -1) ? m : a), s.zeilen[0]);
  const kacheln: [string, string, string, string][] = [
    [fmtZahl(s.anzahl), "", t("gruppe.st_anzahl"), t("tipp.gruppe_st_anzahl")],
    [fmtZahl(maxSiege.siege), maxSiege.siege ? maxSiege.name : "", t("gruppe.st_siege_meiste"), t("tipp.gruppe_st_siege")],
    [besteTreffer.treffer != null ? t("allgemein.prozent", { n: besteTreffer.treffer }) : "–", besteTreffer.name, t("gruppe.st_treffer_beste"), t("tipp.gruppe_st_treffer")],
  ];
  return (
    <div className="dp-statistik">
      <p className="leise klein">{s.premium ? t("gruppe.st_alle") : t("gruppe.st_monat")}</p>
      <ul className="kacheln dp-kacheln">
        {kacheln.map(([wert, wer, name, tipp]) => (
          <li key={name} className="kachel">
            <b>{wert}</b>
            {wer && <span className="klein ls-wer">{wer}</span>}
            <small className="leise">
              {name}
              <Tipp text={tipp} label={t("tipp.was_ist", { name })} />
            </small>
          </li>
        ))}
      </ul>
      <div className="ls-tabelle" role="table" aria-label={t("gruppe.tab_statistik")}>
        <div className="ls-zeile ls-kopf leise klein" role="row">
          <span role="columnheader" />
          <span role="columnheader">{t("gruppe.st_spiele")}</span>
          <span role="columnheader">{t("gruppe.st_siege")}</span>
          <span role="columnheader">{t("gruppe.st_treffer")}</span>
          <span role="columnheader">{t("gruppe.st_zeit")}</span>
        </div>
        {s.zeilen.map((m) => (
          <div key={m.user} className={m.ich ? "ls-zeile ich" : "ls-zeile"} role="row">
            <span role="cell" className="ls-name">
              {m.name}
            </span>
            <span role="cell">{fmtZahl(m.spiele)}</span>
            <span role="cell">{fmtZahl(m.siege)}</span>
            <span role="cell">{m.treffer != null ? t("allgemein.prozent", { n: m.treffer }) : "–"}</span>
            <span role="cell">{m.zeit_s != null ? t("gruppe.zeit_s", { n: fmtZahl(m.zeit_s) }) : "–"}</span>
          </div>
        ))}
      </div>
      {s.themen.length > 0 && (
        <>
          <p className="leise klein">{t("gruppe.st_themen")}</p>
          <ul className="gruppe-themen-stat">
            {s.themen.map((x) => (
              <li key={x.thema}>
                <span>
                  <BereichMitIkona b={x.thema} />
                </span>
                <span className="gruppe-balken" aria-hidden>
                  <span style={{ width: `${x.treffer}%` }} />
                </span>
                <span className="klein">{t("allgemein.prozent", { n: x.treffer })}</span>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}
