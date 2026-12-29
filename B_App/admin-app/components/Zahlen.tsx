"use client";
// Sprint 45-01d1: Betrieb › Zahlen – prijenos kartice „Statistik“ iz starog admina (Sprint 22), iste brojke iz istih funkcija:
// admin_statistik (pločice, dijagram, tijek, igre), admin_fahrscheine (karte po danu). 45-K1b: brojke dolaze iz brojača dana
// (današnji redak uživo, stari dani zaključeni noću) – ništa se ne računa iz vožnji, „Zeitraum neu berechnen“ je ukinut.
// Samo zbrojevi po danu – nikad pojedinačni igrači. Partneri (zakupi, izvještaji) su u Betrieb › Partner (45-01d2).
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, useAdmin } from "@/lib/admin";
import { zeit } from "@/lib/antworten";
import { Gruppe } from "./Gruppe";
import { Tipp } from "./Tipp";
import { aktuelleZone, fmtDatum, fmtZahl, intlSprache, t, type TextKey } from "@web/lib/texte";
import { IgraIme, igraTekst, igreRedom } from "@/lib/igre";

type Zeile = Record<string, number | string | null> & { periode: string };
type Daten = {
  von: string;
  bis: string;
  gruppe: "tag" | "woche" | "monat";
  spiel: string;
  stand: string | null;
  tage_im_snapshot: number;
  kennzahlen: Record<string, number | null>;
  rueckkehr: Record<string, number | null>;
  zeilen: Zeile[];
  spiele: { name: string; spieler: number; fahrten: number }[];
};
type Karten = { bestand: Record<string, number> | null; tage: Record<string, number | string>[] };

const START = "2026-11-16"; // Tag 1
type Dolasci = { ukupno: number; izvori: { izvor: string; danas: number; n: number }[]; zemlje: { zemlja: string; danas: number; n: number }[] }; // 109-10
const OGLAS_LINK = "https://wieweit.com/?von=tiktok"; // texte:ignore – primjer poveznice
const IZVOR_TEKST: Record<string, TextKey> = { izravno: "admin.dol_izravno", druge: "admin.dol_druge" };
const SPALTEN: [string, TextKey][] = [
  ["periode", "admin.st_sp_periode"], ["tage", "admin.st_sp_tage"], ["aktive_schnitt", "admin.st_sp_aktive_schnitt"], ["aktive_gesamt", "admin.st_sp_aktive_gesamt"],
  ["neue", "admin.st_sp_neue"], ["gaeste_schnitt", "admin.st_sp_gaeste_schnitt"], ["angemeldet_schnitt", "admin.st_sp_angemeldet_schnitt"], ["fahrten", "admin.st_sp_fahrten"],
  ["km_schnitt", "admin.st_sp_km_schnitt"], ["proz_schnitt", "admin.st_sp_proz_schnitt"], ["perfekt", "admin.st_sp_perfekt"],
  ["duell_spieler_schnitt", "admin.st_sp_duell_spieler_schnitt"], ["duelle_neu", "admin.st_sp_duelle_neu"], ["duelle_beendet", "admin.st_sp_duelle_beendet"],
  ["antworten_neu", "admin.st_sp_antworten_neu"], ["moderiert", "admin.st_sp_moderiert"], ["ligen_neu", "admin.st_sp_ligen_neu"], ["liga_beitritte", "admin.st_sp_liga_beitritte"],
];
const MIT_KOMMA = ["aktive_schnitt", "gaeste_schnitt", "angemeldet_schnitt", "duell_spieler_schnitt", "km_schnitt", "proz_schnitt"];
const FS_SPALTEN: [string, TextKey][] = [
  ["tag", "admin.fs_tag"], ["frei", "admin.fs_frei"], ["abo", "admin.fs_abo"], ["pakete", "admin.fs_pakete"],
  ["verbraucht", "admin.fs_verbraucht"], ["zurueck", "admin.fs_zurueck"],
  ["frei_gruppe", "admin.fs_frei_gruppe"], ["abo_gruppe", "admin.fs_abo_gruppe"], ["verbraucht_gruppe", "admin.fs_verbraucht_gruppe"],
  ["fruehzug", "admin.fs_fruehzug"], ["pendlerzug", "admin.fs_pendlerzug"], ["mittagszug", "admin.fs_mittagszug"], ["feierabendzug", "admin.fs_feierabendzug"],
  ["gruppen", "admin.fs_gruppen"], ["gruppen_eingeladen", "admin.fs_gruppen_eingeladen"],
];

const zahl = (v: unknown, nachkomma = 0) => (v === null || v === undefined || v === "" ? "–" : fmtZahl(Number(v), { maximumFractionDigits: nachkomma, minimumFractionDigits: 0 }));
const proz = (v: unknown) => (v === null || v === undefined ? "–" : t("admin.prozent", { n: zahl(v, 1) }));
const tagIso = (verschiebung: number) => new Intl.DateTimeFormat("sv-SE", { timeZone: aktuelleZone() }).format(Date.now() + verschiebung * 86_400_000);
const mittag = (d: string) => new Date(`${d}T12:00:00Z`);
const tagText = (d: string) => fmtDatum(mittag(d), { day: "2-digit", month: "2-digit", year: "numeric" });
function periodeText(z: Zeile, gruppe: Daten["gruppe"]) {
  if (gruppe === "tag") return tagText(z.periode);
  if (gruppe === "monat") return mittag(z.periode).toLocaleDateString(intlSprache(), { month: "long", year: "numeric", timeZone: "UTC" });
  return t("admin.st_kw_ab", { datum: tagText(z.periode) });
}

export default function Zahlen() {
  const { spiel: kopfSpiel } = useAdmin();
  const [von, setVon] = useState(() => (tagIso(-29) < START ? START : tagIso(-29)));
  const [bis, setBis] = useState(() => tagIso(0));
  const [gruppe, setGruppe] = useState<Daten["gruppe"]>("tag");
  const [spiel, setSpiel] = useState<string | null>(null); // null = popis igara se još učitava (statistika se tada ne traži)
  const [spiele, setSpiele] = useState<{ spiel: string; name: string }[]>([]);
  const [d, setD] = useState<Daten | null>(null);
  const [fs, setFs] = useState<Karten | null>(null);
  const [dol, setDol] = useState<Dolasci | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [filterAuf, setFilterAuf] = useState(false); // 73-10: na mobitelu polja filtra sklopljena (brzi rasponi uvijek vidljivi)

  // popis igara i liga za izbor; igra iz zaglavlja je zadana (44-06)
  useEffect(() => {
    rpc<{ spiel: string; name: string }[]>("admin_statistik_spiele")
      .then((l) => {
        setSpiele(l);
        setSpiel(kopfSpiel && l.some((s) => s.spiel === kopfSpiel) ? kopfSpiel : "alle");
      })
      .catch((e) => {
        setSpiel("alle");
        setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
      });
  }, [kopfSpiel]);

  // Statistika je težak upit: nikad dva istodobno. Traži se tek kad je izbor poznat i kratko nakon zadnje promjene filtra;
  // isti izbor se ne traži dvaput (u razvoju React pokreće efekte dvaput), a odgovor na stari izbor se odbacuje.
  const zuletzt = useRef("");
  const laden = useCallback(
    async (erzwingen = false) => {
      if (spiel === null) return;
      const schluessel = `${von}|${bis}|${gruppe}|${spiel}`;
      if (!erzwingen && zuletzt.current === schluessel) return;
      zuletzt.current = schluessel;
      setLaeuft(true);
      try {
        const x = await rpc<Daten>("admin_statistik", { p_von: von, p_bis: bis, p_gruppe: gruppe, p_spiel: spiel });
        if (zuletzt.current !== schluessel) return;
        setD(x);
        setMeldung(null);
        // karte: tek nakon statistike, zasebno – greška ovdje ne skriva statistiku
        setFs(await rpc<Karten>("admin_fahrscheine", { p_von: von, p_bis: bis }).catch(() => null));
        setDol(await rpc<Dolasci>("admin_dolasci", { p_von: von, p_bis: bis }).catch(() => null));
      } catch (e) {
        if (zuletzt.current === schluessel) {
          zuletzt.current = ""; // ponovni pokušaj istog izbora je dopušten
          setMeldung({ text: e instanceof Error ? e.message : String(e), fehler: true });
        }
      } finally {
        if (zuletzt.current === schluessel || zuletzt.current === "") setLaeuft(false);
      }
    },
    [von, bis, gruppe, spiel],
  );
  useEffect(() => {
    const z = window.setTimeout(() => laden(), 400);
    return () => window.clearTimeout(z);
  }, [laden]);

  const zeitraum = (tage: number) => {
    setBis(tagIso(0));
    setVon(tage && tagIso(-(tage - 1)) > START ? tagIso(-(tage - 1)) : START);
  };

  function csv() {
    if (!d) return;
    const esc = (v: unknown) => {
      const s = v === null || v === undefined ? "" : String(v);
      return /[;"\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
    };
    const dez = (v: unknown) => esc(typeof v === "number" ? String(v).replace(".", ",") : v);
    const zeilen = [SPALTEN.map(([, k]) => t(k)).join(";")];
    for (const z of d.zeilen) zeilen.push(SPALTEN.map(([sp]) => dez(z[sp])).join(";"));
    zeilen.push("", t("admin.csv_kennzahl"));
    for (const [n, v] of Object.entries({ ...d.kennzahlen, ...Object.fromEntries(Object.entries(d.rueckkehr).map(([a, b]) => [`rueckkehr_${a}`, b])) })) zeilen.push(`${n};${dez(v)}`);
    zeilen.push("", t("admin.csv_spiele"), ...d.spiele.map((s) => `${esc(s.name)};${s.spieler};${s.fahrten}`));
    const url = URL.createObjectURL(new Blob(["﻿" + zeilen.join("\r\n")], { type: "text/csv;charset=utf-8" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = `wieweit-statistik_${d.spiel}_${d.von}_${d.bis}_${d.gruppe}.csv`;
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  }

  const k = d?.kennzahlen ?? {};
  const r = d?.rueckkehr ?? {};
  const alle = d?.spiel === "alle";
  const spielName = !spiel || spiel === "alle" ? t("admin.alle_spiele") : igraTekst(spiel, spiele.find((s) => s.spiel === spiel)?.name);
  const kacheln: ([TextKey, string, string?] | null)[] = d
    ? [
        ["admin.k1", zahl(k.dau_heute), t("admin.k1_u")],
        ["admin.k2", zahl(k.dau_schnitt_30, 1), t("admin.k2_u")],
        ["admin.k3", zahl(k.wau), t("admin.k3_u")],
        ["admin.k4", zahl(k.mau), t("admin.k4_u")],
        ["admin.k5", proz(k.klebrigkeit), t("admin.k5_u")],
        ["admin.k6", zahl(k.spieler_gesamt), t("admin.k6_u")],
        ["admin.k7", zahl(k.neue_zeitraum)],
        ["admin.k8", zahl(k.fahrten_zeitraum)],
        alle ? ["admin.k9", zahl(k.duelle_zeitraum)] : null,
        ["admin.k10", proz(r.d1), r.d1 == null ? t("admin.noch_keine_daten") : t("admin.von_neuen", { n: zahl(r.d1_n) })], // 73-10
        ["admin.k11", proz(r.d7), r.d7 == null ? t("admin.noch_keine_daten") : t("admin.von_neuen", { n: zahl(r.d7_n) })], // 73-10
        ["admin.k12", proz(r.d30), r.d30 == null ? t("admin.noch_keine_daten") : t("admin.von_neuen", { n: zahl(r.d30_n) })], // 73-10
        alle ? ["admin.k13", `${zahl(k.serie_7)} / ${zahl(k.serie_30)}`, t("admin.k13_u")] : null,
        alle ? ["admin.k14", zahl(k.ligen_aktiv), t("admin.n_mitglieder", { n: zahl(k.liga_mitglieder) })] : null,
        alle ? ["admin.k15", zahl(k.abo_aktiv)] : null,
      ]
    : [];
  const b = fs?.bestand ?? {};

  return (
    <Gruppe bereich="betrieb">
      <div className="a-werkzeuge a-nicht-drucken">
        <h2 className="a-zwischentitel">{t("admin.app_zahlen")}</h2>
        <Tipp text={t("admin.app_tipp_zahlen")} label={t("tipp.was_ist", { name: t("admin.app_zahlen") })} />
      </div>

      <div className={filterAuf ? "a-karte a-filter a-nicht-drucken a-z-filter auf" : "a-karte a-filter a-nicht-drucken a-z-filter"}>
        <button type="button" className="a-knopf klein a-z-filter-knopf" aria-expanded={filterAuf} onClick={() => setFilterAuf(!filterAuf)}>
          {t("admin.app_filter")} {filterAuf ? "▴" : "▾"}
        </button>
        <label>
          <span>{t("admin.von")}</span>
          <input type="date" min={START} value={von} onChange={(e) => setVon(e.target.value)} />
        </label>
        <label>
          <span>{t("admin.bis")}</span>
          <input type="date" min={START} value={bis} onChange={(e) => setBis(e.target.value)} />
        </label>
        <label>
          <span>{t("admin.gruppierung")}</span>
          <select value={gruppe} onChange={(e) => setGruppe(e.target.value as Daten["gruppe"])}>
            <option value="tag">{t("admin.sp_tag")}</option>
            <option value="woche">{t("admin.woche")}</option>
            <option value="monat">{t("ligen.monat")}</option>
          </select>
        </label>
        <label>
          <span>{t("admin.spiel")}</span>
          <select value={spiel ?? "alle"} onChange={(e) => setSpiel(e.target.value)}>
            <option value="alle">{t("admin.alle_spiele")}</option>
            {igreRedom(spiele, (s) => s.spiel, (s) => s.name).map((s) => (
              <option key={s.spiel} value={s.spiel}>
                {igraTekst(s.spiel, s.name)}
              </option>
            ))}
          </select>
        </label>
        <div className="a-zeile-rechts">
          {([7, 30, 90, 0] as const).map((n) => (
            <button key={n} type="button" className="a-knopf klein" onClick={() => zeitraum(n)}>
              {t(n === 7 ? "admin.t7" : n === 30 ? "admin.t30" : n === 90 ? "admin.t90" : "admin.seit_start")}
            </button>
          ))}
          <button type="button" className="a-knopf klein" onClick={csv} disabled={!d}>
            {t("admin.csv_excel")}
          </button>
          <button type="button" className="a-knopf klein" onClick={() => window.print()} disabled={!d}>
            {t("admin.drucken")}
          </button>
        </div>
      </div>

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}
      {!d ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <div>
            <h3 className="a-zwischentitel">{`${spielName} · ${tagText(d.von)} – ${tagText(d.bis)}`}</h3>
            <p className="a-leise a-klein">
              {laeuft ? t("admin.st_laedt") : d.stand ? t("admin.st_stand", { zeit: zeit(d.stand), n: d.tage_im_snapshot }) : t("admin.st_stand_leer")}
            </p>
          </div>

          <div className="a-kacheln a-kacheln-viele">
            {kacheln.map((x) =>
              x ? (
                <div key={x[0]} className="a-karte a-kachel">
                  <span className="a-leise">{t(x[0])}</span>
                  <b>{x[1]}</b>
                  {x[2] ? <span className="a-leise">{x[2]}</span> : null}
                </div>
              ) : null,
            )}
          </div>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t(d.gruppe === "tag" ? "admin.diagramm_tag" : d.gruppe === "woche" ? "admin.diagramm_woche" : "admin.diagramm_monat")}</h3>
            <Diagramm d={d} />
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.verlauf")}</h3>
            <div className="a-tab-scroll">
              <table className="a-tab">
                <thead>
                  <tr>
                    {SPALTEN.map(([sp, key]) => (
                      <th key={sp}>{t(key)}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {[...d.zeilen].reverse().map((z) => (
                    <tr key={z.periode}>
                      {SPALTEN.map(([sp]) => (
                        <td key={sp}>{sp === "periode" ? periodeText(z, d.gruppe) : zahl(z[sp], MIT_KOMMA.includes(sp) ? 1 : 0)}</td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.spiele_zeitraum")}</h3>
            <p className="a-leise a-klein">{t("admin.spiele_hinweis")}</p>
            <table className="a-tab">
              <thead>
                <tr>
                  <th>{t("admin.spiel")}</th>
                  <th>{t("admin.app_spieler_tag")}</th>
                  <th>{t("admin.st_sp_fahrten")}</th>
                </tr>
              </thead>
              <tbody>
                {d.spiele.map((s) => (
                  <tr key={s.name}>
                    {/* 107-08: baza daje samo naziv; kod nacionalne igre to je šifra */}
                    <td>
                      <IgraIme id={spiele.find((x) => x.name === s.name)?.spiel ?? s.name} naziv={s.name} />
                    </td>
                    <td>{zahl(s.spieler)}</td>
                    <td>{zahl(s.fahrten)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.fs_titel")}</h3>
            <p className="a-leise a-klein">{t("admin.fs_hinweis")}</p>
            {fs && (
              <>
                <div className="a-kacheln">
                  <div className="a-kachel">
                    <span className="a-leise">{t("admin.fs_bestand")}</span>
                    <b>{zahl((b.frei || 0) + (b.abo || 0) + (b.paket || 0))}</b>
                    <span className="a-leise">{t("admin.fs_bestand_u", { frei: zahl(b.frei), abo: zahl(b.abo), paket: zahl(b.paket) })}</span>
                  </div>
                  <div className="a-kachel">
                    <span className="a-leise">{t("admin.fs_bestand_gruppe")}</span>
                    <b>{zahl((b.frei_gruppe || 0) + (b.abo_gruppe || 0) + (b.paket_gruppe || 0))}</b>
                    <span className="a-leise">{t("admin.fs_bestand_u", { frei: zahl(b.frei_gruppe), abo: zahl(b.abo_gruppe), paket: zahl(b.paket_gruppe) })}</span>
                  </div>
                  <div className="a-kachel">
                    <span className="a-leise">{t("admin.fs_spieler")}</span>
                    <b>{zahl(b.spieler)}</b>
                  </div>
                </div>
                <div className="a-tab-scroll">
                  <table className="a-tab">
                    <thead>
                      <tr>
                        {FS_SPALTEN.map(([sp, key]) => (
                          <th key={sp}>{t(key)}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {[...fs.tage].reverse().map((z) => (
                        <tr key={String(z.tag)}>
                          {FS_SPALTEN.map(([sp]) => (
                            <td key={sp}>{sp === "tag" ? tagText(String(z.tag)) : zahl(z[sp])}</td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </>
            )}
          </section>

          {/* 109-10: dolasci po izvoru (broji Worker, samo dnevni zbroj; ne ovisi o izabranoj igri) */}
          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.dol_titel")}</h3>
            <p className="a-leise a-klein">{t("admin.dol_hinweis", { link: OGLAS_LINK })}</p>
            {!dol?.izvori.length ? (
              <p className="a-leise">{t("admin.noch_keine_daten")}</p>
            ) : (
              <div className="a-tab-scroll">
                {[
                  { kopf: "admin.dol_izvor" as TextKey, zeilen: dol.izvori.map((x) => ({ k: x.izvor, ime: IZVOR_TEKST[x.izvor] ? t(IZVOR_TEKST[x.izvor]) : x.izvor, danas: x.danas, n: x.n })) },
                  { kopf: "admin.dol_stranica" as TextKey, zeilen: dol.zemlje.map((x) => ({ k: x.zemlja, ime: x.zemlja ? `/${x.zemlja}/` : t("admin.dol_naslovnica"), danas: x.danas, n: x.n })) },
                ].map((tab) => (
                  <table key={tab.kopf} className="a-tab">
                    <thead>
                      <tr>
                        <th>{t(tab.kopf)}</th>
                        <th>{t("admin.dol_danas")}</th>
                        <th>{t("admin.dol_razdoblje")}</th>
                      </tr>
                    </thead>
                    <tbody>
                      {tab.zeilen.map((x) => (
                        <tr key={x.k}>
                          <td>{x.ime}</td>
                          <td>{zahl(x.danas)}</td>
                          <td>{zahl(x.n)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                ))}
              </div>
            )}
            <p className="a-leise a-klein">{t("admin.nacht_hinweis")}</p>
          </section>
        </>
      )}
    </Gruppe>
  );
}

// jedna serija (aktivni po razdoblju): linija + točke, naslov imenuje seriju (bez legende); vrijednost u <title> točke
function Diagramm({ d }: { d: Daten }) {
  const punkte = d.zeilen.map((z) => ({ z, y: Number(d.gruppe === "tag" ? z.aktive_schnitt : z.aktive_gesamt) || 0 }));
  if (!punkte.length) return <p className="a-leise">{t("admin.keine_daten")}</p>;
  const B = 900, H = 240, L = 44, R = 12, O = 12, U = 28;
  const maxY = Math.max(1, ...punkte.map((p) => p.y));
  const stufe = Math.pow(10, Math.floor(Math.log10(maxY)));
  const top = Math.ceil(maxY / stufe) * stufe;
  const xs = (i: number) => L + (punkte.length === 1 ? (B - L - R) / 2 : (i * (B - L - R)) / (punkte.length - 1));
  const ys = (v: number) => O + (H - O - U) * (1 - v / top);
  const jede = Math.max(1, Math.ceil(punkte.length / 8));
  const kurz = (z: Zeile) => (d.gruppe === "tag" ? fmtDatum(mittag(z.periode), { day: "2-digit", month: "2-digit" }) : periodeText(z, d.gruppe));
  return (
    <svg viewBox={`0 0 ${B} ${H}`} className="a-diagramm" role="img" aria-label={t(d.gruppe === "tag" ? "admin.diagramm_tag" : d.gruppe === "woche" ? "admin.diagramm_woche" : "admin.diagramm_monat")}>
      {[0, 1, 2, 3, 4].map((i) => {
        const v = (top * i) / 4;
        return (
          <g key={i}>
            <line x1={L} x2={B - R} y1={ys(v)} y2={ys(v)} className="a-dg-gitter" />
            <text x={L - 6} y={ys(v) + 4} className="a-dg-achse" textAnchor="end">
              {zahl(v, 1)}
            </text>
          </g>
        );
      })}
      {punkte.map((p, i) =>
        i % jede === 0 || i === punkte.length - 1 ? (
          <text key={p.z.periode} x={xs(i)} y={H - 8} className="a-dg-achse" textAnchor="middle">
            {kurz(p.z)}
          </text>
        ) : null,
      )}
      <polyline points={punkte.map((p, i) => `${xs(i)},${ys(p.y)}`).join(" ")} className="a-dg-linie" />
      {punkte.map((p, i) => (
        <g key={p.z.periode} className="a-dg-punkt">
          <title>{t("admin.punkt_titel", { periode: periodeText(p.z, d.gruppe), n: zahl(p.y, 1) })}</title>
          <circle cx={xs(i)} cy={ys(p.y)} r={12} className="a-dg-treffer" />
          <circle cx={xs(i)} cy={ys(p.y)} r={4} className="a-dg-marke" />
        </g>
      ))}
    </svg>
  );
}
