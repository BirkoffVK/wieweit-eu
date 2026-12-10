"use client";
// Sprint 78-02 (Kresimir 10. 12. 2026: „poslovi u adminu kao čarobnjak“): zajednički okvir svih čarobnjaka.
// - koraci gore (1 … N) sa stanjem koje računa baza (✅ gotovo · ⚠️ nedostaje · ⏳ čeka objavu) – čarobnjak je ujedno popis za provjeru;
// - korak je u adresi (?korak=N), pa se čarobnjak može zatvoriti i nastaviti (ponovno otvaranje pokazuje gdje se stalo);
// - dolje „Natrag · Dalje“ (ili vlastiti gumb koraka, npr. „Pokreni“); napredak s „Zaustavi“; rezultat.
// Svaka radnja ide kroz postojeće admin_* funkcije / Edge (provjera + dnevnik); pitanja samo vlastitim dijalogom (Dialog.tsx).
import { useCallback, useEffect, useState, type ReactNode } from "react";
import { t } from "@web/lib/texte";

export type KorakStanje = "gotovo" | "nedostaje" | "ceka" | null;
export type Korak = { naslov: string; stanje?: KorakStanje };
export type Napredak = { text: string; anteil: number };

const ZNAK: Record<Exclude<KorakStanje, null>, string> = { gotovo: "✅", nedostaje: "⚠️", ceka: "⏳" };

/** korak čarobnjaka u adresi (?korak=N, history.replaceState – bez ponovnog učitavanja); 1 … n */
export function useKorak(n: number, kljuc = "korak"): [number, (k: number) => void] {
  const [korak, setK] = useState(1);
  useEffect(() => {
    const k = Number(new URLSearchParams(window.location.search).get(kljuc));
    if (k >= 1 && k <= n) setK(k);
    // samo pri otvaranju
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const setKorak = useCallback(
    (k: number) => {
      const x = Math.max(1, Math.min(n, k));
      setK(x);
      const u = new URL(window.location.href);
      if (x === 1) u.searchParams.delete(kljuc);
      else u.searchParams.set(kljuc, String(x));
      window.history.replaceState(window.history.state, "", u.toString());
    },
    [n, kljuc],
  );
  return [korak, setKorak];
}

/** traka napretka s „Zaustavi“ (dugi poslovi u dijelovima) */
export function NapredakTraka({ n, onStopp }: { n: Napredak; onStopp?: () => void }) {
  const p = Math.round(100 * Math.min(1, Math.max(0, n.anteil)));
  return (
    <div className="a-karte a-stapel">
      <div className="a-fortschritt">
        <div className="a-balken" role="progressbar" aria-valuenow={p} aria-valuemin={0} aria-valuemax={100}>
          <div style={{ width: `${p}%` }} />
        </div>
        <span className="a-klein">{p} %</span>
      </div>
      <div className="a-nav-zeile">
        <span className="a-leise a-klein">{n.text}</span>
        {onStopp && (
          <button type="button" className="a-knopf klein" onClick={onStopp}>
            {t("admin.app_td_anhalten")}
          </button>
        )}
      </div>
    </div>
  );
}

export function Carobnjak(p: {
  titel?: string;
  koraci: Korak[];
  korak: number;
  setKorak: (k: number) => void;
  /** sažetak izbora iznad koraka (npr. „IG002 · od 12. 12. · 30 dana“) */
  izbor?: ReactNode;
  children: ReactNode;
  /** null = bez donje trake (korak ima vlastite gumbe); ok = smije li se dalje */
  dalje?: { ok: boolean; tekst?: string; onClick?: () => void } | null;
  /** popis za provjeru: svaki korak se može otvoriti (inače samo već prijeđeni) */
  slobodno?: boolean;
  laeuft?: boolean;
  napredak?: Napredak | null;
  onStopp?: () => void;
}) {
  const { koraci, korak, setKorak, laeuft } = p;
  const n = koraci.length;
  return (
    <section className="a-karte a-stapel a-carobnjak">
      {p.titel && <h3 className="a-zwischentitel">{p.titel}</h3>}
      <ol className="a-schritte" aria-label={t("admin.td_schritt", { n: korak, von: n })}>
        {koraci.map((k, i) => {
          const nr = i + 1;
          const otvori = !laeuft && nr !== korak && (p.slobodno || nr < korak);
          const sadrzaj = (
            <>
              {nr}. {k.naslov}
              {k.stanje ? <span aria-label={t(`admin.cb_stanje_${k.stanje}`)}> {ZNAK[k.stanje]}</span> : null}
            </>
          );
          return (
            <li key={nr} className={nr === korak ? "an" : nr < korak || k.stanje === "gotovo" ? "gotov" : undefined} aria-current={nr === korak ? "step" : undefined}>
              {otvori ? (
                <button type="button" className="a-schritt-knopf" onClick={() => setKorak(nr)}>
                  {sadrzaj}
                </button>
              ) : (
                sadrzaj
              )}
            </li>
          );
        })}
      </ol>
      {p.izbor && <p className="a-hinweisbox">{p.izbor}</p>}
      {p.napredak && <NapredakTraka n={p.napredak} onStopp={p.onStopp} />}
      {p.children}
      {p.dalje !== null && (
        <div className="a-zeile-rechts">
          {korak > 1 && (
            <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKorak(korak - 1)}>
              {t("admin.td_zurueck")}
            </button>
          )}
          {korak < n && (
            <button type="button" className="a-knopf haupt" disabled={laeuft || !(p.dalje?.ok ?? true)} onClick={p.dalje?.onClick ?? (() => setKorak(korak + 1))}>
              {p.dalje?.tekst ?? t("admin.td_weiter")}
            </button>
          )}
        </div>
      )}
    </section>
  );
}
