"use client";
// Sprint 37-04 (odluke Kresimira 24./25. 11. 2026, A_Doku/AC_Sprint/37-04_Sprint_Fahrscheine.md): Fahrscheine za izazove na duel.
// Sprint 37-05 (odluke Kresimira 26. 11. 2026, 37-05_Sprint_Gruppenfahrscheine_Zeitfenster.md): uz obične i Gruppenfahrscheine
// (grupni izazov u Freundeslizi), vremenski prozori (Frühzug, Pendlerzug, Mittagszug, Feierabendzug), pregled ovog mjeseca.
// Dodjelu, trošenje i povrat računa baza (fahrscheine_stand, okidači); ovdje samo prikaz.
// Bez migracije 37-04 stanje je null i ništa se ne blokira; bez 37-05 nema grupnih i prozora (polja su neobavezna).
import { useCallback, useEffect, useState } from "react";
import { DUELL_EVENT, fahrscheineStand, kaeufer, type Fenster, type FahrscheineStand, type FahrscheinPosten } from "@/lib/server";
import { ABO_EVENT, PAKET_BEREIT, kaufen } from "@/lib/abo";
import { HEUTE_EVENT } from "./spiel/allgemein";
import { fahrgastOeffnen } from "./Konto";
import { Tipp } from "./Tipp";

import { fmtDatum, fmtZahl, t, tn, type TextKey } from "@/lib/texte";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
type Angemeldet = Extract<FahrscheineStand, { angemeldet: true }>;

export function useFahrscheine(aktiv: boolean) {
  const [st, setSt] = useState<FahrscheineStand | null>(null);
  const laden = useCallback(
    () =>
      fahrscheineStand()
        .then(setSt)
        .catch(() => setSt(null)),
    []
  );
  useEffect(() => {
    if (!aktiv) return;
    laden();
    // 45-P3 (odluka Kresimira 29. 11. 2026): bez intervala od 60 s – stanje (i dopuna karata u bazi) samo pri otvaranju, povratku u karticu
    // i nakon radnje koja ga mijenja (vožnja, duel, Abo)
    const sichtbar = () => document.visibilityState === "visible" && laden();
    const evs = [DUELL_EVENT, HEUTE_EVENT, ABO_EVENT];
    evs.forEach((e) => window.addEventListener(e, laden));
    document.addEventListener("visibilitychange", sichtbar);
    return () => {
      evs.forEach((e) => window.removeEventListener(e, laden));
      document.removeEventListener("visibilitychange", sichtbar);
    };
  }, [aktiv, laden]);
  return { st, laden };
}

/** Slanje izazova nije moguće: gost ili nema Fahrscheina (null = nepoznato → ne blokirati). */
export const fsGesperrt = (st: FahrscheineStand | null) => !!st && (!st.angemeldet || st.gesamt < 1);

// ───────────────────────── vremenski prozori (37-05) ─────────────────────────
const FENSTER_NAME: Record<Fenster["id"], TextKey> = {
  fruehzug: "fenster.fruehzug",
  pendlerzug: "fenster.pendlerzug",
  mittagszug: "fenster.mittagszug",
  feierabendzug: "fenster.feierabendzug",
};
const FENSTER_EMOJI: Record<Fenster["id"], TextKey> = {
  fruehzug: "fenster.emoji_fruehzug",
  pendlerzug: "fenster.emoji_pendlerzug",
  mittagszug: "fenster.emoji_mittagszug",
  feierabendzug: "fenster.emoji_feierabendzug",
};
export const fensterName = (id: Fenster["id"]) => t(FENSTER_NAME[id]);

// sat i minuta u zoni igrača („HH:MM“, usporedivo kao tekst)
function jetztHM(zone?: string): string {
  try {
    return new Intl.DateTimeFormat("en-GB", { timeZone: zone || "Europe/Berlin", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date());
  } catch {
    return new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Berlin", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date());
  }
}

// prozor je danas već iskorišten ili više nije moguć (vožnje dana su gotove → jutarnji prozori otpadaju)
function erledigt(f: Fenster, st: Angemeldet): boolean {
  if (f.art === "fahrten") return st.heute.fahrten;
  return f.id === "mittagszug" ? !!st.heute.mittagszug : !!st.heute.feierabendzug;
}

const fensterWert = (f: Fenster) => (f.art === "fahrten" ? t("fenster.wert_fahrten", { n: f.wert }) : t("fenster.wert_gruppe", { n: f.wert }));

function fensterTipp(st: Angemeldet): string {
  const f = Object.fromEntries((st.fenster ?? []).map((x) => [x.id, x])) as Partial<Record<Fenster["id"], Fenster>>;
  const z = (x?: Fenster) => (x ? `${x.von}–${x.bis}` : "–");
  return t("tipp.fenster", {
    f1: z(f.fruehzug),
    n1: f.fruehzug?.wert ?? 0,
    f2: z(f.pendlerzug),
    n2: f.pendlerzug?.wert ?? 0,
    f3: z(f.mittagszug),
    f4: z(f.feierabendzug),
  });
}

/** Jedan redak: prozor koji je sada otvoren ili sljedeći danas (ništa kad danas više nema prozora). */
export function FensterZeile({ st }: { st: FahrscheineStand | null }) {
  const [, setTick] = useState(0);
  useEffect(() => {
    const iv = window.setInterval(() => setTick((x) => x + 1), 30000);
    return () => window.clearInterval(iv);
  }, []);
  if (!st || !st.angemeldet || !st.fenster?.length) return null;
  const jetzt = jetztHM(st.zone);
  const f = st.fenster
    .filter((x) => x.wert > 0 && x.bis > jetzt && !erledigt(x, st))
    .sort((a, b) => a.von.localeCompare(b.von))[0];
  if (!f) return null;
  const offen = f.von <= jetzt;
  const vars = { emoji: t(FENSTER_EMOJI[f.id]), zug: t(FENSTER_NAME[f.id]), von: f.von, bis: f.bis, wert: fensterWert(f) };
  return (
    <p className={offen ? "fs-fenster offen klein" : "fs-fenster leise klein"}>
      {t(offen ? "fenster.jetzt" : "fenster.naechster", vars)}
      <Tipp text={fensterTipp(st)} label={t("tipp.was_ist", { name: t("fenster.titel") })} />
    </p>
  );
}

// kako do sljedećih običnih: vožnje dana, inače sutra
function naechster(st: Angemeldet) {
  if (st.frei >= st.frei_max) return t("fahrscheine.voll", { n: st.frei_max });
  if (!st.heute.fahrten) return t("fahrscheine.naechster_fahrten", { n: st.heute.plus });
  if (st.gruppe === undefined && st.heute.duell === false) return t("fahrscheine.naechster_duell", { n: st.heute.plus }); // baza bez 37-05
  return t("fahrscheine.naechster_morgen");
}

const bisText = (p: FahrscheinPosten) =>
  p.bis ? t("fahrscheine.bis", { datum: fmtDatum(p.bis, { weekday: "short", day: "numeric", month: "numeric" }) }) : t("fahrscheine.ohne_ablauf");

/** Kratko za traku C1 (unutar gumba – bez ⓘ). */
export function FahrscheinKurz({ st }: { st: FahrscheineStand | null }) {
  if (!st || !st.angemeldet) return null;
  return <span className="fs-kurz">{t("fahrscheine.kurz", { n: fmtZahl(st.gesamt) })}</span>;
}

/** Jedan redak ispod gumba „Duell starten“ (C2, Tagesbilanz). */
export function FahrscheinHinweis({ st }: { st: FahrscheineStand | null }) {
  if (!st) return null;
  if (!st.angemeldet)
    return (
      <p className="fs-hinweis leise klein">
        {t("fahrscheine.gast")}{" "}
        <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
          {t("konto.anmelden")}
        </button>
      </p>
    );
  return (
    <p className={st.gesamt < 1 ? "fs-hinweis klein leer" : "fs-hinweis leise klein"}>
      {st.gesamt < 1 ? t("fahrscheine.keine") : tn("fahrscheine.anzahl", st.gesamt, { n: fmtZahl(st.gesamt) })} · {naechster(st)}
    </p>
  );
}

// današnja dodjela: osnova za vožnje (s prozorom) i grupni prozori
function HeuteZeile({ st }: { st: Angemeldet }) {
  const fz = st.heute.fenster ? (st.fenster ?? []).find((f) => f.id === st.heute.fenster) : null;
  const gruppeHeute = (st.heute.mittagszug ? 1 : 0) + (st.heute.feierabendzug ? 1 : 0);
  return (
    <span className="fs-heute leise klein" title={t("fahrscheine.heute_title")}>
      <span className={st.heute.fahrten ? "an" : ""}>
        {fz
          ? t("fahrscheine.heute_fahrten_fenster", { zug: t(FENSTER_NAME[fz.id]), f: fz.wert })
          : t(st.heute.fahrten ? "fahrscheine.heute_fahrten_ja" : "fahrscheine.heute_fahrten_nein")}
      </span>
      {st.gruppe === undefined && st.heute.duell !== undefined && (
        <span className={st.heute.duell ? "an" : ""}>{t(st.heute.duell ? "fahrscheine.heute_duell_ja" : "fahrscheine.heute_duell_nein")}</span>
      )}
      {gruppeHeute > 0 && <span className="an">{t("fahrscheine.heute_gruppe_ja", { n: gruppeHeute })}</span>}
    </span>
  );
}

function PostenListe({ posten }: { posten: FahrscheinPosten[] }) {
  return (
    <ul className="fs-posten">
      {posten.map((p, i) => (
        <li key={i}>
          <b>{fmtZahl(p.anzahl)}</b>
          {p.art !== "frei" && <span className="fs-art">{t(p.art === "abo" ? "fahrscheine.art_abo" : "fahrscheine.art_paket")}</span>}
          <span className="leise">{bisText(p)}</span>
        </li>
      ))}
    </ul>
  );
}

/** Stranica Duell i Fahrgast: obične i grupne, ⓘ, današnja dodjela, prozor, „Details“ s rokovima i mjesecom, (rijetko) paket. */
export function FahrscheinZeile({ st, laden }: { st: FahrscheineStand | null; laden: () => void }) {
  const [offen, setOffen] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  if (!st) return null;
  if (!st.angemeldet) return <FahrscheinHinweis st={st} />;
  const g = st.gruppe;
  const normal = st.posten.filter((p) => !p.gruppe);
  const gruppe = st.posten.filter((p) => p.gruppe);

  async function paketKaufen() {
    setMeldung(null);
    setLaeuft(true);
    try {
      const k = await kaeufer();
      if (!k) throw new Error(t("abo.konto_noetig"));
      // webhook stiže s malim zakašnjenjem: stanje se osvježi nekoliko puta
      await kaufen("paket", k, () => {
        setMeldung(t("fahrscheine.paket_danke"));
        [3000, 8000, 15000].forEach((ms) => window.setTimeout(laden, ms));
      });
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <div className="kasten fs-zeile">
      <div className="fs-oben">
        {/* Fahrgast kompakt (Kresimir 27. 11. 2026, 11:26): jedna riječ „Fahrscheine“, dva broja s ikonama, jedan ⓘ – 2 retka manje na mobitelu */}
        <span className="fs-zahl">
          <span className="fs-wort">{t("fahrscheine.titel")}</span>
          <span aria-hidden>{t("fahrscheine.symbol")}</span>
          <b aria-label={`${fmtZahl(st.gesamt)} ${tn("fahrscheine.wort", st.gesamt)}`}>{fmtZahl(st.gesamt)}</b>
          {g && (
            <>
              <span aria-hidden>{t("fahrscheine.gruppe_symbol")}</span>
              <b aria-label={`${fmtZahl(g.gesamt)} ${tn("fahrscheine.gruppe_wort", g.gesamt)}`}>{fmtZahl(g.gesamt)}</b>
            </>
          )}
          <Tipp
            text={[
              t("tipp.fahrscheine", { start: st.start, max: st.frei_max, tage: st.frei_tage }),
              g ? t("tipp.gruppenfahrscheine", { n: g.pro_karte, start: g.start, max: g.max }) : "",
            ].join(" ")}
            label={t("tipp.was_ist", { name: t("fahrscheine.titel") })}
          />
        </span>
        {st.posten.length > 0 && (
          <button className="link-knopf klein" aria-expanded={offen} onClick={() => setOffen(!offen)}>
            {t(offen ? "fahrscheine.details_zu" : "fahrscheine.details")}
          </button>
        )}
        {/* Fahrgast kompakt (Kresimir 27. 11. 2026): „Fahrten +1“ u istom retku kao brojevi i Details */}
        <HeuteZeile st={st} />
      </div>
      <FensterZeile st={st} />
      {st.gesamt < 1 && <p className="fs-hinweis klein leer">{t("fahrscheine.keine")} · {naechster(st)}</p>}
      {offen && (
        <div className="fs-details">
          {normal.length > 0 && <PostenListe posten={normal} />}
          {gruppe.length > 0 && (
            <>
              <p className="leise klein fs-unter">{t("fahrscheine.gruppe_titel")}</p>
              <PostenListe posten={gruppe} />
            </>
          )}
          {st.monat && (
            <p className="leise klein fs-unter">
              {t("fahrscheine.monat", {
                erhalten: fmtZahl(st.monat.erhalten),
                verbraucht: fmtZahl(st.monat.verbraucht),
                g_erhalten: fmtZahl(st.monat.gruppe_erhalten),
                g_verbraucht: fmtZahl(st.monat.gruppe_verbraucht),
              })}
            </p>
          )}
        </div>
      )}
      {st.paket_kaufbar && PAKET_BEREIT && (
        <p className="fs-paket klein">
          <button className="link-knopf" disabled={laeuft} onClick={paketKaufen}>
            {st.paket_gruppe
              ? t("fahrscheine.paket_kaufen_gruppe", { n: fmtZahl(st.paket_menge), g: fmtZahl(st.paket_gruppe) })
              : t("fahrscheine.paket_kaufen", { n: fmtZahl(st.paket_menge) })}
          </button>
          <Tipp
            text={st.paket_gruppe ? t("tipp.fahrscheine_paket_gruppe", { n: fmtZahl(st.paket_menge), g: fmtZahl(st.paket_gruppe) }) : t("tipp.fahrscheine_paket", { n: fmtZahl(st.paket_menge) })}
            label={t("tipp.was_ist", { name: t("fahrscheine.paket") })}
          />
        </p>
      )}
      {meldung && <p className="meldung klein">{meldung}</p>}
    </div>
  );
}

/** Fahrgast (37-05, „pregledi svugdje“): ista kartica kao na stranici Duell, samo za prijavljene. */
/** 106-17 c: blok (naslov) crta se tek kad ima sadržaja – gost ga ne vidi. */
export function FahrgastFahrscheine({ blok }: { blok: (inhalt: React.ReactNode) => React.ReactNode }) {
  const { st, laden } = useFahrscheine(true);
  if (!st || !st.angemeldet) return null;
  return <>{blok(<FahrscheinZeile st={st} laden={laden} />)}</>;
}
