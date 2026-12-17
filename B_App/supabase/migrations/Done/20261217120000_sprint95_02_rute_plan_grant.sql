-- Sprint 95-02: Edge fahrt („rute“, service_role) zove rute_plan_datumi i rute_plan_upisati
grant execute on function public.rute_plan_datumi(text, date, int, boolean), public.rute_plan_upisati(text, date[], text[]) to service_role;
