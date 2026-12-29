// 108-18 (28. 12. 2026): brojevi, redni brojevi, sat i cijene riječima za sve jezike Učenja osim hr/de/en (ti su u lib/zahlen.ts).
// Pravila su kratka i provjerena s ICU/CLDR „spellout“ (tools/lernen/brojevi_provjera.py); gdje ICU griješi (npr. sl, mk, ca), vrijedi ovaj zapis.
// wort: 0…1.000.000 · ord: 1…1000 (ordBis = dokle jezik sigurno znamo) · uhr: min 0/15/30/45, 12 sati · preis: iznos u centima
export type Brojevi = {
  wort: (n: number) => string;
  ord: (n: number) => string;
  ordBis?: number;
  uhr: (h: number, m: number) => string;
  preis: (cent: number) => string;
};
type Spoj = (a: string, b: string, i: number, j: number) => string;
type Pravila = { e: string[]; z: string[]; h: string[]; ze?: Spoj; hr?: Spoj; t: (k: number) => string; tr?: Spoj; mio: string };

/** popis riječi: „|“ ako ima razmaka u riječi, inače razmak */
const P = (s: string) => s.split(s.includes("|") ? "|" : " ");
/** desetice i stotice počinju od indeksa 2 odnosno 1 */
const Z = (s: string) => ["", "", ...P(s)];
const H = (s: string) => ["", ...P(s)];
const razmak: Spoj = (a, b) => `${a} ${b}`;
const zajedno: Spoj = (a, b) => a + b;
const zamijeni = (e: string[], x: Record<number, string>) => e.map((w, i) => x[i] ?? w);
const do99 = (p: Pravila, r: number, e = p.e) => {
  if (r < 20) return e[r];
  const d = Math.floor(r / 10), u = r % 10;
  return u ? (p.ze ?? razmak)(p.z[d], e[u], d, u) : p.z[d];
};
const do999 = (p: Pravila, n: number, e = p.e) => {
  const h = Math.floor(n / 100), r = n % 100;
  if (!h) return do99(p, r, e);
  return r ? (p.hr ?? razmak)(p.h[h], do99(p, r, e), h, r) : p.h[h];
};
const zapis = (p: Pravila) => (n: number): string => {
  if (n >= 1_000_000) return p.mio;
  const k = Math.floor(n / 1000), r = n % 1000;
  if (!k) return do999(p, r);
  return r ? (p.tr ?? razmak)(p.t(k), do999(p, r), k, r) : p.t(k);
};
/** slavenska množina: 1 · 2–4 · ostalo (11–14 = ostalo) */
const mn = (n: number, [a, b, c]: string[]) => {
  const d = n % 10, s = n % 100;
  return d === 1 && s !== 11 ? a : d >= 2 && d <= 4 && (s < 12 || s > 14) ? b : c;
};
const sat = (h: number) => ((h + 11) % 12) + 1;
/** sat: funkcije dobivaju ovaj (a) i sljedeći (b) sat, 1–12 */
const uhr = (puni: (a: number) => string, i15: (a: number, b: number) => string, i30: (a: number, b: number) => string, i45: (a: number, b: number) => string) =>
  (h: number, m: number) => (m === 0 ? puni(sat(h)) : (m === 15 ? i15 : m === 30 ? i30 : i45)(sat(h), sat(h + 1)));
/** cijena: euri i centi riječima, spojeni veznikom */
const preis = (eu: (n: number) => string, ct: (n: number) => string, spoj = " ") => (c: number) => {
  const e = Math.floor(c / 100), r = c % 100;
  return e && r ? eu(e) + spoj + ct(r) : e ? eu(e) : ct(r);
};
/** zadnja riječ po tablici (redni brojevi iz glavnih) */
const zadnja = (w: string, t: Record<string, string>, inace: (x: string) => string) => {
  const m = w.match(/[^\s-]+$/)![0];
  return w.slice(0, -m.length) + (t[m] ?? inace(m));
};
/** redni broj iz popisa: stotice kao glavni broj, zadnji dio redni */
const redni = (p: Pravila, o: string[], oz: string[], oh: string[], tis: string, dva = false, spoj = " ", vezaH = " ") => (n: number) => {
  if (n >= 1000) return tis;
  const h = Math.floor(n / 100), r = n % 100, d = Math.floor(r / 10), u = r % 10;
  if (!r) return oh[h];
  const kraj = r < 20 ? o[r] : u ? (dva ? oz[d] : p.z[d]) + spoj + o[u] : oz[d];
  return h ? p.h[h] + vezaH + kraj : kraj;
};
const J: Record<string, Brojevi> = {};

// ==================== južnoslavenski ====================
for (const sr of [false, true]) {
  const e = P("nula jedan dva tri četiri pet šest sedam osam devet deset jedanaest dvanaest trinaest četrnaest petnaest šesnaest sedamnaest osamnaest devetnaest");
  const f = zamijeni(e, { 1: "jedna", 2: sr ? "dve" : "dvije" });
  const p: Pravila = {
    e, z: Z("dvadeset trideset četrdeset pedeset šezdeset sedamdeset osamdeset devedeset"),
    h: H(sr ? "sto dvesta trista četiristo petsto šeststo sedamsto osamsto devetsto" : "sto dvjesto tristo četiristo petsto šeststo sedamsto osamsto devetsto"),
    t: (k) => (k === 1 ? "hiljadu" : `${do999(p, k, f)} ${mn(k, ["hiljada", "hiljade", "hiljada"])}`), mio: "milion",
  };
  const w = zapis(p), euro = sr ? ["evro", "evra", "evra"] : ["euro", "eura", "eura"];
  J[sr ? "sr" : "bs"] = {
    wort: w,
    ord: redni(p, P("- prvi drugi treći četvrti peti šesti sedmi osmi deveti deseti jedanaesti dvanaesti trinaesti četrnaesti petnaesti šesnaesti sedamnaesti osamnaesti devetnaesti"),
      Z("dvadeseti trideseti četrdeseti pedeseti šezdeseti sedamdeseti osamdeseti devedeseti"),
      H(`stoti ${sr ? "dvestoti" : "dvjestoti"} tristoti četiristoti petstoti šeststoti sedamstoti osamstoti devetstoti`), "hiljaditi"),
    uhr: uhr((a) => `${w(a)} ${mn(a, ["sat", "sata", "sati"])}`, (a) => `${w(a)} i petnaest`, (_, b) => `pola ${w(b)}`, (_, b) => `petnaest do ${w(b)}`),
    preis: preis((n) => `${w(n)} ${mn(n, euro)}`, (n) => `${w(n)} ${mn(n, ["cent", "centa", "centi"])}`, " i "),
  };
}
{
  const e = P("nič ena dva tri štiri pet šest sedem osem devet deset enajst dvanajst trinajst štirinajst petnajst šestnajst sedemnajst osemnajst devetnajst");
  const p: Pravila = {
    e, z: Z("dvajset trideset štirideset petdeset šestdeset sedemdeset osemdeset devetdeset"), h: H("sto dvesto tristo štiristo petsto šeststo sedemsto osemsto devetsto"),
    ze: (a, b) => `${b}in${a}`, t: (k) => (k === 1 ? "tisoč" : `${k % 100 === 1 ? do999(p, k).replace(/ena$/, "en") : do999(p, k)} tisoč`), mio: "milijon",
  };
  const w = zapis(p), gen = P("- enih dveh treh štirih petih šestih sedmih osmih devetih desetih enajstih dvanajstih"), fem = zamijeni(e, { 1: "eno", 2: "dve" });
  // en evro · dva evra · trije evri · pet evrov (vrijedi zadnje dvije znamenke)
  const broj = (n: number, [a, b, c, d]: string[]) => {
    const r = n % 100, o = w(n);
    return r === 1 ? `${o.replace(/ena$/, "en")} ${a}` : r === 2 ? `${o} ${b}` : r === 3 ? `${o.replace(/tri$/, "trije")} ${c}` : r === 4 ? `${o.replace(/štiri$/, "štirje")} ${c}` : `${o} ${d}`;
  };
  const oe = P("- prvi drugi tretji četrti peti šesti sedmi osmi deveti deseti enajsti dvanajsti trinajsti štirinajsti petnajsti šestnajsti sedemnajsti osemnajsti devetnajsti");
  J.sl = {
    wort: w,
    ord: (n) => (n >= 1000 ? "tisoči" : n % 100 === 0 ? `${w(n)}ti` : n % 100 < 20 ? (n > 100 ? `${p.h[Math.floor(n / 100)]} ` : "") + oe[n % 100] : `${w(n)}i`),
    uhr: uhr((a) => (a === 1 ? "ena ura" : a === 2 ? "dve uri" : `${w(a)} ${a < 5 ? "ure" : "ur"}`), (a) => `petnajst čez ${fem[a]}`, (_, b) => `pol ${gen[b]}`, (_, b) => `petnajst do ${gen[b]}`),
    preis: preis((n) => broj(n, ["evro", "evra", "evri", "evrov"]), (n) => broj(n, ["cent", "centa", "centi", "centov"]), " in "),
  };
}
for (const bg of [false, true]) {
  // „и“ stoji samo ispred zadnjeg dijela: сто дваесет и еден
  const sam = (r: number) => r <= 20 || (r < 100 && r % 10 === 0) || r % 100 === 0;
  const e = P(bg
    ? "нула едно две три четири пет шест седем осем девет десет единадесет дванадесет тринадесет четиринадесет петнадесет шестнадесет седемнадесет осемнадесет деветнадесет"
    : "нула еден два три четири пет шест седум осум девет десет единаесет дванаесет тринаесет четиринаесет петнаесет шеснаесет седумнаесет осумнаесет деветнаесет");
  const m = zamijeni(e, bg ? { 1: "един", 2: "два" } : {}), f = zamijeni(e, bg ? { 1: "една" } : { 1: "една", 2: "две" }), n1 = zamijeni(e, bg ? {} : { 1: "едно", 2: "две" });
  const veza: Spoj = (a, b, _, r) => `${a} ${sam(r) ? "и " : ""}${b}`;
  const p: Pravila = {
    e, z: Z(bg ? "двадесет тридесет четиридесет петдесет шестдесет седемдесет осемдесет деветдесет" : "дваесет триесет четириесет педесет шеесет седумдесет осумдесет деведесет"),
    h: H(bg ? "сто двеста триста четиристотин петстотин шестстотин седемстотин осемстотин деветстотин" : "сто двесте триста четиристотини петстотини шестотини седумстотини осумстотини деветстотини"),
    ze: (a, b) => `${a} и ${b}`, hr: veza, tr: veza,
    t: (k) => (k === 1 ? (bg ? "хиляда" : "илјада") : `${do999(p, k, f)} ${bg ? "хиляди" : k % 10 === 1 && k % 100 !== 11 ? "илјада" : "илјади"}`), mio: bg ? "един милион" : "еден милион",
  };
  const w = zapis(p), o = P(bg
    ? "- първи втори трети четвърти пети шести седми осми девети десети единадесети дванадесети тринадесети четиринадесети петнадесети шестнадесети седемнадесети осемнадесети деветнадесети"
    : "- први втори трети четврти петти шести седми осми деветти десетти единаесетти дванаесетти тринаесетти четиринаесетти петнаесетти шеснаесетти седумнаесетти осумнаесетти деветнаесетти");
  const oz = p.z.map((x) => x && x + (bg ? "и" : "ти"));
  const oh = H(bg ? "стотен двестотен тристотен четиристотен петстотен шестстотен седемстотен осемстотен деветстотен" : "стоти двестоти тристоти четиристоти петстоти шестоти седумстоти осумстоти деветстоти");
  const red = redni(p, o, oz, oh, bg ? "хиляден" : "илјадити", false, " и ");
  const jedan = (n: number, x: string) => (n % 10 === 1 && n % 100 !== 11 ? x : "");
  J[bg ? "bg" : "mk"] = {
    wort: w,
    ord: (n) => (n > 100 && n < 1000 && n % 100 && sam(n % 100) ? `${p.h[Math.floor(n / 100)]} и ${red(n % 100)}` : red(n)),
    uhr: bg
      ? uhr((a) => `${m[a]} часа`, (a) => `${m[a]} и петнадесет`, (a) => `${m[a]} и половина`, (_, b) => `${m[b]} без петнадесет`)
      : uhr((a) => `${e[a]} часот`, (a) => `${e[a]} и петнаесет`, (a) => `${e[a]} и пол`, (_, b) => `петнаесет до ${e[b]}`),
    preis: preis((n) => `${do999(p, n, n1)} ${bg ? "евро" : jedan(n, "евро") || "евра"}`, (n) => `${do999(p, n, m)} ${jedan(n, "цент") || (bg ? "цента" : "центи")}`, " и "),
  };
}

// ==================== istočnoslavenski ====================
{
  const e = P("ноль один два три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать восемнадцать девятнадцать");
  const f = zamijeni(e, { 1: "одна", 2: "две" });
  const p: Pravila = {
    e, z: Z("двадцать тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто"), h: H("сто двести триста четыреста пятьсот шестьсот семьсот восемьсот девятьсот"),
    t: (k) => (k === 1 ? "тысяча" : `${do999(p, k, f)} ${mn(k, ["тысяча", "тысячи", "тысяч"])}`), mio: "миллион",
  };
  const w = zapis(p), gen = P("- первого второго третьего четвёртого пятого шестого седьмого восьмого девятого десятого одиннадцатого двенадцатого");
  J.ru = {
    wort: w,
    ord: redni(p, P("- первый второй третий четвёртый пятый шестой седьмой восьмой девятый десятый одиннадцатый двенадцатый тринадцатый четырнадцатый пятнадцатый шестнадцатый семнадцатый восемнадцатый девятнадцатый"),
      Z("двадцатый тридцатый сороковой пятидесятый шестидесятый семидесятый восьмидесятый девяностый"),
      H("сотый двухсотый трёхсотый четырёхсотый пятисотый шестисотый семисотый восьмисотый девятисотый"), "тысячный"),
    uhr: uhr((a) => (a === 1 ? "час" : `${w(a)} ${mn(a, ["час", "часа", "часов"])}`), (_, b) => `четверть ${gen[b]}`, (_, b) => `половина ${gen[b]}`, (_, b) => `без четверти ${b === 1 ? "час" : w(b)}`),
    preis: preis((n) => `${w(n)} евро`, (n) => `${w(n)} ${mn(n, ["цент", "цента", "центов"])}`),
  };
}
{
  const e = P("нуль один два три чотири п’ять шість сім вісім дев’ять десять одинадцять дванадцять тринадцять чотирнадцять п’ятнадцять шістнадцять сімнадцять вісімнадцять дев’ятнадцять");
  const f = zamijeni(e, { 1: "одна", 2: "дві" });
  const p: Pravila = {
    e, z: Z("двадцять тридцять сорок п’ятдесят шістдесят сімдесят вісімдесят дев’яносто"), h: H("сто двісті триста чотириста п’ятсот шістсот сімсот вісімсот дев’ятсот"),
    t: (k) => (k === 1 ? "тисяча" : `${do999(p, k, f)} ${mn(k, ["тисяча", "тисячі", "тисяч"])}`), mio: "мільйон",
  };
  const w = zapis(p), nom = P("- перша друга третя четверта п’ята шоста сьома восьма дев’ята десята одинадцята дванадцята"), ak = nom.map((x) => x.replace(/а$/, "у").replace(/я$/, "ю"));
  J.uk = {
    wort: w,
    ord: redni(p, P("- перший другий третій четвертий п’ятий шостий сьомий восьмий дев’ятий десятий одинадцятий дванадцятий тринадцятий чотирнадцятий п’ятнадцятий шістнадцятий сімнадцятий вісімнадцятий дев’ятнадцятий"),
      Z("двадцятий тридцятий сороковий п’ятдесятий шістдесятий сімдесятий вісімдесятий дев’яностий"),
      H("сотий двохсотий трьохсотий чотирьохсотий п’ятисотий шестисотий семисотий восьмисотий дев’ятисотий"), "тисячний"),
    uhr: uhr((a) => `${nom[a]} година`, (_, b) => `чверть на ${ak[b]}`, (_, b) => `пів на ${ak[b]}`, (_, b) => `за чверть ${nom[b]}`),
    preis: preis((n) => `${w(n)} євро`, (n) => `${w(n)} ${mn(n, ["цент", "центи", "центів"])}`),
  };
}

// ==================== zapadnoslavenski ====================
{
  const p: Pravila = {
    e: P("zero jeden dwa trzy cztery pięć sześć siedem osiem dziewięć dziesięć jedenaście dwanaście trzynaście czternaście piętnaście szesnaście siedemnaście osiemnaście dziewiętnaście"),
    z: Z("dwadzieścia trzydzieści czterdzieści pięćdziesiąt sześćdziesiąt siedemdziesiąt osiemdziesiąt dziewięćdziesiąt"), h: H("sto dwieście trzysta czterysta pięćset sześćset siedemset osiemset dziewięćset"),
    t: (k) => (k === 1 ? "tysiąc" : `${do999(p, k)} ${mn(k, ["tysięcy", "tysiące", "tysięcy"])}`), mio: "milion",
  };
  const w = zapis(p), nom = P("- pierwsza druga trzecia czwarta piąta szósta siódma ósma dziewiąta dziesiąta jedenasta dwunasta");
  const gen = nom.map((x) => x.replace(/ga$/, "giej").replace(/ia$/, "iej").replace(/a$/, "ej"));
  J.pl = {
    wort: w,
    ord: redni(p, P("- pierwszy drugi trzeci czwarty piąty szósty siódmy ósmy dziewiąty dziesiąty jedenasty dwunasty trzynasty czternasty piętnasty szesnasty siedemnasty osiemnasty dziewiętnasty"),
      Z("dwudziesty trzydziesty czterdziesty pięćdziesiąty sześćdziesiąty siedemdziesiąty osiemdziesiąty dziewięćdziesiąty"),
      H("setny dwusetny trzechsetny czterechsetny pięćsetny sześćsetny siedemsetny osiemsetny dziewięćsetny"), "tysięczny", true),
    uhr: uhr((a) => `godzina ${nom[a]}`, (a) => `kwadrans po ${gen[a]}`, (_, b) => `wpół do ${gen[b]}`, (_, b) => `za kwadrans ${nom[b]}`),
    preis: preis((n) => `${n === 1 ? "jedno" : w(n)} euro`, (n) => `${w(n)} ${n === 1 ? "cent" : mn(n, ["centów", "centy", "centów"])}`, " i "),
  };
}
{
  const e = P("nula jedna dva tři čtyři pět šest sedm osm devět deset jedenáct dvanáct třináct čtrnáct patnáct šestnáct sedmnáct osmnáct devatenáct");
  const p: Pravila = {
    e, z: Z("dvacet třicet čtyřicet padesát šedesát sedmdesát osmdesát devadesát"), h: H("sto|dvě stě|tři sta|čtyři sta|pět set|šest set|sedm set|osm set|devět set"),
    t: (k) => (k === 1 ? "tisíc" : `${do999(p, k)} ${k < 5 ? "tisíce" : "tisíc"}`), mio: "milion",
  };
  const w = zapis(p), ak = zamijeni(e, { 1: "jednu", 2: "dvě" }), gen = P("- jedné druhé třetí čtvrté páté šesté sedmé osmé deváté desáté jedenácté dvanácté");
  const oh = H("stý dvoustý třístý čtyřstý pětistý šestistý sedmistý osmistý devítistý");
  const red = redni(p, P("- první druhý třetí čtvrtý pátý šestý sedmý osmý devátý desátý jedenáctý dvanáctý třináctý čtrnáctý patnáctý šestnáctý sedmnáctý osmnáctý devatenáctý"),
    Z("dvacátý třicátý čtyřicátý padesátý šedesátý sedmdesátý osmdesátý devadesátý"), oh, "tisící", true);
  const br = (n: number, x: string[]) => (n === 1 ? x[0] : `${n === 2 ? x[4] : w(n)} ${n < 5 ? x[1] : x[2]}`);
  J.cs = {
    wort: w,
    ord: (n) => (n > 100 && n < 1000 && n % 100 ? `${oh[Math.floor(n / 100)]} ${red(n % 100)}` : red(n)),
    uhr: uhr((a) => br(a, ["jedna hodina", "hodiny", "hodin", "", "dvě"]), (_, b) => `čtvrt na ${ak[b]}`, (_, b) => `půl ${gen[b]}`, (_, b) => `tři čtvrtě na ${ak[b]}`),
    preis: preis((n) => br(n, ["jedno euro", "eura", "eur", "", "dvě"]), (n) => br(n, ["jeden cent", "centy", "centů", "", "dva"]), " a "),
  };
}
{
  const e = P("nula jeden dva tri štyri päť šesť sedem osem deväť desať jedenásť dvanásť trinásť štrnásť pätnásť šestnásť sedemnásť osemnásť devätnásť");
  const p: Pravila = {
    e, z: Z("dvadsať tridsať štyridsať päťdesiat šesťdesiat sedemdesiat osemdesiat deväťdesiat"), h: H("sto dvesto tristo štyristo päťsto šesťsto sedemsto osemsto deväťsto"),
    ze: zajedno, hr: zajedno, t: (k) => (k === 1 ? "tisíc" : `${k === 2 ? "dve" : do999(p, k)}tisíc`), mio: "milión",
  };
  const w = zapis(p), ak = zamijeni(e, { 1: "jednu", 2: "dve" }), gen = P("- jednej druhej tretej štvrtej piatej šiestej siedmej ôsmej deviatej desiatej jedenástej dvanástej");
  const br = (n: number, x: string[]) => (n === 1 ? x[0] : `${n === 2 ? x[3] : w(n)} ${n < 5 ? x[1] : x[2]}`);
  J.sk = {
    wort: w,
    ord: redni(p, P("- prvý druhý tretí štvrtý piaty šiesty siedmy ôsmy deviaty desiaty jedenásty dvanásty trinásty štrnásty pätnásty šestnásty sedemnásty osemnásty devätnásty"),
      Z("dvadsiaty tridsiaty štyridsiaty päťdesiaty šesťdesiaty sedemdesiaty osemdesiaty deväťdesiaty"), H("stý dvestý tristý štyristý päťstý šesťstý sedemstý osemstý deväťstý"), "tisíci", true, " ", ""),
    uhr: uhr((a) => br(a, ["jedna hodina", "hodiny", "hodín", "dve"]), (_, b) => `štvrť na ${ak[b]}`, (_, b) => `pol ${gen[b]}`, (_, b) => `trištvrte na ${ak[b]}`),
    preis: preis((n) => br(n, ["jedno euro", "eurá", "eur", "dve"]), (n) => br(n, ["jeden cent", "centy", "centov", "dva"]), " a "),
  };
}

// ==================== baltički ====================
{
  const lt3 = (n: number, [a, b, c]: string[]) => (n % 10 === 0 || (n % 100 > 10 && n % 100 < 20) ? c : n % 10 === 1 ? a : b);
  const p: Pravila = {
    e: P("nulis vienas du trys keturi penki šeši septyni aštuoni devyni dešimt vienuolika dvylika trylika keturiolika penkiolika šešiolika septyniolika aštuoniolika devyniolika"),
    z: Z("dvidešimt trisdešimt keturiasdešimt penkiasdešimt šešiasdešimt septyniasdešimt aštuoniasdešimt devyniasdešimt"),
    h: H("šimtas|du šimtai|trys šimtai|keturi šimtai|penki šimtai|šeši šimtai|septyni šimtai|aštuoni šimtai|devyni šimtai"),
    t: (k) => (k === 1 ? "tūkstantis" : `${do999(p, k)} ${lt3(k, ["tūkstantis", "tūkstančiai", "tūkstančių"])}`), mio: "milijonas",
  };
  const w = zapis(p), nom = P("- pirma antra trečia ketvirta penkta šešta septinta aštunta devinta dešimta vienuolikta dvylikta"), gen = nom.map((x) => x.replace(/a$/, "os"));
  J.lt = {
    wort: w,
    ord: redni(p, P("- pirmas antras trečias ketvirtas penktas šeštas septintas aštuntas devintas dešimtas vienuoliktas dvyliktas tryliktas keturioliktas penkioliktas šešioliktas septynioliktas aštuonioliktas devynioliktas"),
      p.z.map((x) => x && `${x}as`), H("šimtasis dušimtasis trišimtasis keturšimtasis penkiašimtasis šešiašimtasis septyniašimtasis aštuoniašimtasis devyniašimtasis"), "tūkstantasis"),
    uhr: uhr((a) => `${nom[a]} valanda`, (a) => `ketvirtis po ${gen[a]}`, (_, b) => `pusė ${gen[b]}`, (_, b) => `be ketvirčio ${nom[b]}`),
    preis: preis((n) => `${w(n)} ${lt3(n, ["euras", "eurai", "eurų"])}`, (n) => `${w(n)} ${lt3(n, ["centas", "centai", "centų"])}`),
  };
}
{
  const e = P("nulle viens divi trīs četri pieci seši septiņi astoņi deviņi desmit vienpadsmit divpadsmit trīspadsmit četrpadsmit piecpadsmit sešpadsmit septiņpadsmit astoņpadsmit deviņpadsmit");
  const kr = P("- vien div trīs četr piec seš septiņ astoņ deviņ");
  const p: Pravila = {
    e, z: kr.map((x, i) => (i > 1 ? `${x}desmit` : "")), h: kr.map((x, i) => (i > 1 ? `${x}simt` : i ? "simts" : "")),
    hr: (a, b, h) => `${h === 1 ? "simt" : a} ${b}`, tr: (a, b, k) => `${k === 1 ? "tūkstoš" : a} ${b}`,
    t: (k) => (k === 1 ? "tūkstotis" : k < 10 ? `${kr[k]}tūkstoš` : `${do999(p, k)} ${k % 10 === 1 && k % 100 !== 11 ? "tūkstotis" : "tūkstoši"}`), mio: "miljons",
  };
  const w = zapis(p), dat = P("- vieniem diviem trijiem četriem pieciem sešiem septiņiem astoņiem deviņiem desmitiem vienpadsmitiem divpadsmitiem");
  const red = redni(p, P("- pirmais otrais trešais ceturtais piektais sestais septītais astotais devītais").concat(e.slice(10).map((x) => `${x}ais`)), p.z.map((x) => x && `${x}ais`), p.h.map((x) => x.replace(/simts?$/, "simtais")), "tūkstošais");
  J.lv = {
    wort: w,
    ord: (n) => red(n).replace(/^simts /, "simt "),
    uhr: uhr((a) => `pulksten ${e[a]}`, (a) => `ceturksnis pāri ${dat[a]}`, (_, b) => `pus${e[b]}`, (_, b) => `bez ceturkšņa ${e[b]}`),
    preis: preis((n) => `${w(n)} eiro`, (n) => `${w(n)} ${n % 10 === 1 && n % 100 !== 11 ? "cents" : "centi"}`, " un "),
  };
}

// ==================== ugrofinski, mađarski ====================
{
  const e9 = P("null üks kaks kolm neli viis kuus seitse kaheksa üheksa"), g = P("- ühe kahe kolme nelja viie kuue seitsme kaheksa üheksa");
  const p: Pravila = {
    e: [...e9, "kümme", ...e9.slice(1).map((x) => `${x}teist`)], z: e9.map((x, i) => (i > 1 ? `${x}kümmend` : "")), h: e9.map((x, i) => (i > 1 ? `${x}sada` : i ? "sada" : "")),
    t: (k) => (k === 1 ? "tuhat" : `${do999(p, k)} tuhat`), mio: "miljon",
  };
  const w = zapis(p), o = [...P("- esimene teine kolmas neljas viies kuues seitsmes kaheksas üheksas kümnes"), ...g.slice(1).map((x) => `${x}teistkümnes`)];
  J.et = {
    wort: w,
    ord: (n) => {
      if (n >= 1000) return "tuhandes";
      const h = Math.floor(n / 100), r = n % 100, d = Math.floor(r / 10), u = r % 10, s = h ? `${h > 1 ? g[h] : ""}saja` : "";
      return r ? (s && `${s} `) + (r < 20 ? o[r] : u ? `${g[d]}kümne ${o[u]}` : `${g[d]}kümnes`) : `${s}s`;
    },
    uhr: uhr((a) => `kell ${w(a)}`, (_, b) => `veerand ${w(b)}`, (_, b) => `pool ${w(b)}`, (_, b) => `kolmveerand ${w(b)}`),
    preis: preis((n) => `${w(n)} ${n === 1 ? "euro" : "eurot"}`, (n) => `${w(n)} ${n === 1 ? "sent" : "senti"}`),
  };
}
{
  const e9 = P("nolla yksi kaksi kolme neljä viisi kuusi seitsemän kahdeksan yhdeksän"), g = P("- yhdes kahdes kolmas neljäs viides kuudes seitsemäs kahdeksas yhdeksäs");
  const p: Pravila = {
    e: [...e9, "kymmenen", ...e9.slice(1).map((x) => `${x}toista`)], z: e9.map((x, i) => (i > 1 ? `${x}kymmentä` : "")), h: e9.map((x, i) => (i > 1 ? `${x}sataa` : i ? "sata" : "")),
    ze: zajedno, hr: zajedno, t: (k) => (k === 1 ? "tuhat" : `${do999(p, k)}tuhatta`), mio: "miljoona",
  };
  const w = zapis(p), jed = (u: number) => (u === 1 ? "ensimmäinen" : u === 2 ? "toinen" : g[u]);
  J.fi = {
    wort: w,
    ord: (n) => {
      if (n >= 1000) return "tuhannes";
      const h = Math.floor(n / 100), r = n % 100, d = Math.floor(r / 10), u = r % 10;
      return (h ? `${h > 1 ? g[h] : ""}sadas` : "") + (!r ? "" : r < 10 ? jed(r) : r === 10 ? "kymmenes" : r < 20 ? `${g[u]}toista` : `${g[d]}kymmenes${u ? jed(u) : ""}`);
    },
    uhr: uhr((a) => `kello ${w(a)}`, (a) => `varttia yli ${w(a)}`, (_, b) => `puoli ${w(b)}`, (_, b) => `varttia vaille ${w(b)}`),
    preis: preis((n) => `${w(n)} ${n === 1 ? "euro" : "euroa"}`, (n) => `${w(n)} ${n === 1 ? "sentti" : "senttiä"}`),
  };
}
{
  const e9 = P("nulla egy kettő három négy öt hat hét nyolc kilenc"), ket = (x: string) => x.replace(/kettő$/, "két");
  const p: Pravila = {
    e: [...e9, "tíz", ...e9.slice(1).map((x) => `tizen${x}`)], z: Z("húsz harminc negyven ötven hatvan hetven nyolcvan kilencven"), h: e9.map((x, i) => (i > 1 ? `${ket(x)}száz` : i ? "száz" : "")),
    ze: (a, b, d) => (d === 2 ? "huszon" : a) + b, hr: zajedno, t: (k) => (k === 1 ? "ezer" : `${ket(do999(p, k))}ezer`), tr: (a, b, k) => a + (k > 1 ? "-" : "") + b, mio: "egymillió",
  };
  const w = zapis(p);
  const kraj: [RegExp, string][] = [[/egy$/, "egyedik"], [/kettő$/, "kettedik"], [/három$/, "harmadik"], [/négy$/, "negyedik"], [/öt$/, "ötödik"], [/hat$/, "hatodik"], [/hét$/, "hetedik"], [/nyolc$/, "nyolcadik"], [/kilenc$/, "kilencedik"],
    [/tíz$/, "tizedik"], [/húsz$/, "huszadik"], [/harminc$/, "harmincadik"], [/(negy|öt|het|kilenc)ven$/, "$1venedik"], [/(hat|nyolc)van$/, "$1vanadik"], [/száz$/, "századik"], [/ezer$/, "ezredik"]];
  J.hu = {
    wort: w,
    ord: (n) => (n === 1 ? "első" : n === 2 ? "második" : w(n).replace(...(kraj.find(([re]) => re.test(w(n))) as [RegExp, string]))),
    uhr: uhr((a) => `${ket(w(a))} óra`, (_, b) => `negyed ${w(b)}`, (_, b) => `fél ${w(b)}`, (_, b) => `háromnegyed ${w(b)}`),
    preis: preis((n) => `${ket(w(n))} euró`, (n) => `${ket(w(n))} cent`),
  };
}

// ==================== turski, azerski ====================
for (const az of [false, true]) {
  const e9 = P(az ? "sıfır bir iki üç dörd beş altı yeddi səkkiz doqquz" : "sıfır bir iki üç dört beş altı yedi sekiz dokuz"), sto = "yüz", tis = az ? "min" : "bin";
  const p: Pravila = {
    e: [...e9, "on", ...e9.slice(1).map((x) => `on ${x}`)], z: Z(az ? "iyirmi otuz qırx əlli altmış yetmiş səksən doxsan" : "yirmi otuz kırk elli altmış yetmiş seksen doksan"),
    h: e9.map((x, i) => (i > 1 ? `${x} ${sto}` : i ? sto : "")), t: (k) => (k === 1 ? tis : `${do999(p, k)} ${tis}`), mio: az ? "bir milyon" : "bir milyon",
  };
  const w = zapis(p);
  // sufiks -(i)nci po samoglasničkoj harmoniji zadnjeg samoglasnika
  const inci = (x: string) => {
    const v = [...x].reverse().find((c) => "aıoueiöüə".includes(c))!, i = "aı".includes(v) ? "ı" : "ou".includes(v) ? "u" : "öü".includes(v) ? "ü" : "i";
    const k = x === "dört" ? "dörd" : x;
    return `${k}${/[aıoueiöüə]$/.test(k) ? "" : i}nc${i}`;
  };
  const dat = P(az ? "-|birə|ikiyə|üçə|dördə|beşə|altıya|yeddiyə|səkkizə|doqquza|ona|on birə|on ikiyə" : "-|bire|ikiye|üçe|dörde|beşe|altıya|yediye|sekize|dokuza|ona|on bire|on ikiye");
  const pad = P(az ? "-|birin|ikinin|üçün|dördün|beşin|altının|yeddinin|səkkizin|doqquzun|onun|on birin|on ikinin" : "-|biri|ikiyi|üçü|dördü|beşi|altıyı|yediyi|sekizi|dokuzu|onu|on biri|on ikiyi");
  J[az ? "az" : "tr"] = {
    wort: w,
    ord: (n) => zadnja(w(n), {}, inci),
    uhr: az
      ? uhr((a) => `saat ${w(a)}`, (_, b) => `${dat[b]} on beş dəqiqə işləyib`, (_, b) => `${pad[b]} yarısı`, (_, b) => `${dat[b]} on beş dəqiqə qalıb`)
      : uhr((a) => `saat ${w(a)}`, (a) => `${pad[a]} çeyrek geçiyor`, (a) => `${w(a)} buçuk`, (_, b) => `${dat[b]} çeyrek var`),
    preis: preis((n) => `${w(n)} avro`, (n) => `${w(n)} sent`),
  };
}

// ==================== grčki, armenski, gruzijski, albanski ====================
{
  const e = P("μηδέν ένα δύο τρία τέσσερα πέντε έξι επτά οκτώ εννέα δέκα έντεκα δώδεκα δεκατρία δεκατέσσερα δεκαπέντε δεκαέξι δεκαεπτά δεκαοκτώ δεκαεννέα");
  const f = zamijeni(e, { 1: "μία", 3: "τρεις", 4: "τέσσερις", 13: "δεκατρείς", 14: "δεκατέσσερις" });
  const p: Pravila = {
    e, z: Z("είκοσι τριάντα σαράντα πενήντα εξήντα εβδομήντα ογδόντα ενενήντα"), h: H("εκατό διακόσια τριακόσια τετρακόσια πεντακόσια εξακόσια επτακόσια οκτακόσια εννιακόσια"),
    hr: (a, b, h) => `${h === 1 ? "εκατόν" : a} ${b}`, t: (k) => (k === 1 ? "χίλια" : `${do999(p, k, f).replace(/κόσια/, "κόσιες")} χιλιάδες`), mio: "ένα εκατομμύριο",
  };
  const w = zapis(p), o9 = P("- πρώτος δεύτερος τρίτος τέταρτος πέμπτος έκτος έβδομος όγδοος ένατος δέκατος ενδέκατος δωδέκατος");
  const oz = P("- δέκατος εικοστός τριακοστός τεσσαρακοστός πεντηκοστός εξηκοστός εβδομηκοστός ογδοηκοστός ενενηκοστός"), oh = ["", "εκατοστός", ...p.h.slice(2).map((x) => x.replace(/κόσια$/, "κοσιοστός"))];
  const o99 = (r: number) => (r < 13 ? o9[r] : oz[Math.floor(r / 10)] + (r % 10 ? ` ${o9[r % 10]}` : ""));
  J.el = {
    wort: w,
    ord: (n) => (n >= 1000 ? "χιλιοστός" : [oh[Math.floor(n / 100)], n % 100 ? o99(n % 100) : ""].filter(Boolean).join(" ")),
    uhr: uhr((a) => `${f[a]} η ώρα`, (a) => `${f[a]} και τέταρτο`, (a) => `${f[a]} και μισή`, (_, b) => `${f[b]} παρά τέταρτο`),
    preis: preis((n) => `${w(n)} ευρώ`, (n) => `${w(n)} ${n === 1 ? "λεπτό" : "λεπτά"}`, " και "),
  };
}
{
  const e9 = P("զրո մեկ երկու երեք չորս հինգ վեց յոթ ութ ինը");
  const p: Pravila = {
    e: [...e9, "տասը", ...e9.slice(1).map((x) => `տասն${x}`)], z: Z("քսան երեսուն քառասուն հիսուն վաթսուն յոթանասուն ութսուն իննսուն"), h: e9.map((x, i) => (i > 1 ? `${x} հարյուր` : i ? "հարյուր" : "")),
    ze: zajedno, t: (k) => (k === 1 ? "հազար" : `${do999(p, k)} հազար`), mio: "մեկ միլիոն",
  };
  p.e[12] = "տասներկու"; p.e[13] = "տասներեք";
  const w = zapis(p), P1 = P("- առաջին երկրորդ երրորդ չորրորդ");
  const cl = P("- մեկը երկուսը երեքը չորսը հինգը վեցը յոթը ութը ինը տասը տասնմեկը տասներկուսը"), an = P("- մեկն երկուսն երեքն չորսն հինգն վեցն յոթն ութն ինն տասն տասնմեկն տասներկուսն"), da = P("- մեկին երկուսին երեքին չորսին հինգին վեցին յոթին ութին իննին տասին տասնմեկին տասներկուսին");
  J.hy = {
    wort: w,
    ord: (n) => P1[n] ?? w(n).replace(/ինը$/, "ինն").replace(/տասը$/, "տասն") + "երորդ",
    uhr: uhr((a) => `ժամը ${cl[a]}`, (a) => `${an[a]} անց տասնհինգ`, (a) => `${an[a]} անց կես`, (_, b) => `${da[b]} տասնհինգ պակաս`),
    preis: preis((n) => `${w(n)} եվրո`, (n) => `${w(n)} ցենտ`),
  };
}
{
  const e = P("ნული ერთი ორი სამი ოთხი ხუთი ექვსი შვიდი რვა ცხრა ათი თერთმეტი თორმეტი ცამეტი თოთხმეტი თხუთმეტი თექვსმეტი ჩვიდმეტი თვრამეტი ცხრამეტი");
  const o = P("- პირველი მეორე მესამე მეოთხე მეხუთე მეექვსე მეშვიდე მერვე მეცხრე მეათე მეთერთმეტე მეთორმეტე მეცამეტე მეთოთხმეტე მეთხუთმეტე მეთექვსმეტე მეჩვიდმეტე მეთვრამეტე მეცხრამეტე");
  const dv = P("- ოც ორმოც სამოც ოთხმოც"), sto = P("- ას ორას სამას ოთხას ხუთას ექვსას შვიდას რვაას ცხრაას");
  // brojanje po dvadeset: 57 = ორმოცდაჩვიდმეტი
  const b99 = (r: number) => (r < 20 ? e[r] : dv[Math.floor(r / 20)] + (r % 20 ? `და${e[r % 20]}` : "ი"));
  const b999 = (n: number) => { const h = Math.floor(n / 100), r = n % 100; return !h ? b99(r) : r ? `${sto[h]} ${b99(r)}` : `${sto[h]}ი`; };
  const w = (n: number) => { if (n >= 1_000_000) return "მილიონი"; const k = Math.floor(n / 1000), r = n % 1000; return !k ? b999(r) : `${k > 1 ? `${b999(k)} ` : ""}ათას${r ? ` ${b999(r)}` : "ი"}`; };
  const gen = P("- პირველის ორის სამის ოთხის ხუთის ექვსის შვიდის რვის ცხრის ათის თერთმეტის თორმეტის"), da = P("- პირველს ორს სამს ოთხს ხუთს ექვსს შვიდს რვას ცხრას ათს თერთმეტს თორმეტს");
  J.ka = {
    wort: w,
    ord: (n) => {
      if (n >= 1000) return "მეათასე";
      const h = Math.floor(n / 100), r = n % 100, u = r % 20;
      if (!r) return `მე${sto[h]}ე`;
      return (h ? `${sto[h]} ` : "") + (r < 20 ? (h && r === 1 ? "მეერთე" : o[r]) : u ? `${dv[Math.floor(r / 20)]}და${u === 1 ? "მეერთე" : o[u]}` : `მე${dv[Math.floor(r / 20)]}ე`);
    },
    uhr: uhr((a) => `${a === 1 ? "პირველი" : e[a]} საათი`, (_, b) => `${gen[b]} თხუთმეტი წუთი`, (_, b) => `${gen[b]} ნახევარი`, (_, b) => `${da[b]} აკლია თხუთმეტი წუთი`),
    preis: preis((n) => `${w(n)} ევრო`, (n) => `${w(n)} ცენტი`, " და "),
  };
}
{
  const e9 = P("zero një dy tre katër pesë gjashtë shtatë tetë nëntë"), i: Spoj = (a, b) => `${a} e ${b}`;
  const p: Pravila = {
    e: [...e9, "dhjetë", ...e9.slice(1).map((x) => `${x}mbëdhjetë`)], z: Z("njëzet tridhjetë dyzet pesëdhjetë gjashtëdhjetë shtatëdhjetë tetëdhjetë nëntëdhjetë"), h: e9.map((x, k) => (k ? `${x}qind` : "")),
    ze: i, hr: i, tr: i, t: (k) => `${do999(p, k)} mijë`, mio: "një milion",
  };
  const w = zapis(p), t: Record<string, string> = { një: "njëtë", dy: "dytë", tre: "tretë", katër: "katërt", pesë: "pestë", njëzet: "njëzetë", dyzet: "dyzetë" };
  J.sq = {
    wort: w,
    ord: (n) => (n === 1 ? "i parë" : n >= 1000 ? "i njëmijtë" : `i ${zadnja(w(n), t, (x) => (x.endsWith("qind") ? `${x}të` : x))}`),
    uhr: uhr((a) => `ora ${w(a)}`, (a) => `${w(a)} e çerek`, (a) => `${w(a)} e gjysmë`, (_, b) => `${w(b)} pa çerek`),
    preis: preis((n) => `${w(n)} euro`, (n) => `${w(n)} ${n === 1 ? "cent" : "centë"}`, " e "),
  };
}

// ==================== romanski, latinski ====================
{
  const e = P("zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf");
  const p: Pravila = {
    e, z: Z("vingt trente quarante cinquante soixante soixante-dix quatre-vingts quatre-vingt-dix"), h: e.slice(0, 10).map((x, i) => (i > 1 ? `${x} cents` : i ? "cent" : "")),
    ze: (a, b, d, u) => (d === 7 ? (u === 1 ? "soixante et onze" : `soixante-${e[10 + u]}`) : d === 9 ? `quatre-vingt-${e[10 + u]}` : d === 8 ? `quatre-vingt-${b}` : u === 1 ? `${a} et un` : `${a}-${b}`),
    hr: (a, b) => `${a.replace(/cents$/, "cent")} ${b}`, t: (k) => (k === 1 ? "mille" : `${do999(p, k).replace(/(cent|vingt)s$/, "$1")} mille`), mio: "un million",
  };
  const w = zapis(p), sati = (a: number) => (a === 1 ? "une heure" : `${w(a)} heures`);
  J.fr = {
    wort: w,
    ord: (n) => (n === 1 ? "premier" : zadnja(w(n), { cinq: "cinquième", neuf: "neuvième" }, (x) => `${x.replace(/(cent|vingt)s$/, "$1").replace(/e$/, "")}ième`)),
    uhr: uhr(sati, (a) => `${sati(a)} et quart`, (a) => `${sati(a)} et demie`, (_, b) => `${sati(b)} moins le quart`),
    preis: preis((n) => `${w(n)} euro${n === 1 ? "" : "s"}`, (n) => `${w(n)} centime${n === 1 ? "" : "s"}`, " et "),
  };
}
{
  const p: Pravila = {
    e: P("zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove"),
    z: Z("venti trenta quaranta cinquanta sessanta settanta ottanta novanta"), h: H("cento duecento trecento quattrocento cinquecento seicento settecento ottocento novecento"),
    ze: (a, b, _, u) => (u === 1 || u === 8 ? a.slice(0, -1) : a) + b, hr: (a, b, _, r) => (r === 8 || Math.floor(r / 10) === 8 ? a.slice(0, -1) : a) + b,
    t: (k) => (k === 1 ? "mille" : `${do999(p, k)}mila`), tr: zajedno, mio: "un milione",
  };
  const goli = zapis(p), w = (n: number) => (n > 3 && n % 10 === 3 && n % 100 !== 13 ? goli(n).replace(/tre$/, "tré") : goli(n));
  const o = P("- primo secondo terzo quarto quinto sesto settimo ottavo nono decimo"), ora = (a: number) => (a === 1 ? "l'una" : `le ${w(a)}`);
  J.it = {
    wort: w,
    ord: (n) => (n < 11 ? o[n] : n === 1000 ? "millesimo" : n % 100 === 10 ? `${goli(n - 10)}decimo` : n % 100 === 1 ? `${goli(n - 1).slice(0, -1)}unesimo` : `${n % 100 === 13 || !/(tre|sei)$/.test(goli(n)) ? goli(n).slice(0, -1) : goli(n)}esimo`),
    uhr: uhr(ora, (a) => `${ora(a)} e un quarto`, (a) => `${ora(a)} e mezza`, (_, b) => `${ora(b)} meno un quarto`),
    preis: preis((n) => `${n === 1 ? "un" : w(n)} euro`, (n) => (n === 1 ? "un centesimo" : `${w(n)} centesimi`), " e "),
  };
}
{
  const p: Pravila = {
    e: P("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve"),
    z: Z("veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa"), h: H("cien doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos"),
    ze: (a, b, d) => (d === 2 ? `veinti${({ dos: "dós", tres: "trés", seis: "séis" } as Record<string, string>)[b] ?? b}` : `${a} y ${b}`), hr: (a, b, h) => `${h === 1 ? "ciento" : a} ${b}`,
    t: (k) => (k === 1 ? "mil" : `${un(do999(p, k))} mil`), mio: "un millón",
  };
  const un = (x: string) => x.replace(/veintiuno$/, "veintiún").replace(/uno$/, "un");
  const w = zapis(p), ora = (a: number) => (a === 1 ? "la una" : `las ${w(a)}`);
  const oe = P("- primero segundo tercero cuarto quinto sexto séptimo octavo noveno décimo undécimo duodécimo decimotercero decimocuarto decimoquinto decimosexto decimoséptimo decimoctavo decimonoveno");
  const oz = Z("vigésimo trigésimo cuadragésimo quincuagésimo sexagésimo septuagésimo octogésimo nonagésimo"), oh = H("centésimo ducentésimo tricentésimo cuadringentésimo quingentésimo sexcentésimo septingentésimo octingentésimo noningentésimo");
  J.es = {
    wort: w,
    ord: (n) => { if (n >= 1000) return "milésimo"; const r = n % 100; return [oh[Math.floor(n / 100)], r < 20 ? (r ? oe[r] : "") : oz[Math.floor(r / 10)], r >= 20 && r % 10 ? oe[r % 10] : ""].filter(Boolean).join(" "); },
    uhr: uhr(ora, (a) => `${ora(a)} y cuarto`, (a) => `${ora(a)} y media`, (_, b) => `${ora(b)} menos cuarto`),
    preis: preis((n) => `${un(w(n))} euro${n === 1 ? "" : "s"}`, (n) => `${un(w(n))} céntimo${n === 1 ? "" : "s"}`, " con "),
  };
}
{
  const e = P("zero um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezasseis dezassete dezoito dezanove"), i: Spoj = (a, b) => `${a} e ${b}`;
  const p: Pravila = {
    e, z: Z("vinte trinta quarenta cinquenta sessenta setenta oitenta noventa"), h: H("cem duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos"),
    ze: i, hr: (a, b, h) => `${h === 1 ? "cento" : a} e ${b}`, t: (k) => (k === 1 ? "mil" : `${do999(p, k)} mil`), tr: (a, b, _, r) => (r <= 100 || r % 100 === 0 ? `${a} e ${b}` : `${a} ${b}`), mio: "um milhão",
  };
  const w = zapis(p), f = zamijeni(e, { 1: "uma", 2: "duas" }), o9 = P("- primeiro segundo terceiro quarto quinto sexto sétimo oitavo nono");
  const oz = P("- décimo vigésimo trigésimo quadragésimo quinquagésimo sexagésimo septuagésimo octogésimo nonagésimo"), oh = H("centésimo ducentésimo tricentésimo quadringentésimo quingentésimo sexcentésimo septingentésimo octingentésimo noningentésimo");
  J.pt = {
    wort: w,
    ord: (n) => { if (n >= 1000) return "milésimo"; const r = n % 100, d = Math.floor(r / 10), u = r % 10; return [oh[Math.floor(n / 100)], d ? oz[d] : "", u ? o9[u] : ""].filter(Boolean).join(" "); },
    uhr: uhr((a) => (a === 1 ? "uma hora" : `${f[a]} horas`), (a) => `${f[a]} e um quarto`, (a) => `${f[a]} e meia`, (_, b) => `um quarto para ${b === 1 ? "a" : "as"} ${f[b]}`),
    preis: preis((n) => `${w(n)} euro${n === 1 ? "" : "s"}`, (n) => `${w(n)} cêntimo${n === 1 ? "" : "s"}`, " e "),
  };
}
{
  const e = P("zero u dos tres quatre cinc sis set vuit nou deu onze dotze tretze catorze quinze setze disset divuit dinou");
  const p: Pravila = {
    e, z: Z("vint trenta quaranta cinquanta seixanta setanta vuitanta noranta"), h: e.slice(0, 10).map((x, i) => (i > 1 ? `${x}-cents` : i ? "cent" : "")),
    ze: (a, b, d) => (d === 2 ? `vint-i-${b}` : `${a}-${b}`), t: (k) => (k === 1 ? "mil" : `${un(do999(p, k))} mil`), mio: "un milió",
  };
  const un = (x: string) => x.replace(/(^|[ -])u$/, "$1un");
  const w = zapis(p), f = zamijeni(e, { 1: "una", 2: "dues" }), de = (b: number) => (b === 1 || b === 11 ? `d'${f[b]}` : `de ${f[b]}`);
  const t: Record<string, string> = { u: "unè", cinc: "cinquè", nou: "novè", deu: "desè", dinou: "dinovè" };
  J.ca = {
    wort: w,
    ord: (n) => P("- primer segon tercer quart")[n] ?? zadnja(w(n), t, (x) => `${x.replace(/cents$/, "cent").replace(/[ea]$/, "")}è`),
    uhr: uhr((a) => (a === 1 ? "la una" : `les ${f[a]}`), (_, b) => `un quart ${de(b)}`, (_, b) => `dos quarts ${de(b)}`, (_, b) => `tres quarts ${de(b)}`),
    preis: preis((n) => `${un(w(n))} euro${n === 1 ? "" : "s"}`, (n) => `${un(w(n))} cèntim${n === 1 ? "" : "s"}`, " i "),
  };
}
{
  const e = P("zero unu doi trei patru cinci șase șapte opt nouă zece unsprezece doisprezece treisprezece paisprezece cincisprezece șaisprezece șaptesprezece optsprezece nouăsprezece");
  const f = zamijeni(e, { 1: "una", 2: "două", 12: "douăsprezece" });
  const p: Pravila = {
    e, z: Z("douăzeci treizeci patruzeci cincizeci șaizeci șaptezeci optzeci nouăzeci"), h: f.slice(0, 10).map((x, i) => (i > 1 ? `${x} sute` : i ? "o sută" : "")),
    ze: (a, b) => `${a} și ${b}`, t: (k) => (k === 1 ? "o mie" : `${do999(p, k, f)} ${odDe(k)}mii`), mio: "un milion",
  };
  // „de“ ispred imenice od 20 naviše (osim 101–119)
  const odDe = (n: number) => (n >= 20 && (n % 100 === 0 || n % 100 >= 20) ? "de " : "");
  const w = zapis(p), ora = zamijeni(f, { 1: "unu" });
  const lea = (x: string) => (x === "opt" || x === "patru" || x === "unu" ? `${x.replace(/u$/, "")}ulea` : `${x.replace(/ă$/, "ă").replace(/sute$/, "sute")}lea`);
  J.ro = {
    wort: w,
    ord: (n) => (n === 1 ? "primul" : `al ${zadnja(w(n), {}, lea)}`),
    uhr: uhr((a) => `ora ${ora[a]}`, (a) => `${ora[a]} și un sfert`, (a) => `${ora[a]} și jumătate`, (_, b) => `${ora[b]} fără un sfert`),
    preis: preis((n) => (n === 1 ? "un euro" : `${w(n)} ${odDe(n)}euro`), (n) => (n === 1 ? "un cent" : `${w(n)} ${odDe(n)}cenți`), " și "),
  };
}
{
  const e = P("nihil unus duo tres quattuor quinque sex septem octo novem decem undecim duodecim tredecim quattuordecim quindecim sedecim septendecim duodeviginti undeviginti");
  const n0 = zamijeni(e, { 1: "unum", 3: "tria" });
  const p: Pravila = {
    e, z: Z("viginti triginta quadraginta quinquaginta sexaginta septuaginta octoginta nonaginta"), h: H("centum ducenti trecenti quadringenti quingenti sescenti septingenti octingenti nongenti"),
    t: (k) => (k === 1 ? "mille" : `${do999(p, k, n0).replace(/(cent|gent)i\b/, "$1a")} milia`), mio: "decies centena milia",
  };
  const w = zapis(p), o = P("-|primus|secundus|tertius|quartus|quintus|sextus|septimus|octavus|nonus|decimus|undecimus|duodecimus|tertius decimus|quartus decimus|quintus decimus|sextus decimus|septimus decimus|duodevicesimus|undevicesimus");
  const oz = Z("vicesimus tricesimus quadragesimus quinquagesimus sexagesimus septuagesimus octogesimus nonagesimus"), oh = ["", "centesimus", ...p.h.slice(2).map((x) => x.replace(/i$/, "esimus"))];
  const hor = (a: number) => `hora ${o[a].replace(/us$/, "a")}`;
  J.la = {
    wort: w,
    ord: (n) => { if (n >= 1000) return "millesimus"; const r = n % 100; return [oh[Math.floor(n / 100)], r < 20 ? (r ? o[r] : "") : oz[Math.floor(r / 10)], r >= 20 && r % 10 ? o[r % 10] : ""].filter(Boolean).join(" "); },
    uhr: uhr(hor, (a) => `${hor(a)} et quadrans`, (a) => `${hor(a)} et dimidia`, (_, b) => `quadrans ante horam ${o[b].replace(/us$/, "am")}`),
    preis: preis((n) => `${w(n)} euro`, (n) => `${w(n)} centesim${n === 1 ? "us" : "i"}`, " et "),
  };
}

// ==================== germanski ====================
{
  const e = P("nul een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien zestien zeventien achttien negentien");
  const p: Pravila = {
    e, z: Z("twintig dertig veertig vijftig zestig zeventig tachtig negentig"), h: e.slice(0, 10).map((x, i) => (i > 1 ? `${x}honderd` : i ? "honderd" : "")),
    ze: (a, b) => `${b}${b.endsWith("e") ? "ën" : "en"}${a}`, hr: zajedno, t: (k) => (k === 1 ? "duizend" : `${do999(p, k)}duizend`), mio: "een miljoen",
  };
  const w = zapis(p), o: Record<number, string> = { 1: "eerste", 3: "derde", 8: "achtste" };
  J.nl = {
    wort: w,
    ord: (n) => { const r = n % 100; return !r || r >= 20 ? `${w(n)}ste` : (n > 100 ? w(n - r) : "") + (o[r] ?? `${e[r]}de`); },
    uhr: uhr((a) => `${w(a)} uur`, (a) => `kwart over ${w(a)}`, (_, b) => `half ${w(b)}`, (_, b) => `kwart voor ${w(b)}`),
    preis: preis((n) => `${w(n)} euro`, (n) => `${w(n)} cent`, " en "),
  };
}
{
  const e = P("null eent zwee dräi véier fënnef sechs siwen aacht néng zéng eelef zwielef dräizéng véierzéng fofzéng siechzéng siwwenzéng uechtzéng nonzéng");
  const p: Pravila = {
    // n-pravilo: „an“ gubi n ispred v, f, s
    e, z: Z("zwanzeg drësseg véierzeg fofzeg sechzeg siwwenzeg achtzeg nonzeg"), h: e.slice(0, 10).map((x, i) => (i > 1 ? `${x}honnert` : i ? "honnert" : "")),
    ze: (a, b) => `${b.replace(/eent$/, "een")}a${/^[vfs]/.test(a) ? "" : "n"}${a}`, hr: zajedno, t: (k) => (k === 1 ? "dausend" : `${do999(p, k).replace(/eent$/, "een")}dausend`), mio: "eng Millioun",
  };
  const w = zapis(p), f = zamijeni(e, { 1: "eng", 2: "zwou" }), o: Record<number, string> = { 1: "éischten", 3: "drëtten", 8: "aachten" }, een = (n: number) => w(n).replace(/eent$/, "een");
  J.lb = {
    wort: w,
    ord: (n) => { const r = n % 100; return !r || r >= 20 ? `${w(n)}sten` : (n > 100 ? w(n - r) : "") + (o[r] ?? `${e[r]}ten`); },
    uhr: uhr((a) => `${f[a]} Auer`, (a) => `Véierel op ${f[a]}`, (_, b) => `hallwer ${f[b]}`, (_, b) => `Véierel vir ${f[b]}`),
    preis: preis((n) => `${een(n)} Euro`, (n) => `${een(n)} Cent`, " an "),
  };
}
{
  const e = P("nul en to tre fire fem seks syv otte ni ti elleve tolv tretten fjorten femten seksten sytten atten nitten"), et = zamijeni(e, { 1: "et" });
  const p: Pravila = {
    e, z: Z("tyve tredive fyrre halvtreds tres halvfjerds firs halvfems"), h: et.slice(0, 10).map((x, i) => (i ? `${x} hundrede` : "")),
    ze: (a, b) => `${b}og${a}`, hr: (a, b) => `${a} og ${b}`, t: (k) => `${do999(p, k, k === 1 ? et : e)} tusind`, tr: (a, b, _, r) => (r < 100 ? `${a} og ${b}` : `${a} ${b}`), mio: "en million",
  };
  const w = zapis(p);
  J.da = {
    wort: w,
    ord: redni(p, P("- første anden tredje fjerde femte sjette syvende ottende niende tiende ellevte tolvte trettende fjortende femtende sekstende syttende attende nittende"),
      Z("tyvende tredivte fyrretyvende halvtredsindstyvende tresindstyvende halvfjerdsindstyvende firsindstyvende halvfemsindstyvende"), p.h, "tusinde"),
    uhr: uhr((a) => `klokken ${et[a]}`, (a) => `kvart over ${et[a]}`, (_, b) => `halv ${et[b]}`, (_, b) => `kvart i ${et[b]}`),
    preis: preis((n) => `${w(n)} euro`, (n) => `${w(n)} cent`, " og "),
  };
  const red = J.da.ord, o9 = (u: number) => e[u];
  J.da.ord = (n) => {   // desetice: jedinica ispred (enogtyvende); „og“ iza stotica
    const r = n % 100;
    if (n >= 1000 || !r) return red(n);
    const kraj = r < 20 || r % 10 === 0 ? red(r) : `${o9(r % 10)}og${red(r - (r % 10))}`;
    return n > 100 ? `${p.h[Math.floor(n / 100)]} og ${kraj}` : kraj;
  };
}
{
  const e = P("null en to tre fire fem seks sju åtte ni ti elleve tolv tretten fjorten femten seksten sytten atten nitten"), et = zamijeni(e, { 1: "ett" });
  const p: Pravila = {
    e, z: Z("tjue tretti førti femti seksti sytti åtti nitti"), h: e.slice(0, 10).map((x, i) => (i > 1 ? `${x} hundre` : i ? "hundre" : "")),
    ze: zajedno, hr: (a, b) => `${a} og ${b}`, t: (k) => (k === 1 ? "tusen" : `${do999(p, k, et)} tusen`), tr: (a, b, _, r) => (r < 100 ? `${a} og ${b}` : `${a} ${b}`), mio: "en million",
  };
  const w = zapis(p), o = P("- første andre tredje fjerde femte sjette sjuende åttende niende tiende ellevte tolvte trettende fjortende femtende sekstende syttende attende nittende");
  J.nb = {
    wort: w,
    ord: redni({ ...p, h: p.h.map((x) => x && `${x} og`) }, o, p.z.map((x, i) => x && (i === 2 ? "tjuende" : `${x}ende`)), p.h.map((x) => x && `${x}de`), "tusende", false, ""),
    uhr: uhr((a) => `klokka ${et[a]}`, (a) => `kvart over ${et[a]}`, (_, b) => `halv ${et[b]}`, (_, b) => `kvart på ${et[b]}`),
    preis: preis((n) => `${w(n)} euro`, (n) => `${w(n)} cent`, " og "),
  };
}
{
  const e = P("noll ett två tre fyra fem sex sju åtta nio tio elva tolv tretton fjorton femton sexton sjutton arton nitton");
  const p: Pravila = {
    e, z: Z("tjugo trettio fyrtio femtio sextio sjuttio åttio nittio"), h: e.slice(0, 10).map((x, i) => (i > 1 ? `${x}hundra` : i ? "hundra" : "")),
    ze: zajedno, hr: zajedno, t: (k) => (k === 1 ? "tusen" : `${do999(p, k)} tusen`), mio: "en miljon",
    tr: (x, y, _, r) => `${x} ${r >= 100 && r < 200 ? "ett" : ""}${y}`,
  };
  const w = zapis(p), en = (n: number) => w(n).replace(/ett$/, "en");
  J.sv = {
    wort: w,
    ord: redni(p, P("- första andra tredje fjärde femte sjätte sjunde åttonde nionde tionde elfte tolfte trettonde fjortonde femtonde sextonde sjuttonde artonde nittonde"), p.z.map((x) => x && `${x}nde`), p.h.map((x) => x && `${x}de`), "tusende", false, "", ""),
    uhr: uhr((a) => `klockan ${w(a)}`, (a) => `kvart över ${w(a)}`, (_, b) => `halv ${w(b)}`, (_, b) => `kvart i ${w(b)}`),
    preis: preis((n) => `${en(n)} euro`, (n) => `${en(n)} cent`, " och "),
  };
}
{
  const e = P("núll einn tveir þrír fjórir fimm sex sjö átta níu tíu ellefu tólf þrettán fjórtán fimmtán sextán sautján átján nítján");
  const hk = zamijeni(e, { 1: "eitt", 2: "tvö", 3: "þrjú", 4: "fjögur" }), kv = zamijeni(e, { 1: "ein", 2: "tvær", 3: "þrjár", 4: "fjórar" });
  const veza: Spoj = (a, b, _, r) => (r <= 20 || (r < 100 && r % 10 === 0) || r % 100 === 0 ? `${a} og ${b}` : `${a} ${b}`);
  const p: Pravila = {
    e, z: Z("tuttugu þrjátíu fjörutíu fimmtíu sextíu sjötíu áttatíu níutíu"), h: hk.slice(0, 10).map((x, i) => (i > 1 ? `${x} hundruð` : i ? "hundrað" : "")),
    ze: (a, b) => `${a} og ${b}`, hr: veza, tr: veza, t: (k) => (k === 1 ? "þúsund" : `${do999(p, k, hk)} þúsund`), mio: "ein milljón",
  };
  const w = zapis(p), o = P("- fyrsti annar þriðji fjórði fimmti sjötti sjöundi áttundi níundi tíundi ellefti tólfti þrettándi fjórtándi fimmtándi sextándi sautjándi átjándi nítjándi");
  const oz = Z("tuttugasti þrítugasti fertugasti fimmtugasti sextugasti sjötugasti áttugasti nítugasti"), jed = (n: number) => n % 10 === 1 && n % 100 !== 11;
  J.is = {
    wort: w,
    ord: (n) => {
      if (n >= 1000) return "þúsundasti";
      const h = Math.floor(n / 100), r = n % 100, kraj = r < 20 ? (r ? o[r] : "") : oz[Math.floor(r / 10)] + (r % 10 ? ` og ${o[r % 10]}` : "");
      const s = h ? `${h > 1 ? `${hk[h]} ` : ""}hundraðasti` : "";
      return s && kraj ? (r <= 20 || r % 10 === 0 ? `${s} og ${kraj}` : `${s} ${kraj}`) : s || kraj;
    },
    uhr: uhr((a) => `klukkan ${hk[a]}`, (a) => `korter yfir ${hk[a]}`, (_, b) => `hálf ${hk[b]}`, (_, b) => `korter í ${hk[b]}`),
    preis: preis((n) => `${do999(p, n, kv)} ${jed(n) ? "evra" : "evrur"}`, (n) => `${do999(p, n, hk)} sent`, " og "),
  };
}

// ==================== irski, malteški ====================
{
  const e9 = P("náid|haon|dó|trí|ceathair|cúig|sé|seacht|hocht|naoi"), c9 = P("- aon dhá trí ceithre cúig sé seacht ocht naoi");   // a haon (brojanje) · dhá euro (uz imenicu)
  const e = [...e9.map((x) => `a ${x}`), "a deich", ...e9.slice(1).map((x, i) => `a ${x} ${i === 1 ? "dhéag" : "déag"}`)];
  const mh = (k: number) => (k < 7 ? "mhíle" : "míle");
  const p: Pravila = {
    e, z: Z("fiche tríocha daichead caoga seasca seachtó ochtó nócha"), h: c9.map((x, i) => (i === 0 ? "" : i === 1 ? "céad" : `${x} ${i < 7 ? "chéad" : "gcéad"}`)),
    t: (k) => { // imenica stoji unutar broja: dhá mhíle dhéag, trí mhíle is fiche
      const h = Math.floor(k / 100), r = k % 100, u = r % 10, d = Math.floor(r / 10), s = h ? `${p.h[h]} ` : "";
      if (k === 1) return "míle";
      if (!r) return `${s}míle`;
      if (r === 10) return `${s}deich míle`;
      if (r < 10) return `${s}${h ? "is " : ""}${c9[u]} ${mh(u)}`;
      if (r < 20) return `${s}${c9[u]} ${mh(u)} dhéag`;
      return u ? `${s}${c9[u]} ${mh(u)} is ${p.z[d]}` : `${s}${p.z[d]} míle`;
    }, mio: "milliún",
  };
  const w = zapis(p), o = P("- t-aonú dóú tríú ceathrú cúigiú séú seachtú t-ochtú naoú"), oz = P("- deichiú fichiú tríochadú daicheadú caogadú seascadú seachtódú t-ochtódú nóchadú");
  const uz = (n: number, im: string, dh: string) => {
    const r = n % 100, u = r % 10, d = Math.floor(r / 10), s = n > 100 && r ? "céad is " : "";
    if (n === 1) return `${im} amháin`;
    if (!r) return `${w(n)} ${im}`;
    if (r === 10) return `${s}deich ${im}`;
    return s + (r < 10 ? `${c9[u]} ${im}` : r < 20 ? `${c9[u]} ${im} ${dh}` : u ? `${c9[u]} ${im} is ${p.z[d]}` : `${p.z[d]} ${im}`);
  };
  J.ga = {
    wort: w,
    ordBis: 100,
    ord: (n) => {
      if (n === 1) return "an chéad cheann";
      if (n === 2) return "an dara ceann";
      if (n >= 100) return "an céadú ceann";
      const d = Math.floor(n / 10), u = n % 10;
      return !u ? `an ${oz[d]} ceann` : `an ${o[u]} ceann${d === 1 ? " déag" : d ? ` is ${p.z[d]}` : ""}`;
    },
    uhr: uhr((a) => `${a === 12 ? "a dó dhéag" : e[a]} a chlog`, (a) => `ceathrú tar éis ${e[a]}`, (a) => `leathuair tar éis ${e[a]}`, (_, b) => `ceathrú chun ${e[b]}`),
    preis: preis((n) => uz(n, "euro", "dhéag"), (n) => uz(n, "cent", "déag"), " agus "),
  };
}
{
  const e = P("żero wieħed tnejn tlieta erbgħa ħamsa sitta sebgħa tmienja disgħa għaxra ħdax tnax tlettax erbatax ħmistax sittax sbatax tmintax dsatax"), i: Spoj = (a, b) => `${a} u ${b}`;
  const kr = P("- wieħed żewġ tliet erba’ ħames sitt seba’ tmien disa’ għaxar"), el = P("- - - tlitt erbat ħamest sitt sebat tmint disat għaxart");
  const p: Pravila = {
    e, z: Z("għoxrin tletin erbgħin ħamsin sittin sebgħin tmenin disgħin"), h: kr.slice(0, 10).map((x, k) => (k > 2 ? `${x} mija` : k === 2 ? "mitejn" : k ? "mija" : "")),
    ze: (a, b) => `${b} u ${a}`, hr: i, tr: (a, b, _, r) => (r <= 100 || r % 100 === 0 ? `${a} u ${b}` : `${a} ${b}`), mio: "miljun",
    t: (k) => (k === 1 ? "elf" : k === 2 ? "elfejn" : k <= 10 ? `${el[k]} elef` : k % 100 === 0 ? `${p.h[k / 100].replace(/mija$/, "mitt")} elf` : k % 100 > 10 && k % 100 < 20 ? `${do999(p, k)}-il elf` : `${do999(p, k)} elf`),
  };
  const w = zapis(p);
  // član se stapa sa suglasnikom: it-tieni, ir-raba’, l-għaxar
  const cl = (x: string) => (/^(għ|[aeiou])/.test(x) ? `l-${x}` : /^(ċ|d|n|r|s|t|x|ż|z)/.test(x) ? `i${x[0]}-${x}` : `il-${x}`);
  const o = P("- ewwel tieni tielet raba’ ħames sitt seba’ tmien disa’ għaxar"), ora = (a: number) => (a === 1 ? "is-siegħa" : a === 2 ? "is-sagħtejn" : cl(e[a]));
  const uz = (n: number, jd: string, mnz: string) => { const r = n % 100; if (n === 1) return `${jd} wieħed`; if (n <= 10) return `${kr[n]} ${mnz}`; return r > 10 && r < 20 ? `${w(n)}-il ${jd}` : n % 100 === 0 ? `mitt ${jd}` : `${w(n)} ${jd}`; };
  J.mt = {
    wort: w, ordBis: 100, ord: (n) => cl(o[n] ?? w(n)),
    uhr: uhr(ora, (a) => `${ora(a)} u kwart`, (a) => `${ora(a)} u nofs`, (_, b) => `${ora(b)} neqsin kwart`),
    preis: preis((n) => uz(n, "ewro", "ewro"), (n) => uz(n, "ċenteżmu", "ċenteżmi"), " u "),
  };
}

export const BROJEVI: Record<string, Brojevi> = J;
