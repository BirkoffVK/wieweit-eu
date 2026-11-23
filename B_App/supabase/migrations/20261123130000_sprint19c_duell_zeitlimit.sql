-- Wie weit? – Sprint 19c: 20 sekundi po pitanju (odluka Kresimira 23. 11. 2026, nakon prvog testa novog toka).
-- Tok ostaje „cijeli duel odjednom“ (izazivač igra prvi i bira područja, protivnik ista pitanja kasnije); svako pitanje
-- ima 20 s (mjeri server, tolerancija 3 s); bez odgovora ili prekasno = netočno. Između pitanja igrač smije prekinuti.
-- Prekidač: duell_konst()->'zeitlimit' (true). Pokretanje: SQL Editor → Run (nakon …120000_sprint19c_duell_ganz.sql).

create or replace function public.duell_konst()
returns jsonb
language sql immutable
as $$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'zeitlimit', true,                                    -- odluka Kresimira 23. 11. 2026 (2.): 20 s po pitanju, bez odgovora = netočno
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 1,
    'gaeste', true,                                       -- odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač)
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$$;
revoke all on function public.duell_konst() from public, anon;
grant execute on function public.duell_konst() to authenticated, service_role;
