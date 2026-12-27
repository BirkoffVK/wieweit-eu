"use client";
// Dijelovi stranice koje dijele igra i ostali prikazi (Karte, Statistik, Mehr …).
import SprachKnopf from "./SprachKnopf";
import { ANSICHT_EVENT, HilfeKnopf, KontoKnopf } from "./Konto";
import { D, SPIEL_ID } from "@/lib/spieldaten";
import { useSponsoren } from "@/lib/sponsoren";
import { tagAnzeige } from "@/lib/server";
import { useEffect, useRef, useState } from "react";
import { LIGA_EVENT, MEINE_SPIELE_EVENT, alleSpiele, ligaName, ligaNameIzvorno, meineSpiele, startPfad, zemljaIgre } from "@/lib/liga";
import type { SpielInfo } from "@/lib/typen";
import { SpielZnak } from "./SpielZnak";
import { spielGruppen } from "./SpielOptionen";
import { t } from "@/lib/texte";
// marka igre: stari Dabrory logo (točke i linije = mreža pruga) postaje znak „Wie weit?“ (odluka 18. 11. 2026)
// Logo i naziv vode na „Heute“ (18. 11. 2026, odluka Kresimira) – bez ponovnog učitavanja, igra dana ostaje
export function Marke() {
  return (
    <button
      type="button"
      className="marke"
      aria-label={t("kopf.zur_startseite")}
      onClick={() => {
        window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }));
        window.scrollTo(0, 0);
      }}
    >
      <img className="marke-logo" src="/wieweit-logo.svg" alt="" width={20} height={25} />
      <span className="marke-name">
        {/* 44-01 (odluka Kresimira 28. 11. 2026): naziv „WieWeit? – Quiz“ svugdje isti; „– Quiz“ samo gdje u zaglavlju ima mjesta (kopf.css) */}
        {/* 73-03: dodatak prati jezik sučelja („– kviz“ na hr) – iz meta.titel („WieWeit? – …“), kao naslov kartice preglednika */}
        WieWeit<span className="gelb">?</span><span className="marke-quiz">{t("meta.titel").replace(/^WieWeit\?/, "")}</span>{/* texte:ignore – ime igre (marka) */}
      </span>
    </button>
  );
}

// 44-05 (odluka Kresimira 28. 11. 2026): do 3 zastavice = igre igrača; prikazuju se tek kad igrač ima više od jedne igre.
// Dodir = druga igra (ista aplikacija, mijenja se putanja – Spiel.tsx sluša LIGA_EVENT).
export function SpielFlaggen() {
  const [, neu] = useState(0);
  useEffect(() => {
    const f = () => neu((n) => n + 1);
    window.addEventListener(MEINE_SPIELE_EVENT, f);
    return () => window.removeEventListener(MEINE_SPIELE_EVENT, f);
  }, []);
  const meine = meineSpiele();
  const alle = alleSpiele();
  // 24. 12. 2026 (Kresimir): u izborniku samo nacionalne igre – KO i IR slijede iz izabrane zemlje i ne biraju se izravno
  const zemlje = alle.filter((s) => (s.razina ?? "nac") === "nac");
  // 90-15: moje igre i za zaglavlje stranica Workera (Reisen, kolodvori) – samo pohrana preglednika, Worker profil ne čita
  const zaWorker = JSON.stringify(meine.map((s) => ({ p: s.pfad, k: s.karta, s: s.sprache, z: s.znak, n: ligaName(s), l: zemljaIgre(s) })));
  useEffect(() => {
    try {
      localStorage.setItem("wieweit:meine_spiele", zaWorker);
    } catch {}
  }, [zaWorker]);
  // 89 (Kresimir 12. 12. 2026): uvijek vidljivo – tri igre igrača + izbornik svih zemalja (igra, karta i jezik odjednom; i usred vožnje)
  if (!alle.length) return null;
  return (
    <div data-vodic="igre-znakovi" className="flaggen" role="group" aria-label={t("kopf.spiele_aria")}>
      {meine.map((s) => {
        const an = startPfad() === s.pfad;
        return (
          <button
            key={s.id}
            type="button"
            className={an ? "flagge an" : "flagge"}
            aria-pressed={an}
            aria-label={t("kopf.spiel_wechseln", { name: ligaName(s) })}
            onClick={() => !an && window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }))}
          >
            <SpielZnak s={s} groesse={24} />
          </button>
        );
      })}
      {zemlje.length > 1 && <SpieleMenue alle={zemlje} />}
    </div>
  );
}

// 17. 12. 2026 (Kresimir): izbornik igara sa znakom igre (od 24. 12. samo nacionalne) – <select> ne može prikazati sliku,
// pa vlastiti popis: iste skupine kao SpielOptionen; Esc / dodir izvan zatvara, strelice gore-dolje kroz stavke
function SpieleMenue({ alle }: { alle: SpielInfo[] }) {
  const [offen, setOffen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!offen) return;
    const el = ref.current;
    const stavke = () => [...(el?.querySelectorAll<HTMLButtonElement>(".sm-stavka:not([disabled])") ?? [])];
    stavke()[0]?.focus();
    const izvan = (e: PointerEvent) => {
      if (el && !el.contains(e.target as Node)) setOffen(false);
    };
    const tipka = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setOffen(false);
        el?.querySelector<HTMLButtonElement>(".flaggen-alle")?.focus();
      } else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        const l = stavke();
        const i = l.indexOf(document.activeElement as HTMLButtonElement);
        l[(i + (e.key === "ArrowDown" ? 1 : l.length - 1)) % l.length]?.focus();
        e.preventDefault();
      }
    };
    document.addEventListener("pointerdown", izvan);
    document.addEventListener("keydown", tipka);
    return () => {
      document.removeEventListener("pointerdown", izvan);
      document.removeEventListener("keydown", tipka);
    };
  }, [offen]);
  return (
    <div className="flaggen-menue" ref={ref}>
      <button
        type="button"
        className="flagge flaggen-alle"
        title={t("kopf.alle_spiele")}
        aria-label={t("kopf.alle_spiele")}
        aria-haspopup="true"
        aria-expanded={offen}
        onClick={() => setOffen(!offen)}
      >
        <span aria-hidden="true">▾</span>
      </button>
      {offen && (
        <div className="spiele-menue" role="group" aria-label={t("kopf.alle_spiele")}>
          {spielGruppen(alle, ligaNameIzvorno).map(([titel, l]) => (
            <div key={titel} className="sm-gruppe">
              <div className="sm-titel">{titel}</div>
              {l.map((s) => {
                const an = startPfad() === s.pfad;
                return (
                  <button
                    key={s.id}
                    type="button"
                    className={an ? "sm-stavka an" : "sm-stavka"}
                    disabled={an}
                    onClick={() => {
                      setOffen(false);
                      window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }));
                    }}
                  >
                    <span className="sm-znak">
                      <SpielZnak s={s} groesse={20} />
                    </span>
                    {ligaNameIzvorno(s)}
                  </button>
                );
              })}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

// zaglavlje: marka, navigacija (na računalu ovdje, na mobitelu traka dolje), dodatak desno, jezik (45-03: umjesto teme) (izbor lige je na Heute – 26. 11.)
export function Kopf({ nav, rechts }: { nav?: React.ReactNode; rechts?: React.ReactNode }) {
  return (
    <header className="kopf">
      <Marke />
      {nav}
      <div className="kopf-info">
        <SpielFlaggen />
        {rechts}
        <HilfeKnopf />
        <KontoKnopf />
        {/* 90-03: 🔊 samo u Putniku › Postavke */}
        <SprachKnopf />
      </div>
    </header>
  );
}

export function TestTag({
  tagNr,
  wechsleTag,
  zuruecksetzen,
}: {
  tagNr: number;
  wechsleTag: (n: number) => void;
  zuruecksetzen?: () => void;
}) {
  return (
    <div className="test-tag">
      <span>{t("test.testmodus_tag")}</span>
      <select value={tagNr} onChange={(e) => wechsleTag(parseInt(e.target.value, 10))}>
        {D.tage.map((t) => (
          <option key={t.tag} value={t.tag}>
            {tagAnzeige(t.tag)}
          </option>
        ))}
      </select>
      {zuruecksetzen && (
        <button className="test-reset" onClick={zuruecksetzen}>
          {t("test.tag_zuruecksetzen")}
        </button>
      )}
    </div>
  );
}

// 90-03: „Sponsor werden“ iz dna Putnika u podnožje (samo kad igra ima kontakt za partnere)
function FussWerben() {
  const d = useSponsoren(SPIEL_ID);
  if (!d?.kontakt_url) return null;
  return (
    <>
      {" · "}
      <a href={d.kontakt_url} target="_blank" rel="noopener noreferrer">
        {t("mehr.sponsor_werden")}
      </a>
    </>
  );
}

/** 105-02: uvjeti, povrat i cijene uz gumbe za kupnju i uz pretplatu – nova kartica, igra ostaje otvorena */
export function AboRecht() {
  return (
    <p className="leise klein abo-recht">
      <a href="/terms/" target="_blank" rel="noopener">{t("fuss.nutzung")}</a> · <a href="/refunds/" target="_blank" rel="noopener">{t("fuss.erstattung")}</a>
      {" · "}
      <a href="/pricing/" target="_blank" rel="noopener">{t("fuss.preise")}</a>
    </p>
  );
}

export function Fuss() {
  return (
    <footer className="fuss">
      <img src="/dabrory-d.svg" alt="" width={26} height={21} /> {/* novi Dabrory „D“ (studio) */}
      <span>{t("fuss.ein_spiel_von")}</span>
      <span className="quellen">{t("fuss.quellen")}</span>
      {/* 105-01: pravne stranice daje Worker iz baze (worker/src/recht.ts) */}
      <span className="fuss-recht">
        <a href="/impressum/">{t("fuss.impressum")}</a> · <a href="/terms/">{t("fuss.nutzung")}</a> · <a href="/privacy/">{t("fuss.datenschutz")}</a>
        {" · "}
        <a href="/refunds/">{t("fuss.erstattung")}</a> · <a href="/pricing/">{t("fuss.preise")}</a>
        {/* 105-10: otkaz i odustanak bez prijave (worker/src/vertrag.ts) */}
        {" · "}
        <a href="/cancel/">{t("vertrag.link_k")}</a> · <a href="/withdraw/">{t("abo.widerrufen")}</a>
        <FussWerben />
      </span>
    </footer>
  );
}
