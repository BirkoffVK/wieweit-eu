-- Sprint 78-01b (10. 12. 2026): Edge fahrt objavljen s novim kodom (e-pošta s pragom, geometrija iz baze) → poslovi ponovno uključeni:
-- wieweit-stuendlich (Edge cron: preračun, e-pošta), wieweit-duell-ablauf, wieweit-details-loeschen, wieweit-tag-abschluss (zatvaranje dana po igri).
select cron.alter_job(jobid, active := true) from cron.job
 where jobname in ('wieweit-stuendlich', 'wieweit-duell-ablauf', 'wieweit-details-loeschen', 'wieweit-tag-abschluss');
