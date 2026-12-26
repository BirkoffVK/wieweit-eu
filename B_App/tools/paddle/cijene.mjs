// Sprint 104-07: cijene po zemljama u Paddleu (Solo i Family = 2 × Solo). Jedini izvor iznosa za sve četiri cijene.
// Pokretanje: node B_App/tools/paddle/cijene.mjs   → traži API ključ (ne ispisuje ga i ne sprema), pokaže razlike, pita prije upisa.
// Ključ određuje okruženje: pdl_sdbx_… = Sandbox, pdl_live_… = Live. Dozvole ključa: Prices – Read i Write.
import readline from "node:readline";
import { Writable } from "node:stream";

const ID = {
  sandbox: {
    solo_monat: "pri_01m7wva2h7k4hshnmfbp0m6f45",
    solo_jahr: "pri_01m7wvchzb8574qrpzxb9m8xkx",
    family_monat: "pri_01makbt2957gn9r6wp39404y1w",
    family_jahr: "pri_01makbwncj8165sdebh6z1acvg",
  },
  live: { solo_monat: "", solo_jahr: "", family_monat: "", family_jahr: "" }, // upisati kad cijene nastanu u Liveu
};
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
  const ids = ID[okruzenje];
  if (Object.values(ids).some((x) => !x)) throw new Error(`Za ${okruzenje} još nisu upisani ID-jevi cijena u skripti.`);
  console.log(`\nOkruženje: ${okruzenje.toUpperCase()}\n`);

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
  if (!posao.length) return console.log("Sve je već postavljeno.");

  if ((await pitaj(`Upisati u ${okruzenje.toUpperCase()}? (da/ne): `)).toLowerCase() !== "da") return console.log("Ništa nije upisano.");

  // 2. upis; Paddleov odgovor se odmah uspoređuje s traženim
  for (const { vrsta, id, z } of posao) {
    const c = await api(okruzenje, kljuc, `/prices/${id}`, "PATCH", { tax_mode: POREZ, unit_price_overrides: z.overrides });
    const r = razlike(c, z);
    if (r.length) throw new Error(`${vrsta}: nakon upisa još odstupa:\n${r.join("\n")}`);
    console.log(`✓ ${vrsta}`);
  }
  console.log("\nGotovo.");
}
main().catch((e) => {
  console.error("\nGREŠKA:", e.message);
  process.exitCode = 1;
});
