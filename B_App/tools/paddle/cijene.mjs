// Sprint 104-07: cijene po zemljama u Paddleu (Solo i Family = 2 × Solo). Jedini izvor iznosa za sve četiri cijene.
// Pokretanje: node B_App/tools/paddle/cijene.mjs   → traži API ključ (ne ispisuje ga i ne sprema), pokaže razlike, pita prije upisa.
// Ključ određuje okruženje: pdl_sdbx_… = Sandbox, pdl_live_… = Live. Dozvole ključa: Products i Prices – Write (uključuje Read).
// Live: proizvode i cijene koji nedostaju skripta sama stvara, a svoje prepoznaje po custom_data.wieweit (ponovno pokretanje ne udvostručuje).
import readline from "node:readline";
import { Writable } from "node:stream";

const ID = {
  sandbox: {
    solo_monat: "pri_01m7wva2h7k4hshnmfbp0m6f45",
    solo_jahr: "pri_01m7wvchzb8574qrpzxb9m8xkx",
    family_monat: "pri_01makbt2957gn9r6wp39404y1w",
    family_jahr: "pri_01makbwncj8165sdebh6z1acvg",
  },
};
// Live: nazive vidi kupac na blagajni i na računu; porezna kategorija i količina (točno 1) iste su kao u Sandboxu
const PROIZVODI = {
  solo: { name: "WieWeit? - Solo", description: "Subscription for 1 account: full logbook and statistics, all Learn stations, extra tickets for duels" },
  family: { name: "WieWeit? - Family", description: "Subscription for up to 4 accounts: full logbook and statistics, all Learn stations, extra tickets for duels" },
};
const POREZNA_KATEGORIJA = "standard";
const VRSTE = ["solo_monat", "solo_jahr", "family_monat", "family_jahr"];
const ENV = { solo_monat: "MONAT", solo_jahr: "JAHR", family_monat: "FAMILIE_MONAT", family_jahr: "FAMILIE_JAHR" };
const API = { sandbox: "https://sandbox-api.paddle.com", live: "https://api.paddle.com" };

// Osnovna cijena (sve ostale zemlje) – skripta je samo provjerava, ne mijenja
const OSNOVNA = { valuta: "EUR", monat: 3.99, jahr: 29.99 };
// Solo iznosi; Family skripta sama računa kao 2 × Solo
const ZEMLJE = [
  { zemlje: ["CH"], valuta: "CHF", monat: 3.99, jahr: 29.99 },
  { zemlje: ["GB"], valuta: "GBP", monat: 3.49, jahr: 25.99 },
  { zemlje: ["US", "PR"], valuta: "USD", monat: 3.99, jahr: 29.99 }, // SAD: porez povrh cijene
  { zemlje: ["CA"], valuta: "CAD", monat: 5.99, jahr: 44.99 }, // Kanada: porez povrh cijene
  { zemlje: ["AU"], valuta: "AUD", monat: 5.99, jahr: 44.99 },
  { zemlje: ["NZ"], valuta: "NZD", monat: 6.99, jahr: 54.99 },
  { zemlje: ["MX"], valuta: "MXN", monat: 59, jahr: 449 },
  { zemlje: ["BR"], valuta: "BRL", monat: 14.9, jahr: 109.9 },
  { zemlje: ["CL"], valuta: "CLP", monat: 2990, jahr: 22990 },
  { zemlje: ["CO"], valuta: "COP", monat: 9900, jahr: 74900 },
  { zemlje: ["PE"], valuta: "PEN", monat: 9.9, jahr: 74.9 },
  { zemlje: ["AR", "UY", "PY", "BO", "EC", "GT", "HN", "SV", "NI", "CR", "PA", "DO"], valuta: "USD", monat: 2.99, jahr: 22.99 },
];
const BEZ_DECIMALA = new Set(["CLP"]);
const POREZ = "location"; // SAD i Kanada: porez povrh cijene; drugdje uključen

const najmanja = (iznos, valuta) => String(Math.round(iznos * (BEZ_DECIMALA.has(valuta) ? 1 : 100)));
const citljivo = (amount, valuta) => `${BEZ_DECIMALA.has(valuta) ? amount : (Number(amount) / 100).toFixed(2)} ${valuta}`;

function zeljeno(vrsta) {
  const [paket, razdoblje] = vrsta.split("_");
  const puta = paket === "family" ? 2 : 1;
  const cijena = (r) => ({ amount: String(Number(najmanja(r[razdoblje], r.valuta)) * puta), currency_code: r.valuta });
  return {
    osnovna: cijena(OSNOVNA),
    interval: razdoblje === "jahr" ? "year" : "month",
    overrides: ZEMLJE.map((r) => ({ country_codes: r.zemlje, unit_price: cijena(r) })),
  };
}
const poZemlji = (overrides) => {
  const m = new Map();
  for (const o of overrides ?? []) for (const z of o.country_codes) m.set(z, citljivo(o.unit_price.amount, o.unit_price.currency_code));
  return m;
};

function pitaj(tekst, skriveno = false) {
  return new Promise((ok) => {
    // skriveno: sve što readline ispisuje (i utipkani ključ) ide u prazno
    const output = skriveno ? new Writable({ write: (_a, _b, gotovo) => gotovo() }) : process.stdout;
    if (skriveno) process.stdout.write(tekst);
    const rl = readline.createInterface({ input: process.stdin, output, terminal: !!process.stdin.isTTY });
    rl.on("SIGINT", () => process.exit(1));
    rl.question(skriveno ? "" : tekst, (o) => {
      rl.close();
      if (skriveno) process.stdout.write("\n");
      ok(o.trim());
    });
  });
}

async function api(okruzenje, kljuc, put, metoda = "GET", tijelo) {
  const r = await fetch(API[okruzenje] + put, {
    method: metoda,
    headers: { Authorization: `Bearer ${kljuc}`, "Content-Type": "application/json" },
    body: tijelo ? JSON.stringify(tijelo) : undefined,
    signal: AbortSignal.timeout(30000),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`Paddle ${r.status}: ${j.error?.code ?? ""} ${j.error?.detail ?? ""} ${JSON.stringify(j.error?.errors ?? "")}`);
  return j.data;
}

// Live: svi aktivni proizvodi ili cijene koje je stvorila ova skripta, po oznaci
async function oznaceni(kljuc, put) {
  const m = new Map();
  for (let after = ""; ; ) {
    const lista = await api("live", kljuc, `${put}?per_page=200${after && `&after=${after}`}`);
    for (const x of lista) {
      const oznaka = x.custom_data?.wieweit;
      if (!oznaka) continue;
      if (m.has(oznaka)) throw new Error(`Oznaka ${oznaka} postoji dvaput (${m.get(oznaka).id}, ${x.id}). Suvišno arhiviraj u Paddleu. Ništa nije upisano.`);
      m.set(oznaka, x);
    }
    if (lista.length < 200) return m;
    after = lista.at(-1).id;
  }
}

function novaCijena(vrsta, proizvod) {
  const z = zeljeno(vrsta);
  const [paket] = vrsta.split("_");
  const godisnje = z.interval === "year";
  return {
    product_id: proizvod,
    name: godisnje ? "Yearly" : "Monthly",
    description: `${PROIZVODI[paket].name}, ${godisnje ? "yearly" : "monthly"}`,
    unit_price: z.osnovna,
    billing_cycle: { interval: z.interval, frequency: 1 },
    tax_mode: POREZ,
    unit_price_overrides: z.overrides,
    quantity: { minimum: 1, maximum: 1 },
    custom_data: { wieweit: vrsta },
  };
}

// Live: pronađi postojeće, pokaži što nedostaje, stvori nakon „da“. Vraća ID-jeve ili null (odustao).
async function idLive(kljuc) {
  const proizvodi = await oznaceni(kljuc, "/products"), cijene = await oznaceni(kljuc, "/prices");
  for (const vrsta of VRSTE) {
    const c = cijene.get(vrsta), p = proizvodi.get(vrsta.split("_")[0]);
    if (c && c.product_id !== p?.id) throw new Error(`Cijena ${vrsta} (${c.id}) nije uz aktivan proizvod ${vrsta.split("_")[0]}. Ništa nije upisano.`);
  }
  const noviP = Object.keys(PROIZVODI).filter((k) => !proizvodi.has(k)), noveC = VRSTE.filter((v) => !cijene.has(v));
  if (noviP.length || noveC.length) {
    console.log("Stvorit će se:");
    for (const k of noviP) console.log(`  proizvod ${PROIZVODI[k].name}`);
    for (const v of noveC) {
      const c = novaCijena(v);
      console.log(`  cijena ${c.description}: ${citljivo(c.unit_price.amount, c.unit_price.currency_code)}`);
      for (const o of c.unit_price_overrides) console.log(`    ${o.country_codes.join(", ")}: ${citljivo(o.unit_price.amount, o.unit_price.currency_code)}`);
    }
    if ((await pitaj("\nStvoriti u LIVE? (da/ne): ")).toLowerCase() !== "da") return null;
    for (const k of noviP) {
      proizvodi.set(k, await api("live", kljuc, "/products", "POST", { ...PROIZVODI[k], tax_category: POREZNA_KATEGORIJA, custom_data: { wieweit: k } }));
      console.log(`✓ proizvod ${k}`);
    }
    for (const v of noveC) {
      cijene.set(v, await api("live", kljuc, "/prices", "POST", novaCijena(v, proizvodi.get(v.split("_")[0]).id)));
      console.log(`✓ cijena ${v}`);
    }
    console.log("\nProvjera upisanog:\n");
  }
  return Object.fromEntries(VRSTE.map((v) => [v, cijene.get(v).id]));
}

function ispisiId(ids) {
  console.log("\nID-jevi za web/.env.local (nisu tajni, pošalji ih Claudeu):");
  for (const v of VRSTE) console.log(`NEXT_PUBLIC_PADDLE_PREIS_${ENV[v]}=${ids[v]}`);
}

function razlike(cijena, z) {
  const van = [];
  if (cijena.tax_mode !== POREZ) van.push(`  porez: ${cijena.tax_mode} → ${POREZ}`);
  const sada = poZemlji(cijena.unit_price_overrides), novo = poZemlji(z.overrides);
  for (const k of new Set([...sada.keys(), ...novo.keys()]))
    if (sada.get(k) !== novo.get(k)) van.push(`  ${k}: ${sada.get(k) ?? "–"} → ${novo.get(k) ?? "(briše se)"}`);
  return van;
}

async function main() {
  const kljuc = await pitaj("Zalijepi Paddle API ključ (neće se vidjeti) i pritisni Enter: ", true);
  const okruzenje = kljuc.startsWith("pdl_sdbx_") ? "sandbox" : kljuc.startsWith("pdl_live_") ? "live" : null;
  if (!okruzenje) throw new Error("Ključ mora početi s pdl_sdbx_ (Sandbox) ili pdl_live_ (Live).");
  console.log(`\nOkruženje: ${okruzenje.toUpperCase()}\n`);
  const ids = okruzenje === "live" ? await idLive(kljuc) : ID.sandbox;
  if (!ids) return console.log("Ništa nije upisano.");

  // 1. sve pročitati i provjeriti prije ijednog upisa
  const posao = [];
  for (const [vrsta, id] of Object.entries(ids)) {
    const c = await api(okruzenje, kljuc, `/prices/${id}`);
    const z = zeljeno(vrsta);
    const baza = citljivo(c.unit_price.amount, c.unit_price.currency_code), trebaBaza = citljivo(z.osnovna.amount, z.osnovna.currency_code);
    if (baza !== trebaBaza || c.billing_cycle?.interval !== z.interval || c.billing_cycle?.frequency !== 1)
      throw new Error(`${vrsta} (${id}): u Paddleu ${baza} / ${c.billing_cycle?.interval}, očekivano ${trebaBaza} / ${z.interval}. Ništa nije upisano.`);
    const r = razlike(c, z);
    console.log(`${vrsta} – ${c.description} (${baza})\n${r.length ? r.join("\n") : "  već u redu"}\n`);
    if (r.length) posao.push({ vrsta, id, z });
  }
  if (!posao.length) {
    console.log("Sve je postavljeno.");
    if (okruzenje === "live") ispisiId(ids);
    return;
  }

  if ((await pitaj(`Upisati u ${okruzenje.toUpperCase()}? (da/ne): `)).toLowerCase() !== "da") return console.log("Ništa nije upisano.");

  // 2. upis; Paddleov odgovor se odmah uspoređuje s traženim
  for (const { vrsta, id, z } of posao) {
    const c = await api(okruzenje, kljuc, `/prices/${id}`, "PATCH", { tax_mode: POREZ, unit_price_overrides: z.overrides });
    const r = razlike(c, z);
    if (r.length) throw new Error(`${vrsta}: nakon upisa još odstupa:\n${r.join("\n")}`);
    console.log(`✓ ${vrsta}`);
  }
  console.log("\nGotovo.");
  if (okruzenje === "live") ispisiId(ids);
}
main().catch((e) => {
  console.error("\nGREŠKA:", e.message);
  process.exitCode = 1;
});
