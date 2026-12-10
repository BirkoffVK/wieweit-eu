-- Sprint 74-09 (9. 12. 2026, Kresimir: „svaka grupa i podgrupa mora imati prijevod za ciljani jezik; nikada se ne uzima master …
-- šifre i njihovu jedinstvenost zadržati, prijevodi i pitanja su lokalizirani; sve je uvijek razdvojeno po hr-HR, de-DE …“):
-- grupe (24 + 144) = JEDAN popis šifri za Vožnju i Duel i sva izdanja (inhalt_gruppen); naziv po CILJNOJ SKUPINI (gruppen_namen).
-- Bez zamjene: skupina bez naziva = rupa (admin pokazuje „nedostaje“), nikad njemački. katalog_gruppen ostaje (izdanje, područje) za
-- postojeće funkcije; nazive čitati iz gruppen_namen.
begin;

create table if not exists public.inhalt_gruppen (
  kod     text primary key,
  ober    text references public.inhalt_gruppen (kod),
  bereich text
);
insert into public.inhalt_gruppen (kod, ober, bereich)
select kod, null, bereich from public.katalog_gruppen where edition = '02' and ober is null
on conflict (kod) do nothing;
insert into public.inhalt_gruppen (kod, ober, bereich)
select kod, ober, bereich from public.katalog_gruppen where edition = '02' and ober is not null
on conflict (kod) do nothing;
alter table public.inhalt_gruppen enable row level security;
drop policy if exists inhalt_gruppen_lesen on public.inhalt_gruppen;
create policy inhalt_gruppen_lesen on public.inhalt_gruppen for select to anon, authenticated using (true);
grant select on public.inhalt_gruppen to anon, authenticated;

create table if not exists public.gruppen_namen (
  zielgruppe text not null references public.zielgruppen (id) on update cascade,
  kod        text not null references public.inhalt_gruppen (kod),
  name       text not null check (btrim(name) <> ''),
  qa         text not null default 'ki',
  geaendert  timestamptz not null default now(),
  primary key (zielgruppe, kod)
);
alter table public.gruppen_namen enable row level security;
drop policy if exists gruppen_namen_lesen on public.gruppen_namen;
create policy gruppen_namen_lesen on public.gruppen_namen for select to anon, authenticated using (true);
grant select on public.gruppen_namen to anon, authenticated;

-- de-DE: dosadašnji nazivi (izvorni sadržaj); hr-HR: lokalizirani (Claude 9. 12. 2026 – grupa 01 = hrvatski gradovi i regije, ostalo prema sadržaju)
insert into public.gruppen_namen (zielgruppe, kod, name, qa)
select 'de-DE', kod, name, 'quelle' from public.katalog_gruppen where edition = '02'
on conflict (zielgruppe, kod) do nothing;
insert into public.gruppen_namen (zielgruppe, kod, name, qa)
select 'hr-HR', v.kod, v.name, 'ki' from (values
  ('01', 'Hrvatski gradovi i regije'),
  ('01.01', 'Gradovi na rijekama'),
  ('01.02', 'Veliki gradovi i županije'),
  ('01.03', 'Gradovi s posebnim imenima'),
  ('01.04', 'Regije i krajevi'),
  ('01.05', 'Toplice i turistička mjesta'),
  ('01.06', 'Gradska područja i aglomeracije'),
  ('02', 'Austrija, Švicarska i Europa'),
  ('02.01', 'Austrija: gradovi i savezne zemlje'),
  ('02.02', 'Švicarska: kantoni i gradovi'),
  ('02.03', 'Europske prijestolnice'),
  ('02.04', 'Sredozemlje i otoci za odmor'),
  ('02.05', 'Rijeke i planine Europe'),
  ('02.06', 'Susjedne zemlje i pogranične regije'),
  ('03', 'Promet, željeznica i autoceste'),
  ('03.01', 'Autoceste i dionice'),
  ('03.02', 'Deutsche Bahn i mreža ICE'),
  ('03.03', 'Registarske oznake vozila'),
  ('03.04', 'Zračne luke i zrakoplovstvo'),
  ('03.05', 'Javni gradski prijevoz'),
  ('03.06', 'Brodarstvo, luke i mostovi'),
  ('04', 'Priroda, planine i vode'),
  ('04.01', 'Jezera u Njemačkoj, Austriji i Švicarskoj'),
  ('04.02', 'Planinski vrhovi i Alpe'),
  ('04.03', 'Otoci Sjevernog i Baltičkog mora'),
  ('04.04', 'Sredogorja i šume'),
  ('04.05', 'Nacionalni parkovi i zaštićena područja'),
  ('04.06', 'Rijeke i kanali u Njemačkoj'),
  ('05', 'Putovanja i odmor'),
  ('05.01', 'Kofer i popis za pakiranje'),
  ('05.02', 'Omiljene zemlje za odmor'),
  ('05.03', 'Kampiranje i boravak u prirodi'),
  ('05.04', 'Znamenitosti Europe'),
  ('05.05', 'Plaža, more i bazen'),
  ('05.06', 'Hotel, smještaj i let'),
  ('06', 'Majstori, alat i gradilište'),
  ('06.01', 'Ručni alat u kutiji'),
  ('06.02', 'Električni alat i strojevi'),
  ('06.03', 'Građevinski materijal i sirovine'),
  ('06.04', 'Vijci, tiple i sitni dijelovi'),
  ('06.05', 'Gradilište i grube građevinske radnje'),
  ('06.06', 'Uređenje, boja i podovi'),
  ('07', 'Zanimanja i svijet rada'),
  ('07.01', 'Zanimanja na gradilištu'),
  ('07.02', 'Medicina, njega i bolnica'),
  ('07.03', 'Tradicionalni obrti'),
  ('07.04', 'Odore i javna služba'),
  ('07.05', 'Ured, financije i upravljanje'),
  ('07.06', 'IT, mediji i kreativna zanimanja'),
  ('08', 'Kućanstvo, kuhinja i vrt'),
  ('08.01', 'Električni kuhinjski aparati'),
  ('08.02', 'Posuđe i kuhinjska pomagala'),
  ('08.03', 'Vrtni alat i rad u vrtu'),
  ('08.04', 'Namještaj i uređenje doma'),
  ('08.05', 'Čišćenje, pranje i red'),
  ('08.06', 'Začini i smočnica'),
  ('09', 'Hrana, piće i supermarket'),
  ('09.01', 'Pekarnica i vrste kruha'),
  ('09.02', 'Sir, suhomesnato i delikatese'),
  ('09.03', 'Njemačka i austrijska kuhinja'),
  ('09.04', 'Voće, povrće i salata'),
  ('09.05', 'Pića, kava i pivnica'),
  ('09.06', 'Slatkiši, kolači i grickalice'),
  ('10', 'Automobil, tehnika i garaža'),
  ('10.01', 'Unutrašnjost i kokpit'),
  ('10.02', 'Automobilske marke i modeli'),
  ('10.03', 'Motor, podvozje i gume'),
  ('10.04', 'Prtljažnik, garaža i kvar'),
  ('10.05', 'Kabeli, utikači i priključci'),
  ('10.06', 'Kućna elektronika i uređaji'),
  ('11', 'Zdravlje, tijelo i ljekarna'),
  ('11.01', 'Kućna ljekarna i prva pomoć'),
  ('11.02', 'Organi i anatomija'),
  ('11.03', 'Liječnici specijalisti i medicina'),
  ('11.04', 'Ljekovito bilje i kućni lijekovi'),
  ('11.05', 'Sportske ozljede i simptomi'),
  ('11.06', 'Higijena i njega tijela'),
  ('12', 'Odjeća, moda i modni dodaci'),
  ('12.01', 'Zimska odjeća i zaštita od hladnoće'),
  ('12.02', 'Ljetna odjeća i slobodno vrijeme'),
  ('12.03', 'Vrste cipela i čizme'),
  ('12.04', 'Tkanine i materijali'),
  ('12.05', 'Nakit, torbe i modni dodaci'),
  ('12.06', 'Pokrivala za glavu i radna odjeća'),
  ('13', 'Televizija, serije i kino'),
  ('13.01', 'Gradovi iz serije Tatort i krimići'),
  ('13.02', 'Bajke i dječji klasici'),
  ('13.03', 'Njemačke TV emisije i kvizovi'),
  ('13.04', 'Filmski žanrovi i kino'),
  ('13.05', 'Slavni redatelji i zvijezde'),
  ('13.06', 'Serije i kultni formati'),
  ('14', 'Glazba i festivali'),
  ('14.01', 'Njemačkojezični bendovi i zvijezde'),
  ('14.02', 'Orkestralni instrumenti i instrumenti benda'),
  ('14.03', 'Glazbeni pravci i žanrovi'),
  ('14.04', 'Festivali i koncerti'),
  ('14.05', 'Klasični skladatelji'),
  ('14.06', 'Svjetske glazbene legende'),
  ('15', 'Djetinjstvo, škola i igre'),
  ('15.01', 'Školski predmeti i nastava'),
  ('15.02', 'Školska torba i pernica'),
  ('15.03', 'Društvene igre i igre s kartama'),
  ('15.04', 'Klasične igračke'),
  ('15.05', 'Užina i školsko dvorište'),
  ('15.06', 'Uspomene iz djetinjstva (70-e – 2000-e)'),
  ('16', 'Digitalno, internet i igre'),
  ('16.01', 'Aplikacije i alati za mobitel'),
  ('16.02', 'Društvene mreže i aplikacije za poruke'),
  ('16.03', 'Videoigre i konzole'),
  ('16.04', 'Računala, hardver i web'),
  ('16.05', 'Usluge streaminga i platforme'),
  ('16.06', 'Informatička sigurnost i tehnika u svakodnevici'),
  ('17', 'Tradicije, blagdani i godišnja doba'),
  ('17.01', 'Božićni sajam i advent'),
  ('17.02', 'Pučke svečanosti i karneval'),
  ('17.03', 'Uskrs i proljetni običaji'),
  ('17.04', 'Državni praznici (Njemačka, Austrija, Švicarska)'),
  ('17.05', 'Doček Nove godine, vjenčanje i rođendan'),
  ('17.06', 'Jesen, dani žetve i običaji'),
  ('18', 'Nogomet i Bundesliga'),
  ('18.01', 'Klubovi 1. Bundeslige'),
  ('18.02', 'Klubovi 2. i 3. lige'),
  ('18.03', 'Njemački nogometni stadioni'),
  ('18.04', 'Svjetski prvaci i reprezentacije'),
  ('18.05', 'Njemačke nogometne legende'),
  ('18.06', 'Nogometna pravila i taktika'),
  ('19', 'Sportovi i Olimpijske igre'),
  ('19.01', 'Ljetni olimpijski sportovi'),
  ('19.02', 'Klasični zimski sportovi'),
  ('19.03', 'Sportski rekviziti i oprema'),
  ('19.04', 'Atletika i plivanje'),
  ('19.05', 'Sportovi s loptom u svijetu'),
  ('19.06', 'Moto sport, biciklizam i tenis'),
  ('20', 'Životinje i kućni ljubimci'),
  ('20.01', 'Domaće divlje životinje'),
  ('20.02', 'Omiljene pasmine pasa'),
  ('20.03', 'Domaće vrste ptica'),
  ('20.04', 'Životinje iz zoološkog vrta i egzotične životinje'),
  ('20.05', 'Kukci, kornjaši i pauci'),
  ('20.06', 'Kućni ljubimci i domaće životinje'),
  ('21', 'Biljke, drveće i šuma'),
  ('21.01', 'Vrste drveća u šumi'),
  ('21.02', 'Vrtno i livadno cvijeće'),
  ('21.03', 'Gljive u šumi'),
  ('21.04', 'Sobne biljke i balkon'),
  ('21.05', 'Žitarice i kuhinjsko bilje'),
  ('21.06', 'Bobičasto voće, orašasti plodovi i grmlje'),
  ('22', 'Znanost, kemija i svemir'),
  ('22.01', 'Kemijski elementi'),
  ('22.02', 'Planeti i svemir'),
  ('22.03', 'Mjerne jedinice i fizika'),
  ('22.04', 'Izumi i povijest tehnike'),
  ('22.05', 'Vrijeme i prirodne pojave'),
  ('22.06', 'Matematika i geometrija'),
  ('23', 'Povijest i politika'),
  ('23.01', 'Njemački kancelari i predsjednici'),
  ('23.02', 'Povijesna razdoblja'),
  ('23.03', 'Savezna ministarstva i uredi'),
  ('23.04', 'Povijesne osobe'),
  ('23.05', 'Antičke civilizacije'),
  ('23.06', 'Njemačka povijest nakon 1945.'),
  ('24', 'Jezik, izreke i knjige'),
  ('24.01', 'Njemačkojezični pisci'),
  ('24.02', 'Njemački dijalekti i regije'),
  ('24.03', 'Književni rodovi i knjige'),
  ('24.04', 'Gramatika i interpunkcija'),
  ('24.05', 'Jezici Europe'),
  ('24.06', 'Izreke i poslovice')
) as v(kod, name)
on conflict (zielgruppe, kod) do nothing;

-- admin: svi kodovi s nazivom za skupinu (null = nedostaje)
create or replace function public.admin_gruppen_namen(p_zielgruppe text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('kod', g.kod, 'ober', g.ober, 'bereich', g.bereich, 'name', n.name, 'qa', n.qa) order by g.kod)
      from public.inhalt_gruppen g
      left join public.gruppen_namen n on n.kod = g.kod and n.zielgruppe = p_zielgruppe), '[]'::jsonb);
end;
$$;

create or replace function public.admin_gruppe_name_setzen(p_zielgruppe text, p_kod text, p_name text)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if coalesce(btrim(p_name), '') = '' then raise exception 'gruppe:leer'; end if;
  select name into v_alt from public.gruppen_namen where zielgruppe = p_zielgruppe and kod = p_kod;
  insert into public.gruppen_namen as n (zielgruppe, kod, name, qa, geaendert)
  values (p_zielgruppe, p_kod, btrim(p_name), 'mensch', now())
  on conflict (zielgruppe, kod) do update set name = excluded.name, qa = 'mensch', geaendert = now();
  perform public.admin_protokoll_schreiben('gruppe_name', null, p_zielgruppe || ' ' || p_kod, jsonb_build_object('alt', v_alt, 'neu', btrim(p_name)));
end;
$$;

-- Editor: nazivi grupa po skupini (namen: {skupina: {kod: naziv}}); gruppen ostaje popis glavnih šifri
create or replace function public.admin_ed_optionen()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zielgruppen', coalesce((select jsonb_agg(jsonb_build_object('id', z.id, 'name', z.name, 'sprache', z.sprache,
                                 'fragen', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id),
                                 'izdanja', coalesce((select jsonb_agg(jsonb_build_object('edition', x.edition, 'fragen', x.n) order by x.edition)
                                                        from (select f.edition, count(*) n from public.katalog_fragen f where f.zielgruppe = z.id group by f.edition) x), '[]'::jsonb))
                               order by z.sortierung, z.id) from public.zielgruppen z), '[]'::jsonb),
    'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition) from public.katalog_editionen e), '[]'::jsonb),
    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('kod', g.kod) order by g.kod) from public.inhalt_gruppen g where g.ober is null), '[]'::jsonb),
    'namen', coalesce((select jsonb_object_agg(x.zielgruppe, x.m) from (select n.zielgruppe, jsonb_object_agg(n.kod, n.name) as m
                                                                         from public.gruppen_namen n group by n.zielgruppe) x), '{}'::jsonb));
end;
$$;

revoke all on function public.admin_gruppen_namen(text) from public, anon;
revoke all on function public.admin_gruppe_name_setzen(text, text, text) from public, anon;
grant execute on function public.admin_gruppen_namen(text) to authenticated;
grant execute on function public.admin_gruppe_name_setzen(text, text, text) to authenticated;

commit;
