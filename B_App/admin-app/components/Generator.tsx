"use client";
// Sprint 61-03 … 61-03c (odluke Kresimira 4. 12. 2026): Inhalte › Bestand – plan igre iz admina, bez chata i bez prčkanja po kodu.
// Stanje: admin_generator_stand (trase, paketi, mreža) i admin_plan_pruefen (problemi plana – svaki s gumbom koji ga rješava).
// Radnje (sve u dnevniku admina):
//   Tage erzeugen     – admin_tage_erzeugen(ab, bis, ersetzen): dan = trasa dana + sljedeći paket; dan s vožnjama se nikad ne mijenja
//   Strecken          – Edge Function fahrt, radnja „trassen“: najprije rupe od Taga 1, zatim N novih dana (mreža iz baze)
//   Fragenpakete      – 70-03: po ciljnoj skupini – admin_pakete_ersetzen (buduće pakete iznova) / admin_pakete_erzeugen (novi krug);
//                       izdanja skupine: admin_zielgruppe_izdanja_setzen; pregled: admin_zielgruppen_uebersicht
//   Tage löschen      – admin_tage_loeschen_info / admin_tage_loeschen: nepovratno (i vožnje na tim danima), potvrda upisom početnog datuma
// Noću baza sama slaže 30 dana unaprijed (pg_cron wieweit-tage-erzeugen).
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn } from "@web/lib/texte";

type Stand = {
  id: string;
  trassen_bis: string | null;
  trassen_tage: number;
  pakete: number;
  runden: number;
  letzter_tag: number | null;
  fragen_bereit: number;
  netz_orte?: number;
  netz_kanten?: number;
  trasse?: { min_km: number; max_km: number; min_luft: number };
};
type Pruefung = {
  start: string | null;
  heute: string;
  trassen_bis: string | null;
  plan_bis: string | null;
  trassen_luecken: { anzahl: number; daten: string[] };
  tage_luecken: { anzahl: number; daten: string[]; ohne_trasse: number };
  falsch_nummeriert: { anzahl: number; ab: string | null; bis: string | null; fahrten: number };
  pakete_frei: number;
};
type LoeschInfo = { tage: number; fahrten: number; spieler: number; bestaetigung: string };
// 70-03: sve ciljne skupine – izabrana skupina određuje izdanja i pakete; igra za dane koristi spiel_zielgruppe
type Gruppe = {
  id: string;
  name: string;
  sprache: string;
  aktiv: boolean;
  izdanja: string[];
  fragen: number;
  pakete: number;
  runden: number;
  genutzt: number;
  verfuegbar: { edition: string; name: string; fragen: number }[];
};
type ZgUebersicht = { spiel_zielgruppe: string | null; gruppen: Gruppe[] };
type Meldung = { text: string; fehler?: boolean };

const TAG_MS = 86_400_000;
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", timeZone: "UTC" });
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const tageZwischen = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / TAG_MS);
const beispiele = (d: string[], n: number) => d.map(kurz).join(", ") + (n > d.length ? " …" : "");

export default function Generator({ spiel, geaendert }: { spiel: string; geaendert: () => void }) {
  const [s, setS] = useState<Stand | null>(null);
  const [p, setP] = useState<Pruefung | null>(null);
  const [zg, setZg] = useState<ZgUebersicht | null>(null);
  const [zgWahl, setZgWahl] = useState("");
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  // Tage erzeugen
  const [ab, setAb] = useState("");
  const [bis, setBis] = useState("");
  const [ersetzen, setErsetzen] = useState(false);
  // Strecken
  const [streckenTage, setStreckenTage] = useState(100);
  // Tage löschen
  const [loeschenOffen, setLoeschenOffen] = useState(false);
  const [lAb, setLAb] = useState("");
  const [lBis, setLBis] = useState("");
  const [lInfo, setLInfo] = useState<LoeschInfo | null>(null);
  const [lDanach, setLDanach] = useState(true);
  const [lBestaetigung, setLBestaetigung] = useState("");

  const laden = useCallback(() => {
    Promise.all([
      rpc<Stand[]>("admin_generator_stand", { p_spiel: spiel }),
      rpc<Pruefung>("admin_plan_pruefen", { p_spiel: spiel }),
      rpc<ZgUebersicht>("admin_zielgruppen_uebersicht", { p_spiel: spiel }),
    ])
      .then(([st, pr, z]) => {
        setS(st[0] ?? null);
        setP(pr);
        setZg(z);
        setZgWahl((x) => x || z.spiel_zielgruppe || z.gruppen[0]?.id || "");
        setAb((x) => x || pr.heute);
        setBis((x) => x || plus(pr.heute, 30));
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
  // 61-03d: u dijelovima od 10 dana (jedan poziv baze ostaje kratak – vremensko ograničenje za admina), rezultati se zbrajaju
  const tageInTeilen = async (von: string, bisD: string, neu: boolean) => {
    const summe: Record<string, number> = {};
    for (let a = von; a <= bisD; a = plus(a, 10)) {
      const b = plus(a, 9) < bisD ? plus(a, 9) : bisD;
      const r = await rpc<Record<string, number>>("admin_tage_erzeugen", { p_spiel: spiel, p_ab: a, p_bis: b, p_ersetzen: neu });
      for (const [k, n] of Object.entries(r)) summe[k] = (summe[k] ?? 0) + n;
    }
    return tageText(summe);
  };
  const tageErzeugen = (von: string, bisD: string, neu: boolean) => ausfuehren(() => tageInTeilen(von, bisD, neu));
  // greška Edge Function dolazi kao JSON { fehler }
  const strecken = (dazu: number) =>
    ausfuehren(async () => {
      const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "trassen", spiel, tage: dazu } });
      if (error) {
        const ctx = (error as { context?: Response }).context;
        const grund = ctx ? await ctx.json().then((x: { fehler?: string }) => x.fehler).catch(() => null) : null;
        throw new Error(grund ?? error.message);
      }
      const r = data as { neu: number; luecken: number; bis: string | null };
      return r.neu ? t("admin.app_gen_strecken_ergebnis", { n: fmtZahl(r.neu), luecken: fmtZahl(r.luecken), bis: datum(r.bis) }) : t("admin.app_gen_strecken_nichts");
    });
  // 70-03: paketi izabrane ciljne skupine – zamjena budućih paketa, novi krug, izdanja (spremaju se odmah)
  const gruppe = zg?.gruppen.find((g) => g.id === zgWahl) ?? null;
  const pakete = () =>
    ausfuehren(async () => t("admin.app_gen_pakete_ergebnis", { n: fmtZahl(await rpc<number>("admin_pakete_erzeugen", { p_spiel: spiel, p_zielgruppe: zgWahl })) }));
  const izdanjeUmschalten = (ed: string, an: boolean) =>
    gruppe &&
    ausfuehren(async () => {
      const neu = an ? [...gruppe.izdanja, ed].sort() : gruppe.izdanja.filter((x) => x !== ed);
      await rpc("admin_zielgruppe_izdanja_setzen", { p_zielgruppe: gruppe.id, p_izdanja: neu });
      return t("admin.app_gen_pk_izdanja_gespeichert");
    });
  const paketeErsetzen = () =>
    ausfuehren(async () => {
      const r = await rpc<{ neu: number; behalten: number }>("admin_pakete_ersetzen", { p_spiel: spiel, p_zielgruppe: zgWahl });
      return t("admin.app_gen_pk_ersetzen_ergebnis", { behalten: fmtZahl(r.behalten), n: fmtZahl(r.neu) });
    });

  // brisanje: najprije pregled (koliko dana, vožnji, igrača), zatim potvrda upisom početnog datuma
  function loeschenVorbereiten(von: string, bisD: string) {
    setLoeschenOffen(true);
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
      if (lDanach) text += " " + (await tageInTeilen(lAb, lBis, false));
      setLoeschenOffen(false);
      setLInfo(null);
      return text;
    });

  if (!s || !p) return meldung ? <p className="a-meldung">{meldung.text}</p> : null;

  // problemi plana – redom kako se rješavaju (trase → stari dani → dani → doseg)
  const planTage = p.plan_bis ? tageZwischen(p.heute, p.plan_bis) : -1;
  const probleme: { text: string; knopf: string; aktion: () => void; gefahr?: boolean }[] = [];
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
      aktion: () => tageErzeugen(p.tage_luecken.daten[0], p.plan_bis && p.plan_bis > p.heute ? p.plan_bis : plus(p.heute, 30), false),
    });
  if (planTage < 14)
    probleme.push({
      text: planTage < 0 ? t("admin.app_gen_p_kein_plan") : tn("admin.app_gen_p_plan", planTage),
      knopf: t("admin.app_gen_p_plan_knopf"),
      aktion: () => tageErzeugen(p.heute, plus(p.heute, 30), false),
    });
  const trassenTage = p.trassen_bis ? tageZwischen(p.heute, p.trassen_bis) : -1;
  if (trassenTage < 60)
    probleme.push({ text: tn("admin.app_gen_p_strecken", Math.max(0, trassenTage)), knopf: t("admin.app_gen_strecken_knopf"), aktion: () => strecken(streckenTage) });

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.app_gen_titel")}</h3>
        <Tipp text={t("admin.app_gen_hinweis")} label={t("tipp.was_ist", { name: t("admin.app_gen_titel") })} />
      </div>

      {/* 70-03: najprije postavke paketa – ciljna skupina i izdanja iz kojih se slažu paketi */}
      {zg && gruppe && (
        <>
          <h4 className="a-zwischentitel">{t("admin.app_gen_pk_postavke")}</h4>
          <div className="a-filter">
            <label>
              <span>{t("admin.app_gen_pk_skupina")}</span>
              <select value={zgWahl} onChange={(e) => setZgWahl(e.target.value)}>
                {zg.gruppen.map((g) => (
                  <option key={g.id} value={g.id}>
                    {t("admin.app_gen_pk_skupina_opt", { id: g.id, name: g.name, n: fmtZahl(g.fragen) })}
                    {g.id === zg.spiel_zielgruppe ? " " + t("admin.app_gen_pk_igra") : ""}
                  </option>
                ))}
              </select>
            </label>
            <div className="a-stapel">
              <span className="a-leise a-klein">{t("admin.app_gen_pk_izdanja")}</span>
              {gruppe.verfuegbar.map((e) => (
                <label key={e.edition} className="a-zeile">
                  <input type="checkbox" disabled={laeuft} checked={gruppe.izdanja.includes(e.edition)} onChange={(ev) => izdanjeUmschalten(e.edition, ev.target.checked)} />{" "}
                  {t("admin.app_gen_pk_izdanje_n", { name: e.name, n: fmtZahl(e.fragen) })}
                </label>
              ))}
            </div>
          </div>
          <p className="a-leise a-klein">
            {gruppe.izdanja.length ? t("admin.app_gen_pk_izdanja_info") : t("admin.app_gen_pk_izdanja_sve")}
            {gruppe.id !== zg.spiel_zielgruppe ? " " + t("admin.app_gen_pk_andere", { name: zg.gruppen.find((g) => g.id === zg.spiel_zielgruppe)?.name ?? "–" }) : ""}
          </p>
        </>
      )}

      <div className="a-kacheln a-kacheln-3">
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_pruefung")}</span>
          <b className={probleme.length ? "a-warn" : undefined}>{probleme.length ? tn("admin.app_gen_hinweise", probleme.length) : t("admin.app_gen_ok")}</b>
          <span className="a-leise">{p.start ? t("admin.app_gen_start", { datum: datum(p.start) }) : "–"}</span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_trassen")}</span>
          <b className={trassenTage < 60 ? "a-warn" : undefined}>{datum(s.trassen_bis)}</b>
          <span className="a-leise">
            {t("admin.app_gen_trassen_u", { n: fmtZahl(s.trassen_tage) })}
            {s.netz_orte != null ? ` · ${t("admin.app_gen_netz", { orte: fmtZahl(s.netz_orte), kanten: fmtZahl(s.netz_kanten ?? 0) })}` : ""}
          </span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_pk_kachel", { id: gruppe?.id ?? "–" })}</span>
          <b className={gruppe && gruppe.pakete - gruppe.genutzt < 1 ? "a-warn" : undefined}>{fmtZahl(gruppe ? Math.max(0, gruppe.pakete - gruppe.genutzt) : 0)}</b>
          <span className="a-leise">
            {t("admin.app_gen_pk_kachel_u", { n: fmtZahl(gruppe?.pakete ?? 0), runden: fmtZahl(gruppe?.runden ?? 0), fragen: fmtZahl(gruppe?.fragen ?? 0) })}
          </span>
        </div>
      </div>

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}

      {/* provjera plana: svaki problem s gumbom koji ga rješava */}
      {probleme.length === 0 ? (
        <p className="a-hinweisbox gruen">{t("admin.app_gen_alles_ok")}</p>
      ) : (
        <div className="a-stapel">
          {probleme.map((x) => (
            <div key={x.text} className="a-hinweisbox">
              <div className="a-nav-zeile">
                <span>{x.text}</span>
                <button type="button" className={x.gefahr ? "a-knopf klein" : "a-knopf klein haupt"} disabled={laeuft} onClick={x.aktion}>
                  {x.knopf}
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      <h4 className="a-zwischentitel">{t("admin.app_gen_pakete_titel")}</h4>
      <div className="a-nav-zeile">
        <span className="a-leise a-klein">{t("admin.app_gen_pk_ersetzen_info")}</span>
        <button type="button" className="a-knopf haupt" disabled={laeuft || !gruppe?.fragen} onClick={paketeErsetzen}>
          {t("admin.app_gen_pk_ersetzen_knopf")}
        </button>
      </div>
      <div className="a-nav-zeile">
        <span className="a-leise a-klein">{t("admin.app_gen_pk_neu_info")}</span>
        <button type="button" className="a-knopf" disabled={laeuft || !gruppe?.fragen} onClick={pakete}>
          {t("admin.app_gen_pakete_knopf")}
        </button>
      </div>

      <h4 className="a-zwischentitel">{t("admin.app_gen_tage_titel")}</h4>
      <div className="a-filter">
        <label>
          <span>{t("admin.app_gen_ab")}</span>
          <input type="date" value={ab} onChange={(e) => setAb(e.target.value)} />
        </label>
        <label>
          <span>{t("admin.app_gen_bis")}</span>
          <input type="date" value={bis} min={ab} onChange={(e) => setBis(e.target.value)} />
        </label>
        <label className="a-zeile">
          <input type="checkbox" checked={ersetzen} onChange={(e) => setErsetzen(e.target.checked)} /> {t("admin.app_gen_ersetzen")}
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !ab || !bis || bis < ab} onClick={() => tageErzeugen(ab, bis, ersetzen)}>
            {t("admin.app_gen_tage_knopf")}
          </button>
        </div>
      </div>
      <p className="a-leise a-klein">{t("admin.app_gen_tage_info")}</p>

      <h4 className="a-zwischentitel">{t("admin.app_gen_strecken_titel")}</h4>
      <div className="a-filter">
        <label>
          <span>{t("admin.app_gen_strecken_label")}</span>
          <input className="a-schmal" type="number" min={0} max={800} value={streckenTage} onChange={(e) => setStreckenTage(Math.min(800, Math.max(0, Number(e.target.value) || 0)))} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf" disabled={laeuft || !s.netz_orte} onClick={() => strecken(streckenTage)}>
            {t("admin.app_gen_strecken_knopf")}
          </button>
        </div>
      </div>
      <p className="a-leise a-klein">
        {s.trasse ? t("admin.app_gen_strecken_regeln", { min: fmtZahl(s.trasse.min_km), max: fmtZahl(s.trasse.max_km), luft: fmtZahl(s.trasse.min_luft) }) + " " : ""}
        {t("admin.app_gen_strecken_info")}
      </p>

      <h4 className="a-zwischentitel">{t("admin.app_gen_loeschen_titel")}</h4>
      {!loeschenOffen ? (
        <div className="a-nav-zeile">
          <span className="a-leise a-klein">{t("admin.app_gen_loeschen_hinweis")}</span>
          <button type="button" className="a-knopf klein" onClick={() => loeschenVorbereiten(p.heute, p.heute)}>
            {t("admin.app_gen_loeschen_oeffnen")}
          </button>
        </div>
      ) : (
        <div className="a-hinweisbox a-stapel">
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
            <>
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
                  <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setLoeschenOffen(false)}>
                    {t("admin.pa_abbrechen")}
                  </button>
                  <button type="button" className="a-knopf klein a-gefahr" disabled={laeuft || !lInfo.tage || lBestaetigung.trim() !== lInfo.bestaetigung} onClick={loeschen}>
                    {t("admin.app_gen_loeschen_knopf")}
                  </button>
                </div>
              </div>
            </>
          )}
          {!lInfo && (
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf klein" onClick={() => setLoeschenOffen(false)}>
                {t("admin.pa_abbrechen")}
              </button>
            </div>
          )}
        </div>
      )}
    </section>
  );
}
