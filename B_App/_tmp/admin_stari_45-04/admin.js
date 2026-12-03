// Wie weit? – Admin (Sprint 03c). Zasebna stranica nad istom bazom (odluka Kresimira 18. 11. 2026).
// Prijava: e-pošta + lozinka, zatim kod iz aplikacije za autentifikaciju (TOTP). Prava provjerava baza
// (public.is_admin: tablica admins + aal2), ova stranica samo prikazuje. Upisi igrača prikazuju se uvijek kao tekst
// (textContent), nikad kao HTML.
"use strict";

const sb = supabase.createClient(WIEWEIT_ADMIN.url, WIEWEIT_ADMIN.key, {
  auth: { persistSession: true, autoRefreshToken: true, storageKey: "wieweit-admin" },
});

const $ = (id) => document.getElementById(id);
const ANSICHTEN = ["login", "mfa", "enroll", "queue", "statistik", "einstellungen", "erfolge", "partner"]; // Sprint 37-05: + einstellungen; 37-06: + erfolge; 37-09: + partner
// Sprint 37: tekstovi iz texte.js (web/texte/<jezik>.json → npm run texte:admin)
const VORSCHLAG_TEXT = { alias: T("admin.v_alias"), neu: T("admin.v_neu"), heute: T("admin.s_heute"), falsch: T("admin.v_falsch") };
const STATUS_TEXT = { pending: T("admin.s_offen"), heute: T("admin.s_heute"), dauerhaft: T("admin.s_dauerhaft"), alias: T("admin.v_alias"), falsch: T("admin.v_falsch") };
let mfaFaktor = null;
let ladeTimer = null;

function zeige(name) {
  for (const a of ANSICHTEN) $(a).hidden = a !== name;
  $("kopf-rechts").hidden = name === "login";
  // Sprint 22: Moderation ↔ Statistik (samo kad je admin prijavljen)
  $("nav").hidden = !["queue", "statistik", "einstellungen", "erfolge", "partner"].includes(name);
  $("nav-moderation").classList.toggle("aktiv", name === "queue");
  $("nav-statistik").classList.toggle("aktiv", name === "statistik");
  $("nav-einstellungen").classList.toggle("aktiv", name === "einstellungen");
  $("nav-erfolge").classList.toggle("aktiv", name === "erfolge");
  $("nav-partner").classList.toggle("aktiv", name === "partner");
}

function meldung(text, fehler = false) {
  const m = $("meldung");
  m.hidden = !text;
  m.textContent = text || "";
  m.classList.toggle("fehler", fehler);
}

function el(tag, attrs = {}, ...kinder) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") e.className = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (v !== undefined && v !== null && v !== false) e.setAttribute(k, v === true ? "" : v);
  }
  for (const k of kinder) if (k != null) e.append(k instanceof Node ? k : document.createTextNode(String(k)));
  return e;
}

// ---------- 44-06 (odluke Kresimira 28. 11. 2026): igra koja se administrira i jezik sučelja – odvojeno ----------
// Igre koje admin smije dolaze iz baze (admin_ich); izabrana igra se pamti u pregledniku ("" = sve). Zona = zona izabrane igre.
let ADMIN_SPIELE = [];
function adminSpiel() {
  try {
    return localStorage.getItem("wieweit-admin:spiel") || "";
  } catch {
    return "";
  }
}
const adminZone = () => (ADMIN_SPIELE.find((s) => s.id === adminSpiel()) ?? ADMIN_SPIELE[0])?.zeitzone || "Europe/Berlin";
const sprachName = (c) => {
  try {
    return new Intl.DisplayNames([c], { type: "language" }).of(c) || c;
  } catch {
    return c;
  }
};
function merken(k, v) {
  try {
    if (v) localStorage.setItem(k, v);
    else localStorage.removeItem(k);
  } catch {}
}

async function kopfEinrichten() {
  const { data, error } = await sb.rpc("admin_ich");
  if (error || !data) return; // baza bez migracije 44-06: zaglavlje bez izbora
  // jezik iz admin računa ima prednost (drugi uređaj); xx samo iz adrese (?sprache=xx)
  let lokal = "";
  try {
    lokal = localStorage.getItem("wieweit-admin:sprache") || "";
  } catch {}
  if (lokal !== "xx" && (data.ui_sprache || "de-DE") !== (lokal || "de-DE")) {
    merken("wieweit-admin:sprache", data.ui_sprache);
    location.reload();
    return;
  }
  ADMIN_SPIELE = data.spiele || [];
  if (adminSpiel() && !ADMIN_SPIELE.some((s) => s.id === adminSpiel())) merken("wieweit-admin:spiel", "");
  const sp = $("admin-spiel");
  sp.replaceChildren(el("option", { value: "" }, T("admin.spiel_alle")), ...ADMIN_SPIELE.map((s) => el("option", { value: s.id }, s.name)));
  sp.value = adminSpiel();
  sp.hidden = ADMIN_SPIELE.length < 2;
  sp.onchange = () => {
    merken("wieweit-admin:spiel", sp.value);
    location.reload(); // rijetka radnja: svi dijelovi iznova za izabranu igru
  };
  const jezici = Object.keys(WIEWEIT_TEXTE_ALLE);
  const sj = $("admin-sprache");
  sj.replaceChildren(...jezici.map((c) => el("option", { value: c }, sprachName(c))));
  sj.value = WIEWEIT_SPRACHE;
  sj.hidden = jezici.length < 2;
  sj.onchange = async () => {
    const { error: e } = await sb.rpc("admin_ui_sprache_setzen", { p_ui: sj.value === "de-DE" ? null : sj.value });
    if (e) return meldung(e.message, true);
    merken("wieweit-admin:sprache", sj.value === "de-DE" ? "" : sj.value);
    location.reload();
  };
}

const fmtZeit = (iso) =>
  iso ? new Date(iso).toLocaleString(WIEWEIT_SPRACHE, { timeZone: adminZone(), day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" }) : "";
const fmtDatum = (d) => new Date(`${d}T12:00:00Z`).toLocaleDateString(WIEWEIT_SPRACHE, { weekday: "short", day: "2-digit", month: "2-digit", year: "numeric" });

function berlinDatum(offsetTage = 0) {
  const d = new Date(Date.now() + offsetTage * 86400000);
  return d.toLocaleDateString("sv-SE", { timeZone: adminZone() }); // YYYY-MM-DD (dan po zoni izabrane igre)
}

// ---------- prijava ----------
async function start() {
  meldung("");
  const { data: s } = await sb.auth.getSession();
  if (!s.session) return zeige("login");

  const { data: aal, error: e1 } = await sb.auth.mfa.getAuthenticatorAssuranceLevel();
  if (e1) return meldung(e1.message, true);
  if (aal.currentLevel !== "aal2") {
    const { data: f, error: e2 } = await sb.auth.mfa.listFactors();
    if (e2) return meldung(e2.message, true);
    const fertig = (f.totp || []).find((x) => x.status === "verified");
    if (fertig) {
      mfaFaktor = fertig.id;
      zeige("mfa");
      $("mfa-code").focus();
      return;
    }
    return enrollStarten(f.all || []);
  }

  const { data: istAdmin, error: e3 } = await sb.rpc("is_admin");
  if (e3) return meldung(e3.message, true);
  if (!istAdmin) {
    meldung(T("admin.kein_admin"), true);
    zeige("login");
    await sb.auth.signOut();
    return;
  }
  await kopfEinrichten(); // 44-06
  zeige("queue");
  if (!$("f-ab").value) $("f-ab").value = berlinDatum(-1);
  await laden();
}

async function enrollStarten(alle) {
  // nedovršeni pokušaji postavljanja smetaju novom – brišu se
  for (const f of alle) if (f.factor_type === "totp" && f.status !== "verified") await sb.auth.mfa.unenroll({ factorId: f.id });
  const { data, error } = await sb.auth.mfa.enroll({ factorType: "totp", friendlyName: `Wie weit Admin ${Date.now()}` /* interna oznaka faktora */ });
  if (error) return meldung(error.message, true);
  mfaFaktor = data.id;
  $("enroll-qr").src = data.totp.qr_code;
  $("enroll-secret").textContent = data.totp.secret;
  zeige("enroll");
  $("enroll-code").focus();
}

async function codePruefen(code) {
  const { error } = await sb.auth.mfa.challengeAndVerify({ factorId: mfaFaktor, code: code.trim() });
  if (error) return meldung(T("admin.code_falsch", { grund: error.message }), true);
  await start();
}

$("login").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  meldung("");
  const { error } = await sb.auth.signInWithPassword({ email: $("login-email").value.trim(), password: $("login-pw").value });
  $("login-pw").value = "";
  if (error) return meldung(T("server.anmeldung_fehlgeschlagen", { grund: error.message }), true);
  await start();
});
$("mfa").addEventListener("submit", (ev) => {
  ev.preventDefault();
  codePruefen($("mfa-code").value).finally(() => ($("mfa-code").value = ""));
});
$("enroll").addEventListener("submit", (ev) => {
  ev.preventDefault();
  codePruefen($("enroll-code").value).finally(() => ($("enroll-code").value = ""));
});
$("abmelden").addEventListener("click", async () => {
  await sb.auth.signOut();
  meldung("");
  zeige("login");
});

// ---------- red za pregled ----------
const fragenCache = new Map(); // "offer|question" → admin_frage

async function frageLaden(r) {
  const k = `${r.daily_offer_id}|${r.question_id}`;
  if (!fragenCache.has(k)) {
    const { data, error } = await sb.rpc("admin_frage", { p_review: r.id });
    fragenCache.set(k, error ? { frage: r.question_id, antworten: [], fehler: error.message } : data);
  }
  return fragenCache.get(k);
}

async function zahlLaden() {
  const { data } = await sb.rpc("admin_pending_count", { p_spiel: adminSpiel() || null });
  if (typeof data === "number") {
    $("offen-zahl").textContent = String(data);
    document.title = data ? `(${data}) ${T("admin.titel")}` : T("admin.titel");
  }
}

// zatvoreni paketi (dan|paket) – ostaju zatvoreni i nakon osvježavanja
const geschlossen = new Set((() => { try { return JSON.parse(localStorage.getItem("wieweit:admin:zu") || "[]"); } catch { return []; } })());

async function laden() {
  const status = $("f-status").value || null;
  const ab = $("f-ab").value || null;
  const { data, error } = await sb.rpc("admin_queue", { p_status: status, p_from: ab, p_limit: 300, p_spiel: adminSpiel() || null });
  if (error) return meldung(error.message, true);
  await zahlLaden();
  llmLaden().catch((e) => meldung(`${T("admin.llm_hilfe")}: ${e.message || e}`, true));
  $("stand").textContent = T("admin.stand", { zeit: new Date().toLocaleTimeString(WIEWEIT_SPRACHE, { timeZone: adminZone(), hour: "2-digit", minute: "2-digit" }) });

  // grupe: dan → paket (Hin 1–2 … Rück 7–8, isto kao LLM-Hilfe) → pitanje po poziciji
  const tage = new Map(); // datum → Map(paket → Map(pitanje → zeilen))
  for (const r of data) {
    if (!tage.has(r.game_date)) tage.set(r.game_date, new Map());
    const pakete = tage.get(r.game_date);
    const g = r.position ? gruppeVon(r) : 99;
    if (!pakete.has(g)) pakete.set(g, new Map());
    const fragen = pakete.get(g);
    const k = `${r.richtung || ""}|${String(r.position || 99).padStart(2, "0")}|${r.question_id}`;
    if (!fragen.has(k)) fragen.set(k, []);
    fragen.get(k).push(r);
  }
  const liste = $("liste");
  liste.replaceChildren();
  if (!tage.size) {
    liste.append(el("p", { class: "leise" }, status === "pending" ? T("admin.nichts_zu_pruefen") : T("admin.keine_eintraege")));
    return;
  }
  for (const tag of [...tage.keys()].sort().reverse()) {
    const pakete = tage.get(tag);
    liste.append(el("h2", { class: "tag-kopf" }, fmtDatum(tag)));
    const alle = [...GRUPPEN, ...(pakete.has(99) ? [{ g: 99, titel: T("admin.ohne_position") }] : [])];
    for (const x of alle) {
      const fragen = pakete.get(x.g);
      if (!fragen) {
        liste.append(el("div", { class: "paket-kopf leer" }, el("b", { class: `paket-titel p${((x.g - 1) % 4) + 1}` }, x.titel), el("span", { class: "leise" }, ` · ${T("admin.leer")}`)));
        continue;
      }
      const n = [...fragen.values()].reduce((s, z) => s + z.length, 0);
      const zu = `${tag}|${x.g}`;
      const paket = el(
        "details",
        { class: "paket" },
        el("summary", { class: "paket-kopf" }, el("b", { class: `paket-titel p${((x.g - 1) % 4) + 1}` }, x.titel), el("span", { class: "leise" }, ` · ${Tn("admin.n_eingaben", n)}`))
      );
      paket.open = !geschlossen.has(zu);
      paket.addEventListener("toggle", () => {
        paket.open ? geschlossen.delete(zu) : geschlossen.add(zu);
        try { localStorage.setItem("wieweit:admin:zu", JSON.stringify([...geschlossen])); } catch {}
      });
      for (const k of [...fragen.keys()].sort()) paket.append(await gruppeBauen(fragen.get(k)));
      liste.append(paket);
    }
  }
}

async function gruppeBauen(zeilen) {
  const f = await frageLaden(zeilen[0]);
  const dlId = `dl-${zeilen[0].daily_offer_id}-${zeilen[0].question_id}`.replace(/[^a-zA-Z0-9_-]/g, "_");
  const dl = el("datalist", { id: dlId }, ...(f.antworten || []).map((n) => el("option", { value: n })));
  const kopf = el(
    "div",
    { class: "gruppe-kopf" },
    el("div", {}, el("span", { class: "leise" }, `${zeilen[0].position ? `${zeilen[0].richtung === "hin" ? T("admin.hin") : T("admin.rueck")} ${zeilen[0].position} · ` : ""}${fmtDatum(zeilen[0].game_date)} · ${zeilen[0].question_id} · `), el("b", {}, f.frage || "")),
    f.grenzen ? el("div", { class: "grenzen" }, f.grenzen) : null,
    el("div", { class: "grenzen" }, T("admin.antworten_auf_liste", { n: (f.antworten || []).length }))
  );
  return el("div", { class: "gruppe" }, kopf, dl, ...zeilen.map((r) => zeileBauen(r, f, dlId)));
}

function zeileBauen(r, f, dlId) {
  const antworten = new Set(f.antworten || []);
  const name = el("input", {
    value: r.canonical || (r.status === "pending" && (r.vorschlag === "neu" || r.vorschlag === "heute") && r.vorschlag_antwort) || r.sample,
    list: dlId,
    title: T("admin.name_titel"),
  });
  const varianten = (r.varianten || []).filter((v) => v !== r.sample);

  const knopf = (text, cls, fn, titel) => el("button", { class: cls, title: titel, onclick: (ev) => fn(ev.currentTarget) }, text);
  const aktion = async (btn, art) => {
    const wert = name.value.trim();
    if (art === "alias" && !antworten.has(wert)) return meldung(T("admin.alias_waehlen_liste"), true);
    if ((art === "heute" || art === "dauerhaft") && !wert) return meldung(T("admin.name_fehlt"), true);
    await entscheiden(btn, r, art, art === "falsch" || art === "pending" ? null : wert);
  };

  // „Alias von …“: izbor postojećeg odgovora (pretraga + popis), otvara se klikom
  const filter = el("input", { placeholder: T("admin.antwort_suchen") });
  const auswahl = el("select", { size: "6" });
  const fuellen = () => {
    const q = filter.value.trim().toLowerCase();
    auswahl.replaceChildren(...[...antworten].filter((n) => !q || n.toLowerCase().includes(q)).map((n) => el("option", { value: n }, n)));
    if (auswahl.options.length) auswahl.selectedIndex = 0;
  };
  filter.addEventListener("input", fuellen);
  const aliasBox = el(
    "div",
    { class: "alias-box", hidden: true },
    el("span", { class: "leise" }, T("admin.tippfehler_von", { text: r.sample })),
    filter,
    auswahl,
    el(
      "div",
      { class: "aktionen" },
      knopf(T("admin.uebernehmen"), "gut", (b) => {
        if (!auswahl.value) return meldung(T("admin.alias_waehlen"), true);
        entscheiden(b, r, "alias", auswahl.value);
      }),
      knopf(T("allgemein.abbrechen"), "leise", () => (aliasBox.hidden = true))
    )
  );
  const aliasOeffnen = () => {
    aliasBox.hidden = !aliasBox.hidden;
    if (!aliasBox.hidden) {
      filter.value = r.vorschlag === "alias" && r.vorschlag_antwort ? r.vorschlag_antwort : "";
      fuellen();
      filter.focus();
    }
  };

  return el(
    "div",
    { class: "zeile" },
    el(
      "div",
      { class: "oben" },
      el("span", { class: "upis" }, r.sample),
      el("span", { class: `status ${r.status}` }, STATUS_TEXT[r.status] + (r.auto ? ` (${T("admin.auto")})` : r.decided_via === "llm" ? ` (${T("admin.vorschlag_llm")})` : "") + (r.canonical && r.status !== "falsch" ? ` → ${r.canonical}` : "")),
      el("span", { class: "leise" }, T("admin.zeile_info", { n: r.anzahl, spieler: r.spieler, zeit: fmtZeit(r.first_entered_at) })),
      r.preracun ? el("span", { class: "leise" }, `· ${Tn("admin.n_neu_berechnet", r.preracun)}`) : null,
      varianten.length ? el("span", { class: "leise" }, `· ${T("admin.auch", { liste: varianten.join(", ") })}`) : null
    ),
    r.vorschlag
      ? el(
          "div",
          { class: "vorschlag" },
          `${T("admin.llm")}: ${VORSCHLAG_TEXT[r.vorschlag] || r.vorschlag}${r.vorschlag_antwort && r.vorschlag !== "falsch" ? ` → ${r.vorschlag_antwort}` : ""} (${
            r.vorschlag_sicher ? T("admin.sicher") : T("admin.unsicher")
          })${r.vorschlag_grund ? ` – ${r.vorschlag_grund}` : ""}`
        )
      : null,
    el(
      "div",
      { class: "aktionen" },
      name,
      knopf(T("admin.k_heute"), "gut", (b) => aktion(b, "heute"), T("admin.k_heute_titel")),
      knopf(T("admin.k_dauerhaft"), "gut", (b) => aktion(b, "dauerhaft"), T("admin.k_dauerhaft_titel")),
      knopf(T("admin.k_alias"), "", aliasOeffnen, T("admin.k_alias_titel")),
      knopf(T("admin.k_falsch"), "schlecht", (b) => aktion(b, "falsch")),
      r.status !== "pending" ? knopf(T("admin.k_zurueck"), "leise", (b) => aktion(b, "pending"), T("admin.k_zurueck_titel")) : null
    ),
    aliasBox
  );
}

async function entscheiden(btn, r, art, canonical) {
  btn.disabled = true;
  meldung("");
  const { data, error } = await sb.rpc("admin_decide", { p_review: r.id, p_action: art, p_canonical: canonical, p_reason: null });
  if (error) {
    btn.disabled = false;
    return meldung(error.message, true);
  }
  let text = T("admin.entschieden", { text: r.sample, status: STATUS_TEXT[art] });
  if (data.preracun > 0) text += ` ${await preracunen(data.preracun)}`;
  meldung(text);
  await laden();
}

// obradi red za preračun odmah (Edge Function fahrt, aktion preracun – samo admin)
async function preracunen(n) {
  const { data, error } = await sb.functions.invoke("fahrt", { body: { aktion: "preracun", limit: 100 } });
  if (error) return Tn("admin.preracun_fehler", n, { grund: error.message });
  return T("admin.neu_berechnet", { n: data.obradjeno, fehler: data.greske ? T("admin.neu_berechnet_fehler", { n: data.greske }) : "" });
}

// 04g (odluka Kresimira 19. 11. 2026): „Perle des Tages“ i glasanje otpadaju – nema više gumba „Lustig“ ni polja lustig
// u LLM formatu (stupci lustig/vorschlag_lustig i funkcija admin_lustig ostaju u bazi, ne koriste se).

// ---------- 03g: LLM-Hilfe (odluke Kresimira 18. 11. 2026) ----------
// 8 fiksnih grupa: Hin 1–2, 3–4, 5–6, 7–8 · Rück 1–2, 3–4, 5–6, 7–8. U prompt idu otvoreni upisi bez prijedloga,
// najviše LLM_MAX po promptu (najprije oni s najviše igrača); ostatak ostaje za sljedeći krug istim gumbom.
const LLM_MAX = 150;
const GRUPPEN = [1, 2, 3, 4, 5, 6, 7, 8].map((g) => ({
  g,
  richtung: g <= 4 ? "hin" : "rueck",
  von: ((g - 1) % 4) * 2 + 1,
  titel: `${g <= 4 ? T("admin.hin") : T("admin.rueck")} ${((g - 1) % 4) * 2 + 1}–${((g - 1) % 4) * 2 + 2}`,
}));
const gruppeVon = (r) => (r.richtung === "hin" ? 0 : 4) + Math.ceil(r.position / 2);
let llmOffen = new Map(); // grupa → otvoreni upisi bez prijedloga

async function llmLaden() {
  const { data, error } = await sb.rpc("admin_queue", { p_status: "pending", p_from: null, p_limit: 2000, p_spiel: adminSpiel() || null });
  if (error) throw error;
  llmOffen = new Map(GRUPPEN.map((x) => [x.g, []]));
  for (const r of data) if (!r.vorschlag && r.position) llmOffen.get(gruppeVon(r))?.push(r);
  const box = $("llm-gruppen");
  // polja s već upisanim odgovorom se ne diraju (osvježava se samo broj)
  if (!box.childElementCount) for (const x of GRUPPEN) box.append(llmZeileBauen(x));
  for (const x of GRUPPEN) {
    const n = llmOffen.get(x.g).length;
    const z = $(`llm-zahl-${x.g}`);
    z.textContent = n ? T("admin.n_offen", { n }) : T("admin.leer_ok");
    z.className = n ? "leise" : "leer";
    $(`llm-kopieren-${x.g}`).disabled = !n;
  }
}

function llmZeileBauen(x) {
  const antwort = el("textarea", { id: `llm-antwort-${x.g}`, placeholder: T("admin.llm_antwort_platzhalter") });
  const roh = el("textarea", { class: "roh", readonly: true, hidden: true });
  const zeile = el(
    "div",
    { class: "llm-zeile" },
    el("b", { class: `paket-titel p${((x.g - 1) % 4) + 1}` }, x.titel),
    el("span", { id: `llm-zahl-${x.g}`, class: "leise" }, "…"),
    el("button", { id: `llm-kopieren-${x.g}`, class: "leise", onclick: () => promptKopieren(x, roh) }, T("admin.prompt_kopieren")),
    antwort,
    el("button", { class: "gut", onclick: (ev) => anwenden(ev.currentTarget, x, antwort) }, T("admin.anwenden")),
    roh
  );
  return zeile;
}

async function promptKopieren(x, roh) {
  const zeilen = [...llmOffen.get(x.g)].sort((a, b) => b.spieler - a.spieler || b.anzahl - a.anzahl).slice(0, LLM_MAX);
  if (!zeilen.length) return meldung(T("admin.nichts_offen", { gruppe: x.titel }));
  // pitanja grupe (dan + pitanje) s popisima odgovora
  const proFrage = new Map();
  for (const r of zeilen) {
    const k = `${r.daily_offer_id}|${r.question_id}`;
    if (!proFrage.has(k)) proFrage.set(k, { r, upisi: [] });
    proFrage.get(k).upisi.push(r);
  }
  const bloecke = [];
  for (const { r, upisi } of proFrage.values()) {
    const f = await frageLaden(r);
    bloecke.push(
      [
        T("admin.p_frage", { id: r.question_id, datum: fmtDatum(r.game_date), frage: f.frage || r.question_id }),
        f.grenzen ? T("admin.p_grenzen", { grenzen: f.grenzen }) : null,
        T("admin.p_liste", { n: (f.antworten || []).length, liste: (f.antworten || []).join("; ") }),
        T("admin.p_eingaben"),
        ...upisi.map((u) => `${u.id}|${u.sample}${(u.varianten || []).filter((v) => v !== u.sample).length ? ` (${T("admin.auch", { liste: u.varianten.filter((v) => v !== u.sample).join(", ") })})` : ""} – ${T("admin.p_spieler", { n: u.spieler })}`),
      ]
        .filter(Boolean)
        .join("\n")
    );
  }
  const text = [
    // Sprint 37: upute za LLM iz texte/ (format ID|art|… i riječi alias/neu/falsch/sicher čita antwortLesen – ne mijenjati u prijevodu)
    // 45-01b2: u prompt ide igra (jezik); vrsta „heute“ je nova u formatu
    ...T("admin.llm_prompt", { spiel: sprachName((ADMIN_SPIELE.find((s) => s.id === adminSpiel()) ?? ADMIN_SPIELE[0])?.sprache || "de-DE") }).split("\n"),
    ...bloecke.flatMap((b) => [b, ""]),
  ].join("\n");
  try {
    await navigator.clipboard.writeText(text);
    roh.hidden = true;
    meldung(T("admin.prompt_kopiert", { gruppe: x.titel, n: zeilen.length, rest: llmOffen.get(x.g).length > zeilen.length ? T("admin.prompt_rest", { n: llmOffen.get(x.g).length - zeilen.length }) : "" }));
  } catch {
    roh.value = text;
    roh.hidden = false;
    roh.select();
    meldung(T("admin.kopieren_verboten", { gruppe: x.titel }), true);
  }
}

// odgovor modela: „ID|art|Antwort|sicher|Grund“ (04g; stari format s poljem ja/nein na 5. mjestu se još prihvaća),
// ostali redci (uvod, ``` …) se preskaču
function antwortLesen(text) {
  const out = [];
  for (const roh of text.split(/\r?\n/)) {
    const zeile = roh.trim().replace(/^[-*•]\s*/, "");
    const m = zeile.match(/^(\d+)\s*\|/);
    if (!m) continue;
    const t = zeile.split("|").map((s) => s.trim());
    const alt = t.length >= 6 && /^(ja|nein|yes|no)$/i.test(t[4] || "");
    out.push({
      id: Number(t[0]),
      art: (t[1] || "").toLowerCase(),
      antwort: t[2] || "",
      sicher: /^sicher/i.test(t[3] || ""),
      grund: t.slice(alt ? 5 : 4).join(" | "),
    });
  }
  return out;
}

async function anwenden(btn, x, feld) {
  const vorschlaege = antwortLesen(feld.value);
  if (!vorschlaege.length) return meldung(T("admin.keine_zeilen", { gruppe: x.titel }), true);
  btn.disabled = true;
  meldung("");
  const { data, error } = await sb.rpc("admin_vorschlaege", { p: vorschlaege });
  btn.disabled = false;
  if (error) return meldung(error.message, true);
  let text = T("admin.angewendet", { gruppe: x.titel, n: data.angewendet, dich: data.fuer_dich });
  if (data.fehler?.length) text += `, ${T("admin.uebersprungen", { n: data.fehler.length })} (${data.fehler.slice(0, 3).map((f) => `${f.id}: ${f.grund}`).join("; ")}${data.fehler.length > 3 ? " …" : ""})`;
  text += ".";
  if (data.preracun > 0) text += ` ${await preracunen(data.preracun)}`;
  feld.value = "";
  meldung(text, false);
  await laden();
}

$("f-status").addEventListener("change", laden);
$("f-ab").addEventListener("change", laden);
$("neu-laden").addEventListener("click", laden);

// osvježavanje: kad se stranica vrati u prvi plan i svake 2 minute dok je vidljiva
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible" && !$("queue").hidden) laden();
});
ladeTimer = setInterval(() => {
  if (document.visibilityState === "visible" && !$("queue").hidden && !document.activeElement?.closest?.(".aktionen")) laden();
}, 120000);

start().catch((e) => meldung(e.message || String(e), true));
