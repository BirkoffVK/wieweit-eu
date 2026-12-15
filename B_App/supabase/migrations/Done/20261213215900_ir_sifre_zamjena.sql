-- 13. 12. 2026 (Kresimir: „da, može tako“): IR pitanja dobivaju šifre po pravilu IR – isto pitanje = ista šifra, različito = različita.
-- IR-DACH: GG.PP.70+ (osnova zauzima ≤ 29); IR-EXYU: opće pitanje iz DACH-a = ista šifra kao u DACH-u, predložak i nova pitanja 85+.
-- Pitanja još nisu u paketima, danima ni objavama (provjereno) → brisanje (kaskada: tekstovi, odgovori) i ponovni upis s novim šiframa
-- (20261213220000_ir_dach_sifre_*, 20261213230000_ir_exyu_sifre_*). Izvori de-DACH i hr-EXYU ostaju.
delete from public.katalog_fragen where zielgruppe in ('de-DACH', 'hr-EXYU');
