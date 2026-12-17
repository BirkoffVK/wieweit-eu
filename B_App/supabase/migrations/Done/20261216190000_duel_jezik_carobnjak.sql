-- 16. 12. 2026 (Kresimir): čarobnjak „Duel i Skretnica“ – duel i Skretnica idu po JEZIKU, ne po zemlji.
-- Odluke: (1) izbornik IR liga → jezik duela; (2) veza „jezik igrača → jezik duela“ u bazi (duel_jezik), postavlja se u čarobnjaku;
-- (3) jezici bez vlastitog duela dobivaju osnovni jezik: ars/mxs/cls/cos/pes/ves/ca → es, brp → pt, bef/caf/chf → fr, chi → it.
-- Prije: spieler_duell_jezik je tražio skupinu s jezikom igrača (osnovnim ili dodatnim) – chf/chi su dobivali švicarski njemački (chd),
-- caf engleski (cae), a ars, mxs, cls, cos, pes, ves, brp, bef, ca nisu imali duel (pad na jezik igre bez pitanja).
-- Jezik duela = duell_quelle_jezik(skupina pitanja) (= zielgruppen.sprache za svih 42 skupine s duelom); to se ne mijenja.
begin;

create table if not exists public.duel_jezik (
  jezik     text primary key references public.jezici (kod) on update cascade on delete cascade,  -- jezik sadržaja igrača
  izvor     text not null,                                                                        -- jezik duela (duelle.jezik)
  geaendert timestamptz not null default now()
);
comment on table public.duel_jezik is '16. 12. 2026: jezik igrača → jezik duela i Skretnice (admin › Čarobnjaci › Duel i Skretnica); bez retka stara pravila';
alter table public.duel_jezik enable row level security;

-- početno: svaki jezik s vlastitim duelom sam sebi, varijante osnovnom jeziku
insert into public.duel_jezik (jezik, izvor)
select j, j from (select distinct public.duell_quelle_jezik(z.id) j from public.zielgruppen z
                   where exists (select 1 from public.duell_fragen f where f.zielgruppe = z.id and f.aktiv)) x
 where j in (select kod from public.jezici)
on conflict (jezik) do nothing;
insert into public.duel_jezik (jezik, izvor)
select v.jezik, v.izvor
  from (values ('ars', 'es'), ('mxs', 'es'), ('cls', 'es'), ('cos', 'es'), ('pes', 'es'), ('ves', 'es'), ('ca', 'es'),
               ('brp', 'pt'), ('bef', 'fr'), ('caf', 'fr'), ('chf', 'fr'), ('chi', 'it')) v (jezik, izvor)
 where v.jezik in (select kod from public.jezici)
on conflict (jezik) do update set izvor = excluded.izvor, geaendert = now();

-- igra: jezik duela igrača – najprije duel_jezik, inače dosadašnja pravila
create or replace function public.spieler_duell_jezik(p_user uuid)
returns text
language sql
stable
security definer
set search_path to ''
as $function$
  with c as (select public.igra_jezik_za(p.igra, public.ui_sprache_von(p_user)) as x
               from public.profiles p where p.id = p_user and p.igra is not null)
  select coalesce(
    (select d.izvor from public.duel_jezik d, c where d.jezik = c.x),
    (select z.sprache from public.zielgruppen z, c
      where (z.sprache = c.x or c.x = any (z.dodatni_jezici))
        and exists (select 1 from public.duell_fragen f where f.zielgruppe = z.id and f.aktiv)
      order by (z.sprache = c.x) desc, z.sortierung, z.id
      limit 1),
    (select i.jezik from public.profiles p join public.igre i on i.kod = p.igra where p.id = p_user),
    public.spiel_sprache(public.standard_spiel()));
$function$;

-- čarobnjak: jezici duela (skupine s duel-pitanjima), veze jezik igrača → duel, svi jezici, IR regije Europe s jezicima – bez brojanja
create or replace function public.admin_duel_jezici()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'duel', coalesce((select jsonb_agg(jsonb_build_object('jezik', x.j, 'skupine', x.s) order by x.j)
                        from (select public.duell_quelle_jezik(z.id) j, jsonb_agg(z.id order by z.id) s from public.zielgruppen z
                               where exists (select 1 from public.duell_fragen f where f.zielgruppe = z.id)
                               group by 1) x where x.j is not null), '[]'::jsonb),
    'veze', coalesce((select jsonb_object_agg(d.jezik, d.izvor) from public.duel_jezik d), '{}'::jsonb),
    'jezici', coalesce((select jsonb_agg(jsonb_build_object('kod', j.kod, 'naziv', j.naziv) order by j.kod) from public.jezici j), '[]'::jsonb),
    'ir', coalesce((select jsonb_agg(jsonb_build_object('sifra', r.sifra, 'jezici', to_jsonb(r.jezici)) order by r.reihenfolge)
                      from public.ir_regije r where r.vrsta = 'ir' and r.podrucje = 'EU'), '[]'::jsonb));
end;
$$;
revoke all on function public.admin_duel_jezici() from public, anon;
grant execute on function public.admin_duel_jezici() to authenticated;

-- čarobnjak: stanje jednog jezika duela – izdanja po skupini, teme klasičnog duela, Skretnica po području
create or replace function public.admin_duel_stanje(p_jezik text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare v_tema int := 3 * coalesce(nullif(public.fs_wert('duel_fragen_tema'), 0), 5);   -- kao duell_themen
        v_wk jsonb := public.weiche_konst();
        v_ed text := (select max(edition) from public.katalog_gruppen where ober is null);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'jezik', p_jezik,
    'izdanja', coalesce((
      select jsonb_agg(jsonb_build_object('skupina', x.zielgruppe, 'edition', x.edition, 'ukupno', x.ukupno, 'aktiv', x.aktiv, 'tekst', x.tekst,
                                          'status', coalesce(s.status, 'in_arbeit')) order by x.zielgruppe, x.edition)
        from (select f.zielgruppe, f.edition, count(*) ukupno, count(*) filter (where f.aktiv) aktiv,
                     count(*) filter (where exists (select 1 from public.duell_texte t where t.code = f.id and t.sprache = f.sprache and coalesce(btrim(t.text), '') <> '')) tekst
                from public.duell_fragen f
               where public.duell_quelle_jezik(f.zielgruppe) = p_jezik
               group by 1, 2) x
        left join public.duell_izdanje_status s on s.zielgruppe = x.zielgruppe and s.edition = x.edition), '[]'::jsonb),
    'tema_min', v_tema,
    'teme', coalesce((
      select jsonb_agg(jsonb_build_object('tema', x.t, 'naziv', g.name, 'aktiv', x.n) order by x.t)
        from (select coalesce(f.thema, f.bereich) t, count(*) n from public.duell_fragen f
               where f.aktiv and public.duell_quelle_jezik(f.zielgruppe) = p_jezik group by 1) x
        left join public.katalog_gruppen g on g.kod = x.t and g.edition = v_ed and g.ober is null), '[]'::jsonb),
    'weiche_min', (v_wk->>'min_pro_bereich')::int,
    'weiche_wahl', (v_wk->>'bereiche_wahl')::int,
    'weiche', coalesce((
      select jsonb_agg(jsonb_build_object('bereich', b.b, 'fragen', coalesce(w.ok, 0), 'verweis', coalesce(w.v, 0), 'nicht_dazu', coalesce(w.nd, 0)) order by b.n)
        from jsonb_array_elements_text(v_wk->'bereiche') with ordinality b (b, n)
        left join (select bereich, count(*) filter (where grund is null) ok, count(*) filter (where grund = 'verweis') v,
                          count(*) filter (where grund = 'nicht_dazu') nd
                     from public.weiche_fragen where jezik = p_jezik group by 1) w on w.bereich = b.b), '[]'::jsonb),
    -- Skretnica osvježena? broj pitanja u weiche_fragen = aktivna duel-pitanja s područjem
    'weiche_ukupno', (select count(*) from public.weiche_fragen where jezik = p_jezik),
    'duel_s_podrucjem', (select count(*) from public.duell_fragen f where f.aktiv and f.bereich is not null and public.duell_quelle_jezik(f.zielgruppe) = p_jezik));
end;
$$;
revoke all on function public.admin_duel_stanje(text) from public, anon;
grant execute on function public.admin_duel_stanje(text) to authenticated;

-- čarobnjak: veza jezik igrača → jezik duela (p_izvor null = ukloni vezu)
create or replace function public.admin_duel_jezik_setzen(p_jezik text, p_izvor text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.jezici where kod = p_jezik) then raise exception 'duel:jezik' using errcode = 'P0001'; end if;
  select izvor into v_alt from public.duel_jezik where jezik = p_jezik;
  if p_izvor is null then
    delete from public.duel_jezik where jezik = p_jezik;
  else
    if not exists (select 1 from public.duell_fragen f where public.duell_quelle_jezik(f.zielgruppe) = p_izvor) then
      raise exception 'duel:izvor' using errcode = 'P0001';
    end if;
    insert into public.duel_jezik as d (jezik, izvor, geaendert) values (p_jezik, p_izvor, now())
    on conflict (jezik) do update set izvor = excluded.izvor, geaendert = now();
  end if;
  perform public.admin_protokoll_schreiben('duel_jezik', null, p_jezik, jsonb_build_object('alt', v_alt, 'neu', p_izvor));
  return jsonb_build_object('jezik', p_jezik, 'izvor', p_izvor);
end;
$$;
revoke all on function public.admin_duel_jezik_setzen(text, text) from public, anon;
grant execute on function public.admin_duel_jezik_setzen(text, text) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.dj_tab', 'de-DE', 'admin', to_jsonb('Duell und Weiche'::text), 'quelle'),
('admin.dj_tab', 'en-GB', 'admin', to_jsonb('Duel and Weiche'::text), 'import'),
('admin.dj_tab', 'hr-HR', 'admin', to_jsonb('Duel i Skretnica'::text), 'import'),
('admin.dj_tipp', 'de-DE', 'admin', to_jsonb('Duell und Weiche gehen nach Sprache, nicht nach Land: Ein Spieler bekommt das Duell der Sprache, die hier für seine Inhaltssprache eingestellt ist.'::text), 'quelle'),
('admin.dj_tipp', 'en-GB', 'admin', to_jsonb('Duel and Weiche go by language, not by country: a player gets the duel of the language set here for their content language.'::text), 'import'),
('admin.dj_tipp', 'hr-HR', 'admin', to_jsonb('Duel i Skretnica idu po jeziku, ne po zemlji: igrač dobiva duel jezika koji je ovdje postavljen za njegov jezik sadržaja.'::text), 'import'),
('admin.dj_jezik', 'de-DE', 'admin', to_jsonb('Duellsprache'::text), 'quelle'),
('admin.dj_jezik', 'en-GB', 'admin', to_jsonb('Duel language'::text), 'import'),
('admin.dj_jezik', 'hr-HR', 'admin', to_jsonb('Jezik duela'::text), 'import'),
('admin.dj_titel', 'de-DE', 'admin', to_jsonb('Duell und Weiche – {jezik}'::text), 'quelle'),
('admin.dj_titel', 'en-GB', 'admin', to_jsonb('Duel and Weiche – {jezik}'::text), 'import'),
('admin.dj_titel', 'hr-HR', 'admin', to_jsonb('Duel i Skretnica – {jezik}'::text), 'import'),
('admin.dj_k_igraci', 'de-DE', 'admin', to_jsonb('Spieler'::text), 'quelle'),
('admin.dj_k_igraci', 'en-GB', 'admin', to_jsonb('Players'::text), 'import'),
('admin.dj_k_igraci', 'hr-HR', 'admin', to_jsonb('Igrači'::text), 'import'),
('admin.dj_k_izdanja', 'de-DE', 'admin', to_jsonb('Ausgaben'::text), 'quelle'),
('admin.dj_k_izdanja', 'en-GB', 'admin', to_jsonb('Editions'::text), 'import'),
('admin.dj_k_izdanja', 'hr-HR', 'admin', to_jsonb('Izdanja'::text), 'import'),
('admin.dj_k_teme', 'de-DE', 'admin', to_jsonb('Duell-Themen'::text), 'quelle'),
('admin.dj_k_teme', 'en-GB', 'admin', to_jsonb('Duel topics'::text), 'import'),
('admin.dj_k_teme', 'hr-HR', 'admin', to_jsonb('Teme duela'::text), 'import'),
('admin.dj_k_skretnica', 'de-DE', 'admin', to_jsonb('Weiche'::text), 'quelle'),
('admin.dj_k_skretnica', 'en-GB', 'admin', to_jsonb('Weiche'::text), 'import'),
('admin.dj_k_skretnica', 'hr-HR', 'admin', to_jsonb('Skretnica'::text), 'import'),
('admin.dj_k_pregled', 'de-DE', 'admin', to_jsonb('Übersicht'::text), 'quelle'),
('admin.dj_k_pregled', 'en-GB', 'admin', to_jsonb('Overview'::text), 'import'),
('admin.dj_k_pregled', 'hr-HR', 'admin', to_jsonb('Pregled'::text), 'import'),
('admin.dj_igraci_h', 'de-DE', 'admin', to_jsonb('Dieses Duell bekommen Spieler mit der Inhaltssprache:'::text), 'quelle'),
('admin.dj_igraci_h', 'en-GB', 'admin', to_jsonb('Players with this content language get this duel:'::text), 'import'),
('admin.dj_igraci_h', 'hr-HR', 'admin', to_jsonb('Ovaj duel dobivaju igrači s jezikom sadržaja:'::text), 'import'),
('admin.dj_igraci_nema', 'de-DE', 'admin', to_jsonb('Keine Spielersprache bekommt dieses Duell.'::text), 'quelle'),
('admin.dj_igraci_nema', 'en-GB', 'admin', to_jsonb('No player language gets this duel.'::text), 'import'),
('admin.dj_igraci_nema', 'hr-HR', 'admin', to_jsonb('Nijedan jezik igrača ne dobiva ovaj duel.'::text), 'import'),
('admin.dj_dodaj', 'de-DE', 'admin', to_jsonb('Spielersprache hinzufügen'::text), 'quelle'),
('admin.dj_dodaj', 'en-GB', 'admin', to_jsonb('Add player language'::text), 'import'),
('admin.dj_dodaj', 'hr-HR', 'admin', to_jsonb('Dodaj jezik igrača'::text), 'import'),
('admin.dj_sada', 'de-DE', 'admin', to_jsonb('jetzt: {izvor}'::text), 'quelle'),
('admin.dj_sada', 'en-GB', 'admin', to_jsonb('now: {izvor}'::text), 'import'),
('admin.dj_sada', 'hr-HR', 'admin', to_jsonb('sada: {izvor}'::text), 'import'),
('admin.dj_makni', 'de-DE', 'admin', to_jsonb('Entfernen'::text), 'quelle'),
('admin.dj_makni', 'en-GB', 'admin', to_jsonb('Remove'::text), 'import'),
('admin.dj_makni', 'hr-HR', 'admin', to_jsonb('Ukloni'::text), 'import'),
('admin.dj_ir_bez', 'de-DE', 'admin', to_jsonb('Sprachen der IR-Liga ohne eingestelltes Duell: {liste}'::text), 'quelle'),
('admin.dj_ir_bez', 'en-GB', 'admin', to_jsonb('Languages of the IR league without a duel set: {liste}'::text), 'import'),
('admin.dj_ir_bez', 'hr-HR', 'admin', to_jsonb('Jezici IR lige bez postavljenog duela: {liste}'::text), 'import'),
('admin.dj_ok', 'de-DE', 'admin', to_jsonb('Gespeichert: {jezik} → {izvor}'::text), 'quelle'),
('admin.dj_ok', 'en-GB', 'admin', to_jsonb('Saved: {jezik} → {izvor}'::text), 'import'),
('admin.dj_ok', 'hr-HR', 'admin', to_jsonb('Spremljeno: {jezik} → {izvor}'::text), 'import'),
('admin.dj_frage_makni', 'de-DE', 'admin', to_jsonb('{jezik} aus diesem Duell nehmen? Ohne Eintrag gilt die alte Regel (Gruppe mit dieser Sprache).'::text), 'quelle'),
('admin.dj_frage_makni', 'en-GB', 'admin', to_jsonb('Remove {jezik} from this duel? Without an entry the old rule applies (group with this language).'::text), 'import'),
('admin.dj_frage_makni', 'hr-HR', 'admin', to_jsonb('Ukloniti {jezik} iz ovog duela? Bez zapisa vrijedi staro pravilo (skupina s tim jezikom).'::text), 'import'),
('admin.dj_t_skupina', 'de-DE', 'admin', to_jsonb('Quelle'::text), 'quelle'),
('admin.dj_t_skupina', 'en-GB', 'admin', to_jsonb('Source'::text), 'import'),
('admin.dj_t_skupina', 'hr-HR', 'admin', to_jsonb('Skupina'::text), 'import'),
('admin.dj_t_ukupno', 'de-DE', 'admin', to_jsonb('Fragen'::text), 'quelle'),
('admin.dj_t_ukupno', 'en-GB', 'admin', to_jsonb('Questions'::text), 'import'),
('admin.dj_t_ukupno', 'hr-HR', 'admin', to_jsonb('Pitanja'::text), 'import'),
('admin.dj_t_aktiv', 'de-DE', 'admin', to_jsonb('Aktiv'::text), 'quelle'),
('admin.dj_t_aktiv', 'en-GB', 'admin', to_jsonb('Active'::text), 'import'),
('admin.dj_t_aktiv', 'hr-HR', 'admin', to_jsonb('Aktivna'::text), 'import'),
('admin.dj_t_tekst', 'de-DE', 'admin', to_jsonb('Mit Text'::text), 'quelle'),
('admin.dj_t_tekst', 'en-GB', 'admin', to_jsonb('With text'::text), 'import'),
('admin.dj_t_tekst', 'hr-HR', 'admin', to_jsonb('S tekstom'::text), 'import'),
('admin.dj_izd_h', 'de-DE', 'admin', to_jsonb('Nur „fertig“-Ausgaben sind im Duell und in der Weiche. Fertig geht nur, wenn alle Fragen Text haben.'::text), 'quelle'),
('admin.dj_izd_h', 'en-GB', 'admin', to_jsonb('Only “done” editions are in the duel and in Weiche. Done is only possible when all questions have text.'::text), 'import'),
('admin.dj_izd_h', 'hr-HR', 'admin', to_jsonb('U duelu i Skretnici su samo izdanja „gotovo“. Gotovo ide samo kad sva pitanja imaju tekst.'::text), 'import'),
('admin.dj_teme_h', 'de-DE', 'admin', to_jsonb('Klassisches Duell: Ein Thema kommt in die Auswahl ab {n} aktiven Fragen. Verfügbar: {ok} von {sve} Themen.'::text), 'quelle'),
('admin.dj_teme_h', 'en-GB', 'admin', to_jsonb('Classic duel: a topic is offered from {n} active questions. Available: {ok} of {sve} topics.'::text), 'import'),
('admin.dj_teme_h', 'hr-HR', 'admin', to_jsonb('Klasični duel: tema ulazi u izbor od {n} aktivnih pitanja. Dostupno: {ok} od {sve} tema.'::text), 'import'),
('admin.dj_t_tema', 'de-DE', 'admin', to_jsonb('Thema'::text), 'quelle'),
('admin.dj_t_tema', 'en-GB', 'admin', to_jsonb('Topic'::text), 'import'),
('admin.dj_t_tema', 'hr-HR', 'admin', to_jsonb('Tema'::text), 'import'),
('admin.dj_sk_h', 'de-DE', 'admin', to_jsonb('Weiche: Der Herausforderer wählt {wahl} Bereiche; ein Bereich braucht mindestens {min} Fragen.'::text), 'quelle'),
('admin.dj_sk_h', 'en-GB', 'admin', to_jsonb('Weiche: the challenger picks {wahl} areas; an area needs at least {min} questions.'::text), 'import'),
('admin.dj_sk_h', 'hr-HR', 'admin', to_jsonb('Skretnica: izazivač bira {wahl} područja; područje treba barem {min} pitanja.'::text), 'import'),
('admin.dj_sk_staro', 'de-DE', 'admin', to_jsonb('Weiche ist nicht aktuell: {w} Fragen in der Weiche, {d} aktive Duellfragen mit Bereich. Aktualisieren.'::text), 'quelle'),
('admin.dj_sk_staro', 'en-GB', 'admin', to_jsonb('Weiche is not up to date: {w} questions in Weiche, {d} active duel questions with area. Refresh.'::text), 'import'),
('admin.dj_sk_staro', 'hr-HR', 'admin', to_jsonb('Skretnica nije osvježena: {w} pitanja u Skretnici, {d} aktivnih duel-pitanja s područjem. Osvježi.'::text), 'import'),
('admin.dj_t_podrucje', 'de-DE', 'admin', to_jsonb('Bereich'::text), 'quelle'),
('admin.dj_t_podrucje', 'en-GB', 'admin', to_jsonb('Area'::text), 'import'),
('admin.dj_t_podrucje', 'hr-HR', 'admin', to_jsonb('Područje'::text), 'import'),
('admin.dj_pregled', 'de-DE', 'admin', to_jsonb('Das Spiel zeigt: Duell {duel} aktive Fragen in {teme} Themen, Weiche {sk} Fragen in {bereiche} Bereichen.'::text), 'quelle'),
('admin.dj_pregled', 'en-GB', 'admin', to_jsonb('The game shows: duel {duel} active questions in {teme} topics, Weiche {sk} questions in {bereiche} areas.'::text), 'import'),
('admin.dj_pregled', 'hr-HR', 'admin', to_jsonb('Igra pokazuje: duel {duel} aktivnih pitanja u {teme} tema, Skretnica {sk} pitanja u {bereiche} područja.'::text), 'import'),
('admin.dj_fehler_izvor', 'de-DE', 'admin', to_jsonb('Diese Sprache hat keine Duellfragen.'::text), 'quelle'),
('admin.dj_fehler_izvor', 'en-GB', 'admin', to_jsonb('This language has no duel questions.'::text), 'import'),
('admin.dj_fehler_izvor', 'hr-HR', 'admin', to_jsonb('Taj jezik nema duel-pitanja.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;
