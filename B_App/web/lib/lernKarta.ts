// Sprint 94-02 (Kresimir 16. 12. 2026, A_Doku/AC_Sprint/Sprint-94/94_Sprint_Lernen_karta.md): generator karte Lernena – shema gradskog
// prijevoza, NAŠA (nikakva tuđa karta). 94-02b (Kresimir, isti dan: „zauzima previše mjesta … gradovi su u pravilu unutar četverokuta,
// trase smiju vijugati“): karta je PRAVOKUTNIK, tarifne zone A1 → B2 su pravokutni prstenovi oko središta, 10 tematskih linija ide iz
// središta prema van i VIJUGA unutar svog sektora (korak = jedna stanica, smjerovi 0° / 45° / 90°), Brojevi su osmerokut u zoni A1.
// Svaki jezik drugačiji raspored (seed = jezik + broj), isti rezultat svaki put. Ime stanice = riječ iz lekcije (prednost imenica, bez
// ponavljanja); Brojevi bez imena ovdje (lern_brojevi_imena, 94-04). Bez DOM-a – admin generira, igra crta.

export const ZONEN = ["A1", "A2", "B1", "B2"] as const;
export const BROJEVI = "Z";
// boje linija kao na planu S-Bahna (linija = tema) – jedan izvor za igru i admin (components/lernen/konstanten.ts FARBEN)
export const LINIEN_FARBEN = ["#e2001a", "#0072bc", "#00a651", "#f39200", "#7b2c83", "#c8102e", "#00968f", "#8a6d3b", "#e5007d", "#4d5d6b"];
export const BROJEVI_FARBE = "#1d1d1b";
export const linijaBoja = (id: string) => (id === BROJEVI ? BROJEVI_FARBE : LINIEN_FARBEN[(Number(id) - 1 + LINIEN_FARBEN.length) % LINIEN_FARBEN.length]);

export type LernKartaUlazStanica = { id: string; linie: string; zone: string; nr: number; kods: string[] };
/** rijeci: šifra → [vrsta, lema na jeziku karte] */
export type LernKartaUlaz = { stanice: LernKartaUlazStanica[]; rijeci: Record<string, [string, string]> };
export type Tocka = [number, number];
export type LernKartaDaten = {
  w: number;
  h: number;
  centar: Tocka;
  r0: number; // polumjer središta (polazište svih linija)
  zonen: { zone: string; rx: number; ry: number }[]; // vanjski pravokutnik zone: pola širine / pola visine oko središta
  linije: { id: string; punkte: Tocka[]; zatvoreno?: boolean }[];
};
export type LernKartaStanica = { x: number; y: number; ime_kod: string | null };
export type LernKartaRezultat = { daten: LernKartaDaten; stanice: Record<string, LernKartaStanica> };

// 94-02c (Kresimir 16. 12.): razmak stanica +20 % (34 → 41), karta u istom omjeru veća; sve linije kreću iz iste točke u središtu
// 94-02d (Kresimir 16. 12.): središte je najgušće – zona A1 30 % veća i stanice u A1 30 % razmaknutije; vanjske zone iste širine (karta malo veća)
const A = 994; // pola širine karte (prsten B2)
const B = 680; // pola visine
const KORAK = 41; // razmak stanica
const R0 = 22; // središnja točka (crta se preko početaka linija)
const RUB = 90;
// vanjski rub zone kao udio karte (m = max(|x|/A, |y|/B)); B1 ima najviše stanica – najširi prsten
// (A1 274 → 356; A2 ostaje 255; B1 i B2 dijele vanjski pojas jednako – po 192, vidi kartaZona)
const GRANICE: Record<string, number> = { A1: 0.358, A2: 0.615, B1: 0.808, B2: 1 };
const RAZMAK_ZONE: Record<string, number> = { A1: 1.3 };
const M0 = 0.073; // početak linija (izvan središta)

// ---------- slučajni brojevi sa sjemenom (isti jezik + seed = ista karta) ----------
function hash(s: string): number {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619);
  return h >>> 0;
}
function zufall(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const rad = (g: number) => (g * Math.PI) / 180;
const smjer = (g: number): Tocka => {
  const v: Tocka = [Math.cos(rad(g)), Math.sin(rad(g))];
  return [Math.round(v[0] * 1e6) / 1e6, Math.round(v[1] * 1e6) / 1e6];
};
/** udaljenost od središta u „pravokutnoj“ mjeri: 1 = rub karte */
const mjera = (p: Tocka) => Math.max(Math.abs(p[0]) / A, Math.abs(p[1]) / B);
const plus = (p: Tocka, u: Tocka, d: number): Tocka => [p[0] + u[0] * d, p[1] + u[1] * d];

/** ime stanice: prva imenica lekcije koja još nije ime druge stanice, inače prva neiskorištena riječ */
function imeBiraj(kods: string[], rijeci: LernKartaUlaz["rijeci"], zauzeto: Set<string>): string | null {
  const slobodna = (k: string) => rijeci[k]?.[1] && !zauzeto.has(rijeci[k][1].toLowerCase());
  const k = kods.find((x) => rijeci[x]?.[0] === "imenica" && slobodna(x)) ?? kods.find(slobodna) ?? null;
  if (k) zauzeto.add(rijeci[k][1].toLowerCase());
  return k;
}

/**
 * Jedna linija: „kornjača“ iz središta prema van, jedna stanica = jedan korak. U svakoj zoni linija mora stići do ruba zone točno sa svojim
 * brojem stanica: kad je stanica malo – koraci naprijed (dulji); kad ih je puno – vijuga (koraci u stranu do granice sektora, pa natrag).
 * Bočni pomak ograničen udjelom udaljenosti od središta (sektor 45°); usporedni par u istom sektoru dijeli sektor (jedna strana svaka).
 */
function linijaPut(stanice: LernKartaUlazStanica[], d0: number, strana: -1 | 0 | 1, z: () => number) {
  const u = smjer(d0);
  const v: Tocka = [-u[1], u[0]]; // okomito (u stranu)
  // brzina rasta mjere duž osi (po jedinici duljine)
  const brzina = Math.max(Math.abs(u[0]) / A, Math.abs(u[1]) / B);
  let p: Tocka = plus([0, 0], u, M0 / brzina);
  if (strana) p = plus(p, v, strana * KORAK * 1.2);
  const punkte: Tocka[] = [[0, 0], p]; // iz zajedničke točke u središtu
  const polozaj: Record<string, Tocka> = {};
  let bocno = strana * KORAK * 1.2; // pomak od osi
  let smjerBocno: 1 | -1 = strana ? strana : z() < 0.5 ? 1 : -1;
  // 94-02e (Kresimir 16. 12.): stanice B1 i B2 (143 : 14) dijele se na karti na pola – redom učenja prva polovica u prsten B1, druga u B2
  const bSve = stanice.filter((s) => s.zone === "B1" || s.zone === "B2").sort((a, b) => a.zone.localeCompare(b.zone) || a.nr - b.nr);
  const pola = Math.ceil(bSve.length / 2);
  const kartaZona = (s: LernKartaUlazStanica) => (s.zone === "B1" || s.zone === "B2" ? (bSve.indexOf(s) < pola ? "B1" : "B2") : s.zone);
  for (const zona of ZONEN) {
    const sz = stanice.filter((s) => kartaZona(s) === zona).sort((a, b) => a.zone.localeCompare(b.zone) || a.nr - b.nr);
    const kz = KORAK * (RAZMAK_ZONE[zona] ?? 1); // 94-02d: A1 razmaknutija
    if (!sz.length) continue;
    const cilj = GRANICE[zona] - 0.02;
    let zaliha = 0; // nakupljeni napredak (duljina) – kad dosegne korak, korak naprijed
    sz.forEach((s, i) => {
      const preostalo = sz.length - i;
      const potrebno = Math.max(0, (cilj - mjera(p)) / brzina); // duljina duž osi do ruba zone
      const poKoraku = potrebno / preostalo;
      const os = Math.max(kz, (p[0] * u[0] + p[1] * u[1]) * Math.tan(rad(24))); // pola širine sektora na ovoj udaljenosti
      // par u istom sektoru: svaka linija na svojoj strani osi, s razmakom od osi (ne preklapaju se)
      const granica = strana ? [strana > 0 ? kz : -os, strana > 0 ? os : -kz] : [-os, os];
      let korak: Tocka;
      if (poKoraku >= kz * 0.85) {
        // malo stanica: naprijed (dulji korak), usput koso natrag prema svojoj sredini (os; par: sredina svoje strane)
        const duljina = poKoraku;
        const sredina = strana ? strana * Math.max(kz * 1.2, (granica[0] + granica[1]) / 2 * strana) : 0;
        if (Math.abs(bocno - sredina) > kz && z() < 0.6) {
          const prema = bocno > sredina ? -1 : 1;
          const kos = smjer(d0 + prema * 45);
          korak = [kos[0] * duljina, kos[1] * duljina];
          bocno += prema * duljina * Math.SQRT1_2;
        } else korak = [u[0] * duljina, u[1] * duljina];
      } else {
        // puno stanica: vijuga – naprijed kad se nakupi dovoljno napretka, inače u stranu do granice sektora
        zaliha += poKoraku;
        if (zaliha >= kz * 0.85) {
          korak = [u[0] * kz, u[1] * kz];
          zaliha -= kz;
        } else {
          if (bocno + smjerBocno * kz > granica[1] || bocno + smjerBocno * kz < granica[0]) {
            // granica sektora: okret kao zmija – najprije korak naprijed, pa u drugu stranu (ne natrag po istim stanicama)
            smjerBocno = smjerBocno > 0 ? -1 : 1;
            korak = [u[0] * kz, u[1] * kz];
            zaliha -= kz;
          } else {
            korak = [v[0] * smjerBocno * kz, v[1] * smjerBocno * kz];
            bocno += smjerBocno * kz;
          }
        }
      }
      // ne preko ruba zone: korak koji bi izašao iz prstena skrati se (kosi i bočni koraci također povećavaju udaljenost od središta)
      const rub = GRANICE[zona] - 0.01;
      let novi: Tocka = [p[0] + korak[0], p[1] + korak[1]];
      if (mjera(novi) > rub) {
        // na rubu zone: u stranu (vijuga duž ruba), tek ako ni to ne ide – kraći korak (inače bi se stanice skupile na istom mjestu)
        const bocni = (sm: number): Tocka => [p[0] + v[0] * sm * kz, p[1] + v[1] * sm * kz];
        const siroko = (b: number) => b <= granica[1] + os * 0.6 && b >= granica[0] - os * 0.6; // uz rub smije malo izvan svog dijela
        if (mjera(bocni(smjerBocno)) <= rub && siroko(bocno + smjerBocno * kz)) {
          novi = bocni(smjerBocno);
          bocno += smjerBocno * kz;
        } else if (mjera(bocni(-smjerBocno)) <= rub && siroko(bocno - smjerBocno * kz)) {
          smjerBocno = smjerBocno > 0 ? -1 : 1;
          novi = bocni(smjerBocno);
          bocno += smjerBocno * kz;
        } else for (let t = 0.85; mjera(novi) > rub && t > 0.1; t -= 0.15) novi = [p[0] + korak[0] * t, p[1] + korak[1] * t];
      }
      p = novi;
      punkte.push(p);
      polozaj[s.id] = p;
    });
  }
  return { punkte, polozaj };
}

export function lernKartaGenerieren(ulaz: LernKartaUlaz, jezik: string, seed: number, brojevi: string[]): LernKartaRezultat {
  const z = zufall(hash(`${jezik}|${seed}`));
  const linien = [...new Set(ulaz.stanice.map((s) => s.linie))].sort();

  // smjerovi: 8 sektora po 45° (zakret drugačiji za svaki jezik); linija više od 8 → par u istom sektoru, svaka na svojoj strani osi;
  // redoslijed tema po sektorima nasumičan po jeziku
  const red = [...linien].sort(() => z() - 0.5);
  const zakret = Math.floor(z() * 8) * 45;
  const sektori = Array.from({ length: 8 }, (_, k) => zakret + k * 45);
  const dvostruki = [...sektori].sort(() => z() - 0.5).slice(0, Math.max(0, red.length - 8));
  const mjesta: { d0: number; strana: -1 | 0 | 1 }[] = [];
  for (const d of sektori) {
    if (dvostruki.includes(d)) mjesta.push({ d0: d, strana: -1 }, { d0: d, strana: 1 });
    else mjesta.push({ d0: d, strana: 0 });
  }

  const linije: LernKartaDaten["linije"] = [];
  const stanice: Record<string, LernKartaStanica> = {};
  const zauzeto = new Set<string>();
  red.forEach((l, i) => {
    const { d0, strana } = mjesta[i % mjesta.length];
    const sl = ulaz.stanice.filter((s) => s.linie === l);
    const { punkte, polozaj } = linijaPut(sl, d0, strana, z);
    for (const s of [...sl].sort((a, b) => ZONEN.indexOf(a.zone as (typeof ZONEN)[number]) - ZONEN.indexOf(b.zone as (typeof ZONEN)[number]) || a.nr - b.nr))
      if (polozaj[s.id]) stanice[s.id] = { x: polozaj[s.id][0], y: polozaj[s.id][1], ime_kod: imeBiraj(s.kods, ulaz.rijeci, zauzeto) };
    linije.push({ id: l, punkte });
  });

  // Brojevi: osmerokutni prsten u zoni A1 (križa sve linije – presjedališta)
  if (brojevi.length) {
    const rz = Math.min(A, B) * (M0 + (GRANICE.A1 - M0) * 0.55);
    const pocetak = Math.floor(z() * 8) * 45 + 22.5;
    const vrhovi: Tocka[] = Array.from({ length: 8 }, (_, k) => [rz * Math.cos(rad(pocetak + k * 45)), rz * Math.sin(rad(pocetak + k * 45))]);
    const strane = vrhovi.map((t, k) => Math.hypot(vrhovi[(k + 1) % 8][0] - t[0], vrhovi[(k + 1) % 8][1] - t[1]));
    const opseg = strane.reduce((a, b) => a + b, 0);
    brojevi.forEach((id, j) => {
      let s = ((j + 0.5) * opseg) / brojevi.length;
      let k = 0;
      while (s > strane[k]) s -= strane[k++];
      const a = vrhovi[k];
      const b = vrhovi[(k + 1) % 8];
      const t = s / strane[k];
      stanice[id] = { x: a[0] + (b[0] - a[0]) * t, y: a[1] + (b[1] - a[1]) * t, ime_kod: null };
    });
    linije.push({ id: BROJEVI, punkte: vrhovi, zatvoreno: true });
  }

  // okvir: pravokutnik karte (i ono što viri) + rub; pomak u pozitivne koordinate (SVG), zaokruživanje
  const sve: Tocka[] = [...linije.flatMap((x) => x.punkte), ...Object.values(stanice).map((s): Tocka => [s.x, s.y])];
  const minX = Math.min(-A, ...sve.map((p) => p[0])) - RUB;
  const minY = Math.min(-B, ...sve.map((p) => p[1])) - RUB;
  const maxX = Math.max(A, ...sve.map((p) => p[0])) + RUB;
  const maxY = Math.max(B, ...sve.map((p) => p[1])) + RUB;
  const pomak = (p: Tocka): Tocka => [Math.round((p[0] - minX) * 10) / 10, Math.round((p[1] - minY) * 10) / 10];
  for (const s of Object.values(stanice)) [s.x, s.y] = pomak([s.x, s.y]);
  return {
    daten: {
      w: Math.ceil(maxX - minX),
      h: Math.ceil(maxY - minY),
      centar: pomak([0, 0]),
      r0: R0,
      zonen: ZONEN.map((zona) => ({ zone: zona, rx: Math.round(GRANICE[zona] * A), ry: Math.round(GRANICE[zona] * B) })),
      linije: linije.map((x) => ({ ...x, punkte: x.punkte.map(pomak) })),
    },
    stanice,
  };
}
