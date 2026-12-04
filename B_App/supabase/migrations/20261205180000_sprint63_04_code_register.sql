-- Sprint 63-04 (odluke Kresimira 4. 12. 2026): čvrstoća modela – svaka šifra sadržaja postoji JEDNOM u cijeloj bazi (varijanta A).
--   inhalt_codes  – zajednički registar šifri: Katalog (pitanje GG.PP.QQ, odgovor GG.PP.QQ_NNN), Duel (D-…, D-…-1…4),
--                   Lernen (pojam W-…, rečenica …-S1/-S2, opis F-…). Okidač na svakoj tablici sadržaja upisuje novu šifru;
--                   šifra zauzeta drugom vrstom sadržaja → upis se ODBIJA. Šifre se nikad ne koriste ponovno za DRUGI sadržaj (brisanje ne briše registar).
--   izvorni jezik – katalog_fragen.quelle_sprache, katalog_antworten.quelle_sprache, lern_begriffe.quelle_sprache (danas de);
--                   duell_fragen.sprache je izvorni jezik od 63-01
--   šifra Kataloga jedinstvena preko izdanja (indeks), kat_id jedinstven
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run. Punjenje registra postojećim šiframa su zasebni upiti na kraju
-- (ponovno pokretanje je bezopasno – ako SQL Editor javi vremensko ograničenje, ponovi samo upite punjenja koji nisu prošli).

begin;

create table if not exists public.inhalt_codes (
  code     text primary key,
  art      text not null check (art in ('katalog_frage', 'katalog_antwort', 'duell_frage', 'duell_option', 'lern_begriff', 'lern_satz', 'lern_frage')),
  angelegt timestamptz not null default now()
);
comment on table public.inhalt_codes is 'Sprint 63-04: registar šifri sadržaja – svaka šifra jednom u cijeloj bazi, nikad ponovno';
alter table public.inhalt_codes enable row level security;
revoke all on public.inhalt_codes from anon, authenticated;
grant select, insert on public.inhalt_codes to service_role;

-- izvorni jezik
alter table public.katalog_fragen add column if not exists quelle_sprache text not null default 'de';
alter table public.katalog_antworten add column if not exists quelle_sprache text not null default 'de';
alter table public.lern_begriffe add column if not exists quelle_sprache text not null default 'de';
comment on column public.katalog_fragen.quelle_sprache is 'Sprint 63-04: izvorni jezik pitanja (master)';
comment on column public.katalog_antworten.quelle_sprache is 'Sprint 63-04: jezik na kojem je odgovor nastao (npr. upis igrača prihvaćen u moderaciji)';
comment on column public.lern_begriffe.quelle_sprache is 'Sprint 63-04: izvorni jezik pojma (master)';

-- šifra Kataloga jedinstvena preko izdanja; kat_id jedinstven
create unique index if not exists katalog_fragen_code_uidx on public.katalog_fragen (code);
create unique index if not exists katalog_fragen_kat_id_uidx on public.katalog_fragen (kat_id);
create unique index if not exists katalog_antworten_code_uidx on public.katalog_antworten (code);

-- okidač: nova šifra u registar. Šifra već zauzeta DRUGOM vrstom sadržaja → greška, upis se odbija.
-- Ista vrsta (npr. paket obrisan i ponovno učitan, ili rečenica na drugom jeziku) smije – to je isti sadržaj, ne novi;
-- dvostruka šifra iste vrste (npr. isto pitanje Kataloga u dva izdanja) hvataju jedinstveni indeksi tablica.
create or replace function public.inhalt_code_registrieren()
returns trigger
language plpgsql security definer set search_path = ''
as $$
declare
  v_code text := to_jsonb(new) ->> tg_argv[0];
  v_art text;
begin
  insert into public.inhalt_codes (code, art) values (v_code, tg_argv[1]) on conflict (code) do nothing;
  select art into v_art from public.inhalt_codes where code = v_code;
  if v_art <> tg_argv[1] then
    raise exception 'šifra % već postoji u bazi kao % – svaka šifra smije postojati samo jednom', v_code, v_art using errcode = '23505';
  end if;
  return null;
end;
$$;

drop trigger if exists inhalt_code_katalog_fragen on public.katalog_fragen;
create trigger inhalt_code_katalog_fragen after insert on public.katalog_fragen
  for each row execute function public.inhalt_code_registrieren('code', 'katalog_frage');
drop trigger if exists inhalt_code_katalog_antworten on public.katalog_antworten;
create trigger inhalt_code_katalog_antworten after insert on public.katalog_antworten
  for each row execute function public.inhalt_code_registrieren('code', 'katalog_antwort');
drop trigger if exists inhalt_code_duell_fragen on public.duell_fragen;
create trigger inhalt_code_duell_fragen after insert on public.duell_fragen
  for each row execute function public.inhalt_code_registrieren('id', 'duell_frage');
drop trigger if exists inhalt_code_duell_optionen on public.duell_optionen;
create trigger inhalt_code_duell_optionen after insert on public.duell_optionen
  for each row execute function public.inhalt_code_registrieren('code', 'duell_option');
drop trigger if exists inhalt_code_lern_begriffe on public.lern_begriffe;
create trigger inhalt_code_lern_begriffe after insert on public.lern_begriffe
  for each row execute function public.inhalt_code_registrieren('kod', 'lern_begriff');
drop trigger if exists inhalt_code_lern_fragen on public.lern_fragen;
create trigger inhalt_code_lern_fragen after insert on public.lern_fragen
  for each row execute function public.inhalt_code_registrieren('frage_id', 'lern_frage');
drop trigger if exists inhalt_code_lern_saetze on public.lern_saetze;
create trigger inhalt_code_lern_saetze after insert on public.lern_saetze
  for each row execute function public.inhalt_code_registrieren('satz_id', 'lern_satz');

commit;

-- ───────── punjenje registra postojećim šiframa (svaki upis zaseban; ponovno pokretanje je bezopasno) ─────────
insert into public.inhalt_codes (code, art) select code, 'katalog_frage' from public.katalog_fragen on conflict do nothing;
insert into public.inhalt_codes (code, art) select code, 'katalog_antwort' from public.katalog_antworten on conflict do nothing;
insert into public.inhalt_codes (code, art) select id, 'duell_frage' from public.duell_fragen on conflict do nothing;
insert into public.inhalt_codes (code, art) select code, 'duell_option' from public.duell_optionen on conflict do nothing;
insert into public.inhalt_codes (code, art) select kod, 'lern_begriff' from public.lern_begriffe on conflict do nothing;
insert into public.inhalt_codes (code, art) select frage_id, 'lern_frage' from public.lern_fragen on conflict do nothing;
insert into public.inhalt_codes (code, art) select distinct satz_id, 'lern_satz' from public.lern_saetze on conflict do nothing;

-- provjera: svaka šifra točno jednom (očekivano: broj u registru = zbroj po tablicama)
-- select art, count(*) from public.inhalt_codes group by 1 order by 1;
