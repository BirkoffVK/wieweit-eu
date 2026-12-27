"use client";
// Sprint 74-02 (Kresimir 8. 12. 2026): Inhalte › Izdanja – po ciljnoj skupini njezina izdanja na jednom mjestu:
// status (in_arbeit → fertig → archiv), pitanja, prijevod (tekst pitanja i nazivi aktivnih odgovora na jeziku skupine), odobreno,
// za koliko dana su dovoljna (8 pitanja po danu) i kada su u igri (katalog_objave). „Izdanje gotovo“ samo kad je sve prevedeno i
// odobreno (provjera u bazi: admin_izdanje_status_setzen). „U Editoru“ otvara Editor s tom skupinom i izdanjem.
// 74-08 (Kresimir 9. 12. 2026): dva dijela – VOŽNJA (Fahren / Drive, prije „Katalog“) i DUEL (izdanje × jezik; izdanja po skupini slijede);
// tablice zbijene da sve stane bez klizanja: odobreno/ukupno u jednom stupcu, status kao izbornik, kraći datumi.
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { snimkaKljuc, starost, zastarjelo, type Snimka, type Stanje } from "@/lib/stanje";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import IzvorJezici from "./IzvorJezici";
import RazlikovneRijeci from "./RazlikovneRijeci";
import { WeicheStand } from "./WeicheStand";
import { ebeneText } from "./EditorKatalog";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, textDa, tn } from "@web/lib/texte";

type Status = "in_arbeit" | "fertig" | "archiv";
type Izdanje = {
  edition: string; status: Status; fragen: number; inaktiv: number; freigegeben: number;
  // 15. 12. 2026: pregled bez provjere naziva odgovora (antworten_ohne_name = null) – gumb „Provjeri“ po izdanju (admin_izdanje_provjera)
  unvollstaendig: number; antworten_ohne_name: number | null; von: string | null; bis: string | null;
};
type Zg = { id: string; name: string; sprache: string; aktiv: boolean; spiele: string[]; razine: Record<string, number>; izdanja: Izdanje[] }; // 87-13: razine
type Duell = { zielgruppe: string; edition: string; status: Status; fragen: number; aktiv: number; mit_text: number | null }; // 75-06b: po skupini; 15. 12.: mit_text null – provjera kod „gotovo“
type Pregled = { heute: string; editionen: { edition: string; name: string }[]; zielgruppen: Zg[]; duell: Duell[] };
type Meldung = { text: string; fehler?: boolean };

const FRAGEN_PRO_TAG = 8;
const STATUS: Status[] = ["in_arbeit", "fertig", "archiv"];
const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "2-digit", timeZone: "UTC" });

function fehlerText(e: unknown): string {
  const kod = /izdanje:(\w+)/.exec(e instanceof Error ? e.message : String(e))?.[1];
  return kod && textDa(`admin.izd_fehler_${kod}`) ? t(`admin.izd_fehler_${kod}` as Parameters<typeof t>[0]) : aktionFehler(e);
}

export default function Izdanja() {
  const [p, setP] = useState<Pregled | null>(null);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  // 87-13: filter po razini pitanja (zajednička / Interrail / nacionalna) i po regiji ili zemlji
  const [razina, setRazina] = useState("");
  const [provjera, setProvjera] = useState<Record<string, { unvollstaendig: number; antworten_ohne_name: number }>>({});
  const provjeri = async (zg: string, ed: string) => {
    try {
      const r = await rpc<{ unvollstaendig: number; antworten_ohne_name: number }>("admin_izdanje_provjera", { p_zielgruppe: zg, p_edition: ed });
      setProvjera((x) => ({ ...x, [`${zg}|${ed}`]: r }));
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    }
  };

  // 16. 12. 2026: teška brojanja (prijevod, razlikovne riječi, Skretnica) samo iz snimke; „Snimi stanje“ broji skupinu po skupinu i jezik po jezik
  const [stanje, setStanje] = useState<Stanje | null>(null);
  const [snima, setSnima] = useState(false);
  const snimkaUpisi = useCallback((s: Snimka) => {
    setStanje((x) => (x ? { ...x, snimke: [...x.snimke.filter((y) => snimkaKljuc(y) !== snimkaKljuc(s)), s] } : x));
  }, []);

  const laden = useCallback(() => {
    rpc<Pregled>("admin_izdanja_pregled")
      .then(setP)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
    rpc<Stanje>("admin_stanje")
      .then(setStanje)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);
  useEffect(() => laden(), [laden]);

  async function stanjeSnimi() {
    if (!p || !stanje) return;
    setSnima(true);
    setMeldung(null);
    try {
      const izvor = p.zielgruppen.filter((z) => z.izdanja.length).flatMap((z) => (stanje.jezici[z.id] ?? [z.sprache]).map((j) => ({ zg: z.id, j })));
      const weiche = await rpc<string[]>("admin_weiche_jezici");
      const n = izvor.length + weiche.length;
      let i = 0;
      for (const x of izvor) {
        setMeldung({ text: t("admin.st_laeuft", { i: fmtZahl(++i), n: fmtZahl(n), was: `${x.zg} · ${x.j}` }) });
        snimkaUpisi(await rpc<Snimka>("admin_stanje_snimi_izvor", { p_zielgruppe: x.zg, p_sprache: x.j }));
      }
      for (const j of weiche) {
        setMeldung({ text: t("admin.st_laeuft", { i: fmtZahl(++i), n: fmtZahl(n), was: `${t("admin.wei_titel")} · ${j}` }) });
        snimkaUpisi(await rpc<Snimka>("admin_stanje_snimi_weiche", { p_jezik: j }));
      }
      setMeldung({ text: t("admin.st_ok", { n: fmtZahl(n) }) });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setSnima(false);
    }
  }
  const snimka = (vrsta: Snimka["vrsta"], kljuc: string, sprache: string) =>
    stanje?.snimke.find((s) => s.vrsta === vrsta && s.kljuc === kljuc && s.sprache === sprache);
  const izvorSnimka = (zg: string, j: string) => {
    const s = snimka("izvor", zg, j);
    return s?.vrsta === "izvor" ? s.podaci : undefined;
  };
  const najstarija = stanje?.snimke.reduce<string | null>((m, s) => (!m || s.snimljeno < m ? s.snimljeno : m), null);
  const weicheStand = (stanje?.snimke ?? []).flatMap((s) => (s.vrsta === "weiche" ? [{ jezik: s.sprache, red: s.podaci }] : [])).sort((a, b) => a.jezik.localeCompare(b.jezik));

  const edName = (e: string) => p?.editionen.find((x) => x.edition === e)?.name ?? e;
  const stName = (s: Status) => t(`admin.izd_st_${s}`);

  async function statusSetzen(zg: Zg, iz: Izdanje, status: Status) {
    if (status === iz.status) return;
    if (status === "fertig" && !(await frage(t("admin.izd_frage_fertig", { ed: edName(iz.edition), zg: zg.id }), t("admin.izd_knopf_fertig")))) return laden();
    setLaeuft(true);
    setMeldung(null);
    try {
      await rpc("admin_izdanje_status_setzen", { p_zielgruppe: zg.id, p_edition: iz.edition, p_status: status });
      setMeldung({ text: t("admin.izd_ok", { zg: zg.id, ed: edName(iz.edition), status: stName(status) }) });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
      laden();
    }
  }

  // 75-06b: izdanje duela – gotovo uključuje pitanja u duel skupine (provjera u bazi: tekst na jeziku skupine)
  async function duellStatus(d: Duell, status: Status) {
    if (status === d.status) return;
    if (!(await frage(t(status === "fertig" ? "admin.izd_duell_frage_an" : "admin.izd_duell_frage_aus", { ed: d.edition, zg: d.zielgruppe })))) return laden();
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rpc<{ promijenjeno: number }>("admin_duell_izdanje_status_setzen", { p_zielgruppe: d.zielgruppe, p_edition: d.edition, p_status: status });
      setMeldung({ text: t("admin.izd_duell_ok", { zg: d.zielgruppe, ed: d.edition, status: stName(status), n: fmtZahl(r.promijenjeno) }) });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
      laden();
    }
  }

  const imaRazinu = (z: Zg) => !razina || Object.keys(z.razine ?? {}).some((r) => r === razina || r.startsWith(`${razina}:`));
  const mitFragen = p?.zielgruppen.filter((z) => z.izdanja.length && imaRazinu(z)) ?? [];
  const sveRazine = [...new Set((p?.zielgruppen ?? []).flatMap((z) => Object.keys(z.razine ?? {})))].filter((r) => r !== "ko").sort();
  const ohneFragen = p?.zielgruppen.filter((z) => !z.izdanja.length) ?? [];

  return (
    <Gruppe bereich="inhalte">
      <section className="a-karte a-stapel">
        <div className="a-werkzeuge">
          <h2 className="a-zwischentitel">{t("admin.izd_titel")}</h2>
          <Tipp text={t("admin.izd_hinweis")} label={t("tipp.was_ist", { name: t("admin.izd_titel") })} />
          <div className="a-zeile-rechts">
            {/* 107-17: uz datum i starost; starije od tjedan dana = upozorenje (brojanje je teško, pa ostaje na gumb) */}
            <span className={najstarija && zastarjelo(najstarija, 7 * 24) ? "a-warn a-klein" : "a-leise a-klein"}>
              {najstarija
                ? t("admin.st_starost", { datum: fmtDatum(najstarija, { dateStyle: "short", timeStyle: "short" }), starost: starost(najstarija) })
                : stanje
                  ? t("admin.st_nema")
                  : t("allgemein.laedt")}
            </span>
            <Tipp text={t("admin.st_hinweis")} label={t("tipp.was_ist", { name: t("admin.st_snimi") })} />
            <button type="button" className="a-knopf" disabled={!p || !stanje || snima || laeuft} onClick={() => void stanjeSnimi()}>
              {snima ? t("allgemein.laedt") : t("admin.st_snimi")}
            </button>
          </div>
        </div>
        <p className="a-leise a-klein">{t("admin.izd_ablauf")}</p>
        <div className="a-filter">
          <label>
            <span>{t("admin.ed_ebene")}</span>
            <select value={razina} onChange={(e) => setRazina(e.target.value)}>
              <option value="">{t("admin.ed_ebene_alle")}</option>
              <option value="ko">{t("admin.ed_ebene_zaj")}</option>
              <option value="ir">{t("admin.ed_ebene_ir")}</option>
              <option value="nac">{t("admin.ed_ebene_nac")}</option>
              {sveRazine.map((r) => (
                <option key={r} value={r}>
                  {ebeneText(r)}
                </option>
              ))}
            </select>
          </label>
        </div>
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        {!p && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}
      </section>

      {/* 1 – vožnja: izdanja po ciljnoj skupini */}
      {p && (
        <section className="a-karte a-stapel">
          <h3 className="a-zwischentitel">{t("admin.izd_vozi_titel")}</h3>
          {!mitFragen.length && <p className="a-leise">{t("admin.izd_leer")}</p>}
          {mitFragen.map((zg) => (
            <div key={zg.id} className="a-stapel">
              <p className="a-izd-kopf">
                <b>
                  {zg.id} · {zg.name}
                </b>{" "}
                <span className="a-leise a-klein">{zg.spiele.length ? t("admin.izd_spiel", { spiele: zg.spiele.join(", ") }) : t("admin.izd_kein_spiel")}</span>{" "}
                <span className="a-leise a-klein">
                  · {Object.entries(zg.razine ?? {}).map(([r, n]) => `${ebeneText(r)} ${fmtZahl(n)}`).join(" - ")}
                </span>
              </p>
              <table className="a-tab a-izd-tab">
                <thead>
                  <tr>
                    <th>{t("admin.izd_ausgabe")}</th>
                    <th>{t("admin.izd_status")}</th>
                    <th>{t("admin.izd_freigegeben")}</th>
                    <th>{t("admin.izd_uebersetzt")}</th>
                    <th>{t("admin.izd_tage")}</th>
                    <th>{t("admin.izd_im_spiel")}</th>
                    <th />
                  </tr>
                </thead>
                <tbody>
                  {zg.izdanja.map((iz) => {
                    const pr = provjera[`${zg.id}|${iz.edition}`];
                    const offen = pr ? pr.unvollstaendig : iz.unvollstaendig;
                    const komplett = iz.fragen > 0 && offen === 0 && iz.freigegeben === iz.fragen;
                    return (
                      <tr key={iz.edition}>
                        <td>
                          <b>{edName(iz.edition)}</b>
                          {iz.status === "fertig" && !komplett && <div className="a-meldung a-klein">{t("admin.izd_warn_fertig")}</div>}
                        </td>
                        <td>
                          <select className="a-izd-status" value={iz.status} disabled={laeuft} onChange={(e) => statusSetzen(zg, iz, e.target.value as Status)}>
                            {STATUS.map((s) => (
                              <option key={s} value={s} disabled={s === "fertig" && !komplett && iz.status !== "fertig"}>
                                {stName(s)}
                              </option>
                            ))}
                          </select>
                        </td>
                        <td className={iz.freigegeben < iz.fragen ? "a-warn" : undefined}>
                          {fmtZahl(iz.freigegeben)} / {fmtZahl(iz.fragen)}
                          {iz.inaktiv > 0 && <div className="a-leise a-klein">{t("admin.izd_inaktiv", { n: fmtZahl(iz.inaktiv) })}</div>}
                        </td>
                        <td>
                          {offen > 0 ? (
                            <span className="a-warn" title={(pr?.antworten_ohne_name ?? 0) > 0 ? t("admin.izd_offen_antw", { n: fmtZahl(pr!.antworten_ohne_name) }) : undefined}>
                              {t("admin.izd_offen", { n: fmtZahl(offen) })}
                            </span>
                          ) : pr ? (
                            "✓"
                          ) : (
                            <>
                              {t("admin.izd_pitanja_ok")}{" "}
                              <button type="button" className="a-link-knopf" onClick={() => void provjeri(zg.id, iz.edition)}>
                                {t("admin.izd_provjeri")}
                              </button>
                            </>
                          )}
                        </td>
                        <td>{tn("admin.izd_tage_n", Math.floor(iz.fragen / FRAGEN_PRO_TAG))}</td>
                        <td>{iz.von && iz.bis ? t("admin.izd_von_bis", { von: kurz(iz.von), bis: kurz(iz.bis) }) : "–"}</td>
                        <td>
                          <Link href={`/editor/katalog/?zg=${encodeURIComponent(zg.id)}&ed=${encodeURIComponent(iz.edition)}`}>{t("admin.izd_editor")}</Link>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
              {/* 81-06: igra s više jezika – stanje prijevoda dodatnih jezika (samo izvori koji ih imaju) */}
              {stanje && (() => {
                const jezici = stanje.jezici[zg.id] ?? [zg.sprache];
                return (
                  <>
                    <IzvorJezici dodatni={jezici.slice(1)} stand={Object.fromEntries(jezici.map((j) => [j, izvorSnimka(zg.id, j)?.editionen]))} />
                    {/* 92-07: razlikovne riječi po jeziku (generator) */}
                    <RazlikovneRijeci
                      zielgruppe={zg.id}
                      jezici={jezici}
                      stand={Object.fromEntries(jezici.map((j) => [j, izvorSnimka(zg.id, j)?.kurz]))}
                      onSnimka={snimkaUpisi}
                    />
                  </>
                );
              })()}
            </div>
          ))}
          {ohneFragen.length > 0 && <p className="a-leise a-klein">{t("admin.izd_ohne", { liste: ohneFragen.map((z) => z.id).join(", ") })}</p>}
        </section>
      )}

      {/* 2 – duel po ciljnoj skupini (75-06b): gotovo = pitanja uključena u duel te skupine; u pripremi / arhiva = isključena */}
      {p && (
        <section className="a-karte a-stapel">
          <h3 className="a-zwischentitel">{t("admin.izd_duell_titel")}</h3>
          <p className="a-leise a-klein">{t("admin.izd_duell_hinweis")}</p>
          <table className="a-tab a-izd-tab">
            <thead>
              <tr>
                <th>{t("admin.app_gen_pk_skupina")}</th>
                <th>{t("admin.izd_ausgabe")}</th>
                <th>{t("admin.izd_status")}</th>
                <th>{t("admin.izd_fragen")}</th>
                <th>{t("admin.izd_aktiv")}</th>
                <th>{t("admin.izd_uebersetzt")}</th>
              </tr>
            </thead>
            <tbody>
              {p.duell.map((d) => {
                const komplett = d.fragen > 0 && (d.mit_text == null || d.mit_text >= d.fragen); // null: provjerava se kod „gotovo“
                return (
                  <tr key={d.zielgruppe + d.edition}>
                    <td>
                      <b>{d.zielgruppe}</b>
                    </td>
                    <td>{d.edition}</td>
                    <td>
                      <select className="a-izd-status" value={d.status} disabled={laeuft} onChange={(e) => duellStatus(d, e.target.value as Status)}>
                        {STATUS.map((s) => (
                          <option key={s} value={s} disabled={s === "fertig" && !komplett && d.status !== "fertig"}>
                            {stName(s)}
                          </option>
                        ))}
                      </select>
                    </td>
                    <td>{fmtZahl(d.fragen)}</td>
                    <td className={d.status === "fertig" && d.aktiv < d.fragen ? "a-warn" : undefined}>{fmtZahl(d.aktiv)}</td>
                    <td className={komplett ? undefined : "a-warn"}>{d.mit_text == null ? "–" : komplett ? "✓" : t("admin.izd_offen", { n: fmtZahl(d.fragen - d.mit_text) })}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </section>
      )}
      {/* 85-04: Skretnica iz duel-pitanja */}
      {stanje && <WeicheStand stand={weicheStand} onSnimka={snimkaUpisi} />}
    </Gruppe>
  );
}
