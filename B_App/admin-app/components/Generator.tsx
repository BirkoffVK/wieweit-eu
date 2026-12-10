"use client";
// Sprint 61-03 … 61-03c (odluke Kresimira 4. 12. 2026): plan igre iz admina, bez chata i bez prčkanja po kodu.
// 74-06 (Kresimir 9. 12. 2026: „totalno nepregledno … kada imamo gore wizard puno toga dolje nam ne treba“): ispod čarobnjaka Plan pitanja
// ostaje samo STANJE IGRE – do kada su dani složeni, Dan 1, noćno slaganje – i upozorenja plana (admin_plan_pruefen), svako s gumbom
// koji ga rješava. Paketi, izdanja i slaganje dana → čarobnjak (PlanPitanja.tsx); trase → kartica Rute (Rute.tsx);
// brisanje dana sklopljeno pod „Za testove i ispravke“ (admin_tage_loeschen_info / admin_tage_loeschen, potvrda upisom početnog datuma).
// Noću baza sama slaže 30 dana unaprijed (pg_cron wieweit-tage-erzeugen) s izdanjima iz Plana pitanja.
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { ROUTEN_WARNUNG_TAGE, streckenErzeugen } from "./Rute";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn } from "@web/lib/texte";

type Stand = { trassen_bis: string | null; trassen_tage: number };
type Pruefung = {
  start: string | null;
  heute: string;
  trassen_bis: string | null;
  plan_bis: string | null;
  trassen_luecken: { anzahl: number; daten: string[] };
  tage_luecken: { anzahl: number; daten: string[]; ohne_trasse: number };
  falsch_nummeriert: { anzahl: number; ab: string | null; bis: string | null; fahrten: number };
};
type LoeschInfo = { tage: number; fahrten: number; spieler: number; bestaetigung: string };
type Luecke = { zielgruppe: string; name: string; tage: number; ab: string }; // 75-02: aktivna skupina bez pitanja za buduće dane
type Meldung = { text: string; fehler?: boolean };

const TAG_MS = 86_400_000;
const NACHT_TAGE = 30; // pg_cron: dani unaprijed
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", timeZone: "UTC" });
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const tageZwischen = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / TAG_MS);
const beispiele = (d: string[], n: number) => d.map(kurz).join(", ") + (n > d.length ? " …" : "");

export default function Generator({ spiel, geaendert }: { spiel: string; geaendert: () => void }) {
  const [s, setS] = useState<Stand | null>(null);
  const [p, setP] = useState<Pruefung | null>(null);
  const [luecken, setLuecken] = useState<Luecke[]>([]);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  // Tage löschen
  const [testOffen, setTestOffen] = useState(false);
  const [lAb, setLAb] = useState("");
  const [lBis, setLBis] = useState("");
  const [lInfo, setLInfo] = useState<LoeschInfo | null>(null);
  const [lDanach, setLDanach] = useState(true);
  const [lBestaetigung, setLBestaetigung] = useState("");

  const laden = useCallback(() => {
    Promise.all([
      rpc<Stand[]>("admin_generator_stand", { p_spiel: spiel }),
      rpc<Pruefung>("admin_plan_pruefen", { p_spiel: spiel }),
      rpc<Luecke[]>("admin_gruppen_luecken", { p_spiel: spiel }),
    ])
      .then(([st, pr, lu]) => {
        setS(st[0] ?? null);
        setP(pr);
        setLuecken(lu ?? []);
        setLAb((x) => x || pr.heute);
        setLBis((x) => x || pr.heute);
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [spiel]);
  useEffect(() => laden(), [laden]);

  async function ausfuehren(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setMeldung({ text: await f() });
      laden();
      geaendert();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const tageText = (r: Record<string, number>) =>
    t("admin.app_gen_ergebnis", {
      neu: fmtZahl((r.neu ?? 0) + (r.ersetzt ?? 0)),
      vorhanden: fmtZahl((r.vorhanden ?? 0) + (r.gesperrt ?? 0)),
      ohne: fmtZahl(r.keine_trasse ?? 0),
    });
  // 61-03d: u dijelovima od 10 dana (admin poziv ima 8 s), rezultati se zbrajaju; postojeći dani ostaju (samo dopuna)
  const tageDopuniti = async (von: string, bisD: string) => {
    const summe: Record<string, number> = {};
    for (let a = von; a <= bisD; a = plus(a, 10)) {
      const b = plus(a, 9) < bisD ? plus(a, 9) : bisD;
      const r = await rpc<Record<string, number>>("admin_tage_erzeugen", { p_spiel: spiel, p_ab: a, p_bis: b, p_ersetzen: false });
      for (const [k, n] of Object.entries(r)) summe[k] = (summe[k] ?? 0) + n;
    }
    return tageText(summe);
  };
  const tageErzeugen = (von: string, bisD: string) => ausfuehren(() => tageDopuniti(von, bisD));
  const strecken = (dazu: number) => ausfuehren(() => streckenErzeugen(spiel, dazu));

  // brisanje: najprije pregled (koliko dana, vožnji, igrača), zatim potvrda upisom početnog datuma
  function loeschenVorbereiten(von: string, bisD: string) {
    setTestOffen(true);
    setLAb(von);
    setLBis(bisD);
    setLInfo(null);
    setLBestaetigung("");
  }
  async function loeschenPruefen() {
    setMeldung(null);
    setLInfo(null);
    try {
      setLInfo(await rpc<LoeschInfo>("admin_tage_loeschen_info", { p_spiel: spiel, p_ab: lAb, p_bis: lBis }));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
  }
  const loeschen = () =>
    ausfuehren(async () => {
      const r = await rpc<{ tage: number; fahrten: number }>("admin_tage_loeschen", { p_spiel: spiel, p_ab: lAb, p_bis: lBis, p_bestaetigung: lBestaetigung });
      let text = t("admin.app_gen_geloescht", { tage: fmtZahl(r.tage), fahrten: fmtZahl(r.fahrten) });
      if (lDanach) text += " " + (await tageDopuniti(lAb, lBis));
      setLInfo(null);
      return text;
    });

  // 72-08: dok stižu podaci, ista oznaka učitavanja kao na ostalim stranicama
  if (!s || !p) return meldung ? <p className="a-meldung">{meldung.text}</p> : <section className="a-karte"><p className="a-leise">{t("allgemein.laedt")}</p></section>;

  // upozorenja plana – redom kako se rješavaju (trase → stari dani → dani → doseg)
  const planTage = p.plan_bis ? tageZwischen(p.heute, p.plan_bis) : -1;
  const trassenTage = p.trassen_bis ? tageZwischen(p.heute, p.trassen_bis) : -1;
  const probleme: { text: string; knopf?: string; aktion?: () => void; gefahr?: boolean }[] = [];
  // 75-02: aktivne skupine bez pitanja za buduće dane – igrači te skupine taj dan nemaju vožnju (bez zamjene); rješava se u Planu pitanja gore
  for (const l of luecken)
    probleme.push({ text: tn("admin.app_gen_p_gruppe", l.tage, { name: `${l.zielgruppe} · ${l.name}`, ab: datum(l.ab) }) });
  if (p.trassen_luecken.anzahl > 0)
    probleme.push({
      text: tn("admin.app_gen_p_trassen", p.trassen_luecken.anzahl, { beispiele: beispiele(p.trassen_luecken.daten, p.trassen_luecken.anzahl) }),
      knopf: t("admin.app_gen_p_trassen_knopf"),
      aktion: () => strecken(0),
    });
  if (p.falsch_nummeriert.anzahl > 0 && p.falsch_nummeriert.ab && p.falsch_nummeriert.bis)
    probleme.push({
      text: tn("admin.app_gen_p_alt", p.falsch_nummeriert.anzahl, { ab: datum(p.falsch_nummeriert.ab), bis: datum(p.falsch_nummeriert.bis), fahrten: fmtZahl(p.falsch_nummeriert.fahrten) }),
      knopf: t("admin.app_gen_p_alt_knopf"),
      aktion: () => loeschenVorbereiten(p.falsch_nummeriert.ab!, p.falsch_nummeriert.bis!),
      gefahr: true,
    });
  if (p.tage_luecken.anzahl > 0 && p.tage_luecken.daten.length)
    probleme.push({
      text: tn("admin.app_gen_p_tage", p.tage_luecken.anzahl, { beispiele: beispiele(p.tage_luecken.daten, p.tage_luecken.anzahl) }),
      knopf: t("admin.app_gen_p_tage_knopf"),
      aktion: () => tageErzeugen(p.tage_luecken.daten[0], p.plan_bis && p.plan_bis > p.heute ? p.plan_bis : plus(p.heute, NACHT_TAGE)),
    });
  if (planTage < 14)
    probleme.push({
      text: planTage < 0 ? t("admin.app_gen_p_kein_plan") : tn("admin.app_gen_p_plan", planTage),
      knopf: t("admin.app_gen_p_plan_knopf"),
      aktion: () => tageErzeugen(p.heute, plus(p.heute, NACHT_TAGE)),
    });
  if (trassenTage < ROUTEN_WARNUNG_TAGE)
    probleme.push({ text: tn("admin.app_gen_p_strecken", Math.max(0, trassenTage)), knopf: t("admin.app_gen_strecken_knopf"), aktion: () => strecken(100) });

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.app_gen_stand_titel")}</h3>
        <Tipp text={t("admin.app_gen_stand_hinweis")} label={t("tipp.was_ist", { name: t("admin.app_gen_stand_titel") })} />
      </div>

      <div className="a-kacheln a-kacheln-3">
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_tage_bis")}</span>
          <b className={planTage < 14 ? "a-warn" : undefined}>{datum(p.plan_bis)}</b>
          <span className="a-leise">{t("admin.app_gen_nacht", { n: fmtZahl(NACHT_TAGE) })}</span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_trassen")}</span>
          <b className={trassenTage < ROUTEN_WARNUNG_TAGE ? "a-warn" : undefined}>{datum(s.trassen_bis)}</b>
          <span className="a-leise">{t("admin.app_gen_trassen_u", { n: fmtZahl(s.trassen_tage) })}</span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_pruefung")}</span>
          <b className={probleme.length ? "a-warn" : undefined}>{probleme.length ? tn("admin.app_gen_hinweise", probleme.length) : t("admin.app_gen_ok")}</b>
          <span className="a-leise">{p.start ? t("admin.app_gen_start", { datum: datum(p.start) }) : "–"}</span>
        </div>
      </div>

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}

      {/* upozorenja: svako s gumbom koji ga rješava */}
      {probleme.length === 0 ? (
        <p className="a-hinweisbox gruen">{t("admin.app_gen_alles_ok")}</p>
      ) : (
        <div className="a-stapel">
          {probleme.map((x) => (
            <div key={x.text} className="a-hinweisbox">
              <div className="a-nav-zeile">
                <span>{x.text}</span>
                {x.knopf && x.aktion && (
                  <button type="button" className={x.gefahr ? "a-knopf klein" : "a-knopf klein haupt"} disabled={laeuft} onClick={x.aktion}>
                    {x.knopf}
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      )}

      {/* 74-06: za testove i ispravke – sklopljeno */}
      <details className="a-test" open={testOffen} onToggle={(e) => setTestOffen((e.target as HTMLDetailsElement).open)}>
        <summary className="a-zwischentitel">{t("admin.app_gen_test_titel")}</summary>
        <div className="a-stapel">
          <h4 className="a-zwischentitel">{t("admin.app_gen_loeschen_titel")}</h4>
          <p className="a-leise a-klein">{t("admin.app_gen_loeschen_hinweis")}</p>
          <div className="a-filter">
            <label>
              <span>{t("admin.app_gen_ab")}</span>
              <input type="date" value={lAb} onChange={(e) => (setLAb(e.target.value), setLInfo(null))} />
            </label>
            <label>
              <span>{t("admin.app_gen_bis")}</span>
              <input type="date" value={lBis} min={lAb} onChange={(e) => (setLBis(e.target.value), setLInfo(null))} />
            </label>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf klein" disabled={laeuft || !lAb || !lBis || lBis < lAb} onClick={loeschenPruefen}>
                {t("admin.app_gen_loeschen_pruefen")}
              </button>
            </div>
          </div>
          {lInfo && (
            <div className="a-hinweisbox a-stapel">
              <p className={lInfo.fahrten ? "a-meldung" : "a-leise"}>
                {t("admin.app_gen_loeschen_info", { tage: fmtZahl(lInfo.tage), fahrten: fmtZahl(lInfo.fahrten), spieler: fmtZahl(lInfo.spieler) })}
              </p>
              <label className="a-zeile">
                <input type="checkbox" checked={lDanach} onChange={(e) => setLDanach(e.target.checked)} /> {t("admin.app_gen_loeschen_danach")}
              </label>
              <div className="a-filter">
                <label className="a-sp-feld">
                  <span>{t("admin.app_gen_loeschen_bestaetigung", { text: lInfo.bestaetigung })}</span>
                  <input value={lBestaetigung} onChange={(e) => setLBestaetigung(e.target.value)} autoComplete="off" spellCheck={false} />
                </label>
                <div className="a-zeile-rechts">
                  <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setLInfo(null)}>
                    {t("admin.pa_abbrechen")}
                  </button>
                  <button type="button" className="a-knopf klein a-gefahr" disabled={laeuft || !lInfo.tage || lBestaetigung.trim() !== lInfo.bestaetigung} onClick={loeschen}>
                    {t("admin.app_gen_loeschen_knopf")}
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      </details>
    </section>
  );
}
