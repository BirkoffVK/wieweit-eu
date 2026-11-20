-- Sprint 06b (popravak 20. 11. 2026): Edge funkcije (service_role) smiju čitati i mijenjati tablice prava.
-- U 06a/06b izostalo – kao u ostalim migracijama (npr. 02, 03a, 10a) treba izričito grant za service_role.
-- Simptom: „permission denied for table entitlements“ kod „Zahlung & Rechnungen“ / „Abo kündigen“
-- (akcija abo_verwalten), a isto bi pogodilo podsjetnik pred kraj probe (cron) i provjeru kod brisanja računa.
-- Webhook (paddle_ereignis) je radio jer je security definer funkcija.
-- Pokretanje: SQL Editor. Idempotentno.
grant all on public.entitlements, public.paddle_events, public.bahnhof_land to service_role;
grant usage, select on sequence public.entitlements_id_seq to service_role;
