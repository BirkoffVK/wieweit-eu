-- 9. 12. 2026: igra „Offline“ – Edge fahrt (service_role) javljao „permission denied for table daily_offer_gruppe“.
-- Tablice nastale od Sprinta 74 dalje nemaju prava za service_role (Supabase ih novim tablicama više ne daje sam).
-- service_role je samo na serveru (Edge, skripte) – dobiva puna prava na tablice sheme public, i za buduće tablice.
-- server_geheimnisse ostaje bez prava (namjerno zatvorena).
do $$
declare t record;
begin
  for t in select c.relname from pg_class c join pg_namespace n on n.oid = c.relnamespace
            where n.nspname = 'public' and c.relkind in ('r', 'v', 'p') and c.relname <> 'server_geheimnisse'
              and not has_table_privilege('service_role', c.oid, 'SELECT') loop
    execute format('grant select, insert, update, delete on public.%I to service_role', t.relname);
    raise notice 'service_role: %', t.relname;
  end loop;
end $$;
grant usage, select on all sequences in schema public to service_role;
alter default privileges in schema public grant select, insert, update, delete on tables to service_role;
alter default privileges in schema public grant usage, select on sequences to service_role;
