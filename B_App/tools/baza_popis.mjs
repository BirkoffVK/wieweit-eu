// Sprint 77-03 (10. 12. 2026): popis tablica i funkcija u bazi – tko ih koristi (kod, funkcije, okidači, cron, pogledi).
// Izlaz: A_Doku/AC_Sprint/Done/Sprint-77/77-03_popis.md (+ 77-03_popis.json za alate).
// Pokretanje (iz B_App): node tools/baza_popis.mjs
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync, statSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, extname } from "node:path";

const tmp = join(tmpdir(), `baza_popis_${process.pid}.sql`);
function upit(sql) {
  writeFileSync(tmp, sql);
  const out = execFileSync("npx", ["supabase", "db", "query", "--remote", "--read-only", "-f", tmp], {
    encoding: "utf8", maxBuffer: 512 * 1024 * 1024, shell: true, stdio: ["ignore", "pipe", "ignore"],
  });
  const red = JSON.parse(out).rows[0];
  return red[Object.keys(red)[0]];
}

const b = upit(`
select json_build_object(
  'tablice', (select json_agg(json_build_object('t', c.relname, 'n', s.n_live_tup, 'kb', pg_total_relation_size(c.oid) / 1024) order by c.relname)
                from pg_class c join pg_stat_user_tables s on s.relid = c.oid where c.relnamespace = 'public'::regnamespace and c.relkind = 'r'),
  'funkcije', (select json_agg(json_build_object('f', p.proname, 'arg', pg_get_function_identity_arguments(p.oid), 'src', p.prosrc,
                                                 'trig', p.prorettype = 'trigger'::regtype) order by p.proname)
                from pg_proc p where p.pronamespace = 'public'::regnamespace and p.prokind = 'f'),
  'okidaci', (select json_agg(json_build_object('t', tgrelid::regclass::text, 'f', tgfoid::regproc::text))
                from pg_trigger where not tgisinternal and tgrelid::regclass::text not like 'auth.%' and tgrelid::regclass::text not like 'storage.%'),
  'cron', (select json_agg(command) from cron.job),
  'pogledi', (select json_agg(json_build_object('v', viewname, 'src', definition)) from pg_views where schemaname = 'public')
);`);
rmSync(tmp, { force: true });

// kod: igra, admin, Edge, Worker, alati
const KOD = ["web/app", "web/components", "web/lib", "web/scripts", "admin-app/app", "admin-app/components", "admin-app/lib",
  "supabase/functions", "worker/src", "tools"];
const EXT = new Set([".ts", ".tsx", ".mjs", ".js", ".py"]);
const datoteke = [];
(function hod(d) {
  for (const x of readdirSync(d)) {
    if (x === "node_modules" || x === ".next" || x.startsWith("_tmp") || x === "_arhiva") continue;
    const p = join(d, x);
    if (statSync(p).isDirectory()) hod(p);
    else if (EXT.has(extname(p)) && !p.endsWith("baza_popis.mjs")) datoteke.push([p.replaceAll("\\", "/"), readFileSync(p, "utf8")]);
  }
})(".");
const kodTekst = datoteke.filter(([p]) => KOD.some((k) => p.startsWith("./" + k) || p.startsWith(k)));

const rijec = (ime) => new RegExp(`(?<![A-Za-z0-9_])${ime}(?![A-Za-z0-9_])`);
const uKodu = (ime) => { const r = rijec(ime); return kodTekst.filter(([, t]) => r.test(t)).map(([p]) => p.replace(/^\.\//, "")); };
const uFunkcijama = (ime, osim) => { const r = rijec(ime); return b.funkcije.filter((f) => f.f !== osim && r.test(f.src)).map((f) => f.f); };
const uPogledima = (ime) => { const r = rijec(ime); return (b.pogledi ?? []).filter((v) => r.test(v.src)).map((v) => v.v); };
const uCronu = (ime) => (b.cron ?? []).some((c) => rijec(ime).test(c));

const tablice = b.tablice.map((t) => {
  const kod = uKodu(t.t), fn = [...new Set(uFunkcijama(t.t))], vw = uPogledima(t.t);
  return { ...t, kod, fn, vw, cron: uCronu(t.t), nitko: !kod.length && !fn.length && !vw.length };
});
const imena = [...new Set(b.funkcije.map((f) => f.f))];
const funkcije = imena.map((ime) => {
  const inacice = b.funkcije.filter((f) => f.f === ime);
  const kod = uKodu(ime), fn = [...new Set(uFunkcijama(ime, ime))];
  const okidac = (b.okidaci ?? []).filter((o) => o.f.replace(/^public\./, "") === ime).map((o) => o.t);
  return { f: ime, inacice: inacice.map((i) => i.arg), trig: inacice.some((i) => i.trig), kod, fn, okidac, cron: uCronu(ime),
           nitko: !kod.length && !fn.length && !okidac.length && !uCronu(ime) };
});

const kratko = (a, n = 3) => (a.length ? a.slice(0, n).join(", ") + (a.length > n ? ` (+${a.length - n})` : "") : "–");
let md = `# 77-03 – popis tablica i funkcija (stanje ${new Date().toISOString().slice(0, 10)}, nakon reseta 77-02)

Alat: \`B_App/tools/baza_popis.mjs\`. „Kod“ = igra, admin, Edge, Worker, alati (bez \`_tmp\`, \`_arhiva\`). „Funkcije“ = tijela funkcija u bazi.
**Nitko** = ni kod, ni funkcija, ni pogled, ni okidač, ni cron.

## Tablice (${tablice.length})

| Tablica | Redaka | KB | Kod | Funkcije | Nitko |
|---|---:|---:|---|---|---|
${tablice.map((t) => `| \`${t.t}\` | ${t.n} | ${t.kb} | ${kratko(t.kod, 2)} | ${kratko(t.fn)} | ${t.nitko ? "**da**" : ""} |`).join("\n")}

## Funkcije (${funkcije.length}; dvostruke inačice: ${funkcije.filter((f) => f.inacice.length > 1).map((f) => f.f).join(", ") || "–"})

| Funkcija | Inačica | Kod | Funkcije | Okidač / cron | Nitko |
|---|---:|---|---|---|---|
${funkcije.map((f) => `| \`${f.f}\` | ${f.inacice.length} | ${kratko(f.kod, 2)} | ${kratko(f.fn)} | ${[...f.okidac, f.cron ? "cron" : ""].filter(Boolean).join(", ") || "–"} | ${f.nitko ? "**da**" : ""} |`).join("\n")}
`;
writeFileSync("../A_Doku/AC_Sprint/Done/Sprint-77/77-03_popis.md", md);
writeFileSync("../A_Doku/AC_Sprint/Done/Sprint-77/77-03_popis.json", JSON.stringify({ tablice, funkcije }, null, 1));
console.log(`tablice ${tablice.length} (nitko: ${tablice.filter((t) => t.nitko).length}), funkcije ${funkcije.length} (nitko: ${funkcije.filter((f) => f.nitko).length})`);
