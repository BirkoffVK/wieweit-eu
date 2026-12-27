"use client";
// Sprint 64-01a (Supabase = jedini izvor istine): Betrieb › Regeln – pravila igre iz baze (spiel_regeln; prije content/regeln.yaml).
// Vrijeme, cilj, bodovanje, radar, rijetkost i vozila – 79: jedan skup za sve igre (public.regeln); udaljenosti za generator ruta po karti. Ništa se ne sprema dok admin ne potvrdi (popis staro → novo);
// provjeru radi baza (admin_regeln_speichern), promjena ide u dnevnik. Bodovanje (Edge) vrijedi od sljedeće vožnje (najviše 60 s),
// prikaz u igri nakon sljedećeg builda igre.
import { useEffect, useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { zeit } from "@/lib/antworten";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { t, tn, type TextKey } from "@web/lib/texte";
import { BildHochladen } from "./BildHochladen";

type Fahrzeug = { id: string; name: string; emoji: string; ab_seltenheit?: number; km: number; farbe: string };
type Regeln = Record<string, unknown> & { fahrzeuge: Fahrzeug[]; jackpot: Fahrzeug };
type Daten = {
  regeln: Regeln; // 79: zajednička pravila svih igara
  geaendert: string;
  spiele: { spiel: string; name: string; regeln: Regeln; geaendert: string }[];
  verlauf: { am: string; wer: string | null; spiel: string; geaendert: Record<string, unknown> }[];
};

// brojke redom kao na stranici (opis: admin.rg_<ključ>); korak polja za unos
const ZAHLEN: [string, number][] = [
  ["fragen_pro_tag", 1], ["zeit_pro_frage_s", 1], ["lesezeit_s", 1], ["ziel_km", 10], ["km_anteil_min", 0.001], ["km_anteil_max", 0.001],
  ["radar_ab_km", 10], ["radar_km", 5], ["fehlversuch_km", 5], ["seltenheit_min_fahrten", 1], ["seltenheit_k", 1],
];

const gleich = (a: unknown, b: unknown) => JSON.stringify(a) === JSON.stringify(b);
const kurz = (v: unknown) => (typeof v === "object" ? "…" : String(v));

export function RegelnSpiel() {
  const [daten, setDaten] = useState<Daten | null>(null);
  const [entwurf, setEntwurf] = useState<Regeln | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);

  useEffect(() => {
    rpc<Daten>("admin_regeln")
      .then(setDaten)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, []);

  async function speichern() {
    if (!entwurf) return;
    setLaeuft(true);
    try {
      setDaten(await rpc<Daten>("admin_regeln_speichern", { p_spiel: null, p_regeln: entwurf }));
      setEntwurf(null);
      setMeldung({ text: t("admin.rg_gespeichert") });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  if (!daten) return meldung ? <div className="a-meldung" role="status">{meldung.text}</div> : null;
  // 79 (Kresimir 11. 12.): jedan skup pravila za sve igre (public.regeln); po karti samo udaljenosti za generator ruta
  const s = { spiel: "", name: t("admin.rg_alle"), regeln: daten.regeln, geaendert: daten.geaendert };

  return (
    <>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.rg_titel")}</h2>
        <Tipp text={t("admin.rg_tipp")} label={t("tipp.was_ist", { name: t("admin.rg_titel") })} />
      </div>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}
      <p className="a-hinweisbox">{t("admin.rg_alle_h")}</p>
      <SpielKarte
        s={s}
        wert={entwurf ?? daten.regeln}
        setzen={(r) => setEntwurf(gleich(r, daten.regeln) ? null : r)}
        verwerfen={() => setEntwurf(null)}
        speichern={speichern}
        laeuft={laeuft}
      />
      {daten.verlauf.length > 0 && (
        <details className="a-karte">
          <summary>{t("admin.rg_verlauf", { n: daten.verlauf.length })}</summary>
          <ul className="a-klein">
            {daten.verlauf.map((v, i) => (
              <li key={i}>
                {zeit(v.am)} · {v.wer ?? "–"} · {v.spiel}:{" "}
                {Object.entries(v.geaendert ?? {})
                  .map(([k, x]) => {
                    const d = x as { alt: unknown; neu: unknown };
                    return `${k} ${kurz(d.alt)} → ${kurz(d.neu)}`;
                  })
                  .join(", ")}
              </li>
            ))}
          </ul>
        </details>
      )}
    </>
  );
}

function SpielKarte(p: {
  s: Daten["spiele"][number];
  wert: Regeln;
  setzen: (r: Regeln) => void;
  verwerfen: () => void;
  speichern: () => void;
  laeuft: boolean;
}) {
  const { s, wert } = p;
  const zahl = (v: string) => (v.trim() === "" ? NaN : Number(v.replace(",", ".")));
  const fz = (i: number, k: keyof Fahrzeug, v: string | number) => p.setzen({ ...wert, fahrzeuge: wert.fahrzeuge.map((f, j) => (j === i ? { ...f, [k]: v } : f)) });
  const jp = (k: keyof Fahrzeug, v: string | number) => p.setzen({ ...wert, jackpot: { ...wert.jackpot, [k]: v } });

  // staro → novo po ključu (vozila kao cjelina)
  const aenderungen = useMemo(
    () => Object.keys({ ...s.regeln, ...wert }).filter((k) => !gleich(s.regeln[k], wert[k])),
    [s.regeln, wert],
  );

  const fzZeile = (f: Fahrzeug, setz: (k: keyof Fahrzeug, v: string | number) => void, mitSelten: boolean) => (
    <tr key={f.id}>
      <td>
        <input className="a-rg-emoji" value={f.emoji} onChange={(e) => setz("emoji", e.target.value)} aria-label={t("admin.rg_fz_emoji")} />
        <BildHochladen bucket="fahrzeuge" ime={f.id} groesse={28} />
      </td>
      <td>
        <input value={f.name} onChange={(e) => setz("name", e.target.value)} aria-label={t("admin.rg_fz_name")} />
        <span className="a-leise a-klein"> {f.id}</span>
      </td>
      <td>
        {mitSelten ? (
          <input type="number" step={0.01} min={0} max={0.99} value={f.ab_seltenheit ?? 0} onChange={(e) => setz("ab_seltenheit", zahl(e.target.value))} aria-label={t("admin.rg_fz_ab")} />
        ) : (
          <span className="a-leise">{t("admin.rg_jackpot")}</span>
        )}
      </td>
      <td>
        <input type="number" step={5} min={1} value={f.km} onChange={(e) => setz("km", zahl(e.target.value))} aria-label={t("admin.rg_fz_km")} />
      </td>
      <td>
        <input type="color" value={f.farbe} onChange={(e) => setz("farbe", e.target.value.toUpperCase())} aria-label={t("admin.rg_fz_farbe")} />
      </td>
    </tr>
  );

  return (
    <section className="a-karte a-regeln" aria-labelledby={`a-h-rg-${s.spiel}`}>
      <h3 id={`a-h-rg-${s.spiel}`}>
        {s.name} <span className="a-leise a-klein">{t("admin.app_geaendert_am", { zeit: zeit(s.geaendert) })}</span>
      </h3>
      {ZAHLEN.map(([k, step]) => (
        <div key={k} className={`a-regel${gleich(s.regeln[k], wert[k]) ? "" : " geaendert"}`}>
          <label htmlFor={`a-rg-${s.spiel}-${k}`}>
            <span>{t(`admin.rg_${k}` as TextKey)}</span>
          </label>
          <div className="a-regel-wert">
            <input id={`a-rg-${s.spiel}-${k}`} type="number" step={step} value={String(wert[k] ?? "")} onChange={(e) => p.setzen({ ...wert, [k]: zahl(e.target.value) })} />
          </div>
        </div>
      ))}
      <h3 id={`a-h-rg-${s.spiel}fahrzeuge`}>{t("admin.rg_fahrzeuge")}</h3>
      <p className="a-leise a-klein">{t("admin.rg_fahrzeuge_hinweis")}</p>
      <div className="a-tab-scroll">
        <table className="a-tab a-rg-tab">
          <thead>
            <tr>
              <th />
              <th>{t("admin.rg_fz_name")}</th>
              <th>{t("admin.rg_fz_ab")}</th>
              <th>{t("admin.rg_fz_km")}</th>
              <th>{t("admin.rg_fz_farbe")}</th>
            </tr>
          </thead>
          <tbody>
            {wert.fahrzeuge.map((f, i) => fzZeile(f, (k, v) => fz(i, k, v), true))}
            {fzZeile(wert.jackpot, jp, false)}
          </tbody>
        </table>
      </div>
      {aenderungen.length > 0 && (
        <div className="a-rg-leiste">
          <span>
            <b>{tn("admin.app_aenderungen", aenderungen.length)}</b> · {aenderungen.map((k) => `${k}: ${kurz(s.regeln[k])} → ${kurz(wert[k])}`).join(" · ")}
          </span>
          <span className="a-leise a-klein">{t("admin.rg_wirkt")}</span>
          <div className="a-regeln-knoepfe">
            <button type="button" className="a-knopf" onClick={p.verwerfen} disabled={p.laeuft}>
              {t("admin.app_verwerfen")}
            </button>
            <button type="button" className="a-knopf haupt" onClick={p.speichern} disabled={p.laeuft}>
              {t("admin.es_speichern")}
            </button>
          </div>
        </div>
      )}
    </section>
  );
}
