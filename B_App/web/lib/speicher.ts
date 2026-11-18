// Spremanje dnevnih rezultata u pregledniku (prototip; kasnije profil na serveru).
// Ključ: wieweit:de:ergebnisse → { "tag-N": TagesErgebnis }
export type Teilwertung = { km2: number; moeglich: number; proz: number; endstation: string; radar?: boolean };

export type TagesErgebnis = {
  tag: number;
  datum: string; // lokalni datum igranja, YYYY-MM-DD
  von: string;
  nach: string;
  hin: Teilwertung;
  rueck: (Teilwertung & { meister: boolean }) | null;
  km2: number; // Hin + Rück
  moeglich: number;
  proz: number; // km2 / moeglich
  felder: string[]; // sva osvojena polja dana (Hin + Rück)
};

const KEY = "wieweit:de:ergebnisse";

export function ergebnisseLaden(): Record<string, TagesErgebnis> {
  try {
    const roh = localStorage.getItem(KEY);
    return roh ? (JSON.parse(roh) as Record<string, TagesErgebnis>) : {};
  } catch {
    return {};
  }
}

export function ergebnisSpeichern(e: TagesErgebnis) {
  try {
    const alle = ergebnisseLaden();
    alle[`tag-${e.tag}`] = e;
    localStorage.setItem(KEY, JSON.stringify(alle));
  } catch {}
}

export function ergebnisLoeschen(tag: number) {
  try {
    const alle = ergebnisseLaden();
    delete alle[`tag-${tag}`];
    localStorage.setItem(KEY, JSON.stringify(alle));
  } catch {}
}

export function heuteDatum(): string {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
