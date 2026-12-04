// Sprint 63-06 / 63-06c (odluke Kresimira 4./5. 12. 2026): zajednička logika prijevoda – prompt (jezično neutralan, isti za svaki model)
// i provjera odgovora po šiframa. Koriste je Übersetzung › Einzeln (kopiranje u chat) i Übersetzung › Batch (izvoz / povrat datoteka).
// Pravila prompta: A_Doku/AC_Sprint/63_Sprint_Jedinstvene_sifre_sadrzaja.md › „Pravila prompta za prijevod“.
// 63-06d: Lernen (vlastiti paket W/S/F prema pilotu es-ES – content/lernen/PROMPT_prijevod_jezika.md) – lernPromptBauen / lernPruefen.
export type Art = "katalog_antwort" | "katalog_frage" | "duell" | "lernen";
type Texte = Record<string, string>;
type KatAntwortGruppe = { code: string; frage: Texte | null; antworten: { code: string; texte: Texte | null }[] };
type KatFrage = { code: string; texte: Record<string, { frage: string; grenzen: string | null }> | null };
type DuellFrage = { code: string; typ: string; texte: Texte | null; optionen: { code: string; richtig: boolean; texte: Record<string, { text: string; erklaerung: string | null }> | null }[] };
export type Stand = Record<Art, { gesamt: number; fertig: number }>;
export type Zeile = { code: string; text: string; erklaerung?: string; unsicher: boolean; lern?: LernZeile };
export type Pruefung = { gut: Zeile[]; unsicher: Zeile[]; fehlen: string[]; fremd: string[]; doppelt: string[]; leer: string[]; ungueltig: string[] };

export const ARTEN: Art[] = ["katalog_antwort", "katalog_frage", "duell"]; // Einzeln (kopiranje)
export const BATCH_ARTEN: Art[] = [...ARTEN, "lernen"];
const QUELLEN = ["de", "hr", "en"]; // master (Kresimir 5. 12.): de + hr + en, koji postoje
export const ZIELE = ["hr-HR", "en-GB", "es-ES", "fr-FR", "it-IT", "pl-PL", "nl-NL", "pt-PT", "cs-CZ", "sk-SK", "sl-SI", "sr-RS", "bs-BA", "hu-HU", "ro-RO", "bg-BG", "el-GR", "tr-TR", "uk-UA", "sv-SE", "da-DK", "nb-NO", "fi-FI"];
export const PAKET: Record<Art, number> = { katalog_antwort: 200, katalog_frage: 80, duell: 30, lernen: 30 };
export const SPEICHER = "wieweit-admin:uebersetzen-ziel";

const englisch = (code: string, typ: "language" | "region") => {
  try {
    return new Intl.DisplayNames(["en"], { type: typ }).of(code) ?? code;
  } catch {
    return code;
  }
};
export const zielName = (ziel: string) => `${englisch(ziel.slice(0, 2), "language")} (${ziel}, ${englisch(ziel.slice(3), "region")})`;
const quellName: Record<string, string> = { de: "German (master)", hr: "Croatian", en: "English" };
// izvorni tekstovi jedne stavke: "de: … | hr: … | en: …" (samo koji postoje, bez ciljnog jezika);
// samo jedan izvorni jezik u paketu → bez oznake jezika (manje tokena)
const quellText = (x: Texte | null | undefined, ziel: string, mitSprache = true) =>
  QUELLEN.filter((s) => s !== ziel && x?.[s])
    .map((s) => (mitSprache ? `${s}: ${x![s]}` : x![s]))
    .join(" | ");

// ---------- prompt (jezično neutralan; upute na engleskom) ----------
export function promptBauen(art: Art, ziel: string, daten: unknown[]): { text: string; codes: string[] } {
  const z = ziel.slice(0, 2);
  const codes: string[] = [];
  const genutzt = new Set<string>();
  const merk = (x: Texte | null | undefined) => QUELLEN.forEach((s) => s !== z && x?.[s] && genutzt.add(s));
  // koliko izvornih jezika paket ima (jedan → bez oznake jezika u retcima)
  const sviTexte: (Texte | null | undefined)[] =
    art === "katalog_antwort"
      ? (daten as KatAntwortGruppe[]).flatMap((g) => [g.frage, ...g.antworten.map((a) => a.texte)])
      : art === "katalog_frage"
        ? (daten as KatFrage[]).map((f) => Object.fromEntries(Object.keys(f.texte ?? {}).map((s) => [s, "x"])))
        : (daten as DuellFrage[]).map((f) => f.texte);
  const mehr = new Set(sviTexte.flatMap((x) => QUELLEN.filter((s) => s !== z && x?.[s]))).size > 1;
  const qt = (x: Texte | null | undefined) => quellText(x, z, mehr);
  const zeilen: string[] = [];
  if (art === "katalog_antwort") {
    for (const g of daten as KatAntwortGruppe[]) {
      merk(g.frage);
      zeilen.push(`## QUESTION ${g.code} | ${qt(g.frage)}`);
      for (const a of g.antworten) {
        merk(a.texte);
        codes.push(a.code);
        zeilen.push(`${a.code} | ${qt(a.texte)}`);
      }
    }
  } else if (art === "katalog_frage") {
    for (const f of daten as KatFrage[]) {
      const flach: Texte = {};
      for (const [s, v] of Object.entries(f.texte ?? {})) flach[s] = v.grenzen ? `${v.frage} [boundaries: ${v.grenzen}]` : v.frage;
      merk(flach);
      codes.push(f.code);
      zeilen.push(`${f.code} | ${qt(flach)}`);
    }
  } else {
    for (const f of daten as DuellFrage[]) {
      merk(f.texte);
      codes.push(f.code);
      zeilen.push(`## ${f.code} (${f.typ === "nicht_dazu" ? "which one does NOT belong" : "which one is correct"}) | ${qt(f.texte)}`);
      for (const o of f.optionen) {
        const flach: Texte = {};
        for (const [s, v] of Object.entries(o.texte ?? {})) flach[s] = v.erklaerung ? `${v.text} — ${v.erklaerung}` : v.text;
        merk(flach);
        codes.push(o.code);
        zeilen.push(`${o.code} ${o.richtig ? "[correct]" : "[wrong]"} | ${qt(flach)}`);
      }
    }
  }
  const quellen = QUELLEN.filter((s) => genutzt.has(s)).map((s) => quellName[s]);
  const aufgabe: Record<Exclude<Art, "lernen">, string> = {
    katalog_antwort: "Translate each answer (a name or term that players type as an answer to the question above it).",
    katalog_frage: "Translate each quiz question and, if given, its boundaries.",
    duell: "Translate each multiple-choice question, its four answers and the explanation of each answer.",
  };
  const format: Record<Exclude<Art, "lernen">, string> = {
    katalog_antwort: "<code><TAB><translation><TAB><? or empty>",
    katalog_frage: "<code><TAB><question><TAB><boundaries or empty><TAB><? or empty>",
    duell: "question line: <code><TAB><question><TAB><TAB><? or empty>\nanswer line:   <code><TAB><answer><TAB><explanation><TAB><? or empty>",
  };
  const regeln = [
    "1. Translate only: same meaning, nothing added, nothing omitted. No alternatives, no comments.",
    "2. Names: write them as a native speaker of the target language would write them (the usual name in that language; if there is none, keep the original). Do not translate brand names.",
    "3. Text in parentheses after a name is a clarification: keep the name, translate the clarification.",
    "4. Output EVERY code, also when the translation is identical to the source.",
    "5. If you are not sure, still give your best translation and put ? in the last column.",
    ...(art === "duell"
      ? ["6. The answer marked [correct] must stay correct, the others clearly wrong. The question must not reveal the answer. Do not translate the markers [correct]/[wrong]."]
      : []),
  ];
  const text = [
    "You translate content of a quiz game.",
    quellen.length > 1 ? `SOURCE: ${quellen.join(", ")} – the same content in each language; use all of them to understand the exact meaning.` : `SOURCE: ${quellen[0] ?? "German (master)"}`,
    `TARGET: ${zielName(ziel)}`,
    `TASK: ${aufgabe[art as Exclude<Art, "lernen">]}`,
    "RULES:",
    ...regeln,
    "OUTPUT: only TAB-separated lines, one per code, in the input order, no header, nothing else:",
    format[art as Exclude<Art, "lernen">],
    "",
    "INPUT:",
    ...zeilen,
  ].join("\n");
  return { text, codes };
}

// ---------- provjera odgovora KI-ja ----------
export function pruefen(art: Art, antwort: string, codes: string[]): Pruefung {
  const erwartet = new Set(codes);
  const gesehen = new Set<string>();
  const p: Pruefung = { gut: [], unsicher: [], fehlen: [], fremd: [], doppelt: [], leer: [], ungueltig: [] };
  for (const roh of antwort.split(/\r?\n/)) {
    const zeile = roh.replace(/^\s+|\s+$/g, "");
    if (!zeile || zeile.startsWith("```")) continue;
    const s = zeile.split("\t").map((x) => x.trim());
    const code = s[0];
    if (!erwartet.has(code)) {
      p.fremd.push(code.slice(0, 40));
      continue;
    }
    if (gesehen.has(code)) {
      p.doppelt.push(code);
      continue;
    }
    gesehen.add(code);
    const unsicher = s[s.length - 1] === "?";
    const felder = unsicher ? s.slice(1, -1) : s.slice(1);
    const text = (felder[0] ?? "").trim();
    if (!text) {
      p.leer.push(code);
      continue;
    }
    const z: Zeile = { code, text, unsicher, ...(art !== "katalog_antwort" && felder[1] ? { erklaerung: felder[1] } : {}) };
    (unsicher ? p.unsicher : p.gut).push(z);
  }
  p.fehlen = codes.filter((c) => !gesehen.has(c));
  return p;
}



// ---------- Lernen (63-06d): paket W / S / F, pravila pilota es-ES (content/lernen/PROMPT_prijevod_jezika.md) ----------
type LernSatz = { id: string; texte: Record<string, { satz: string; ablenker: string | null }> };
type LernBegriff = { kod: string; vrsta: string; meaning: string | null; woerter: Texte | null; saetze: LernSatz[]; frage: { id: string; ablenker: string[]; texte: Texte | null } | null };
export type LernPaket = { begriffe: LernBegriff[]; lex: { kod: string; vrsta: string; woerter: Texte | null }[] };
// za provjeru pri povratu (sprema se u manifest): šifre leksikona, njemački ometači po rečenici, pojam po opisu
export type LernPruef = { lex: string[]; saetze: Record<string, { kod: string; ablenker: string[] }>; fragen: Record<string, string> };
export type LernZeile =
  | { typ: "W"; kod: string; anzeige: string; lema: string; falsch: string[] }
  | { typ: "S"; satz_id: string; kod: string; satz: string; loesung: string; ablenker: { kod: string; form: string }[] }
  | { typ: "F"; frage_id: string; text: string };

const VRSTA: Record<string, string> = { imenica: "noun", glagol: "verb", pridjev: "adjective", prilog: "adverb", broj: "numeral", zamjenica: "pronoun", prijedlog: "preposition", veznik: "conjunction", cestica: "particle", uzvik: "interjection", izraz: "phrase" };
const vrstaEn = (v: string) => VRSTA[v] ?? v;
const ablCodes = (x: string | null | undefined) => (x ?? "").split("|").map((t) => t.split(":")[0].trim()).filter(Boolean);

// prompt (šifre: W:<kod>, S:<satz_id>, F:<frage_id>)
export function lernPromptBauen(ziel: string, d: LernPaket): { text: string; codes: string[]; pruef: LernPruef } {
  const qs = QUELLEN.filter((s) => s !== ziel.slice(0, 2));
  const codes: string[] = [];
  const pruef: LernPruef = { lex: d.lex.map((l) => l.kod), saetze: {}, fragen: {} };
  const woerter = (w: Texte | null) => qs.filter((s) => w?.[s]).map((s) => `${s}: ${w![s]}`).join(" | ");
  const zeilen: string[] = [];
  for (const b of d.begriffe) {
    codes.push(`W:${b.kod}`);
    zeilen.push(`### ${b.kod} | ${vrstaEn(b.vrsta)}${b.meaning ? ` | ${b.meaning}` : ""}`, `W ${woerter(b.woerter)}`);
    for (const s of b.saetze) {
      if (!s.texte.de) continue;
      codes.push(`S:${s.id}`);
      pruef.saetze[s.id] = { kod: b.kod, ablenker: ablCodes(s.texte.de.ablenker) };
      for (const q of qs) if (s.texte[q]) zeilen.push(`S ${s.id} ${q}: ${s.texte[q].satz} | ${s.texte[q].ablenker ?? ""}`);
    }
    if (b.frage?.texte?.de) {
      codes.push(`F:${b.frage.id}`);
      pruef.fragen[b.frage.id] = b.kod;
      zeilen.push(`F ${b.frage.id} distractors: ${b.frage.ablenker.join(",")}`);
      for (const q of qs) if (b.frage.texte[q]) zeilen.push(`F ${b.frage.id} ${q}: ${b.frage.texte[q]}`);
    }
  }
  const text = [
    "You translate learning content of a vocabulary module.",
    `SOURCE: ${qs.map((s) => quellName[s]).join(", ")} – the same content in each language; use all of them to understand the exact meaning.`,
    `TARGET: ${zielName(ziel)}`,
    "INPUT: one block per concept: `### <code> | <part of speech> | meaning`, `W` = the word, `S <sentence id> <lang>: <sentence with {gap}> | <code>:<form>|…` (three distractors), `F <question id> distractors: <codes>` and `F <question id> <lang>: <description>`. LEXICON = the words of every code you may use as a distractor.",
    "RULES:",
    "1. Same meaning as the German, as far as possible the same building blocks (person, object, action, place, order of ideas). Add nothing, invent nothing, omit nothing. Change only what the grammar of the target language requires. Natural everyday language of that country.",
    "2. W: display form as in a dictionary of the target language (nouns with the definite article if the language has articles, verbs in the infinitive, adjectives in the base form), then the lemma (the word without article), then exactly 3 WRONG spellings of the lemma: real typical learner mistakes of this language (confused letters, accents, double/single letters), plausible, never an existing correct word, never random deletions or keyboard noise.",
    "3. The gap {…} contains ONLY the target concept: the word itself; for nouns the article or possessive belonging to it MAY be inside the gap, then every distractor carries its own correct article/possessive. Never adjectives, verbs, prepositional phrases or the rest of the sentence. At most 3 words in the gap.",
    "4. Agreement: if a German distractor would make your sentence ungrammatical (gender/number agreement outside the gap), replace it with another code of the same part of speech and the same gender/number from the LEXICON and write ablenker in the flag column. Otherwise keep exactly the same three codes in the same order.",
    "5. Distractors must stay clearly wrong in meaning, never a synonym of the target.",
    '6. F: translate the German description with exactly the same content; it must not contain the target word or its root. German aspect markers such as "einmal" are translated by the natural means of the target language, not word for word.',
    "7. If you are not sure, still give your best translation and put ? in the flag column.",
    "8. Self-check: every S line has exactly one {…} gap of at most 3 words, three distractors, no distractor equal to the gap form.",
    "OUTPUT: only TAB-separated lines in the input order, no header, nothing else, no tabs inside fields:",
    "W<TAB><code><TAB><display form><TAB><lemma><TAB><wrong1>|<wrong2>|<wrong3><TAB><? or empty>",
    "S<TAB><sentence id><TAB><code><TAB><sentence with {gap}><TAB><code1>:<form1>|<code2>:<form2>|<code3>:<form3><TAB><ablenker and/or ? or empty>",
    "F<TAB><question id><TAB><description><TAB><? or empty>",
    "",
    "INPUT:",
    ...zeilen,
    "",
    "LEXICON:",
    ...d.lex.map((l) => `${l.kod} | ${vrstaEn(l.vrsta)} | ${woerter(l.woerter)}`),
  ].join("\n");
  return { text, codes, pruef };
}

// provjera kao content/…/prijevod_pruefen.py: jedna praznina ≤ 3 riječi, 3 ometača s postojećim šiframa, ometač ≠ praznina,
// šifre kao u njemačkom osim uz oznaku „ablenker“, 3 kriva zapisa ≠ lema, opis ne sadrži lemu
export function lernPruefen(antwort: string, codes: string[], pruef: LernPruef): Pruefung {
  const erwartet = new Set(codes);
  const lex = new Set(pruef.lex);
  const gesehen = new Set<string>();
  const p: Pruefung = { gut: [], unsicher: [], fehlen: [], fremd: [], doppelt: [], leer: [], ungueltig: [] };
  const lemma: Record<string, string> = {};
  const opise: Zeile[] = [];
  const ab = (z: Zeile) => (z.unsicher ? p.unsicher : p.gut).push(z);
  for (const roh of antwort.split(/\r?\n/)) {
    const zeile = roh.trim();
    if (!zeile || zeile.startsWith("```")) continue;
    const s = zeile.split("\t").map((x) => x.trim());
    const code = `${s[0]}:${s[1] ?? ""}`;
    if (!erwartet.has(code)) {
      p.fremd.push(code.slice(0, 40));
      continue;
    }
    if (gesehen.has(code)) {
      p.doppelt.push(code);
      continue;
    }
    gesehen.add(code);
    const flag = s.slice(s[0] === "F" ? 3 : 5).join(" ");
    const unsicher = flag.includes("?");
    if (s[0] === "W") {
      const [anzeige, lema] = [s[2] ?? "", s[3] ?? ""];
      const falsch = [...new Set((s[4] ?? "").split("|").map((x) => x.trim()).filter(Boolean))];
      if (!anzeige || !lema) p.leer.push(code);
      else if (falsch.length < 3 || falsch.some((x) => x.toLowerCase() === lema.toLowerCase())) p.ungueltig.push(code);
      else {
        lemma[s[1]] = lema.toLowerCase();
        ab({ code, text: anzeige, unsicher, lern: { typ: "W", kod: s[1], anzeige, lema, falsch: falsch.slice(0, 3) } });
      }
    } else if (s[0] === "S") {
      const soll = pruef.saetze[s[1]];
      const satz = s[3] ?? "";
      const luecke = [...satz.matchAll(/\{([^}]+)\}/g)].map((m) => m[1].trim());
      const ablenker = (s[4] ?? "").split("|").map((x) => x.trim()).filter(Boolean)
        .map((x) => ({ kod: x.split(":")[0].trim(), form: x.includes(":") ? x.slice(x.indexOf(":") + 1).trim() : "" }));
      const gleich = ablenker.map((a) => a.kod).join("|") === soll.ablenker.join("|");
      if (!satz) p.leer.push(code);
      else if (
        luecke.length !== 1 || luecke[0].split(/\s+/).length > 3 || s[2] !== soll.kod || ablenker.length !== 3 ||
        ablenker.some((a) => !a.form || !lex.has(a.kod) || a.form.toLowerCase() === luecke[0].toLowerCase()) ||
        (!gleich && !flag.includes("ablenker"))
      )
        p.ungueltig.push(code);
      else ab({ code, text: satz, unsicher, lern: { typ: "S", satz_id: s[1], kod: soll.kod, satz, loesung: luecke[0], ablenker } });
    } else {
      const text = s[2] ?? "";
      if (!text) p.leer.push(code);
      else opise.push({ code, text, unsicher, lern: { typ: "F", frage_id: s[1], text } });
    }
  }
  // opis ne smije sadržavati traženu riječ (lema iz W retka istog paketa)
  for (const z of opise) {
    const lem = lemma[pruef.fragen[z.code.slice(2)]] ?? "";
    const esc = lem.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    if (lem.length >= 4 && new RegExp(`(?<!\\p{L})${esc}(?!\\p{L})`, "u").test(z.text.toLowerCase())) p.ungueltig.push(z.code);
    else ab(z);
  }
  p.fehlen = codes.filter((c) => !gesehen.has(c));
  return p;
}

// prihvaćeni retci → parametri za admin_lernen_speichern
export function lernSpeichernDaten(zeilen: Zeile[]) {
  const d = { p_w: [] as unknown[], p_s: [] as unknown[], p_f: [] as unknown[] };
  for (const z of zeilen) {
    if (!z.lern) continue;
    const { typ, ...rest } = z.lern;
    (typ === "W" ? d.p_w : typ === "S" ? d.p_s : d.p_f).push(rest);
  }
  return d;
}
