// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// p (Test 24. 11. 2026): udio igrača s tim odgovorom (0–1) – sa servera, konačno nakon ponoći
export type Antwort = { n: string; a: string[]; s: number; j?: number; p?: number; k?: string; o?: string; r?: string[] }; // k = šifra odgovora (63-03a, samo puni dan na serveru); o = izvorni naziv kad je n prijevod (65-02a); r = razlikovne riječi iz baze (92-06, `kurz`; bez njih računa jezgra)

export type Frage = {
  id: string;
  frage: string;
  grenzen: string;
  typ: string;
  bereich: string;
  schwierigkeit?: "leicht" | "mittel" | "schwer";
  code?: string;
  ort?: string;
  antworten: Antwort[]; // Supabase način: prazno (ili djelomično) dok server ne vrati rješenja
  anzahl_antworten?: number; // Supabase način: broj odgovora na serveru
  nur_eigene?: boolean; // 04b: dan još nije zatvoren – popis sadrži samo igračev odgovor (puni popis nakon ponoći)
  sprache?: string; // 65-03a: jezik popisa odgovora (dva slova) – bira modul prepoznavanja; bez njega njemački
  bestes?: { s: number; j?: number }; // 2. 12. 2026: uz nur_eigene – rijetkost najjačeg odgovora (bez imena) za „najviše moguće“ u Fahrtenbuchu
};

export type Fahrzeug = { id: string; name: string; emoji: string; ab_seltenheit?: number; km: number; farbe: string };

export type Regeln = {
  zeit_pro_frage_s: number;
  lesezeit_s: number;
  fehlversuch_km: number;
  ziel_km: number;
  fahrzeuge: Fahrzeug[];
  jackpot: Fahrzeug;
  radar_ab_km: number;
  radar_km: number;
  seltenheit_min_fahrten?: number; // Sprint 03e: prag za rijetkost iz odgovora igrača
  seltenheit_k?: number; // Sprint 03e: seltenheit = 1 − ln(1 + k·udio) / ln(1 + k)
  km_anteil_min?: number; // Sprint 09e: km = trasa × (min + (max − min) × seltenheit)
  km_anteil_max?: number;
  fragen_pro_tag?: number; // Sprint 60: 8 pitanja dnevno
};

export type Station = { id: string; name: string; x: number; y: number; typ: string };
export type PfadPunkt = Station & { km: number };
export type Klein = { n: string; x: number; y: number };
export type KleinAufPfad = Klein & { km: number };

// polje (tarifna zona) = Voronoi ćelija stanice; d = oblik (granicu reže clipPath), a = km² na kopnu,
// bl = Bundesland s najvećim udjelom, nb = susjedna polja, f = indeks boje
export type Feld = { id: string; d: string; a: number; bl: string | null; nb: string[]; f: number };

export type Netz = { orte: Station[]; kanten: [string, string, number][] };

// trasa smjera Von → Nach (krivudava, iz plana): usputni gradovi, km i sve stanice redom
export type Trasse = { ueber: string[]; km: number; ids: string[] };

// Vožnja dana (Sprint 60, odluke Kresimira 4. 12. 2026): jedna trasa Von → cilj, ista za sve, uvijek jedan smjer; igraču se na početku
// pokazuje samo Von, cilj (i cijela dionica) tek na kraju vožnje. 8 pitanja, sva iz Kataloga (bez lokalnog pitanja, bez Rückfahrta).
// Učitani dan provjerava `tagFehler` (lib/tagplan.ts).
export type Tag = {
  tag: number;
  format: 3;
  von: string;
  ziel: string;
  trasse: Trasse;
  fragen: Frage[];
  ruta?: string; // šifra rute (rute.kod)
  koridor?: { h?: string; o: [string, number, number][]; k: [string, string, number][] }; // Sprint 102: lib/tagNetz.ts
};

// Sprint 10b: izdanje igre (content/spiele.yaml)
// sprache/zeitzone: Sprint 37 (jezik sučelja i pitanja, zona domicilne države) – stari podaci bez polja: de-DE, Europe/Berlin
export type SpielInfo = {
  id: string; name: string; kurz: string; art: string; pfad: string; start?: string; laender?: string[]; sprache?: string; zeitzone?: string;
  karta?: string; jezik?: string; prvi_dan_nr?: number; quelle?: string | null; // 77-07: igra = karta + jezik pitanja; broj prvog dana; izvor pitanja
  land?: string; // 96-13: zemlja lige (MT, IS, LU voze na karti IR lige – karta = IR-APEN, land = MT); inače = karta
  sprachen?: string[]; // 84-01: jezici sučelja igre (jedan; Švicarska: de-CH, fr-CH, it-CH) – sučelje slijedi zemlju
  znak?: string; // 90-10: znak igre (slika /znakovi/<znak>.webp); bez polja zastava iz jezika sučelja
  zu?: boolean; // 109-01: zemlja je zatvorena (admin › Regeln) – igra se ne nudi, naziv ostaje za stare vožnje
  razina?: "ko" | "ir" | "nac"; // 90-07: razina igre (puni Sprint 87 – igre.json); bez polja = nacionalna, kartice bez naziva razine
};

export type Spieldaten = {
  generiert: string;
  spiel?: SpielInfo;
  spiele?: SpielInfo[];
  katalog_gruppen?: Record<string, string | null>; // Sprint 37-10: grupa Kataloga → područje
  regeln: Regeln;
  netz: Netz;
  felder: Feld[];
  deutschland_km2: number;
  klein: Klein[];
  texte: Record<string, { gruss: string; text: string }>;
  tage: Tag[];
};

export type Versuch = { text: string; grund: string; zeit?: string }; // zeit: vrijeme upisa (Sprint 03b, red za pregled); grund = kod (65-07a: nicht_auf_liste)

export type Ergebnis = {
  antwort: number | null; // indeks u frage.antworten, null = ništa
  fahrzeug: string | null;
  km: number;
  versuche: Versuch[];
  bei?: string; // mjesto gdje je igrač bio kad je odgovorio
  eingabe?: string; // što je igrač upisao (kad je priznato uz ispravak)
  korrigiert?: boolean; // priznato uz ispravak zapisa
  erkennung?: string; // razlog prepoznavanja (za Testmodus)
  ja?: boolean; // prihvaćen „Meinst du?“ (server ga treba za ponovno prepoznavanje)
  zeit?: string; // vrijeme konačnog upisa polja (ISO, Sprint 03b)
  pruefung?: { text: string; status: "offen" | "anerkannt" | "abgelehnt"; als?: string }[]; // status neprepoznatih upisa (03d)
  // 04a: nepriznati upisi pitanja; igrač kandidira jedan (nr), auto = jedini upis; offen = još se smije izabrati
  kandidatur?: { upisi: { nr: number; text: string }[]; nr: number | null; auto?: boolean; offen: boolean };
  // Test 24. 11. 2026 (transparentnost): km i vozilo pri dolasku, kad ih je preračun promijenio; današnji udio igrača
  km_start?: number;
  fahrzeug_start?: string | null;
  anteil?: number;
};

export type Modus = "hin"; // Sprint 60: samo jedna vožnja dnevno (stupac direction u bazi ostaje)
