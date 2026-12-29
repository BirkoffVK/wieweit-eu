-- 109-08 C1, C2 (Kresimir 28. 12. 2026): svaka zemlja ima zajedničku, jednu Interrail i svoju igru.
-- Novi Zeland → IR Australija, Kuba → IR Meksiko i Srednja Amerika, Island → Nordic (već ima); zajednička: Island → Europe, Kuba → KO-SA.
-- dijelovi ostaju popis zemalja NA KARTI (obrisi, boje, izrada pitanja); tko igra igru, a nije na karti, piše se posebno.
begin;
alter table public.ir_regije
  add column if not exists igraci_plus text[] not null default '{}',
  add column if not exists igraci_bez  text[] not null default '{}';
comment on column public.ir_regije.igraci_plus is '109-08: zemlje čiji igrači dobivaju ovu igru iako nisu na karti (ISO)';
comment on column public.ir_regije.igraci_bez  is '109-08: zemlje na karti čiji igrači ovu igru ne dobivaju (ISO)';

update public.ir_regije set igraci_plus = '{NZ}' where sifra = 'IR-AU';
update public.ir_regije set igraci_plus = '{CU}' where sifra = 'IR-MXCA';
update public.ir_regije set igraci_bez  = '{CU}' where sifra = 'IR-KARIB';
update public.ir_regije set igraci_plus = '{IS}' where sifra = 'KO-EU';
update public.ir_regije set igraci_plus = '{CU}' where sifra = 'KO-SA';

create or replace function public.igra_zemlje(p_karta text)
 returns text[] language sql stable security definer set search_path to ''
as $function$
  select coalesce(array_agg(distinct z order by z), '{}'::text[])
    from (select unnest(public.karta_laender(p_karta)) z
          union select unnest(r.igraci_plus) from public.ir_regije r where r.sifra = p_karta) x
   where not exists (select 1 from public.ir_regije r where r.sifra = p_karta and x.z = any (r.igraci_bez));
$function$;
revoke all on function public.igra_zemlje(text) from public, anon, authenticated;

create or replace function public.igre_liste()
 returns jsonb language sql stable security definer set search_path to ''
as $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt',
           'pfad', '/' || lower(coalesce(i.zemlja, k.kod)) || case when i.razina = 'ko' and k.kod not like 'KO-%' then '-zaj' else '' end || '/', 'einstieg', i.einstieg,
           -- 23. 12. 2026: start = prvi dan rasporeda (prije prazno)
           'start', coalesce((select min(od.game_date)::text from public.daily_offers od where od.igra = i.kod), ''),
           'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', coalesce(i.zemlja, k.kod),
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina, 'znak', i.znak,
           -- 109-08: zemlje čiji igrači dobivaju igru (karta + igraci_plus − igraci_bez)
           'laender', case when i.razina = 'ir' or k.kod like 'KO-%' then to_jsonb(public.igra_zemlje(k.kod)) end,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

-- nova verzija popisa igara, da je Worker i igra preuzmu
update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'igre';
commit;
