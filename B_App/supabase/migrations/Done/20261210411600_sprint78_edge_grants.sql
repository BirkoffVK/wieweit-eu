-- Sprint 78 (Kresimir 10. 12. 2026: Pokretanje igre, korak „Strecken“: „permission denied for function rute_einfuegen“): Sprint 77 je ovim
-- funkcijama oduzeo ovlasti svima (revoke … from public), a Edge funkcija fahrt ih zove kao service_role – ovlast vraćena samo njoj.
grant execute on function public.rute_einfuegen(text, jsonb, text) to service_role;
grant execute on function public.karta_netz_hash(text) to service_role;
