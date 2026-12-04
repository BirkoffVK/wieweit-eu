-- Sprint 63-05 (odluke Kresimira 4. 12. 2026): KORAK 1 – dodjela šifre novom odgovoru.
-- Kad admin u moderaciji prihvati upis igrača kao „dauerhaft“ (novi odgovor koji nije na popisu):
--   1. postoji li već takav odgovor (naziv ili alias) na tom pitanju → uzima se njegova šifra (nije novi odgovor)
--   2. inače: sljedeća slobodna šifra pitanja (GG.PP.QQ_NNN) → novi redak u katalog_antworten + tekst na jeziku igrača
--      (neu = 'spieler', quelle_sprache = jezik upisa, pv_quelle = 'spieler'); registar šifri (63-04) pazi da se šifra ne ponovi
--   3. odluka (answer_rules.antwort_kod) pokazuje na tu šifru; u igri novi odgovor odmah nosi šifru (fahrt), od sljedećeg dana je na popisu
-- KORAK 2 (prijevod na ciljane jezike) – 63-06: odgovor bez teksta na ciljnom jeziku = „nije preveden“.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno). Zatim deploy funkcije fahrt.

-- novi odgovor pitanja Kataloga: vraća šifru (postojeću ako odgovor već postoji, inače novu)
create or replace function public.katalog_antwort_neu(p_question text, p_name text, p_upis text, p_sprache text default 'de')
returns text
language plpgsql security definer set search_path = ''
as $$
declare
  v_ed text := substring(p_question from '^kat_e(\d{2})_');
  v_fc text := replace(substring(p_question from '^kat_e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.');
  v_kod text;
  v_nr int;
begin
  if v_ed is null or v_fc is null or coalesce(btrim(p_name), '') = '' then return null; end if;
  if not exists (select 1 from public.katalog_fragen where edition = v_ed and code = v_fc) then return null; end if;
  -- 1. već postoji (naziv ili alias, na jeziku upisa)
  v_kod := public.katalog_antwort_kod(p_question, p_name, p_sprache);
  if v_kod is not null then return v_kod; end if;
  -- 2. sljedeća slobodna šifra (zaključavanje po pitanju – dva admina istodobno ne dobiju istu šifru)
  perform pg_advisory_xact_lock(hashtext('katalog_antwort:' || v_ed || ':' || v_fc));
  select coalesce(max(nullif(substring(a.code from '_(\d+)$'), '')::int), 0) + 1 into v_nr
    from public.katalog_antworten a where a.edition = v_ed and a.frage_code = v_fc;
  v_kod := v_fc || '_' || lpad(v_nr::text, 3, '0');
  insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, aktiv, quelle_sprache)
  values (v_ed, v_kod, v_fc, 'Aktivno', false, 'spieler', true, p_sprache);
  insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, pv_quelle, qa)
  values (v_ed, v_kod, p_sprache, btrim(p_name),
          case when p_upis is not null and lower(btrim(p_upis)) <> lower(btrim(p_name)) then array[btrim(p_upis)] else '{}' end,
          'spieler', 'neu');
  return v_kod;
end;
$$;
revoke all on function public.katalog_antwort_neu(text, text, text, text) from public, anon, authenticated;
grant execute on function public.katalog_antwort_neu(text, text, text, text) to service_role;

-- okidač odluke (zamjenjuje verziju iz 63-03c): alias → šifra postojećeg odgovora; dauerhaft → dodjela šifre (samo na odlukama);
-- pregled (answer_reviews) dauerhaft → šifra po nazivu (nastaje s odlukom)
create or replace function public.regel_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
declare
  v_art text := coalesce(to_jsonb(new) ->> 'kind', to_jsonb(new) ->> 'status');
begin
  if new.canonical is null or new.question_id not like 'kat\_%' then
    if v_art <> 'dauerhaft' then new.antwort_kod := null; end if;
    return new;
  end if;
  if v_art = 'alias' then
    new.antwort_kod := public.katalog_antwort_kod(new.question_id, new.canonical);
  elsif v_art = 'dauerhaft' and tg_table_name = 'answer_rules' then
    if new.antwort_kod is null then
      new.antwort_kod := public.katalog_antwort_neu(new.question_id, new.canonical, to_jsonb(new) ->> 'display', coalesce(to_jsonb(new) ->> 'sprache', 'de'));
    end if;
  elsif v_art = 'dauerhaft' then
    new.antwort_kod := coalesce(new.antwort_kod, public.katalog_antwort_kod(new.question_id, new.canonical));
  else
    new.antwort_kod := null;   -- falsch / heute / offen: bez ciljnog odgovora
  end if;
  return new;
end;
$$;

-- postojeće odluke „dauerhaft“ dobivaju šifru (okidač dodjeljuje), zatim pregledi
update public.answer_rules set canonical = canonical where kind = 'dauerhaft' and antwort_kod is null;
update public.answer_reviews set canonical = canonical where status = 'dauerhaft' and antwort_kod is null;

-- provjera: select r.question_id, r.canonical, r.antwort_kod, a.neu from public.answer_rules r
--           left join public.katalog_antworten a on a.code = r.antwort_kod where r.kind = 'dauerhaft';
