-- 15. 12. 2026 (Kresimir: „da“): indeks na jeziku duela (duell_quelle_jezik je IMMUTABLE) – upiti „pitanja duela jezika X“ (admin: Spiel starten,
-- Bestand, Skretnica; igra: ponuda tema, grupni duel, duell_frei) zvali su funkciju na svakom od ≈ 770.000 redaka (7–15 s).
create index if not exists duell_fragen_jezik_idx on public.duell_fragen (public.duell_quelle_jezik(zielgruppe)) where aktiv;
create index if not exists duell_fragen_jezik_sve_idx on public.duell_fragen (public.duell_quelle_jezik(zielgruppe), edition);
analyze public.duell_fragen;
