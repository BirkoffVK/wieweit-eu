-- Wie weit? – Sprint 03e: raspored automatskih poslova (pg_cron → Edge Function „fahrt“, aktion cron)
-- PRIJE pokretanja (vidi supabase/README.md, Sprint 03e):
--   1. Supabase → Database → Extensions: uključiti pg_cron i pg_net.
--   2. Ova datoteka stvara tajni ključ u Vaultu (wieweit_cron_secret) – vrijednost se nikad ne šalje u chat.
--   3. Nakon pokretanja: pročitati ključ (upit na dnu) i postaviti ga u funkciju:
--      npx supabase secrets set WIEWEIT_CRON_SECRET=<vrijednost> (iz B_App), zatim ponovno deploy funkcije.
--
-- Jedan posao svaki sat u :05 (UTC). Funkcija sama gleda sat po Europe/Berlin (ljetno/zimsko vrijeme):
--   00 h  → konačna rijetkost i preračun jučerašnjeg dana
--   9, 12, 15, 18 h → e-poruka na kontakt@wieweit.com ako ima odgovora za pregled
--   svaki sat → „Stand“ statistike danas, jučerašnji dan ako se rijetkost promijenila, red za preračun

-- tajni ključ (jednom); ako već postoji, ova naredba javi grešku – tada je preskočiti
select vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'wieweit_cron_secret',
                           'Wie weit? – pg_cron → Edge Function fahrt (WIEWEIT_CRON_SECRET)');

-- posao (ponovno pokretanje zamjenjuje stari raspored istog imena)
select cron.schedule(
  'wieweit-stuendlich',
  '5 * * * *',
  $job$
  select net.http_post(
    url := 'https://fjbgvvpywfjjprdkdnxv.supabase.co/functions/v1/fahrt',
    headers := jsonb_build_object(
      'Content-Type', 'application/json',
      'x-wieweit-cron', (select decrypted_secret from vault.decrypted_secrets where name = 'wieweit_cron_secret')
    ),
    body := '{"aktion":"cron"}'::jsonb,
    timeout_milliseconds := 150000
  );
  $job$
);

-- ključ za `npx supabase secrets set WIEWEIT_CRON_SECRET=…` (pokrenuti zasebno, rezultat NE slati u chat):
--   select decrypted_secret from vault.decrypted_secrets where name = 'wieweit_cron_secret';
-- provjera rasporeda i zadnjih pokretanja:
--   select jobname, schedule, active from cron.job;
--   select status, return_message, start_time from cron.job_run_details order by start_time desc limit 5;
--   select id, status_code, left(content, 200) from net._http_response order by id desc limit 5;
