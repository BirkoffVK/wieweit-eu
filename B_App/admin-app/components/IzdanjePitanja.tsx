"use client";
// Sprint 79-06 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt): Novo izdanje › Pitanja – nova pitanja jedne podskupine promptom.
// Primjeri = postojeća pitanja podskupine (sva izdanja izvora, da KI ne ponavlja) → KI piše pitanja s odgovorima i razinom A–F →
// provjera → admin_izdanje_pitanja_uvoz (neodobreno, qa 'ki'). Dalje: Editor (odgovori, KI-pomoć) i odobrenje.
import { useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { zielName, type Pruefung } from "@/lib/uebersetzung";
import PromptKorak from "./PromptKorak";
import { fmtZahl, t } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Props = { izvor: string; sprache: string; ed: string; gotovo: () => Promise<void> };
type Pitanje = { frage: string; grenzen: string | null; antworten: { name: string; aliase: string[]; razina: string }[] };

function parsiraj(antwort: string): Pitanje[] {
  const out: Pitanje[] = [];
  let cur: Pitanje | null = null;
  for (const roh of antwort.split(/\r?\n/)) {
    const z = roh.trim();
    if (!z || z.startsWith("```")) continue;
    const s = z.split("\t").map((x) => x.trim());
    if (s[0] === "Q" && s[1]) out.push((cur = { frage: s[1], grenzen: s[2] || null, antworten: [] }));
    else if (cur && s[0] && s.length >= 2) {
      const razina = (s[s.length - 1] || "C").toUpperCase();
      cur.antworten.push({ name: s[0], aliase: s.length > 2 ? s[1].split(";").map((x) => x.trim()).filter(Boolean) : [], razina: /^[A-F]$/.test(razina) ? razina : "C" });
    }
  }
  return out;
}

export default function IzdanjePitanja({ izvor, sprache, ed, gotovo }: Props) {
  const [ugs, setUgs] = useState<string[]>([]);
  const [ug, setUg] = useState("");
  const [n, setN] = useState(3);

  useEffect(() => {
    sb()
      .from("katalog_fragen")
      .select("untergruppe")
      .eq("zielgruppe", izvor)
      .range(0, 9999)
      .then(({ data }) => {
        const l = [...new Set(((data ?? []) as { untergruppe: string }[]).map((x) => x.untergruppe))].sort();
        setUgs(l);
        setUg((x) => x || l[0] || "");
      });
  }, [izvor]);

  const pruefen = (antwort: string): Pruefung => {
    const l = parsiraj(antwort);
    const p: Pruefung = { gut: [], unsicher: [], fehlen: [], fremd: [], doppelt: [], leer: [], ungueltig: [] };
    l.forEach((q, i) => {
      const z = { code: `${ug}.+${i + 1}`, text: `${q.frage} · ${fmtZahl(q.antworten.length)}`, unsicher: q.antworten.length < 15, daten: q };
      (z.unsicher ? p.unsicher : p.gut).push(z);
    });
    if (!l.length) p.leer.push("–");
    return p;
  };

  return (
    <div className="a-stapel">
      <div className="a-filter">
        <label>
          <span>{t("admin.inp_ug")}</span>
          <select value={ug} onChange={(e) => setUg(e.target.value)}>
            {abc(ugs, (x) => x).map((x) => (
              <option key={x} value={x}>
                {x}
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>{t("admin.inp_n")}</span>
          <input className="a-schmal" inputMode="numeric" value={n} onChange={(e) => setN(Math.max(1, Math.min(10, Number(e.target.value.replace(/\D/g, "")) || 1)))} />
        </label>
      </div>
      <PromptKorak
        key={ug + n}
        naslov={t("admin.inp_naslov", { izvor, ed })}
        info={t("admin.inp_h")}
        laden={async () => {
          if (!ug) return null;
          const { data, error } = await sb().from("katalog_fragen_text").select("code, frage").eq("zielgruppe", izvor).eq("sprache", sprache).like("code", `${ug}.%`).range(0, 999);
          if (error) throw new Error(error.message);
          const primjeri = [...new Set(((data ?? []) as { frage: string | null }[]).map((x) => (x.frage ?? "").trim()).filter(Boolean))];
          const text = [
            "You write questions for a quiz game. The player gets a question and types any correct answer; the game compares the input with a list of answers (name + aliases). The more players give the same answer, the fewer points it brings – rare correct answers are worth most.",
            `LANGUAGE AND PLAYERS: ${zielName(izvor)} – natural everyday language of that country.`,
            `TASK: Write ${n} NEW questions on the same topic as the EXAMPLES below (same kind, same difficulty). Never repeat or rephrase an example.`,
            "RULES:",
            "1. Open questions with MANY correct answers (at least 30, better 50–100): „Name a vegetable.“, „Name a city on the Danube.“ – not yes/no, not one single answer.",
            "2. Clear boundaries: it must be easy to decide whether an answer is right. Optional boundary text (what counts / what not) in the second column of the Q line.",
            "3. For every question the list of correct answers: name as players write it, aliases (other names players really type; no spelling variants – the game recognises those), and a level how many players would give it: A very common … F rare.",
            "4. Only true answers. Nothing invented. Questions about the players’ country are welcome.",
            "OUTPUT: only TAB-separated lines, no header, nothing else; per question:",
            "Q<TAB>question<TAB>boundaries (optional)",
            "name<TAB>alias1; alias2<TAB>level A–F   (one line per answer; aliases may be empty)",
            "",
            `EXAMPLES (${ug}):`,
            ...primjeri.slice(0, 20).map((x) => `- ${x}`),
          ].join("\n");
          return { text, codes: ["neu"] };
        }}
        pruefen={pruefen}
        spremi={async (zeilen) =>
          (await rpc<{ fragen: number }>("admin_izdanje_pitanja_uvoz", { p_izvor: izvor, p_ed: ed, p_untergruppe: ug, p_pitanja: zeilen.map((z) => z.daten as Pitanje) })).fragen
        }
        gotovo={gotovo}
      />
    </div>
  );
}
