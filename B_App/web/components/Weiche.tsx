"use client";
// Sprint 85 (Kresimir 12. 12. 2026; pravila iz Done/Sprint-85/47): Skretnica (Weiche) – druga vrsta duela.
// Gore pitanje, dolje JEDAN ponuđeni odgovor; igrač odlučuje: lijevo „falsch“, desno „richtig“ (povlačenje, dva gumba, tipke ← / →).
// 90 s, netočno −5 s, rezultat = broj točnih. Vrijeme i točnost drži server (weiche_zug) – preglednik samo prikazuje; dok se čeka server, sat stoji.
// Izbor vrste (Klassisch ◀ ▶ Weiche) ista je skretnica (47 W12). Područja: 9 velikih (odluka 12. 12.), izazivač bira 3.
import { useCallback, useEffect, useRef, useState } from "react";
import { weicheDetail, weicheProfil, weicheZug, type WeicheDetail, type WeicheProfil, type WeicheZug } from "@/lib/server";
import { klang } from "@/lib/klang";
import { fmtZahl, t } from "@/lib/texte";
import { BereichMitIkona } from "./Duell";
import { Tipp } from "./Tipp";

// 9 velikih područja (duell_konst / weiche_konst); „regional“ nema duel-pitanja – ne nudi se
export const WEICHE_BEREICHE = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen"];
const WAHL = 3;

/** Skretnica s dvije strane: lijevo / desno – povlačenje, gumbi, tipke ← / →. */
function Schalter({
  links,
  rechts,
  waehlen,
  gesperrt,
  children,
}: {
  links: string;
  rechts: string;
  waehlen: (rechts: boolean) => void;
  gesperrt?: boolean;
  children?: React.ReactNode;
}) {
  const [dx, setDx] = useState(0);
  const start = useRef<number | null>(null);
  const wahl = useRef(waehlen);
  wahl.current = waehlen;
  useEffect(() => {
    if (gesperrt) return;
    const f = (e: KeyboardEvent) => {
      if (e.key === "ArrowLeft") wahl.current(false);
      else if (e.key === "ArrowRight") wahl.current(true);
    };
    window.addEventListener("keydown", f);
    return () => window.removeEventListener("keydown", f);
  }, [gesperrt]);
  const los = () => {
    if (start.current != null && Math.abs(dx) > 70 && !gesperrt) waehlen(dx > 0);
    start.current = null;
    setDx(0);
  };
  return (
    <div className="weiche">
      {children && (
        <div
          className={`weiche-karte${dx < -30 ? " nach-links" : dx > 30 ? " nach-rechts" : ""}`}
          style={{ transform: dx ? `translateX(${dx}px) rotate(${dx / 30}deg)` : undefined }}
          onPointerDown={(e) => {
            start.current = e.clientX;
            (e.target as HTMLElement).setPointerCapture?.(e.pointerId);
          }}
          onPointerMove={(e) => start.current != null && setDx(e.clientX - start.current)}
          onPointerUp={los}
          onPointerCancel={() => {
            start.current = null;
            setDx(0);
          }}
        >
          {children}
        </div>
      )}
      <div className="weiche-knoepfe">
        <button type="button" className="knopf weiche-links" disabled={gesperrt} onClick={() => waehlen(false)}>
          ◀ {links}
        </button>
        <button type="button" className="knopf weiche-rechts" disabled={gesperrt} onClick={() => waehlen(true)}>
          {rechts} ▶
        </button>
      </div>
    </div>
  );
}

/** Izazivač prije prvog odgovora: Weiche ◀ ▶ Klassisch (ista skretnica kao u igri; 91: Skretnica prva). */
export function VarianteWahl({ waehlen, gesperrt }: { waehlen: (weiche: boolean) => void; gesperrt?: boolean }) {
  return (
    <div data-vodic="weiche-wahl">
      <p>
        <b>{t("duell.v_waehlen")}</b> <Tipp text={t("tipp.weiche")} label={t("tipp.was_ist", { name: t("duell.v_weiche") })} />
      </p>
      {/* 91 (O5): Skretnica na prvom mjestu (lijevo) */}
      <Schalter links={t("duell.v_weiche")} rechts={t("duell.v_klassisch")} waehlen={(r) => waehlen(!r)} gesperrt={gesperrt} />
    </div>
  );
}

/** 3 od 9 područja za Skretnicu. */
export function WeicheBereiche({ starten, gesperrt }: { starten: (b: string[]) => void; gesperrt?: boolean }) {
  const [wahl, setWahl] = useState<string[]>([]);
  const klick = (b: string) => setWahl((w) => (w.includes(b) ? w.filter((x) => x !== b) : w.length < WAHL ? [...w, b] : w));
  return (
    <>
      <p>
        <b>{t("duell.w_bereiche", { n: WAHL })}</b>
      </p>
      <div data-vodic="weiche-bereiche" className="chips weiche-bereiche" role="group" aria-label={t("duell.w_bereiche", { n: WAHL })}>
        {WEICHE_BEREICHE.map((b) => (
          <button key={b} type="button" className={wahl.includes(b) ? "an" : ""} aria-pressed={wahl.includes(b)} onClick={() => klick(b)}>
            <BereichMitIkona b={b} />
          </button>
        ))}
      </div>
      <button type="button" className="knopf haupt gross" disabled={gesperrt || wahl.length !== WAHL} onClick={() => starten(wahl)}>
        {t("duell.los")}
      </button>
    </>
  );
}

type Aktiv = Extract<WeicheZug, { ende: false }>;

/** Igra: sat (s poslužitelja), tvrdnja, skretnica. Kraj → fertig(r) s detaljem duela. */
export function WeicheSpiel({ id, start, fertig }: { id: string; start: Aktiv; fertig: (r: Extract<WeicheZug, { ende: true }>) => void }) {
  const [z, setZ] = useState<Aktiv>(start);
  const [rest, setRest] = useState(start.sekunden);
  const [wartet, setWartet] = useState(false);
  const [blitz, setBlitz] = useState<"ok" | "falsch" | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const basis = useRef({ s: start.sekunden, t: Date.now() });
  const ende = useRef(false);

  const schicken = useCallback(
    async (antwort: boolean | null) => {
      if (ende.current) return;
      setWartet(true);
      try {
        const r = await weicheZug(id, antwort);
        if (r.letzte) {
          klang(r.letzte.richtig ? "duell_richtig" : "duell_falsch");
          setBlitz(r.letzte.richtig ? "ok" : "falsch");
          window.setTimeout(() => setBlitz(null), 450);
        }
        if (r.ende) {
          ende.current = true;
          fertig(r);
          return;
        }
        setZ(r);
        basis.current = { s: r.sekunden, t: Date.now() };
        setRest(r.sekunden);
        setFehler(null);
      } catch (e) {
        setFehler(e instanceof Error ? e.message : String(e));
      } finally {
        setWartet(false);
      }
    },
    [id, fertig]
  );

  // sat: dok se čeka server, stoji (kašnjenje ne kažnjava igrača); na 0 server zaključuje igru
  useEffect(() => {
    if (wartet) return;
    basis.current = { s: rest, t: Date.now() };
    const iv = window.setInterval(() => {
      const r = Math.max(0, basis.current.s - (Date.now() - basis.current.t) / 1000);
      setRest(r);
      if (r <= 0) {
        window.clearInterval(iv);
        schicken(null);
      }
    }, 200);
    return () => window.clearInterval(iv);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [wartet, z.pos, schicken]);

  return (
    <div className={`duell-frage weiche-spiel${blitz ? ` w-${blitz}` : ""}`}>
      <p className="leise klein weiche-kopf">
        <BereichMitIkona b={z.bereich} /> · ✓ {z.richtig_n}
      </p>
      <div className="duell-zeit" role="timer" aria-label={t("duell.sekunden_aria", { n: Math.ceil(rest) })}>
        <span style={{ width: `${(rest / 90) * 100}%` }} className={rest < 15 ? "knapp" : ""} />
        <b>{Math.ceil(rest)}</b>
      </div>
      <Schalter links={t("duell.w_falsch")} rechts={t("duell.w_richtig")} waehlen={(r) => !wartet && schicken(r)} gesperrt={wartet}>
        <p className="weiche-frage">{z.frage}</p>
        <p className="weiche-antwort">{z.antwort}</p>
      </Schalter>
      {fehler && <p className="meldung">{fehler}</p>}
    </div>
  );
}

// 106-09: znakovi umjesto riječi – bez jednine i množine na 39 jezika
const wErgebnis = (x: { richtig: number; fehler: number }) => `✓ ${x.richtig} · ✗ ${x.fehler}`;

/** Pregled nakon igre: svaka tvrdnja, moj / protivnikov odgovor, točan odgovor i objašnjenje. */
export function WeicheTabelle({ id, beendet }: { id: string; beendet: boolean }) {
  const [d, setD] = useState<WeicheDetail | null>(null);
  useEffect(() => {
    weicheDetail(id)
      .then(setD)
      .catch(() => setD(null));
  }, [id, beendet]);
  if (!d || !d.aussagen.length) return null;
  const zeichen = (x: boolean | null) => (x == null ? "–" : x ? "✓" : "✗");
  return (
    <section className="weiche-tabelle">
      {d.ich && (
        <p>
          <b>{wErgebnis(d.ich)}</b>
          {d.gegner && <span className="leise"> · {t("duell.gegner")}: {wErgebnis(d.gegner)}</span>}
        </p>
      )}
      <ol>
        {d.aussagen.map((a) => (
          <li key={a.pos}>
            <span className="leise klein">
              <BereichMitIkona b={a.bereich} groesse={16} />
            </span>
            <span>{a.frage}</span>
            <b>
              {a.antwort} · {a.aussage_richtig ? t("duell.w_richtig") : t("duell.w_falsch")}
            </b>
            {!a.aussage_richtig && a.richtige && <span className="leise klein">{t("duell.w_richtige", { a: a.richtige })}</span>}
            {a.erklaerung && <span className="leise klein">{a.erklaerung}</span>}
            <span className="weiche-marken klein" aria-label={`${zeichen(a.ich)} / ${zeichen(a.gegner)}`}>
              <i className={a.ich ? "r" : a.ich === false ? "f" : ""}>{zeichen(a.ich)}</i>
              {d.gegner !== undefined && <i className={a.gegner ? "r" : a.gegner === false ? "f" : ""}>{zeichen(a.gegner)}</i>}
            </span>
          </li>
        ))}
      </ol>
    </section>
  );
}

/** Duell › Statistik › Weiche: Elo Skretnice, duelli, rekord, prosjek točnih, točnost i ljestvica (od rangliste_min duela). */
export function WeicheStatistik() {
  const [p, setP] = useState<WeicheProfil | null>(null);
  const [fehler, setFehler] = useState(false);
  useEffect(() => {
    weicheProfil()
      .then(setP)
      .catch(() => setFehler(true));
  }, []);
  if (fehler) return <p className="leise klein">{t("duell.st_leer")}</p>;
  if (!p) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (!p.wertung.duelle && p.best == null) return <p className="leise klein">{t("duell.st_leer")}</p>;
  const kacheln: [string, string][] = [
    [String(p.wertung.rating), t("duell.rang_text", { n: "" }).trim()],
    [`${p.wertung.siege} / ${p.wertung.duelle}`, t("duell.w_siege")],
    [p.best != null ? String(p.best) : "–", t("duell.w_best")],
    [p.schnitt != null ? fmtZahl(p.schnitt, { maximumFractionDigits: 1 }) : "–", t("duell.w_schnitt")],
    [p.quote != null ? `${Math.round(p.quote * 100)} %` : "–", t("duell.st_treffer")],
  ];
  return (
    <div className="dp-statistik">
      <ul className="kacheln dp-kacheln">
        {kacheln.map(([wert, name]) => (
          <li key={name} className="kachel">
            <b>{wert}</b>
            <small className="leise">{name}</small>
          </li>
        ))}
      </ul>
      <h3 className="st-unter">{t("duell.w_rangliste")}</h3>
      {p.rangliste.length ? (
        <ol className="dp-rangliste">
          {p.rangliste.map((r) => (
            <li key={`${r.platz}-${r.name}`} className={r.ich ? "ich" : undefined}>
              <span>{r.platz}.</span> <b>{r.name}</b> <span className="leise">{r.rating}</span>
            </li>
          ))}
        </ol>
      ) : (
        <p className="leise klein">{t("duell.w_rang_min", { n: p.rangliste_min })}</p>
      )}
    </div>
  );
}
