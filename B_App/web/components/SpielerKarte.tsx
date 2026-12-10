"use client";
// Sprint 37-03 (odluke Kresimira 25. 11. 2026, A_Doku/AC_Sprint/37-03_Sprint_Kartica_igraca.md):
// kartica igrača – svuda ista, otvara se s bilo kojeg imena (SpielerName). Na mobitelu panel odozdo, na računalu prozor u sredini.
// Što se vidi odlučuje server (spieler_karte): razina onoga tko gleda (gast/konto/abo), zajednička liga/duel, privatnost igrača.
// Izazov na duel svima (odluka 25. 11.); blokada vrijedi. Abo se ne reklamira.
import { useCallback, useEffect, useRef, useState } from "react";
import {
  SPIELER_GEAENDERT,
  duellHerausfordern,
  duellOeffnen,
  spielerBlockieren,
  spielerEntblocken,
  spielerKarte,
  type SpielerKarteDaten,
  gruppenName,
} from "@/lib/server";
import { HAUPT } from "@/lib/liga";
import { StufeMarke } from "./Erfolge";
import { fahrgastOeffnen } from "./Konto";
import { Tipp } from "./Tipp";

import { fmtZahl, t, textDa, tx } from "@/lib/texte";
const SPIELER_EVENT = "wieweit:spieler";
type Ziel = { user: string; name: string };
export const spielerOeffnen = (user: string, name: string) => window.dispatchEvent(new CustomEvent<Ziel>(SPIELER_EVENT, { detail: { user, name } }));

// ime igrača kao gumb – svako izlistano ime otvara karticu
export function SpielerName({ user, name, children }: { user: string; name: string; children?: React.ReactNode }) {
  return (
    <button
      type="button"
      className="spieler-name"
      aria-label={t("spieler.karte_von", { name })}
      onClick={(e) => {
        e.stopPropagation();
        spielerOeffnen(user, name);
      }}
    >
      {children ?? name}
    </button>
  );
}

const station = (id: string | null | undefined) => (id ? (HAUPT.ST[id]?.name ?? id) : "");
function themaName(b: string): string {
  if (/^\d\d$/.test(b) && gruppenName(b)) return gruppenName(b); // 75-06: naziv grupe skupine igrača
  const k1 = `duell.thema_${b}`;
  const k2 = `duell.bereich_${b}`;
  return textDa(k1) ? t(k1) : textDa(k2) ? t(k2) : b;
}
const proz = (p: number | null | undefined) => (p == null ? "–" : t("allgemein.prozent", { n: Math.round(p) }));

// jedna kartica za cijelu igru (Spiel.tsx)
export function SpielerKarteHost() {
  const [ziel, setZiel] = useState<Ziel | null>(null);
  const [k, setK] = useState<SpielerKarteDaten | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [frage, setFrage] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const zuKnopf = useRef<HTMLButtonElement>(null);
  const vorher = useRef<HTMLElement | null>(null);

  const laden = useCallback((user: string) => {
    setFehler(null);
    spielerKarte(user)
      .then(setK)
      .catch((e) => setFehler(e instanceof Error ? e.message : String(e)));
  }, []);
  useEffect(() => {
    const f = (e: Event) => {
      const z = (e as CustomEvent<Ziel>).detail;
      vorher.current = document.activeElement as HTMLElement | null;
      setZiel(z);
      setK(null);
      setFrage(false);
      laden(z.user);
    };
    window.addEventListener(SPIELER_EVENT, f);
    return () => window.removeEventListener(SPIELER_EVENT, f);
  }, [laden]);
  const zu = useCallback(() => {
    setZiel(null);
    vorher.current?.focus?.();
  }, []);
  useEffect(() => {
    if (!ziel) return;
    zuKnopf.current?.focus();
    const taste = (e: KeyboardEvent) => e.key === "Escape" && zu();
    document.addEventListener("keydown", taste);
    return () => document.removeEventListener("keydown", taste);
  }, [ziel, zu]);
  if (!ziel) return null;

  async function aktion(f: () => Promise<unknown>) {
    setLaeuft(true);
    setFehler(null);
    try {
      await f();
    } catch (e) {
      setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }
  const herausfordern = () =>
    aktion(async () => {
      const id = await duellHerausfordern(ziel.user);
      zu();
      duellOeffnen({ id });
    });
  const blockieren = (an: boolean) =>
    aktion(async () => {
      if (an) await spielerBlockieren(ziel.user);
      else await spielerEntblocken(ziel.user);
      setFrage(false);
      window.dispatchEvent(new Event(SPIELER_GEAENDERT));
      laden(ziel.user);
    });

  const name = k?.name ?? ziel.name;
  const w = k?.duell;
  const kacheln: [string, string, React.ReactNode][] = k
    ? [
        [String(w?.rating ?? "–"), t("duell.st_rang"), <Tipp key="r" text={t("tipp.duell_rang")} label={t("tipp.duell_rang_label")} />],
        [w && w.duelle ? `${w.siege} · ${w.remis} · ${w.niederlagen}` : "–", t("spieler.sun"), <Tipp key="s" text={t("tipp.duell_sun")} label={t("tipp.duell_sun_label")} />],
        ...(k.bahnpunkte != null
          ? ([[fmtZahl(k.bahnpunkte), t("bp.bahnpunkte"), <Tipp key="b" text={t("tipp.bahnpunkte")} label={t("tipp.bahnpunkte_label")} />]] as [string, string, React.ReactNode][])
          : []),
      ]
    : [];
  const h2h = k?.h2h && k.h2h.s + k.h2h.r + k.h2h.n > 0 ? k.h2h : null;
  return (
    <div className="sk-hinter" onClick={zu}>
      <div className="sk-karte" role="dialog" aria-modal="true" aria-labelledby="sk-titel" onClick={(e) => e.stopPropagation()}>
        <div className="sk-kopf">
          <h2 id="sk-titel">
            {name} {k && <StufeMarke stufe={k.stufe} abzeichen={k.abzeichen} />}
            {k?.gast && <span className="leise klein">{t("mitspieler.gast_marke")}</span>}
          </h2>
          <button ref={zuKnopf} className="sk-zu" onClick={zu} aria-label={t("allgemein.schliessen")}>
            ✕
          </button>
        </div>
        {!k && !fehler && <p className="leise">{t("allgemein.laedt")}</p>}
        {k && (
          <>
            <ul className="kacheln dp-kacheln">
              {kacheln.map(([wert, label, tipp]) => (
                <li key={label} className="kachel">
                  <b>{wert}</b>
                  <small className="leise">
                    {label}
                    {tipp}
                  </small>
                </li>
              ))}
            </ul>
            <ul className="sk-zeilen">
              {k.heute && (
                <li>
                  {k.heute.radar
                    ? t("spieler.heute_geblitzt", { von: station(k.heute.von), nach: station(k.heute.nach) })
                    : t("spieler.heute", { von: station(k.heute.von), nach: station(k.heute.nach), bis: station(k.heute.station), proz: proz(k.heute.proz) })}
                </li>
              )}
              {h2h && <li>{t("spieler.gegeneinander", { s: h2h.s, r: h2h.r, n: h2h.n })}</li>}
              {k.heimat && <li>{t("mitspieler.heimat", { ort: k.heimat_station ? station(k.heimat_station) : k.heimat })}</li>}
              {k.ligen.length > 0 && (
                <li>
                  {t("mitspieler.gemeinsam_in")} {k.ligen.map((l) => l.name).join(", ")}
                </li>
              )}
            </ul>
            {k.details && (
              <>
                <ul className="kacheln dp-kacheln">
                  <li className="kachel">
                    <b>{fmtZahl(k.details.fahrten)}</b>
                    <small className="leise">{t("spieler.fahrten")}</small>
                  </li>
                  <li className="kachel">
                    <b>{proz(k.details.schnitt)}</b>
                    <small className="leise">{t("ligen.st_schnitt")}</small>
                  </li>
                  <li className="kachel">
                    <b>{proz(k.details.beste)}</b>
                    <small className="leise">{t("ligen.st_beste")}</small>
                  </li>
                </ul>
                {(k.details.treffer != null || k.details.thema) && (
                  <p className="leise klein">
                    {k.details.treffer != null && t("spieler.treffer", { n: Math.round(k.details.treffer * 100) })}
                    {k.details.treffer != null && k.details.thema && " · "}
                    {k.details.thema && t("duell.gg_stark", { thema: themaName(k.details.thema.bereich) })}
                  </p>
                )}
              </>
            )}
            {k.privat && <p className="leise klein">{t("spieler.privat")}</p>}
            {k.sicht === "gast" && !k.ich && (
              <p className="leise klein">
                {t("spieler.mehr_mit_konto")}{" "}
                <button
                  className="link-knopf"
                  onClick={() => {
                    zu();
                    fahrgastOeffnen("konto");
                  }}
                >
                  {t("konto.anmelden")}
                </button>
              </p>
            )}
            {!k.ich && (
              <div className="sk-aktionen">
                {k.duell_offen ? (
                  <button
                    className="knopf haupt"
                    onClick={() => {
                      zu();
                      duellOeffnen({ id: k.duell_offen ?? undefined });
                    }}
                  >
                    {t("spieler.zum_duell")}
                  </button>
                ) : (
                  !k.blockiert && (
                    <button className="knopf haupt" disabled={laeuft} onClick={herausfordern}>
                      {t("mitspieler.herausfordern")}
                    </button>
                  )
                )}
                {k.blockiert ? (
                  <button className="knopf" disabled={laeuft} onClick={() => blockieren(false)}>
                    {t("mitspieler.blockierung_aufheben")}
                  </button>
                ) : frage ? (
                  <div className="mitspieler-frage">
                    <p className="klein">{tx("mitspieler.blockieren_frage", { name: <b key="n">{name}</b>, name2: name })}</p>
                    <div className="zeile">
                      <button className="knopf klein" disabled={laeuft} onClick={() => blockieren(true)}>
                        {t("mitspieler.blockieren")}
                      </button>
                      <button className="knopf klein" onClick={() => setFrage(false)}>
                        {t("allgemein.abbrechen")}
                      </button>
                    </div>
                  </div>
                ) : (
                  <button className="link-knopf klein" onClick={() => setFrage(true)}>
                    {t("mitspieler.blockieren")}
                  </button>
                )}
              </div>
            )}
          </>
        )}
        {fehler && <p className="meldung">{fehler}</p>}
      </div>
    </div>
  );
}
