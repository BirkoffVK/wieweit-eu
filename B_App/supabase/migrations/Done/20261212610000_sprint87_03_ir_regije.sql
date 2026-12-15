-- Sprint 87-03 (12. 12. 2026): Interrail regije u bazi (razina 2 Vožnje) – popis iz A_Doku/AC_Sprint/Sprint-87/87-01a_Interrail_popis_regija.md.
-- Regija: šifra (IR-…), područje (EU / US / CA / BR / AU), naziv po jeziku (jsonb, naše oznake jezika), dijelovi karte (ISO 3166-1 / 3166-2;
-- dio smije biti u više regija – CH), jezici igre (prvi = osnovni, ostali dodatni – kao zielgruppen.sprache + dodatni_jezici; i oni još bez
-- oznake u `jezici`), manjinski jezici (samo opis), stanovnici (mil.). Uređuje se u adminu Igre › Interrail (admin_ir_regije / admin_ir_speichern).

create table if not exists public.ir_regije (
  sifra       text primary key check (sifra ~ '^IR-[A-Z0-9-]+$'),
  podrucje    text not null check (podrucje ~ '^[A-Z]{2}$'),
  naziv       jsonb not null default '{}'::jsonb,
  dijelovi    text[] not null default '{}' check (array_to_string(dijelovi, ',') ~ '^([A-Z]{2}(-[A-Z0-9]{1,3})?(,|$))*$'),
  jezici      text[] not null default '{}' check (array_to_string(jezici, ',') ~ '^([a-z]{2,3}(,|$))*$'),
  manjinski   text[] not null default '{}',
  stanovnika  numeric,
  reihenfolge integer not null default 0,
  angelegt    timestamptz not null default now()
);
comment on table public.ir_regije is 'Sprint 87-03: Interrail regije (razina 2 Vožnje); admin Igre › Interrail';

alter table public.ir_regije enable row level security;
drop policy if exists ir_regije_lesen on public.ir_regije;
create policy ir_regije_lesen on public.ir_regije for select using (true);
grant select on public.ir_regije to anon, authenticated;

insert into public.ir_regije (sifra, podrucje, reihenfolge, stanovnika, dijelovi, jezici, manjinski, naziv) values
('IR-DACH',    'EU',  1, 102,  '{DE,AT,CH,LI}', '{de,at,chd,chf,chi}', '{rm}',
  '{"de":"DACH","en":"DACH","hr":"DACH"}'),
('IR-BENELUX', 'EU',  2, 30,   '{NL,BE,LU}', '{nl,fr,de,lb}', '{fy}',
  '{"de":"Benelux","en":"Benelux","hr":"Benelux"}'),
('IR-BRIT',    'EU',  3, 73,   '{GB,IE}', '{en}', '{ga,cy,gd}',
  '{"de":"Britische Inseln","en":"British Isles","hr":"Britanski otoci"}'),
('IR-FR',      'EU',  4, 70,   '{FR,MC,CH-GE,CH-VD,CH-NE,CH-JU,CH-FR,CH-VS}', '{fr,chf}', '{br,oc,co}',
  '{"de":"Frankreich und Monaco","en":"France and Monaco","hr":"Francuska i Monako"}'),
('IR-IBER',    'EU',  5, 59,   '{ES,PT,AD,GI}', '{es,pt,ca,en}', '{eu,gl}',
  '{"de":"Iberische Halbinsel","en":"Iberia","hr":"Iberija"}'),
('IR-APEN',    'EU',  6, 60.4, '{IT,SM,VA,MT,CH-TI}', '{it,chi,mt,en}', '{}',
  '{"de":"Apenninen und Malta","en":"Apennines and Malta","hr":"Apenini i Malta"}'),
('IR-NORD',    'EU',  7, 34,   '{SE,NO,DK,FO,FI,IS,EE,LV,LT}', '{sv,no,da,fi,is,et,lv,lt}', '{fo,se}',
  '{"de":"Norden und Baltikum","en":"Nordics and Baltics","hr":"Sjever i Baltik"}'),
('IR-V4',      'EU',  8, 63,   '{PL,CZ,SK,HU}', '{pl,cs,sk,hu}', '{}',
  '{"de":"Mitteleuropa (V4)","en":"Central Europe (V4)","hr":"Srednja Europa (V4)"}'),
('IR-EXYU',    'EU',  9, 20,   '{HR,SI,BA,RS,ME,MK,XK}', '{hr,sr,bs,sl,mk,sq}', '{}',
  '{"de":"Ex-Jugoslawien","en":"Former Yugoslavia","hr":"Ex-YU"}'),
('IR-JIE',     'EU', 10, 52,   '{RO,MD,BG,GR,CY,AL}', '{ro,bg,el,sq}', '{tr}',
  '{"de":"Südosteuropa","en":"Southeast Europe","hr":"Jugoistok"}'),
('IR-ISTOK',   'EU', 11, 52,   '{UA,GE,AM,AZ}', '{uk,ka,hy,az}', '{}',
  '{"de":"Osten und Kaukasus","en":"East and Caucasus","hr":"Istok i Kavkaz"}'),
('IR-TR',      'EU', 12, 85,   '{TR}', '{tr}', '{ku}',
  '{"de":"Türkei","en":"Türkiye","hr":"Turska"}'),
('IR-US-NE',   'US', 13, 57,   '{US-CT,US-ME,US-MA,US-NH,US-RI,US-VT,US-NJ,US-NY,US-PA}', '{us}', '{es}',
  '{"de":"USA - Nordosten","en":"US - Northeast","hr":"SAD - Sjeveroistok"}'),
('IR-US-MW',   'US', 14, 69,   '{US-IL,US-IN,US-MI,US-OH,US-WI,US-IA,US-KS,US-MN,US-MO,US-NE,US-ND,US-SD}', '{us}', '{}',
  '{"de":"USA - Mittlerer Westen","en":"US - Midwest","hr":"SAD - Srednji zapad"}'),
('IR-US-SE',   'US', 15, 87,   '{US-DE,US-DC,US-FL,US-GA,US-MD,US-NC,US-SC,US-VA,US-WV,US-AL,US-KY,US-MS,US-TN}', '{us,es}', '{}',
  '{"de":"USA - Südosten","en":"US - Southeast","hr":"SAD - Jugoistok"}'),
('IR-US-SC',   'US', 16, 42,   '{US-TX,US-LA,US-OK,US-AR}', '{us,es}', '{fr}',
  '{"de":"USA - Texas und Süden","en":"US - Texas and South Central","hr":"SAD - Teksas i jug-sredina"}'),
('IR-US-MT',   'US', 17, 26,   '{US-AZ,US-CO,US-ID,US-MT,US-NV,US-NM,US-UT,US-WY}', '{us,es}', '{}',
  '{"de":"USA - Bergstaaten","en":"US - Mountain West","hr":"SAD - Planinski zapad"}'),
('IR-US-PAC',  'US', 18, 54,   '{US-CA,US-OR,US-WA,US-AK,US-HI}', '{us,es}', '{}',
  '{"de":"USA - Pazifik","en":"US - Pacific","hr":"SAD - Pacifik"}'),
('IR-CA-E',    'CA', 19, 11.5, '{CA-QC,CA-NB,CA-NS,CA-PE,CA-NL}', '{caf,cae}', '{}',
  '{"de":"Ostkanada","en":"Eastern Canada","hr":"Istočna Kanada"}'),
('IR-CA-ON',   'CA', 20, 16,   '{CA-ON}', '{cae}', '{caf}',
  '{"de":"Ontario","en":"Ontario","hr":"Ontario"}'),
('IR-CA-W',    'CA', 21, 13,   '{CA-MB,CA-SK,CA-AB,CA-BC,CA-YT,CA-NT,CA-NU}', '{cae}', '{caf,iu}',
  '{"de":"Westkanada und Norden","en":"Western and Northern Canada","hr":"Zapadna i sjeverna Kanada"}'),
('IR-BR-SE',   'BR', 22, 85,   '{BR-SP,BR-RJ,BR-MG,BR-ES}', '{br}', '{}',
  '{"de":"Brasilien - Südosten","en":"Brazil - Southeast","hr":"Brazil - Jugoistok"}'),
('IR-BR-NE',   'BR', 23, 55,   '{BR-MA,BR-PI,BR-CE,BR-RN,BR-PB,BR-PE,BR-AL,BR-SE,BR-BA}', '{br}', '{}',
  '{"de":"Brasilien - Nordosten","en":"Brazil - Northeast","hr":"Brazil - Sjeveroistok"}'),
('IR-BR-S',    'BR', 24, 30,   '{BR-PR,BR-SC,BR-RS}', '{br}', '{}',
  '{"de":"Brasilien - Süden","en":"Brazil - South","hr":"Brazil - Jug"}'),
('IR-BR-NCO',  'BR', 25, 33,   '{BR-AC,BR-AP,BR-AM,BR-PA,BR-RO,BR-RR,BR-TO,BR-GO,BR-MT,BR-MS,BR-DF}', '{br}', '{}',
  '{"de":"Brasilien - Norden und Mittelwesten","en":"Brazil - North and Centre-West","hr":"Brazil - Sjever i Središnji zapad"}'),
('IR-AU-E',    'AU', 26, 15,   '{AU-NSW,AU-ACT,AU-QLD}', '{au}', '{}',
  '{"de":"Australien - Osten","en":"Australia - East","hr":"Australija - Istok"}'),
('IR-AU-SW',   'AU', 27, 12,   '{AU-VIC,AU-SA,AU-TAS,AU-WA,AU-NT}', '{au}', '{}',
  '{"de":"Australien - Süden und Westen","en":"Australia - South and West","hr":"Australija - Jug i zapad"}')
on conflict (sifra) do nothing;

-- admin: popis regija sa stanjem (dijelovi: karta / obris; jezici: oznaka postoji; igre na kartama zemalja regije; pitanja ir:<šifra>)
create or replace function public.admin_ir_regije()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'sifra', r.sifra, 'podrucje', r.podrucje, 'naziv', r.naziv, 'stanovnika', r.stanovnika, 'reihenfolge', r.reihenfolge,
             'manjinski', to_jsonb(r.manjinski),
             'dijelovi', (select coalesce(jsonb_agg(jsonb_build_object(
                                   'kod', d,
                                   'karta', exists (select 1 from public.karte k where k.kod = d),
                                   'obris', exists (select 1 from public.obrisi_zemalja o where o.land = d)) order by n), '[]'::jsonb)
                            from unnest(r.dijelovi) with ordinality as x(d, n)),
             'jezici', (select coalesce(jsonb_agg(jsonb_build_object('kod', j, 'postoji', exists (select 1 from public.jezici z where z.kod = j)) order by n), '[]'::jsonb)
                          from unnest(r.jezici) with ordinality as x(j, n)),
             'igre', (select coalesce(jsonb_agg(i.kod order by i.reihenfolge, i.kod), '[]'::jsonb)
                        from public.igre i where i.karta = any (r.dijelovi)),
             'pitanja', (select count(*) from public.katalog_fragen f where f.razina = 'ir:' || r.sifra))
           order by r.reihenfolge, r.sifra)
      from public.ir_regije r), '[]'::jsonb);
end;
$function$;
revoke all on function public.admin_ir_regije() from public;
grant execute on function public.admin_ir_regije() to authenticated;

-- admin: nova regija ili izmjena (p: naziv, podrucje, dijelovi, jezici, manjinski, stanovnika, reihenfolge)
create or replace function public.admin_ir_speichern(p_sifra text, p jsonb)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v text := upper(btrim(p_sifra));
  v_arr text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v !~ '^IR-[A-Z0-9-]+$' then raise exception 'ir:sifra'; end if;
  insert into public.ir_regije (sifra, podrucje) values (v, coalesce(nullif(upper(btrim(p ->> 'podrucje')), ''), 'EU')) on conflict (sifra) do nothing;
  update public.ir_regije set
    podrucje    = coalesce(nullif(upper(btrim(p ->> 'podrucje')), ''), podrucje),
    naziv       = case when p ? 'naziv' then coalesce((select jsonb_object_agg(k, btrim(w)) from jsonb_each_text(p -> 'naziv') x(k, w) where btrim(w) <> ''), '{}'::jsonb) else naziv end,
    dijelovi    = case when p ? 'dijelovi' then array(select upper(btrim(x)) from jsonb_array_elements_text(p -> 'dijelovi') x where btrim(x) <> '') else dijelovi end,
    jezici      = case when p ? 'jezici' then array(select lower(btrim(x)) from jsonb_array_elements_text(p -> 'jezici') x where btrim(x) <> '') else jezici end,
    manjinski   = case when p ? 'manjinski' then array(select lower(btrim(x)) from jsonb_array_elements_text(p -> 'manjinski') x where btrim(x) <> '') else manjinski end,
    stanovnika  = case when p ? 'stanovnika' then nullif(p ->> 'stanovnika', '')::numeric else stanovnika end,
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where sifra = v;
  perform public.admin_protokoll_schreiben('ir_regija', null, v, p);
  return (select to_jsonb(r) from public.ir_regije r where r.sifra = v);
exception when check_violation then
  raise exception 'ir:unos';
end;
$function$;
revoke all on function public.admin_ir_speichern(text, jsonb) from public;
grant execute on function public.admin_ir_speichern(text, jsonb) to authenticated;

-- Editor › Katalog: IR regije među ponuđenim razinama
create or replace function public.admin_ed_optionen()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zielgruppen', coalesce((select jsonb_agg(jsonb_build_object('id', z.id, 'name', z.name, 'sprache', z.sprache, 'gebiet', z.gebiet,
                                 'fragen', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id),
                                 'izdanja', coalesce((select jsonb_agg(jsonb_build_object('edition', x.edition, 'fragen', x.n) order by x.edition)
                                                        from (select f.edition, count(*) n from public.katalog_fragen f where f.zielgruppe = z.id group by f.edition) x), '[]'::jsonb))
                               order by z.sortierung, z.id) from public.zielgruppen z), '[]'::jsonb),
    'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition) from public.katalog_editionen e), '[]'::jsonb),
    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('kod', g.kod) order by g.kod) from public.inhalt_gruppen g where g.ober is null), '[]'::jsonb),
    'namen', coalesce((select jsonb_object_agg(x.zielgruppe, x.m) from (select n.zielgruppe, jsonb_object_agg(n.kod, n.name) as m
                                                                         from public.gruppen_namen n group by n.zielgruppe) x), '{}'::jsonb),
    'razine', coalesce((select jsonb_agg(r order by s, r) from (
                          select 'zajednicko' as r, 0 as s
                          union select 'ir:' || i.sifra, 1 from public.ir_regije i
                          union select 'nac:' || z.gebiet, 2 from public.zielgruppen z where z.gebiet ~ '^[A-Z]{2}$'
                          union select f.razina, case when f.razina like 'ir:%' then 1 else 2 end from public.katalog_fragen f
                           where f.razina is not null and f.razina <> 'zajednicko') x), '[]'::jsonb));
end;
$function$;

-- spremanje pitanja: IR razina samo za postojeću regiju
create or replace function public.admin_ed_frage_speichern(p_zielgruppe text, p_edition text, p_code text, p_frage text, p_grenzen text,
                                                           p_geltung text, p_art text, p_freigabe boolean, p_razina text default null)
 returns void
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_sp text;
  v_alt jsonb;
  v_razina text := nullif(trim(p_razina), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if coalesce(trim(p_frage), '') = '' then raise exception 'editor:frage_leer'; end if;
  if v_razina is not null and (v_razina !~ '^(zajednicko|ir:IR-[A-Z0-9-]+|nac:[A-Z]{2})$'
     or (v_razina like 'ir:%' and not exists (select 1 from public.ir_regije r where 'ir:' || r.sifra = v_razina))) then
    raise exception 'editor:razina';
  end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select jsonb_build_object('frage', ft.frage, 'grenzen', ft.grenzen, 'geltung', f.geltung, 'art', f.antworten_art, 'freigabe', f.freigabe,
                            'razina', f.razina)
    into v_alt
    from public.katalog_fragen f
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v_alt is null then raise exception 'editor:nicht_gefunden'; end if;
  update public.katalog_fragen
     set geltung = nullif(trim(p_geltung), ''), antworten_art = nullif(trim(p_art), ''), freigabe = coalesce(p_freigabe, freigabe),
         razina = coalesce(v_razina, razina), version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code;
  insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
  values (p_edition, p_zielgruppe, p_code, v_sp, trim(p_frage), nullif(trim(p_grenzen), ''), 'editor', 1, 'neu', now())
  on conflict (edition, zielgruppe, code, sprache) do update
     set frage = excluded.frage, grenzen = excluded.grenzen, version = public.katalog_fragen_text.version + 1, geaendert = now();
  perform public.admin_protokoll_schreiben('ed_frage', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('frage', p_frage, 'grenzen', p_grenzen, 'geltung', p_geltung, 'art', p_art,
                                                                     'freigabe', p_freigabe, 'razina', v_razina)));
end;
$function$;

-- tekstovi admina
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$admin.ir_tab$$, $$de-DE$$, $$admin$$, to_jsonb($$Interrail$$::text), $$quelle$$),
($$admin.ir_tab$$, $$en-GB$$, $$admin$$, to_jsonb($$Interrail$$::text), $$import$$),
($$admin.ir_tab$$, $$hr-HR$$, $$admin$$, to_jsonb($$Interrail$$::text), $$import$$),
($$admin.ir_titel$$, $$de-DE$$, $$admin$$, to_jsonb($$Interrail-Regionen ({n})$$::text), $$quelle$$),
($$admin.ir_titel$$, $$en-GB$$, $$admin$$, to_jsonb($$Interrail regions ({n})$$::text), $$import$$),
($$admin.ir_titel$$, $$hr-HR$$, $$admin$$, to_jsonb($$Interrail regije ({n})$$::text), $$import$$),
($$admin.ir_tipp$$, $$de-DE$$, $$admin$$, to_jsonb($$Ebene 2 der Fahrt: Ländergruppe oder Teil eines großen Landes. Jede Region bekommt eigene Karte, eigenes Spiel und eigene Fragen.$$::text), $$quelle$$),
($$admin.ir_tipp$$, $$en-GB$$, $$admin$$, to_jsonb($$Level 2 of the drive: a group of countries or part of a large country. Each region gets its own map, game and questions.$$::text), $$import$$),
($$admin.ir_tipp$$, $$hr-HR$$, $$admin$$, to_jsonb($$Razina 2 vožnje: skupina država ili dio velike zemlje. Svaka regija dobiva svoju kartu, igru i pitanja.$$::text), $$import$$),
($$admin.ir_legende$$, $$de-DE$$, $$admin$$, to_jsonb($$Kartenteile: fett = Karte vorhanden, rot = kein Umriss. Sprachen: erste = Grundsprache, rot = noch ohne Kürzel.$$::text), $$quelle$$),
($$admin.ir_legende$$, $$en-GB$$, $$admin$$, to_jsonb($$Map parts: bold = map exists, red = no outline. Languages: first = base language, red = no code yet.$$::text), $$import$$),
($$admin.ir_legende$$, $$hr-HR$$, $$admin$$, to_jsonb($$Dijelovi karte: podebljano = karta postoji, crveno = nema obrisa. Jezici: prvi = osnovni, crveno = još bez oznake.$$::text), $$import$$),
($$admin.ir_f_sifra$$, $$de-DE$$, $$admin$$, to_jsonb($$Kürzel$$::text), $$quelle$$),
($$admin.ir_f_sifra$$, $$en-GB$$, $$admin$$, to_jsonb($$Code$$::text), $$import$$),
($$admin.ir_f_sifra$$, $$hr-HR$$, $$admin$$, to_jsonb($$Šifra$$::text), $$import$$),
($$admin.ir_f_naziv$$, $$de-DE$$, $$admin$$, to_jsonb($$Name$$::text), $$quelle$$),
($$admin.ir_f_naziv$$, $$en-GB$$, $$admin$$, to_jsonb($$Name$$::text), $$import$$),
($$admin.ir_f_naziv$$, $$hr-HR$$, $$admin$$, to_jsonb($$Naziv$$::text), $$import$$),
($$admin.ir_f_podrucje$$, $$de-DE$$, $$admin$$, to_jsonb($$Gebiet$$::text), $$quelle$$),
($$admin.ir_f_podrucje$$, $$en-GB$$, $$admin$$, to_jsonb($$Area$$::text), $$import$$),
($$admin.ir_f_podrucje$$, $$hr-HR$$, $$admin$$, to_jsonb($$Područje$$::text), $$import$$),
($$admin.ir_f_dijelovi$$, $$de-DE$$, $$admin$$, to_jsonb($$Kartenteile$$::text), $$quelle$$),
($$admin.ir_f_dijelovi$$, $$en-GB$$, $$admin$$, to_jsonb($$Map parts$$::text), $$import$$),
($$admin.ir_f_dijelovi$$, $$hr-HR$$, $$admin$$, to_jsonb($$Dijelovi karte$$::text), $$import$$),
($$admin.ir_f_jezici$$, $$de-DE$$, $$admin$$, to_jsonb($$Sprachen$$::text), $$quelle$$),
($$admin.ir_f_jezici$$, $$en-GB$$, $$admin$$, to_jsonb($$Languages$$::text), $$import$$),
($$admin.ir_f_jezici$$, $$hr-HR$$, $$admin$$, to_jsonb($$Jezici$$::text), $$import$$),
($$admin.ir_f_manjinski$$, $$de-DE$$, $$admin$$, to_jsonb($$Minderheitensprachen$$::text), $$quelle$$),
($$admin.ir_f_manjinski$$, $$en-GB$$, $$admin$$, to_jsonb($$Minority languages$$::text), $$import$$),
($$admin.ir_f_manjinski$$, $$hr-HR$$, $$admin$$, to_jsonb($$Manjinski jezici$$::text), $$import$$),
($$admin.ir_f_stan$$, $$de-DE$$, $$admin$$, to_jsonb($$Einw. (Mio.)$$::text), $$quelle$$),
($$admin.ir_f_stan$$, $$en-GB$$, $$admin$$, to_jsonb($$Pop. (m)$$::text), $$import$$),
($$admin.ir_f_stan$$, $$hr-HR$$, $$admin$$, to_jsonb($$Stan. (mil.)$$::text), $$import$$),
($$admin.ir_f_igre$$, $$de-DE$$, $$admin$$, to_jsonb($$Spiele$$::text), $$quelle$$),
($$admin.ir_f_igre$$, $$en-GB$$, $$admin$$, to_jsonb($$Games$$::text), $$import$$),
($$admin.ir_f_igre$$, $$hr-HR$$, $$admin$$, to_jsonb($$Igre$$::text), $$import$$),
($$admin.ir_f_pitanja$$, $$de-DE$$, $$admin$$, to_jsonb($$Fragen$$::text), $$quelle$$),
($$admin.ir_f_pitanja$$, $$en-GB$$, $$admin$$, to_jsonb($$Questions$$::text), $$import$$),
($$admin.ir_f_pitanja$$, $$hr-HR$$, $$admin$$, to_jsonb($$Pitanja$$::text), $$import$$),
($$admin.ir_dijelovi_h$$, $$de-DE$$, $$admin$$, to_jsonb($$ISO 3166-1 (DE) oder 3166-2 (CH-GE), mit Komma getrennt$$::text), $$quelle$$),
($$admin.ir_dijelovi_h$$, $$en-GB$$, $$admin$$, to_jsonb($$ISO 3166-1 (DE) or 3166-2 (CH-GE), comma-separated$$::text), $$import$$),
($$admin.ir_dijelovi_h$$, $$hr-HR$$, $$admin$$, to_jsonb($$ISO 3166-1 (DE) ili 3166-2 (CH-GE), odvojeno zarezom$$::text), $$import$$),
($$admin.ir_jezici_h$$, $$de-DE$$, $$admin$$, to_jsonb($$unsere Kürzel, erstes = Grundsprache$$::text), $$quelle$$),
($$admin.ir_jezici_h$$, $$en-GB$$, $$admin$$, to_jsonb($$our codes, first = base language$$::text), $$import$$),
($$admin.ir_jezici_h$$, $$hr-HR$$, $$admin$$, to_jsonb($$naše oznake, prva = osnovni jezik$$::text), $$import$$),
($$admin.ir_neu$$, $$de-DE$$, $$admin$$, to_jsonb($$Neue Region$$::text), $$quelle$$),
($$admin.ir_neu$$, $$en-GB$$, $$admin$$, to_jsonb($$New region$$::text), $$import$$),
($$admin.ir_neu$$, $$hr-HR$$, $$admin$$, to_jsonb($$Nova regija$$::text), $$import$$),
($$admin.ir_gespeichert$$, $$de-DE$$, $$admin$$, to_jsonb($$Region {kod} gespeichert.$$::text), $$quelle$$),
($$admin.ir_gespeichert$$, $$en-GB$$, $$admin$$, to_jsonb($$Region {kod} saved.$$::text), $$import$$),
($$admin.ir_gespeichert$$, $$hr-HR$$, $$admin$$, to_jsonb($$Regija {kod} spremljena.$$::text), $$import$$),
($$admin.ir_fehler_unos$$, $$de-DE$$, $$admin$$, to_jsonb($$Kürzel, Kartenteile oder Sprachen ungültig.$$::text), $$quelle$$),
($$admin.ir_fehler_unos$$, $$en-GB$$, $$admin$$, to_jsonb($$Code, map parts or languages invalid.$$::text), $$import$$),
($$admin.ir_fehler_unos$$, $$hr-HR$$, $$admin$$, to_jsonb($$Šifra, dijelovi karte ili jezici nisu ispravni.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
