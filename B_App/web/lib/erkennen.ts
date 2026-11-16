// Prepoznavanje odgovora. Pravila: B_App/CLAUDE.md (normalizacija, lekcije iz Dokle?).
import type { Frage } from "./typen";

export function normalisieren(s: string): string {
  let t = s.toLowerCase().trim();
  t = t.replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
  t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’()[\]{}&*]/g, " "); // + i # ostaju (C, C++, C#)
  t = t.replace(/\s+/g, " ").trim();
  t = t.replace(/^(der|die|das|den) /, "");
  return t;
}

export function levenshtein(a: string, b: string, max = 2): number {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i];
    let zeileMin = i;
    for (let j = 1; j <= b.length; j++) {
      const v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      cur.push(v);
      if (v < zeileMin) zeileMin = v;
    }
    if (zeileMin > max) return max + 1;
    prev = cur;
  }
  return prev[b.length];
}

export type Index = { schluessel: Map<string, number[]> };

export function indexBauen(frage: Frage): Index {
  const schluessel = new Map<string, number[]>();
  frage.antworten.forEach((a, i) => {
    for (const roh of [a.n, ...a.a]) {
      const k = normalisieren(roh);
      if (!k) continue;
      const liste = schluessel.get(k) || [];
      if (!liste.includes(i)) liste.push(i);
      schluessel.set(k, liste);
    }
  });
  return { schluessel };
}

export type Erkennung =
  | { typ: "treffer"; idx: number }
  | { typ: "mehrdeutig"; idxs: number[] }
  | { typ: "vorschlag"; idx: number }
  | { typ: "nichts" };

// antworten su sortirani po rijetkosti (najčešći prvi), pa manji indeks = češći odgovor
export function erkennen(eingabe: string, index: Index): Erkennung {
  const k = normalisieren(eingabe);
  if (!k) return { typ: "nichts" };

  const exakt = index.schluessel.get(k);
  if (exakt) return exakt.length === 1 ? { typ: "treffer", idx: exakt[0] } : { typ: "mehrdeutig", idxs: exakt };

  // tipfeler: samo za duže unose
  if (k.length >= 6) {
    const max = k.length >= 10 ? 2 : 1;
    let best: { idx: number; d: number } | null = null;
    for (const [s, idxs] of index.schluessel) {
      if (s.length < 5) continue; // kratice nikad
      const d = levenshtein(k, s, max);
      if (d <= max && (!best || d < best.d || (d === best.d && idxs[0] < best.idx))) best = { idx: idxs[0], d };
    }
    if (best) return { typ: "vorschlag", idx: best.idx };
  }

  // jedna riječ koja je dio višedijelnog naziva → najčešći takav odgovor
  if (!k.includes(" ") && k.length >= 4) {
    let kandidat = -1;
    for (const [s, idxs] of index.schluessel) {
      if (!s.includes(" ")) continue;
      if (s.split(" ").includes(k)) {
        const i = Math.min(...idxs);
        if (kandidat < 0 || i < kandidat) kandidat = i;
      }
    }
    if (kandidat >= 0) return { typ: "vorschlag", idx: kandidat };
  }

  return { typ: "nichts" };
}
