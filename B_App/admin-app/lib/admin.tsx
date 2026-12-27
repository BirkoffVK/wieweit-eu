"use client";
// Sprint 45-01a: veza s bazom i zajedničko stanje admina (prijavljeni admin, izabrana igra, broj otvorenih odgovora).
// Sve provjerava baza (is_admin + aal2, admin_spiel_erlaubt – 44-06); ovdje se samo prikazuje.
import { createContext, useContext } from "react";
import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import { SUPABASE_KEY, SUPABASE_URL } from "./config";
import { t } from "@web/lib/texte";

let client: SupabaseClient | null = null;
// vlastiti ključ sesije – ne miješa se s igrom (wieweit-auth) ni sa starim adminom na drugoj adresi
export const sb = () =>
  (client ??= createClient(SUPABASE_URL, SUPABASE_KEY, { auth: { persistSession: true, autoRefreshToken: true, storageKey: "wieweit-admin" } }));

// 107-07: baza prekida upit nakon 8 s („canceling statement due to statement timeout“, 57014) – poruka na jeziku admina, a ljuska uz nju
// pokazuje „Pokušaj ponovno“ (događaj ZEIT_EREIGNIS, Shell.tsx)
export const ZEIT_EREIGNIS = "wieweit-admin:zeit";
export const zeitFehler = (m: string) => /statement timeout|57014/.test(m);

export async function rpc<T>(fn: string, args: Record<string, unknown> = {}): Promise<T> {
  const { data, error } = await sb().rpc(fn, args);
  if (error && (error.code === "57014" || zeitFehler(error.message))) {
    window.dispatchEvent(new Event(ZEIT_EREIGNIS));
    throw new Error(t("admin.fehler_zeit"));
  }
  if (error) throw new Error(error.message);
  return data as T;
}

export type AdminSpiel = { id: string; name: string; sprache: string; zeitzone: string };
export type AdminIch = { ui_sprache: string | null; alle: boolean; spiele: AdminSpiel[] };

export type AdminStand = {
  ich: AdminIch;
  email: string;
  spiel: string; // "" = sve igre koje admin smije
  spielSetzen: (id: string) => void;
  offen: number | null; // otvoreni odgovori (izabrana igra)
  offenNeu: () => void;
  abosOffen: number | null; // 107-14: otvoreni otkazi, odustanci i povrati
  abmelden: () => void;
};
export const AdminKontext = createContext<AdminStand | null>(null);
export function useAdmin(): AdminStand {
  const k = useContext(AdminKontext);
  if (!k) throw new Error("AdminKontext fehlt");
  return k;
}

const SPIEL_SPEICHER = "wieweit-admin:spiel";
export function gemerktesSpiel(): string {
  try {
    return localStorage.getItem(SPIEL_SPEICHER) ?? "";
  } catch {
    return "";
  }
}
export function spielMerken(id: string) {
  try {
    if (id) localStorage.setItem(SPIEL_SPEICHER, id);
    else localStorage.removeItem(SPIEL_SPEICHER);
  } catch {}
}
