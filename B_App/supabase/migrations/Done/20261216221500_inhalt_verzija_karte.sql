-- 16. 12. 2026: nova worker_daten (20261216220000: kolodvor u svim igrama, zemlja k) – Worker pamti paket po verziji sadržaja
-- (karte.igre.regeln, 24 h); promjena funkcije ne diže verziju, pa se diže ručno (kao okidač inhalt_verzija_hoch('karte')).
update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'karte';
