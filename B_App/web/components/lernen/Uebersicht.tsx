"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { useState } from "react";
import { Tipp } from "../Tipp";
import { Kachel } from "../ui/Kachel";
import { ZAHLEN_LINIE, ZAHLEN_STATIONEN, ZAHL_FERTIG } from "@/lib/zahlen";
import { prozText } from "@/lib/spieldaten";
import { sprachName, t } from "@/lib/texte";
import { flagge } from "@/lib/liga";
import {
  SAVLADANO,
  aktuelleStation,
  fortschritt,
  prozentAus,
  savladano,
  serie,
  stationFertig,
  zoneFertig,
  zoneKey,
  kontrolleBestanden,
  KONTROLLE,
  type LernDaten,
  type LernStand,
  type LernStation,
  type Sprache,
} from "@/lib/lernen";
import { stanicaIme, ZAHLEN_FARBE, linienFarbe, SPRACH_NAME, LINIE_NAME, zahlFertig } from "./konstanten";
import type { LernKartaIgra } from "./LernKartaFeld";
import { WortListe } from "./WortListe";
import { AboHinweis, Schloss } from "./AboHinweis";
import { ZahlenStrecke } from "./ZahlenStrecke";

// traka napretka s postotkom (linija i stanica); stanica u bojama semafora 96-08, po 20 % za svaku
function Fortschritt({ p, ampel = false }: { p: number; ampel?: boolean }) {
  return (
    <span className={`lernen-fortschritt-zeile${ampel ? ` ampel s${Math.max(1, Math.floor(p / 20))}` : ""}`}>
      <span className="lernen-fortschritt" aria-hidden>
        {p > 0 && <span style={{ width: `${p}%` }} />}
      </span>
      <b className="klein">{prozText(p)}</b>
    </span>
  );
}

export function Uebersicht({
  daten,
  stand,
  karta,
  linie,
  linieSetzen,
  mutter,
  mutterWaehlen,
  uvodNeu,
  uiVon,
  ziel,
  zielSetzen,
  sprachen,
  zahlenOk,
  offen,
  abo,
  starten,
  kontrolleStarten,
  menu = false,
  oeffnen,
  zurueck,
}: {
  daten: LernDaten;
  stand: LernStand;
  karta: LernKartaIgra | null; // 94-07: imena stanica s karte jezika
  linie: string;
  linieSetzen: (l: string) => void;
  mutter: Sprache;
  mutterWaehlen: (m: string) => void; // 90-03
  uvodNeu?: () => void; // uvod u Lernen ponovno (LernenUvod)
  uiVon: Record<string, string>; // 90-17: jezik Lernena → jezik sučelja (zastava)
  ziel: Sprache;
  zielSetzen: (z: Sprache) => void;
  sprachen: Sprache[]; // 79: jezici Lernena iz baze
  zahlenOk: boolean; // 79: linija Brojevi samo za jezike s brojevima riječima
  offen: (linie: string, nr: number) => boolean;
  abo: boolean | null;
  starten: () => void;
  kontrolleStarten: (zone: string) => void;
  // 60-10 (odluka Kresimira 4. 12. 2026): izbornik linija bez karte; otvorena linija = karta (vlak do spremljene točke) + stanice
  menu?: boolean;
  oeffnen?: (l: string) => void;
  zurueck?: () => void;
}) {
  const [offeneStation, setOffeneStation] = useState<string | null>(null);
  // 56-05 (odluka Kresimira 3. 12. 2026): otvorena samo zona u kojoj se uči, ostale jedan redak koji se otvara dodirom
  const [offeneZonen, setOffeneZonen] = useState<Set<string>>(new Set());
  // 90-17: „🇭🇷 Hrvatski“ – zastava samo kad jezik ima jezik sučelja (uiVon)
  const sprachOpt = (s: Sprache) => `${uiVon[s] ? `${flagge(uiVon[s])} ` : ""}${SPRACH_NAME[s] ? t(SPRACH_NAME[s]) : sprachName(s)}`;
  const istZahlen = linie === ZAHLEN_LINIE;
  const stationen = daten.stationen.filter((s) => s.linie === linie);
  const alle = daten.stationen.flatMap((s) => s.kods);
  const fertig = alle.filter((k) => savladano(stand, k)).length;
  const akt = aktuelleStation(daten, stand, linie);
  const zAkt = ZAHLEN_STATIONEN.find((x) => !zahlFertig(stand, x.id)) ?? null;
  const gesperrt = istZahlen ? !!zAkt && !offen(linie, zAkt.nr) : !!akt && !offen(linie, akt.nr);
  const zu = (l: string, nr: number) => abo === false && !offen(l, nr); // lokot tek kad se zna da pretplate nema
  // 94-07: ime s karte jezika – vidljivo za osvojene i stanicu na redu (kao na karti), inače „?“
  const ime = (s: LernStation) => stanicaIme(karta, s, stationFertig(stand, s) || s.id === akt?.id);
  const zonen = [...new Set(stationen.map((s) => s.zone))];
  const aktZone = akt?.zone ?? zonen[0];
  const zoneAuf = (zone: string) => (zone === aktZone) !== offeneZonen.has(zone);
  const zoneUmschalten = (zone: string) =>
    setOffeneZonen((alt) => {
      const neu = new Set(alt);
      if (neu.has(zone)) neu.delete(zone);
      else neu.add(zone);
      return neu;
    });
  // 96-04 (Kresimir 17. 12. 2026): vlak stoji na stanici koja se uči (prva neusvojena) – kao na karti; brojač vožnji samo za statistiku
  const zug = akt;
  const aktName = akt && karta?.stanice[akt.id]?.[2] ? ime(akt) : undefined; // „Vožnja do …“ samo s imenom s karte
  const farbe = istZahlen ? ZAHLEN_FARBE : linienFarbe(linie);
  const lFertig = stationen.filter((s) => stationFertig(stand, s)).length;
  const zFertig = ZAHLEN_STATIONEN.filter((x) => zahlFertig(stand, x.id)).length;
  // 24. 12. 2026 (Kresimir): traka pokazuje svaki osvojeni stupanj, ne samo osvojene stanice
  const zUdio = (id: string) => (zahlFertig(stand, id) ? 1 : Math.min(0.99, (stand.z?.[id]?.r ?? 0) / ZAHL_FERTIG.richtig));
  const lProzent = istZahlen
    ? prozentAus(ZAHLEN_STATIONEN.reduce((z, x) => z + zUdio(x.id), 0) / ZAHLEN_STATIONEN.length)
    : fortschritt(stand, stationen.flatMap((s) => s.kods));
  return (
    <>
      <p className="leise">
        {t("lernen.intro")}{" "}
        {uvodNeu && (
          <button type="button" className="link-knopf klein" onClick={uvodNeu}>
            {t("lernen_uvod.neu")}
          </button>
        )}
      </p>
      {/* 90-17 (Kresimir 12. 12. 2026): par zemlja materinjeg jezika → jezik koji se uči, u jednom retku (zastava iz jezici.ui_sprache; bez nje bez zastave) */}
      <div className="kasten lernen-par">
        <label className="lernen-par-feld">
          <span className="leise klein">
            {t("fahrgast.muttersprache")}
            <Tipp text={t("tipp.muttersprache")} label={t("tipp.was_ist", { name: t("fahrgast.muttersprache") })} />
          </span>
          <select value={mutter} onChange={(e) => mutterWaehlen(e.target.value)}>
            {sprachen.map((s) => (
              <option key={s} value={s}>
                {sprachOpt(s)}
              </option>
            ))}
          </select>
        </label>
        <span className="lernen-par-pfeil" aria-hidden>
          →
        </span>
        <label className="lernen-par-feld">
          <span className="leise klein">{t("lernen.ich_lerne")}</span>
          <select value={ziel} aria-label={t("lernen.ziel_aria")} onChange={(e) => zielSetzen(e.target.value as Sprache)}>
            {sprachen
              .filter((s) => s !== mutter)
              .map((s) => (
                <option key={s} value={s}>
                  {sprachOpt(s)}
                </option>
              ))}
          </select>
        </label>
      </div>
      {menu && abo === false && <AboHinweis />}
      {menu ? (
        <ul className="lernen-linien-menu">
          {zahlenOk && (
          <li>
            <button className="kasten lernen-menu-linie" style={{ ["--lernen-farbe" as string]: ZAHLEN_FARBE }} onClick={() => oeffnen?.(ZAHLEN_LINIE)}>
              <span className="lernen-linie-marke" aria-hidden>
                123
              </span>
              <b>{t("lernen.linie_zahlen")}</b>
              {zu(ZAHLEN_LINIE, 1) && <span aria-hidden>🔒</span>}
              <span className="leise klein">
                {zFertig}/{ZAHLEN_STATIONEN.length}
              </span>
            </button>
          </li>
          )}
          {daten.linien.map((l) => {
            const sl = daten.stationen.filter((x) => x.linie === l.id);
            return (
              <li key={l.id}>
                <button className="kasten lernen-menu-linie" style={{ ["--lernen-farbe" as string]: linienFarbe(l.id) }} onClick={() => oeffnen?.(l.id)}>
                  <span className="lernen-linie-marke" aria-hidden>
                    {Number(l.id)}
                  </span>
                  <b>{LINIE_NAME[l.id] ? t(LINIE_NAME[l.id]) : l.id}</b>
                  {zu(l.id, 1) && <span aria-hidden>🔒</span>}
                  <span className="leise klein">
                    {sl.filter((x) => stationFertig(stand, x)).length}/{sl.length}
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
      ) : (
        <>
          {zurueck && (
            <button type="button" className="link-knopf lernen-zurueck" onClick={zurueck}>
              ← {t("lernen.alle_linien")}
            </button>
          )}
          {/* kartica aktualne linije: izbor (padajući izbornik), zona i napredak, odmah gumb za polazak */}
          <div className="kasten lernen-linie-karte" style={{ ["--lernen-farbe" as string]: farbe }}>
            <label className="lernen-wahl">
              <span className="lernen-linie-marke" aria-hidden>
                {istZahlen ? "123" : Number(linie)}
              </span>
              <select value={linie} onChange={(e) => linieSetzen(e.target.value)} aria-label={t("lernen.linie_aria")}>
                {zahlenOk && (
                <option value={ZAHLEN_LINIE}>
                  {/* 73-08: oznaka linije (123 / broj) je već u znaku lijevo – u izborniku samo naziv */}
                  {t("lernen.linie_zahlen")} ({ZAHLEN_STATIONEN.filter((x) => zahlFertig(stand, x.id)).length}/{ZAHLEN_STATIONEN.length})
                </option>
                )}
                {daten.linien.map((l) => {
                  const sl = daten.stationen.filter((s) => s.linie === l.id);
                  return (
                    <option key={l.id} value={l.id}>
                      {LINIE_NAME[l.id] ? t(LINIE_NAME[l.id]) : l.id} ({sl.filter((s) => stationFertig(stand, s)).length}/{sl.length})
                    </option>
                  );
                })}
              </select>
            </label>
            <div className="lernen-linie-stand">
              <span className="leise klein">
                {istZahlen
                  ? t("lernen.stationen_stand", {
                      n: zFertig,
                      von: ZAHLEN_STATIONEN.length,
                    })
                  : t("lernen.zone_stand", {
                      zone: akt?.zone ?? zonen[zonen.length - 1] ?? "A1",
                      n: lFertig,
                      von: stationen.length,
                    })}
              </span>
              <Fortschritt p={lProzent} />
            </div>
            {gesperrt ? (
              abo === null && <p className="leise">{t("allgemein.laedt")}</p>
            ) : (
              <button className="knopf haupt gross" onClick={starten}>
                {!istZahlen && aktName ? t("lernen.fahrt_nach", { ort: aktName }) : t("lernen.fahrt_starten")}
              </button>
            )}
            {abo === false && <AboHinweis />}
          </div>
          <div className="kacheln lernen-zahlen">
            <Kachel
              wert={`${fertig} / ${alle.length}`}
              text={
                <>
                  {t("lernen.savladano")} <Tipp text={t("lernen.savladano_tipp", { n: SAVLADANO })} label={t("lernen.savladano")} />
                </>
              }
            />
            <Kachel wert={serie(stand)} text={t("lernen.serie")} />
            <Kachel wert={stand.fahrten ?? 0} text={t("lernen.fahrten")} />
          </div>
          {istZahlen && <ZahlenStrecke stand={stand} akt={zAkt} zu={(nr) => zu(ZAHLEN_LINIE, nr)} />}
          {!istZahlen &&
            zonen.map((zone) => {
              const auf = zoneAuf(zone);
              const kods = stationen.filter((s) => s.zone === zone).flatMap((s) => s.kods);
              return (
                <div key={zone}>
                  <h2 className="lernen-zone">
                    <button type="button" className="lernen-zone-knopf" aria-expanded={auf} onClick={() => zoneUmschalten(zone)}>
                      <span className="lernen-zone-pfeil" aria-hidden>
                        ▸
                      </span>
                      {t("lernen.zone", { zone })}
                      <span className="lernen-zone-stand">
                        {t("lernen.station_stand", {
                          n: kods.filter((k) => savladano(stand, k)).length,
                          von: kods.length,
                        })}
                      </span>
                    </button>
                  </h2>
                  {auf && (
                    <ol className="lernen-strecke" style={{ ["--lernen-farbe" as string]: farbe }}>
                      {stationen
                        .filter((s) => s.zone === zone)
                        .map((s) => {
                          const n = s.kods.filter((k) => savladano(stand, k)).length;
                          const gesperrtS = zu(linie, s.nr);
                          const status = stationFertig(stand, s) ? "fertig" : gesperrtS ? "zu" : s.id === zug?.id ? "aktuell" : "";
                          const auf = offeneStation === s.id;
                          return (
                            <li key={s.id} className={status}>
                              {status === "zu" ? (
                                <Schloss />
                              ) : (
                                <span className="lernen-punkt" aria-hidden>
                                  {status === "fertig" ? "✓" : status === "aktuell" ? "🚆" : ""}
                                </span>
                              )}
                              <span className="lernen-halt">
                                {ime(s)}
                                <Fortschritt p={fortschritt(stand, s.kods)} ampel />
                                <button className="lernen-woerter-knopf leise klein" aria-expanded={auf} onClick={() => setOffeneStation(auf ? null : s.id)}>
                                  {t("lernen.station_stand", {
                                    n,
                                    von: s.kods.length,
                                  })}{" "}
                                  {auf ? "▴" : "▾"}
                                </button>
                                {auf && <WortListe daten={daten} stand={stand} kods={s.kods} mutter={mutter} ziel={ziel} />}
                              </span>
                            </li>
                          );
                        })}
                      {/* Kontrolni kolodvor na kraju zone (10.14): otključan kad su sve stanice zone osvojene */}
                      {(() => {
                        const fertigZone = zoneFertig(daten, stand, linie, zone);
                        const best = stand.k?.[zoneKey(linie, zone)];
                        const ok = kontrolleBestanden(stand, linie, zone);
                        return (
                          <li className={ok ? "fertig lernen-kontrolle" : fertigZone ? "aktuell lernen-kontrolle" : "zu lernen-kontrolle"}>
                            <span className="lernen-punkt" aria-hidden>
                              {ok ? "✓" : "🎫"}
                            </span>
                            <span className="lernen-halt">
                              <b>{t("lernen.kontrolle", { zone })}</b>
                              <span className="leise klein">
                                {ok
                                  ? t("lernen.kontrolle_ok", { p: best ?? 0 })
                                  : fertigZone
                                    ? best != null
                                      ? t("lernen.kontrolle_nochmal", {
                                          p: best,
                                          q: KONTROLLE.quote * 100,
                                        })
                                      : t("lernen.kontrolle_bereit", {
                                          n: KONTROLLE.laenge,
                                          q: KONTROLLE.quote * 100,
                                        })
                                    : t("lernen.kontrolle_zu")}
                              </span>
                              {fertigZone && (
                                <button className="knopf klein" onClick={() => kontrolleStarten(zone)}>
                                  {ok ? t("lernen.kontrolle_wiederholen") : t("lernen.kontrolle_starten")}
                                </button>
                              )}
                            </span>
                          </li>
                        );
                      })()}
                    </ol>
                  )}
                </div>
              );
            })}
        </>
      )}
    </>
  );
}
