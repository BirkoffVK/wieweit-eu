-- 17. 12. 2026: IR-V4 – svježa snimka stanja izvora pl-V4 (svih 5 jezika) za čarobnjak IR lige.
-- Snimka je bila od 16. 12. (prije dopune) i bez uk; generator je oznaku „pl-V4“ odbijao (znamenka; ispravljeno u fahrt ZG_RE).
-- admin_stanje_snimi_izvor traži is_admin() → u ovoj transakciji svojstva prvog admina (aal2), samo lokalno.
begin;
select set_config('request.jwt.claims',
                  json_build_object('sub', (select user_id from public.admins order by user_id limit 1), 'aal', 'aal2', 'role', 'authenticated')::text,
                  true);
select j.s, public.admin_stanje_snimi_izvor('pl-V4', j.s) -> 'podaci' -> 'kurz' as kurz
  from unnest(array['pl', 'cs', 'sk', 'hu', 'uk']) as j(s);
commit;
