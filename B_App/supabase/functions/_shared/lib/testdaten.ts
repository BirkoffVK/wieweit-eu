// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Sprint 61-06 (odluke Kresimira 4. 12. 2026): testni podaci iz admina – simulacija igrača, vožnji i duela.
// Izvor istine za server (supabase:sync → Edge Function fahrt, radnja „testdaten“). Računa istom logikom kao prava igra
// (fahrt.ts: trasa dana, km po odgovoru, kraj vožnje; felder.ts: polja; erkennen.ts: normalizacija upisa).
// Ponovljivo: slučajnost iz sjemena (datum, igrač). Bez Rückfahrta i bez lokalnih pitanja (Sprint 60).
import type { Antwort, Frage, Netz, Regeln, Tag } from "./typen.ts";
import { RECHEN_VERSION, endeBerechnen, fahrtFaktor, kmFuer, summe, tagPfad } from "./fahrt.ts";
import { feldFolge, type feldMap } from "./felder.ts";
import { normalisieren } from "./erkennen.ts";

export type Zufall = () => number;
export function zufall(seed: number): Zufall {
  let s = seed >>> 0 || 1;
  return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296;
}
export const hashZahl = (t: string) => [...t].reduce((h, c) => (Math.imul(h, 31) + c.charCodeAt(0)) >>> 0, 2166136261);
export const pick = <T,>(rnd: Zufall, xs: T[]): T => xs[Math.floor(rnd() * xs.length)];
export function gewichtet(rnd: Zufall, gew: number[]): number {
  const sum = gew.reduce((a, b) => a + b, 0);
  let x = rnd() * sum;
  for (let i = 0; i < gew.length; i++) if ((x -= gew[i]) <= 0) return i;
  return gew.length - 1;
}
export function mischen<T>(rnd: Zufall, xs: T[]): T[] {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
// k elemenata bez ponavljanja, s težinama
export function stichprobe<T>(rnd: Zufall, xs: T[], gew: number[], k: number): T[] {
  const pool = xs.map((x, i) => ({ x, w: gew[i] }));
  const out: T[] = [];
  while (out.length < k && pool.length) {
    const i = gewichtet(rnd, pool.map((p) => p.w));
    out.push(pool[i].x);
    pool.splice(i, 1);
  }
  return out;
}

// lokalno vrijeme zone igre → ISO (za test dovoljno: CET/CEST po mjesecu; zadnja nedjelja u ožujku / listopadu ≈ 25.)
export function lokalIso(datum: string, minuten: number): string {
  const m = Number(datum.slice(5, 7));
  const d = Number(datum.slice(8, 10));
  const sommer = (m > 3 && m < 10) || (m === 3 && d >= 25) || (m === 10 && d < 25);
  return new Date(Date.parse(`${datum}T00:00:00Z`) + (minuten - (sommer ? 2 : 1) * 60) * 60000).toISOString();
}

// ---------- igrači ----------
const VORNE = ["Bahn", "Zug", "Gleis", "Schienen", "Lok", "Tram", "Express", "Weichen", "Fahrplan", "Bummel", "Nacht", "Speise", "Kurs", "Takt", "Pendel", "Strecken", "Ring", "Tunnel", "Brücken", "Sprinter"]; // texte:ignore
const HINTEN = ["fan", "held", "fuchs", "wolf", "eule", "kenner", "profi", "maus", "pilot", "katze", "bär", "spatz", "igel", "otter", "luchs", "falke", "dachs", "biber", "möwe", "hase"]; // texte:ignore
export type TestSpieler = { nr: string; gast: boolean; neigung: number; aktiv: number; ab: string };
// osobine igrača (ponovljivo po broju): sklonost rijetkom odgovoru, aktivnost, od kada igra (datum u razdoblju)
export function spielerEigenschaften(nr: string, gast: boolean, datumi: string[]): TestSpieler {
  const r = zufall(hashZahl(`spieler:${nr}`));
  const neigung = 1.5 + r() * 4.5;
  const aktiv = gast ? 0.15 + r() * 0.45 : 0.5 + r() * 0.45;
  const abIdx = gast ? Math.floor(Math.pow(r(), 0.7) * datumi.length) : Math.floor(Math.pow(r(), 2) * datumi.length * 0.6);
  return { nr, gast, neigung, aktiv, ab: datumi[Math.min(abIdx, datumi.length - 1)] };
}
export function profilFuer(nr: string, gast: boolean, orte: string[], vergeben: Set<string>): Record<string, unknown> {
  const r = zufall(hashZahl(`profil:${nr}`));
  const p: Record<string, unknown> = {};
  if (r() < (gast ? 0.15 : 0.7)) {
    for (let v = 0; v < 20; v++) {
      const name = `${pick(r, VORNE)}${pick(r, HINTEN)}${r() < 0.5 ? Math.floor(r() * 99) + 1 : ""}`;
      if (name.length <= 20 && !vergeben.has(name.toLowerCase())) {
        vergeben.add(name.toLowerCase());
        p.spitzname = name;
        break;
      }
    }
  }
  if (r() < 0.4) p.heimat_station = pick(r, orte);
  if (r() < 0.5) {
    p.online_zeigen = true;
    p.zuletzt_online = new Date(Date.now() - Math.floor(r() * 3 * 86400000)).toISOString();
  }
  return p;
}

// 68-01: jezik sadržaja testnog igrača – stalan po igraču (sjeme = id); anteile = [[jezik, udio 0–1]], ostatak = jezik igre
export function testSprache(owner: string, anteile: [string, number][], basis: string): string {
  const x = zufall(hashZahl(`sprache:${owner}`))();
  let s = 0;
  for (const [l, p] of anteile) if (x < (s += p)) return l;
  return basis;
}

// ---------- jedna vožnja ----------
// 68-01: sprache = jezik sadržaja testnog igrača (journeys.sprache); name = kako igrač tog jezika upiše odgovor (prijevod po šifri, inače izvorno)
export type FahrtKontext = {
  netz: Netz;
  FM: ReturnType<typeof feldMap>;
  R: Regeln;
  rulesVersion: string;
  falsch: (qid: string) => string[];
  sprache?: string;
  name?: (a: Antwort) => string;
};
export type SimFahrt = {
  journey: Record<string, unknown>;
  antworten: Record<string, unknown>[];
};
// tag = puni dan (s odgovorima); bis = najkasnija minuta dana (danas: sada − 30 min)
export function simuliereFahrt(ctx: FahrtKontext, tag: Tag, rnd: Zufall, owner: string, neigung: number, datum: string, bis: number, uuid: () => string): SimFahrt | null {
  if (bis < 6.5 * 60 + 15) return null;
  const pfad = tagPfad(ctx.netz, tag);
  const faktor = fahrtFaktor(pfad[pfad.length - 1].km, ctx.R, tag.fragen.length); // 87-09: 8 / n
  const folge = feldFolge(ctx.netz, pfad);
  let uhr = 6.5 * 60 + Math.floor(rnd() * Math.max(10, bis - 6.5 * 60 - 10));
  const start = lokalIso(datum, uhr);
  const id = uuid();
  const zeilen: Record<string, unknown>[] = [];
  const erg = (tag.fragen as Frage[]).map((f, k) => {
    const zeit = () => lokalIso(datum, (uhr += 0.35 + rnd() * 0.25));
    const versuche: Record<string, unknown>[] = [];
    // krivi upisi iz malog skupa po pitanju (više igrača upiše isto – jedna odluka u moderaciji rješava sve)
    const falsch = () => {
      const pool = ctx.falsch(f.id);
      const t = pool[Math.floor(Math.pow(rnd(), 1.8) * pool.length)];
      return { text: t, grund: "nicht_auf_liste", norm: normalisieren(t), zeit: zeit() }; // 65-07a: kod
    };
    const leer = rnd() < 0.08;
    if (leer) {
      if (rnd() < 0.45) versuche.push(falsch());
      if (rnd() < 0.2) versuche.push(falsch());
    } else if (rnd() < 0.07) versuche.push(falsch());
    let idx: number | null = null;
    if (!leer && f.antworten?.length) idx = gewichtet(rnd, f.antworten.map((a) => Math.exp(-neigung * (a?.s ?? 0.5)) + (a?.j ? 0.004 : 0)));
    const a = idx == null ? null : f.antworten[idx];
    const { fahrzeug, km } = kmFuer(a, ctx.R, faktor);
    const upis = a ? (ctx.name?.(a) ?? a.n) : "";
    zeilen.push({
      journey_id: id,
      direction: "hin",
      position: k + 1,
      question_id: f.id,
      raw_answer: upis,
      normalized: upis ? normalisieren(upis) : "",
      canonical: a ? a.n : null,
      antwort_kod: a?.k ?? null, // 63-03e: šifra odgovora izravno
      answer_index: idx,
      recognition: a ? "exakt" : "keine_antwort", // 65-07a: kod
      vehicle: fahrzeug,
      km: Math.round(km * 100) / 100,
      attempts: versuche,
      answered_at: zeit(),
      rules_version: ctx.rulesVersion,
      confirmed: false,
    });
    return { km };
  });
  const ende = endeBerechnen(summe(erg), { netz: ctx.netz, pfad, folge, FM: ctx.FM, R: ctx.R, von: tag.von, n: tag.fragen.length });
  return {
    journey: {
      id,
      owner_id: owner,
      origin: tag.von,
      destination: tag.ziel,
      status: "hin_completed",
      hin_started_at: start,
      hin_completed_at: lokalIso(datum, uhr),
      calc_version: RECHEN_VERSION,
      hin_result: ende,
      hin_request_id: uuid(),
      ...(ctx.sprache ? { sprache: ctx.sprache } : {}), // 68-01
    },
    antworten: zeilen,
  };
}

// ---------- duel ----------
export type DuellFrage = { id: string; thema: string; antworten: { richtig?: boolean }[] };
// jedan duel od 5 rundi po 3 pitanja; fertig = oba igrača odigrala (inače samo a – izazov)
export function duellBauen(rnd: Zufall, nachThema: Map<string, DuellFrage[]>, a: string, b: string, ende: string, fertig: boolean, skill: (id: string) => number, uuid: () => string) {
  const id = uuid();
  const themen = [...nachThema.keys()];
  const runden: Record<string, unknown>[] = [];
  const antworten: Record<string, unknown>[] = [];
  const benutzt = new Set<string>();
  const gewaehlt: string[] = [];
  let pa = 0;
  let pb = 0;
  let t = Date.parse(ende) - 20 * 60000 - Math.floor(rnd() * 3 * 3600000);
  const startIso = new Date(t - 5 * 60000).toISOString();
  for (let nr = 1; nr <= 5; nr++) {
    const angebot = mischen(rnd, themen.filter((x) => !gewaehlt.includes(x))).slice(0, 3);
    const bereich = pick(rnd, angebot);
    gewaehlt.push(bereich);
    const qs = mischen(rnd, (nachThema.get(bereich) ?? []).filter((q) => !benutzt.has(q.id))).slice(0, 3);
    for (const q of qs) benutzt.add(q.id);
    const mischung = qs.map(() => mischen(rnd, [0, 1, 2, 3]));
    runden.push({ duell_id: id, nr, angebot, bereich, gewaehlt_von: nr % 2 ? a : b, fragen: qs.map((q) => q.id), mischung, erstellt: new Date(t).toISOString(), gewaehlt: new Date(t + 4000).toISOString() });
    for (const [pos0, q] of qs.entries()) {
      const anzeigeRichtig = mischung[pos0].indexOf(q.antworten.findIndex((x) => x.richtig));
      for (const u of fertig ? [a, b] : [a]) {
        const zeit = 2000 + Math.floor(rnd() * 12000);
        const timeout = rnd() < 0.04;
        const richtig = !timeout && rnd() < skill(u);
        const gezeigt = new Date((t += 1500));
        antworten.push({
          duell_id: id, runde: nr, pos: pos0 + 1, user_id: u, frage_id: q.id, gezeigt_um: gezeigt.toISOString(),
          beantwortet_um: timeout ? null : new Date(gezeigt.getTime() + zeit).toISOString(),
          antwort: timeout ? null : richtig ? anzeigeRichtig : pick(rnd, [0, 1, 2, 3].filter((x) => x !== anzeigeRichtig)),
          richtig, zeit_ms: timeout ? null : zeit,
        });
        t += zeit;
        if (richtig) {
          if (u === a) pa++;
          else pb++;
        }
      }
    }
  }
  return { id, runden, antworten, pa, pb, startIso };
}

// Elo kao u igri (duell_konst): start 1000, K 32 za prvih 20 duela, zatim 16
export type Wertung = { rating: number; duelle: number; siege: number; remis: number; niederlagen: number };
export function eloSchritt(wa: Wertung, wb: Wertung, erg: "a" | "b" | "remis") {
  const sa = erg === "a" ? 1 : erg === "b" ? 0 : 0.5;
  const ea = 1 / (1 + Math.pow(10, (wb.rating - wa.rating) / 400));
  const va = wa.rating;
  const vb = wb.rating;
  wa.rating = Math.round(wa.rating + (wa.duelle < 20 ? 32 : 16) * (sa - ea));
  wb.rating = Math.round(wb.rating + (wb.duelle < 20 ? 32 : 16) * (1 - sa - (1 - ea)));
  for (const [x, s] of [[wa, sa], [wb, 1 - sa]] as [Wertung, number][]) {
    x.duelle++;
    if (s === 1) x.siege++;
    else if (s === 0) x.niederlagen++;
    else x.remis++;
  }
  return { va, vb };
}

export const LIGA_NAMEN = ["Stammtisch Nord", "Büro 3. Stock", "Familie Weber", "Zugfreunde Köln", "Pendler S1", "Lehrerzimmer", "Kegelclub Ulm", // texte:ignore
  "Uni-Gruppe Mainz", "Laufgruppe Isar", "WG Kreuzberg", "Schachclub", "Chor Alt", "Nachbarn Hofweg", "Bahnhofsviertel", "Kaffeerunde", // texte:ignore
  "Team Vertrieb", "Abi 2005", "Freitagsrunde", "Fußballeltern", "Gartenverein", "Skatbrüder", "Nachtschicht", "Bücherclub", "Radtreff"]; // texte:ignore
