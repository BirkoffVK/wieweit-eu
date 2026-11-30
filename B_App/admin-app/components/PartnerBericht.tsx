"use client";
// Sprint 45-01d2b: Betrieb › Partner – izvještaji (prijenos iz starog admina, 37-09): izvještaj za partnera, osnova za račun (račun se izdaje
// izvan admina), CSV jednog zakupa i svih zakupa, Mediadaten. Iste funkcije baze (admin_partner_bericht, podaci iz admin_partner), isti tekstovi
// (admin.pa_*). Prikaz se prvo vidi na ekranu, „Drucken / PDF“ ispisuje samo njega (ostatak stranice ima a-nicht-drucken dok je otvoren).
import { rpc } from "@/lib/admin";
import { euro, fahrzeugName, fahrzeuge, kw, ligaName, prognose, status, tagKurz, tagPlus, tagText, wochenZahl, zahl } from "@/lib/partner";
import type { PartnerDaten } from "@/lib/partner";
import { aktuelleZone, fmtDatum, t } from "@web/lib/texte";

// odgovor admin_partner_bericht (partner_bericht, 37-09 / K7e); zaključan izvještaj dolazi kakav je spremljen
export type Bericht = {
  id: string;
  name: string;
  spiel: string;
  fahrzeug: string;
  logo_url: string | null;
  von: string;
  bis: string;
  wochen: number;
  notiz: string | null;
  stand: string;
  abgeschlossen?: string | null;
  tage: { datum: string; fahrt: number; start: number; klicks: number }[];
  fahrt: number;
  start: number;
  gesamt: number;
  klicks: number;
  spieler: number;
  preis_woche: number | null;
  tkp: number | null;
  garantie: number | null;
  betrag_fest: number | null;
  betrag_tkp: number | null;
  fehlend: number | null;
};
export type BerichtArt = "partner" | "rechnung";

export const berichtLaden = (id: string) => rpc<Bericht>("admin_partner_bericht", { p_id: id });

const zeit = (iso: string) => fmtDatum(new Date(iso), { dateStyle: "medium", timeStyle: "short", timeZone: aktuelleZone() });
const standText = (r: Bericht) => (r.abgeschlossen ? t("admin.pa_abgeschlossen_am", { zeit: zeit(r.abgeschlossen) }) : t("admin.pa_vorlaeufig", { datum: tagText(r.stand) }));
const rate = (k: number, a: number) => (a ? t("admin.prozent", { n: zahl((100 * k) / a, 2) }) : "–");
// naziv vozila bez znaka ispred (ako ga tekst ima)
const platzName = (fz: string) => fahrzeugName(fz).replace(/^[^\p{L}\p{N}]+\s*/u, "");

function Kachel({ titel, wert, unter }: { titel: string; wert: string; unter?: string }) {
  return (
    <div className="a-kachel">
      <span className="a-leise">{titel}</span>
      <b>{wert}</b>
      {unter && <span className="a-leise">{unter}</span>}
    </div>
  );
}

function Kopf({ titel, zeilen, logo, alt }: { titel: string; zeilen: string[]; logo?: string | null; alt?: string }) {
  return (
    <div className="a-bericht-kopf">
      <div>
        <h2>{titel}</h2>
        {zeilen.map((z) => (
          <p key={z} className="a-leise">
            {z}
          </p>
        ))}
      </div>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      {logo ? <img src={logo} alt={alt ?? ""} /> : null}
    </div>
  );
}

// ---------- izvještaj za partnera / osnova za račun ----------
export function BerichtAnsicht({ d, r, art }: { d: PartnerDaten; r: Bericht; art: BerichtArt }) {
  const kopf = (
    <Kopf
      titel={t(art === "rechnung" ? "admin.pa_r_titel" : "admin.pa_b_titel", { name: r.name })}
      zeilen={[
        t("admin.pa_b_kopf", { platz: fahrzeugName(r.fahrzeug), liga: ligaName(d, r.spiel), von: tagText(r.von), bis: tagText(r.bis), kw1: kw(r.von), kw2: kw(r.bis) }),
        standText(r),
      ]}
      logo={r.logo_url}
      alt={r.name}
    />
  );
  const garantie =
    r.garantie == null
      ? null
      : (r.fehlend ?? 0) > 0
        ? t(art === "rechnung" ? "admin.pa_r_fehlt" : "admin.pa_garantie_fehlt", { g: zahl(r.garantie), n: zahl(r.fehlend) })
        : t("admin.pa_garantie_ok", { g: zahl(r.garantie) });

  if (art === "rechnung") {
    const zeilen: [string, string][] = [
      [t("admin.pa_r_partner"), r.name],
      [t("admin.pa_r_leistung"), t("admin.pa_r_leistung_text", { platz: platzName(r.fahrzeug), liga: ligaName(d, r.spiel), n: r.wochen })],
      [t("admin.pa_r_zeitraum"), `${tagText(r.von)} – ${tagText(r.bis)} (${t("admin.pa_kw", { n: kw(r.von) })} – ${t("admin.pa_kw", { n: kw(r.bis) })})`],
      [t("admin.pa_k_gesamt"), t("admin.pa_k_gesamt_u2", { g: zahl(r.gesamt), f: zahl(r.fahrt), s: zahl(r.start) })],
      [t("admin.pa_k_spieler"), zahl(r.spieler)],
      [t("admin.pa_k_klicks"), zahl(r.klicks)],
    ];
    if (r.preis_woche != null) zeilen.push([t("admin.pa_r_fest"), t("admin.pa_r_fest_text", { preis: euro(r.preis_woche), n: r.wochen, summe: euro(r.betrag_fest) })]);
    if (r.tkp != null) zeilen.push([t("admin.pa_r_tkp"), t("admin.pa_r_tkp_text", { tkp: euro(r.tkp), g: zahl(r.gesamt), summe: euro(r.betrag_tkp) })]);
    if (garantie) zeilen.push([t("admin.pa_garantie"), garantie]);
    if (r.notiz) zeilen.push([t("admin.pa_notiz"), r.notiz]);
    return (
      <>
        {kopf}
        <table className="a-tab a-links a-rechnung">
          <tbody>
            {zeilen.map(([a, b]) => (
              <tr key={a}>
                <td>{a}</td>
                <td>{b}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <p className="a-leise a-klein">{t("admin.pa_r_fuss")}</p>
      </>
    );
  }
  return (
    <>
      {kopf}
      <div className="a-kacheln a-kacheln-3">
        <Kachel titel={t("admin.pa_k_gesamt")} wert={zahl(r.gesamt)} unter={t("admin.pa_k_gesamt_u", { f: zahl(r.fahrt), s: zahl(r.start) })} />
        <Kachel titel={t("admin.pa_k_spieler")} wert={zahl(r.spieler)} unter={t("admin.pa_k_spieler_u")} />
        <Kachel titel={t("admin.pa_k_klicks")} wert={zahl(r.klicks)} unter={t("admin.pa_k_rate", { r: rate(r.klicks, r.gesamt) })} />
      </div>
      {garantie && <p>{garantie}</p>}
      <table className="a-tab">
        <thead>
          <tr>
            <th>{t("admin.sp_tag")}</th>
            <th>{t("admin.pa_k_fahrt")}</th>
            <th>{t("admin.pa_k_start")}</th>
            <th>{t("admin.pa_k_klicks")}</th>
          </tr>
        </thead>
        <tbody>
          {r.tage.map((x) => (
            <tr key={x.datum}>
              <td>{tagText(x.datum)}</td>
              <td>{zahl(x.fahrt)}</td>
              <td>{zahl(x.start)}</td>
              <td>{zahl(x.klicks)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="a-leise a-klein">{t("admin.pa_b_fuss")}</p>
    </>
  );
}

// ---------- Mediadaten: prognoza, doseg, uređaji, sati, slobodni termini, cjenik (iz standardnog TKP-a) ----------
export function Mediadaten({ d }: { d: PartnerDaten }) {
  const tkp = d.konfig?.tkp_standard ? Number(d.konfig.tkp_standard) : null;
  const ws = d.wochen_spieler ?? [];
  const letzte4 = ws.slice(-4);
  const schnitt = letzte4.length ? Math.round(letzte4.reduce((s, w) => s + Number(w.spieler), 0) / letzte4.length) : 0;
  const ger = d.geraet ?? { mobil: 0, desktop: 0 };
  const gerSumme = Number(ger.mobil) + Number(ger.desktop);
  const startWoche = d.prognose_start.reduce((s, x) => s + Number(x.anzeigen), 0);
  const aktiv = d.buchungen.filter((b) => !b.storniert);
  const frei = (spiel: string, fz: string) =>
    d.wochen.filter((mo) => tagPlus(mo, 6) >= d.heute && !aktiv.some((b) => b.spiel === spiel && b.fahrzeug === fz && b.von <= tagPlus(mo, 6) && b.bis >= mo)).length;
  const stunden = (d.stunden ?? []).map(Number);
  const max = Math.max(1, ...stunden);
  const zeilen = d.spiele.flatMap((s) =>
    fahrzeuge(d)
      .map((fz) => ({ s, fz, p: prognose(d, s.id, fz) }))
      .filter((x) => x.p.gesamt || x.s.id === "de"),
  );
  // stupci po satu kao SVG (bez atributa style)
  const B = 24;
  const H = 110;
  return (
    <>
      <Kopf titel={t("admin.pa_m_titel")} zeilen={[t("admin.pa_m_kopf"), t("admin.stand", { zeit: zeit(new Date().toISOString()) })]} />
      <div className="a-kacheln a-kacheln-3">
        <Kachel titel={t("admin.pa_m_spieler_woche")} wert={zahl(schnitt)} unter={t("admin.pa_m_spieler_woche_u")} />
        <Kachel titel={t("admin.pa_m_start_woche")} wert={zahl(startWoche)} unter={t("admin.pa_m_start_woche_u")} />
        <Kachel titel={t("admin.pa_m_mobil")} wert={gerSumme ? t("admin.prozent", { n: zahl((100 * Number(ger.mobil)) / gerSumme) }) : "–"} unter={t("admin.pa_m_mobil_u")} />
      </div>
      <h3 className="a-zwischentitel">{t("admin.pa_m_prognose")}</h3>
      <p className="a-leise a-klein">{t("admin.pa_m_prognose_hinweis", { tkp: tkp ? euro(tkp) : "–" })}</p>
      <table className="a-tab a-links-2">
        <thead>
          <tr>
            <th>{t("admin.pa_liga")}</th>
            <th>{t("admin.pa_fahrzeug")}</th>
            <th>{t("admin.pa_k_fahrt")}</th>
            <th>{t("admin.pa_k_start")}</th>
            <th>{t("admin.pa_k_gesamt")}</th>
            <th>{t("admin.pa_preis_woche")}</th>
            <th>{t("admin.pa_m_frei")}</th>
          </tr>
        </thead>
        <tbody>
          {zeilen.map(({ s, fz, p }) => (
            <tr key={`${s.id}|${fz}`}>
              <td>{ligaName(d, s.id)}</td>
              <td>{fahrzeugName(fz)}</td>
              <td>{zahl(p.fahrt)}</td>
              <td>{zahl(p.start)}</td>
              <td>{zahl(p.gesamt)}</td>
              <td>{tkp ? euro(Math.round((p.gesamt / 1000) * tkp)) : "–"}</td>
              <td>{t("admin.pa_m_frei_n", { n: frei(s.id, fz), von: d.wochen.length })}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <h3 className="a-zwischentitel">{t("admin.pa_m_wochen")}</h3>
      <table className="a-tab">
        <thead>
          <tr>
            <th>{t("admin.pa_m_woche")}</th>
            <th>{t("admin.pa_k_spieler")}</th>
          </tr>
        </thead>
        <tbody>
          {ws.map((w) => (
            <tr key={w.woche}>
              <td>{`${t("admin.pa_kw", { n: kw(w.woche) })} · ${tagKurz(w.woche)}`}</td>
              <td>{zahl(w.spieler)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <h3 className="a-zwischentitel">{t("admin.pa_m_stunden")}</h3>
      <svg className="a-diagramm a-stunden" viewBox={`0 0 ${24 * B} ${H + 16}`} role="img" aria-label={t("admin.pa_m_stunden")}>
        {stunden.map((n, h) => {
          const hoehe = Math.max(1, Math.round((n / max) * H));
          return (
            <g key={h}>
              <rect x={h * B + 2} y={H - hoehe} width={B - 4} height={hoehe} rx={2}>
                <title>{`${h}:00 · ${zahl(n)}`}</title>
              </rect>
              <text x={h * B + B / 2} y={H + 12} textAnchor="middle" className="a-dg-achse">
                {h}
              </text>
            </g>
          );
        })}
      </svg>
      <p className="a-leise a-klein">{t("admin.pa_m_fuss")}</p>
    </>
  );
}

// ---------- CSV (Excel: točka-zarez, decimalni zarez, BOM) ----------
const csvText = (v: unknown) => `"${String(v ?? "").replace(/"/g, '""')}"`;
const csvZahl = (v: unknown) => (v === null || v === undefined || v === "" ? "" : String(v).replace(".", ","));
function download(name: string, zeilen: string[]) {
  const url = URL.createObjectURL(new Blob(["﻿" + zeilen.join("\r\n")], { type: "text/csv;charset=utf-8" }));
  const a = document.createElement("a");
  a.href = url;
  a.download = name;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

export function berichtCsv(d: PartnerDaten, r: Bericht) {
  download(`wieweit-partner_${r.id}.csv`, [
    `${t("admin.pa_r_partner")};${csvText(r.name)}`,
    `${t("admin.pa_platz")};${csvText(fahrzeugName(r.fahrzeug))}`,
    `${t("admin.pa_liga")};${csvText(ligaName(d, r.spiel))}`,
    `${t("admin.pa_r_zeitraum")};${r.von};${r.bis};${r.wochen}`,
    `${t("admin.pa_status")};${csvText(standText(r))}`,
    `${t("admin.pa_k_fahrt")};${r.fahrt}`,
    `${t("admin.pa_k_start")};${r.start}`,
    `${t("admin.pa_k_gesamt")};${r.gesamt}`,
    `${t("admin.pa_k_spieler")};${r.spieler}`,
    `${t("admin.pa_k_klicks")};${r.klicks}`,
    `${t("admin.pa_preis_woche")};${csvZahl(r.preis_woche)};${t("admin.pa_r_fest")};${csvZahl(r.betrag_fest)}`,
    `${t("admin.pa_tkp")};${csvZahl(r.tkp)};${t("admin.pa_r_tkp")};${csvZahl(r.betrag_tkp)}`,
    `${t("admin.pa_garantie")};${r.garantie ?? ""};${t("admin.pa_fehlend")};${r.fehlend ?? ""}`,
    "",
    `${t("admin.sp_tag")};${t("admin.pa_k_fahrt")};${t("admin.pa_k_start")};${t("admin.pa_k_klicks")}`,
    ...r.tage.map((x) => `${x.datum};${x.fahrt};${x.start};${x.klicks}`),
  ]);
}

export function alleCsv(d: PartnerDaten) {
  const kopf = [t("admin.pa_partner"), "ID", t("admin.pa_liga"), t("admin.pa_fahrzeug"), t("admin.von"), t("admin.bis"), t("admin.pa_wochen"), t("admin.pa_preis_woche"), t("admin.pa_tkp"), t("admin.pa_garantie"), t("admin.pa_status")];
  download(`wieweit-partner-buchungen_${d.von}_${d.bis}.csv`, [
    kopf.join(";"),
    ...d.buchungen.map((b) =>
      [csvText(b.name), b.id, csvText(ligaName(d, b.spiel)), csvText(fahrzeugName(b.fahrzeug)), b.von, b.bis, wochenZahl(b), csvZahl(b.preis_woche), csvZahl(b.tkp), b.garantie ?? "", csvText(status(d, b))].join(";"),
    ),
  ]);
}
