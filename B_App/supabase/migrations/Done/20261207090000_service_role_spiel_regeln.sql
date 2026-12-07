-- Popravak 6. 12. 2026: Edge funkcija `fahrt` (service_role) izravno čita spiel_regeln (regelnLaden) i piše admin_protokoll
-- (aktionTrassen). Obje tablice imaju za service_role samo Dxtm, bez select/insert → „permission denied for table spiel_regeln“,
-- svaki poziv igre vraća 500 i igra pokazuje „Offline“. Isto kao „popravak 20. 11.“ (06a/06b): tablica koju Edge čita izravno
-- mora dobiti pravo za service_role.

grant select on table public.spiel_regeln to service_role;
grant select, insert on table public.admin_protokoll to service_role;
