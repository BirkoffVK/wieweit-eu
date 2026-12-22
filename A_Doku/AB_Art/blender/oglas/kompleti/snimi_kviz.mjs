// Treba: npm i playwright; npx playwright install chromium. Snima današnji DACH kviz na test.wieweit.com (gost), 3:4 uvećano za ekran tableta u EP24.
// Ispis: video.webm + oznake.json (početak/kraj svakog pitanja u ms od početka videa)
import { chromium } from "playwright";
import fs from "node:fs";

const OUT = process.argv[2];
const ODG = [["Wien"], ["Oleander"], ["Nuklearmedizin", "Hautarzt"], ["Diabolo", "Springseil"], ["Maultrommel", "Hackbrett"],
             ["Dreieck", "Winkel"], ["Terrazzo", "Parkett"], ["Maroni", "Kürbis"]];
const sp = (ms) => new Promise((r) => setTimeout(r, ms));

const b = await chromium.launch();
// video snima okvir u CSS pikselima (deviceScaleFactor ne pomaže): prozor 840 x 1120, a stranica uvećana 1,7x (izgled kao na 494 x 659 - stane i redak s vozilom)
const ctx = await b.newContext({ viewport: { width: 840, height: 1120 }, deviceScaleFactor: 1, locale: "de-DE",
  recordVideo: { dir: OUT, size: { width: 840, height: 1120 } } });
await ctx.addInitScript(() => { const s = () => { const st = document.createElement("style"); st.textContent = "html{zoom:1.7}"; document.head.appendChild(st); };
  if (document.head) s(); else document.addEventListener("DOMContentLoaded", s); });
const p = await ctx.newPage(); const t0 = Date.now(); const t = () => Date.now() - t0;
const klik = async (re, ms = 1500) => { const l = p.getByRole("button", { name: re }).first();
  try { await l.waitFor({ state: "visible", timeout: ms }); await l.click(); return true; } catch { return false; } };
const ture = async () => { for (let i = 0; i < 6; i++) { if (!(await klik(/^(Überspringen|Los geht's)$/, 1200))) break; await sp(300); } };

await p.goto("https://test.wieweit.com/de/", { waitUntil: "networkidle" });
await klik(/Deutschland$/, 8000); await sp(800); await ture();
await klik(/DACH/, 5000); await sp(2000); await ture();
await klik(/^Abfahrt/, 8000); await sp(500);                       // poslije Abfahrta NE ture(): „Überspringen“ preskače pitanje

const oznake = [];
for (let i = 0; i < 8; i++) {
  const polje = p.getByPlaceholder("Deine Antwort");
  await polje.waitFor({ state: "visible", timeout: 20000 });
  const od = t(); const pitanje = (await p.locator("main h2, main h3, main p").allInnerTexts()).find((x) => x.startsWith("Nenne")) || "";
  await sp(1200);
  let odgovor = null, rez = "";
  for (const o of ODG[i]) {
    await polje.click(); await polje.fill(""); await polje.pressSequentially(o, { delay: 70 }); await sp(250); await polje.press("Enter");
    const dalje = p.getByRole("button", { name: /^(Weiter|Zur Tagesbilanz)$/ });
    try { await dalje.waitFor({ state: "visible", timeout: 4000 }); odgovor = o; break; } catch { await sp(500); }
  }
  await sp(400);
  rez = await p.evaluate(() => [...document.querySelectorAll("main *")].filter((e) => e.children.length < 6 && /\+\d+ km/.test(e.innerText || "") && (e.innerText || "").length < 60).map((e) => e.innerText.replace(/\s+/g, " ").trim())[0] || "");
  await sp(1600);
  oznake.push({ br: i + 1, od, do: t(), pitanje, odgovor, rezultat: rez });
  console.log("PITANJE", i + 1, odgovor, "|", rez, "|", pitanje.slice(0, 70));
  if (i < 7) await klik(/^Weiter$/, 5000);
}
await sp(1500);
const vid = p.video(); await ctx.close(); await b.close();
fs.renameSync(await vid.path(), OUT + "/video.webm");
fs.writeFileSync(OUT + "/oznake.json", JSON.stringify(oznake, null, 1));
console.log("GOTOVO", OUT);
