-- Wie weit? – Sprint 20: noćni izračun napretka (pg_cron, izravno u bazi – bez Edge Functiona i bez tajnog ključa).
-- Pokrenuti NAKON 20261123160000_sprint20_bahnpunkte_erfolge.sql.
-- Svaku noć u 23:20 UTC (= 0:20 zimi, 1:20 ljeti po Europe/Berlin): igrači koji su jučer vozili i članovi njihovih
-- Freundesliga – dan je zatvoren, pa se računaju Tagessieger, „Rarität“, „Einsamer Wolf“.
-- Ponovno pokretanje zamjenjuje raspored istog imena.

select cron.schedule('wieweit-fortschritt-nacht', '20 23 * * *', $job$ select public.fortschritt_nacht(); $job$);

-- provjera:
--   select jobname, schedule, active from cron.job;
