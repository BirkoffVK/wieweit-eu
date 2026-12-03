"use client";
// Sprint 52 (razrada 1. 12. 2026, odjeljak 10): mod učenja jezika – prototip (lokalno, de ↔ hr ↔ en, linija 06 A1).
// „Lernstrecke“: linija = područje, stanica = 20 riječi; vožnja = ~10 ABCD pitanja (prepoznavanje, obrnuto, pravopis, cloze).
// Napredak u pregledniku (lib/lernen.ts); prve PROBE_STATIONEN stanice bez Aboa, ostale uz Abo / probu.
// U navigaciji glavne igre (odluka Kresimira 1. 12. 2026; NEXT_PUBLIC_WIEWEIT_LERNEN=0 skriva); izravno: ?ansicht=lernen.
import { useEffect, useMemo, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { PfadZeile } from "./Pfad";
import { Tipp } from "./Tipp";
import Karte from "./Karte";
import { BahnhofLink } from "./BahnhofLink";
import { HAUPT } from "@/lib/liga";
import { pfadAusIds } from "@/lib/netz";
import { ZAHLEN_LINIE, ZAHLEN_STATIONEN, ZAHL_FERTIG, zahlenFahrt, type ZahlStation } from "@/lib/zahlen";
import { klang } from "@/lib/klang";
import { meinStatus, SERVER_AKTIV } from "@/lib/server";
import { aktuelleSprache, t, tn, type TextKey } from "@/lib/texte";
import {
  LERN_SPRACHEN,
  PROBE_STATIONEN,
  SAVLADANO,
  aktuelleStation,
  antworten,
  fahrtBauen,
  heute,
  mutterAus,
  savladano,
  serie,
  standLaden,
  standSpeichern,
  stationFertig,
  type LernDaten,
  type LernFrage,
  type LernStand,
  type LernStation,
  type Sprache,
} from "@/lib/lernen";

const ZIEL_KLJUC = "wieweit:lernen:ziel";
const LINIE_KLJUC = "wieweit:lernen:linie";
const ORT_NAME: Record<string, string> = Object.fromEntries(HAUPT.D.netz.orte.map((o) => [o.id, o.name]));
// boje linija kao na planu S-Bahna (linija = tema)
const FARBEN = ["#e2001a", "#0072bc", "#00a651", "#f39200", "#7b2c83", "#c8102e", "#00968f", "#8a6d3b", "#e5007d", "#4d5d6b"];
const ZAHLEN_FARBE = "#1d1d1b";
const zahlAntwort = (st: LernStand, id: string, richtig: boolean): LernStand => {
  const alt = st.z?.[id] ?? { r: 0, x: 0 };
  const tag = heute();
  return {
    ...st,
    z: { ...st.z, [id]: { r: alt.r + (richtig ? 1 : 0), x: alt.x + (richtig ? 0 : 1) } },
    tage: { ...st.tage, [tag]: (st.tage[tag] ?? 0) + 1 },
  };
};
const linienFarbe = (id: string) => FARBEN[(Number(id) - 1 + FARBEN.length) % FARBEN.length];
const SPRACH_NAME: Record<Sprache, TextKey> = { de: "lernen.sprache_de", hr: "lernen.sprache_hr", en: "lernen.sprache_en" };
// ime linije (područja); nova linija = novi ključ ovdje i u de-DE.json
const LINIE_NAME: Record<string, TextKey> = {
  "01": "lernen.linie_01",
  "02": "lernen.linie_02",
  "03": "lernen.linie_03",
  "04": "lernen.linie_04",
  "05": "lernen.linie_05",
  "06": "lernen.linie_06",
  "07": "lernen.linie_07",
  "08": "lernen.linie_08",
  "09": "lernen.linie_09",
  "10": "lernen.linie_10",
};
const TYP_TEXT: Record<LernFrage["typ"], TextKey> = {
  erkennen: "lernen.typ_erkennen",
  umgekehrt: "lernen.typ_umgekehrt",
  schreibweise: "lernen.typ_schreibweise",
  luecke: "lernen.typ_luecke",
  zahlwort: "lernen.typ_zahlwort",
  wortzahl: "lernen.typ_wortzahl",
  rechnen: "lernen.typ_rechnen",
  zahlschreib: "lernen.typ_schreibweise",
  ordinal: "lernen.typ_ordinal",
  uhr: "lernen.typ_uhr",
  preis: "lernen.typ_preis",
};
// linija „Brojevi“ (generator, lib/zahlen.ts): naziv stanice po rasponu
const ZAHL_NAME: Record<string, TextKey> = {
  "Z-1": "lernen.z_1",
  "Z-2": "lernen.z_2",
  "Z-3": "lernen.z_3",
  "Z-4": "lernen.z_4",
  "Z-5": "lernen.z_5",
  "Z-6": "lernen.z_6",
  "Z-7": "lernen.z_7",
  "Z-8": "lernen.z_8",
  "Z-9": "lernen.z_9",
  "Z-10": "lernen.z_10",
  "Z-11": "lernen.z_11",
  "Z-12": "lernen.z_12",
  "Z-13": "lernen.z_13",
  "Z-14": "lernen.z_14",
};
const zahlFertig = (st: LernStand, id: string) => {
  const z = st.z?.[id];
  return !!z && z.r >= ZAHL_FERTIG.richtig && z.r / Math.max(1, z.r + z.x) >= ZAHL_FERTIG.quote;
};

let datenPromise: Promise<LernDaten> | null = null;
const datenLaden = () =>
  (datenPromise ??= fetch("/daten/lernen.json").then((r) => {
    if (!r.ok) throw new Error(String(r.status));
    return r.json() as Promise<LernDaten>;
  }));

function useAbo(): boolean | null {
  const [abo, setAbo] = useState<boolean | null>(SERVER_AKTIV ? null : true); // lokalni prototip: sve otvoreno
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    meinStatus()
      .then((st) => setAbo(!!st && (st.premium || !!st.abo?.aktiv || !!st.probe?.aktiv)))
      .catch(() => setAbo(false));
  }, []);
  return abo;
}

export function LernenAnsicht({ nav }: { nav: React.ReactNode }) {
  const mutter = mutterAus(aktuelleSprache());
  const [daten, setDaten] = useState<LernDaten | null>(null);
  const [fehler, setFehler] = useState(false);
  const [ziel, setZiel] = useState<Sprache>(() => {
    try {
      const z = localStorage.getItem(ZIEL_KLJUC) as Sprache | null;
      if (z && LERN_SPRACHEN.includes(z) && z !== mutter) return z;
    } catch {}
    return mutter === "de" ? "en" : "de";
  });
  const [stand, setStand] = useState<LernStand>(() => standLaden(ziel));
  const [fahrt, setFahrt] = useState<LernFrage[] | null>(null);
  const [vorFahrt, setVorFahrt] = useState<VorFahrt | null>(null); // stanje prije vožnje (za dolazak: što je novo osvojeno)
  const [ankunft, setAnkunft] = useState<{ richtig: number; von: number } | null>(null);
  const abo = useAbo();

  useEffect(() => {
    datenLaden().then(setDaten, () => setFehler(true));
  }, []);
  const zielSetzen = (z: Sprache) => {
    setZiel(z);
    setStand(standLaden(z));
    try {
      localStorage.setItem(ZIEL_KLJUC, z);
    } catch {}
  };
  const offen = (s: LernStation) => s.nr <= PROBE_STATIONEN || !!abo;
  const [linieWahl, setLinieWahl] = useState<string | null>(() => {
    try {
      return localStorage.getItem(LINIE_KLJUC);
    } catch {
      return null;
    }
  });
  const linie = linieWahl === ZAHLEN_LINIE || daten?.linien.some((l) => l.id === linieWahl) ? linieWahl! : (daten?.linien[0]?.id ?? "06");
  const linieSetzen = (l: string) => {
    setLinieWahl(l);
    try {
      localStorage.setItem(LINIE_KLJUC, l);
    } catch {}
  };

  let inhalt: React.ReactNode;
  if (fehler) inhalt = <p className="meldung">{t("lernen.laden_fehler")}</p>;
  else if (!daten) inhalt = <p className="leise">{t("allgemein.laedt")}</p>;
  else if (fahrt)
    inhalt = (
      <LernFahrt
        fragen={fahrt}
        stand={stand}
        onAntwort={(kod, richtig) =>
          setStand((st) => {
            const neu = kod.startsWith(`${ZAHLEN_LINIE}:`) ? zahlAntwort(st, kod.slice(ZAHLEN_LINIE.length + 1), richtig) : antworten(st, kod, richtig);
            standSpeichern(ziel, neu);
            return neu;
          })
        }
        onEnde={(richtig) => {
          setAnkunft({ richtig, von: fahrt.length });
          setFahrt(null);
        }}
      />
    );
  else if (ankunft && vorFahrt)
    inhalt = <LernAnkunft daten={daten} stand={stand} ziel={ziel} vor={vorFahrt} ergebnis={ankunft} weiter={() => setAnkunft(null)} />;
  else
    inhalt = (
      <Uebersicht
        daten={daten}
        stand={stand}
        linie={linie}
        linieSetzen={linieSetzen}
        mutter={mutter}
        ziel={ziel}
        zielSetzen={zielSetzen}
        offen={offen}
        abo={abo}
        starten={() => {
          klang("signal"); // polazak
          setVorFahrt(vorFahrtAus(daten, stand, linie));
          if (linie !== ZAHLEN_LINIE) return setFahrt(fahrtBauen(daten, stand, linie, mutter, ziel, offen));
          const s = ZAHLEN_STATIONEN.find((x) => !zahlFertig(stand, x.id)) ?? ZAHLEN_STATIONEN[ZAHLEN_STATIONEN.length - 1];
          setFahrt(zahlenFahrt(s, ziel));
        }}
      />
    );
  // raspored kao vožnja u glavnoj igri (1. 12. 2026, Kresimir): karta lijevo / sadržaj desno, na mobitelu mala karta gore;
  // karta zemlje ciljnog jezika – danas samo Njemačka, zato samo kad učiš njemački i linija ima gradove
  const kartenStationen = daten && ziel === "de" && linie !== ZAHLEN_LINIE ? daten.stationen.filter((s) => s.linie === linie) : [];
  const mitKarte = kartenStationen.length > 0 && kartenStationen.every((s) => s.ort.de && ORT_NAME[s.ort.de]);
  return (
    <main className={mitKarte ? "seite lernen-seite" : "seite ohne-karte lernen-seite"}>
      <Kopf nav={nav} />
      {mitKarte && daten && (
        <div className="karte-rahmen mini-karte lernen-karte">
          <LinienKarte stationen={kartenStationen} stand={stand} akt={aktuelleStation(daten, stand, linie)} farbe={linienFarbe(linie)} />
        </div>
      )}
      <section className="karte-text lernen">
        <PfadZeile titel={t("lernen.titel")} />
        {inhalt}
      </section>
      <Fuss />
    </main>
  );
}

function Uebersicht({
  daten,
  stand,
  linie,
  linieSetzen,
  mutter,
  ziel,
  zielSetzen,
  offen,
  abo,
  starten,
}: {
  daten: LernDaten;
  stand: LernStand;
  linie: string;
  linieSetzen: (l: string) => void;
  mutter: Sprache;
  ziel: Sprache;
  zielSetzen: (z: Sprache) => void;
  offen: (s: LernStation) => boolean;
  abo: boolean | null;
  starten: () => void;
}) {
  const istZahlen = linie === ZAHLEN_LINIE;
  const stationen = daten.stationen.filter((s) => s.linie === linie);
  const alle = daten.stationen.flatMap((s) => s.kods);
  const fertig = alle.filter((k) => savladano(stand, k)).length;
  const akt = aktuelleStation(daten, stand, linie);
  const zAkt = ZAHLEN_STATIONEN.find((x) => !zahlFertig(stand, x.id)) ?? null;
  const gesperrt = istZahlen ? !!zAkt && zAkt.nr > PROBE_STATIONEN && !abo : !!akt && !offen(akt);
  // karta zemlje ciljnog jezika – danas samo Njemačka (glavna igra); ostali jezici: shematski plan (popis ispod)
  const ortName = (s: LernStation) => (ziel === "de" && s.ort.de ? ORT_NAME[s.ort.de] : undefined);
  const mitKarte = stationen.length > 0 && stationen.every((s) => ortName(s));
  const zonen = [...new Set(stationen.map((s) => s.zone))];
  const aktName = akt ? ortName(akt) : undefined;
  return (
    <>
      <p className="leise">{t("lernen.intro")}</p>
      <div className="lernen-sprachen" role="group" aria-label={t("lernen.ziel_aria")}>
        <span className="leise klein">{t("lernen.ich_lerne")}</span>
        {LERN_SPRACHEN.filter((s) => s !== mutter).map((s) => (
          <button key={s} className={s === ziel ? "an" : ""} aria-pressed={s === ziel} onClick={() => zielSetzen(s)}>
            {t(SPRACH_NAME[s])}
          </button>
        ))}
      </div>
      <div className="lernen-zahlen">
        <div>
          <b>
            {fertig} / {alle.length}
          </b>
          <span className="leise klein">
            {t("lernen.savladano")} <Tipp text={t("lernen.savladano_tipp", { n: SAVLADANO })} label={t("lernen.savladano")} />
          </span>
        </div>
        <div>
          <b>{serie(stand)}</b>
          <span className="leise klein">{t("lernen.serie")}</span>
        </div>
        <div>
          <b>{stand.tage[heute()] ?? 0}</b>
          <span className="leise klein">{t("lernen.heute")}</span>
        </div>
      </div>
      <div className="lernen-linien" role="group" aria-label={t("lernen.linie_aria")}>
        <button className={istZahlen ? "an" : ""} aria-pressed={istZahlen} onClick={() => linieSetzen(ZAHLEN_LINIE)}>
          <span className="lernen-linie-marke" style={{ background: ZAHLEN_FARBE }}>
            123
          </span>
          <span>{t("lernen.linie_zahlen")}</span>
          <span className="leise klein">
            {ZAHLEN_STATIONEN.filter((x) => zahlFertig(stand, x.id)).length}/{ZAHLEN_STATIONEN.length}
          </span>
        </button>
        {daten.linien.map((l) => {
          const sl = daten.stationen.filter((s) => s.linie === l.id);
          const n = sl.filter((s) => stationFertig(stand, s)).length;
          return (
            <button key={l.id} className={l.id === linie ? "an" : ""} aria-pressed={l.id === linie} onClick={() => linieSetzen(l.id)}>
              <span className="lernen-linie-marke" style={{ background: linienFarbe(l.id) }}>
                {Number(l.id)}
              </span>
              <span>{LINIE_NAME[l.id] ? t(LINIE_NAME[l.id]) : l.id}</span>
              <span className="leise klein">
                {n}/{sl.length}
              </span>
            </button>
          );
        })}
      </div>
      {istZahlen && <ZahlenStrecke stand={stand} akt={zAkt} abo={abo} />}
      {!istZahlen && mitKarte && <LinienKarte stationen={stationen} stand={stand} akt={akt} />}
      {!istZahlen && zonen.map((zone) => (
        <div key={zone}>
          <h2 className="lernen-zone">{t("lernen.zone", { zone })}</h2>
          <ol className="lernen-strecke" style={{ ["--lernen-farbe" as string]: linienFarbe(linie) }}>
            {stationen
              .filter((s) => s.zone === zone)
              .map((s) => {
                const n = s.kods.filter((k) => savladano(stand, k)).length;
                const zu = !offen(s);
                const status = stationFertig(stand, s) ? "fertig" : s.id === akt?.id ? "aktuell" : zu ? "zu" : "";
                const name = ortName(s);
                return (
                  <li key={s.id} className={status}>
                    <span className="lernen-punkt" aria-hidden>
                      {status === "fertig" ? "✓" : status === "aktuell" ? "🚆" : zu ? "🔒" : ""}
                    </span>
                    <span>
                      {name && s.ort.de ? <BahnhofLink id={s.ort.de} name={name} /> : t("lernen.station", { n: s.nr })}{" "}
                      <span className="leise klein">{t("lernen.station_stand", { n, von: s.kods.length })}</span>
                    </span>
                  </li>
                );
              })}
          </ol>
        </div>
      ))}
      {gesperrt ? (
        <p className="meldung">{abo === null ? t("allgemein.laedt") : t("lernen.abo_noetig", { n: PROBE_STATIONEN })}</p>
      ) : (
        <button className="knopf haupt gross" onClick={starten}>
          {!istZahlen && aktName ? t("lernen.fahrt_nach", { ort: aktName }) : t("lernen.fahrt_starten")}
        </button>
      )}
    </>
  );
}

type VorFahrt = { linie: string; fertig: string[]; akt: string | null };
const stationenDer = (d: LernDaten, linie: string): { id: string; ort?: string; nr: number }[] =>
  linie === ZAHLEN_LINIE ? ZAHLEN_STATIONEN.map((s) => ({ id: s.id, nr: s.nr })) : d.stationen.filter((s) => s.linie === linie).map((s) => ({ id: s.id, ort: s.ort.de, nr: s.nr }));
const istFertig = (d: LernDaten, st: LernStand, id: string) => {
  if (id.startsWith(`${ZAHLEN_LINIE}-`)) return zahlFertig(st, id);
  const s = d.stationen.find((x) => x.id === id);
  return !!s && stationFertig(st, s);
};
function vorFahrtAus(d: LernDaten, st: LernStand, linie: string): VorFahrt {
  const ids = stationenDer(d, linie).map((s) => s.id);
  return { linie, fertig: ids.filter((id) => istFertig(d, st, id)), akt: ids.find((id) => !istFertig(d, st, id)) ?? null };
}
const KONFETTI = ["#F2B705", "#1C6E8C", "#E8743B", "#3FAD6A", "#B0386E", "#5B3F8C"];

// dolazak: vlak se vozi po maloj traci do aktualne stanice; nova osvojena stanica = konfeti, zvuk i (njemački) pozdrav grada
function LernAnkunft({
  daten,
  stand,
  ziel,
  vor,
  ergebnis,
  weiter,
}: {
  daten: LernDaten;
  stand: LernStand;
  ziel: Sprache;
  vor: VorFahrt;
  ergebnis: { richtig: number; von: number };
  weiter: () => void;
}) {
  const liste = stationenDer(daten, vor.linie);
  const neu = liste.filter((s) => istFertig(daten, stand, s.id) && !vor.fertig.includes(s.id));
  const aktIdx = Math.max(0, liste.findIndex((s) => !istFertig(daten, stand, s.id)));
  const vonIdx = Math.max(0, liste.findIndex((s) => s.id === vor.akt));
  const name = (s?: { ort?: string; nr: number }) =>
    s && ziel === "de" && s.ort && ORT_NAME[s.ort] ? ORT_NAME[s.ort] : s ? t("lernen.station", { n: s.nr }) : "";
  const gefeiert = neu[neu.length - 1];
  const gruss = gefeiert && ziel === "de" && gefeiert.ort ? HAUPT.D.texte[gefeiert.ort] : undefined;
  useEffect(() => {
    klang(neu.length ? "erfolg" : "ziel");
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
  // mala traka: do 5 stanica oko puta od polazne do aktualne stanice
  const von = Math.max(0, Math.min(vonIdx, aktIdx) - 1);
  const bis = Math.min(liste.length, Math.max(von + 5, aktIdx + 2));
  const ausschnitt = liste.slice(von, bis);
  const pos = (i: number) => (ausschnitt.length > 1 ? (i / (ausschnitt.length - 1)) * 100 : 50);
  const aktS = liste[aktIdx];
  const offenAkt = aktS && !aktS.id.startsWith(`${ZAHLEN_LINIE}-`) ? daten.stationen.find((x) => x.id === aktS.id) : undefined;
  const fehlen = offenAkt ? offenAkt.kods.filter((k) => !savladano(stand, k)).length : 0;
  return (
    <div className="lernen-ende">
      {neu.length > 0 && (
        <div className="lernen-konfetti" aria-hidden>
          {Array.from({ length: 24 }, (_, i) => (
            <i key={i} style={{ left: `${(i * 37) % 100}%`, background: KONFETTI[i % KONFETTI.length], animationDelay: `${(i % 6) * 0.08}s` }} />
          ))}
        </div>
      )}
      <h2>{gefeiert ? t("lernen.erobert", { ort: name(gefeiert) }) : t("lernen.angekommen")}</h2>
      <div className="lernen-mini" style={{ ["--von" as string]: `${pos(vonIdx - von)}%`, ["--bis" as string]: `${pos(aktIdx - von)}%` }}>
        <span className="lernen-mini-linie" />
        {ausschnitt.map((s, i) => (
          <span key={s.id} className={istFertig(daten, stand, s.id) ? "lernen-mini-halt fertig" : "lernen-mini-halt"} style={{ left: `${pos(i)}%` }}>
            <span className="leise klein">{name(s)}</span>
          </span>
        ))}
        <span className="lernen-mini-zug" aria-hidden>
          🚆
        </span>
      </div>
      {gruss && (
        <p className="lernen-gruss">
          <b>{gruss.gruss}</b> {gruss.text}
        </p>
      )}
      <p>{tn("lernen.ergebnis", ergebnis.richtig, { von: ergebnis.von })}</p>
      {fehlen > 0 && aktS && <p className="leise">{tn("lernen.noch_woerter", fehlen, { ort: name(aktS) })}</p>}
      <button className="knopf haupt gross" onClick={weiter}>
        {t("lernen.zur_strecke")}
      </button>
    </div>
  );
}

function ZahlenStrecke({ stand, akt, abo }: { stand: LernStand; akt: ZahlStation | null; abo: boolean | null }) {
  return (
    <ol className="lernen-strecke" style={{ ["--lernen-farbe" as string]: ZAHLEN_FARBE }}>
      {ZAHLEN_STATIONEN.map((s) => {
        const z = stand.z?.[s.id] ?? { r: 0, x: 0 };
        const zu = s.nr > PROBE_STATIONEN && !abo;
        const status = zahlFertig(stand, s.id) ? "fertig" : s.id === akt?.id ? "aktuell" : zu ? "zu" : "";
        return (
          <li key={s.id} className={status}>
            <span className="lernen-punkt" aria-hidden>
              {status === "fertig" ? "✓" : status === "aktuell" ? "🚆" : zu ? "🔒" : ""}
            </span>
            <span>
              {t(ZAHL_NAME[s.id])} <span className="leise klein">{t("lernen.z_stand", { n: Math.min(z.r, ZAHL_FERTIG.richtig), von: ZAHL_FERTIG.richtig })}</span>
            </span>
          </li>
        );
      })}
    </ol>
  );
}

// linija na karti Njemačke, kadar zumiran na liniju (kao dnevni trokut): sve stanice linije s imenom, pređeni dio u boji
// linije, osvojene stanice = obojena polja, vlak na aktualnoj stanici
function LinienKarte({ stationen, stand, akt, farbe }: { stationen: LernStation[]; stand: LernStand; akt: LernStation | null; farbe: string }) {
  const D = HAUPT.D;
  const schluessel = stationen.map((s) => s.ort.de!).join(",");
  const pfad = useMemo(() => pfadAusIds(D.netz, schluessel.split(",")), [D.netz, schluessel]);
  const i = akt ? stationen.indexOf(akt) : stationen.length - 1;
  const km = pfad[Math.max(0, i)]?.km ?? 0;
  const erobert = stationen.filter((s) => stationFertig(stand, s)).map((s) => s.ort.de!);
  return (
    <Karte
      netz={D.netz}
      felder={D.felder}
      karte={HAUPT.karte}
      zustand={{ hin: erobert, moeglich: schluessel.split(",") }}
      pfad={pfad}
      km={km}
      segmente={km > 0 ? [{ von: 0, bis: km, farbe }] : []}
      dreieck={[pfad]}
      ich="🚆"
      kamera="dreieck"
    />
  );
}

function LernFahrt({
  fragen,
  stand,
  onAntwort,
  onEnde,
}: {
  fragen: LernFrage[];
  stand: LernStand;
  onAntwort: (kod: string, richtig: boolean) => void;
  onEnde: (richtig: number) => void;
}) {
  const [i, setI] = useState(0);
  const [gewaehlt, setGewaehlt] = useState<number | null>(null);
  const [richtigZahl, setRichtigZahl] = useState(0);
  if (!fragen.length)
    return (
      <>
        <p className="leise">{t("lernen.nichts_faellig")}</p>
        <button className="knopf gross" onClick={() => onEnde(0)}>
          {t("lernen.zur_strecke")}
        </button>
      </>
    );
  if (i >= fragen.length) return null;
  const f = fragen[i];
  const beantwortet = gewaehlt !== null;
  const waehlen = (k: number) => {
    if (beantwortet) return;
    const ok = k === f.richtige;
    setGewaehlt(k);
    if (ok) setRichtigZahl((n) => n + 1);
    klang(ok ? "duell_richtig" : "duell_falsch");
    onAntwort(f.kod, ok);
  };
  return (
    <div className="duell-frage lernen-frage">
      <div className="lernen-fortschritt" role="progressbar" aria-valuemin={0} aria-valuemax={fragen.length} aria-valuenow={i}>
        <span style={{ width: `${(i / fragen.length) * 100}%` }} />
      </div>
      <p className="leise klein">
        {t("lernen.frage_nr", { n: i + 1, von: fragen.length })} · {t(TYP_TEXT[f.typ])}
      </p>
      <h3 className="duell-frage-text">
        {f.frage}
        {f.hinweis && (
          <>
            {" "}
            <Tipp text={f.hinweis} label={t("lernen.hinweis_aria")} />
          </>
        )}
      </h3>
      <ol className={beantwortet ? "duell-antworten beantwortet" : "duell-antworten"}>
        {f.optionen.map((o, k) => {
          const richtig = beantwortet && k === f.richtige;
          const falsch = beantwortet && k === gewaehlt && !richtig;
          return (
            <li key={k}>
              <button className={richtig ? "richtig" : falsch ? "falsch" : ""} disabled={beantwortet} onClick={() => waehlen(k)}>
                <span className="duell-marke" aria-hidden>
                  {richtig ? "✓" : falsch ? "✗" : ""}
                </span>
                <span>{o}</span>
              </button>
            </li>
          );
        })}
      </ol>
      <div aria-live="assertive">
        {beantwortet && (
          <p className={`duell-urteil ${gewaehlt === f.richtige ? "ok" : "meldung"}`}>
            {gewaehlt === f.richtige ? t("lernen.richtig") : t("lernen.falsch", { richtig: f.optionen[f.richtige] })}
          </p>
        )}
      </div>
      {beantwortet && (
        <button
          className="knopf haupt gross"
          onClick={() => {
            setGewaehlt(null);
            if (i + 1 >= fragen.length) onEnde(richtigZahl);
            setI((n) => n + 1);
          }}
        >
          {i + 1 < fragen.length ? t("lernen.weiter") : t("lernen.ankommen")}
        </button>
      )}
    </div>
  );
}
