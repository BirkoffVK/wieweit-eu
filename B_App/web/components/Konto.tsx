"use client";
// Račun igrača (Sprint 02, odluka 17. 11. 2026): prijava samo e-poštom, 6-znamenkastim kodom (bez lozinke).
// Bez prijave igra se anonimno na ovom uređaju; s računom su službene vožnje na svim uređajima.
import { useEffect, useState } from "react";
import { SERVER_AKTIV, abmelden, codeBestaetigen, codeSenden, kontoLaden, type CodeArt, type Konto } from "@/lib/server";

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

// Obavijest nakon prijave na postojeći račun (18. 11. 2026, odluka Kresimira): stranica se osvježi odmah,
// a poruka ostaje u prozoru dok je igrač ne zatvori (OK) – ne nestaje sama. Sprema se u sessionStorage prije
// osvježavanja; isto i kad spajanje dovrši Spiel.tsx pri otvaranju igre.
const HINWEIS_KEY = "wieweit-konto-hinweis";

export function anmeldeHinweis(r: { verschoben: number; nicht_offiziell: number } | null): string {
  const basis =
    r && r.verschoben > 0
      ? "Angemeldet ✓ Deine Fahrten von diesem Gerät wurden übernommen."
      : "Angemeldet ✓ Deine offiziellen Fahrten sind jetzt auf allen Geräten gespeichert.";
  const n = r?.nicht_offiziell ?? 0;
  if (!n) return basis;
  return `${basis} ${n} ${n === 1 ? "Fahrt gilt" : "Fahrten gelten"} jetzt als „nicht offiziell“, weil du am selben Tag schon früher gefahren bist.`;
}

export function hinweisMerken(text: string) {
  try {
    sessionStorage.setItem(HINWEIS_KEY, text);
  } catch {}
}

// Ikona računa u zaglavlju (18. 11. 2026, odluka Kresimira): siva = anonimno, zelena kvačica = prijavljen.
// Dodir otvara „Fahrgast“ (02e: ime, Heimat, bilanca, prijava/odjava, podaci) – preko događaja, jer zaglavlje
// ne zna za navigaciju (Spiel.tsx sluša).
export const ANSICHT_EVENT = "wieweit:ansicht";

export function KontoKnopf() {
  const [konto, setKonto] = useState<Konto | null>(null);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    kontoLaden()
      .then(setKonto)
      .catch(() => setKonto(null));
  }, []);
  if (!SERVER_AKTIV || !konto) return null;
  const an = !konto.anonym;
  const titel = an ? `Angemeldet als ${konto.email}` : "Nicht angemeldet – Fahrten auf allen Geräten sichern";
  return (
    <button
      className={`thema konto-knopf${an ? " an" : ""}`}
      title={titel}
      aria-label={titel}
      onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }))}
    >
      <span className="konto-figur" aria-hidden>
        👤
      </span>
      {an && (
        <span className="konto-haken" aria-hidden>
          ✓
        </span>
      )}
    </button>
  );
}

export function KontoHinweis() {
  const [text, setText] = useState<string | null>(null);
  useEffect(() => {
    try {
      setText(sessionStorage.getItem(HINWEIS_KEY));
    } catch {}
  }, []);
  if (!text) return null;
  function schliessen() {
    try {
      sessionStorage.removeItem(HINWEIS_KEY);
    } catch {}
    setText(null);
  }
  return (
    <div className="konto-hinweis-hg" role="dialog" aria-modal="true" onClick={schliessen}>
      <div className="konto-hinweis" onClick={(e) => e.stopPropagation()}>
        <p className="konto-ok">{text}</p>
        <button className="knopf haupt" onClick={schliessen} autoFocus>
          OK
        </button>
      </div>
    </div>
  );
}

export function KontoBox({ kompakt = false }: { kompakt?: boolean }) {
  const [konto, setKonto] = useState<Konto | null>(null);
  const [offen, setOffen] = useState(!kompakt);
  const [email, setEmail] = useState("");
  const [code, setCode] = useState("");
  const [art, setArt] = useState<CodeArt | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [fertig, setFertig] = useState<string | null>(null);

  useEffect(() => {
    if (!SERVER_AKTIV) return;
    kontoLaden()
      .then(setKonto)
      .catch(() => setKonto(null));
  }, []);

  if (!SERVER_AKTIV || !konto) return null;

  async function senden(ev?: React.FormEvent) {
    ev?.preventDefault();
    const e = email.trim().toLowerCase();
    if (!EMAIL.test(e)) return setMeldung("Bitte eine gültige E-Mail-Adresse eingeben.");
    setLaeuft(true);
    setMeldung(null);
    try {
      setArt(await codeSenden(e));
      setEmail(e);
      setCode("");
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  async function bestaetigen(ev: React.FormEvent) {
    ev.preventDefault();
    if (!art || !/^\d{6,10}$/.test(code.replace(/\s/g, ""))) return setMeldung("Bitte den Code aus der E-Mail eingeben.");
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await codeBestaetigen(email, code, art);
      if (art === "verbinden") {
        // isti igrač, sada s e-poštom: povijest je već tu
        setKonto({ anonym: false, email });
        setFertig("Gespeichert ✓ Deine Fahrten sind jetzt mit deiner E-Mail verbunden.");
      } else {
        // poruka se pokaže nakon osvježavanja (KontoHinweis) i ostaje do OK; igra učitava službene vožnje računa
        hinweisMerken(anmeldeHinweis(r));
        window.location.reload();
      }
      setArt(null);
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  if (!konto.anonym)
    return (
      <div className="konto-box">
        {fertig && <p className="konto-ok">{fertig}</p>}
        <p>
          Angemeldet als <b>{konto.email}</b>. Deine offiziellen Fahrten sind auf allen Geräten gespeichert.
        </p>
        <button
          className="knopf"
          onClick={async () => {
            await abmelden();
            window.location.reload();
          }}
        >
          Abmelden
        </button>
      </div>
    );

  if (!offen)
    return (
      <div className="konto-box kompakt">
        <span>📱 Deine Fahrten auf allen Geräten – mit deiner E-Mail, ohne Passwort.</span>
        <button className="knopf" onClick={() => setOffen(true)}>
          Fahrten sichern
        </button>
      </div>
    );

  return (
    <div className="konto-box">
      {fertig && <p className="konto-ok">{fertig}</p>}
      {!fertig && (
        <p className="leise klein">
          Ohne Anmeldung spielst du anonym auf diesem Gerät. Mit deiner E-Mail siehst du deine Fahrten auf allen Geräten. Wir schicken dir einen
          Code – kein Passwort, kein Newsletter.
        </p>
      )}
      {!art && !fertig && (
        <form className="eingabe" onSubmit={senden}>
          <input
            type="email"
            value={email}
            onChange={(e) => {
              setEmail(e.target.value);
              setMeldung(null);
            }}
            placeholder="deine@email.de"
            autoComplete="email"
            inputMode="email"
          />
          <button className="knopf haupt" disabled={laeuft || !email.trim()}>
            {laeuft ? "…" : "Code senden"}
          </button>
        </form>
      )}
      {art && (
        <>
          <p>
            Wir haben dir einen Code an <b>{email}</b> geschickt. Schau auch im Spam-Ordner nach.
          </p>
          <form className="eingabe" onSubmit={bestaetigen}>
            <input
              value={code}
              onChange={(e) => {
                setCode(e.target.value);
                setMeldung(null);
              }}
              placeholder="123456"
              inputMode="numeric"
              autoComplete="one-time-code"
              maxLength={12}
            />
            <button className="knopf haupt" disabled={laeuft || !code.trim()}>
              {laeuft ? "…" : "Bestätigen"}
            </button>
          </form>
          <div className="zeile konto-links">
            <button className="knopf" type="button" disabled={laeuft} onClick={() => senden()}>
              Neuen Code senden
            </button>
            <button
              className="knopf"
              type="button"
              disabled={laeuft}
              onClick={() => {
                setArt(null);
                setCode("");
              }}
            >
              Andere E-Mail
            </button>
          </div>
        </>
      )}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}
