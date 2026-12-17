// Kavkaz (az-ISTOK): uklanjanje Ukrajine iz tekstova pitanja (az, ka, hy) – 17. 12. 2026
// node _tmp/kavkaz_pregled/tekstovi.mjs  → novi_tekstovi.json + razlike.txt
import fs from "node:fs";
const dir = "_tmp/kavkaz_pregled/";
const F = JSON.parse(fs.readFileSync(dir + "fragen.json", "utf8"));

const pravila = {
  az: [
    [/, Ermənistan və ya Ukraynada/gu, " və ya Ermənistanda"],
    [/Ukrayna\p{L}*, /gu, ""],
    [/Ukraynada və ya Qafqazda/gu, "Qafqazda"],
    [/Qafqazda və ya Ukraynada/gu, "Qafqazda"],
    [/\bdörd\b/gu, "üç"],
    [/\bDörd\b/gu, "Üç"],
  ],
  ka: [
    [/, უკრაინა\)/gu, ")"],
    [/უკრაინ\p{L}*, /gu, ""],
    [/ოთხივე/gu, "სამივე"],
    [/ოთხიდან/gu, "სამიდან"],
    [/ოთხი/gu, "სამი"],
    [/ოთხ /gu, "სამ "],
  ],
  hy: [
    [/, Ուկրաին\p{L}* կամ /gu, " կամ "],
    [/Ուկրաին\p{L}*, /gu, ""],
    [/չորս/gu, "երեք"],
    [/Չորս/gu, "Երեք"],
  ],
};

// ručno: pitanja gdje Ukrajina nije samo u nabrajanju
const rucno = {
  "02.01.220": {
    az: ["Adını çək bu regionun böyük çaylarından (Kür və ya Araz) birinin birbaşa sahilində yerləşən şəhəri.", null],
    ka: ["დაასახელე ქალაქი, რომელიც უშუალოდ მდინარე მტკვრის ან არაქსის სანაპიროზე მდებარეობს.", null],
    hy: ["Նշիր քաղաք, որը անմիջապես գտնվում է տարածաշրջանի մեծ գետերից մեկի (Կուր կամ Արաքս) ափին։", null],
  },
  "03.02.220": {
    az: ["Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda sərnişin qatarlarının dayandığı şəhəri.", null],
    ka: ["დაასახელე ქალაქი საქართველოში, სომხეთში ან აზერბაიჯანში, სადაც ჩერდება სამგზავრო მატარებლები.", null],
    hy: ["Նշիր քաղաք Վրաստանում, Հայաստանում կամ Ադրբեջանում, որտեղ կանգնում են ուղևորատար գնացքները։", null],
  },
  "03.05.220": {
    az: ["Adını çək regionun şəhərlərindən birinin (Bakı, Tbilisi və ya İrəvan) metro stansiyasını.", null],
    ka: ["დაასახელე მეტროს სადგური რეგიონის ერთ-ერთ ქალაქში: ბაქო, თბილისი ან ერევანი.", null],
    hy: ["Նշիր մետրոյի կայարան տարածաշրջանի քաղաքներից մեկում՝ Բաքու, Թբիլիսի կամ Երևան։", null],
  },
  "11.02.71": {
    hy: [null, "Ընդունվում է մարդու մարմնի առանձին մկանի անվանումը (հայերեն, ռուսերեն, լատիներեն կամ տեղական անվանմամբ). ընդհանուր հասկացությունները, ինչպիսիք են «մկաններ» կամ «մկանային հյուսվածք», չեն ընդունվում։"],
  },
  "11.04.220": {
    az: ["Adını çək Qafqaz dağlarında vəhşi bitən dərman bitkisini.",
         "Regionun dağlarında (Böyük və Kiçik Qafqaz, Gürcüstan, Ermənistan və Azərbaycanın dağlıq rayonları) təbii bitən dərman bitkiləri qəbul edilir; yalnız bağlarda becərilən bitkilər qəbul edilmir."],
    ka: ["დაასახელე სამკურნალო მცენარე, რომელიც ველურად იზრდება კავკასიის მთებში.",
         "ჩაითვლება სამკურნალო მცენარეები, რომლებიც ბუნებრივად იზრდება რეგიონის მთებში (დიდი და მცირე კავკასიონი, საქართველოს, სომხეთისა და აზერბაიჯანის მთიანი რაიონები); მხოლოდ ბაღებში მოყვანილი მცენარეები არ ჩაითვლება."],
    hy: ["Նշիր դեղաբույս, որը բնականաբար աճում է Կովկասի լեռներում։",
         "Ընդունվում են դեղաբույսերը, որոնք բնականաբար աճում են տարածաշրջանի լեռներում (Մեծ և Փոքր Կովկաս, Հայաստանի, Վրաստանի և Ադրբեջանի լեռնային շրջաններ). բացառապես այգիներում աճեցվող բույսերը չեն ընդունվում։"],
  },
  "20.02.220": {
    az: ["Adını çək Qafqazda yaranmış it cinsini.", "Yalnız Qafqazda (Gürcüstan, Ermənistan, Azərbaycan) yetişdirilmiş cinslər sayılır."],
    ka: ["დაასახელე ძაღლის ჯიში, რომელიც კავკასიაში წარმოიშვა.", "მხოლოდ კავკასიაში (საქართველო, სომხეთი, აზერბაიჯანი) გამოყვანილი ჯიშები."],
    hy: ["Նշիր շան ցեղ, որը ծագում է Կովկասից։", "Միայն Կովկասում (Հայաստան, Վրաստան, Ադրբեջան) մշակված ցեղերը։"],
  },
  "24.04.220": {
    ka: [null, "ნებისმიერი ცოცხალი ენა, რომელზეც ლაპარაკობენ ამ სამი ქვეყნიდან ერთში მაინც (სახელმწიფო ან უმცირესობის ენა)."],
  },
  "20.04.220": {
    az: ["Adını çək Qafqazda və ya Xəzər dənizi yaxınlığında yaşayan vəhşi heyvanı.", null],
    ka: ["დაასახელე ველური ცხოველი, რომელიც ცხოვრობს კავკასიაში ან კასპიის ზღვის მახლობლად.", null],
    hy: ["Նշիր վայրի կենդանի, որն ապրում է Կովկասում կամ Կասպից ծովի մոտ։", null],
  },
  "21.02.220": {
    az: ["Adını çək Qafqazın yüksək dağ çəmənliklərində bitən çiçəyi.",
         "Yalnız regionun (Qafqaz, Gürcüstan, Ermənistan və ya Azərbaycan dağlarının) vəhşi dağ çəmənlik çiçəkləri sayılır; bağ çiçəkləri və ovalıq çiçəkləri sayılmır."],
    ka: ["დაასახელე ყვავილი, რომელიც იზრდება კავკასიის მაღალმთიან მდელოებზე.",
         "ითვლება მხოლოდ რეგიონის (კავკასია, საქართველოს, სომხეთისა და აზერბაიჯანის მთები) მთის მდელოების ველურად მზარდი ყვავილები; ბაღის ყვავილები და დაბლობის ყვავილები არ ითვლება."],
    hy: ["Նշիր ծաղիկ, որը աճում է Կովկասի բարձրալեռնային մարգագետիններում։",
         "Հաշվվում են միայն տարածաշրջանի լեռնային մարգագետինների վայրի ծաղիկները (Կովկաս, Վրաստանի, Հայաստանի կամ Ադրբեջանի լեռներ); այգու ծաղիկները և ցածրավայրերի ծաղիկները չեն հաշվվում։"],
  },
};

// usput: engleske riječi u ka/hy tekstovima
const usput = [
  ["ka", /poetesses/g, "პოეტი ქალები"],
  ["ka", /legendary/g, "ლეგენდარული"],
  ["hy", /ritual-ները/g, "ծիսակարգերը"],
  ["hy", /orbital կայան/g, "ուղեծրային կայան"],
];

const novo = [];
let razlike = "";
for (const r of F) {
  let fr = r.frage, gr = r.grenzen || "";
  const ru = rucno[r.code]?.[r.sprache];
  if (ru) { if (ru[0]) fr = ru[0]; if (ru[1]) gr = ru[1]; }
  for (const [re, z] of pravila[r.sprache] || []) { fr = fr.replace(re, z); gr = gr.replace(re, z); }
  for (const [sp, re, z] of usput) if (sp === r.sprache) { fr = fr.replace(re, z); gr = gr.replace(re, z); }
  if (fr !== r.frage || gr !== (r.grenzen || "")) {
    novo.push({ code: r.code, sprache: r.sprache, frage: fr, grenzen: gr || null });
    razlike += `${r.code} [${r.sprache}]\n  - ${r.frage} || ${r.grenzen || ""}\n  + ${fr} || ${gr}\n\n`;
  }
}
fs.writeFileSync(dir + "novi_tekstovi.json", JSON.stringify(novo, null, 1));
fs.writeFileSync(dir + "razlike.txt", razlike);
const ost = novo.filter((x) => /Ukrayn|უკრაინ|Ուկրաին|Karpat|კარპატ|Կարպատ|dörd|ოთხ|չորս|Dnepr|დნეპრ|Դնեպր/u.test(x.frage + x.grenzen));
console.log("izmijenjeno", novo.length, "pitanja", new Set(novo.map((x) => x.code)).size, "ostalo s Ukrajinom:", ost.map((x) => x.code + x.sprache).join(" "));
