-- Sprint 87-05 (12. 12. 2026): čarobnjak karte za Interrail regije.
-- Šifra IR karte = šifra regije (IR-DACH …); dijelovi karte iz ir_regije. Obris slaže admin (admin-app/lib/obrisSpoji.ts) iz obrisa država
-- i dijelova pa ga sprema (admin_karta_obris_setzen). Edge (kandidati za kolodvore, objava mreže) pita karta_laender() za države karte.

alter table public.karte drop constraint if exists karte_kod_check;
alter table public.karte add constraint karte_kod_check check (kod ~ '^([A-Z]{2}|IR-[A-Z0-9-]+)$');

-- države karte: IR karta → države iz dijelova regije; inače sama šifra karte
create or replace function public.karta_laender(p_karta text)
 returns text[]
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(
    (select array_agg(distinct split_part(d, '-', 1) order by split_part(d, '-', 1)) from public.ir_regije r, unnest(r.dijelovi) d where r.sifra = p_karta),
    array[p_karta]);
$function$;
revoke all on function public.karta_laender(text) from public;
grant execute on function public.karta_laender(text) to authenticated, service_role;

-- admin: izvori za obris IR karte – obrisi država regije i dijelova koji su zaseban redak (US-AK …)
create or replace function public.admin_karta_obris_izvori(p_karta text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  v_dijelovi text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select dijelovi into v_dijelovi from public.ir_regije where sifra = upper(p_karta);
  if v_dijelovi is null then raise exception 'karta:nije_ir' using errcode = 'P0001'; end if;
  return jsonb_build_object(
    'dijelovi', to_jsonb(v_dijelovi),
    'izvori', coalesce((select jsonb_agg(jsonb_build_object('land', o.land, 'naziv', o.naziv, 'obris', o.obris))
                          from public.obrisi_zemalja o
                         where o.land = any (v_dijelovi) or o.land = any (array(select split_part(d, '-', 1) from unnest(v_dijelovi) d))), '[]'::jsonb));
end;
$function$;
revoke all on function public.admin_karta_obris_izvori(text) from public;
grant execute on function public.admin_karta_obris_izvori(text) to authenticated;

-- admin: spremi složeni obris na kartu
create or replace function public.admin_karta_obris_setzen(p_karta text, p_obris jsonb)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_obris is null or jsonb_array_length(coalesce(p_obris -> 'laender', '[]'::jsonb)) = 0 then
    raise exception 'karta:obris_fehlt' using errcode = 'P0001';
  end if;
  update public.karte set obris = p_obris where kod = upper(p_karta);
  if not found then raise exception 'admin:karta_fehlt' using errcode = 'P0001'; end if;
  perform public.admin_protokoll_schreiben('karta_obris', null, upper(p_karta),
          jsonb_build_object('quelle', 'Natural Earth', 'regije', jsonb_array_length(p_obris -> 'laender'), 'w', p_obris -> 'w', 'h', p_obris -> 'h'));
  return public.admin_karta_stand(upper(p_karta));
end;
$function$;
revoke all on function public.admin_karta_obris_setzen(text, jsonb) from public;
grant execute on function public.admin_karta_obris_setzen(text, jsonb) to authenticated;

-- tekstovi admina
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$admin.ka_ir_neu_titel$$, $$de-DE$$, $$admin$$, to_jsonb($$Neue Interrail-Karte$$::text), $$quelle$$),
($$admin.ka_ir_neu_titel$$, $$en-GB$$, $$admin$$, to_jsonb($$New Interrail map$$::text), $$import$$),
($$admin.ka_ir_neu_titel$$, $$hr-HR$$, $$admin$$, to_jsonb($$Nova Interrail karta$$::text), $$import$$),
($$admin.ka_ir_regija$$, $$de-DE$$, $$admin$$, to_jsonb($$Region$$::text), $$quelle$$),
($$admin.ka_ir_regija$$, $$en-GB$$, $$admin$$, to_jsonb($$Region$$::text), $$import$$),
($$admin.ka_ir_regija$$, $$hr-HR$$, $$admin$$, to_jsonb($$Regija$$::text), $$import$$),
($$admin.ka_ir_neu_h$$, $$de-DE$$, $$admin$$, to_jsonb($$Kürzel der Karte = Kürzel der Region. Kartenteile und Sprachen: Spiele › Interrail.$$::text), $$quelle$$),
($$admin.ka_ir_neu_h$$, $$en-GB$$, $$admin$$, to_jsonb($$Map code = region code. Map parts and languages: Games › Interrail.$$::text), $$import$$),
($$admin.ka_ir_neu_h$$, $$hr-HR$$, $$admin$$, to_jsonb($$Šifra karte = šifra regije. Dijelovi karte i jezici: Igre › Interrail.$$::text), $$import$$),
($$admin.ka_ir_obris_knopf$$, $$de-DE$$, $$admin$$, to_jsonb($$Umriss aus Region zusammensetzen$$::text), $$quelle$$),
($$admin.ka_ir_obris_knopf$$, $$en-GB$$, $$admin$$, to_jsonb($$Build outline from region$$::text), $$import$$),
($$admin.ka_ir_obris_knopf$$, $$hr-HR$$, $$admin$$, to_jsonb($$Složi obris iz regije$$::text), $$import$$),
($$admin.ka_ir_obris_h$$, $$de-DE$$, $$admin$$, to_jsonb($$Kartenteile der Region: {dijelovi}. Länder und Kantone/Bundesstaaten werden zu einer Karte zusammengesetzt.$$::text), $$quelle$$),
($$admin.ka_ir_obris_h$$, $$en-GB$$, $$admin$$, to_jsonb($$Region map parts: {dijelovi}. Countries and cantons/states are merged into one map.$$::text), $$import$$),
($$admin.ka_ir_obris_h$$, $$hr-HR$$, $$admin$$, to_jsonb($$Dijelovi karte regije: {dijelovi}. Države i kantoni / savezne države spajaju se u jednu kartu.$$::text), $$import$$),
($$admin.ka_ir_obris_ok$$, $$de-DE$$, $$admin$$, to_jsonb($$Umriss zusammengesetzt: {n} Teile, {w} × {h} px.$$::text), $$quelle$$),
($$admin.ka_ir_obris_ok$$, $$en-GB$$, $$admin$$, to_jsonb($$Outline built: {n} parts, {w} × {h} px.$$::text), $$import$$),
($$admin.ka_ir_obris_ok$$, $$hr-HR$$, $$admin$$, to_jsonb($$Obris složen: {n} dijelova, {w} × {h} px.$$::text), $$import$$),
($$admin.ka_ir_obris_fali$$, $$de-DE$$, $$admin$$, to_jsonb($$Ohne Umriss: {dijelovi}.$$::text), $$quelle$$),
($$admin.ka_ir_obris_fali$$, $$en-GB$$, $$admin$$, to_jsonb($$No outline: {dijelovi}.$$::text), $$import$$),
($$admin.ka_ir_obris_fali$$, $$hr-HR$$, $$admin$$, to_jsonb($$Bez obrisa: {dijelovi}.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
