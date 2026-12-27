"use client";
// Sprint 66-01 (Kresimir 6. 12. 2026): Übersetzung › Jezici u igri – koliko je čega prevedeno po jeziku (sučelje, Katalog, duel, kolodvori,
// Erfolgi) i kvačica na kraju retka: jezik u izborniku sučelja igre i stranica Workera. Kresimir odlučuje sam (bez blokade po postotku).
// 78-00c/d: igra i Worker izbornik jezika čitaju iz baze (/daten/texte/index.json) – promjena vrijedi bez builda.
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { igraNaziv } from "@/lib/igre";
import { fmtZahl, sprachName, t, type TextKey } from "@web/lib/texte";

const SPALTEN = ["ui", "fragen", "antworten", "duell", "netz", "erfolge"] as const;
type Spalte = (typeof SPALTEN)[number];
// 81-11 (Kresimir 11. 12. 2026: „ne uspoređuj s njemačkim – ili ima ili nema“): sadržaj (pitanja, odgovori, duel, kolodvori) = ✓ / –, broj na
// prelazak mišem; brojeno po oznaci sadržaja jezika (inhalt: de-AT → at, de-CH → chd). Sučelje i Erfolgi: postotak (isti popis za sve jezike).
const INHALT = new Set<Spalte>(["fragen", "antworten", "duell", "netz"]);
// 107-02: pri otvaranju se ne broji – sadržaj: 0 = nema, null = ima (broj nije snimljen), broj = iz snimke („Prebroji“ u Sadržaj › Pitanja)
type Zeile = { code: string; basis: string | null; im_menue: boolean; inhalt: string } & Record<Spalte, number | null>;
type Stand = { gesamt: Partial<Record<Spalte, number>>; sprachen: Zeile[] };

function ImaNema(p: { n: number | null; l: string }) {
  return (
    <td data-l={p.l} title={p.n ? fmtZahl(p.n) : undefined} className={p.n !== 0 ? undefined : "a-leise"}>
      {p.n !== 0 ? "✓" : "–"}
    </td>
  );
}

// 73-10: varijanta bez vlastitih redaka nasljeđuje osnovu – „↳ de-DE“ umjesto zbunjujućeg „0 %“; l = naziv stupca (kartica na mobitelu)
function Zelle(p: { n: number; gesamt: number; basis: string | null; l: string }) {
  const pro = p.gesamt ? Math.floor((p.n / p.gesamt) * 100) : 0;
  if (p.basis && p.n === 0 && p.gesamt)
    return (
      <td data-l={p.l} title={t("admin.sp_basis", { basis: p.basis })} className="a-leise">
        ↳ {p.basis}
      </td>
    );
  return (
    <td data-l={p.l} title={`${fmtZahl(p.n)} / ${fmtZahl(p.gesamt)}`} className={pro >= 100 ? undefined : "a-leise"}>
      {p.gesamt ? `${Math.min(pro, 100)} %` : "–"}
    </td>
  );
}

export default function SprachenImSpiel() {
  const [stand, setStand] = useState<Stand | null>(null);
  const [laeuft, setLaeuft] = useState<string | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  // 84-04: jezici sučelja aktivnih igara (igre.json „sprachen“) – sučelje slijedi zemlju, pa nepreveden jezik igrač vidi na njemačkom
  const [igre, setIgre] = useState<{ id: string; name: string; sprachen?: string[] }[]>([]);

  const laden = useCallback(() => {
    rpc<Stand>("admin_sprachen_stand")
      .then(setStand)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
    rpc<{ id: string; name: string; sprachen?: string[] }[]>("igre_liste")
      .then(setIgre)
      .catch(() => setIgre([]));
  }, []);
  useEffect(laden, [laden]);

  async function setzen(z: Zeile, an: boolean) {
    setLaeuft(z.code);
    try {
      await rpc("admin_sprache_menue_setzen", { p_code: z.code, p_an: an });
      setStand((s) => s && { ...s, sprachen: s.sprachen.map((x) => (x.code === z.code ? { ...x, im_menue: an } : x)) });
      setMeldung({ text: t(an ? "admin.sp_an" : "admin.sp_aus", { sprache: `${sprachName(z.code)} (${z.code})` }) });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
    setLaeuft(null);
  }

  // 84-04: igra čiji jezik sučelja nije (dovoljno) preveden – ispod 90 % tekstova igre; jezik s osnovom (fr-CH → fr-FR, bs-BA → hr-HR) vrijedi po osnovi
  const gesamtUi = stand?.gesamt.ui ?? 0;
  const fehlt = stand
    ? igre.flatMap((g) =>
        (g.sprachen ?? []).flatMap((sp) => {
          if (sp === "de-DE") return [];
          const z = stand.sprachen.find((x) => x.code === sp);
          const b = z?.basis ? stand.sprachen.find((x) => x.code === z.basis) : undefined;
          const ui = Math.max(z?.ui ?? 0, b?.ui ?? (z?.basis === "de-DE" ? gesamtUi : 0));
          const p = gesamtUi ? Math.round((100 * ui) / gesamtUi) : 0;
          return p < 90 ? [{ igra: igraNaziv(g.id, g.name), sprache: sprachName(sp), p }] : [];
        })
      )
    : [];

  return (
    <Gruppe bereich="uebersetzung">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.sp_titel")}</h2>
        <Tipp text={t("admin.sp_tipp")} label={t("tipp.was_ist", { name: t("admin.sp_titel") })} />
      </div>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}
      {fehlt.length > 0 && (
        <ul className="a-meldung a-klein">
          {fehlt.map((f) => (
            <li key={`${f.igra}-${f.sprache}`}>⚠️ {t("admin.sp_igra_fehlt", { igra: f.igra, sprache: f.sprache, p: fmtZahl(f.p) })}</li>
          ))}
        </ul>
      )}
      <section className="a-karte a-stapel">
        <p className="a-leise a-klein">{t("admin.sp_hinweis")}</p>
        {!stand && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}
        {stand && (
          <div className="a-tab-scroll">
            <table className="a-tab a-sprachen">
              <thead>
                <tr>
                  <th>{t("admin.sp_sprache")}</th>
                  {SPALTEN.map((s) => (
                    <th key={s} title={INHALT.has(s) ? undefined : `${fmtZahl(stand.gesamt[s] ?? 0)} (de)`}>
                      {t(`admin.sp_${s}` as TextKey)}
                    </th>
                  ))}
                  <th>{t("admin.sp_menue")}</th>
                </tr>
              </thead>
              <tbody>
                {stand.sprachen.map((z) => (
                  <tr key={z.code}>
                    <td>
                      {/* 107-12: jezik uvijek na svom jeziku */}
                      {sprachName(z.code)}
                      <span className="a-sp-zusatz a-leise a-klein">
                        {z.code}
                        {z.basis && ` · ${t("admin.sp_basis", { basis: z.basis })}`}
                        {z.inhalt !== z.code.slice(0, 2) && ` · ${t("admin.sp_inhalt", { kod: z.inhalt })}`}
                      </span>
                    </td>
                    {SPALTEN.map((s) =>
                      INHALT.has(s) ? (
                        <ImaNema key={s} n={z[s]} l={t(`admin.sp_${s}` as TextKey)} />
                      ) : (
                        <Zelle key={s} n={z[s] ?? 0} gesamt={stand.gesamt[s] ?? 0} basis={z.basis} l={t(`admin.sp_${s}` as TextKey)} />
                      )
                    )}
                    <td data-l={t("admin.sp_menue")}>
                      <input
                        type="checkbox"
                        checked={z.im_menue}
                        disabled={laeuft === z.code || z.code === "de-DE"}
                        aria-label={`${t("admin.sp_menue")}: ${z.code}`}
                        onChange={(e) => void setzen(z, e.target.checked)}
                      />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </Gruppe>
  );
}
