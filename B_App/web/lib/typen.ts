export type Antwort = { n: string; a: string[]; s: number; j?: number };

export type Frage = {
  id: string;
  frage: string;
  grenzen: string;
  typ: string;
  bereich: string;
  code?: string;
  ort?: string;
  antworten: Antwort[];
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
};

export type Station = { id: string; name: string; x: number; y: number; typ: string };
export type PfadPunkt = Station & { km: number };
export type Klein = { n: string; x: number; y: number };
export type KleinAufPfad = Klein & { km: number };

export type Netz = { orte: Station[]; kanten: [string, string, number][] };

export type Tag = {
  tag: number;
  von: string[];
  nach: string[];
  hin: Frage[];
  rueck: Frage[];
  routenfrage: { platz: number; je_von: Record<string, Frage> };
};

export type Spieldaten = {
  generiert: string;
  regeln: Regeln;
  netz: Netz;
  klein: Klein[];
  texte: Record<string, { gruss: string; text: string }>;
  tage: Tag[];
};

export type Versuch = { text: string; grund: string };

export type Ergebnis = {
  antwort: number | null; // indeks u frage.antworten, null = ništa
  fahrzeug: string | null;
  km: number;
  versuche: Versuch[];
  bei?: string; // mjesto gdje je igrač bio kad je odgovorio (za Reisebericht)
};

export type Modus = "hin" | "rueck";
