-- Sprint 45-02c2b1 (pravila: A_Doku/AC_Sprint/45-02c2_Blokada_Brisanje_Pravila.md, odluke Kresimira 29. 11. 2026): učinak blokade u igri – prvi dio.
--   1. Tvrda blokada ('hart'): službena vožnja se ne upisuje, duel i grupni izazov se ne mogu pokrenuti niti preuzeti – baza odbija s kodom
--      'sperre:hart' (igra: tekst db.sperre_hart). Okidači na mjestima gdje ti zapisi nastaju – vrijedi za svaki put kojim se do njih dođe.
--   2. Blokiranog (tiho ili tvrdo) se ne može izravno izazvati na duel (izazov članu lige) – postojeći kod 'duell:nicht_moeglich'.
--   3. Ime blokiranog igrača drugima je „Gast-…“ (anzeige_name) – i kad ima Spitzname.
--   4. meine_sperre() – igra čita vlastitu blokadu (poruka i zaključani gumbi dolaze u c2c): tvrda uvijek, tiha samo prijavljenom igraču
--      (gostu se tiha blokada ne javlja – nema adrese; pravilo 2 u dokumentu).
-- Tiha blokada u tablicama Freundesliga, nasumičnom duelu, pozivnicama i prijedlozima odgovora: c2b2.
-- NAPOMENA: službena vožnja nastaje u bazi tek na kraju (complete_hin) – dok igra ne zaključa „Abfahrt“ (c2c), tvrdo blokiran igrač odigra
-- vožnju i tek na kraju dobije poruku; vožnja se ne sprema.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- Izvor: 20261124140000_sprint29_gast_name.sql (anzeige_name) – isti potpis; blokiran igrač = „Gast-…“.
create or replace function public.anzeige_name(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select case when public.sperre_stufe(p.id) is not null then 'Gast-' || right(p.fahrgast_nr, 6)
              else coalesce(p.spitzname, 'Gast-' || right(p.fahrgast_nr, 6)) end
    from public.profiles p where p.id = p_user;
$$;
revoke all on function public.anzeige_name(uuid) from public, anon, authenticated;
grant execute on function public.anzeige_name(uuid) to service_role;

-- službena vožnja: tvrdo blokiran igrač je ne može upisati
create or replace function public.sperre_trg_fahrt()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if public.sperre_stufe(new.owner_id) = 'hart' then
    raise exception 'sperre:hart' using errcode = 'P0001';
  end if;
  return new;
end;
$$;

-- duel: pokretač ili onaj tko preuzima ne smije biti tvrdo blokiran; blokiranog (tiho ili tvrdo) se ne može izazvati
create or replace function public.sperre_trg_duell()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if tg_op = 'INSERT' then
    if public.sperre_stufe(new.spieler_a) = 'hart' then
      raise exception 'sperre:hart' using errcode = 'P0001';
    end if;
    -- samo izravan izazov (član lige): nasumični par bira baza – blokirani se iz tog izbora isključuju u c2b2, da nedužan igrač ne dobije grešku
    if new.art = 'liga' and new.spieler_b is not null and public.sperre_stufe(new.spieler_b) is not null then
      raise exception 'duell:nicht_moeglich' using errcode = 'P0001';
    end if;
  elsif new.spieler_b is distinct from old.spieler_b and new.spieler_b is not null then
    -- otvoreni ili nasumični duel: preuzima ga drugi igrač
    if public.sperre_stufe(new.spieler_b) = 'hart' then
      raise exception 'sperre:hart' using errcode = 'P0001';
    end if;
  end if;
  return new;
end;
$$;

-- grupni izazov: pokretač ne smije biti tvrdo blokiran
create or replace function public.sperre_trg_gruppe()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if public.sperre_stufe(new.herausforderer) = 'hart' then
    raise exception 'sperre:hart' using errcode = 'P0001';
  end if;
  return new;
end;
$$;

revoke all on function public.sperre_trg_fahrt(), public.sperre_trg_duell(), public.sperre_trg_gruppe() from public, anon, authenticated;

drop trigger if exists sperre_fahrt on public.journeys;
create trigger sperre_fahrt before insert on public.journeys
  for each row execute function public.sperre_trg_fahrt();
drop trigger if exists sperre_duell on public.duelle;
create trigger sperre_duell before insert or update of spieler_b on public.duelle
  for each row execute function public.sperre_trg_duell();
drop trigger if exists sperre_gruppe on public.gruppen_duelle;
create trigger sperre_gruppe before insert on public.gruppen_duelle
  for each row execute function public.sperre_trg_gruppe();

-- igra: vlastita blokada (null = nema ili se ne javlja)
create or replace function public.meine_sperre()
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object('stufe', s.stufe, 'grund', s.grund, 'bis', s.bis)
    from public.spieler_sperre s
   where s.user_id = (select auth.uid())
     and (s.bis is null or s.bis > now())
     and (s.stufe = 'hart' or public.ist_angemeldet(s.user_id));
$$;
revoke all on function public.meine_sperre() from public, anon;
grant execute on function public.meine_sperre() to authenticated;

-- provjera (testni račun blokiran „Hart“ u adminu):
--   u igri: kraj vožnje i novi duel javljaju blokadu (do builda igre kao kod „sperre:hart“, nakon builda tekst); vožnja nije spremljena;
--   drugi igrač ga ne može izazvati („Mit diesem Fahrgast ist kein Duell möglich.“); ime mu je drugima „Gast-…“;
--   nakon „Sperre aufheben“ sve radi kao prije.
--   select tgname, tgrelid::regclass from pg_trigger where tgname like 'sperre_%';
