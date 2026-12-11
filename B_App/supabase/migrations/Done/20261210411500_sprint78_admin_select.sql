-- Sprint 78 (uz 411400): admin izravno čita i netz_texte i ui_sprachen (čarobnjak Novi jezik sučelja) – RLS je uključen, ali bez ovlasti i
-- bez policyja. Čitanje samo za admina (is_admin()); igra i Worker i dalje idu preko RPC-a / service_role.
grant select on public.netz_texte, public.ui_sprachen to authenticated;
drop policy if exists netz_texte_admin on public.netz_texte;
drop policy if exists ui_sprachen_admin on public.ui_sprachen;
create policy netz_texte_admin on public.netz_texte for select to authenticated using (public.is_admin());
create policy ui_sprachen_admin on public.ui_sprachen for select to authenticated using (public.is_admin());
