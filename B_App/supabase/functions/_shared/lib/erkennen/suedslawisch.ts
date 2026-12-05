// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03b (odluke Kresimira 6. 12. 2026): zajednička osnova južnoslavenskih modula prepoznavanja (hr, sr, bs, sl).
//   kvačice: upis bez kvačica je TOČAN (cevapcici = ćevapčići, sljiva = šljiva); đ = d = dj (Djakovo = Đakovo)
//   ćirilica = latinica (Загреб = Zagreb; љ = lj, њ = nj, џ = dž)
//   ekavica / ijekavica: isti kostur (mleko = mlijeko, reka = rijeka) – opcija `jat`
//   padeži i množina: bez nastavka (Zagrebu = Zagreb, Splitom = Split) – opcija `endungen`
//   zvuk: suglasnički kostur (samo za „Meinst du?“)
import type { SprachModul } from "./modul.ts";

const KYRILL: Record<string, string> = {
  а: "a", б: "b", в: "v", г: "g", д: "d", ђ: "đ", е: "e", ж: "ž", з: "z", и: "i", ј: "j", к: "k", л: "l", љ: "lj", м: "m",
  н: "n", њ: "nj", о: "o", п: "p", р: "r", с: "s", т: "t", ћ: "ć", у: "u", ф: "f", х: "h", ц: "c", ч: "č", џ: "dž", ш: "š",
};

type Optionen = { jat: boolean; endungen: RegExp };

export function suedslawisch(id: string, o: Optionen): SprachModul {
  function normalisieren(s: string): string {
    let t = s.toLowerCase().trim();
    t = t.replace(/[а-яђјљњћџ]/g, (c) => KYRILL[c] ?? c);
    t = t.replace(/đ/g, "d").replace(/dj/g, "d"); // đ = d = dj
    t = t.normalize("NFD").replace(/[̀-ͯ]/g, ""); // č ć → c, š → s, ž → z
    t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’«»()[\]{}&*]/g, " "); // + i # ostaju (C, C++, C#)
    t = t.replace(/\s+/g, " ").trim();
    return t;
  }
  const leicht = (s: string) => normalisieren(s).replace(/ /g, "");
  function skelett(s: string): string {
    let t = leicht(s);
    if (o.jat) t = t.replace(/ije/g, "e").replace(/je/g, "e"); // ijekavica = ekavica
    t = t.replace(/(.)\1+/g, "$1"); // udvojena slova
    return t;
  }
  function stamm(sk: string): string {
    const m = sk.match(o.endungen);
    return m ? m[1] : sk;
  }
  // suglasnički kostur: prvo slovo + suglasnici
  function klang(s: string): string {
    const sk = skelett(s).replace(/[^a-z]/g, "");
    return sk ? sk[0] + sk.slice(1).replace(/[aeiou]/g, "") : "";
  }
  // ključ moderacije: kostur bez nastavka – cevapi / ćevapi / ћевапи / ćevapa, mleko / mlijeko su jedan prijedlog
  const schluessel = (s: string) => stamm(skelett(s));
  return { id, normalisieren, leicht, skelett, stamm, klang, kurzVariante: true, schluessel };
}

// nastavci padeža i množine (najdulji prvi; ostaje barem 3 slova)
export const ENDUNGEN_HR = /^(.{3,}?)(ovima|evima|ama|ima|ovi|evi|ova|eva|om|em|og|oj|a|e|i|o|u)$/;
export const ENDUNGEN_SL = /^(.{3,}?)(ami|ih|im|ov|ev|om|em|ah|ma|a|e|i|o|u)$/;
