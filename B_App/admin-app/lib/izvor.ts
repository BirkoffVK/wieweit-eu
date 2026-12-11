// Sprint 79-05 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt): prijevod / prilagodba novog izvora pitanja (Vožnja) u čarobnjaku.
// Isti postupak kao _tmp/voznja_varijante (de-AT, de-CH) i _tmp/voznja_rs_ba (sr-RS, bs-BA): paket pitanja s odgovorima → prompt →
// KI vraća samo razlike (T tekst, R novi naziv, A alias, N novi odgovor, X ne vrijedi) ili, za udaljeni jezik, prijevod svega → provjera → upis.
import type { Pruefung, Zeile } from "./uebersetzung";

export type IzvorPaket = { sprache: string; ostalo: number; fragen: { code: string; frage: string; geltung: string | null; antworten: { nr: string; name: string; aliase: string[] }[] }[] };
export type Nacin = "razlike" | "prijevod";
export type Stavka = {
  code: string;
  t?: string;
  sve?: { nr: string; name: string; aliase: string[] }[];
  r?: { nr: string; name: string }[];
  a?: { nr: string; aliase: string[] }[];
  n?: { name: string; aliase: string[]; razina: number }[];
  x?: string[];
};

const BLISKI = [["hr", "sr", "bs"], ["cs", "sk"], ["da", "nb", "sv"]];
/** Isti ili bliski jezik → samo razlike; inače prijevod svega. */
export const zadaniNacin = (izvor: string, polazni: string): Nacin =>
  izvor.slice(0, 2) === polazni.slice(0, 2) || BLISKI.some((g) => g.includes(izvor.slice(0, 2)) && g.includes(polazni.slice(0, 2))) ? "razlike" : "prijevod";

const aliasi = (s?: string) => (s ?? "").split(";").map((x) => x.trim()).filter(Boolean);
const blok = (f: IzvorPaket["fragen"][number], mitPreformulirati: boolean) =>
  [
    `Q\t${f.code}\t${f.frage}${mitPreformulirati && f.geltung ? `\t[${f.geltung}]` : ""}`,
    ...f.antworten.map((a) => `${a.nr}\t${a.name}${a.aliase.length ? `\t${a.aliase.join("; ")}` : ""}`),
  ].join("\n");

/** zielTxt npr. „Serbian (sr-RS, Serbia), Latin script“; vonTxt npr. „Croatian (hr-HR, Croatia)“. */
export function izvorPrompt(nacin: Nacin, zielTxt: string, vonTxt: string, d: IzvorPaket): { text: string; codes: string[] } {
  const zajedno = [
    "You adapt a quiz game for a new group of players. The player gets a question („Name a vegetable.“) and types an answer; the input is compared with the list of answers (name + aliases).",
    `The list was made for players of: ${vonTxt}. NEW PLAYERS: ${zielTxt}.`,
    "Spelling variants (umlauts, ß/ss, upper/lower case, typos, missing diacritics) are already recognised by the game – never add aliases that differ only in that.",
  ];
  const text =
    nacin === "razlike"
      ? [
          ...zajedno,
          "TASK: Complete the list for the new players. Do not translate what is already right, do not delete anything.",
          "YOU MAY PROPOSE:",
          "R – new name: the answer is written differently in the new players’ language or standard (other word, other spelling of a foreign name). The old name automatically stays as an alias.",
          "A – alias: another name for the SAME thing that new players would really type and that is missing (regional standard words, not dialect).",
          "N – new answer: only if correct, short, well known to the new players and missing under any name (local dishes, brands, places, people when the question asks for it). At most 5 per question, rather fewer, never invented. Add a level 1–5 (1 = everybody knows it, 5 = rare).",
          "T – question text: only if the question is tied to the old players’ country (marked with [laender:…] or „in Germany“, „outside Croatia“ …). Same meaning and difficulty for the new players’ country; existing answers must stay valid.",
          "X – exclude an answer that is no longer valid because of the new question text. Rare. Never only because something is foreign – foreign things known to the new players stay.",
          "INPUT: per question a line Q<TAB>code<TAB>question (maybe <TAB>[laender:…]), then one line per answer: number<TAB>name<TAB>alias1; alias2.",
          "OUTPUT – for EVERY question exactly one of:",
          "= code   (nothing to change – the most common case)",
          "or a block:",
          "Q<TAB>code",
          "T<TAB>new question text",
          "R<TAB>number<TAB>new name",
          "A<TAB>number<TAB>new alias; other new alias",
          "N<TAB>name<TAB>alias; alias<TAB>level",
          "X<TAB>number<TAB>short reason",
          "Only the lines needed (T at most once). In A only NEW aliases. Number = number from the input (e.g. 003).",
          "No introduction, no comments, no markdown. Every code from the input exactly once.",
          "",
          "INPUT:",
          ...d.fragen.map((f) => blok(f, true)),
        ].join("\n")
      : [
          ...zajedno,
          "TASK: Translate every question and every answer into the new players’ language.",
          "RULES:",
          "1. Question: same meaning and difficulty; if it is tied to the old players’ country (marked with [laender:…] or „in Germany“ …), make it about the new players’ country so that the answers stay valid.",
          "2. Answers: the name as a native speaker of the new language writes it (usual name in that language; if there is none, keep the original). Brand names stay. Aliases: other names in the new language that players would really type.",
          "3. Output EVERY answer number of every question.",
          "INPUT: per question a line Q<TAB>code<TAB>question (maybe <TAB>[laender:…]), then one line per answer: number<TAB>name<TAB>alias1; alias2.",
          "OUTPUT: the same structure, translated – Q<TAB>code<TAB>question, then number<TAB>name<TAB>alias1; alias2 for every answer. If you are not sure about a question, put ? at the end of its Q line.",
          "No introduction, no comments, no markdown.",
          "",
          "INPUT:",
          ...d.fragen.map((f) => blok(f, true)),
        ].join("\n");
  return { text, codes: d.fragen.map((f) => f.code) };
}

/** Provjera odgovora KI-ja → Pruefung (Zeile.daten = Stavka). */
export function izvorPruefen(nacin: Nacin, antwort: string, d: IzvorPaket): Pruefung {
  const po = new Map(d.fragen.map((f) => [f.code, f]));
  const p: Pruefung = { gut: [], unsicher: [], fehlen: [], fremd: [], doppelt: [], leer: [], ungueltig: [] };
  const gotove = new Map<string, { s: Stavka; unsicher: boolean; krivo: boolean }>();
  let cur: { s: Stavka; unsicher: boolean; krivo: boolean } | null = null;
  const novi = (code: string) => {
    if (!po.has(code)) {
      p.fremd.push(code.slice(0, 40));
      return null;
    }
    if (gotove.has(code)) {
      p.doppelt.push(code);
      return null;
    }
    const x = { s: { code } as Stavka, unsicher: false, krivo: false };
    gotove.set(code, x);
    return x;
  };
  const ima = (nr: string) => !!cur && !!po.get(cur.s.code)?.antworten.some((a) => a.nr === nr);
  for (const roh of antwort.split(/\r?\n/)) {
    const z = roh.trim();
    if (!z || z.startsWith("```")) continue;
    const s = z.split("\t").map((x) => x.trim());
    if (/^=/.test(z)) {
      novi(z.replace(/^=\s*/, "").split(/\s/)[0]);
      cur = null;
      continue;
    }
    if (s[0] === "Q") {
      cur = novi(s[1] ?? "");
      if (cur && nacin === "prijevod") {
        const unsicher = s[s.length - 1] === "?";
        const t = (unsicher ? s.slice(2, -1) : s.slice(2)).join(" ").trim();
        if (t) cur.s.t = t;
        cur.unsicher = unsicher;
      }
      continue;
    }
    if (!cur) continue;
    if (nacin === "razlike") {
      if (s[0] === "T" && s[1]) cur.s.t = s[1];
      else if (s[0] === "R" && ima(s[1]) && s[2]) (cur.s.r ??= []).push({ nr: s[1], name: s[2] });
      else if (s[0] === "A" && ima(s[1]) && aliasi(s[2]).length) (cur.s.a ??= []).push({ nr: s[1], aliase: aliasi(s[2]) });
      else if (s[0] === "N" && s[1]) (cur.s.n ??= []).push({ name: s[1], aliase: aliasi(s[2]), razina: Math.min(5, Math.max(1, Number(s[3]) || 3)) });
      else if (s[0] === "X" && ima(s[1])) (cur.s.x ??= []).push(s[1]);
      else cur.krivo = true;
    } else if (ima(s[0]) && s[1]) (cur.s.sve ??= []).push({ nr: s[0], name: s[1], aliase: aliasi(s[2]) });
    else cur.krivo = true;
  }
  for (const [code, x] of gotove) {
    if (nacin === "prijevod" && (!x.s.t || (x.s.sve?.length ?? 0) < (po.get(code)?.antworten.length ?? 0))) x.unsicher = true; // nedostaje dio
    if (x.krivo) p.ungueltig.push(code);
    const n = (x.s.r?.length ?? 0) + (x.s.a?.length ?? 0) + (x.s.n?.length ?? 0) + (x.s.x?.length ?? 0) + (x.s.sve?.length ?? 0);
    const text = [x.s.t ? `T: ${x.s.t}` : "", nacin === "razlike" ? (n ? `R ${x.s.r?.length ?? 0} · A ${x.s.a?.length ?? 0} · N ${x.s.n?.length ?? 0} · X ${x.s.x?.length ?? 0}` : "=") : `${x.s.sve?.length ?? 0} / ${po.get(code)?.antworten.length ?? 0}`]
      .filter(Boolean)
      .join(" · ");
    const zeile: Zeile = { code, text, unsicher: x.unsicher, daten: x.s };
    (x.unsicher ? p.unsicher : p.gut).push(zeile);
  }
  p.fehlen = d.fragen.map((f) => f.code).filter((c) => !gotove.has(c));
  return p;
}
