-- 16. 12. 2026 (Kresimir „da“): nacionalni set Kosova – 8 pitanja koja nisu o Kosovu (ostaci DACH-a i Albanija) isključena (reverzibilno).
update public.katalog_fragen set aktiv = false, geaendert = now()
where edition = '03' and zielgruppe = 'sq-XK' and razina = 'nac:XK'
  and code in ('02.01.01', '02.02.10', '04.03.09', '05.06.08', '03.03.10', '18.03.03', '01.02.13', '01.04.13');
