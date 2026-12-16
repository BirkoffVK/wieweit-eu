// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 92-03 (odluka Kresimira 15. 12. 2026, O12): pismo nije prepreka – unos latinicom za popis na ćirilici, grčkom, armenskom ili gruzijskom
// (i obrnuto) prihvaća se odmah, ako vodi na točno jedan odgovor („Moskva“ / „Moskwa“ = Москва, „Athina“ = Αθήνα, „Tbilisi“ = თბილისი).
// Jezgra (erkennen.ts) ovo koristi samo kad su unos i naziv na RAZLIČITOM pismu – latinični popis s latiničnim unosom ostaje kakav je bio.
//   latinica()  standardna transliteracija (ru/uk/bg/mk/sr/be, grčki, armenski, gruzijski), dijakritika ostaje (ž, č)
//   latKostur() usporedba: bez dijakritike i razmaka, izjednačene česte inačice transliteracije
//               (w = v, kh = h, ch = č = c, sh = š = s, zh = ž = z, ts = c, j = y = i, ou = u, th = t, ph = f, x = ks, q = k, udvojena slova)

const KYRILL: Record<string, string> = {
  а: "a", б: "b", в: "v", г: "g", ґ: "g", д: "d", ђ: "dj", ѓ: "g", е: "e", ё: "e", є: "ye", ж: "zh", з: "z", ѕ: "dz", и: "i", і: "i", ї: "yi",
  й: "y", ј: "j", к: "k", ќ: "k", л: "l", љ: "lj", м: "m", н: "n", њ: "nj", о: "o", п: "p", р: "r", с: "s", т: "t", ћ: "c", у: "u", ў: "u",
  ф: "f", х: "kh", ц: "ts", ч: "ch", џ: "dz", ш: "sh", щ: "shch", ъ: "", ы: "y", ь: "", э: "e", ю: "yu", я: "ya",
};
const GRIECH: Record<string, string> = {
  α: "a", β: "v", γ: "g", δ: "d", ε: "e", ζ: "z", η: "i", θ: "th", ι: "i", κ: "k", λ: "l", μ: "m", ν: "n", ξ: "x", ο: "o", π: "p",
  ρ: "r", σ: "s", ς: "s", τ: "t", υ: "y", φ: "f", χ: "ch", ψ: "ps", ω: "o",
};
const ARMEN: Record<string, string> = {
  ա: "a", բ: "b", գ: "g", դ: "d", ե: "e", զ: "z", է: "e", ը: "y", թ: "t", ժ: "zh", ի: "i", լ: "l", խ: "kh", ծ: "ts", կ: "k", հ: "h",
  ձ: "dz", ղ: "gh", ճ: "ch", մ: "m", յ: "y", ն: "n", շ: "sh", ո: "o", չ: "ch", պ: "p", ջ: "j", ռ: "r", ս: "s", վ: "v", տ: "t", ր: "r",
  ց: "ts", ւ: "v", փ: "p", ք: "k", և: "ev", օ: "o", ֆ: "f",
};
const GEORG: Record<string, string> = {
  ა: "a", ბ: "b", გ: "g", დ: "d", ე: "e", ვ: "v", ზ: "z", თ: "t", ი: "i", კ: "k", ლ: "l", მ: "m", ნ: "n", ო: "o", პ: "p", ჟ: "zh",
  რ: "r", ს: "s", ტ: "t", უ: "u", ფ: "p", ქ: "k", ღ: "gh", ყ: "q", შ: "sh", ჩ: "ch", ც: "ts", ძ: "dz", წ: "ts", ჭ: "ch", ხ: "kh", ჯ: "j", ჰ: "h",
};
const ZEICHEN: Record<string, string> = { ...KYRILL, ...GRIECH, ...ARMEN, ...GEORG };

const FREMD = /[Ͱ-Ͽἀ-῿Ѐ-ӿ԰-֏Ⴀ-ჿ]/;

/** naziv sadrži ćirilicu, grčki, armenski ili gruzijski */
export const nichtLatein = (s: string): boolean => FREMD.test(s);

export function latinica(s: string): string {
  let t = s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").normalize("NFC"); // grčki naglasci, й → и + ˘ se vraća
  t = t.replace(/ου/g, "u").replace(/ու/g, "u"); // grčki i armenski dvoznak za u
  return t.replace(/[^\s]/g, (c) => ZEICHEN[c] ?? c);
}

export function latKostur(s: string): string {
  let t = latinica(s).normalize("NFD").replace(/[̀-ͯ]/g, ""); // č → c, š → s, ž → z, ä → a
  t = t.replace(/[^a-z0-9]/g, "");
  t = t.replace(/shch/g, "s").replace(/kh/g, "h").replace(/gh/g, "g").replace(/ch/g, "c").replace(/sh/g, "s").replace(/zh/g, "z");
  t = t.replace(/ts/g, "c").replace(/tz/g, "c").replace(/dz/g, "z").replace(/th/g, "t").replace(/ph/g, "f").replace(/ck/g, "k");
  t = t.replace(/ou/g, "u").replace(/w/g, "v").replace(/x/g, "ks").replace(/q/g, "k").replace(/[jy]/g, "i");
  return t.replace(/(.)\1+/g, "$1");
}
