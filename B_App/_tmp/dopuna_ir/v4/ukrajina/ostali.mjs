// cs/sk/hu tekstovi istih 75 pitanja: Ukrajina u popis zemalja (kao pl prijedlog). Izlaz ostali_novo.json + popis za ručni pregled.
import fs from "node:fs";
const rows = JSON.parse(fs.readFileSync("ostali.json", "utf8"));
const RUCNO = fs.existsSync("ostali_rucno.json") ? JSON.parse(fs.readFileSync("ostali_rucno.json", "utf8")) : {};
function lista(t, item, conj, uaZa) {
  const re = new RegExp(`(${item}(?:, ${item})+) (${conj}) (${item})`, "g");
  return t.replace(re, (m, a, c, last) => `${a}, ${last} ${c} ${uaZa(last)}`);
}
const L = {
  cs: (t) => {
    t = t.replace(/\(Polsko, Česko, Slovensko, Maďarsko\)/g, "(Polsko, Česko, Slovensko, Maďarsko, Ukrajina)");
    t = lista(t, "(?:(?:v|na) )?(?:Polsk|Česk|Slovensk|Maďarsk|Československ)(?:u|a|em|o)", "nebo|a",
      (l) => l.endsWith("em") ? "Ukrajinou" : l.endsWith("u") ? "na Ukrajině" : l.endsWith("a") ? "Ukrajiny" : "Ukrajina");
    return t.replace(/ze zemí V4/g, "z Polska, Česka, Slovenska, Maďarska nebo Ukrajiny")
      .replace(/ve dvou zemích V4/g, "ve dvou zemích regionu (Polsko, Česko, Slovensko, Maďarsko, Ukrajina)")
      .replace(/zemích Visegrádské skupiny \(/g, "zemích regionu (")
      .replace(/zemí Visegrádské čtyřky/g, "zemí regionu (Polsko, Česko, Slovensko, Maďarsko, Ukrajina)")
      .replace(/v (zemích|regionu) V4/g, "ve střední Evropě a na Ukrajině")
      .replace(/země V4/g, "země regionu")
      .replace(/ze čtyř/g, "z pěti").replace(/čtyř/g, "pěti");
  },
  sk: (t) => {
    t = t.replace(/\(Poľsko, Česko, Slovensko, Maďarsko\)/g, "(Poľsko, Česko, Slovensko, Maďarsko, Ukrajina)");
    t = lista(t, "(?:(?:v|na) )?(?:Poľsk|Česk|Slovensk|Maďarsk|Československ)(?:u|a|om|o)", "alebo|a",
      (l) => l.endsWith("om") ? "Ukrajinou" : l.endsWith("u") ? "na Ukrajine" : l.endsWith("a") ? "Ukrajiny" : "Ukrajina");
    return t.replace(/z krajín V4/g, "z Poľska, Česka, Slovenska, Maďarska alebo Ukrajiny")
      .replace(/v aspoň dvoch krajinách V4/g, "aspoň v dvoch krajinách regiónu (Poľsko, Česko, Slovensko, Maďarsko, Ukrajina)").replace(/v dvoch krajinách V4/g, "v dvoch krajinách regiónu (Poľsko, Česko, Slovensko, Maďarsko, Ukrajina)")
      .replace(/krajinách Vyšehradskej skupiny \(/g, "krajinách regiónu (")
      .replace(/Vyšehradskej skupiny/g, "regiónu (Poľsko, Česko, Slovensko, Maďarsko, Ukrajina)")
      .replace(/krajín Vyšehradskej štvorky/g, "krajín regiónu (Poľsko, Česko, Slovensko, Maďarsko, Ukrajina)")
      .replace(/v (krajinách|regióne) V4/g, "v strednej Európe a na Ukrajine")
      .replace(/krajiny V4/g, "krajiny regiónu")
      .replace(/zo štyroch/g, "z piatich").replace(/štyroch/g, "piatich");
  },
  hu: (t) => {
    const R = "(Lengyelország, Csehország, Szlovákia, Magyarország, Ukrajna)";
    t = t.replace(/legalább két V4-országban \(Lengyelország, Csehország, Szlovákia, Magyarország\)/g, `a régió ${R} legalább két országában`)
      .replace(/\(Lengyelország, Csehország, Szlovákia, Magyarország\)/g, R);
    t = lista(t, "(?:(?:Lengyelország|Csehország|Magyarország)(?:ban|on|ból|ról|hoz)?|Szlovákia|Szlovákiá(?:ban|ból|hoz)|Szlovákián)", "vagy|és",
      (l) => /(ban|on)$/.test(l) ? "Ukrajnában" : /(ból|ról)$/.test(l) ? "Ukrajnából" : /(hoz)$/.test(l) ? "Ukrajnához" : "Ukrajna");
    t = t.replace(/lengyel, cseh, szlovák vagy magyar/g, "lengyel, cseh, szlovák, magyar vagy ukrán")
      .replace(/lengyel, magyar, csehszlovák, cseh vagy szlovák/g, "lengyel, magyar, csehszlovák, cseh, szlovák vagy ukrán");
    return t.replace(/legalább két V4-országban/g, `a régió ${R} legalább két országában`)
      .replace(/a Visegrádi Négyek legalább két országában/g, `a régió ${R} legalább két országában`)
      .replace(/a Visegrádi Csoport egyik országának/g, `a régió ${R} egyik országának`)
      .replace(/a V4-régió boltjaiban/g, "Közép-Európa és Ukrajna boltjaiban")
      .replace(/a V4-(országokban|régióban|térségben)/g, "Közép-Európában és Ukrajnában")
      .replace(/bármely V4-országból/g, "a régió bármely országából")
      .replace(/Csak V4-országok címei/g, "Csak lengyel, cseh, szlovák, magyar vagy ukrán címek")
      .replace(/ebben a négy országban/g, "ebben az öt országban").replace(/(ezen|fenti) négy/g, "$1 öt").replace(/\be négy/g, "az öt")
      .replace(/a négy/g, "az öt").replace(/A négy/g, "Az öt").replace(/négy/g, "öt");
  },
};
const out = [], fali = [];
for (const r of rows) {
  const k = `${r.s}:${r.c}`;
  let f = L[r.s](r.f), g = L[r.s](r.g);
  if (RUCNO[k]?.f) f = RUCNO[k].f;
  if (RUCNO[k]?.g) g = RUCNO[k].g;
  out.push({ s: r.s, c: r.c, f, g, f0: r.f, g0: r.g });
  const t = f + " " + g;
  if (/čtyř|štyr|négy|V4|Visegr|Vyšehrad/.test(t) || !/Ukrajin|Ukrajn|ukrán|pěti|piatich|öt|region|régió/.test(t)) fali.push(k);
}
fs.writeFileSync("ostali_novo.json", JSON.stringify(out, null, 1));
console.log("za ručno:", fali.length); for (const k of fali) { const x = out.find((o) => `${o.s}:${o.c}` === k); console.log(k, "|", x.f, "||", x.g); }
