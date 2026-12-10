"use client";
// Sprint 78-05 (kartica igre): Igre › Pregled – svaka igra sa stanjem svih koraka iz baze (admin_igra_spremnost): karta, pitanja i duel,
// pravila, rute, paketi, raspored, postavke i aktivna. Klik otvara taj korak u čarobnjaku „Pokretanje igre“ (/inhalte/start/?igra=…&korak=N).
import Link from "next/link";
import { useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { Gruppe } from "./Gruppe";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, type TextKey } from "@web/lib/texte";

type St = { stanje: "gotovo" | "nedostaje" | "ceka" };
type Spremnost = {
  igra: string;
  karta_stanje: St;
  izvori: St;
  duel: St & { pitanja: number };
  pravila: St;
  rute: St & { n: number };
  paketi: St & { n: number };
  raspored: St & { do: string | null; dana: number };
  postavke: St;
  sucelje: St;
  aktivna: St;
};
type Igra = { kod: string; naziv: string; karta: string; jezik: string; aktiv: boolean };

const ZNAK = { gotovo: "✅", nedostaje: "⚠️", ceka: "⏳" } as const;
const schlecht = (...s: St[]) => (s.some((x) => x.stanje === "nedostaje") ? "nedostaje" : s.some((x) => x.stanje === "ceka") ? "ceka" : "gotovo");
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");

export default function IgrePregled() {
  const [igre, setIgre] = useState<Igra[] | null>(null);
  const [sp, setSp] = useState<Record<string, Spremnost>>({});
  const [fehler, setFehler] = useState<string | null>(null);

  useEffect(() => {
    let weg = false;
    (async () => {
      const { data, error } = await sb().from("igre").select("kod, naziv, karta, jezik, aktiv").order("reihenfolge").order("nr");
      if (error) throw new Error(error.message);
      const l = (data ?? []) as Igra[];
      if (weg) return;
      setIgre(l);
      // jedna po jedna (admin poziv ima 8 s; svaka igra je mali upit)
      for (const g of l) {
        const s = await rpc<Spremnost>("admin_igra_spremnost", { p_igra: g.kod });
        if (weg) return;
        setSp((x) => ({ ...x, [g.kod]: s }));
      }
    })().catch((e) => !weg && setFehler(aktionFehler(e)));
    return () => {
      weg = true;
    };
  }, []);

  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.igp_titel")}</h2>
        <Tipp text={t("admin.igp_hinweis")} label={t("tipp.was_ist", { name: t("admin.igp_titel") })} />
      </div>
      {fehler && <p className="a-meldung">{fehler}</p>}
      {!igre && !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {(igre ?? []).map((g) => {
        const s = sp[g.kod];
        const korak = (n: number) => `/inhalte/start/?igra=${encodeURIComponent(g.kod)}&korak=${n}`;
        const stavke: [TextKey, string, number, string?][] = s
          ? [
              ["admin.start_s_karta", s.karta_stanje.stanje, 2],
              ["admin.start_s_izvori", schlecht(s.izvori, s.duel), 3, t("admin.igp_duel", { n: fmtZahl(s.duel.pitanja) })],
              ["admin.start_s_pravila", s.pravila.stanje, 4],
              ["admin.start_s_rute", s.rute.stanje, 6, fmtZahl(s.rute.n)],
              ["admin.start_s_pakete", s.paketi.stanje, 7, fmtZahl(s.paketi.n)],
              ["admin.rsp_tab", s.raspored.stanje, 5, s.raspored.do ? t("admin.igp_plan", { datum: datum(s.raspored.do), n: fmtZahl(s.raspored.dana) }) : "–"],
              ["admin.start_s_postavke", schlecht(s.postavke, s.sucelje), 8],
              ["admin.ig_f_aktiv", s.aktivna.stanje, 8],
            ]
          : [];
        return (
          <section key={g.kod} className="a-karte a-stapel">
            <h3 className="a-zwischentitel">
              {g.naziv} <span className="a-leise a-klein">· {g.kod} · {t(g.aktiv ? "admin.start_aktiv" : "admin.start_inaktiv")}</span>
            </h3>
            {!s ? (
              <p className="a-leise">{t("allgemein.laedt")}</p>
            ) : (
              <div className="a-kacheln">
                {stavke.map(([k, st, n, info]) => (
                  <Link key={k} href={korak(n)} className="a-karte a-kachel">
                    <span className="a-leise">{t(k)}</span>
                    <b>{ZNAK[st as keyof typeof ZNAK]}</b>
                    {info && <span className="a-leise a-klein">{info}</span>}
                  </Link>
                ))}
              </div>
            )}
            <div className="a-zeile">
              <Link className="a-knopf klein" href={korak(1)}>
                {t("admin.start_tab")}
              </Link>
              <Link className="a-knopf klein" href="/betrieb/regeln/">
                {t("admin.app_regeln")}
              </Link>
              <Link className="a-knopf klein" href="/betrieb/partner/">
                {t("admin.app_partner")}
              </Link>
              <Link className="a-knopf klein" href="/betrieb/zahlen/">
                {t("admin.app_zahlen")}
              </Link>
            </div>
          </section>
        );
      })}
    </Gruppe>
  );
}
