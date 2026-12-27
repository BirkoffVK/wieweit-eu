"use client";
// Sprint 78-11 (Č9 Novi zakup partnera): 1 igra · 2 vozilo · 3 tjedni (slobodni označeni, zauzeti po igri + vozilu) · 4 partner (ime, link, logo)
// · 5 cijena / TKP / garancija · 6 pregled → spremi (admin_partner_speichern – pravila u bazi: bez preklapanja, ništa se ne briše).
// Logo u Storage „partner“ (kao Partner.tsx – novo ime datoteke, bez prepisivanja).
import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { FAHRZEUGE, LOGO_MAX, LOGO_TYPEN, fehlerText, kw, ligaName, montag, tagKurz, tagPlus, tagText, type PartnerDaten } from "@/lib/partner";
import { Carobnjak, useKorak } from "./Carobnjak";
import { Gruppe } from "./Gruppe";
import { Tipp } from "./Tipp";
import { fmtZahl, t, type TextKey } from "@web/lib/texte";
import { igraTekst, igreRedom } from "@/lib/igre";

const SCHRITTE: TextKey[] = ["admin.start_s_igra", "admin.pa_fahrzeug", "admin.pa_wochen", "admin.pa_partner", "admin.pa_vereinbarung", "admin.start_s_pregled"];
const WOCHEN = 26;
const heuteIso = () => new Date().toISOString().slice(0, 10);

export default function Zakup() {
  const { spiel: kopf } = useAdmin();
  const [korak, setKorak] = useKorak(SCHRITTE.length);
  const [d, setD] = useState<PartnerDaten | null>(null);
  const [spiel, setSpiel] = useState("");
  const [fahrzeug, setFahrzeug] = useState("");
  const [von, setVon] = useState("");
  const [wochen, setWochen] = useState(1);
  const [x, setX] = useState({ name: "", url: "", preis: "", tkp: "", garantie: "", notiz: "" });
  const [datei, setDatei] = useState<File | null>(null);
  const [vorschau, setVorschau] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [gespeichert, setGespeichert] = useState<string | null>(null);

  useEffect(() => {
    rpc<PartnerDaten>("admin_partner", { p_von: montag(heuteIso()), p_wochen: WOCHEN })
      .then((r) => {
        setD(r);
        // 107-11: igra se ne bira sama – samo iz adrese (Partneri „+“: ?igra=&vozilo=&od=) ili zaglavlja
        const a = new URLSearchParams(window.location.search);
        const ima = (id: string | null) => (id && r.spiele.some((s) => s.id === id) ? id : "");
        const vozila = r.konfig?.fahrzeuge?.length ? r.konfig.fahrzeuge : FAHRZEUGE;
        const igra = ima(a.get("igra"));
        const vozilo = (vozila as readonly string[]).find((f) => f === a.get("vozilo")) ?? "";
        const od = r.wochen.find((mo) => mo === a.get("od")) ?? "";
        setSpiel((v) => v || igra || ima(kopf));
        setFahrzeug((v) => v || vozilo);
        setVon((v) => v || od);
        if (igra && vozilo && !a.get("korak")) setKorak(od ? 4 : 3); // sve do partnera već je izabrano u Partnerima
        setX((v) => ({ ...v, tkp: v.tkp || (r.konfig?.tkp_standard == null ? "" : String(r.konfig.tkp_standard)) }));
      })
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, [kopf, setKorak]);

  const fahrzeuge = d?.konfig?.fahrzeuge?.length ? d.konfig.fahrzeuge : FAHRZEUGE;
  // zauzeti tjedni za igru + vozilo
  const belegt = useMemo(() => {
    const m = new Map<string, string>();
    for (const b of d?.buchungen ?? [])
      if (!b.storniert && b.spiel === spiel && b.fahrzeug === fahrzeug) for (const mo of d!.wochen) if (b.von <= tagPlus(mo, 6) && b.bis >= mo) m.set(mo, b.name);
    return m;
  }, [d, spiel, fahrzeug]);
  const ab = d?.wochen ?? [];
  const izbor = von ? ab.slice(ab.indexOf(von), ab.indexOf(von) + wochen) : [];
  const slobodno = !!von && izbor.length === wochen && izbor.every((mo) => !belegt.has(mo)) && von >= montag(heuteIso());
  const bis = von ? tagPlus(von, 7 * wochen - 1) : "";

  function dateiWaehlen(f: File | undefined, feld: HTMLInputElement) {
    setDatei(null);
    setVorschau(null);
    if (!f) return;
    if (!(f.type in LOGO_TYPEN)) {
      feld.value = "";
      return setMeldung({ text: t("admin.pa_logo_typ"), fehler: true });
    }
    if (f.size > LOGO_MAX) {
      feld.value = "";
      return setMeldung({ text: t("admin.pa_logo_gross", { kb: Math.round(f.size / 1024) }), fehler: true });
    }
    setDatei(f);
    setVorschau(URL.createObjectURL(f));
  }

  async function speichern() {
    setLaeuft(true);
    setMeldung(null);
    try {
      let logo: string | null = null;
      let logoUrl: string | null = null;
      if (datei) {
        const basis = (x.name || "partner").toLowerCase().replace(/ß/g, "ss").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 30) || "partner";
        const pfad = `${basis}-${Date.now()}.${LOGO_TYPEN[datei.type]}`;
        const { error } = await sb().storage.from("partner").upload(pfad, datei, { upsert: false, contentType: datei.type, cacheControl: "31536000" });
        if (error) throw new Error(t("admin.pa_logo_upload", { text: error.message }));
        logo = pfad;
        logoUrl = sb().storage.from("partner").getPublicUrl(pfad).data.publicUrl;
      }
      const id = await rpc<string>("admin_partner_speichern", {
        p: { id: null, spiel, zielgruppe: null, fahrzeug, name: x.name, url: x.url, von, bis, preis_woche: x.preis, tkp: x.tkp, garantie: x.garantie, notiz: x.notiz, archiv_ausblenden: false, logo, logo_url: logoUrl },
      });
      setGespeichert(id);
      setMeldung({ text: t("admin.pa_gespeichert_id", { id }) });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const ok = [!!spiel, !!fahrzeug, slobodno, !!x.name.trim(), true, true];
  // 107-11: ✅ tek kad je nešto uneseno (dogovor smije ostati prazan – tada bez kvačice)
  const uneseno = [ok[0], ok[1], ok[2], ok[3], !!(x.preis || x.garantie || x.notiz.trim())];
  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.zk_titel")}</h2>
        <Tipp text={t("admin.zk_tipp")} label={t("tipp.was_ist", { name: t("admin.zk_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!d && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {d && (
        <Carobnjak
          koraci={SCHRITTE.map((k, i) => ({ naslov: t(k), stanje: uneseno[i] ? "gotovo" : null }))}
          korak={korak}
          setKorak={setKorak}
          laeuft={laeuft}
          izbor={
            korak > 1 ? (
              <span>
                <b>{t("admin.td_izabrano")}:</b> {ligaName(d, spiel)}
                {fahrzeug ? ` · ${t(`fahrzeug.${fahrzeug}` as TextKey)}` : ""}
                {von ? ` · ${t("admin.pa_zeitraum_text", { von: tagText(von), bis: tagText(bis), kw1: kw(von), kw2: kw(tagPlus(bis, -6)) })}` : ""}
              </span>
            ) : undefined
          }
          dalje={korak < 6 ? { ok: ok[korak - 1] } : null}
        >
          {korak === 1 && (
            // 79 (Kresimir 11. 12.): padajući izbornik umjesto kartica
            <div className="a-filter">
              <label>
                <span>{t("admin.start_s_igra")}</span>
                <select value={spiel} onChange={(e) => (setSpiel(e.target.value), setVon(""))}>
                  <option value="">–</option>
                  {igreRedom(d.spiele, (s) => s.id, (s) => s.name).map((s) => (
                    <option key={s.id} value={s.id}>
                      {igraTekst(s.id, s.name)}
                    </option>
                  ))}
                </select>
              </label>
            </div>
          )}
          {korak === 2 && (
            <div className="a-filter">
              <label>
                <span>{t("admin.zk_s_fahrzeug")}</span>
                <select value={fahrzeug} onChange={(e) => (setFahrzeug(e.target.value as typeof fahrzeug), setVon(""))}>
                  <option value="">–</option>
                  {fahrzeuge.map((f) => (
                    <option key={f} value={f}>
                      {t(`fahrzeug.${f}` as TextKey)}
                    </option>
                  ))}
                </select>
              </label>
            </div>
          )}
          {korak === 3 && (
            <>
              <p className="a-leise a-klein">{t("admin.zk_wochen_h")}</p>
              <div className="a-zeile">
                {ab.map((mo) => {
                  const b = belegt.get(mo);
                  const an = izbor.includes(mo);
                  return (
                    <button
                      key={mo}
                      type="button"
                      className={an ? "a-knopf klein haupt" : "a-knopf klein"}
                      disabled={!!b || mo < montag(heuteIso())}
                      title={b ? t("admin.zk_belegt", { name: b }) : undefined}
                      onClick={() => setVon(mo)}
                    >
                      {t("admin.pa_kw", { n: kw(mo) })} · {tagKurz(mo)}
                      {b ? " ✕" : ""}
                    </button>
                  );
                })}
              </div>
              <div className="a-filter">
                <label>
                  <span>{t("admin.pa_wochen")}</span>
                  <input className="a-schmal" type="number" min={1} max={WOCHEN} value={wochen} onChange={(e) => setWochen(Math.max(1, Math.min(WOCHEN, Number(e.target.value) || 1)))} />
                </label>
              </div>
              {von && !slobodno && <p className="a-meldung">{t("admin.zk_nicht_frei")}</p>}
            </>
          )}
          {korak === 4 && (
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
                <span>{t("admin.pa_logo")}</span>
                <input type="file" accept={Object.keys(LOGO_TYPEN).join(",")} onChange={(e) => dateiWaehlen(e.target.files?.[0], e.target)} />
                <span className="a-leise a-klein">{t("admin.pa_logo_hinweis")}</span>
              </label>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              {vorschau && <img src={vorschau} alt="" width={64} height={64} style={{ objectFit: "contain" }} />}
            </div>
          )}
          {korak === 5 && (
            <div className="a-erfolg-form">
              {(
                [
                  ["preis", "admin.pa_preis_woche", null],
                  ["tkp", "admin.pa_tkp", "admin.pa_tkp_hinweis"],
                  ["garantie", "admin.pa_garantie", "admin.pa_garantie_hinweis"],
                ] as const
              ).map(([k, label, hinweis]) => (
                <label key={k}>
                  <span>{t(label)}</span>
                  <input inputMode="decimal" value={x[k]} onChange={(e) => setX({ ...x, [k]: e.target.value })} />
                  {hinweis && <span className="a-leise a-klein">{t(hinweis)}</span>}
                </label>
              ))}
              <label>
                <span>{t("admin.pa_notiz")}</span>
                <textarea rows={2} value={x.notiz} onChange={(e) => setX({ ...x, notiz: e.target.value })} />
              </label>
            </div>
          )}
          {korak === 6 && (
            <>
              <ul className="a-klein">
                <li>
                  {t("admin.pa_partner")}: <b>{x.name || "–"}</b> {x.url && `· ${x.url}`}
                </li>
                <li>
                  {ligaName(d, spiel)} · {fahrzeug ? t(`fahrzeug.${fahrzeug}` as TextKey) : "–"}
                </li>
                <li>{von ? t("admin.pa_zeitraum_text", { von: tagText(von), bis: tagText(bis), kw1: kw(von), kw2: kw(tagPlus(bis, -6)) }) : "–"}</li>
                <li>
                  {[x.preis && t("admin.pa_v_fest", { preis: `${x.preis} €` }), x.tkp && t("admin.pa_v_tkp", { tkp: `${x.tkp} €` }), x.garantie && t("admin.pa_v_garantie", { n: fmtZahl(Number(x.garantie) || 0) })]
                    .filter(Boolean)
                    .join(" · ") || "–"}
                </li>
                <li>{datei ? datei.name : t("admin.pa_logo_fehlt")}</li>
              </ul>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKorak(5)}>
                  {t("admin.td_zurueck")}
                </button>
                {!gespeichert ? (
                  <button type="button" className="a-knopf haupt" disabled={laeuft || !ok.slice(0, 4).every(Boolean)} onClick={speichern}>
                    {t("admin.pa_speichern")}
                  </button>
                ) : (
                  <Link className="a-knopf haupt" href="/betrieb/partner/">
                    {t("admin.app_partner")}
                  </Link>
                )}
              </div>
            </>
          )}
        </Carobnjak>
      )}
    </Gruppe>
  );
}
