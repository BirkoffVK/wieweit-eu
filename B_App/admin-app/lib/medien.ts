// Sprint 79-03 (Kresimir 10. 12. 2026: „ja radim sam“): slike i činjenice kolodvora u adminu – isto kao dosad tools/bahnhof_medien.py.
// Wikidata (wbgetentities): P18 slika, P1082 + P585 stanovnici (najnoviji), P2044 visina u m · Commons (imageinfo): umanjena slika 960 px,
// autor (Artist → Credit → korisnik), licenca, poveznice. Slika bez autora ili licence se ne preuzima. Sve s origin=* (CORS).

export type Fakten = { datei?: string; einwohner?: number; einwohner_stand?: string; hoehe_m?: number };
export type CommonsBild = { autor: string; lizenz: string; lizenz_url: string; seite: string; thumb: string; mime: string };

type Claim = { rank?: string; mainsnak?: { datavalue?: { value?: unknown } }; qualifiers?: Record<string, { datavalue?: { value?: { time?: string } } }[]> };
// 16. 12. 2026: Wikidata ponekad ima nepostojeći dan („2024-06-31“) – baza odbije cijeli upis; dan se spusti na zadnji dan mjeseca,
// a nečitljiv datum se izostavi (broj stanovnika ostaje)
function pravDatum(d: string): string | undefined {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d);
  if (!m) return undefined;
  const [g, mj, dan] = [Number(m[1]), Number(m[2]), Number(m[3])];
  if (mj < 1 || mj > 12) return undefined;
  const zadnji = new Date(Date.UTC(g, mj, 0)).getUTCDate();
  return `${m[1]}-${m[2]}-${String(Math.min(Math.max(dan, 1), zadnji)).padStart(2, "0")}`;
}
const wert = (c: Claim) => c.mainsnak?.datavalue?.value as Record<string, string> | string | undefined;
const bester = (cs: Claim[] = []) => {
  const pref = cs.filter((c) => c.rank === "preferred");
  return pref.length ? pref : cs.filter((c) => c.rank === "normal");
};
const gruppen = <T,>(l: T[], n = 50) => Array.from({ length: Math.ceil(l.length / n) }, (_, i) => l.slice(i * n, i * n + n));
const ohneHtml = (s?: string) => {
  const d = document.createElement("div");
  d.innerHTML = (s ?? "").replace(/<[^>]+>/g, " ");
  return (d.textContent ?? "").replace(/\s+/g, " ").trim();
};

export async function wikidataFakten(qids: string[]): Promise<Map<string, Fakten>> {
  const out = new Map<string, Fakten>();
  for (const g of gruppen([...new Set(qids)])) {
    const u = `https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims&origin=*&ids=${g.join("|")}`;
    const r = await fetch(u);
    if (!r.ok) throw new Error(`wikidata ${r.status}`);
    const d = (await r.json()) as { entities?: Record<string, { claims?: Record<string, Claim[]> }> };
    for (const [q, e] of Object.entries(d.entities ?? {})) {
      const c = e.claims ?? {};
      const f: Fakten = {};
      const bild = bester(c.P18).map(wert).find(Boolean);
      if (typeof bild === "string") f.datei = bild;
      const ew = bester(c.P1082)
        .map((x) => ({ zahl: Number((wert(x) as Record<string, string> | undefined)?.amount), datum: x.qualifiers?.P585?.[0]?.datavalue?.value?.time ?? "" }))
        .filter((x) => Number.isFinite(x.zahl))
        .sort((a, b) => a.datum.localeCompare(b.datum));
      if (ew.length) {
        const z = ew[ew.length - 1];
        f.einwohner = Math.round(z.zahl);
        if (z.datum) f.einwohner_stand = pravDatum(z.datum.slice(1, 11).replace(/-00/g, "-01"));
      }
      const h = bester(c.P2044).map(wert).find(Boolean) as Record<string, string> | undefined;
      if (h?.unit?.endsWith("/Q11573")) f.hoehe_m = Math.round(Number(h.amount));
      out.set(q, f);
    }
  }
  return out;
}

export async function commonsBilder(dateien: string[]): Promise<Map<string, CommonsBild>> {
  const out = new Map<string, CommonsBild>();
  for (const g of gruppen([...new Set(dateien)])) {
    const p = new URLSearchParams({
      action: "query", format: "json", formatversion: "2", origin: "*", prop: "imageinfo",
      iiprop: "url|extmetadata|mime|user", iiurlwidth: "960", titles: g.map((x) => `File:${x}`).join("|"),
    });
    const r = await fetch(`https://commons.wikimedia.org/w/api.php?${p}`);
    if (!r.ok) throw new Error(`commons ${r.status}`);
    type Ext = Record<string, { value?: string } | undefined>;
    const d = (await r.json()) as {
      query?: { normalized?: { from: string; to: string }[]; pages?: { title: string; imageinfo?: { extmetadata?: Ext; user?: string; descriptionurl?: string; thumburl?: string; mime?: string }[] }[] };
    };
    const namen = new Map((d.query?.normalized ?? []).map((x) => [x.to, x.from]));
    for (const s of d.query?.pages ?? []) {
      const ii = s.imageinfo?.[0];
      if (!ii) continue;
      const m = ii.extmetadata ?? {};
      let autor = ohneHtml(m.Artist?.value);
      if (!autor) {
        const credit = ohneHtml(m.Credit?.value);
        if (credit && !/own work|eigenes werk|selbst/i.test(credit)) autor = credit;
        else if (ii.user) autor = `${ii.user} (Wikimedia Commons)`;
      }
      const titel = (namen.get(s.title) ?? s.title).replace(/^File:/, "");
      out.set(titel, {
        autor: autor.slice(0, 200),
        lizenz: ohneHtml(m.LicenseShortName?.value),
        lizenz_url: m.LicenseUrl?.value ?? "",
        seite: ii.descriptionurl ?? "",
        thumb: ii.thumburl ?? "",
        mime: ii.mime ?? "",
      });
    }
  }
  return out;
}

// srpska ćirilica → latinica (naš sr je latinica; Wikidata često ima samo ćirilični naziv)
const CYR: Record<string, string> = {
  а: "a", б: "b", в: "v", г: "g", д: "d", ђ: "đ", е: "e", ж: "ž", з: "z", и: "i", ј: "j", к: "k", л: "l", љ: "lj", м: "m", н: "n", њ: "nj", о: "o",
  п: "p", р: "r", с: "s", т: "t", ћ: "ć", у: "u", ф: "f", х: "h", ц: "c", ч: "č", џ: "dž", ш: "š",
};
const latinica = (s?: string) =>
  s?.replace(/[Ѐ-ӿ]/g, (c) => {
    const l = CYR[c.toLowerCase()];
    if (l === undefined) return c;
    return c === c.toLowerCase() ? l : l.charAt(0).toUpperCase() + l.slice(1);
  });

/** Nazivi s Wikidate na jeziku (labels) – za korak „Nazivi po jeziku“. sr = latinica (sr-el, inače preslovljeno). */
export async function wikidataNazivi(qids: string[], jezik: string): Promise<Map<string, string>> {
  const out = new Map<string, string>();
  const lang = jezik === "sr" ? "sr-el|sr" : jezik;
  for (const g of gruppen([...new Set(qids)])) {
    const u = `https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels&origin=*&languages=${lang}&ids=${g.join("|")}`;
    const r = await fetch(u);
    if (!r.ok) throw new Error(`wikidata ${r.status}`);
    const d = (await r.json()) as { entities?: Record<string, { labels?: Record<string, { value: string }> }> };
    for (const [q, e] of Object.entries(d.entities ?? {})) {
      const l = nazivCist(e.labels?.["sr-el"]?.value ?? (jezik === "sr" ? latinica(e.labels?.sr?.value) : e.labels?.[jezik]?.value));
      if (l) out.set(q, l);
    }
  }
  return out;
}

// 16. 12. 2026: dodatak za razlikovanje („Albany (Australia)“, „Newman, Western Australia“) ne pripada nazivu kolodvora
const nazivCist = (s?: string) => s?.replace(/\s*\(.*$/, "").replace(/,.*$/, "").trim() || undefined;

/** 16. 12. 2026 (Kresimir): nazivi na SVIM zadanim jezicima jednim upitom po 50 šifri → Map<Q, Map<wiki jezik, naziv>>. sr = latinica. */
export async function wikidataNaziviSvi(qids: string[], jezici: string[]): Promise<Map<string, Map<string, string>>> {
  const out = new Map<string, Map<string, string>>();
  const langs = [...new Set(jezici.flatMap((j) => (j === "sr" ? ["sr-el", "sr"] : [j])))].join("|");
  for (const g of gruppen([...new Set(qids)])) {
    const u = `https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels&origin=*&languages=${langs}&ids=${g.join("|")}`;
    const r = await fetch(u);
    if (!r.ok) throw new Error(`wikidata ${r.status}`);
    const d = (await r.json()) as { entities?: Record<string, { labels?: Record<string, { value: string }> }> };
    for (const [q, e] of Object.entries(d.entities ?? {})) {
      const m = new Map<string, string>();
      for (const j of jezici) {
        const l = nazivCist(j === "sr" ? (e.labels?.["sr-el"]?.value ?? latinica(e.labels?.sr?.value)) : e.labels?.[j]?.value);
        if (l) m.set(j, l);
      }
      out.set(q, m);
    }
  }
  return out;
}
