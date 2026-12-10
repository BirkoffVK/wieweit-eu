// Sprint 61-06 (odluke Kresimira 3./4. 12. 2026): testni podaci iz admina (Betrieb › Testdaten) – radnja „testdaten“ funkcije fahrt.
// Admin poziva korake redom (svaki kratak – ograničenje trajanja funkcije):
//   spieler { registriert, gaeste, von, bis }  → stvara testne igrače koji nedostaju (najviše 30 po pozivu), gosti, profili
//   tag { datum, anzahl, ich }                 → vožnje toga dana (testni igrači + po želji admin, oznaka hin_result.testdaten); statistika dana
//   ligen { anzahl, ich }                      → Freundesligen testnih igrača; admin ulazi u prve 4
//   duelle { anzahl, ich, von, bis }           → završeni dueli (Elo); adminu 3 izazova i 25 završenih duela
//   fortschritt { offset, limit, ich }         → Bahnpunkte i Erfolge po igraču
//   loeschen { limit }                         → briše testne igrače u dijelovima, na kraju testne vožnje admina, testna pitanja, statistiku dana iznova
// Logika simulacije: _shared/lib/testdaten.ts (izvor web/lib/testdaten.ts). Igrači: tablica testdaten_spieler.
import type { SupabaseClient } from "npm:@supabase/supabase-js@2";
import type { Netz, Regeln, Tag } from "../_shared/lib/typen.ts";
import type { feldMap } from "../_shared/lib/felder.ts";
import {
  LIGA_NAMEN, duellBauen, eloSchritt, hashZahl, lokalIso, mischen, pick, profilFuer, simuliereFahrt, spielerEigenschaften, stichprobe, testSprache, zufall,
  type DuellFrage, type FahrtKontext, type Wertung,
} from "../_shared/lib/testdaten.ts";

type Hilfe = {
  spielDaten: (spiel: string) => { R: Regeln; NETZ: Netz; FM: ReturnType<typeof feldMap> };
  heute: () => string;
  fehler: (status: number, code: string) => Error;
};
const DOMAIN = "testdaten.wieweit.invalid";
const DATUM = /^\d{4}-\d{2}-\d{2}$/;
const pad = (n: number) => String(n).padStart(3, "0");
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
const tageVon = (von: string, bis: string) => {
  const out: string[] = [];
  for (let d = von; d <= bis && out.length < 400; d = plus(d, 1)) out.push(d);
  return out;
};
const uuid = () => crypto.randomUUID();

async function inBloecken(db: SupabaseClient, tabelle: string, zeilen: unknown[], n = 500) {
  for (let i = 0; i < zeilen.length; i += n) {
    const { error } = await db.from(tabelle).insert(zeilen.slice(i, i + n));
    if (error) throw new Error(`${tabelle}: ${error.message}`);
  }
}
// upit s popisom ID-ova u dijelovima (adresa zahtjeva ne smije biti preduga)
async function inTeilen<T>(ids: string[], f: (teil: string[]) => PromiseLike<{ data: T[] | null; error: { message: string } | null }>): Promise<T[]> {
  const out: T[] = [];
  for (let i = 0; i < ids.length; i += 50) {
    const { data, error } = await f(ids.slice(i, i + 50));
    if (error) throw new Error(error.message);
    out.push(...(data ?? []));
  }
  return out;
}
async function testSpieler(db: SupabaseClient) {
  const { data, error } = await db.from("testdaten_spieler").select("user_id, nr, gast, neigung, aktiv, ab").order("nr").range(0, 4999);
  if (error) throw new Error(error.message);
  return (data ?? []) as { user_id: string; nr: string; gast: boolean; neigung: number; aktiv: number; ab: string }[];
}
// minute dana u zoni igre (Europe/Berlin)
const minuteJetzt = () => {
  const [h, m] = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Berlin", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date()).split(":").map(Number);
  return h * 60 + m;
};

// 68-03: „i ja“ = admin koji pokreće generiranje + svi testni računi (Admin → Einstellungen → testmodus_emails)
async function meineKonten(db: SupabaseClient, ich: string): Promise<string[]> {
  const { data } = await db.rpc("tester_konten");
  return [...new Set([ich, ...((data ?? []) as string[])])];
}

// deno-lint-ignore no-explicit-any
export async function testdatenSchritt(db: SupabaseClient, ich: string, b: any, h: Hilfe): Promise<Record<string, unknown>> {
  const heute = h.heute();
  // 77-07: testni podaci za izabranu igru (b.igra), inače prvu aktivnu; mreža po karti igre, pitanja na jeziku igre
  const { data: igre, error: eIg } = await db.from("igre").select("kod, karta, jezik, aktiv, jezici(ui_sprache)").order("reihenfolge").order("nr");
  if (eIg) throw new Error(eIg.message);
  // deno-lint-ignore no-explicit-any
  const IG = ((igre ?? []) as any[]).find((x) => x.kod === b.igra) ?? ((igre ?? []) as any[]).find((x) => x.aktiv);
  if (!IG) throw h.fehler(404, "spiel_fehlt");
  const SPIEL: string = IG.kod;
  const JEZIK: string = IG.jezik;
  switch (b.schritt) {
    // ---------- igrači ----------
    case "spieler": {
      const reg = Math.max(0, Math.min(500, Math.floor(Number(b.registriert) || 0)));
      const gast = Math.max(0, Math.min(1000, Math.floor(Number(b.gaeste) || 0)));
      if (!DATUM.test(b.von) || !DATUM.test(b.bis) || b.bis < b.von) throw h.fehler(400, "zeitraum");
      const datumi = tageVon(b.von, b.bis);
      const da = new Set((await testSpieler(db)).map((s) => s.nr));
      const soll = [
        ...Array.from({ length: reg }, (_, i) => ({ nr: `r${pad(i + 1)}`, gast: false })),
        ...Array.from({ length: gast }, (_, i) => ({ nr: `g${pad(i + 1)}`, gast: true })),
      ];
      const fehlt = soll.filter((s) => !da.has(s.nr)).slice(0, 30);
      const { data: orteD } = await db.from("netz_orte").select("id").eq("karta", IG.karta).range(0, 999);
      const orte = (orteD ?? []).map((o: { id: string }) => o.id);
      const vergeben = new Set<string>();
      const neueGaeste: string[] = [];
      let neu = 0;
      for (const s of fehlt) {
        const email = `${s.gast ? "gast" : "test"}${s.nr.slice(1)}@${DOMAIN}`;
        let id: string | null = null;
        const { data, error } = await db.auth.admin.createUser({ email, email_confirm: true, user_metadata: { testdaten: true, nr: s.nr } });
        if (data?.user) id = data.user.id;
        else if (error && /already|registered|exists/i.test(error.message)) {
          // ostatak ranijeg pokretanja: korisnik postoji, redak u testdaten_spieler ne – potraži ga
          for (let page = 1; page < 20 && !id; page++) {
            const { data: l } = await db.auth.admin.listUsers({ page, perPage: 1000 });
            id = l?.users.find((u) => u.email === email)?.id ?? null;
            if (!l || l.users.length < 1000) break;
          }
        } else if (error) throw new Error(`${email}: ${error.message}`);
        if (!id) continue;
        if (s.gast) neueGaeste.push(id);
        const e = spielerEigenschaften(s.nr, s.gast, datumi);
        const { error: e1 } = await db.from("testdaten_spieler").upsert({ user_id: id, nr: s.nr, gast: s.gast, neigung: e.neigung, aktiv: e.aktiv, ab: e.ab });
        if (e1) throw new Error(`testdaten_spieler: ${e1.message}`);
        const p = profilFuer(s.nr, s.gast, orte, vergeben);
        if (Object.keys(p).length) {
          let { error: e2 } = await db.from("profiles").update(p).eq("id", id);
          if (e2 && p.spitzname) {
            delete p.spitzname; // ime već postoji
            ({ error: e2 } = await db.from("profiles").update(p).eq("id", id));
          }
        }
        neu++;
      }
      if (neueGaeste.length) {
        const { error } = await db.rpc("testdaten_als_gast", { p_ids: neueGaeste });
        if (error) throw new Error(`testdaten_als_gast: ${error.message}`);
      }
      return { neu, gesamt: da.size + neu, soll: soll.length, fertig: da.size + neu >= soll.length };
    }

    // ---------- vožnje jednog dana ----------
    case "tag": {
      // 77-09 (Kresimir 10. 12. 2026): i budući dani – testni podaci za raspon koji tek dolazi (statistika dana se zaključuje kad dan prođe)
      if (!DATUM.test(b.datum)) throw h.fehler(400, "zeitraum");
      const anzahl = Math.max(0, Math.min(2000, Math.floor(Number(b.anzahl) || 0)));
      const { data: off, error } = await db
        .from("daily_offers")
        .select("id, rules_version, ruta, paket, daily_offer_content(full_day)")
        .eq("igra", SPIEL)
        .eq("game_date", b.datum)
        .eq("status", "published")
        .maybeSingle();
      if (error) throw new Error(error.message);
      const inhalt = off && (Array.isArray(off.daily_offer_content) ? off.daily_offer_content[0] : off.daily_offer_content);
      const tag = inhalt?.full_day as Tag | undefined;
      if (!off || !tag?.fragen?.length || !tag.trasse) return { fahrten: 0, ohne_tag: true };
      const { R, NETZ, FM } = h.spielDaten(SPIEL);
      // 68-01: testni igrači po jezicima sadržaja (b.sprachen = [{ sprache, anteil % }], ostatak = jezik igre); igrač upisuje na svom jeziku
      const basis = String(IG.jezici?.ui_sprache ?? JEZIK).slice(0, 2); // jezik pitanja igre (at / ch → de)
      const anteile: [string, number][] = (Array.isArray(b.sprachen) ? b.sprachen : [])
        .map((x: { sprache?: unknown; anteil?: unknown }) => [String(x?.sprache ?? "").slice(0, 2).toLowerCase(), Number(x?.anteil) / 100] as [string, number])
        .filter(([l, p]: [string, number]) => /^[a-z]{2}$/.test(l) && l !== basis && p > 0);
      const ctxFuer = new Map<string, FahrtKontext>();
      for (const l of [basis, ...anteile.map(([l]) => l)]) {
        let namen: Record<string, { name: string }> = {};
        if (l !== basis) {
          const { data: tx, error: ex } = await db.rpc("tag_sprache_texte", { p_offer: off.id, p_sprache: l });
          if (ex) throw new Error(`tag_sprache_texte: ${ex.message}`);
          namen = (tx?.antworten ?? {}) as Record<string, { name: string }>;
        }
        const name = (a: { n: string; k?: string }) => (a.k && namen[a.k]?.name) || a.n;
        // krivi upisi: odgovori drugih pitanja istog dana na jeziku igrača (6 stalnih po pitanju)
        const alleNamen = [...new Set(tag.fragen.flatMap((f) => (f.antworten ?? []).filter(Boolean).map(name)))];
        const pools = new Map<string, string[]>();
        ctxFuer.set(l, {
          netz: NETZ, FM, R, rulesVersion: off.rules_version as string,
          sprache: l, name,
          falsch: (qid: string) => {
            if (!pools.has(qid)) {
              const r = zufall(hashZahl(qid));
              pools.set(qid, Array.from({ length: 6 }, () => alleNamen[Math.floor(r() * alleNamen.length)]));
            }
            return pools.get(qid)!;
          },
        });
      }
      const ctx = (owner: string) => ctxFuer.get(testSprache(owner, anteile, basis)) ?? ctxFuer.get(basis)!;
      const { data: schon } = await db.from("journeys").select("owner_id").eq("daily_offer_id", off.id).is("superseded_at", null).range(0, 9999);
      const besetzt = new Set((schon ?? []).map((j: { owner_id: string }) => j.owner_id));
      const alleTest = await testSpieler(db);
      // ponovno pokretanje dopunjuje: testni igrači koji su taj dan već vozili ulaze u zadani broj
      const schonTest = alleTest.filter((s) => besetzt.has(s.user_id)).length;
      const kandidaten = alleTest.filter((s) => s.ab <= b.datum && !besetzt.has(s.user_id));
      const rnd = zufall(hashZahl(`tag:${b.datum}:${schonTest}`));
      const spieler = stichprobe(rnd, kandidaten, kandidaten.map((s) => Number(s.aktiv)), Math.max(0, Math.min(anzahl - schonTest, kandidaten.length)));
      const bis = b.datum === heute ? minuteJetzt() - 30 : 22.5 * 60;
      const fahrten = spieler.map((s) => simuliereFahrt(ctx(s.user_id), tag, rnd, s.user_id, Number(s.neigung), b.datum, bis, uuid)).filter((x) => x !== null);
      // admin i testni računi (Kresimir): 68-01/68-03 – UVIJEK, svaki prošli dan koji nisu sami vozili, na svom jeziku sučelja
      if (b.datum < heute) {
        for (const konto of await meineKonten(db, ich)) {
          if (besetzt.has(konto)) continue;
          const { data: pr } = await db.from("profiles").select("ui_sprache").eq("id", konto).maybeSingle();
          const l = String(pr?.ui_sprache ?? basis).slice(0, 2).toLowerCase();
          const rIch = zufall(hashZahl(`ich:${b.datum}:${konto}`));
          const v = simuliereFahrt(ctxFuer.get(l) ?? { ...ctxFuer.get(basis)!, sprache: l }, tag, rIch, konto, 3.2, b.datum, bis, uuid);
          if (v) {
            v.journey.hin_result = { ...(v.journey.hin_result as object), testdaten: true };
            fahrten.push(v);
          }
        }
      }
      // 77-06: vožnja pamti igru, rutu, paket i jezik
      await inBloecken(db, "journeys", fahrten.map((v) => ({ ...v.journey, daily_offer_id: off.id, igra: SPIEL, ruta: off.ruta, paket: off.paket, jezik: JEZIK })), 200);
      await inBloecken(db, "journey_answers", fahrten.flatMap((v) => v.antworten), 1000);
      const { error: e3 } = await db.rpc("stats_berechnen", {
        p_offer: off.id, p_min: R.seltenheit_min_fahrten ?? 50, p_k: R.seltenheit_k ?? 100, p_final: b.datum < heute,
      });
      if (e3) throw new Error(`stats_berechnen: ${e3.message}`);
      return { fahrten: fahrten.length };
    }

    // ---------- Freundesligen ----------
    case "ligen": {
      const alle = await testSpieler(db);
      const ids = alle.map((s) => s.user_id);
      const vorhanden = await inTeilen<{ id: string; liga_mitglieder: { user_id: string }[] }>(ids, (teil) => db.from("ligen").select("id, liga_mitglieder(user_id)").in("besitzer", teil));
      let liste = vorhanden.map((l: { id: string; liga_mitglieder: { user_id: string }[] }) => ({ id: l.id, mitglieder: l.liga_mitglieder.map((m) => m.user_id) }));
      const anzahl = Math.max(0, Math.min(100, Math.floor(Number(b.anzahl) || 0)));
      let neu = 0;
      if (!liste.length && anzahl) {
        const rnd = zufall(2024);
        const reg = alle.filter((s) => !s.gast);
        if (!reg.length) return { neu: 0 };
        for (let i = 0; i < anzahl; i++) {
          const besitzer = pick(rnd, reg);
          const seit = besitzer.ab;
          const name = LIGA_NAMEN[i % LIGA_NAMEN.length] + (i >= LIGA_NAMEN.length ? ` ${Math.floor(i / LIGA_NAMEN.length) + 1}` : "");
          const { data: l, error } = await db.from("ligen").insert({ name, besitzer: besitzer.user_id, created_at: lokalIso(seit, 19 * 60) }).select("id").single();
          if (error) throw new Error(`ligen: ${error.message}`);
          const andere = alle.filter((s) => s.user_id !== besitzer.user_id);
          const mit = stichprobe(rnd, andere, andere.map((s) => (s.gast ? 0.6 : 1)), 2 + Math.floor(rnd() * 13));
          const zeilen = [
            { liga_id: l.id, user_id: besitzer.user_id, rolle: "besitzer", beigetreten_at: lokalIso(seit, 19 * 60) },
            ...mit.map((s) => ({ liga_id: l.id, user_id: s.user_id, rolle: "mitglied", beigetreten_at: lokalIso(s.ab > seit ? s.ab : seit, 20 * 60) })),
          ];
          await inBloecken(db, "liga_mitglieder", zeilen);
          liste.push({ id: l.id, mitglieder: zeilen.map((z) => z.user_id) });
          neu++;
        }
      }
      let dazu = 0;
      if (b.ich === true)
        for (const l of liste.slice(0, 4))
          if (!l.mitglieder.includes(ich)) {
            const { error } = await db.from("liga_mitglieder").insert({ liga_id: l.id, user_id: ich, rolle: "mitglied" });
            if (error) throw new Error(`liga_mitglieder: ${error.message}`);
            l.mitglieder.push(ich);
            dazu++;
          }
      liste = liste.slice();
      return { neu, ligen: liste.length, ich_dazu: dazu };
    }

    // ---------- dueli ----------
    case "duelle": {
      if (!DATUM.test(b.von) || !DATUM.test(b.bis) || b.bis < b.von) throw h.fehler(400, "zeitraum");
      const datumi = tageVon(b.von, b.bis); // 77-09: i budući dani
      if (datumi.length < 2) return { neu: 0 };
      const alle = await testSpieler(db);
      if (alle.length < 2) return { neu: 0 };
      const ids = alle.map((s) => s.user_id);
      // pitanja po temi (najmanje 5 tema sa po 6 pitanja): aktivna prava pitanja igre (Duell-master), bez testnih;
      // po temi najviše 400 (dovoljno za simulaciju, upit ostaje malen)
      const themen = async () => {
        const { data: fq, error } = await db.rpc("testdaten_duell_fragen", { p_spiel: SPIEL, p_pro_thema: 400 });
        if (error) throw new Error(`duell_fragen: ${error.message}`);
        const m = new Map<string, DuellFrage[]>();
        for (const f of (fq ?? []) as { id: string; thema: string | null; bereich: string; antworten: { richtig?: boolean }[] }[]) {
          if (!Array.isArray(f.antworten) || f.antworten.length !== 4 || f.antworten.filter((x) => x.richtig).length !== 1) continue;
          const th = f.thema ?? f.bereich;
          m.set(th, [...(m.get(th) ?? []), { id: f.id, thema: th, antworten: f.antworten }]);
        }
        for (const [th, qs] of m) if (qs.length < 6) m.delete(th);
        return m;
      };
      const nachThema = await themen();
      if (nachThema.size < 5) return { neu: 0, zu_wenig_fragen: true, themen: nachThema.size };
      const rnd = zufall(31337);
      const skillMap = new Map(ids.map((id) => [id, 0.4 + rnd() * 0.45]));
      skillMap.set(ich, 0.68);
      const skill = (id: string) => skillMap.get(id) ?? 0.6;
      const wertung = new Map<string, Wertung>();
      const w0 = await inTeilen<Wertung & { user_id: string }>([...ids, ich], (teil) => db.from("duell_wertung").select("user_id, rating, duelle, siege, remis, niederlagen").in("user_id", teil));
      for (const r of w0) wertung.set(r.user_id, { rating: r.rating, duelle: r.duelle, siege: r.siege, remis: r.remis, niederlagen: r.niederlagen });
      const w = (id: string) => wertung.get(id) ?? wertung.set(id, { rating: 1000, duelle: 0, siege: 0, remis: 0, niederlagen: 0 }).get(id)!;
      const { count: schon } = await db.from("duelle").select("id", { count: "exact", head: true }).in("spieler_a", ids.slice(0, 50)).eq("status", "beendet");
      const anzahl = schon ? 0 : Math.max(0, Math.min(5000, Math.floor(Number(b.anzahl) || 0)));
      const plan: { a: string; b: string; ende: string }[] = [];
      for (let i = 0; i < anzahl; i++) {
        const datum = datumi[Math.min(datumi.length - 1, Math.floor(Math.pow(rnd(), 0.6) * datumi.length))];
        const a = pick(rnd, alle).user_id;
        let bb = pick(rnd, alle).user_id;
        while (bb === a) bb = pick(rnd, alle).user_id;
        plan.push({ a, b: bb, ende: lokalIso(datum, 8 * 60 + Math.floor(rnd() * 14 * 60)) });
      }
      // admin: 25 završenih duela protiv testnih igrača (ako ih još nema)
      let ichNeu = 0;
      if (b.ich === true) {
        const { count: meine } = await db.from("duelle").select("id", { count: "exact", head: true }).eq("status", "beendet").or(`spieler_a.eq.${ich},spieler_b.eq.${ich}`);
        if ((meine ?? 0) < 20)
          for (let i = 0; i < 25; i++) {
            const datum = datumi[Math.min(datumi.length - 1, Math.floor(Math.pow(rnd(), 0.5) * datumi.length))];
            const g = pick(rnd, alle).user_id;
            const ende = lokalIso(datum, 9 * 60 + Math.floor(rnd() * 12 * 60));
            plan.push(rnd() < 0.5 ? { a: ich, b: g, ende } : { a: g, b: ich, ende });
            ichNeu++;
          }
      }
      plan.sort((x, y) => x.ende.localeCompare(y.ende));
      const duelle: Record<string, unknown>[] = [];
      const runden: Record<string, unknown>[] = [];
      const antworten: Record<string, unknown>[] = [];
      for (const p of plan) {
        const d = duellBauen(rnd, nachThema, p.a, p.b, p.ende, true, skill, uuid);
        const erg = d.pa > d.pb ? "a" : d.pb > d.pa ? "b" : "remis";
        const wa = w(p.a);
        const wb = w(p.b);
        const { va, vb } = eloSchritt(wa, wb, erg);
        duelle.push({
          id: d.id, art: "zufall", liga_id: null, spieler_a: p.a, spieler_b: p.b, status: "beendet", runde: 5, am_zug: null, frist: null,
          bestaetigt_a: true, bestaetigt_b: true, punkte_a: d.pa, punkte_b: d.pb, ergebnis: erg,
          elo_a_vorher: va, elo_a_nachher: wa.rating, elo_b_vorher: vb, elo_b_nachher: wb.rating, erstellt: d.startIso, beendet: p.ende, modus: "ganz",
        });
        runden.push(...d.runden);
        antworten.push(...d.antworten);
      }
      // admin: 3 otvorena izazova iz zajedničke Freundeslige (izazivač je odigrao svih 15 pitanja)
      let izazovi = 0;
      if (b.ich === true) {
        const { count: offen } = await db.from("duelle").select("id", { count: "exact", head: true }).eq("spieler_b", ich).eq("status", "angefragt");
        if ((offen ?? 0) < 3) {
          const { data: lm } = await db.from("liga_mitglieder").select("liga_id").eq("user_id", ich);
          const ligaIds = (lm ?? []).map((x: { liga_id: string }) => x.liga_id);
          const { data: mit } = ligaIds.length ? await db.from("liga_mitglieder").select("liga_id, user_id").in("liga_id", ligaIds) : { data: [] };
          const reg = new Set(alle.filter((s) => !s.gast).map((s) => s.user_id));
          const gegner = mischen(rnd, ((mit ?? []) as { liga_id: string; user_id: string }[]).filter((m) => m.user_id !== ich && reg.has(m.user_id)));
          const gesehen = new Set<string>();
          for (const g of gegner) {
            if (izazovi >= 3 || gesehen.has(g.user_id)) continue;
            gesehen.add(g.user_id);
            const d = duellBauen(rnd, nachThema, g.user_id, ich, new Date(Date.now() - 30 * 60000).toISOString(), false, skill, uuid);
            duelle.push({
              id: d.id, art: "liga", liga_id: g.liga_id, spieler_a: g.user_id, spieler_b: ich, status: "angefragt", runde: 1, am_zug: ich,
              frist: new Date(Date.now() + 23 * 3600000).toISOString(), bestaetigt_a: true, bestaetigt_b: false, punkte_a: d.pa, punkte_b: 0, erstellt: d.startIso, modus: "ganz",
            });
            runden.push(...d.runden);
            antworten.push(...d.antworten);
            izazovi++;
          }
        }
      }
      // izazov iz lige strogo traži Fahrschein (okidač fs_duell_neu) – testni izazivač dobiva jednu besplatnu kartu (kao od admina)
      const izazivaci = duelle.filter((d) => d.art === "liga").map((d) => d.spieler_a as string);
      if (izazivaci.length) {
        const { error: ef } = await db.rpc("testdaten_fahrschein", { p_users: izazivaci });
        if (ef) throw new Error(`testdaten_fahrschein: ${ef.message}`);
      }
      await inBloecken(db, "duelle", duelle, 300);
      await inBloecken(db, "duell_runden", runden, 500);
      await inBloecken(db, "duell_antworten", antworten, 1000);
      const wz = [...wertung.entries()].map(([user_id, x]) => ({ user_id, ...x, aktualisiert: new Date().toISOString() }));
      for (let i = 0; i < wz.length; i += 300) {
        const { error: e } = await db.from("duell_wertung").upsert(wz.slice(i, i + 300), { onConflict: "user_id" });
        if (e) throw new Error(`duell_wertung: ${e.message}`);
      }
      return { neu: plan.length - ichNeu, ich: ichNeu, izazovi };
    }

    // ---------- Bahnpunkte i Erfolge ----------
    case "fortschritt": {
      const offset = Math.max(0, Math.floor(Number(b.offset) || 0));
      const limit = Math.max(1, Math.min(50, Math.floor(Number(b.limit) || 25)));
      const ids = (await testSpieler(db)).map((s) => s.user_id);
      const teil = ids.slice(offset, offset + limit);
      if (b.ich === true && offset === 0) teil.push(...(await meineKonten(db, ich))); // 68-03: i testni računi
      for (const id of teil) {
        const { error } = await db.rpc("fortschritt_berechnen", { p_user: id });
        if (error) throw new Error(`fortschritt_berechnen: ${error.message}`);
      }
      return { weiter: offset + limit < ids.length, gesamt: ids.length };
    }

    // ---------- brisanje ----------
    case "loeschen": {
      const limit = Math.max(1, Math.min(50, Math.floor(Number(b.limit) || 25)));
      const alle = await testSpieler(db);
      const teil = alle.slice(0, limit).map((s) => s.user_id);
      if (teil.length) {
        // dueli i lige testnih igrača (vlasnik lige bi inače ostao prazan), zatim računi (profil, vožnje, članstva idu s njima)
        for (const kol of ["spieler_a", "spieler_b"]) {
          const { error } = await db.from("duelle").delete().in(kol, teil);
          if (error) throw new Error(`duelle: ${error.message}`);
        }
        const { error: e1 } = await db.from("ligen").delete().in("besitzer", teil);
        if (e1) throw new Error(`ligen: ${e1.message}`);
        for (const id of teil) {
          const { error } = await db.auth.admin.deleteUser(id);
          if (error && !/not found/i.test(error.message)) throw new Error(`deleteUser: ${error.message}`);
          await db.from("testdaten_spieler").delete().eq("user_id", id);
        }
        return { geloescht: teil.length, rest: alle.length - teil.length };
      }
      // na kraju: testne vožnje pravih računa, testna pitanja, prijave bez upisa, statistika dana iznova
      const { data: jt } = await db.from("journeys").select("id, daily_offer_id").filter("hin_result->>testdaten", "eq", "true").range(0, 9999);
      const tage = new Set((jt ?? []).map((j: { daily_offer_id: number }) => j.daily_offer_id));
      for (let i = 0; i < (jt ?? []).length; i += 200) await db.from("journeys").delete().in("id", jt!.slice(i, i + 200).map((j: { id: string }) => j.id));
      await db.from("duell_fragen").delete().eq("paket", "testdaten");
      await db.rpc("testdaten_aufraeumen");
      const { data: offers } = await db.from("daily_offers").select("id, game_date").eq("igra", SPIEL).range(0, 999); // 77-09: i budući dani (testni podaci smiju biti u budućnosti)
      const { R } = h.spielDaten(SPIEL);
      for (const o of (offers ?? []) as { id: number; game_date: string }[]) {
        // 68-03: brojači dana iznova iz preostalih vožnji (brisanje ih prije nije umanjivalo)
        const { error: ez } = await db.rpc("zaehler_neu_aus_fahrten", { p_offer: o.id });
        if (ez) throw new Error(`zaehler_neu_aus_fahrten: ${ez.message}`);
        await db.rpc("stats_berechnen", { p_offer: o.id, p_min: R.seltenheit_min_fahrten ?? 50, p_k: R.seltenheit_k ?? 100, p_final: o.game_date < heute });
      }
      for (const konto of await meineKonten(db, ich)) {
        const { error: e2 } = await db.rpc("fortschritt_berechnen", { p_user: konto });
        if (e2) throw new Error(`fortschritt_berechnen: ${e2.message}`);
      }
      return { geloescht: 0, rest: 0, fertig: true, meine_fahrten: jt?.length ?? 0, tage: tage.size };
    }
    default:
      throw h.fehler(400, "schritt_unbekannt");
  }
}
