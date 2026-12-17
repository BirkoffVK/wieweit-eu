"use client";
// Sprint 78-07 (Č3 Novi izvor pitanja – jezik ili varijanta, npr. en-US, sr-RS, es-ES). 79-05: prijevod / prilagodba promptom u koraku 5
// (IzvorPrilagodba) – bez Claudea u chatu. Stanje iz baze (admin_izvor_stand).
// 1 izvor (postojeći ili novi: admin_izvor_neu) · 2 polazni izvor i izdanje · 3 geografija (pravilo 11: kandidati admin_izvor_geografija,
// označeno = izostavlja se) · 4 kopija (admin_izvor_kopieren: qa '00', bez odobrenja) · 5 prijevod / prilagodba (stanje) · 6 nazivi grupa ·
// 7 odobrenje (admin_ed_freigabe_skupno, po grupi ili sve) · 8 izdanje gotovo (Vožnja i Duel) · 9 u igru (izvor igri istog jezika).
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import IzvorJezici from "./IzvorJezici";
import RazlikovneRijeci from "./RazlikovneRijeci";
import IzvorPrilagodba from "./IzvorPrilagodba";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Zg = { id: string; name: string; sprache: string; gebiet: string };
type Optionen = { zielgruppen: (Zg & { izdanja: { edition: string; fragen: number }[] })[] };
type Izd = {
  edition: string;
  fragen: number;
  mit_text: number;
  pregledano: number;
  odobreno: number;
  neodobreno_po_grupi: Record<string, number>;
  status: string;
  duel_status: string;
  duel: number;
  duel_aktiv: number;
};
type Stand = { izvor: Zg; jezik: string; izdanja: Izd[]; gruppen_namen: number; igre: { kod: string; naziv: string; aktiv: boolean; koristi: boolean }[] };
type Geo = { code: string; gruppe: string; geltung: string | null; frage: string | null; antworten: number; predlog: boolean };

const SCHRITTE: TextKey[] = ["admin.iz_s_izvor", "admin.iz_s_polazni", "admin.iz_s_geo", "admin.iz_s_kopija", "admin.iz_s_prijevod", "admin.iz_s_grupe", "admin.iz_s_odobrenje", "admin.iz_s_gotovo", "admin.iz_s_igra"];
const GRUPEN_NAMEN = 168; // 24 grupe + 144 podgrupe
const fehlerText = (e: unknown) => {
  const m = (e instanceof Error ? e.message : String(e)).replace(/^.*?(izvor:\w+|izdanje:\w+).*$/, "$1");
  const k: string = `admin.iz_fehler_${m.replace(":", "_")}`;
  const k2: string = `admin.izd_fehler_${m.replace(/^izdanje:/, "")}`;
  return textDa(k) ? t(k) : textDa(k2) ? t(k2) : aktionFehler(e);
};

export default function Izvor() {
  const [korak, setKorak] = useKorak(SCHRITTE.length);
  const [opt, setOpt] = useState<Optionen | null>(null);
  const [izvor, setIzvor] = useState("");
  const [stand, setStand] = useState<Stand | null>(null);
  const [von, setVon] = useState("");
  const [ed, setEd] = useState("");
  const [geo, setGeo] = useState<Geo[] | null>(null);
  const [ohne, setOhne] = useState<Set<string>>(new Set());
  const [neu, setNeu] = useState({ id: "", sprache: "", gebiet: "", name: "" });
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const optLaden = useCallback(async () => setOpt(await rpc<Optionen>("admin_ed_optionen")), []);
  useEffect(() => {
    const u = new URLSearchParams(window.location.search);
    if (u.get("izvor")) setIzvor(u.get("izvor")!);
    if (u.get("izdanje")) setEd(u.get("izdanje")!);
    optLaden().catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [optLaden]);
  const standLaden = useCallback(async (id: string) => setStand(await rpc<Stand>("admin_izvor_stand", { p_id: id })), []);
  useEffect(() => {
    if (!izvor) return;
    setStand(null);
    standLaden(izvor).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [izvor, standLaden]);
  const s = stand?.izvor.id === izvor ? stand : null;
  // izdanje: izabrano, inače prvo izdanje izvora
  const edAkt = ed || s?.izdanja.find((x) => x.fragen > 0)?.edition || "";
  const iz = s?.izdanja.find((x) => x.edition === edAkt) ?? null;
  // geografija se učitava kad je izabran polazni izvor i izdanje
  useEffect(() => {
    if (korak !== 3 || !von || !edAkt || !izvor) return;
    setGeo(null);
    rpc<Geo[]>("admin_izvor_geografija", { p_von: von, p_edition: edAkt, p_ziel: izvor })
      .then((g) => {
        setGeo(g);
        setOhne(new Set(g.filter((x) => x.predlog).map((x) => x.code)));
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [korak, von, edAkt, izvor]);

  async function radnja(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const text = await f();
      if (izvor) await standLaden(izvor);
      await optLaden();
      setMeldung({ text });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const izvorNeu = () =>
    radnja(async () => {
      const z = await rpc<Zg>("admin_izvor_neu", { p_id: neu.id.trim(), p_sprache: neu.sprache.trim().toLowerCase(), p_gebiet: neu.gebiet.trim(), p_name: neu.name.trim() });
      setIzvor(z.id);
      setNeu({ id: "", sprache: "", gebiet: "", name: "" });
      return t("admin.iz_neu_ok", { id: z.id });
    });
  const kopieren = async () => {
    if (!(await frage(t("admin.iz_kopija_frage", { von, ed: edAkt, ziel: izvor, n: fmtZahl(ohne.size) }), t("admin.iz_kopija_knopf")))) return;
    await radnja(async () => {
      const r = await rpc<{ kopirano: number; izostavljeno: number; vec_postoji: number }>("admin_izvor_kopieren", { p_von: von, p_edition: edAkt, p_ziel: izvor, p_ohne: [...ohne] });
      setEd(edAkt);
      return t("admin.iz_kopija_ok", { n: fmtZahl(r.kopirano), ohne: fmtZahl(r.izostavljeno), vorh: fmtZahl(r.vec_postoji) });
    });
  };
  const freigabe = (gruppe: string | null) =>
    radnja(async () => {
      const r = await rpc<{ n: number }>("admin_ed_freigabe_skupno", { p_zielgruppe: izvor, p_edition: edAkt, p_gruppe: gruppe, p_freigabe: true });
      return t("admin.iz_odobreno_ok", { n: fmtZahl(r.n) });
    });
  const gotovo = (art: "fahren" | "duell") =>
    radnja(async () => {
      if (art === "fahren") await rpc("admin_izdanje_status_setzen", { p_zielgruppe: izvor, p_edition: edAkt, p_status: "fertig" });
      else await rpc("admin_duell_izdanje_status_setzen", { p_zielgruppe: izvor, p_edition: `ed_${edAkt}`, p_status: "fertig" });
      return t("admin.iz_gotovo_ok");
    });
  const uIgru = (kod: string) =>
    radnja(async () => {
      const { data, error } = await sb().from("igre").select("quellen").eq("kod", kod).maybeSingle();
      if (error) throw new Error(error.message);
      const q = ((data as { quellen: { quelle: string; izdanje: string }[] | null } | null)?.quellen ?? []).filter((x) => x.quelle !== izvor);
      await rpc("admin_igra_speichern", { p_igra: kod, p: { quellen: [...q, { quelle: izvor, izdanje: edAkt }] } });
      return t("admin.iz_igra_ok", { igra: kod });
    });

  const zgs = opt?.zielgruppen ?? [];
  const vonZg = zgs.find((z) => z.id === von);
  const ima = !!iz && iz.fragen > 0;
  const stanja: KorakStanje[] = s
    ? [
        "gotovo",
        ima ? "gotovo" : von && edAkt ? null : "nedostaje",
        ima ? "gotovo" : null,
        ima ? "gotovo" : "nedostaje",
        !ima ? null : iz!.mit_text >= iz!.fragen && iz!.pregledano >= iz!.fragen ? "gotovo" : "nedostaje",
        s.gruppen_namen >= GRUPEN_NAMEN ? "gotovo" : "nedostaje",
        !ima ? null : iz!.odobreno >= iz!.fragen ? "gotovo" : "nedostaje",
        !ima ? null : iz!.status === "fertig" && (!iz!.duel || iz!.duel_status === "fertig") ? "gotovo" : "nedostaje",
        s.igre.some((g) => g.koristi) ? "gotovo" : "nedostaje",
      ]
    : [];
  const znak = (x: KorakStanje) => (x === "gotovo" ? "✅" : x === "nedostaje" ? "⚠️" : x === "ceka" ? "⏳" : "");

  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.iz_titel")}</h2>
        <Tipp text={t("admin.iz_tipp")} label={t("tipp.was_ist", { name: t("admin.iz_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <Carobnjak
        koraci={SCHRITTE.map((k, i) => ({ naslov: t(k), stanje: stanja[i] ?? null }))}
        korak={korak}
        setKorak={setKorak}
        slobodno={!!s}
        laeuft={laeuft}
        izbor={
          korak > 1 && s ? (
            // 79 (Kresimir 11. 12.): sve izabrano u prethodnim koracima
            <span>
              <b>{t("admin.td_izabrano")}:</b>{" "}
              {[
                `${s.izvor.id} · ${s.izvor.name}`,
                `${t("admin.iz_f_sprache")}: ${s.izvor.sprache}`,
                korak > 2 && von ? `${t("admin.iz_s_polazni")}: ${von}` : "",
                edAkt ? `ed_${edAkt}` : "",
                korak > 3 && ohne.size ? `${t("admin.iz_s_geo")}: −${fmtZahl(ohne.size)}` : "",
              ]
                .filter(Boolean)
                .join(" · ")}
            </span>
          ) : undefined
        }
        dalje={{ ok: korak === 1 ? !!s : korak === 2 ? ima || (!!von && !!edAkt) : true }}
      >
        {/* 1 – izvor */}
        {korak === 1 && (
          <>
            {!opt && <p className="a-leise">{t("allgemein.laedt")}</p>}
            {/* 79 (Kresimir 11. 12.): padajući izbornik umjesto kartica; podaci izabranog izvora ispod */}
            <div className="a-filter">
              <label>
                <span>{t("admin.iz_s_izvor")}</span>
                <select value={izvor} onChange={(e) => (setIzvor(e.target.value), setEd(""), setVon(""))}>
                  <option value="">–</option>
                  {abc(zgs, (z) => z.id).map((z) => (
                    <option key={z.id} value={z.id}>
                      {z.id} · {z.name}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            {(() => {
              const z = zgs.find((x) => x.id === izvor);
              return z ? (
                <p className="a-hinweisbox">
                  {t("admin.iz_info", { sprache: z.sprache, n: fmtZahl(z.izdanja.reduce((a, x) => a + x.fragen, 0)), izdanja: z.izdanja.map((x) => `ed_${x.edition}`).join(", ") || "–" })}
                </p>
              ) : null;
            })()}
            {/* 81-06: dodatni jezici izvora (igra s više jezika) */}
            {izvor && <IzvorJezici key={izvor} izvor={izvor} />}
            <h4 className="a-zwischentitel">{t("admin.iz_neu_titel")}</h4>
            <div className="a-filter">
              {(
                [
                  ["id", "admin.iz_f_id", "en-US"],
                  ["sprache", "admin.iz_f_sprache", "en"],
                  ["gebiet", "admin.iz_f_gebiet", "US"],
                  ["name", "admin.iz_f_name", "English – United States"],
                ] as const
              ).map(([k, label, ph]) => (
                <label key={k}>
                  <span>{t(label)}</span>
                  <input value={neu[k]} placeholder={ph} onChange={(e) => setNeu({ ...neu, [k]: e.target.value })} className={k === "name" ? undefined : "a-schmal"} />
                </label>
              ))}
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft || !/^[a-z]{2}-[A-Z]{2,4}$/.test(neu.id.trim()) || !/^[a-z]{2,3}$/i.test(neu.sprache.trim())} onClick={izvorNeu}>
                  {t("admin.iz_neu_knopf")}
                </button>
              </div>
            </div>
          </>
        )}

        {korak > 1 && !s && <p className="a-leise">{t("allgemein.laedt")}</p>}

        {/* 2 – polazni izvor i izdanje */}
        {korak === 2 && s && (
          <>
            {ima && <p className="a-hinweisbox gruen">{t("admin.iz_ima", { n: fmtZahl(iz!.fragen), ed: edAkt })}</p>}
            <p className="a-leise a-klein">{t("admin.iz_polazni_h", { ziel: s.izvor.id })}</p>
            <div className="a-filter">
              <label>
                <span>{t("admin.iz_s_polazni")}</span>
                <select value={von} onChange={(e) => (setVon(e.target.value), setEd(""))}>
                  <option value="">–</option>
                  {abc(zgs, (z) => z.id).filter((z) => z.id !== izvor && z.izdanja.length).map((z) => (
                    <option key={z.id} value={z.id}>
                      {z.id} · {z.name}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                <span>{t("admin.iz_f_izdanje")}</span>
                <select value={ed} onChange={(e) => setEd(e.target.value)} disabled={!vonZg}>
                  <option value="">–</option>
                  {(vonZg?.izdanja ?? []).map((x) => (
                    <option key={x.edition} value={x.edition}>
                      ed_{x.edition} · {t("admin.iz_fragen_n", { n: fmtZahl(x.fragen) })}
                    </option>
                  ))}
                </select>
              </label>
            </div>
          </>
        )}

        {/* 3 – geografija (pravilo 11) */}
        {korak === 3 && s && (
          <>
            {!von || !edAkt ? (
              <p className="a-hinweisbox">{t(ima ? "admin.iz_geo_gotovo" : "admin.iz_geo_najprije")}</p>
            ) : !geo ? (
              <p className="a-leise">{t("allgemein.laedt")}</p>
            ) : (
              <>
                <p className="a-leise a-klein">{t("admin.iz_geo_h", { gebiet: s.izvor.gebiet, n: fmtZahl(geo.length), ohne: fmtZahl(ohne.size) })}</p>
                <div className="a-tab-scroll">
                  <table className="a-tab a-links a-umbruch">
                    <thead>
                      <tr>
                        <th>{t("admin.iz_geo_ohne")}</th>
                        <th>{t("admin.iz_geo_code")}</th>
                        <th>{t("admin.iz_geo_frage")}</th>
                        <th>{t("admin.iz_geo_geltung")}</th>
                        <th>{t("admin.iz_geo_antw")}</th>
                      </tr>
                    </thead>
                    <tbody>
                      {geo.map((g) => (
                        <tr key={g.code}>
                          <td>
                            <input
                              type="checkbox"
                              aria-label={g.code}
                              checked={ohne.has(g.code)}
                              onChange={() => setOhne((o) => (o.has(g.code) ? new Set([...o].filter((x) => x !== g.code)) : new Set([...o, g.code])))}
                            />
                          </td>
                          <td className="a-nw">{g.code}</td>
                          <td>{g.frage ?? "–"}</td>
                          <td className={g.predlog ? "a-warn" : undefined}>{g.geltung ?? "–"}</td>
                          <td>{fmtZahl(g.antworten)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
                <p className="a-leise a-klein">{t("admin.iz_geo_info")}</p>
              </>
            )}
          </>
        )}

        {/* 4 – kopija */}
        {korak === 4 && s && (
          <>
            {ima ? (
              <p className="a-hinweisbox gruen">{t("admin.iz_ima", { n: fmtZahl(iz!.fragen), ed: edAkt })}</p>
            ) : !von || !edAkt ? (
              <p className="a-hinweisbox">{t("admin.iz_geo_najprije")}</p>
            ) : (
              <>
                <ul className="a-klein">
                  <li>{t("admin.iz_kopija_p", { von, ed: edAkt, ziel: izvor, n: fmtZahl((vonZg?.izdanja.find((x) => x.edition === edAkt)?.fragen ?? 0) - ohne.size), ohne: fmtZahl(ohne.size) })}</li>
                  <li>{t("admin.iz_kopija_p2")}</li>
                </ul>
                <div className="a-zeile-rechts">
                  <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={kopieren}>
                    {t("admin.iz_kopija_knopf")}
                  </button>
                </div>
              </>
            )}
          </>
        )}

        {/* 5 – prijevod / prilagodba */}
        {korak === 5 && s && (
          <>
            {iz ? (
              <ul className="a-stapel a-klein">
                <li>{znak(iz.mit_text >= iz.fragen ? "gotovo" : "nedostaje")} {t("admin.iz_text", { sprache: s.izvor.sprache, n: fmtZahl(iz.mit_text), von: fmtZahl(iz.fragen) })}</li>
                <li>{znak(iz.pregledano >= iz.fragen ? "gotovo" : "nedostaje")} {t("admin.iz_pregledano", { n: fmtZahl(iz.pregledano), von: fmtZahl(iz.fragen) })}</li>
              </ul>
            ) : (
              <p className="a-leise">–</p>
            )}
            {/* 81-06: stanje prijevoda dodatnih jezika */}
            <IzvorJezici key={`st-${izvor}`} izvor={izvor} samoStanje />
            {/* 79 (Kresimir 11. 12.): prijevod se radi izvana – kvačica „prijevod je ispravan“ = sve pregledano, dalje */}
            {iz && edAkt && iz.mit_text > 0 && (
              <label className="a-pl-wahl an">
                <input
                  type="checkbox"
                  checked={iz.pregledano >= iz.fragen}
                  disabled={laeuft}
                  onChange={(e) =>
                    radnja(async () => {
                      const r = await rpc<{ fragen: number; antworten: number }>("admin_izvor_prijevod_potvrdi", { p_izvor: izvor, p_ed: edAkt, p_ok: e.target.checked });
                      return t(e.target.checked ? "admin.iz_potvrda_ok" : "admin.iz_potvrda_off", { fragen: fmtZahl(r.fragen), antworten: fmtZahl(r.antworten) });
                    })
                  }
                />
                <span className="a-pl-info">
                  <b>{t("admin.iz_potvrda", { sprache: s.izvor.sprache })}</b>
                  <span className="a-leise a-klein">{t("admin.iz_potvrda_h")}</span>
                </span>
              </label>
            )}
            <details>
              <summary className="a-klein">{t("admin.iz_prompt_ovdje")}</summary>
              <p className="a-leise a-klein">{t("admin.iz_prijevod_h", { izvor: s.izvor.id, ed: edAkt || "–" })}</p>
              {iz && edAkt && <IzvorPrilagodba key={izvor + edAkt} izvor={izvor} sprache={s.izvor.sprache} ed={edAkt} von={von} gotovo={() => standLaden(izvor)} />}
            </details>
            <div className="a-zeile">
              <Link className="a-knopf klein" href={`/editor/katalog/?zg=${encodeURIComponent(izvor)}&ed=${edAkt}`}>
                {t("admin.ed_katalog")}
              </Link>
              <Link className="a-knopf klein" href="/uebersetzung/">
                {t("admin.app_ue_batch")}
              </Link>
            </div>
          </>
        )}

        {/* 6 – nazivi grupa */}
        {korak === 6 && s && (
          <>
            <ul className="a-klein">
              <li>
                {znak(s.gruppen_namen >= GRUPEN_NAMEN ? "gotovo" : "nedostaje")} {t("admin.iz_grupe", { n: fmtZahl(s.gruppen_namen), von: fmtZahl(GRUPEN_NAMEN) })}
              </li>
            </ul>
            <Link className="a-knopf klein" href="/editor/gruppen/">
              {t("admin.gr_titel")}
            </Link>
          </>
        )}

        {/* 7 – odobrenje */}
        {korak === 7 && s && iz && (
          <>
            <p className="a-leise a-klein">{t("admin.iz_odobrenje_h", { n: fmtZahl(iz.odobreno), von: fmtZahl(iz.fragen) })}</p>
            {Object.keys(iz.neodobreno_po_grupi).length > 0 && (
              <div className="a-zeile">
                {Object.entries(iz.neodobreno_po_grupi)
                  .sort(([a], [b]) => a.localeCompare(b))
                  .map(([g, n]) => (
                    <button key={g} type="button" className="a-knopf klein" disabled={laeuft} onClick={() => freigabe(g)}>
                      {t("admin.iz_odobri_grupu", { g, n: fmtZahl(n) })}
                    </button>
                  ))}
              </div>
            )}
            <div className="a-zeile-rechts">
              <Link className="a-knopf klein" href={`/editor/katalog/?zg=${encodeURIComponent(izvor)}&ed=${edAkt}`}>
                {t("admin.ed_katalog")}
              </Link>
              <button type="button" className="a-knopf" disabled={laeuft || iz.odobreno >= iz.fragen} onClick={() => freigabe(null)}>
                {t("admin.iz_odobri_sve")}
              </button>
            </div>
            <p className="a-leise a-klein">{t("admin.iz_odobrenje_info")}</p>
          </>
        )}

        {/* 8 – izdanje gotovo */}
        {korak === 8 && s && iz && (
          <div className="a-stapel">
            {/* 92-07: razlikovne riječi nakon dopune odgovora – prije „Izdanje gotovo“ */}
            {s && <RazlikovneRijeci zielgruppe={s.izvor.id} />}
            <ul className="a-stapel a-klein">
              <li>
                {znak(iz.status === "fertig" ? "gotovo" : "nedostaje")} {t("admin.iz_gotovo_fahren", { ed: edAkt })}{" "}
                {iz.status !== "fertig" && (
                  <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => gotovo("fahren")}>
                    {t("admin.iz_gotovo_knopf")}
                  </button>
                )}
              </li>
              <li>
                {iz.duel ? znak(iz.duel_status === "fertig" ? "gotovo" : "nedostaje") : ""} {t("admin.iz_gotovo_duel", { n: fmtZahl(iz.duel), aktiv: fmtZahl(iz.duel_aktiv) })}{" "}
                {iz.duel > 0 && iz.duel_status !== "fertig" && (
                  <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => gotovo("duell")}>
                    {t("admin.iz_gotovo_knopf")}
                  </button>
                )}
              </li>
            </ul>
          </div>
        )}

        {/* 9 – u igru */}
        {korak === 9 && s && (
          <>
            <p className="a-leise a-klein">{t("admin.iz_igra_h", { jezik: s.jezik })}</p>
            {!s.igre.length && <p className="a-hinweisbox">{t("admin.iz_igra_keine", { jezik: s.jezik })}</p>}
            <ul className="a-stapel a-klein">
              {s.igre.map((g) => (
                <li key={g.kod}>
                  {znak(g.koristi ? "gotovo" : null)} <b>{g.kod}</b> · {g.naziv} · {t(g.aktiv ? "admin.start_aktiv" : "admin.start_inaktiv")}{" "}
                  {!g.koristi && edAkt && (
                    <button type="button" className="a-knopf klein" disabled={laeuft || iz?.status !== "fertig"} onClick={() => uIgru(g.kod)}>
                      {t("admin.iz_igra_knopf")}
                    </button>
                  )}{" "}
                  <Link href={`/inhalte/start/?igra=${encodeURIComponent(g.kod)}&korak=3`}>{t("admin.start_tab")}</Link>
                </li>
              ))}
            </ul>
            {iz?.status !== "fertig" && <p className="a-leise a-klein">{t("admin.iz_igra_tek_gotovo")}</p>}
            <Link className="a-knopf klein" href="/inhalte/start/">
              {t("admin.iz_igra_nova")}
            </Link>
          </>
        )}
      </Carobnjak>
    </Gruppe>
  );
}
