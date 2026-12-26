"use client";
// Sprint 45-01a (maketa „Heute“, odobrena 29. 11. 2026): što danas traži pažnju – semafor sustava, zadaci s brojem (dodir vodi na zadatak),
// brojke dana. Sve iz jednog poziva baze (admin_heute), samo igre koje admin smije.
import Link from "next/link";
import { useEffect, useState } from "react";
import { rpc, useAdmin } from "@/lib/admin";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn } from "@web/lib/texte";

type Cron = { job: string; status: string | null; start: string | null; ende: string | null };
type HeuteDaten = {
  heute: string;
  spiel: string;
  tag: number | null;
  antworten: { offen: number; sicher: number; aelteste: string | null };
  plan_bis: string | null;
  partner_enden: { id: string; name: string; spiel: string; fahrzeug: string; bis: string }[];
  erklaerungen?: { offen: number; aelteste: string | null }; // 105-10; starija snimka ga nema
  cron: Cron[] | null;
  zahlen: { aktive: number; fahrten: number; duelle: number; antworten: number };
};

type VorratSpiel = {
  id: string; name: string; aktiv: boolean; razina: string | null; karta: string | null; duel_jezik: string | null;
  plan_bis: string | null; katalog: { pakete_frei: number }; duell: { aktiv: number }[];
};
// 16. 12. 2026 (Kresimir: 50+ nacionalnih igara): razine redom; zadaci rasporeda i zaliha grupirani po razini
const RAZINE = ["ko", "ir", "nac"] as const;
const razinaVon = (x: VorratSpiel) => (RAZINE as readonly string[]).includes(x.razina ?? "") ? (x.razina as (typeof RAZINE)[number]) : "nac";
const PRAG = 14; // dana – ispod toga crveno (odluka Kresimira 8. 12. 2026)

const TAG_MS = 86_400_000;
const tageBis = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / TAG_MS);
const datum = (d: string) => fmtDatum(`${d}T12:00:00Z`, { day: "numeric", month: "long" });
const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" });

// semafor: crveno = posao pao ili plan za manje od 3 dana; žuto = plan za manje od 14 dana, posao davno nije radio ili nema uvida
function semafor(d: HeuteDaten): { stufe: "gruen" | "gelb" | "rot"; punkte: string[] } {
  const punkte: string[] = [];
  let stufe: "gruen" | "gelb" | "rot" = "gruen";
  const hoch = (s: "gelb" | "rot") => (stufe = stufe === "rot" || s === "rot" ? "rot" : "gelb");
  const planTage = d.plan_bis ? tageBis(d.heute, d.plan_bis) : -1;
  if (planTage < 3) hoch("rot");
  else if (planTage < 14) hoch("gelb");
  if (d.cron === null) {
    hoch("gelb");
    punkte.push(t("admin.app_cron_unbekannt"));
  } else {
    for (const c of d.cron) {
      const stuendlich = c.job.includes("stuendlich") || c.job.includes("ablauf");
      const grenze = (stuendlich ? 3 : 26) * 3_600_000; // satni poslovi 3 h, noćni 26 h
      if (c.status === "failed") {
        hoch("rot");
        punkte.push(t("admin.app_cron_fehler", { job: c.job, zeit: c.start ? zeit(c.start) : "–" }));
      } else if (c.start && Date.now() - Date.parse(c.start) > grenze) {
        // 61-03: posao koji još nijednom nije radio (novi, npr. wieweit-tage-erzeugen do prve noći) nije smetnja
        hoch("gelb");
        punkte.push(t("admin.app_cron_alt", { job: c.job, zeit: c.start ? zeit(c.start) : "–" }));
      }
    }
    if (!punkte.length) punkte.push(t("admin.app_cron_ok"));
  }
  if (d.plan_bis) punkte.push(t("admin.app_plan_bis", { datum: datum(d.plan_bis) }));
  return { stufe, punkte };
}

export default function Heute() {
  const { spiel, offenNeu, ich } = useAdmin();
  const spielName = (id: string) => ich.spiele.find((s) => s.id === id)?.name ?? id;
  const [d, setD] = useState<HeuteDaten | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  // 73-10 / 78-01: rokovi zalihe (raspored, slobodni paketi, duel) za SVE aktivne igre (admin_bestand bez igre) – kartica Zaliha ukinuta
  // 16. 12. 2026: po razini (kontinent / Interrail / nacionalno), jezik duela iz duel_jezik
  const [best, setBest] = useState<{ heute: string; spiele: VorratSpiel[] } | null>(null);
  // 16. 12. 2026 (Kresimir): bez upita pri otvaranju – pokazuje se snimka (admin_stanje_danas), „Osvježi stanje“ broji iznova
  // (admin_stanje_snimi_danas = admin_heute + admin_vorrat)
  type Snimka = { podaci: { heute: HeuteDaten; vorrat: NonNullable<typeof best> }; snimljeno: string } | null;
  const [snimljeno, setSnimljeno] = useState<string | null>(null);
  const [nema, setNema] = useState(false);
  const [snima, setSnima] = useState(false);
  const primijeni = (x: Snimka) => {
    setNema(!x);
    setD(x?.podaci.heute ?? null);
    setBest(x?.podaci.vorrat ?? null);
    setSnimljeno(x?.snimljeno ?? null);
  };
  useEffect(() => {
    let weg = false;
    setD(null);
    setNema(false);
    rpc<Snimka>("admin_stanje_danas", { p_spiel: spiel || null })
      .then((x) => !weg && primijeni(x))
      .catch((e) => !weg && setFehler(e instanceof Error ? e.message : String(e)));
    return () => {
      weg = true;
    };
  }, [spiel]);
  async function osvjezi() {
    setSnima(true);
    setFehler(null);
    try {
      primijeni(await rpc<Snimka>("admin_stanje_snimi_danas", { p_spiel: spiel || null }));
      offenNeu();
    } catch (e) {
      setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      setSnima(false);
    }
  }
  const knopf = (
    <div className="a-werkzeuge">
      <span className="a-leise a-klein">{snimljeno ? t("admin.st_vom", { datum: zeit(snimljeno) }) : nema ? t("admin.st_nema") : ""}</span>
      <Tipp text={t("admin.st_danas_h")} label={t("tipp.was_ist", { name: t("admin.st_osvjezi") })} />
      <div className="a-zeile-rechts">
        <button type="button" className="a-knopf" disabled={snima} onClick={() => void osvjezi()}>
          {snima ? t("allgemein.laedt") : t("admin.st_osvjezi")}
        </button>
      </div>
    </div>
  );

  if (fehler)
    return (
      <div className="a-seite">
        {knopf}
        <p className="a-meldung">{fehler}</p>
      </div>
    );
  if (!d)
    return (
      <div className="a-seite">
        <div className="a-titel">
          <h1>{t("admin.app_heute")}</h1>
        </div>
        {knopf}
        {!nema && <p className="a-leise">{t("allgemein.laedt")}</p>}
      </div>
    );
  const s = semafor(d);
  // zahl: broj (odgovori, dani); 0 dana = „heute“
  const zadaci: { href: string; zahl: number; tage?: boolean; farbe: string; titel: string; info: string }[] = [];
  if (d.erklaerungen?.offen)
    zadaci.push({
      href: "/betrieb/system/#vertraege",
      zahl: d.erklaerungen.offen,
      farbe: "rot",
      titel: t("admin.vt_aufgabe"),
      info: t("admin.vt_aufgabe_info", { zeit: d.erklaerungen.aelteste ? zeit(d.erklaerungen.aelteste) : "–" }),
    });
  if (d.antworten.offen > 0)
    zadaci.push({
      href: "/inhalte/antworten/?alle=1", // 73-09: broj = sve otvoreno → popis bez datumskog filtra
      zahl: d.antworten.offen,
      farbe: "teal",
      titel: t("admin.app_aufgabe_antworten"),
      info: t("admin.app_aufgabe_antworten_info", { zeit: d.antworten.aelteste ? zeit(d.antworten.aelteste) : "–", n: d.antworten.sicher }),
    });
  for (const p of d.partner_enden)
    zadaci.push({
      href: "/betrieb/partner/",
      zahl: tageBis(d.heute, p.bis),
      tage: true,
      farbe: "gelb",
      titel: t("admin.app_aufgabe_partner", { name: p.name }),
      info: t("admin.app_aufgabe_partner_info", { fahrzeug: t(`fahrzeug.${p.fahrzeug}` as Parameters<typeof t>[0]), spiel: spielName(p.spiel), datum: datum(p.bis) }),
    });
  // 78-01: zadatak „raspored“ za aktivne igre; 16. 12.: jedan zadatak po razini (broj = najkraći raspored u danima)
  const aktivne = best?.spiele.filter((y) => y.aktiv !== false) ?? [];
  const planT = (x: VorratSpiel) => Math.max(x.plan_bis ? tageBis(best!.heute, x.plan_bis) : 0, 0);
  for (const r of RAZINE) {
    const igre = aktivne.filter((x) => razinaVon(x) === r);
    const kratki = igre.filter((x) => planT(x) < 30).sort((a, b) => planT(a) - planT(b));
    if (!kratki.length) continue;
    const min = kratki[0];
    zadaci.push({
      href: "/inhalte/spielplan/",
      zahl: planT(min),
      farbe: planT(min) < PRAG ? "rot" : "grau",
      titel: t("admin.vr_aufgabe", { razina: t(`admin.vr_razina_${r}`), n: fmtZahl(kratki.length), von: fmtZahl(igre.length) }),
      info: min.plan_bis ? t("admin.vr_aufgabe_info", { igra: min.name, datum: datum(min.plan_bis) }) : `${min.name} · ${t("admin.app_bs_plan_leer")}`,
    });
  }

  return (
    <div className="a-seite">
      <div className="a-titel">
        <h1>{t("admin.app_heute")}</h1>
        <span className="a-leise">
          {d.tag ? t("admin.app_tag", { datum: fmtDatum(`${d.heute}T12:00:00Z`, { weekday: "long", day: "numeric", month: "long" }), n: d.tag }) : datum(d.heute)}
        </span>
        <Tipp text={t("admin.app_tipp_heute")} label={t("tipp.was_ist", { name: t("admin.app_heute") })} />
      </div>
      {knopf}

      <section className={`a-karte a-system ${s.stufe}`} aria-labelledby="a-h-system">
        <span className="a-ampel" aria-hidden="true" />
        <div className="a-system-text">
          <h2 id="a-h-system">
            {t(s.stufe === "gruen" ? "admin.app_system_ok" : s.stufe === "gelb" ? "admin.app_system_gelb" : "admin.app_system_rot")}
            <Tipp text={t("admin.app_tipp_system")} label={t("tipp.was_ist", { name: t("admin.app_system") })} />
          </h2>
          <p className="a-leise">{s.punkte.join(" · ")}</p>
        </div>
      </section>

      <section aria-labelledby="a-h-wartet" className="a-block">
        <h2 id="a-h-wartet">{t("admin.app_wartet")}</h2>
        {zadaci.length === 0 ? (
          <p className="a-leise">{t("admin.app_nichts")}</p>
        ) : (
          zadaci.map((z, i) => (
            <Link key={i} href={z.href} className="a-karte a-aufgabe">
              <span className={`a-aufgabe-zahl ${z.farbe}`}>{z.tage && z.zahl === 0 ? t("admin.app_heute_kurz") : fmtZahl(z.zahl)}</span>
              <span className="a-aufgabe-text">
                <b>{z.titel}</b>
                <span className="a-leise">{z.info}</span>
              </span>
              <span aria-hidden="true" className="a-leise">
                ›
              </span>
            </Link>
          ))
        )}
      </section>

      {/* 73-10: dva roka zalihe po igri; ispod 14 dana upozorenje (prag: odluka Kresimira 8. 12. 2026) */}
      {/* 16. 12. 2026: jedna tablica po razini, jedan redak po igri (raspored · slobodni paketi · duel) – ne lomi se kod 50+ igara */}
      {aktivne.length > 0 && (
        <section aria-labelledby="a-h-bestand" className="a-block">
          <div className="a-werkzeuge">
            <h2 id="a-h-bestand">{t("admin.app_bestand")}</h2>
            <Tipp text={t("admin.vr_tipp")} label={t("tipp.was_ist", { name: t("admin.app_bestand") })} />
          </div>
          {RAZINE.map((r) => {
            const igre = aktivne.filter((x) => razinaVon(x) === r);
            if (!igre.length) return null;
            return (
              <div key={r} className="a-karte a-stapel">
                <h3 className="a-zwischentitel">
                  {t(`admin.vr_razina_${r}`)} <span className="a-leise a-klein">{fmtZahl(igre.length)}</span>
                </h3>
                <div className="a-tab-scroll">
                  <table className="a-tab">
                    <thead>
                      <tr>
                        <th style={{ textAlign: "left" }}>{t("admin.vr_igra")}</th>
                        <th>{t("admin.vr_plan")}</th>
                        <th>{t("admin.vr_pakete")}</th>
                        <th>{t("admin.vr_duel")}</th>
                      </tr>
                    </thead>
                    <tbody>
                      {igre.map((x) => {
                        const pt = x.plan_bis ? tageBis(best!.heute, x.plan_bis) : -1;
                        const duel = (x.duell ?? []).reduce((n, y) => n + Number(y.aktiv), 0);
                        return (
                          <tr key={x.id}>
                            <td style={{ textAlign: "left" }}>
                              <Link href={`/carobnjaci/${r}/${x.karta ? `?karta=${encodeURIComponent(x.karta)}` : ""}`}>{x.name}</Link>
                            </td>
                            <td className={pt < PRAG ? "a-warn" : undefined}>{pt < 0 ? "–" : tn("admin.app_bs_tage", pt)}</td>
                            <td className={x.katalog.pakete_frei < PRAG ? "a-warn" : undefined}>{tn("admin.app_bs_tage", x.katalog.pakete_frei)}</td>
                            <td className={duel === 0 ? "a-warn" : undefined}>
                              <span className="a-leise">{x.duel_jezik ?? "–"}</span> {fmtZahl(duel)}
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              </div>
            );
          })}
        </section>
      )}

      <section aria-labelledby="a-h-zahlen" className="a-block">
        <h2 id="a-h-zahlen">{t("admin.app_heute_bisher")}</h2>
        <div className="a-kacheln">
          {(
            [
              ["admin.app_z_aktive", d.zahlen.aktive],
              ["admin.app_z_fahrten", d.zahlen.fahrten],
              ["admin.app_z_duelle", d.zahlen.duelle],
              ["admin.app_z_antworten", d.zahlen.antworten],
            ] as const
          ).map(([k, n]) => (
            <div key={k} className="a-karte a-kachel">
              <span className="a-leise">{t(k)}</span>
              <b>{fmtZahl(n)}</b>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
