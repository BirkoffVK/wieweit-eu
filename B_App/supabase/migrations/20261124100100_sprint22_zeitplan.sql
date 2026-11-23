-- Wie weit? – Sprint 22: noćni snimak statistike (pg_cron, izravno u bazi).
-- Pokrenuti NAKON 20261124100000_sprint22_statistik.sql.
-- Svaku noć u 23:35 UTC (= 0:35 zimi, 1:35 ljeti po Europe/Berlin), nakon noćnog izračuna napretka (23:20):
-- jučer i prekjučer se (ponovno) spremaju u statistik_tag. Ponovno pokretanje zamjenjuje raspored istog imena.

select cron.schedule('wieweit-statistik-nacht', '35 23 * * *', $job$ select public.statistik_nacht(); $job$);

-- provjera:
--   select jobname, schedule, active from cron.job;
