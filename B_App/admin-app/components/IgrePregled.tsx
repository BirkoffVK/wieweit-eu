"use client";
// Sprint 78-05 (kartica igre): Igre › Pregled – svaka igra sa stanjem svih koraka iz baze (admin_igra_spremnost): karta, pitanja i duel,
// pravila, rute, paketi, raspored, postavke i aktivna. Klik otvara taj korak u čarobnjaku lige (93-04: KO / IR / nac, /carobnjaci/<vrsta>/?karta=…&korak=N;
// Č1 Pokretanje u arhivi).
// 87-13: na vrhu „Pitanja po razinama“ (admin_razine_pregled) – zajednička, IR regije, zemlje: pitanja, odobreno, dana, igre koje ih voze;
// uz igru razine koje prima i privremena iznimka (nacionalna igra i sa zajedničkim pitanjima).
import Link from "next/link";
import { useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { IgraIme, igraNaziv, igreRedom, kartaIgre } from "@/lib/igre";
import { ebeneText } from "./EditorKatalog";
import { ligaTab, ligaUrl, type LigaKorak } from "./Liga";
import { aktionFehler } from "./Protokoll";
import { Gruppe } from "./Gruppe";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn, type TextKey } from "@web/lib/texte";

type St = { stanje: "gotovo" | "nedostaje" | "ceka" };
type Spremnost = {
  igra: string;
  razine: string[]; prijelaz: boolean; // 87-13
  karta_stanje: St;
  izvori: St;
  duel: St & { pitanja: number };
  pravila: St;
  rute: St & { n: number };
  paketi: St & { n: number; frei: number };
  raspored: St & { do: string | null; dana: number };
  postavke: St;
  sucelje: St;
  aktivna: St;
};
type Igra = { kod: string; naziv: string; karta: string; jezik: string; aktiv: boolean };
type Razina = { razina: string; izvori: string[]; pitanja: number; odobreno: number; dana: number; igre: { kod: string; aktiv: boolean; prijelaz: boolean }[] };

const ZNAK = { gotovo: "✅", nedostaje: "⚠️", ceka: "⏳" } as const;
const schlecht = (...s: St[]) => (s.some((x) => x.stanje === "nedostaje") ? "nedostaje" : s.some((x) => x.stanje === "ceka") ? "ceka" : "gotovo");
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");

export default function IgrePregled() {
  const [igre, setIgre] = useState<Igra[] | null>(null);
  const [sp, setSp] = useState<Record<string, Spremnost>>({});
  const [fehler, setFehler] = useState<string | null>(null);
  const [razine, setRazine] = useState<Razina[] | null>(null);

  useEffect(() => {
    let weg = false;
    (async () => {
      const { data, error } = await sb().from("igre").select("kod, naziv, karta, jezik, aktiv").order("reihenfolge").order("nr");
      if (error) throw new Error(error.message);
      const l = (data ?? []) as Igra[];
      if (weg) return;
      setIgre(l);
      const r = await rpc<Razina[]>("admin_razine_pregled");
      if (weg) return;
      setRazine(r ?? []);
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
      {razine && (
        <section className="a-karte a-stapel">
          <div className="a-werkzeuge">
            <h3 className="a-zwischentitel">{t("admin.igp_r_titel")}</h3>
            <Tipp text={t("admin.igp_r_hinweis")} label={t("tipp.was_ist", { name: t("admin.igp_r_titel") })} />
          </div>
          <div className="a-tab-scroll">
            <table className="a-tab a-links a-umbruch">
              <thead>
                <tr>
                  <th>{t("admin.ed_ebene")}</th>
                  <th>{t("admin.igp_r_izvori")}</th>
                  <th>{t("admin.igp_r_pitanja")}</th>
                  <th>{t("admin.igp_r_dana")}</th>
                  <th>{t("admin.igp_r_igre")}</th>
                </tr>
              </thead>
              <tbody>
                {razine.map((r) => (
                  <tr key={r.razina}>
                    <td className="a-nw">
                      <b>{ebeneText(r.razina)}</b>
                    </td>
                    {/* 107-17: puno izvora (zajedničko 49) = broj, popis na klik */}
                    <td>
                      {r.izvori.length > 4 ? (
                        <details>
                          <summary>{tn("admin.igp_n_izvora", r.izvori.length, { n: fmtZahl(r.izvori.length) })}</summary>
                          {r.izvori.join(", ")}
                        </details>
                      ) : (
                        r.izvori.join(", ")
                      )}
                    </td>
                    <td className={r.odobreno < r.pitanja ? "a-warn a-nw" : "a-nw"}>
                      {fmtZahl(r.odobreno)} / {fmtZahl(r.pitanja)}
                    </td>
                    <td>{fmtZahl(r.dana)}</td>
                    {/* 17. 12. 2026 (Kresimir): šifra igre u jednom redu (bez lomljenja), više igara jedna ispod druge */}
                    <td className="a-nw">
                      {r.igre.length ? (
                        r.igre.map((g, i) => (
                          <span key={g.kod} className={g.aktiv ? undefined : "a-leise"}>
                            {i > 0 && <br />}
                            <IgraIme id={g.kod} />
                            {g.prijelaz && <span className="a-warn a-klein"> ({t("admin.ig_prijelaz_kurz")})</span>}
                          </span>
                        ))
                      ) : (
                        <span className="a-leise">{t("admin.igp_r_keine")}</span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}
      {!igre && !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {igreRedom(igre, (g) => g.kod, (g) => g.naziv).map((g) => {
        const s = sp[g.kod];
        const karta = kartaIgre(g.kod) || g.karta; // mala zemlja na karti IR lige (MT) → čarobnjak njezine nacionalne lige
        const korak = (x?: LigaKorak | "pravila") => (x === "pravila" ? "/betrieb/regeln/" : ligaUrl(karta, x === "paketi" && karta.startsWith("KO-") ? "plan" : x));
        const stavke: [TextKey, string, LigaKorak | "pravila", string?][] = s
          ? [
              ["admin.start_s_karta", s.karta_stanje.stanje, "karta"],
              ["admin.start_s_izvori", schlecht(s.izvori, s.duel), "izvori", t("admin.igp_duel", { n: fmtZahl(s.duel.pitanja) })],
              ["admin.start_s_pravila", s.pravila.stanje, "pravila"],
              ["admin.start_s_rute", s.rute.stanje, "rute", fmtZahl(s.rute.n)],
              ["admin.start_s_pakete", s.paketi.stanje, "paketi", t("admin.igp_pakete", { n: fmtZahl(s.paketi.n), frei: fmtZahl(s.paketi.frei) })],
              ["admin.rsp_tab", s.raspored.stanje, "raspored", s.raspored.do ? t("admin.igp_plan", { datum: datum(s.raspored.do), n: fmtZahl(s.raspored.dana) }) : "–"],
              ["admin.start_s_postavke", schlecht(s.postavke, s.sucelje), "postavke"],
              ["admin.ig_f_aktiv", s.aktivna.stanje, "aktiv"],
            ]
          : [];
        return (
          <section key={g.kod} className="a-karte a-stapel">
            <h3 className="a-zwischentitel">
              {igraNaziv(g.kod, g.naziv)} <span className="a-leise a-klein">· {g.kod} · {t(g.aktiv ? "admin.start_aktiv" : "admin.start_inaktiv")}</span>
            </h3>
            {s && (
              <p className="a-leise a-klein">
                {t("admin.igp_razine", { razine: s.razine.map(ebeneText).join(", ") })}
                {s.prijelaz && <span className="a-warn"> - {t("admin.ig_prijelaz_kurz")}</span>}
              </p>
            )}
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
              <Link className="a-knopf klein" href={korak()}>
                {t(ligaTab(karta))}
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
