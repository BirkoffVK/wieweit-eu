// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 92-04 (odluka Kresimira 15. 12. 2026, O11): nastavci po jeziku – isti naziv u drugom padežu, množini ili s članom na kraju riječi
// prihvaća se odmah (razina `variante`, kao „Zagrebu = Zagreb“ u suedslawisch.ts), ako vodi na točno jedan odgovor; inače igra pita.
// Liste su u obliku koji vraća skelett modula: mala slova, bez dijakritike (ä → a, ş → s, й → и), udvojena slova spojena (ssa → sa).
// Najdulji nastavak pobjeđuje, ostaje barem 3 slova. Provjera bez igrača: _tmp/razlikovna/sudari.ts (FELD=stamm) – sudari < 0,5 %.
// Nastavak skida samo kraj cijelog naziva (kao hr); jače izmjene osnove (fi k/g) hvata tolerancija tipfelera u jezgri.
import type { SprachModul } from "./modul.ts";

const e = (l: string) => new RegExp(`^(.{3,}?)(${l})$`);

export const ENDUNGEN: Record<string, RegExp> = {
  fi: e("iden|jen|ien|lta|sta|ksi|na|sa|la|le|ta|in|en|an|n|t|a|i"),
  et: e("dest|test|sid|ide|ks|se|le|lt|st|ni|na|ga|ta|de|te|id|l|s|d|t|e|a"),
  hu: e("bol|rol|tol|ban|ben|nal|nel|hoz|hez|nak|nek|val|vel|ert|ba|be|ra|re|on|en|ig|ok|ek|ak|at|et|ot|t|k|i"),
  lt: e("uose|ose|oje|yje|uje|ams|oms|ems|ais|iai|as|is|ys|us|ai|ui|os|es|o|e|a|u|i"),
  lv: e("iem|am|em|os|as|es|is|us|ai|ei|s|a|u|i|e"),
  pl: e("ami|ach|owi|ego|emu|iem|ich|ym|im|om|ie|ia|em|a|e|i|o|u|y"),
  cs: e("ami|ach|ech|ich|ovi|ove|ou|em|um|a|e|i|o|u|y"),
  sk: e("ami|ach|och|ovi|ou|om|ov|ej|a|e|i|o|u|y"),
  ru: e("ами|ями|ого|его|ому|ему|ах|ях|ов|ев|еи|ом|ем|ои|ою|ею|ую|ым|им|ых|их|ыи|ии|а|я|у|ю|е|ы|и|о|ь"),
  uk: e("ами|ями|ого|ому|ах|ях|ів|ам|ям|ою|ею|ом|ем|еи|ии|іи|ії|а|я|у|ю|е|и|і|о|ь"),
  bg: e("овете|ите|ове|ът|ят|та|то|те|ия|а|я|о|е|и"),
  mk: e("ите|ови|от|та|то|те|ов|а|е|и|о"),
  el: e("ους|ου|ων|ος|ας|ης|ες|οι|ις|ο|α|η|ε|ι|ς"),
  ro: e("ului|ilor|elor|lor|ul|ua|le|ei|ii|ea|a|i|e|u|l"),
  sq: e("it|in|es|ve|te|ja|je|ri|ni|a|e|i|u"),
  is: e("inum|unum|anna|inn|ina|ins|nir|num|ar|ir|ur|um|a|i|u|s"),
  ga: e("anna|acha|a|e|i"),
  tr: e("lerin|larin|ler|lar|dan|den|tan|ten|nin|nun|in|un|da|de|ta|te|ya|ye|yi|yu|a|e|i|u|n"),
  az: e("larin|lərin|lar|lər|dan|dən|nin|nun|da|də|ya|yə|in|un|a|ə|i|u"),
  hy: e("ներ|եր|ում|ից|ով|ու|ի|ը|ն"),
  ka: e("მდე|ები|ში|ის|ით|ად|ზე|მა|ს|ი|ა|ო"),
  sv: e("orna|erna|arna|na|en|et|an|ar|er|or|s|n|t|e|a"),
  nb: e("ene|ane|en|et|er|ar|a|e|s"),
  da: e("erne|ene|en|et|er|ne|e|s"),
  nl: e("en|es|s|e"),
  mt: e("ijiet|iet|i|a"),
};

export function mitEndungen(M: SprachModul, re: RegExp): SprachModul {
  return { ...M, stamm: (sk) => { const m = M.stamm(sk).match(re); return m ? m[1] : M.stamm(sk); } };
}
