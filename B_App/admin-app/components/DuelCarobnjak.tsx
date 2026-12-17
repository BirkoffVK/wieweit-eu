"use client";
// 16. 12. 2026 (Kresimir): Čarobnjaci › Duel i Skretnica – organizacijski kao nacionalne lige, ali po JEZIKU (duel i Skretnica nisu po zemlji).
// Gore IR liga → jezik duela; koraci: 1 Igrači (jezik igrača → jezik duela, duel_jezik – to igra čita u spieler_duell_jezik),
// 2 Izdanja (gotovo = pitanja u duelu), 3 Teme klasičnog duela, 4 Skretnica (osvježi po jeziku), 5 Pregled.
// Podaci: admin_duel_jezici (bez brojanja), admin_duel_stanje (jedan jezik), radnje: admin_duel_jezik_setzen, admin_duell_izdanje_status_setzen,
// admin_weiche_auffrischen (+ snimka za Izdanja: admin_stanje_snimi_weiche).
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa, type TextKey } from "@web/lib/texte";

type Status = "in_arbeit" | "fertig" | "archiv";
type Jezici = {
  duel: { jezik: string; skupine: string[] }[];
  veze: Record<string, string>; // jezik igrača → jezik duela
  jezici: { kod: string; naziv: string }[];
  ir: { sifra: string; jezici: string[] }[];
};
type Stanje = {
  jezik: string;
  izdanja: { skupina: string; edition: string; ukupno: number; aktiv: number; tekst: number; status: Status }[];
  tema_min: number;
  teme: { tema: string; naziv: string | null; aktiv: number }[];
  weiche_min: number;
  weiche_wahl: number;
  weiche: { bereich: string; fragen: number; verweis: number; nicht_dazu: number }[];
  weiche_ukupno: number;
  duel_s_podrucjem: number;
};

const KORACI: TextKey[] = ["admin.dj_k_igraci", "admin.dj_k_izdanja", "admin.dj_k_teme", "admin.dj_k_skretnica", "admin.dj_k_pregled"];
const STATUS: Status[] = ["in_arbeit", "fertig", "archiv"];
const BEZ_IR = "";

function fehlerText(e: unknown): string {
  const m = /(duel|izdanje):(\w+)/.exec(e instanceof Error ? e.message : String(e));
  const k = m ? (m[1] === "duel" ? `admin.dj_fehler_${m[2]}` : `admin.izd_fehler_${m[2]}`) : "";
  return k && textDa(k) ? t(k as TextKey) : aktionFehler(e);
}
const bereichText = (b: string) => (textDa(`duell.bereich_${b}`) ? t(`duell.bereich_${b}` as TextKey) : b);

// jezici duela IR lige: jezik duela je u jezicima lige ili ga dobiva neki jezik lige; BEZ_IR = jezici duela izvan svih IR liga
function duelJezici(d: Jezici, ir: string): string[] {
  const sve = d.duel.map((x) => x.jezik);
  const uLigi = (js: string[]) => new Set(js.flatMap((j) => [j, d.veze[j]]).filter(Boolean));
  if (ir === BEZ_IR) {
    const u = uLigi(d.ir.flatMap((r) => r.jezici));
    return sve.filter((j) => !u.has(j));
  }
  const u = uLigi(d.ir.find((r) => r.sifra === ir)?.jezici ?? []);
  return sve.filter((j) => u.has(j));
}

export default function DuelCarobnjak() {
  const [d, setD] = useState<Jezici | null>(null);
  const [ir, setIr] = useState<string | null>(null);
  const [jezik, setJezik] = useState("");
  const [s, setS] = useState<Stanje | null>(null);
  const [korak, setKorak] = useKorak(KORACI.length);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const jeziciLaden = useCallback(() => rpc<Jezici>("admin_duel_jezici").then(setD), []);
  useEffect(() => {
    rpc<Jezici>("admin_duel_jezici")
      .then((x) => {
        setD(x);
        const q = new URLSearchParams(window.location.search);
        const j = q.get("jezik") ?? "";
        const r = q.get("ir") ?? x.ir.find((y) => duelJezici(x, y.sifra).includes(j))?.sifra ?? x.ir[0]?.sifra ?? BEZ_IR;
        setIr(r);
        const moguci = duelJezici(x, r);
        setJezik(moguci.includes(j) ? j : (moguci[0] ?? ""));
      })
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);

  const stanjeLaden = useCallback((j: string) => {
    setS(null);
    if (!j) return Promise.resolve();
    return rpc<Stanje>("admin_duel_stanje", { p_jezik: j }).then(setS);
  }, []);
  useEffect(() => {
    stanjeLaden(jezik).catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
    if (jezik) {
      const u = new URL(window.location.href);
      u.searchParams.set("jezik", jezik);
      if (ir !== null) u.searchParams.set("ir", ir);
      window.history.replaceState(window.history.state, "", u.toString());
    }
  }, [jezik, ir, stanjeLaden]);

  async function radnja(f: () => Promise<string | null>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const ok = await f();
      if (ok) setMeldung({ text: ok });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const naziv = (kod: string) => d?.jezici.find((x) => x.kod === kod)?.naziv ?? kod;

  const vezaSetzen = (igrac: string, izvor: string | null) =>
    radnja(async () => {
      if (!izvor && !(await frage(t("admin.dj_frage_makni", { jezik: igrac })))) return null;
      await rpc("admin_duel_jezik_setzen", { p_jezik: igrac, p_izvor: izvor });
      await jeziciLaden();
      return t("admin.dj_ok", { jezik: igrac, izvor: izvor ?? "–" });
    });

  const statusSetzen = (skupina: string, edition: string, alt: Status, status: Status) =>
    radnja(async () => {
      if (status === alt) return null;
      if (!(await frage(t(status === "fertig" ? "admin.izd_duell_frage_an" : "admin.izd_duell_frage_aus", { ed: edition, zg: skupina })))) {
        await stanjeLaden(jezik);
        return null;
      }
      const r = await rpc<{ promijenjeno: number }>("admin_duell_izdanje_status_setzen", { p_zielgruppe: skupina, p_edition: edition, p_status: status });
      await stanjeLaden(jezik);
      return t("admin.izd_duell_ok", { zg: skupina, ed: edition, status: t(`admin.izd_st_${status}`), n: fmtZahl(r.promijenjeno) });
    });

  const skretnicaOsvjezi = () =>
    radnja(async () => {
      const r = await rpc<{ fragen: number }>("admin_weiche_auffrischen", { p_jezik: jezik });
      await rpc("admin_stanje_snimi_weiche", { p_jezik: jezik }); // snimka za Sadržaj › Izdanja
      await stanjeLaden(jezik);
      return t("admin.wei_ok", { n: fmtZahl(r.fragen) });
    });

  // stanja koraka
  const igraci = d ? Object.entries(d.veze).filter(([, i]) => i === jezik).map(([j]) => j).sort() : [];
  const aktivno = s ? s.izdanja.reduce((n, x) => n + x.aktiv, 0) : 0;
  const temeOk = s ? s.teme.filter((x) => x.aktiv >= s.tema_min).length : 0;
  const skStaro = !!s && s.weiche_ukupno !== s.duel_s_podrucjem;
  const podrucjaOk = s ? s.weiche.filter((x) => x.fragen >= s.weiche_min).length : 0;
  const skOk = !!s && !skStaro && podrucjaOk >= s.weiche_wahl;
  const izdOk = !!s && aktivno > 0 && !s.izdanja.some((x) => x.status === "fertig" && x.tekst < x.ukupno);
  const temeGotovo = !!s && temeOk >= 3;
  const st = (ok: boolean): KorakStanje => (s ? (ok ? "gotovo" : "nedostaje") : null);
  const stanja: KorakStanje[] = [st(igraci.length > 0), st(izdOk), st(temeGotovo), st(skOk), st(igraci.length > 0 && izdOk && temeGotovo && skOk)];

  function sadrzaj() {
    if (!s || !d) return <p className="a-leise">{t("allgemein.laedt")}</p>;
    switch (korak) {
      case 1: {
        const regija = ir ? d.ir.find((r) => r.sifra === ir) : undefined;
        const bez = (regija?.jezici ?? []).filter((j) => !d.veze[j]);
        const ostali = d.jezici.filter((j) => d.veze[j.kod] !== jezik);
        return (
          <div className="a-stapel">
            <p className="a-klein">{t("admin.dj_igraci_h")}</p>
            {igraci.length ? (
              <ul className="a-klein">
                {igraci.map((j) => (
                  <li key={j}>
                    {j} · {naziv(j)}{" "}
                    <button type="button" className="a-link-knopf" disabled={laeuft} onClick={() => void vezaSetzen(j, null)}>
                      {t("admin.dj_makni")}
                    </button>
                  </li>
                ))}
              </ul>
            ) : (
              <p className="a-meldung a-klein">{t("admin.dj_igraci_nema")}</p>
            )}
            <label className="a-filter">
              <span>{t("admin.dj_dodaj")}</span>
              <select value="" disabled={laeuft} onChange={(e) => e.target.value && void vezaSetzen(e.target.value, jezik)}>
                <option value="">–</option>
                {ostali.map((j) => (
                  <option key={j.kod} value={j.kod}>
                    {j.kod} · {j.naziv}
                    {d.veze[j.kod] ? ` (${t("admin.dj_sada", { izvor: d.veze[j.kod] })})` : ""}
                  </option>
                ))}
              </select>
            </label>
            {bez.length > 0 && <p className="a-meldung a-klein">{t("admin.dj_ir_bez", { liste: bez.join(", ") })}</p>}
          </div>
        );
      }
      case 2:
        return (
          <div className="a-stapel">
            <p className="a-leise a-klein">{t("admin.dj_izd_h")}</p>
            <table className="a-tab a-izd-tab">
              <thead>
                <tr>
                  <th>{t("admin.dj_t_skupina")}</th>
                  <th>{t("admin.izd_ausgabe")}</th>
                  <th>{t("admin.dj_t_ukupno")}</th>
                  <th>{t("admin.dj_t_tekst")}</th>
                  <th>{t("admin.dj_t_aktiv")}</th>
                  <th>{t("admin.izd_status")}</th>
                </tr>
              </thead>
              <tbody>
                {s.izdanja.map((x) => (
                  <tr key={x.skupina + x.edition}>
                    <td>
                      <b>{x.skupina}</b>
                    </td>
                    <td>{x.edition}</td>
                    <td>{fmtZahl(x.ukupno)}</td>
                    <td className={x.tekst < x.ukupno ? "a-warn" : undefined}>{fmtZahl(x.tekst)}</td>
                    <td>{fmtZahl(x.aktiv)}</td>
                    <td>
                      <select className="a-izd-status" value={x.status} disabled={laeuft} onChange={(e) => void statusSetzen(x.skupina, x.edition, x.status, e.target.value as Status)}>
                        {STATUS.map((y) => (
                          <option key={y} value={y} disabled={y === "fertig" && x.tekst < x.ukupno && x.status !== "fertig"}>
                            {t(`admin.izd_st_${y}`)}
                          </option>
                        ))}
                      </select>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        );
      case 3:
        return (
          <div className="a-stapel">
            <p className="a-leise a-klein">{t("admin.dj_teme_h", { n: fmtZahl(s.tema_min), ok: fmtZahl(temeOk), sve: fmtZahl(s.teme.length) })}</p>
            <table className="a-tab a-izd-tab">
              <thead>
                <tr>
                  <th>{t("admin.dj_t_tema")}</th>
                  <th>{t("admin.dj_t_aktiv")}</th>
                </tr>
              </thead>
              <tbody>
                {s.teme.map((x) => (
                  <tr key={x.tema}>
                    <td>
                      <b>{x.tema}</b> {x.naziv ?? ""}
                    </td>
                    <td className={x.aktiv < s.tema_min ? "a-warn" : undefined}>{fmtZahl(x.aktiv)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        );
      case 4:
        return (
          <div className="a-stapel">
            <div className="a-werkzeuge">
              <p className="a-leise a-klein">{t("admin.dj_sk_h", { wahl: fmtZahl(s.weiche_wahl), min: fmtZahl(s.weiche_min) })}</p>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft} onClick={() => void skretnicaOsvjezi()}>
                  {laeuft ? t("allgemein.laedt") : t("admin.wei_auffrischen")}
                </button>
              </div>
            </div>
            {skStaro && <p className="a-meldung a-klein">{t("admin.dj_sk_staro", { w: fmtZahl(s.weiche_ukupno), d: fmtZahl(s.duel_s_podrucjem) })}</p>}
            <table className="a-tab a-izd-tab">
              <thead>
                <tr>
                  <th>{t("admin.dj_t_podrucje")}</th>
                  <th>{t("admin.wei_fragen")}</th>
                  <th>{t("admin.wei_verweis")}</th>
                  <th>{t("admin.wei_nicht_dazu")}</th>
                </tr>
              </thead>
              <tbody>
                {s.weiche.map((x) => (
                  <tr key={x.bereich}>
                    <td>{bereichText(x.bereich)}</td>
                    <td className={x.fragen < s.weiche_min ? "a-warn" : undefined}>{fmtZahl(x.fragen)}</td>
                    <td>{fmtZahl(x.verweis)}</td>
                    <td>{fmtZahl(x.nicht_dazu)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        );
      default:
        return (
          <div className="a-stapel">
            <ul>
              {KORACI.slice(0, -1).map((k, i) => (
                <li key={k}>
                  {stanja[i] === "gotovo" ? "✅" : "⚠️"} {i + 1}. {t(k)}
                </li>
              ))}
            </ul>
            <p>
              {t("admin.dj_pregled", {
                duel: fmtZahl(aktivno),
                teme: fmtZahl(temeOk),
                sk: fmtZahl(s.weiche.reduce((n, x) => n + x.fragen, 0)),
                bereiche: fmtZahl(podrucjaOk),
              })}
            </p>
            {igraci.length > 0 && <p className="a-leise a-klein">{t("admin.dj_igraci_h")} {igraci.join(", ")}</p>}
          </div>
        );
    }
  }

  const izbor = d && ir !== null ? duelJezici(d, ir) : [];
  return (
    <Gruppe>
      <div className="a-stapel">
        <div className="a-filter">
          {d && ir !== null && (
            <label>
              <span>{t("admin.lg_ir_liga")}</span>
              <select
                value={ir}
                disabled={laeuft}
                onChange={(e) => {
                  setIr(e.target.value);
                  setJezik(duelJezici(d, e.target.value)[0] ?? "");
                }}
              >
                {d.ir.map((r) => (
                  <option key={r.sifra} value={r.sifra}>
                    {r.sifra}
                  </option>
                ))}
                <option value={BEZ_IR}>{t("admin.lg_bez_ir")}</option>
              </select>
            </label>
          )}
          <label>
            <span>{t("admin.dj_jezik")}</span>
            <select value={jezik} disabled={laeuft} onChange={(e) => setJezik(e.target.value)}>
              {izbor.map((j) => (
                <option key={j} value={j}>
                  {j} · {naziv(j)}
                </option>
              ))}
            </select>
          </label>
          <Tipp text={t("admin.dj_tipp")} label={t("tipp.was_ist", { name: t("admin.dj_tab") })} />
        </div>
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        {jezik && (
          <Carobnjak
            titel={t("admin.dj_titel", { jezik: `${jezik} · ${naziv(jezik)}` })}
            koraci={KORACI.map((k, i) => ({ naslov: t(k), stanje: stanja[i] }))}
            korak={korak}
            setKorak={setKorak}
            slobodno
            laeuft={laeuft}
          >
            {sadrzaj()}
          </Carobnjak>
        )}
      </div>
    </Gruppe>
  );
}
