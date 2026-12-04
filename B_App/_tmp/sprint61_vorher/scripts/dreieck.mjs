// Tagesdreieck (Sprint 01, odluka 17. 11. 2026): provjera dnevnog plana – zajednička za plan.mjs i build-data.mjs.
// Dan ima točno 3 različite stanice A, B, C; svaka može biti polazište i ima točno 2 cilja (preostale dvije);
// za svih 6 smjerova postoji trasa (ključ "von>nach"), obrnuti smjer para je ista trasa unatrag.
// Vraća popis grešaka (prazan = dan je valjan). Djelomično valjan trokut se ne objavljuje.
export const FORMAT = 2;

export const zieleVon = (stationen, von) => stationen.filter((s) => s !== von);
export const richtungen = (stationen) => stationen.flatMap((v) => zieleVon(stationen, v).map((n) => [v, n]));

export function dreieckPruefen(plan, { nachbarKante, orte, minKm = 0, maxKm = Infinity }) {
  const fehler = [];
  if (plan.format !== FORMAT) {
    fehler.push(`format ${plan.format ?? "–"} umjesto ${FORMAT} (stari plan sa 6 stanica? pokreni 'npm run plan -- --ueberschreiben')`);
    return fehler;
  }
  const st = plan.stationen;
  if (!Array.isArray(st) || st.length !== 3) {
    fehler.push(`stationen: treba točno 3, ima ${Array.isArray(st) ? st.length : "–"}`);
    return fehler;
  }
  if (new Set(st).size !== 3) fehler.push(`stationen: stanica se ponavlja (${st.join(", ")})`);
  for (const s of st) if (orte && !orte.has(s)) fehler.push(`stationen: nepoznata stanica ${s}`);
  const tr = plan.trassen || {};
  const erlaubt = new Set(richtungen(st).map(([v, n]) => `${v}>${n}`));
  for (const k of Object.keys(tr)) if (!erlaubt.has(k)) fehler.push(`trassen: ${k} nije jedan od 6 smjerova dana`);
  for (const [v, n] of richtungen(st)) {
    const k = `${v}>${n}`;
    const t = tr[k];
    if (!t || !Array.isArray(t.ids) || t.ids.length < 2) {
      fehler.push(`trassen: nedostaje ${k}`);
      continue;
    }
    if (t.ids[0] !== v || t.ids[t.ids.length - 1] !== n) fehler.push(`trassen: ${k} ne počinje u ${v} ili ne završava u ${n}`);
    if (new Set(t.ids).size !== t.ids.length) fehler.push(`trassen: ${k} prolazi stanicu dvaput`);
    for (let i = 1; i < t.ids.length; i++)
      if (nachbarKante && !nachbarKante.has(t.ids[i - 1] + "|" + t.ids[i])) fehler.push(`trassen: ${k}: ${t.ids[i - 1]} – ${t.ids[i]} nisu povezani u mreži`);
    if (t.km < minKm || t.km > maxKm) fehler.push(`trassen: ${k} ima ${t.km} km (dopušteno ${minKm}–${maxKm})`);
  }
  // par: obrnuti smjer mora biti ista trasa unatrag
  for (let a = 0; a < 3; a++)
    for (let b = a + 1; b < 3; b++) {
      const x = tr[`${st[a]}>${st[b]}`], y = tr[`${st[b]}>${st[a]}`];
      if (x && y && x.ids.join(">") !== [...y.ids].reverse().join(">")) fehler.push(`trassen: ${st[a]}–${st[b]}: smjerovi nisu ista trasa`);
    }
  return fehler;
}
