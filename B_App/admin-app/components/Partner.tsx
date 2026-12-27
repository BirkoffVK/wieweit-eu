"use client";
// Sprint 45-01d2a: Betrieb › Partner – prijenos kartice „Partner“ iz starog admina (37-09), iste funkcije baze:
// admin_partner (raspored, zakupi, prognoza), admin_partner_speichern / _storno / _konfig; logo u Supabase Storage (bucket „partner“).
// Vozila se prodaju po tjednima (ponedjeljak–nedjelja): raspored liga × vozilo × tjedan, popis zakupa, obrazac (novi / izmjena / storno).
// 45-01d2b: izvještaj za partnera, osnova za račun, CSV i Mediadaten – components/PartnerBericht.tsx (pregled na ekranu, pa ispis / PDF).
// 107-06 (Kresimir 27. 12. 2026): igre su sklopljene – otvorene su samo igre sa zakupom u razdoblju i igra iz zaglavlja. 107-15: novi zakup
// uvijek kroz karticu Novi zakup (gumb i „+“ u mreži vode onamo s izabranom igrom, vozilom i tjednom); ovdje samo izmjena postojećeg.
import Link from "next/link";
import { Fragment, useCallback, useEffect, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { igraNaziv, igraTekst, igreRedom } from "@/lib/igre";
import { LOGO_MAX, LOGO_TYPEN, euro, fahrzeugName, fahrzeuge, fehlerText, kw, ligaName, montag, prognose, status, tagKurz, tagPlus, tagText, vereinbarung, wochenZahl, zahl } from "@/lib/partner";
import type { Buchung, PartnerDaten } from "@/lib/partner";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { BerichtAnsicht, Mediadaten, alleCsv, berichtCsv, berichtLaden } from "./PartnerBericht";
import type { Bericht, BerichtArt } from "./PartnerBericht";
import { Tipp } from "./Tipp";
import { aktuelleZone, t, tn } from "@web/lib/texte";

type Entwurf = Omit<Buchung, "id"> & { id: string | null; wochen: number };
const heuteIso = (plus = 0) => new Intl.DateTimeFormat("sv-SE", { timeZone: aktuelleZone() }).format(Date.now() + plus * 86_400_000);

export default function Partner() {
  const [d, setD] = useState<PartnerDaten | null>(null);
  const [von, setVon] = useState(() => montag(heuteIso()));
  const [wochen, setWochen] = useState(12);
  const [tkp, setTkp] = useState("");
  const [form, setForm] = useState<Entwurf | null>(null);
  // 77-06c / 78-01: zakup po IGRI (ciljna skupina ukinuta); novi zakup – zadana igra iz zaglavlja
  const { spiel: kopfSpiel } = useAdmin();
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  // 45-01d2b: otvoren izvještaj (pregled na ekranu; ostatak stranice se tada ne ispisuje)
  const [ansicht, setAnsicht] = useState<{ art: BerichtArt; r: Bericht } | { art: "mediadaten" } | null>(null);
  const [holt, setHolt] = useState<string | null>(null); // zakup čiji se izvještaj upravo učitava (bez dvostrukog poziva)

  async function bericht(id: string, art: BerichtArt | "csv") {
    if (holt || !d) return;
    setHolt(id);
    try {
      const r = await berichtLaden(id);
      if (art === "csv") berichtCsv(d, r);
      else {
        setForm(null);
        setAnsicht({ art, r });
        window.scrollTo({ top: 0 });
      }
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setHolt(null);
    }
  }

  const laden = useCallback(async () => {
    try {
      const x = await rpc<PartnerDaten>("admin_partner", { p_von: von, p_wochen: wochen });
      setD(x);
      setTkp(x.konfig?.tkp_standard == null ? "" : String(x.konfig.tkp_standard));
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    }
  }, [von, wochen]);
  useEffect(() => {
    laden();
  }, [laden]);

  async function tkpSpeichern() {
    try {
      await rpc("admin_partner_konfig", { p_tkp: tkp === "" ? null : Number(tkp) });
      setMeldung({ text: t("admin.pa_gespeichert") });
      await laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    }
  }

  // sklopljene igre: ručno otvoreno / zatvoreno ima prednost pred zadanim (zakup u razdoblju ili igra iz zaglavlja)
  const [auf, setAuf] = useState<Record<string, boolean>>({});
  const [sveIgre, setSveIgre] = useState(false); // sklopljene igre bez zakupa – tek na gumb
  useEffect(() => setAuf({}), [kopfSpiel]);
  const novi = (igra: string, fz?: string, mo?: string) => `/igre/zakup/?${new URLSearchParams({ ...(igra ? { igra } : {}), ...(fz ? { vozilo: fz } : {}), ...(mo ? { od: mo } : {}) })}`;
  const bearbeiten = (b: Buchung) => setForm({ ...b, wochen: wochenZahl(b) });

  const aktiv = d?.buchungen.filter((b) => !b.storniert) ?? [];
  const liste = d ? [...d.buchungen].sort((a, b) => (a.von < b.von ? 1 : -1)) : [];

  return (
    <Gruppe bereich="betrieb">
      {ansicht && d && (
        <section className="a-karte a-bericht">
          <div className="a-zeile-rechts a-nicht-drucken">
            <button type="button" className="a-knopf klein haupt" onClick={() => window.print()}>
              {t("admin.drucken")}
            </button>
            <button type="button" className="a-knopf klein" onClick={() => setAnsicht(null)}>
              {t("allgemein.schliessen")}
            </button>
          </div>
          {ansicht.art === "mediadaten" ? <Mediadaten d={d} /> : <BerichtAnsicht d={d} r={ansicht.r} art={ansicht.art} />}
        </section>
      )}

      <div className={ansicht ? "a-nicht-drucken" : undefined}>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_partner")}</h2>
        <Tipp text={t("admin.app_tipp_partner")} label={t("tipp.was_ist", { name: t("admin.app_partner") })} />
      </div>

      <div className="a-karte a-filter">
        <label>
          <span>{t("admin.pa_ab_woche")}</span>
          <input type="date" value={von} onChange={(e) => e.target.value && setVon(montag(e.target.value))} />
        </label>
        <label>
          <span>{t("admin.pa_zeitraum")}</span>
          <select value={wochen} onChange={(e) => setWochen(Number(e.target.value))}>
            {[8, 12, 26, 52].map((n) => (
              <option key={n} value={n}>
                {tn("admin.pa_n_wochen", n)}
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>{t("admin.pa_tkp_standard")}</span>
          <span className="a-zeile">
            <input type="number" min={0} step={0.5} value={tkp} onChange={(e) => setTkp(e.target.value)} className="a-schmal" placeholder="–" />{/* 73-10: prazno = u bazi još nije postavljeno */}
            <button type="button" className="a-knopf klein" onClick={tkpSpeichern}>
              {t("admin.pa_speichern")}
            </button>
          </span>
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf klein" disabled={!d} onClick={() => { setForm(null); setAnsicht({ art: "mediadaten" }); window.scrollTo({ top: 0 }); }}>
            {t("admin.pa_mediadaten")}
          </button>
          <button type="button" className="a-knopf klein" disabled={!d} onClick={() => d && alleCsv(d)}>
            {t("admin.pa_alle_csv")}
          </button>
          <Link className="a-knopf klein haupt" href={novi(kopfSpiel)}>
            {t("admin.pa_neu")}
          </Link>
        </div>
      </div>

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}

      {form && d && (
        <Formular
          key={form.id}
          d={d}
          b={form}
          schliessen={() => setForm(null)}
          fertig={async (text) => {
            setForm(null);
            setMeldung({ text });
            await laden();
          }}
          fehler={(text) => setMeldung({ text, fehler: true })}
        />
      )}

      {!d ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_partner_plan")}</h3>
            {!d.wochen.some((mo) => aktiv.some((x) => x.von <= tagPlus(mo, 6) && x.bis >= mo)) && <p className="a-leise">{t("admin.pa_kein_zakup")}</p>}
            <div className="a-zeile">
              <button type="button" className="a-knopf klein" aria-expanded={sveIgre} onClick={() => setSveIgre(!sveIgre)}>
                {sveIgre ? t("admin.pa_manje_igara") : t("admin.pa_sve_igre", { n: d.spiele.length })}
              </button>
            </div>
            <div className="a-tab-scroll">
              <table className="a-tab a-raster">
                <thead>
                  <tr>
                    <th>{t("admin.pa_platz")}</th>
                    {d.wochen.map((mo) => (
                      <th key={mo} className={mo <= d.heute && d.heute <= tagPlus(mo, 6) ? "jetzt" : undefined}>
                        {t("admin.pa_kw", { n: kw(mo) })}
                        <br />
                        <span className="a-leise">{tagKurz(mo)}</span>
                      </th>
                    ))}
                    <th>{t("admin.pa_prognose")}</th>
                    <th>{t("admin.pa_preis_woche_kurz")}</th>
                  </tr>
                </thead>
                <tbody>
                  {igreRedom(d.spiele, (s) => s.id, (s) => s.name).map((s) => {
                    const zakupi = aktiv.filter((x) => x.spiel === s.id && x.von <= tagPlus(d.wochen[d.wochen.length - 1], 6) && x.bis >= d.wochen[0]);
                    const zadano = zakupi.length > 0 || s.id === kopfSpiel;
                    const an = auf[s.id] ?? zadano;
                    if (!sveIgre && !zadano && !an) return null;
                    return (
                    <Fragment key={s.id}>
                    <tr className="liga">
                      <td colSpan={d.wochen.length + 3}>
                        <button type="button" className="a-link-knopf" aria-expanded={an} onClick={() => setAuf({ ...auf, [s.id]: !an })}>
                          {an ? "▾" : "▸"} {igraNaziv(s.id, s.name)}
                        </button>{" "}
                        <span className="a-leise a-klein">
                          {s.id}
                          {zakupi.length > 0 && ` · ${tn("admin.pa_n_zakupa", zakupi.length)}`}
                        </span>
                      </td>
                    </tr>
                    {an && fahrzeuge(d).map((fz) => {
                      const p = prognose(d, s.id, fz);
                      const preis = d.konfig?.tkp_standard ? (p.gesamt / 1000) * Number(d.konfig.tkp_standard) : null;
                      return (
                        <tr key={`${s.id}|${fz}`}>
                          <td>{fahrzeugName(fz)}</td>
                          {d.wochen.map((mo) => {
                            const so = tagPlus(mo, 6);
                            const b = aktiv.find((x) => x.spiel === s.id && x.fahrzeug === fz && x.von <= so && x.bis >= mo);
                            if (b)
                              return (
                                <td key={mo} className={b.test ? "belegt test" : "belegt"} title={`${b.name} · ${tagText(b.von)} – ${tagText(b.bis)}`}>
                                  <button type="button" className="a-zelle" onClick={() => bearbeiten(b)}>
                                    {b.name}
                                  </button>
                                </td>
                              );
                            if (so < d.heute) return <td key={mo} className="vorbei" />;
                            return (
                              <td key={mo} className="frei">
                                <Link className="a-zelle" title={t("admin.pa_neu")} aria-label={t("admin.pa_neu")} href={novi(s.id, fz, mo)}>
                                  +
                                </Link>
                              </td>
                            );
                          })}
                          <td title={t("admin.pa_prognose_titel", { f: zahl(p.fahrt), s: zahl(p.start) })}>{zahl(p.gesamt)}</td>
                          <td>{preis === null ? "–" : euro(Math.round(preis))}</td>
                        </tr>
                      );
                    })}
                    </Fragment>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_partner_liste")}</h3>
            <div className="a-tab-scroll">
              <table className="a-tab a-links a-umbruch">{/* 73-10: reci se lome – bez vodoravnog klizača na 1280 px */}
                <thead>
                  <tr>
                    <th>{t("admin.pa_partner")}</th>
                    <th>{t("admin.pa_platz")}</th>
                    <th>{t("admin.pa_liga")}</th>
                    <th>{t("admin.pa_zeitraum")}</th>
                    <th>{t("admin.pa_vereinbarung")}</th>
                    <th>{t("admin.pa_status")}</th>
                    <th />
                  </tr>
                </thead>
                <tbody>
                  {liste.length ? (
                    liste.map((b) => (
                      <tr key={b.id} className={b.storniert ? "storniert" : undefined}>
                        <td>
                          {b.name}
                          {b.test ? ` (${t("admin.sp_test")})` : ""}
                        </td>
                        <td>{fahrzeugName(b.fahrzeug)}</td>
                        <td>{ligaName(d, b.spiel)}</td>
                        <td>{`${tagText(b.von)} – ${tagText(b.bis)} (${tn("admin.pa_n_wochen", wochenZahl(b))})`}</td>
                        <td>{vereinbarung(b)}</td>
                        <td>{status(d, b)}</td>
                        <td>
                          <span className="a-zeile">
                            <button type="button" className="a-knopf klein" onClick={() => bearbeiten(b)}>
                              {t("admin.pa_bearbeiten")}
                            </button>
                            <button type="button" className="a-knopf klein" disabled={holt !== null} onClick={() => bericht(b.id, "partner")}>
                              {t("admin.pa_bericht")}
                            </button>
                            <button type="button" className="a-knopf klein" disabled={holt !== null} onClick={() => bericht(b.id, "rechnung")}>
                              {t("admin.pa_rechnung")}
                            </button>
                            <button type="button" className="a-knopf klein" disabled={holt !== null} onClick={() => bericht(b.id, "csv")}>
                              CSV
                            </button>
                          </span>
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td colSpan={7} className="a-leise">
                        {t("admin.sp_keine_buchungen")}
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </section>
        </>
      )}
      </div>
    </Gruppe>
  );
}

// ---------- obrazac zakupa ----------
function Formular({ d, b, schliessen, fertig, fehler }: { d: PartnerDaten; b: Entwurf; schliessen: () => void; fertig: (text: string) => void; fehler: (text: string) => void }) {
  const fest = !!b.begonnen; // započet zakup: liga, vozilo, početak i logo ostaju
  const zu = !!b.abgeschlossen || b.storniert;
  const [x, setX] = useState({
    name: b.name ?? "", url: b.url ?? "", spiel: b.spiel, fahrzeug: b.fahrzeug, von: b.von, wochen: String(b.wochen || 1),
    preis: b.preis_woche == null ? "" : String(b.preis_woche), tkp: b.tkp == null ? "" : String(b.tkp), garantie: b.garantie == null ? "" : String(b.garantie),
    notiz: b.notiz ?? "", archiv: !!b.archiv_ausblenden,
  });
  const [datei, setDatei] = useState<File | null>(null);
  const [vorschau, setVorschau] = useState<string | null>(b.logo_url);
  const [laeuft, setLaeuft] = useState(false);

  const mo = montag(x.von || b.von);
  const so = tagPlus(mo, 7 * Math.max(1, Number(x.wochen) || 1) - 1);

  function dateiWaehlen(f: File | undefined, feld: HTMLInputElement) {
    setDatei(null);
    if (!f) return;
    if (!(f.type in LOGO_TYPEN)) {
      feld.value = "";
      return fehler(t("admin.pa_logo_typ"));
    }
    if (f.size > LOGO_MAX) {
      feld.value = "";
      return fehler(t("admin.pa_logo_gross", { kb: Math.round(f.size / 1024) }));
    }
    setDatei(f);
    setVorschau(URL.createObjectURL(f));
  }

  async function speichern() {
    setLaeuft(true);
    try {
      let logo = b.logo;
      let logoUrl = b.logo_url;
      if (datei) {
        // ime datoteke iz naziva partnera; bez prepisivanja (upsert: false) – stari logo ostaje u arhivu
        const basis = (x.name || "partner").toLowerCase().replace(/ß/g, "ss").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 30) || "partner";
        const pfad = `${basis}-${Date.now()}.${LOGO_TYPEN[datei.type]}`;
        const { error } = await sb().storage.from("partner").upload(pfad, datei, { upsert: false, contentType: datei.type, cacheControl: "31536000" });
        if (error) throw new Error(t("admin.pa_logo_upload", { text: error.message }));
        logo = pfad;
        logoUrl = sb().storage.from("partner").getPublicUrl(pfad).data.publicUrl;
      }
      const id = await rpc<string>("admin_partner_speichern", {
        p: {
          id: b.id, spiel: x.spiel, zielgruppe: null, fahrzeug: x.fahrzeug, name: x.name, url: x.url, von: mo, bis: so, preis_woche: x.preis, tkp: x.tkp, garantie: x.garantie,
          notiz: x.notiz, archiv_ausblenden: x.archiv, ...(fest ? {} : { logo, logo_url: logoUrl }),
        },
      });
      fertig(t("admin.pa_gespeichert_id", { id }));
    } catch (e) {
      fehler(fehlerText(e));
    } finally {
      setLaeuft(false);
    }
  }

  async function storno() {
    if (!b.id || !(await frage(t("admin.pa_storno_frage", { name: b.name })))) return;
    try {
      await rpc("admin_partner_storno", { p_id: b.id });
      fertig(t("admin.pa_storniert"));
    } catch (e) {
      fehler(fehlerText(e));
    }
  }

  return (
    <section className="a-karte a-partner-form" aria-labelledby="a-h-partner-form">
      <h3 id="a-h-partner-form" className="a-zwischentitel">
        {t("admin.pa_form_bearbeiten", { name: b.name })}
      </h3>
      {b.id && <p className="a-leise a-klein">{[b.id, status(d, b as Buchung), fest ? t("admin.pa_fest_hinweis") : ""].filter(Boolean).join(" · ")}</p>}
      <div className="a-erfolg-form">
        <label>
          <span>{t("admin.pa_partner")}</span>
          <input value={x.name} maxLength={60} onChange={(e) => setX({ ...x, name: e.target.value })} />
        </label>
        <label>
          <span>{t("admin.pa_link")}</span>
          <input type="url" value={x.url} placeholder="https://…" onChange={(e) => setX({ ...x, url: e.target.value })} />
        </label>
        <label>
          <span>{t("admin.pa_liga")}</span>
          <select value={x.spiel} disabled={fest} onChange={(e) => setX({ ...x, spiel: e.target.value })}>
            {igreRedom(d.spiele, (s) => s.id, (s) => s.name).map((s) => (
              <option key={s.id} value={s.id}>
                {igraTekst(s.id, s.name)}
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>{t("admin.pa_fahrzeug")}</span>
          <select value={x.fahrzeug} disabled={fest} onChange={(e) => setX({ ...x, fahrzeug: e.target.value })}>
            {fahrzeuge(d).map((z) => (
              <option key={z} value={z}>
                {fahrzeugName(z)}
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>{t("admin.pa_ab_woche")}</span>
          <input type="date" value={x.von} disabled={fest} onChange={(e) => setX({ ...x, von: e.target.value })} />
        </label>
        <label>
          <span>{t("admin.pa_wochen")}</span>
          <input type="number" min={1} max={104} value={x.wochen} onChange={(e) => setX({ ...x, wochen: e.target.value })} />
          <span className="a-klein">{t("admin.pa_zeitraum_text", { von: tagText(mo), bis: tagText(so), kw1: kw(mo), kw2: kw(so) })}</span>
        </label>
        <label>
          <span>{t("admin.pa_preis_woche")}</span>
          <input type="number" min={0} step={0.01} value={x.preis} onChange={(e) => setX({ ...x, preis: e.target.value })} />
        </label>
        <label>
          <span>{t("admin.pa_tkp")}</span>
          <input type="number" min={0} step={0.01} value={x.tkp} onChange={(e) => setX({ ...x, tkp: e.target.value })} />
          <span className="a-klein">{t("admin.pa_tkp_hinweis")}</span>
        </label>
        <label>
          <span>{t("admin.pa_garantie")}</span>
          <input type="number" min={0} step={1} value={x.garantie} onChange={(e) => setX({ ...x, garantie: e.target.value })} />
          <span className="a-klein">{t("admin.pa_garantie_hinweis")}</span>
        </label>
        <label>
          <span>{t("admin.pa_notiz")}</span>
          <input value={x.notiz} maxLength={300} onChange={(e) => setX({ ...x, notiz: e.target.value })} />
        </label>
        <label>
          <span>{t("admin.pa_logo")}</span>
          <input type="file" accept={Object.keys(LOGO_TYPEN).join(",")} disabled={fest} onChange={(e) => dateiWaehlen(e.target.files?.[0], e.target)} />
          <span className="a-klein">{t("admin.pa_logo_hinweis")}</span>
        </label>
        {/* pregled loga: krug kao u igri (44, 40 i 28 px) */}
        <div className="a-logo-vorschau">
          {vorschau ? (
            <>
              {[44, 40, 28].map((n) => (
                // eslint-disable-next-line @next/next/no-img-element
                <img key={n} src={vorschau} alt="" width={n} height={n} />
              ))}
              <span className="a-leise a-klein">{t("admin.pa_logo_vorschau")}</span>
            </>
          ) : (
            <span className="a-leise a-klein">{t("admin.pa_logo_fehlt")}</span>
          )}
        </div>
        <div className="a-erfolg-haken">
          <label>
            <input type="checkbox" checked={x.archiv} onChange={(e) => setX({ ...x, archiv: e.target.checked })} /> {t("admin.pa_archiv")}
          </label>
          <span className="a-luecke" />
          {b.id && !fest && !b.storniert && (
            <button type="button" className="a-link-knopf" onClick={storno} disabled={laeuft}>
              {t("admin.pa_storno")}
            </button>
          )}
          <button type="button" className="a-knopf klein" onClick={schliessen} disabled={laeuft}>
            {t("admin.pa_abbrechen")}
          </button>
          <button type="button" className="a-knopf klein haupt" onClick={speichern} disabled={laeuft || zu}>
            {t("admin.pa_speichern")}
          </button>
        </div>
      </div>
    </section>
  );
}
