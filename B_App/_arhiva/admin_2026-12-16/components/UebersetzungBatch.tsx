"use client";
// Sprint 63-06c (odluke Kresimira 5. 12. 2026): Übersetzung › Batch – prijevod velikih količina preko noći s jeftinim modelom, neovisno o modelu.
// IZVOZ: ciljni jezik (uvijek jedan) + vrste sadržaja → admin iz baze slaže SVE pakete neprevedenog (admin_uebersetzen_offen, p_nach = nastavak)
//   i piše ih u folder koji korisnik izabere („Zielordner wählen“, File System Access – Chrome/Edge):
//   <jezik>/<vrsta>/<paket>.txt  – neutralni prompt (isti za svaki model; može se dati i ručno)
//   <jezik>/batch_claude_<vrsta>_<jezik>.jsonl / batch_openai_<vrsta>_<jezik>.jsonl – isti promptovi u omotnici za Batch API
//   <jezik>/manifest_<vrsta>_<jezik>.json – šifre po paketu (provjera pri povratu)
// POVRAT: rezultati u bilo kojem obliku (Claude batch .jsonl, ChatGPT batch .jsonl, obični <paket>.antwort.txt) + manifesti iz foldera →
//   ista provjera kao pojedinačno (lib/uebersetzung.ts pruefen) → upis pod istim šiframa (admin_uebersetzung_speichern).
// Pravila prompta: A_Doku/AC_Sprint/ZZ_kasnije/63_Sprint_Jedinstvene_sifre_sadrzaja.md.
// 63-06d: Lernen – vlastiti paket W/S/F (admin_lernen_offen → lernPromptBauen; manifest nosi podatke za provjeru; lernPruefen → admin_lernen_speichern).
// 64-03c: rečenice kolodvora (admin_netz_offen → netzPromptBauen; pruefen → admin_netz_uebersetzung_speichern).
// 65-00c: tekstovi sučelja igre / admina (admin_ui_offen → uiPromptBauen; uiPruefen → admin_ui_uebersetzung_speichern; jezik = cijeli kod, npr. hr-HR).
import { useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, sprachNameIn, t } from "@web/lib/texte";
import { abc } from "@/lib/abc";
import {
  BATCH_ARTEN, PAKET, SPEICHER, ZIELE, lernPromptBauen, lernPruefen, lernSpeichernDaten, netzPromptBauen, promptBauen, pruefen, uiPromptBauen, uiPruefen, zielName,
  type Art, type LernPaket, type LernPruef, type NetzPaket, type UiPaket, type UiPruef, type Zeile,
} from "@/lib/uebersetzung";

// File System Access (Chrome/Edge) – minimalni tipovi
type DateiHandle = { kind: "file"; name: string; getFile: () => Promise<File>; createWritable: () => Promise<{ write: (d: string) => Promise<void>; close: () => Promise<void> }> };
type OrdnerHandle = {
  kind: "directory";
  name: string;
  getDirectoryHandle: (n: string, o?: { create?: boolean }) => Promise<OrdnerHandle>;
  getFileHandle: (n: string, o?: { create?: boolean }) => Promise<DateiHandle>;
  values: () => AsyncIterable<DateiHandle | OrdnerHandle>;
};
type Manifest = { art: Art; sprache: string; ziel: string; erstellt: string; pakete: { id: string; datei: string; codes: string[]; pruef?: LernPruef | UiPruef }[] };
type Ergebnis = { id: string; art: Art; sprache: string; ziel: string; gut: Zeile[]; unsicher: Zeile[]; fehlen: number; fremd: number; doppelt: number; leer: number; ungueltig: number };

const pad = (n: number) => String(n).padStart(3, "0");
const paketId = (art: Art, sprache: string, nr: number) => `${art}__${sprache}__${pad(nr)}`;
const ID_RE = /(katalog_antwort|katalog_frage|duell|lernen|netz|ui_spiel|ui_admin|ui_erfolge)__([a-z]{2,3})__(\d{3,})/; // 80-02: jezik 2–3 slova

async function schreiben(ordner: OrdnerHandle, name: string, inhalt: string) {
  const f = await ordner.getFileHandle(name, { create: true });
  const w = await f.createWritable();
  await w.write(inhalt);
  await w.close();
}
// tekst odgovora iz jednog retka batch rezultata (Claude ili ChatGPT)
function batchText(o: Record<string, unknown>): string | null {
  const r = o.result as { type?: string; message?: { content?: { type: string; text?: string }[] } } | undefined;
  if (r?.message?.content) return r.type && r.type !== "succeeded" ? null : r.message.content.filter((c) => c.type === "text").map((c) => c.text ?? "").join("");
  const b = (o.response as { body?: { choices?: { message?: { content?: string } }[]; output_text?: string } } | undefined)?.body;
  if (b?.choices?.[0]?.message?.content != null) return b.choices[0].message.content ?? "";
  if (typeof b?.output_text === "string") return b.output_text;
  return null;
}

export default function UebersetzungBatch() {
  const [ziel, setZiel] = useState<string>(() => {
    try {
      return localStorage.getItem(SPEICHER) || "hr-HR";
    } catch {
      return "hr-HR";
    }
  });
  const [ordner, setOrdner] = useState<OrdnerHandle | null>(null);
  const [arten, setArten] = useState<Record<Art, boolean>>({ katalog_antwort: true, katalog_frage: true, duell: true, lernen: true, netz: true, ui_spiel: true, ui_admin: false, ui_erfolge: true });
  const [groesse, setGroesse] = useState<Record<Art, number>>({ katalog_antwort: 150, katalog_frage: 60, duell: 25, lernen: 30, netz: PAKET.netz, ui_spiel: PAKET.ui_spiel, ui_admin: PAKET.ui_admin, ui_erfolge: PAKET.ui_erfolge });
  const [claudeModell, setClaudeModell] = useState("claude-haiku-5-5");
  const [openaiModell, setOpenaiModell] = useState("luna");
  const [maxTokens, setMaxTokens] = useState(16000);
  const [laeuft, setLaeuft] = useState(false);
  const [fortschritt, setFortschritt] = useState<string | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [ergebnisse, setErgebnisse] = useState<Ergebnis[] | null>(null);
  const [mitUnsicher, setMitUnsicher] = useState(false);
  const sprache = ziel.slice(0, 2);
  const kannOrdner = typeof window !== "undefined" && "showDirectoryPicker" in window;

  async function ordnerWaehlen() {
    try {
      const h = await (window as unknown as { showDirectoryPicker: (o: { mode: string }) => Promise<OrdnerHandle> }).showDirectoryPicker({ mode: "readwrite" });
      setOrdner(h);
      setMeldung(null);
    } catch {
      /* odustao */
    }
  }

  // ---------- izvoz ----------
  async function exportieren() {
    if (!ordner) return;
    setLaeuft(true);
    setMeldung(null);
    setErgebnisse(null);
    try {
      const sprOrdner = await ordner.getDirectoryHandle(sprache, { create: true });
      const zusammen: string[] = [];
      for (const art of BATCH_ARTEN.filter((a) => arten[a])) {
        const artOrdner = await sprOrdner.getDirectoryHandle(art, { create: true });
        const manifest: Manifest = { art, sprache, ziel, erstellt: new Date().toISOString(), pakete: [] };
        const claude: string[] = [];
        const openai: string[] = [];
        let nach: string | null = null;
        for (let nr = 1; nr <= 5000; nr++) {
          setFortschritt(t("admin.app_ub_p_export", { art: t(`admin.app_ue_art_${art}` as Parameters<typeof t>[0]), n: nr }));
          let paket: { text: string; codes: string[]; pruef?: LernPruef | UiPruef };
          if (art === "lernen") {
            const d: LernPaket = await rpc<LernPaket>("admin_lernen_offen", { p_sprache: sprache, p_limit: groesse[art], p_nach: nach });
            if (!d.begriffe.length) break;
            nach = d.begriffe[d.begriffe.length - 1].kod;
            paket = lernPromptBauen(ziel, d);
          } else if (art === "ui_spiel" || art === "ui_admin" || art === "ui_erfolge") {
            const d: UiPaket = await rpc<UiPaket>("admin_ui_offen", { p_bereich: art.slice(3), p_sprache: ziel, p_limit: groesse[art], p_nach: nach });
            if (!d.length) break;
            nach = d[d.length - 1].code;
            paket = uiPromptBauen(ziel, d);
          } else if (art === "netz") {
            const d: NetzPaket = await rpc<NetzPaket>("admin_netz_offen", { p_sprache: sprache, p_limit: groesse[art], p_nach: nach });
            if (!d.zeilen.length) break;
            nach = d.zeilen[d.zeilen.length - 1].code;
            paket = netzPromptBauen(ziel, d);
          } else {
            const d: { code: string }[] = await rpc<{ code: string }[]>("admin_uebersetzen_offen", { p_art: art, p_sprache: sprache, p_limit: groesse[art], p_nach: nach });
            if (!d.length) break;
            nach = d[d.length - 1].code;
            paket = promptBauen(art, ziel, d);
          }
          const { text, codes, pruef } = paket;
          const id = paketId(art, sprache, nr);
          await schreiben(artOrdner, `${id}.txt`, text);
          manifest.pakete.push({ id, datei: `${art}/${id}.txt`, codes, ...(pruef ? { pruef } : {}) });
          claude.push(JSON.stringify({ custom_id: id, params: { model: claudeModell, max_tokens: maxTokens, messages: [{ role: "user", content: text }] } }));
          openai.push(JSON.stringify({ custom_id: id, method: "POST", url: "/v1/chat/completions", body: { model: openaiModell, messages: [{ role: "user", content: text }] } }));
        }
        if (manifest.pakete.length) {
          await schreiben(sprOrdner, `batch_claude_${art}_${sprache}.jsonl`, claude.join("\n") + "\n");
          await schreiben(sprOrdner, `batch_openai_${art}_${sprache}.jsonl`, openai.join("\n") + "\n");
          await schreiben(sprOrdner, `manifest_${art}_${sprache}.json`, JSON.stringify(manifest, null, 1));
        }
        zusammen.push(t("admin.app_ub_export_art", { art: t(`admin.app_ue_art_${art}` as Parameters<typeof t>[0]), n: fmtZahl(manifest.pakete.length), codes: fmtZahl(manifest.pakete.reduce((s, p) => s + p.codes.length, 0)) }));
      }
      setMeldung({ text: t("admin.app_ub_export_fertig", { ordner: `${ordner.name}/${sprache}`, liste: zusammen.join(" · ") }) });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
      setFortschritt(null);
    }
  }

  // ---------- povrat: rezultati iz foldera <jezik>/ (i podfoldera) ----------
  async function einlesen() {
    if (!ordner) return;
    setLaeuft(true);
    setMeldung(null);
    setErgebnisse(null);
    try {
      let sprOrdner: OrdnerHandle;
      try {
        sprOrdner = await ordner.getDirectoryHandle(sprache);
      } catch {
        throw new Error(t("admin.app_ub_kein_ordner", { ordner: `${ordner.name}/${sprache}` }));
      }
      const manifeste = new Map<string, Manifest["pakete"][number] & { art: Art; sprache: string; ziel: string }>();
      const texte = new Map<string, string>(); // paket → odgovor modela
      const durch = async (o: OrdnerHandle) => {
        for await (const e of o.values()) {
          if (e.kind === "directory") {
            await durch(e);
            continue;
          }
          const n = e.name;
          if (/^manifest_.+\.json$/.test(n)) {
            const m = JSON.parse(await (await e.getFile()).text()) as Manifest;
            for (const p of m.pakete) manifeste.set(p.id, { ...p, art: m.art, sprache: m.sprache, ziel: m.ziel });
          } else if (/\.jsonl$/.test(n) && !/^batch_(claude|openai)_/.test(n)) {
            // rezultati batcha (Claude ili ChatGPT) – ulazne datoteke batch_* preskačemo
            for (const red of (await (await e.getFile()).text()).split(/\r?\n/)) {
              if (!red.trim()) continue;
              try {
                const o = JSON.parse(red) as Record<string, unknown>;
                const tx = batchText(o);
                if (typeof o.custom_id === "string" && tx != null) texte.set(o.custom_id, tx);
              } catch {
                /* neispravan redak */
              }
            }
          } else if (/\.(antwort|result|ergebnis)\.txt$/i.test(n)) {
            const m = ID_RE.exec(n);
            if (m) texte.set(m[0], await (await e.getFile()).text());
          }
        }
      };
      await durch(sprOrdner);
      const liste: Ergebnis[] = [];
      for (const [id, tx] of texte) {
        const p = manifeste.get(id);
        if (!p) continue;
        const pr =
          p.art === "lernen" && p.pruef
            ? lernPruefen(tx, p.codes, p.pruef as LernPruef)
            : (p.art === "ui_spiel" || p.art === "ui_admin" || p.art === "ui_erfolge") && p.pruef
              ? uiPruefen(tx, p.codes, p.pruef as UiPruef)
              : pruefen(p.art, tx, p.codes);
        liste.push({
          id, art: p.art, sprache: p.sprache, ziel: p.ziel, gut: pr.gut, unsicher: pr.unsicher,
          fehlen: pr.fehlen.length, fremd: pr.fremd.length, doppelt: pr.doppelt.length, leer: pr.leer.length, ungueltig: pr.ungueltig.length,
        });
      }
      liste.sort((a, b) => a.id.localeCompare(b.id));
      setErgebnisse(liste);
      if (!liste.length) setMeldung({ text: t("admin.app_ub_keine_ergebnisse"), fehler: true });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  async function uebernehmen() {
    if (!ergebnisse) return;
    setLaeuft(true);
    setMeldung(null);
    let n = 0;
    try {
      for (const [i, e] of ergebnisse.entries()) {
        const gewaehlt = [...e.gut, ...(mitUnsicher ? e.unsicher : [])];
        if (!gewaehlt.length) continue;
        setFortschritt(t("admin.app_ub_p_speichern", { i: i + 1, n: ergebnisse.length }));
        const r =
          e.art === "lernen"
            ? await rpc<{ gespeichert: number }>("admin_lernen_speichern", { p_sprache: e.sprache, ...lernSpeichernDaten(gewaehlt) })
            : e.art === "ui_spiel" || e.art === "ui_admin" || e.art === "ui_erfolge"
              ? await rpc<{ gespeichert: number }>("admin_ui_uebersetzung_speichern", { p_bereich: e.art.slice(3), p_sprache: e.ziel, p_zeilen: gewaehlt.map((z) => z.ui) })
            : e.art === "netz"
              ? await rpc<{ gespeichert: number }>("admin_netz_uebersetzung_speichern", { p_sprache: e.sprache, p_zeilen: gewaehlt.map((z) => ({ code: z.code, text: z.text })) })
              : await rpc<{ gespeichert: number }>("admin_uebersetzung_speichern", {
                p_art: e.art, p_sprache: e.sprache, p_zeilen: gewaehlt.map((z) => ({ code: z.code, text: z.text, erklaerung: z.erklaerung ?? null })),
              });
        n += r.gespeichert;
      }
      setMeldung({ text: t("admin.app_ub_gespeichert", { n: fmtZahl(n) }) });
      setErgebnisse(null);
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
      setFortschritt(null);
    }
  }

  const summe = (f: (e: Ergebnis) => number) => (ergebnisse ?? []).reduce((s, e) => s + f(e), 0);
  return (
    <Gruppe bereich="uebersetzung">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_ue_batch")}</h2>
        <Tipp text={t("admin.app_ub_tipp")} label={t("tipp.was_ist", { name: t("admin.app_ue_batch") })} />
      </div>

      <section className="a-karte a-stapel">
        <div className="a-filter">
          <label>
            <span>{t("admin.app_ue_ziel")}</span>
            <select value={ziel} onChange={(e) => (setZiel(e.target.value), setErgebnisse(null))}>
              {abc(ZIELE, sprachNameIn).map((z) => (
                <option key={z} value={z}>
                  {/* 72-11: na jeziku sučelja (engleski naziv ostaje samo u promptu) */}
                  {sprachNameIn(z)} ({z})
                </option>
              ))}
            </select>
          </label>
          <div className="a-zeile-rechts">
            <span className="a-leise a-klein">{ordner ? t("admin.app_ub_ordner", { ordner: ordner.name }) : t("admin.app_ub_kein_ordner_gewaehlt")}</span>
            <button type="button" className="a-knopf" disabled={!kannOrdner || laeuft} onClick={ordnerWaehlen}>
              {t("admin.app_ub_ordner_waehlen")}
            </button>
          </div>
        </div>
        {/* 72-12: obavijest, ne pogreška – gumb je onemogućen, ovo kaže zašto */}
        {!kannOrdner && <p className="a-hinweisbox">{t("admin.app_ub_browser")}</p>}
      </section>

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {fortschritt && <p className="a-leise">{fortschritt}</p>}

      <section className="a-karte a-stapel">
        <h3 className="a-zwischentitel">{t("admin.app_ub_export_titel")}</h3>
        <div className="a-filter">
          {BATCH_ARTEN.map((a) => (
            <label key={a}>
              <span>
                <input type="checkbox" checked={arten[a]} onChange={(e) => setArten({ ...arten, [a]: e.target.checked })} /> {t(`admin.app_ue_art_${a}` as Parameters<typeof t>[0])}
              </span>
              {/* 72-12: polje broja ima vlastito ime (natpis oko njega pripada kvačici) */}
              <input
                className="a-schmal"
                type="number"
                aria-label={t("admin.app_ub_paket_groesse", { art: t(`admin.app_ue_art_${a}` as Parameters<typeof t>[0]) })}
                min={1}
                max={1000}
                value={groesse[a]} onChange={(e) => setGroesse({ ...groesse, [a]: Math.max(1, Number(e.target.value) || PAKET[a]) })} />
            </label>
          ))}
        </div>
        <div className="a-filter">
          <label>
            <span>{t("admin.app_ub_modell_claude")}</span>
            <input value={claudeModell} onChange={(e) => setClaudeModell(e.target.value)} />
          </label>
          <label>
            <span>{t("admin.app_ub_modell_openai")}</span>
            <input value={openaiModell} onChange={(e) => setOpenaiModell(e.target.value)} />
          </label>
          <label>
            <span>{t("admin.app_ub_max_tokens")}</span>
            <input className="a-schmal" type="number" min={1000} max={64000} value={maxTokens} onChange={(e) => setMaxTokens(Math.max(1000, Number(e.target.value) || 16000))} />
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={!ordner || laeuft || !BATCH_ARTEN.some((a) => arten[a])} onClick={exportieren}>
              {t("admin.app_ub_exportieren")}
            </button>
          </div>
        </div>
        <p className="a-leise a-klein">{t("admin.app_ub_export_info")}</p>
      </section>

      <section className="a-karte a-stapel">
        <h3 className="a-zwischentitel">{t("admin.app_ub_import_titel")}</h3>
        <div className="a-nav-zeile">
          <span className="a-leise a-klein">{t("admin.app_ub_import_info", { ordner: ordner ? `${ordner.name}/${sprache}` : `…/${sprache}` })}</span>
          <button type="button" className="a-knopf" disabled={!ordner || laeuft} onClick={einlesen}>
            {t("admin.app_ub_einlesen")}
          </button>
        </div>
        {ergebnisse && ergebnisse.length > 0 && (
          <>
            <p className={summe((e) => e.fehlen + e.fremd + e.doppelt + e.leer + e.ungueltig) ? "a-meldung" : "a-hinweisbox gruen"}>
              {t("admin.app_ub_ergebnis", {
                pakete: fmtZahl(ergebnisse.length), gut: fmtZahl(summe((e) => e.gut.length)), unsicher: fmtZahl(summe((e) => e.unsicher.length)),
                fehlen: fmtZahl(summe((e) => e.fehlen)), fremd: fmtZahl(summe((e) => e.fremd)), doppelt: fmtZahl(summe((e) => e.doppelt)), leer: fmtZahl(summe((e) => e.leer)), ungueltig: fmtZahl(summe((e) => e.ungueltig)),
              })}
            </p>
            <div className="a-tab-scroll">
              <table className="a-tab">
                <thead>
                  <tr>
                    <th>{t("admin.app_ub_paket")}</th>
                    <th>{t("admin.app_ub_gut")}</th>
                    <th>?</th>
                    <th>{t("admin.app_ub_fehlen")}</th>
                    <th>{t("admin.app_ub_fehler")}</th>
                  </tr>
                </thead>
                <tbody>
                  {ergebnisse.map((e) => (
                    <tr key={e.id}>
                      <td>{e.id}</td>
                      <td>{fmtZahl(e.gut.length)}</td>
                      <td>{fmtZahl(e.unsicher.length)}</td>
                      <td>{fmtZahl(e.fehlen)}</td>
                      <td>{fmtZahl(e.fremd + e.doppelt + e.leer + e.ungueltig)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <div className="a-nav-zeile">
              <label className="a-zeile">
                <input type="checkbox" checked={mitUnsicher} onChange={(e) => setMitUnsicher(e.target.checked)} /> {t("admin.app_ue_mit_unsicher")}
              </label>
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={uebernehmen}>
                {t("admin.app_ub_uebernehmen", { n: fmtZahl(summe((e) => e.gut.length + (mitUnsicher ? e.unsicher.length : 0))) })}
              </button>
            </div>
          </>
        )}
      </section>
      <p className="a-leise a-klein">{t("admin.app_ub_hinweis")}</p>
    </Gruppe>
  );
}
