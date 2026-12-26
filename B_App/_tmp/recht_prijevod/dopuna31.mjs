// Dopuna 24. 12.: redak 31 u 03_Privacy-policy.md (obrazac za otkazivanje ili odustanak)
// dobiva „razlog ako ga navedeš“ (ispred datuma) i „jezik i vremenska zona“ (na kraju prve ćelije).
// Iz B_App: node _tmp/recht_prijevod/dopuna31.mjs [--proba]
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const IZVOR = path.resolve(OVDJE, "../../../A_Doku/AA_Strategija/Pravne-stranice");
const proba = process.argv.includes("--proba");
// jezik: [datum i vrijeme (kraj prve ćelije), razlog, jezik i vremenska zona]
const D = {
  "az-AZ": ["tarix və vaxt", "göstərdiyin halda səbəb", "dil və saat qurşağı"],
  "bg-BG": ["дата и час", "причината, ако посочиш такава", "език и часова зона"],
  "ca-ES": ["data i hora", "el motiu, si n'indiques cap", "idioma i zona horària"],
  "cs-CZ": ["datum a čas", "důvod, pokud ho uvedeš", "jazyk a časové pásmo"],
  "da-DK": ["dato og tidspunkt", "begrundelsen, hvis du angiver en", "sprog og tidszone"],
  "el-GR": ["ημερομηνία και ώρα", "ο λόγος, αν αναφέρεις κάποιον", "γλώσσα και ζώνη ώρας"],
  "es-ES": ["fecha y hora", "el motivo, si indicas alguno", "idioma y zona horaria"],
  "et-EE": ["kuupäev ja kellaaeg", "põhjus, kui sa selle esitad", "keel ja ajavöönd"],
  "fi-FI": ["päivämäärä ja kellonaika", "syy, jos ilmoitat sen", "kieli ja aikavyöhyke"],
  "fr-FR": ["la date et l'heure", "le motif si tu en indiques un", "la langue et le fuseau horaire"],
  "ga-IE": ["dáta agus am", "an chúis má thugann tú ceann", "teanga agus crios ama"],
  "hu-HU": ["dátum és időpont", "az indok, ha megadod", "nyelv és időzóna"],
  "hy-AM": ["ամսաթիվը և ժամը", "պատճառը, եթե նշում ես", "լեզուն և ժամային գոտին"],
  "is-IS": ["dagsetning og tími", "ástæðan, ef þú gefur hana upp", "tungumál og tímabelti"],
  "it-IT": ["data e ora", "il motivo, se lo indichi", "lingua e fuso orario"],
  "ka-GE": ["თარიღი და დრო", "მიზეზი, თუ მიუთითებ", "ენა და დროის სარტყელი"],
  "la-VA": ["dies et hora", "causa, si quam affers", "lingua et zona horaria"],
  "lb-LU": ["Datum an Auerzäit", "de Grond, wann s du een ugëss", "Sprooch an Zäitzon"],
  "lt-LT": ["data ir laikas", "priežastis, jei ją nurodai", "kalba ir laiko juosta"],
  "lv-LV": ["datums un laiks", "iemesls, ja to norādi", "valoda un laika josla"],
  "mk-MK": ["датум и време", "причината, ако ја наведеш", "јазик и временска зона"],
  "mt-MT": ["id-data u l-ħin", "ir-raġuni jekk tagħti waħda", "il-lingwa u ż-żona tal-ħin"],
  "nb-NO": ["dato og klokkeslett", "begrunnelsen, hvis du oppgir en", "språk og tidssone"],
  "nl-NL": ["datum en tijd", "de reden als je die opgeeft", "taal en tijdzone"],
  "pl-PL": ["data i godzina", "powód, jeśli go podasz", "język i strefa czasowa"],
  "pt-BR": ["data e hora", "o motivo, se você informar um", "idioma e fuso horário"],
  "pt-PT": ["data e hora", "o motivo, se indicares algum", "língua e fuso horário"],
  "ro-RO": ["data și ora", "motivul, dacă îl indici", "limba și fusul orar"],
  "ru-RU": ["дата и время", "причина, если ты её укажешь", "язык и часовой пояс"],
  "sk-SK": ["dátum a čas", "dôvod, ak ho uvedieš", "jazyk a časové pásmo"],
  "sl-SI": ["datum in čas", "razlog, če ga navedeš", "jezik in časovni pas"],
  "sq-AL": ["data dhe koha", "arsyeja, nëse e jep", "gjuha dhe zona kohore"],
  "sr-RS": ["datum i vreme", "razlog ako ga navedeš", "jezik i vremenska zona"],
  "sv-SE": ["datum och tid", "skälet om du anger ett", "språk och tidszon"],
  "tr-TR": ["tarih ve saat", "belirtirsen neden", "dil ve saat dilimi"],
  "uk-UA": ["дата й час", "причина, якщо ти її вкажеш", "мова й часовий пояс"],
};
const dnevnik = [];
let ok = 0, lose = 0;
for (const [j, [datum, razlog, kraj]] of Object.entries(D)) {
  const p = path.join(IZVOR, j, "03_Privacy-policy.md");
  const redci = fs.readFileSync(p, "utf8").split("\n");
  const r = redci[30];
  const trazi = `, ${datum} |`;
  const i = r.indexOf(trazi);
  if (i < 0 || r.indexOf(trazi, i + 1) >= 0 || r.includes(kraj + " |")) { console.log(`${j}: NIJE UNESENO (${i < 0 ? "nema" : "više puta ili već uneseno"}: „${trazi}“)`); lose++; continue; }
  const novo = r.slice(0, i) + `, ${razlog}, ${datum}, ${kraj} |` + r.slice(i + trazi.length);
  dnevnik.push({ jezik: j, staro: r.replace(/\r$/, ""), novo: novo.replace(/\r$/, "") });
  if (!proba) { redci[30] = novo; fs.writeFileSync(p, redci.join("\n")); }
  ok++;
}
if (!proba) fs.writeFileSync(path.join(OVDJE, "dopuna31.dnevnik.json"), JSON.stringify(dnevnik, null, 1));
console.log(`uneseno ${ok}, neuspjelo ${lose}${proba ? " (proba)" : ""}`);
