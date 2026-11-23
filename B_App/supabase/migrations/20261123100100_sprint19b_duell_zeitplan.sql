-- Wie weit? – Sprint 19b: raspored za duel (pg_cron, izravno u bazi – bez Edge Functiona i bez tajnog ključa).
-- Pokrenuti NAKON 20261123100000_sprint19b_duell.sql (pg_cron je uključen od Sprinta 03e).
-- Svakih 10 minuta: istekli rokovi (24 h) → duel poništen; nepotvrđeni nasumični parovi → otpadaju; stari redci traženja.
-- (Iste provjere funkcije duel rade i usput, pri svakom otvaranju – raspored samo pospremi duele koje nitko ne otvara.)
-- Ponovno pokretanje zamjenjuje raspored istog imena.

select cron.schedule('wieweit-duell-ablauf', '*/10 * * * *', $job$ select public.duell_ablauf(); $job$);

-- provjera:
--   select jobname, schedule, active from cron.job;
--   select status, return_message, start_time from cron.job_run_details
--    where jobid = (select jobid from cron.job where jobname = 'wieweit-duell-ablauf') order by start_time desc limit 5;
