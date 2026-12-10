"use client";
// Sprint 78-06 (Č6 Raspored+, Kresimir 10. 12. 2026: „produženje kroz čarobnjak, u pravilu jednom tjedno za sve igre“): sve aktivne igre
// do istog datuma u jednom prolazu. 1 do datuma · 2 pregled po igri (od kada, koliko dana; igra bez ruta ili paketa se preskače – složi ih
// u njezinu rasporedu) · 3 napredak i rezultat. Svaka igra nastavlja dan nakon zadnjeg dana svog rasporeda (admin_raspored_anwenden po DIO dana).
import { useEffect, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { Carobnjak, useKorak, type Napredak } from "./Carobnjak";
import { aktionFehler } from "./Protokoll";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Bestand = { heute: string; spiele: { id: string; name: string; aktiv: boolean; plan_bis: string | null; katalog: { pakete_frei: number } }[] };
type Zeile = { id: string; name: string; ab: string; tage: number };

const TAG_MS = 86_400_000;
const DIO = 10;
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const zwischen = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / TAG_MS);
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");

export default function RasporedSve() {
  const [b, setB] = useState<Bestand | null>(null);
  const [bis, setBis] = useState("");
  const [korak, setKorak] = useKorak(3, "korak-sve");
  const [laeuft, setLaeuft] = useState(false);
  const [napredak, setNapredak] = useState<Napredak | null>(null);
  const [erg, setErg] = useState<{ id: string; text: string; fehler?: boolean }[] | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const stopp = useRef(false);

  const laden = () =>
    rpc<Bestand>("admin_vorrat") // 78: admin_bestand traje > 8 s
      .then((x) => {
        setB(x);
        setBis((v) => v || plus(x.heute, 28));
      })
      .catch((e) => setFehler(aktionFehler(e)));
  useEffect(() => void laden(), []);

  // po igri: od dana nakon zadnjeg u rasporedu (ili danas), do zajedničkog datuma
  const zeilen: Zeile[] = (b?.spiele ?? [])
    .filter((s) => s.aktiv !== false)
    .map((s) => {
      const ab = s.plan_bis && s.plan_bis >= b!.heute ? plus(s.plan_bis, 1) : b!.heute;
      return { id: s.id, name: s.name, ab, tage: bis && bis >= ab ? zwischen(ab, bis) + 1 : 0 };
    });
  const ukupno = zeilen.reduce((a, z) => a + z.tage, 0);

  async function pokreni() {
    setKorak(3);
    setLaeuft(true);
    stopp.current = false;
    const out: { id: string; text: string; fehler?: boolean }[] = [];
    let gotovo = 0;
    for (const z of zeilen.filter((x) => x.tage > 0)) {
      const summe: Record<string, number> = {};
      try {
        for (let n = 0; n < z.tage; n += DIO) {
          if (stopp.current) throw new Error(t("admin.app_td_angehalten"));
          setNapredak({ text: `${z.name}: ${t("admin.pl_laeuft", { n: fmtZahl(n), von: fmtZahl(z.tage) })}`, anteil: (gotovo + n) / Math.max(ukupno, 1) });
          const r = await rpc<Record<string, number>>("admin_raspored_anwenden", { p_igra: z.id, p_ab: plus(z.ab, n), p_tage: Math.min(DIO, z.tage - n), p_rute: null, p_pakete: null, p_ersetzen: false });
          for (const [k, v] of Object.entries(r ?? {})) if (typeof v === "number") summe[k] = (summe[k] ?? 0) + v;
        }
        const fehlt = (summe.keine_ruta ?? 0) + (summe.kein_paket ?? 0);
        out.push({ id: z.id, text: t("admin.rsp_erg", { neu: fmtZahl(summe.neu ?? 0), vorhanden: fmtZahl(summe.vorhanden ?? 0), ersetzt: fmtZahl(summe.ersetzt ?? 0), gesperrt: fmtZahl(summe.gesperrt ?? 0) }) + (fehlt ? ` · ${t("admin.rsp_erg_fehlt", { ruta: fmtZahl(summe.keine_ruta ?? 0), paket: fmtZahl(summe.kein_paket ?? 0) })}` : ""), fehler: fehlt > 0 });
      } catch (e) {
        out.push({ id: z.id, text: aktionFehler(e), fehler: true });
        if (stopp.current) break;
      }
      gotovo += z.tage;
    }
    setErg(out);
    setNapredak(null);
    setLaeuft(false);
    void laden();
  }

  if (fehler) return <p className="a-meldung">{fehler}</p>;
  if (!b) return null;
  return (
    <Carobnjak
      titel={t("admin.rsv_titel")}
      koraci={[{ naslov: t("admin.rsv_s_bis") }, { naslov: t("admin.rsp_s_pregled") }, { naslov: t("admin.rsp_s_ergebnis") }]}
      korak={korak}
      setKorak={setKorak}
      laeuft={laeuft}
      napredak={napredak}
      onStopp={() => (stopp.current = true)}
      dalje={korak === 1 ? { ok: !!bis && bis >= b.heute } : null}
    >
      {korak === 1 && (
        <>
          <p className="a-leise a-klein">{t("admin.rsv_h")}</p>
          <div className="a-filter">
            <label>
              <span>{t("admin.app_gen_bis")}</span>
              <input type="date" value={bis} min={b.heute} onChange={(e) => setBis(e.target.value)} />
            </label>
            <div className="a-zeile">
              {[14, 28, 56].map((n) => (
                <button key={n} type="button" className="a-knopf klein" onClick={() => setBis(plus(b.heute, n))}>
                  {t("admin.rsv_plus", { n })}
                </button>
              ))}
            </div>
          </div>
        </>
      )}
      {korak === 2 && (
        <>
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th>{t("admin.nv_igre")}</th>
                  <th>{t("admin.rsp_bis")}</th>
                  <th>{t("admin.pl_ab")}</th>
                  <th>{t("admin.pl_tage")}</th>
                  <th>{t("admin.rsv_pakete_frei")}</th>
                </tr>
              </thead>
              <tbody>
                {zeilen.map((z) => {
                  const s = b.spiele.find((x) => x.id === z.id)!;
                  return (
                    <tr key={z.id}>
                      <td>{z.name}</td>
                      <td className="a-nw">{datum(s.plan_bis)}</td>
                      <td className="a-nw">{z.tage ? datum(z.ab) : "–"}</td>
                      <td>{fmtZahl(z.tage)}</td>
                      <td className={s.katalog.pakete_frei < z.tage ? "a-warn" : undefined}>{fmtZahl(s.katalog.pakete_frei)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
          <p className="a-leise a-klein">{t("admin.rsv_info")}</p>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKorak(1)}>
              {t("admin.td_zurueck")}
            </button>
            <button type="button" className="a-knopf haupt" disabled={laeuft || !ukupno} onClick={pokreni}>
              {t("admin.rsv_knopf", { n: fmtZahl(ukupno) })}
            </button>
          </div>
        </>
      )}
      {korak === 3 && (
        <>
          {(erg ?? []).map((x) => (
            <p key={x.id} className={x.fehler ? "a-meldung" : "a-hinweisbox gruen"}>
              <b>{b.spiele.find((s) => s.id === x.id)?.name ?? x.id}:</b> {x.text}
            </p>
          ))}
          {!laeuft && (
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf haupt" onClick={() => (setErg(null), setKorak(1))}>
                {t("admin.td_neu_beginnen")}
              </button>
            </div>
          )}
        </>
      )}
    </Carobnjak>
  );
}
