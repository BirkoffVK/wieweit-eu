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
  cron: Cron[] | null;
  zahlen: { aktive: number; fahrten: number; duelle: number; antworten: number };
};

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
  const [best, setBest] = useState<{ heute: string; spiele: { id: string; name: string; aktiv: boolean; plan_bis: string | null; katalog: { pakete_frei: number }; duell: { aktiv: number }[] }[] } | null>(null);
  useEffect(() => {
    let weg = false;
    setD(null);
    rpc<HeuteDaten>("admin_heute", { p_spiel: spiel || null })
      .then((x) => !weg && setD(x))
      .catch((e) => !weg && setFehler(e instanceof Error ? e.message : String(e)));
    rpc<NonNullable<typeof best>>("admin_vorrat") // 78: admin_bestand traje > 8 s
      .then((x) => !weg && setBest(x))
      .catch(() => !weg && setBest(null));
    offenNeu();
    return () => {
      weg = true;
    };
  }, [spiel, offenNeu]);

  if (fehler) return <p className="a-meldung">{fehler}</p>;
  if (!d) return <p className="a-leise">{t("allgemein.laedt")}</p>;
  const s = semafor(d);
  // zahl: broj (odgovori, dani); 0 dana = „heute“
  const zadaci: { href: string; zahl: number; tage?: boolean; farbe: string; titel: string; info: string }[] = [];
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
  // 78-01: zadatak „raspored“ za svaku aktivnu igru (ne samo izabranu)
  for (const x of best?.spiele.filter((y) => y.aktiv !== false) ?? []) {
    const pt = Math.max(x.plan_bis ? tageBis(best!.heute, x.plan_bis) : 0, 0);
    if (pt < 30)
      zadaci.push({
        href: "/inhalte/spielplan/",
        zahl: pt,
        farbe: pt < 14 ? "rot" : "grau",
        titel: tn("admin.app_aufgabe_plan", pt) + (best!.spiele.length > 1 ? ` · ${x.name}` : ""),
        info: x.plan_bis ? t("admin.app_aufgabe_plan_info", { datum: datum(x.plan_bis) }) : t("admin.app_bs_plan_leer"),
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
      {best && best.spiele.some((x) => x.aktiv !== false) && (
        <section aria-labelledby="a-h-bestand" className="a-block">
          <h2 id="a-h-bestand">{t("admin.app_bestand")}</h2>
          <div className="a-kacheln">
            {best.spiele
              .filter((x) => x.aktiv !== false)
              .flatMap((x) => {
                const planT = x.plan_bis ? tageBis(best.heute, x.plan_bis) : -1;
                const name = best.spiele.length > 1 ? ` · ${x.name}` : "";
                return [
                  <Link key={`${x.id}-p`} href="/inhalte/spielplan/" className="a-karte a-kachel">
                    <span className="a-leise">{t("admin.app_bs_plan")}{name}</span>
                    <b className={planT < 14 ? "a-warn" : undefined}>{planT < 0 ? "–" : tn("admin.app_bs_tage", planT)}</b>
                  </Link>,
                  <Link key={`${x.id}-k`} href="/inhalte/pakete/" className="a-karte a-kachel">
                    <span className="a-leise">{t("admin.app_bs_katalog")}{name}</span>
                    <b className={x.katalog.pakete_frei < 14 ? "a-warn" : undefined}>{tn("admin.app_bs_tage", x.katalog.pakete_frei)}</b>
                  </Link>,
                  <div key={`${x.id}-d`} className="a-karte a-kachel">
                    <span className="a-leise">{t("admin.app_bs_duell")}{name}</span>
                    <b>{fmtZahl((x.duell ?? []).reduce((n, y) => n + Number(y.aktiv), 0))}</b>
                  </div>,
                ];
              })}
          </div>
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
