AENDERUNGEN = {
"web/lib/server.ts": [
(r'''  heimat_region: string | null; // „DE|BW“
};''', r'''  heimat_region: string | null; // „DE|BW“
  online_zeigen?: boolean; // Sprint 18 (L4): oznaka „online“ za Mitspieler, zadano isključeno
};'''),
(r'''    .select("fahrgast_nr, spitzname, heimat_station, heimat_ort, heimat_region")
    .eq("id", uid)
    .maybeSingle();
  if (error) throw new ServerFehler(error.message, 0);
  return (data as Profil | null) ?? null;''', r'''    .select("fahrgast_nr, spitzname, heimat_station, heimat_ort, heimat_region, online_zeigen")
    .eq("id", uid)
    .maybeSingle();
  if (error) throw new ServerFehler(error.message, 0);
  if (data) onlineMerken(!!(data as Profil).online_zeigen);
  return (data as Profil | null) ?? null;'''),
(r'''  const x = (ex.data ?? {}) as { antworten?: unknown[]; ereignisse?: unknown[]; rechte?: unknown[] };''',
 r'''  const x = (ex.data ?? {}) as { antworten?: unknown[]; ereignisse?: unknown[]; rechte?: unknown[]; freundesligen?: unknown[]; blockiert?: unknown[] };'''),
(r'''    rechte: x.rechte ?? [],
  };
}''', r'''    rechte: x.rechte ?? [],
    freundesligen: x.freundesligen ?? [], // Sprint 18
    blockiert: x.blockiert ?? [],
  };
}'''),
(r'''// poveznica pozivnice (radi lokalno, u kućnoj mreži i online; kasnije ljepše /liga/<kod> preko Workera)''',
 r'''// ---------- Sprint 18: Freundesligen – Mitspieler, blokiranje, online (odluke Kresimira 22. 11. 2026, L2–L5) ----------
export type Mitspieler = {
  user: string;
  name: string;
  gast: boolean;
  heimat_station: string | null;
  heimat_ort: string | null;
  ligen: { id: string; name: string }[]; // zajedničke lige (prazno: blokiran, više nije u mojim ligama)
  blockiert: boolean;
  online: boolean; // samo ako je igrač to uključio i bio aktivan zadnjih 5 minuta
};
export type MeineMitspieler = { online_zeigen: boolean | null; mitspieler: Mitspieler[] };
export const meineMitspieler = () => rpc<MeineMitspieler>("meine_mitspieler");
export const spielerBlockieren = (user: string) => rpc<null>("spieler_blockieren", { p_user: user });
export const spielerEntblocken = (user: string) => rpc<null>("spieler_entblocken", { p_user: user });
// online: igra javlja „tu sam“ samo ako je igrač oznaku uključio (oznaka zapamćena na uređaju – bez nepotrebnih poziva)
const ONLINE_KEY = "wieweit:online";
function onlineMerken(an: boolean) {
  try {
    localStorage.setItem(ONLINE_KEY, an ? "1" : "0");
  } catch {}
}
export async function onlineEinstellen(an: boolean): Promise<boolean> {
  const r = await rpc<boolean | null>("online_einstellen", { p_an: an });
  onlineMerken(!!r);
  return !!r;
}
export function onlineMelden(): void {
  try {
    if (localStorage.getItem(ONLINE_KEY) !== "1") return;
  } catch {
    return;
  }
  rpc<null>("online_melden").catch(() => {});
}

// poveznica pozivnice (radi lokalno, u kućnoj mreži i online; kasnije ljepše /liga/<kod> preko Workera)'''),
],
"web/components/Spiel.tsx": [
(r'''import { SERVER_AKTIV, meinStatus, zusammenfuehren, type AboStatus } from "@/lib/server";''',
 r'''import { SERVER_AKTIV, meinStatus, onlineMelden, zusammenfuehren, type AboStatus } from "@/lib/server";'''),
(r'''export default function Spiel({ startLiga }: { startLiga?: string }) {''', r'''// Sprint 18 (L4): „online“ za Mitspieler – samo ako je igrač uključio; javlja se pri otvaranju, povratku u karticu i svake 4 min
function useOnlineMelden() {
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    const melden = () => {
      if (document.visibilityState === "visible") onlineMelden();
    };
    melden();
    const t = window.setInterval(melden, 4 * 60 * 1000);
    document.addEventListener("visibilitychange", melden);
    return () => {
      window.clearInterval(t);
      document.removeEventListener("visibilitychange", melden);
    };
  }, []);
}

export default function Spiel({ startLiga }: { startLiga?: string }) {
  useOnlineMelden();'''),
],
"web/components/Fahrgast.tsx": [
(r'''        {ok && <p className="konto-ok">{ok}</p>}
        {meldung && <p className="meldung">{meldung}</p>}
      </div>
    </>
  );
}

// ---------- Heimat ----------''', r'''        {ok && <p className="konto-ok">{ok}</p>}
        {meldung && <p className="meldung">{meldung}</p>}
        <OnlineSchalter profil={profil} setProfil={setProfil} />
      </div>
    </>
  );
}

// Sprint 18 (L4, odluka Kresimira 22. 11. 2026): oznaka „online“ samo uz dozvolu igrača, zadano isključeno
function OnlineSchalter({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  async function umschalten(an: boolean) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setProfil({ ...profil, online_zeigen: await onlineEinstellen(an) });
    } catch (e) {
      setMeldung(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <>
      <label className="schalter-zeile">
        <input type="checkbox" checked={!!profil.online_zeigen} disabled={laeuft} onChange={(e) => umschalten(e.target.checked)} />
        <span>Online-Status zeigen</span>
      </label>
      <p className="leise klein">Mitspieler aus deinen Freundesligen sehen dann 🟢, wenn du gerade spielst. Standard: aus.</p>
      {meldung && <p className="meldung">{meldung}</p>}
    </>
  );
}

// ---------- Heimat ----------'''),
(r'''  profilSpeichern,''', r'''  profilSpeichern,
  onlineEinstellen,'''),
],
"web/components/Ligen.tsx": [
(r'''import { useCallback, useEffect, useState } from "react";''', r'''import { Fragment, useCallback, useEffect, useState } from "react";'''),
(r'''  meineLigen,
  profilLaden,''', r'''  meineLigen,
  meineMitspieler,
  profilLaden,
  spielerBlockieren,
  spielerEntblocken,'''),
(r'''  type LigaTabelle,
  type MeineLiga,
  type MeineLigen,
} from "@/lib/server";''', r'''  type LigaTabelle,
  type MeineLiga,
  type MeineLigen,
  type MeineMitspieler,
  type Mitspieler,
} from "@/lib/server";'''),
(r'''      ) : daten ? (
        <LigenListe daten={daten} oeffnen={setOffen} geaendert={laden} />
      ) : null}''', r'''      ) : daten ? (
        <>
          <LigenListe daten={daten} oeffnen={setOffen} geaendert={laden} />
          <MitspielerTeil daten={daten} oeffnen={setOffen} />
        </>
      ) : null}'''),
(r'''// ---------- jedna liga: tablica, pozivnica, uprava ----------''', r'''// ---------- Sprint 18 (L2–L5, odluke Kresimira 22. 11. 2026): „Deine Mitspieler“ ----------
// svi iz mojih Freundesliga bez duplikata (prijatelji = privatne lige); kartica: ime, Heimat, zajedničke lige,
// blokiranje (L3: blokirani ostaje vidljiv u tablici zajedničke lige; duel – Sprint 19); 🟢 samo uz dozvolu (L4); nikad e-pošta
const heimatText = (m: Mitspieler) => m.heimat_ort || (m.heimat_station ? station(m.heimat_station) : "");

function MitspielerTeil({ daten, oeffnen }: { daten: MeineLigen; oeffnen: (id: string) => void }) {
  const [d, setD] = useState<MeineMitspieler | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [offen, setOffen] = useState<string | null>(null);
  const [frage, setFrage] = useState<string | null>(null);
  const laden = useCallback(
    () =>
      meineMitspieler()
        .then((x) => {
          setD(x);
          setFehler(null);
        })
        .catch((e) => setFehler(text(e))),
    []
  );
  useEffect(() => {
    laden();
  }, [laden, daten]);
  if (fehler) return fehler.includes("meine_mitspieler") ? null : <p className="meldung">{fehler}</p>;
  if (!d) return null;
  const aktiv = d.mitspieler.filter((m) => m.ligen.length);
  const nurBlockiert = d.mitspieler.filter((m) => !m.ligen.length);
  async function blockieren(m: Mitspieler, an: boolean) {
    try {
      if (an) await spielerBlockieren(m.user);
      else await spielerEntblocken(m.user);
      setFrage(null);
      await laden();
    } catch (e) {
      setFehler(text(e));
    }
  }
  return (
    <>
      <h3 className="abstand">Deine Mitspieler</h3>
      {aktiv.length ? (
        <ul className="mitspieler-liste">
          {aktiv.map((m) => (
            <li key={m.user}>
              <button className="mitspieler-kopf" onClick={() => setOffen(offen === m.user ? null : m.user)} aria-expanded={offen === m.user}>
                <span>
                  {m.online && <span className="online-punkt" title="gerade online" aria-label="gerade online" />}
                  <b>{m.name}</b>
                  {m.gast && <span className="leise klein"> · Gast</span>}
                  {m.blockiert && <span className="leise klein"> · blockiert</span>}
                </span>
                <span className="leise klein">{m.ligen.length === 1 ? m.ligen[0].name : `${m.ligen.length} gemeinsame Freundesligen`}</span>
              </button>
              {offen === m.user && (
                <div className="mitspieler-karte">
                  {heimatText(m) && <p className="klein">Heimat: {heimatText(m)}</p>}
                  <p className="klein">
                    Gemeinsam in:{" "}
                    {m.ligen.map((l, i) => (
                      <Fragment key={l.id}>
                        {i > 0 && ", "}
                        <button className="link-knopf" onClick={() => oeffnen(l.id)}>
                          {l.name}
                        </button>
                      </Fragment>
                    ))}
                  </p>
                  {m.blockiert ? (
                    <button className="knopf klein" onClick={() => blockieren(m, false)}>
                      Blockierung aufheben
                    </button>
                  ) : frage === m.user ? (
                    <div className="mitspieler-frage">
                      <p className="klein">
                        <b>{m.name}</b> blockieren? {m.name} kann dich dann nicht zum Duell herausfordern und wird dir nie zufällig zugelost. In
                        gemeinsamen Freundesligen bleibt {m.name} in der Tabelle. {m.name} erfährt davon nichts.
                      </p>
                      <div className="zeile">
                        <button className="knopf klein" onClick={() => blockieren(m, true)}>
                          Blockieren
                        </button>
                        <button className="knopf klein" onClick={() => setFrage(null)}>
                          Abbrechen
                        </button>
                      </div>
                    </div>
                  ) : (
                    <button className="knopf klein" onClick={() => setFrage(m.user)}>
                      Blockieren
                    </button>
                  )}
                </div>
              )}
            </li>
          ))}
        </ul>
      ) : (
        <p className="leise klein">Sobald jemand deiner Freundesliga beitritt, erscheint er hier – das sind deine Freunde im Spiel.</p>
      )}
      {nurBlockiert.length > 0 && (
        <>
          <p className="leise klein abstand">Blockiert (nicht mehr in deinen Freundesligen):</p>
          <ul className="mitspieler-liste">
            {nurBlockiert.map((m) => (
              <li key={m.user} className="mitspieler-blockiert">
                <span>{m.name}</span>
                <button className="knopf klein" onClick={() => blockieren(m, false)}>
                  Aufheben
                </button>
              </li>
            ))}
          </ul>
        </>
      )}
      <p className="leise klein">
        {d.online_zeigen ? "Deine Mitspieler sehen 🟢, wenn du gerade spielst." : "Dein Online-Status ist aus."}{" "}
        <button className="link-knopf" onClick={() => fahrgastOeffnen("name")}>
          Ändern
        </button>
      </p>
    </>
  );
}

// ---------- jedna liga: tablica, pozivnica, uprava ----------'''),
],
"web/app/globals.css": [
(r'''.liga-detail h3 { margin: 8px 0; }''', r'''.liga-detail h3 { margin: 8px 0; }
/* Sprint 18: „Deine Mitspieler“ (L2–L5) */
.mitspieler-liste { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 6px; }
.mitspieler-kopf { width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 10px; text-align: left; padding: 10px 12px; min-height: 44px;
  border: 1px solid var(--linie); border-radius: 12px; background: var(--flaeche); color: inherit; font: inherit; cursor: pointer; }
.mitspieler-kopf[aria-expanded="true"] { border-bottom-left-radius: 0; border-bottom-right-radius: 0; }
.mitspieler-karte { border: 1px solid var(--linie); border-top: 0; border-radius: 0 0 12px 12px; padding: 8px 12px 12px; background: var(--flaeche); }
.mitspieler-karte p { margin: 4px 0; }
.mitspieler-frage { margin-top: 6px; }
.mitspieler-blockiert { display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 6px 12px; border: 1px dashed var(--linie); border-radius: 12px; }
.online-punkt { display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: #2fbf71; margin-right: 6px; vertical-align: 1px; }
.schalter-zeile { display: flex; align-items: center; gap: 10px; margin-top: 12px; min-height: 44px; cursor: pointer; }
.schalter-zeile input { width: 20px; height: 20px; }'''),
],
}
