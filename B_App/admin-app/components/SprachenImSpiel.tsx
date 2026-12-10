"use client";
// Sprint 66-01 (Kresimir 6. 12. 2026): Übersetzung › Jezici u igri – koliko je čega prevedeno po jeziku (sučelje, Katalog, duel, kolodvori,
// Erfolgi) i kvačica na kraju retka: jezik u izborniku sučelja igre i stranica Workera. Kresimir odlučuje sam (bez blokade po postotku).
// Igrač promjenu vidi nakon sljedećeg builda igre i deploya Workera (build piše web/data/ui-sprachen-menue.json – scripts/texte-sync.mjs).
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import ZielgruppenBereit from "./ZielgruppenBereit";
import { fmtZahl, sprachNameIn, t, type TextKey } from "@web/lib/texte";

const SPALTEN = ["ui", "fragen", "antworten", "duell", "netz", "erfolge"] as const;
type Spalte = (typeof SPALTEN)[number];
type Zeile = { code: string; basis: string | null; im_menue: boolean } & Record<Spalte, number>;
type Stand = { gesamt: Record<Spalte, number>; sprachen: Zeile[] };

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

  const laden = useCallback(() => {
    rpc<Stand>("admin_sprachen_stand")
      .then(setStand)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, []);
  useEffect(laden, [laden]);

  async function setzen(z: Zeile, an: boolean) {
    setLaeuft(z.code);
    try {
      await rpc("admin_sprache_menue_setzen", { p_code: z.code, p_an: an });
      setStand((s) => s && { ...s, sprachen: s.sprachen.map((x) => (x.code === z.code ? { ...x, im_menue: an } : x)) });
      setMeldung({ text: t(an ? "admin.sp_an" : "admin.sp_aus", { sprache: `${sprachNameIn(z.code)} (${z.code})` }) });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
    setLaeuft(null);
  }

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
      {/* 75-05: spremnost po ciljnoj skupini (iznad postojeće tablice po kodu sučelja) */}
      <ZielgruppenBereit />
      <section className="a-karte a-stapel">
        <p className="a-leise a-klein">{t("admin.sp_hinweis")}</p>
        {stand && (
          <div className="a-tab-scroll">
            <table className="a-tab a-sprachen">
              <thead>
                <tr>
                  <th>{t("admin.sp_sprache")}</th>
                  {SPALTEN.map((s) => (
                    <th key={s} title={`${fmtZahl(stand.gesamt[s])} (de)`}>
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
                      {/* 72-11: naziv na jeziku sučelja admina */}
                      {sprachNameIn(z.code)}
                      <span className="a-sp-zusatz a-leise a-klein">
                        {z.code}
                        {z.basis && ` · ${t("admin.sp_basis", { basis: z.basis })}`}
                      </span>
                    </td>
                    {SPALTEN.map((s) => (
                      <Zelle key={s} n={z[s]} gesamt={stand.gesamt[s]} basis={z.basis} l={t(`admin.sp_${s}` as TextKey)} />
                    ))}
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
