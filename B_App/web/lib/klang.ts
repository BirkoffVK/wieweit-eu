// Sprint 24 – zvuk (odluke Kresimira 23. 11. 2026, A_Doku/AC_Sprint/24_Sprint_Zvuk.md):
// uključen od početka, tih i kratak; gumb 🔊/🔇 u zaglavlju, izbor se pamti; bez glazbe, bez vibracije, bez klizača.
// Zvukovi su datoteke public/klang/<ime>.mp3 (generirane programom, tools/klang_erzeugen.py) – bolja datoteka pod istim
// imenom zamjenjuje zvuk bez promjene koda.
// Web Audio: preglednik pušta zvuk tek nakon prvog dodira/tipke na stranici – tada se AudioContext otključa; poslije se
// zvuk smije pustiti i nakon odgovora servera (async), što s <audio> na iPhoneu ne bi radilo.
const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";
const SCHLUESSEL = "wieweit:klang";
const LAUTSTAERKE = 0.6; // „tiho“ – ostatak regulira mobitel
export const KLANG_EVENT = "wieweit:klang";

export type KlangName =
  | "zu_fuss" | "fahrrad" | "bus" | "auto" | "zug" | "schnellzug" | "flugzeug" | "rakete"
  | "signal" | "ziel" | "radar" | "erfolg"
  | "duell_tick" | "duell_richtig" | "duell_falsch" | "duell_sieg" | "duell_niederlage";
const FAHRZEUGE = new Set(["zu_fuss", "fahrrad", "bus", "auto", "zug", "schnellzug", "flugzeug", "rakete"]);

export function klangAn(): boolean {
  if (typeof window === "undefined") return false;
  try {
    return localStorage.getItem(SCHLUESSEL) !== "aus";
  } catch {
    return true;
  }
}
export function klangSetzen(an: boolean) {
  try {
    localStorage.setItem(SCHLUESSEL, an ? "an" : "aus");
  } catch {}
  if (typeof window !== "undefined") window.dispatchEvent(new Event(KLANG_EVENT));
  if (an) entsperren();
}

let ctx: AudioContext | null = null;
let gain: GainNode | null = null;
const puffer = new Map<string, Promise<AudioBuffer | null>>();

function entsperren() {
  if (typeof window === "undefined") return;
  try {
    if (!ctx) {
      const AC = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
      if (!AC) return;
      ctx = new AC();
      gain = ctx.createGain();
      gain.gain.value = LAUTSTAERKE;
      gain.connect(ctx.destination);
    }
    if (ctx.state === "suspended") void ctx.resume();
  } catch {
    ctx = null;
  }
}

// prvi dodir / tipka na stranici otključava zvuk (samo jednom se registrira)
if (typeof window !== "undefined") {
  const einmal = () => {
    entsperren();
    if (ctx && ctx.state === "running") {
      window.removeEventListener("pointerdown", einmal, true);
      window.removeEventListener("keydown", einmal, true);
    }
  };
  window.addEventListener("pointerdown", einmal, true);
  window.addEventListener("keydown", einmal, true);
}

function laden(name: string): Promise<AudioBuffer | null> {
  if (!ctx) return Promise.resolve(null);
  if (!puffer.has(name)) {
    const c = ctx;
    puffer.set(
      name,
      fetch(`${BASIS}/klang/${name}.mp3`)
        .then((r) => (r.ok ? r.arrayBuffer() : Promise.reject(new Error(String(r.status)))))
        .then((b) => new Promise<AudioBuffer>((ok, fehler) => c.decodeAudioData(b, ok, fehler)))
        .catch(() => {
          puffer.delete(name);
          return null;
        })
    );
  }
  return puffer.get(name)!;
}

// zvukovi koji će uskoro trebati (npr. vozila prije vožnje) – bez čekanja
export function klangVorladen(namen: KlangName[]) {
  if (!ctx || !klangAn()) return;
  for (const n of namen) void laden(n);
}

export function klang(name: KlangName) {
  if (!klangAn()) return;
  entsperren();
  if (!ctx || !gain) return;
  const c = ctx, g = gain;
  void laden(name).then((b) => {
    if (!b || !klangAn() || c.state !== "running") return;
    try {
      const s = c.createBufferSource();
      s.buffer = b;
      s.connect(g);
      s.start();
    } catch {}
  });
}

// zvuk vozila (točan odgovor) ili „Signalstörung“ (nema pogotka)
export function fahrzeugKlang(fahrzeugId: string | null | undefined) {
  klang(fahrzeugId && FAHRZEUGE.has(fahrzeugId) ? (fahrzeugId as KlangName) : "signal");
}
