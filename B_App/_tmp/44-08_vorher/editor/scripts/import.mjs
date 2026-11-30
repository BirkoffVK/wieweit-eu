// Sprint 09a – uvoz izvornih Excel lista (ChatGPT) u bazu pitanja: YAML u gitu, jedna datoteka po pitanju.
// Odluke Kresimira 19. 11. 2026 (A_Doku/AC_Sprint/09_Editor_Aplikacija.md): Excel je ULAZ, baza su YAML-datoteke,
// živi skup podataka – uvoz se smije ponavljati (dopunjuje, ne pregazi uređeno).
//
// Pokretanje (iz B_App/editor; jednom `npm install`):
//   npm run import                 ← uvoz svih datoteka iz content/source-liste (+ izvješće)
//   npm run import -- --trocken    ← samo izvješće, ništa se ne piše
//   npm run import -- --freigabe   ← uz uvoz: pitanja „Spremno“ u Excelu (QA 27. 11.) koja su još „entwurf“ postaju
//                                    „bereit“ + freigabe; kratki zatvoreni popisi dobivaju kurzliste/komplett (≤12 / ≤20
//                                    aktivnih odgovora). Objavljena pitanja i ona s drugim statusom se ne diraju.
//   npm run import -- --regio nord ← Regio: content/source-liste/DE-R1/ → content/katalog-regio/nord/
//
// Izvorne liste od 20. 11. 2026: content/source-liste/DE-DE/ (glavna igra) i DE-<liga>/ (Regio, liga iz spiele.yaml).
// Regio format: „R1 00 Katalog pitanja - Grupa GG.xlsx“ (listovi „Struktura R1“: Liga, Grupa, Naziv grupe, Šifra podgrupe,
// Naziv podgrupe; „Pitanja R1“: Šifra, Liga, Grupa, Podgrupa, Pitanje, Status) + „R1 GG …xlsx“ (listovi R1.GG.PP, stupci
// kao u glavnoj igri). Oznaka lige se pri uvozu skida: R1.01.02.03 → 01.02.03 (u igri kat_nord_01_02_03).
//
// Ulaz (content/source-liste/):
//   „00 Katalog pitanja.xlsx“      listovi „Struktura (24 Grupe)“ i „Pitanja“ (šifra GG.PP.QQ, pitanje, status)
//   „GG …xlsx“                     po grupi, listovi GG.PP: Rang, Šifra odgovora, Šifra pitanja, Pitanje, Kanonski odgovor,
//                                  Alias/Varijacije, Učestalost (DE Wiki/mj.), Status
//   preskače se: datoteke s „izvorne liste“ u imenu (stari radni materijal)
// Izlaz (content/katalog/):
//   gruppen.yaml                   24 grupe i 144 podgrupe; polje bereich (8 područja igre) popunjava se u editoru
//   GG/GG.PP.QQ.yaml               pitanje + odgovori (sortirani po učestalosti); rijetkost NE sprema se – računa build
//   uvoz-izvjesce.md               što je uvezeno, upozorenja (duplikati, bez posjećenosti, prekratki popisi …)
// Ponovni uvoz: postojeće datoteke zadržavaju sve što je uređeno (pitanje, granice, područje, status, imena, aliasi);
// odgovori iz popisa `entfernt` (obrisani u editoru ili ispravcima) se ne vraćaju;
// dodaju se novi odgovori (po šifri), a posjećenost se upiše samo gdje je nema.
import fs from "node:fs";
import path from "node:path";
import XLSX from "xlsx";
import { B_APP, QUELLE, REGIO, LIGA, EDITION, KATALOG as ZIEL, heute, norm, lesenYaml, schreibenYaml, FRAGE_KOPF, sortierenAntworten, schaetzen } from "../lib/katalog.mjs";

const TROCKEN = process.argv.includes("--trocken");
const FREIGABE = process.argv.includes("--freigabe");
const HEUTE = heute();

// prag za „prekratak popis“ – isto pravilo kao B_App/CLAUDE.md (otvorena 100+, ostala 30+; komplett = bez minimuma).
// Nova pitanja dok nemaju typ računaju se kao „ostala“ (30+).
const minAntworten = (q) => (q.komplett ? 0 : q.typ === "offen" ? 100 : 30);

// ---------- Excel ----------
// SheetJS: ChatGPT-ove datoteke imaju XML s prefiksom „x:“ (OpenXML SDK), koji exceljs ne čita.
function lesenXlsx(p) {
  return XLSX.read(fs.readFileSync(p), { type: "buffer" });
}
function zeilen(ws) {
  return XLSX.utils
    .sheet_to_json(ws, { header: 1, raw: true, defval: null })
    .map((r) => r.map((x) => (typeof x === "string" ? x.trim() : x)));
}
// tablica od retka čiji je prvi stupac `kopf`
function tabelle(ws, kopf) {
  const z = zeilen(ws);
  const i = z.findIndex((r) => String(r[0] ?? "").trim() === kopf);
  return i < 0 ? [] : z.slice(i + 1).filter((r) => r.some((x) => x != null && x !== ""));
}
// redak odgovora prepoznaje se po šifri (GG.PP.QQ_RRR) – zaglavlje „Rang“ nema na svakom listu
const ANTWORT_CODE = /^\d{2}\.\d{2}\.\d{2}_\d{3}$/;
const text = (x) => (x == null ? "" : String(x).trim());
const zahl = (x) => {
  if (x == null || x === "") return null;
  const n = Number(String(x).replace(/[^\d.,-]/g, "").replace(/\./g, "").replace(",", "."));
  return Number.isFinite(n) && n >= 0 ? Math.round(n) : null;
};
// šifre: tekst „01.02.03“; zaštita ako je Excel ipak napravio broj
const sifra = (x, teile) => {
  const t = text(x);
  if (!t) return "";
  const s = t.split(".").map((p) => p.padStart(2, "0"));
  return s.length === teile ? s.join(".") : t;
};
function aliaseAus(rohAlias, name) {
  const t = text(rohAlias);
  if (!t) return [];
  const teile = (t.includes(";") ? t.split(";") : t.split(",")).map((x) => x.trim()).filter(Boolean);
  const seen = new Set([norm(name)]);
  const out = [];
  for (const a of teile) {
    const n = norm(a);
    if (!n || seen.has(n)) continue;
    seen.add(n);
    out.push(a);
  }
  return out;
}

// oznaka lige (R1.) se skida; tuđa liga = greška u datoteci
const LIGA_RE = /^(R\d+)\./;
const fremdeLiga = new Set();
const ohneLiga = (x) => {
  const t = text(x);
  const m = t.match(LIGA_RE);
  if (!m) return t;
  if (m[1] !== LIGA) fremdeLiga.add(m[1]);
  return t.slice(m[0].length);
};
const dateiName = (f) => f.replace(/^R\d+\s+/, "");

const schreiben = (p, kopf, obj) => schreibenYaml(p, kopf, obj, { trocken: TROCKEN });

function main() {
  if (REGIO && !LIGA) throw new Error(`regija „${REGIO}“ nema polje liga u content/spiele.yaml`);
  if (!fs.existsSync(QUELLE)) throw new Error(`nema mape ${path.relative(B_APP, QUELLE)}`);
  const dateien = fs.readdirSync(QUELLE).filter((f) => f.toLowerCase().endsWith(".xlsx") && !f.startsWith("~$"));
  const katalogDateien = dateien.filter((f) => /katalog/i.test(f));
  if (!katalogDateien.length) throw new Error(`u ${QUELLE} nema datoteke Kataloga („… Katalog …xlsx“)`);
  const gruppenDateien = dateien.filter((f) => !katalogDateien.includes(f) && !/izvorne liste/i.test(f) && /^\d{2}\b/.test(dateiName(f)));
  const preskoceno = dateien.filter((f) => !katalogDateien.includes(f) && !gruppenDateien.includes(f));

  // ---- Katalog (glavna igra: jedna datoteka; Regio: po jedna za svaku grupu) ----
  const gruppen = new Map(); // GG → { name, untergruppen: Map(GG.PP → {name, geplant}) }
  const fragen = new Map(); // GG.PP.QQ → { frage, status, gruppe, untergruppe }
  for (const katalogDatei of katalogDateien) {
    const wbK = lesenXlsx(path.join(QUELLE, katalogDatei));
    const blatt = (re) => wbK.Sheets[wbK.SheetNames.find((n) => re.test(n))];
    const wsS = blatt(/struktura/i);
    const wsP = blatt(/pitanja/i);
    if (!wsS || !wsP) throw new Error(`${katalogDatei}: nedostaje list „Struktura“ ili „Pitanja“`);
    // glavna igra: Grupa # | Naziv | Šifra podgrupe | Naziv podgrupe | Planirano; Regio: Liga | Grupa | Naziv | Šifra podgrupe | Naziv podgrupe
    const regioS = tabelle(wsS, "Liga");
    const strukt = regioS.length
      ? regioS.map((r) => ({ g: sifra(r[1], 1), name: text(r[2]), u: sifra(ohneLiga(r[3]), 2), uname: text(r[4]), geplant: null }))
      : tabelle(wsS, "Grupa #").map((r) => ({ g: sifra(r[0], 1), name: text(r[1]), u: sifra(r[2], 2), uname: text(r[3]), geplant: zahl(r[4]) }));
    for (const x of strukt) {
      if (!x.g || !/^\d{2}\.\d{2}$/.test(x.u)) continue;
      if (!gruppen.has(x.g)) gruppen.set(x.g, { name: x.name, untergruppen: new Map() });
      gruppen.get(x.g).untergruppen.set(x.u, { name: x.uname, geplant: x.geplant });
    }
    for (const r of tabelle(wsP, "Šifra pitanja")) {
      const c = sifra(ohneLiga(r[0]), 3);
      if (!/^\d{2}\.\d{2}\.\d{2}$/.test(c)) continue;
      fragen.set(c, { frage: text(r[4]), status: text(r[5]), gruppe: c.slice(0, 2), untergruppe: c.slice(0, 5) });
    }
  }

  // ---- datoteke grupa ----
  const antworten = new Map(); // GG.PP.QQ → [{...}]
  const quelle = new Map(); // GG.PP.QQ → "datoteka#list"
  const warnungen = [];
  for (const f of gruppenDateien) {
    const wb = lesenXlsx(path.join(QUELLE, f));
    for (const blattName of wb.SheetNames) {
      if (!/^\d{2}\.\d{2}$/.test(ohneLiga(blattName))) continue;
      const ws = { name: blattName };
      for (const r of zeilen(wb.Sheets[blattName])) {
        const ac = ohneLiga(r[1]);
        if (!ANTWORT_CODE.test(ac)) continue;
        const qc = sifra(ohneLiga(r[2]), 3);
        const name = text(r[4]);
        if (!qc || !name) continue;
        if (!fragen.has(qc)) warnungen.push(`${f}#${ws.name}: pitanje ${qc} nije u Katalogu`);
        const liste = antworten.get(qc) ?? [];
        liste.push({
          code: ac || `${qc}_${String(liste.length + 1).padStart(3, "0")}`,
          name,
          aliase: aliaseAus(r[5], name),
          pv_monat: zahl(r[6]),
          status: text(r[7]) || null,
          _rang: zahl(r[0]),
        });
        antworten.set(qc, liste);
        quelle.set(qc, `${f}#${ws.name.trim()}`);
      }
    }
  }

  // ---- gruppen.yaml (bereich se ne pregazi) ----
  const gPfad = path.join(ZIEL, "gruppen.yaml");
  const altG = fs.existsSync(gPfad) ? lesenYaml(gPfad) ?? {} : {};
  const gruppenObj = new Map(); // Map: ključevi „01“…„24“ ostaju redom (u objektu bi „10“ išao prvi)
  for (const [g, x] of [...gruppen.entries()].sort()) {
    const alt = altG?.[g] ?? {};
    gruppenObj.set(g, {
      name: x.name,
      bereich: alt.bereich ?? null,
      untergruppen: new Map([...x.untergruppen.entries()].sort().map(([u, v]) => [u, { name: v.name, geplant: v.geplant }])),
    });
  }
  schreiben(
    gPfad,
    " Wie weit? – grupe i podgrupe kataloga (uvoz iz „00 Katalog pitanja.xlsx“, Sprint 09a).\n bereich = jedno od 8 područja igre (geografie, natur, essen, sport, kultur, wissenschaft, alltag, offen) – popunjava se u editoru.",
    gruppenObj
  );

  // ---- pitanja ----
  // „Uvoz uvijek sve“ (odluka Kresimira 20. 11. 2026): tekst pitanja i popis odgovora (šifre, imena, aliasi) dolaze iz
  // Excela; naše izmjene ostaju – vezane uz IME odgovora, ne uz šifru (nova verzija liste može promijeniti šifre):
  //   frage        naša izmjena = frage ≠ frage_quelle (tekst iz Excela pri zadnjem uvozu) → ostaje naša
  //   umbenannt    { ime iz Excela: naše ime } – preimenovanja u editoru / ispravcima
  //   entfernt     [{ code, name }] – maknuti odgovori, ne vraćaju se (po imenu)
  //   eigen: true  odgovor dodan u editoru – ostaje i kad ga nema u Excelu
  //   po odgovoru  jackpot (Raketa), artikel, izmjerena Wikipedija (pv_quelle: wiki) i ostala naša polja; aliasi se spajaju
  //   pitanje      status, freigabe, veroeffentlicht, bereich, typ, komplett, modus, grenzen, težina, lakoća … ostaju
  // Objavljeno pitanje (veroeffentlicht) uvoz ne dira – promjena ide u novo izdanje.
  // --abgleich: jednokratno usklađivanje postojećih datoteka s Excelom (upiše frage_quelle, umbenannt, entfernt, eigen
  // iz razlike; odgovori i pitanja se ne mijenjaju) – nakon toga običan uvoz ne bi smio ništa promijeniti.
  const ABGLEICH = process.argv.includes("--abgleich");
  const stat = { neu: 0, aktualisiert: 0, unveraendert: 0, ohneAntworten: 0, antworten: 0, neueAntworten: 0, gesperrt: 0, abgleich: 0 };
  const probleme = { duplikat: [], ohnePv: [], kurz: [], leer: [], statusAntwort: new Map(), gesperrt: [], raketen: [], weg: [] };
  // usporedba bez obzira na redoslijed ključeva (stand se ne računa)
  const kanon = (v) => (Array.isArray(v) ? v.map(kanon) : v && typeof v === "object" ? Object.fromEntries(Object.keys(v).sort().map((k) => [k, kanon(v[k])])) : v);
  const vergleich = (o) => JSON.stringify(kanon({ ...o, stand: null }));
  for (const [qc, q] of [...fragen.entries()].sort()) {
    const liste = antworten.get(qc) ?? [];
    const g = q.gruppe;
    const pfad = path.join(ZIEL, g, `${qc}.yaml`);
    const alt = fs.existsSync(pfad) ? lesenYaml(pfad) : null;
    if (!liste.length && !alt) {
      stat.ohneAntworten++;
      continue; // grupa još nije stigla – datoteka nastaje kad stignu odgovori
    }
    if (alt && (alt.veroeffentlicht ?? []).length) {
      stat.gesperrt++;
      probleme.gesperrt.push(qc);
      continue;
    }
    const altAnt = alt?.antworten ?? [];

    if (ABGLEICH && alt) {
      // razlika postojeće datoteke i Excela → zapis naših izmjena (ništa drugo se ne mijenja)
      const altPoCodu = new Map(altAnt.map((a) => [a.code, a]));
      const altNamen = new Set(altAnt.flatMap((a) => [a.name, ...(a.aliase ?? [])].map(norm)));
      const excelCodes = new Set(liste.map((e) => e.code));
      const umbenannt = { ...(alt.umbenannt ?? {}) };
      const entfernt = new Map((alt.entfernt ?? []).map((x) => (typeof x === "string" ? [x, { code: x, name: null }] : [x.code, x])));
      for (const e of liste) {
        if (altNamen.has(norm(e.name))) continue; // postoji (kao ime ili alias)
        const x = altPoCodu.get(e.code);
        if (x && !umbenannt[e.name]) umbenannt[e.name] = x.name; // ista šifra, drugo ime = preimenovano
        else if (!x) entfernt.set(e.code, { code: e.code, name: e.name }); // nema ga = maknut
      }
      for (const [c, x] of entfernt) if (!x.name) x.name = liste.find((e) => e.code === c)?.name ?? null;
      const obj = { ...alt, frage_quelle: q.frage };
      if (Object.keys(umbenannt).length) obj.umbenannt = umbenannt;
      const ent = [...entfernt.values()].filter((x) => x.name).sort((a, b) => a.code.localeCompare(b.code));
      if (ent.length) obj.entfernt = ent;
      else delete obj.entfernt;
      obj.antworten = altAnt.map((a) => (excelCodes.has(a.code) || liste.some((e) => norm(e.name) === norm(a.name)) || (umbenannt && Object.values(umbenannt).some((n) => norm(n) === norm(a.name))) ? a : { ...a, eigen: true }));
      if (vergleich(obj) !== vergleich(alt)) {
        stat.abgleich++;
        schreiben(pfad, FRAGE_KOPF, obj);
      }
      continue;
    }

    // ---- novi popis odgovora iz Excela + naše izmjene ----
    const umbenannt = alt?.umbenannt ?? {};
    const umb = new Map(Object.entries(umbenannt).map(([k, v]) => [norm(k), v]));
    const weg = new Set((alt?.entfernt ?? []).map((x) => norm(typeof x === "string" ? "" : x.name ?? "")).filter(Boolean));
    // postojeći odgovor: najprije po imenu, zatim po aliasu (spojeni / preimenovani s aliasom)
    // više odgovora istog normaliziranog imena (duplikat u bazi): prednost ima onaj s istom šifrom
    const poImenuListe = new Map();
    for (const a of altAnt) poImenuListe.set(norm(a.name), [...(poImenuListe.get(norm(a.name)) ?? []), a]);
    const poImenu = { get: (n, code) => { const l = poImenuListe.get(n); return l ? l.find((a) => a.code === code) ?? l[0] : undefined; } };
    const poAliasu = new Map();
    for (const a of altAnt) for (const t of a.aliase ?? []) if (!poAliasu.has(norm(t))) poAliasu.set(norm(t), a);
    const zielName = (e) => umb.get(norm(e.name)) ?? e.name;
    const exakt = new Set(liste.map((e) => poImenu.get(norm(zielName(e)), e.code)).filter(Boolean));
    const genutzt = new Set();
    const ausBestand = new Set(); // odgovori koji već postoje u bazi
    const neu = [];
    const namen = new Set();
    for (const e of liste) {
      const name = zielName(e);
      if (weg.has(norm(e.name)) || weg.has(norm(name))) continue; // maknut
      const mExakt = poImenu.get(norm(name), e.code);
      const mAlias = mExakt ? null : poAliasu.get(norm(name));
      if (mAlias && exakt.has(mAlias)) continue; // spojen u odgovor koji Excel ima i pod pravim imenom
      const m = mExakt ?? mAlias;
      if (m && genutzt.has(m)) continue; // isti odgovor već preuzet
      const konacno = m?.name ?? name;
      const n = norm(konacno);
      // dvaput u Excelu ili alias drugog odgovora – osim ako je to zaseban postojeći odgovor (duplikat ostaje, javlja se)
      if (!m && (namen.has(n) || namen.has(norm(name)))) continue;
      if (m) genutzt.add(m);
      const aliase = [...new Set([...(m?.aliase ?? []), ...e.aliase, ...(norm(name) !== n ? [name] : [])].filter((x) => norm(x) !== n))];
      // postojeći odgovor zadržava sva svoja polja (Raketa, članak, Wikipedija, pv_excel …); iz Excela dolaze šifra i aliasi
      const a = m
        ? { ...m, code: e.code, name: konacno, aliase, status: e.status ?? m.status ?? null }
        : { code: e.code, name: konacno, aliase, pv_monat: e.pv_monat ?? null, status: e.status ?? null };
      neu.push(a);
      if (m) ausBestand.add(a);
      for (const t of [a.name, ...a.aliase, name]) namen.add(norm(t));
    }
    // aliasi spojenih odgovora: Excel-odgovor koji je u bazi alias nekog drugog → preskočen gore (namen); ali alias
    // može doći i nakon odgovora u Excelu – zato još jednom: izbaci odgovore čije je ime alias drugog
    const aliasVon = new Map();
    for (const a of neu) for (const t of a.aliase) aliasVon.set(norm(t), a);
    const ohneAlias = neu.filter((a) => ausBestand.has(a) || !(aliasVon.has(norm(a.name)) && aliasVon.get(norm(a.name)) !== a));
    // naši dodani odgovori (eigen) ostaju; šifra se mijenja samo ako je sudara s Excelom
    const codes = new Set(ohneAlias.map((a) => a.code));
    let max = Math.max(0, ...[...codes, ...altAnt.map((a) => a.code)].map((c) => Number(String(c).slice(-3)) || 0));
    for (const a of altAnt) {
      if (genutzt.has(a) || !a.eigen || namen.has(norm(a.name))) continue;
      const x = { ...a };
      if (codes.has(x.code)) x.code = `${qc}_${String(++max).padStart(3, "0")}`;
      codes.add(x.code);
      ohneAlias.push(x);
    }
    for (const a of altAnt) if (!genutzt.has(a) && !a.eigen && !ohneAlias.some((b) => norm(b.name) === norm(a.name))) probleme.weg.push(`${qc}: „${a.name}“ (nema ga više u Excelu)`);
    const alle = sortierenAntworten(ohneAlias);
    // alias koji je ime ili alias drugog aktivnog odgovora istog pitanja: ostaje kod češćeg (ranijeg) odgovora, kod
    // ostalih se skida (QA 27. 11.: „Türgriff“ s aliasom „Türklinke“ uz zaseban odgovor „Türklinke“)
    const zauzeto = new Map(alle.filter((a) => a.status !== "Neaktivno").map((a) => [norm(a.name), a.code]));
    for (const a of alle) {
      if (a.status === "Neaktivno") continue;
      a.aliase = (a.aliase ?? []).filter((t) => {
        const n = norm(t);
        if (zauzeto.has(n) && zauzeto.get(n) !== a.code) return false;
        zauzeto.set(n, a.code);
        return true;
      });
    }
    const frageUredjena = alt && alt.frage_quelle != null && alt.frage !== alt.frage_quelle;
    const obj = {
      ...(alt ?? {}), // polja koja je editor dodao (schwierigkeit, kurzliste, leichtigkeit, umbenannt, entfernt …) ostaju
      code: qc,
      edition: alt?.edition ?? EDITION,
      gruppe: g,
      untergruppe: q.untergruppe,
      frage: frageUredjena ? alt.frage : q.frage,
      frage_quelle: q.frage,
      grenzen: alt?.grenzen ?? null,
      bereich: alt?.bereich ?? null,
      typ: alt?.typ ?? null,
      komplett: alt?.komplett ?? null,
      modus: alt?.modus ?? null,
      status: alt?.status ?? "entwurf",
      freigabe: alt?.freigabe ?? false,
      status_katalog: q.status || null,
      quelle: quelle.get(qc) ?? alt?.quelle ?? null,
      stand: alt?.stand ?? HEUTE,
      pv_zeitraum: alt?.pv_zeitraum ?? null,
      antworten: alle,
    };
    // privremena procjena učestalosti iz ranga, osim pitanja s Wikipedijom (20. 11. 2026); sortira na mjestu
    schaetzen(obj);
    // --freigabe (QA 27. 11. 2026): „Spremno“ iz Excela → bereit + freigabe (samo još neuređena „entwurf“ pitanja bez objave);
    // odgovori „Neaktivno“ (spojeni/uljezi) ne ulaze u igru (web/scripts/katalog.mjs), pa se broje samo aktivni
    if (FREIGABE && obj.status === "entwurf" && obj.status_katalog === "Spremno" && !(obj.veroeffentlicht ?? []).length) {
      obj.status = "bereit";
      obj.freigabe = true;
      const aktiv = obj.antworten.filter((a) => a.status !== "Neaktivno").length;
      if (obj.kurzliste == null && obj.komplett == null) {
        if (aktiv <= 12) { obj.kurzliste = true; obj.komplett = true; }
        else if (aktiv <= 20) obj.komplett = true;
      }
      stat.freigabe = (stat.freigabe ?? 0) + 1;
    }
    const geaendert = !alt || vergleich(obj) !== vergleich(alt);
    if (geaendert) obj.stand = HEUTE;
    if (geaendert && alt && process.env.UVOZ_DIFF) {
      // dijagnostika: što bi se promijenilo (UVOZ_DIFF=1 npm run import -- --trocken)
      const kl = Object.keys({ ...obj, ...alt }).filter((k) => k !== "stand" && k !== "antworten" && JSON.stringify(obj[k]) !== JSON.stringify(alt[k]));
      const an = [];
      const ap = new Map(altAnt.map((x) => [x.code, x]));
      for (const x of obj.antworten) { const y = ap.get(x.code); if (!y) an.push(`+${x.code} ${x.name}`); else if (JSON.stringify(x) !== JSON.stringify(y)) an.push(`~${x.code} ${JSON.stringify(y)} → ${JSON.stringify(x)}`); }
      for (const y of altAnt) if (!obj.antworten.some((x) => x.code === y.code)) an.push(`-${y.code} ${y.name}`);
      if (JSON.stringify(obj.antworten.map((x) => x.code)) !== JSON.stringify(altAnt.map((x) => x.code))) an.push("redoslijed");
      if (process.env.UVOZ_DIFF === "2") console.log(qc, "EXCEL", liste.map((e) => e.code.slice(-3) + ":" + e.name).join(" | "), "\nALT", altAnt.map((x) => x.code.slice(-3) + ":" + x.name).join(" | "), "\nNEU", obj.antworten.map((x) => x.code.slice(-3) + ":" + x.name + ":" + x.pv_monat).join(" | "));
      console.log(qc, kl.join(","), "|", an.slice(0, 3).join(" ; "));
    }
    const neue = alt ? alle.filter((a) => !altAnt.some((b) => norm(b.name) === norm(a.name))).length : 0;
    if (!alt) stat.neu++;
    else if (geaendert) stat.aktualisiert++;
    else stat.unveraendert++;
    stat.antworten += alle.length;
    stat.neueAntworten += neue;

    // provjere
    const seen = new Map();
    for (const a of alle) {
      if (a.status === "Neaktivno") continue; // spojen u alias drugog odgovora ili uljez – ne ulazi u igru
      for (const t of [a.name, ...(a.aliase ?? [])]) {
        const n = norm(t);
        if (seen.has(n) && seen.get(n) !== a.code) probleme.duplikat.push(`${qc}: „${t}“ (${seen.get(n)} i ${a.code})`);
        else seen.set(n, a.code);
      }
      if (a.pv_monat == null) probleme.ohnePv.push(`${qc} ${a.code} ${a.name}`);
      if (a.status && a.status !== "Aktivno") probleme.statusAntwort.set(a.status, (probleme.statusAntwort.get(a.status) ?? 0) + 1);
    }
    const rak = alle.filter((a) => a.jackpot).length;
    if (alt && altAnt.some((a) => a.jackpot) && rak !== 2) probleme.raketen.push(`${qc}: ${rak} Rakete`);
    if (!alle.length) probleme.leer.push(qc);
    else if (alle.length < minAntworten(obj)) probleme.kurz.push(`${qc} (${alle.length}/${minAntworten(obj)}) ${obj.frage}`);

    if (geaendert) schreiben(pfad, FRAGE_KOPF, obj);
  }
  if (ABGLEICH) {
    console.log(`katalog: --abgleich – usklađeno ${stat.abgleich} datoteka${TROCKEN ? " (--trocken, ništa nije zapisano)" : ""}`);
    return;
  }

  // ---- izvješće ----
  const pv0 = probleme.ohnePv.length;
  const izvj = `# Uvoz kataloga – izvješće (${HEUTE})

Izvor: \`${path.relative(B_APP, QUELLE).replace(/\\/g, "/")}/\` · Katalog: ${katalogDateien.map((f) => `\`${f}\``).join(", ")}
Datoteke grupa: ${gruppenDateien.map((f) => `\`${f}\``).join(", ") || "—"}
Preskočeno: ${preskoceno.map((f) => `\`${f}\``).join(", ") || "—"}

| | |
|---|---|
| Grupa / podgrupa / pitanja u Katalogu | ${gruppen.size} / ${[...gruppen.values()].reduce((s, g) => s + g.untergruppen.size, 0)} / ${fragen.size} |
| Pitanja s odgovorima (datoteke) | ${stat.neu + stat.aktualisiert + stat.unveraendert} (novih ${stat.neu}, dopunjenih ${stat.aktualisiert}, bez promjene ${stat.unveraendert}) |
| Pitanja bez odgovora (grupa još nije stigla) | ${stat.ohneAntworten} |
| Odgovora ukupno | ${stat.antworten}${stat.neueAntworten ? ` (novih u postojećim pitanjima: ${stat.neueAntworten})` : ""} |
| Odgovora bez posjećenosti | ${pv0} |
| Prekratki popisi (otvorena < 100, ostala < 30, bez \`komplett\`) | ${probleme.kurz.length} |
| Duplikati (ime/alias dvaput u istom pitanju) | ${probleme.duplikat.length} |
| Objavljena pitanja (zaključana, uvoz ih ne dira) | ${stat.gesperrt} |
| Odgovori kojih više nema u Excelu (izbačeni) | ${probleme.weg.length} |
| Pitanja kojima Raketa više nije 2 | ${probleme.raketen.length} |
| Status odgovora ≠ Aktivno | ${[...probleme.statusAntwort.entries()].map(([k, v]) => `${k}: ${v}`).join(", ") || "—"} |

## Rakete ≠ 2 (provjeriti u editoru)
${probleme.raketen.map((x) => `- ${x}`).join("\n") || "—"}

## Odgovori kojih više nema u Excelu
${probleme.weg.map((x) => `- ${x}`).join("\n") || "—"}

## Duplikati
${probleme.duplikat.map((x) => `- ${x}`).join("\n") || "—"}

## Prekratki popisi (kandidati za produljenje – ChatGPT)
${probleme.kurz.map((x) => `- ${x}`).join("\n") || "—"}

## Upozorenja
${fremdeLiga.size ? `- šifre tuđe lige: ${[...fremdeLiga].join(", ")} (očekivano ${LIGA ?? "bez lige"})\n` : ""}${warnungen.map((x) => `- ${x}`).join("\n") || "—"}

## Odgovori bez posjećenosti (prvih 200)
${probleme.ohnePv.slice(0, 200).map((x) => `- ${x}`).join("\n") || "—"}${pv0 > 200 ? `\n- … i još ${pv0 - 200}` : ""}
`;
  if (!TROCKEN) fs.writeFileSync(path.join(ZIEL, "uvoz-izvjesce.md"), izvj);
  console.log(
    `katalog: ${fragen.size} pitanja u Katalogu · s odgovorima ${stat.neu + stat.aktualisiert + stat.unveraendert} (novih ${stat.neu}, dopunjenih ${stat.aktualisiert}) · ${stat.antworten} odgovora · bez posjećenosti ${pv0} · kratkih ${probleme.kurz.length} · duplikata ${probleme.duplikat.length}`
  );
  if (FREIGABE) console.log(`katalog: --freigabe – ${stat.freigabe ?? 0} pitanja → bereit + freigabe${TROCKEN ? " (--trocken)" : ""}`);
  console.log(TROCKEN ? "katalog: --trocken, ništa nije zapisano" : `katalog: izvješće u ${path.relative(B_APP, path.join(ZIEL, "uvoz-izvjesce.md")).replace(/\\/g, "/")}`);
}

try {
  main();
} catch (e) {
  console.error(e instanceof Error ? e.message : e);
  process.exit(1);
}
