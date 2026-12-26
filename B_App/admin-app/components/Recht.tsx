"use client";
// Sprint 105-01 (Kresimir 24. 12. 2026): pravne stranice – tekst (Markdown) po verziji i jeziku, pregled, objava s datumom. Sve pravila su u bazi
// (admin_recht_*): objavljena verzija se ne mijenja, samo joj se može dodati jezik koji nedostaje; za izmjenu nastaje nova verzija.
import { useCallback, useEffect, useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { abc } from "@/lib/abc";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { RECHT_SEITEN, rechtHtml, type RechtSeite } from "@web/lib/rechtText";
import { fmtDatum, fmtZahl, intlCode, sprachName, t, type TextKey } from "@web/lib/texte";

type Verzija = { stranica: RechtSeite; verzija: number; vrijedi_od: string | null; objavljeno_am: string | null; jezici: string[]; pristanak: boolean; odziv: { gezeigt: number; zustimmung: number; ablehnung: number } | null };
type Liste = { aktuell: Partial<Record<RechtSeite, { verzija: number; vrijedi_od: string }>>; verzije: Verzija[] };
type Sprache = { code: string; spiel: boolean };

const NAME: Record<RechtSeite, TextKey> = { impressum: "fuss.impressum", terms: "fuss.nutzung", privacy: "fuss.datenschutz", refunds: "fuss.erstattung", pricing: "fuss.preise" };
// dok je INDEXIEREN 0, igra je na test.wieweit.com (kod otvaranja promijeniti u wieweit.com)
const WEB = "https://test.wieweit.com";
const OFFIZIELL = "en-GB";
const heute = (plus = 0) => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date(Date.now() + plus * 86400000));
const tag = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" });

export default function Recht() {
  const [liste, setListe] = useState<Liste | null>(null);
  const [sprachen, setSprachen] = useState<string[]>([]);
  const [seite, setSeite] = useState<RechtSeite>("terms");
  const [nr, setNr] = useState<number | null>(null);
  const [sprache, setSprache] = useState(OFFIZIELL);
  const [alt, setAlt] = useState<string | null>(null); // spremljeni tekst (null = učitava se)
  const [text, setText] = useState("");
  const [datum, setDatum] = useState(() => heute());
  const [pristanak, setPristanak] = useState(false);
  const [vorschau, setVorschau] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const laden = useCallback(async () => setListe(await rpc<Liste>("admin_recht_liste")), []);
  useEffect(() => {
    laden().catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
    rpc<Sprache[]>("admin_ui_stand")
      .then((l) => setSprachen(l.filter((s) => s.spiel).map((s) => s.code)))
      .catch(() => setSprachen([OFFIZIELL, "de-DE", "hr-HR"]));
  }, [laden]);

  const versionen = useMemo(() => liste?.verzije.filter((v) => v.stranica === seite) ?? [], [liste, seite]);
  const v = versionen.find((x) => x.verzija === nr) ?? versionen[0] ?? null;
  const entwurf = !!v && !v.objavljeno_am;
  const gilt = !!v && liste?.aktuell[seite]?.verzija === v.verzija;
  const kuenftig = !!v?.objavljeno_am && !!v.vrijedi_od && v.vrijedi_od > heute();
  const neueSprache = !!v && !v.jezici.includes(sprache);
  const schreibbar = entwurf || neueSprache;
  const geaendert = alt !== null && text !== alt;

  // 105-06: nova verzija uvjeta najmanje 30 dana unaprijed (prva smije odmah); baza provjerava isto
  const najava = seite === "terms" && !!liste?.aktuell.terms;
  const najranije = heute(najava ? 31 : 0);
  const datumOk = datum < najranije ? najranije : datum;

  const vNr = v?.verzija;
  useEffect(() => {
    if (vNr === undefined) return;
    let weg = false;
    setAlt(null);
    rpc<string | null>("admin_recht_text", { p_stranica: seite, p_verzija: vNr, p_jezik: sprache })
      .then((x) => {
        if (weg) return;
        setAlt(x ?? "");
        setText(x ?? "");
      })
      .catch((e) => !weg && setMeldung({ text: aktionFehler(e), fehler: true }));
    return () => {
      weg = true;
    };
  }, [seite, vNr, sprache]);

  // nespremljena izmjena se ne gubi bez pitanja
  const wechseln = async (f: () => void) => {
    if (geaendert && !(await frage(t("admin.re_verwerfen_frage"), t("admin.app_verwerfen")))) return;
    setMeldung(null);
    f();
  };
  async function tun(f: () => Promise<unknown>, ok: string) {
    setLaeuft(true);
    try {
      await f();
      await laden();
      setMeldung({ text: ok });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const speichern = () =>
    tun(async () => {
      await rpc("admin_recht_spremi", { p_stranica: seite, p_verzija: v!.verzija, p_jezik: sprache, p_tekst: text });
      setAlt(text);
    }, t("admin.re_gespeichert"));
  const neu = () => tun(async () => setNr(await rpc<number>("admin_recht_nacrt", { p_stranica: seite })), t("admin.re_neu_ok"));
  async function veroeffentlichen() {
    if (!(await frage(t("admin.re_frage", { seite: t(NAME[seite]), n: v!.verzija, datum: tag(datumOk) }), t("admin.re_veroeffentlichen")))) return;
    await tun(() => rpc("admin_recht_objavi", { p_stranica: seite, p_verzija: v!.verzija, p_vrijedi_od: datumOk, p_pristanak: najava && pristanak }), t("admin.re_ok", { datum: tag(datumOk) }));
  }
  async function zurueck() {
    if (!(await frage(t(entwurf ? "admin.re_loeschen_frage" : "admin.re_zurueck_frage"), t(entwurf ? "admin.re_loeschen" : "admin.re_zurueck")))) return;
    await tun(async () => {
      await rpc("admin_recht_povuci", { p_stranica: seite, p_verzija: v!.verzija });
      if (entwurf) setNr(null);
    }, t("allgemein.ok"));
  }
  const stand = (x: Verzija) =>
    !x.objavljeno_am
      ? t("admin.re_entwurf")
      : liste?.aktuell[seite]?.verzija === x.verzija
        ? t("admin.re_gilt", { datum: tag(x.vrijedi_od!) })
        : x.vrijedi_od! > heute()
          ? t("admin.re_ab", { datum: tag(x.vrijedi_od!) })
          : t("admin.re_frueher", { datum: tag(x.vrijedi_od!) });

  return (
    <Gruppe>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-karte"} role="status">
          {meldung.text}
        </div>
      )}
      <section className="a-karte a-stapel">
        <p className="a-leise a-klein">{t("admin.re_hinweis")}</p>
        <div className="a-filter">
          <label>
            {t("admin.re_seite")}
            <select value={seite} onChange={(e) => { const s = e.target.value as RechtSeite; void wechseln(() => { setSeite(s); setNr(null); }); }}>
              {RECHT_SEITEN.map((s) => (
                <option key={s} value={s}>
                  {t(NAME[s])} - {liste?.aktuell[s] ? t("admin.re_online") : t("admin.re_offline")}
                </option>
              ))}
            </select>
          </label>
          {versionen.length > 0 && (
            <label>
              {t("admin.re_version")}
              <select value={v?.verzija} onChange={(e) => { const n = Number(e.target.value); void wechseln(() => setNr(n)); }}>
                {versionen.map((x) => (
                  <option key={x.verzija} value={x.verzija}>
                    {x.verzija} - {stand(x)}
                  </option>
                ))}
              </select>
            </label>
          )}
          <label>
            {t("admin.nz_text_sprache")}
            <select value={sprache} onChange={(e) => { const s = e.target.value; void wechseln(() => setSprache(s)); }}>
              {abc([...new Set([OFFIZIELL, ...sprachen, ...(v?.jezici ?? [])])], sprachName).map((s) => (
                <option key={s} value={s}>
                  {v?.jezici.includes(s) ? "✓ " : ""}
                  {sprachName(s)}
                </option>
              ))}
            </select>
          </label>
        </div>
        <div className="a-regeln-knoepfe">
          {!versionen.some((x) => !x.objavljeno_am) && liste && (
            <button type="button" className="a-knopf" disabled={laeuft || geaendert} onClick={() => void neu()}>
              {t("admin.re_neu")}
            </button>
          )}
          {gilt && (
            <a className="a-knopf" href={`${WEB}/${seite}/?sprache=${sprache}`} target="_blank" rel="noopener noreferrer">
              {t("admin.re_oeffnen")}
            </a>
          )}
          {(entwurf || kuenftig) && (
            <button type="button" className="a-knopf" disabled={laeuft} onClick={() => void zurueck()}>
              {t(entwurf ? "admin.re_loeschen" : "admin.re_zurueck")}
            </button>
          )}
        </div>
      </section>

      {v && (
        <section className="a-karte a-stapel">
          {v.odziv && (
            <p className="a-leise a-klein">
              {t("admin.re_odziv", { n: fmtZahl(v.odziv.gezeigt) })}
              {v.pristanak && ` · ${t("admin.re_odziv_pristanak", { ja: fmtZahl(v.odziv.zustimmung), nein: fmtZahl(v.odziv.ablehnung) })}`}
            </p>
          )}
          {!schreibbar && <p className="a-leise a-klein">{t("admin.re_fest")}</p>}
          {neueSprache && <p className="a-leise a-klein">{t("admin.re_sprache_fehlt")}</p>}
          <label className="a-zeile">
            <input type="checkbox" checked={vorschau} onChange={(e) => setVorschau(e.target.checked)} />
            {t("admin.re_vorschau")}
          </label>
          {alt === null ? (
            <p className="a-leise">{t("allgemein.laedt")}</p>
          ) : vorschau ? (
            // rechtHtml sam zaštićuje sav tekst (isti prikaz kao stranica)
            <article className="a-recht" lang={intlCode(sprache)} dangerouslySetInnerHTML={{ __html: rechtHtml(text, { datum: v.vrijedi_od ?? datum, sprache: intlCode(sprache), leser: sprache }) }} />
          ) : (
            <textarea className="a-nz-textfeld" rows={26} readOnly={!schreibbar} value={text} onChange={(e) => setText(e.target.value)} aria-label={t(NAME[seite])} />
          )}
          {geaendert && (
            <div className="a-regeln-knoepfe">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setText(alt ?? "")}>
                {t("admin.app_verwerfen")}
              </button>
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void speichern()}>
                {t("admin.es_speichern")}
              </button>
            </div>
          )}
        </section>
      )}

      {entwurf && !geaendert && (
        <section className="a-karte a-stapel">
          {najava && (
            <>
              <p className="a-leise a-klein">{t("admin.re_30")}</p>
              <label className="a-zeile">
                <input type="checkbox" checked={pristanak} onChange={(e) => setPristanak(e.target.checked)} />
                {t("admin.re_pristanak")}
              </label>
            </>
          )}
          <div className="a-filter">
            <label>
              {t("admin.re_gueltig_ab")}
              <input type="date" min={najranije} value={datumOk} onChange={(e) => setDatum(e.target.value)} />
            </label>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf haupt" disabled={laeuft || !datum} onClick={() => void veroeffentlichen()}>
                {t("admin.re_veroeffentlichen")}
              </button>
            </div>
          </div>
        </section>
      )}
    </Gruppe>
  );
}
