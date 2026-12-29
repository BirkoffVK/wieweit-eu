-- 109-10 (Krešimir 29. 12. 2026): dolasci po izvoru – samo dnevni zbroj (dan, izvor, stranica zemlje), bez kolačića, IP adrese i podataka o posjetitelju.
-- Broji Worker (worker/src/dolasci.ts) uz tajnu zone_worker (ista kao zeitzone_melden), pa brojku nitko izvana ne može napuhati.
begin;
create table if not exists public.dolasci_tag (
  datum  date not null,
  izvor  text not null check (izvor ~ '^[a-z0-9][a-z0-9-]{0,29}$'),
  zemlja text not null default '' check (zemlja ~ '^[a-z0-9-]{0,12}$'), -- putanja igre (hr, de, us …), prazno = naslovnica i ostalo
  n      integer not null default 0,
  primary key (datum, izvor, zemlja)
);
alter table public.dolasci_tag enable row level security;
revoke all on public.dolasci_tag from public, anon, authenticated;

create or replace function public.dolazak_melden(p_izvor text, p_zemlja text, p_geheim text)
returns void
language plpgsql security definer set search_path = ''
as $$
declare
  v_dan date := (now() at time zone 'Europe/Berlin')::date;
  v_izvor text := p_izvor;
begin
  if p_geheim is null or p_geheim <> coalesce((select g.wert from public.server_geheimnisse g where g.schluessel = 'zone_worker'), '-') then
    raise exception 'zone_geheim' using errcode = 'P0001';
  end if;
  if v_izvor is null or v_izvor !~ '^[a-z0-9][a-z0-9-]{0,29}$' or coalesce(p_zemlja, '') !~ '^[a-z0-9-]{0,12}$' then return; end if;
  -- izmišljene oznake u poveznici ne smiju napuniti tablicu: najviše 200 različitih izvora na dan
  if not exists (select 1 from public.dolasci_tag d where d.datum = v_dan and d.izvor = v_izvor)
     and (select count(distinct d.izvor) from public.dolasci_tag d where d.datum = v_dan) >= 200 then
    v_izvor := 'druge';
  end if;
  insert into public.dolasci_tag as d (datum, izvor, zemlja, n) values (v_dan, v_izvor, coalesce(p_zemlja, ''), 1)
  on conflict (datum, izvor, zemlja) do update set n = d.n + 1;
end;
$$;
revoke all on function public.dolazak_melden(text, text, text) from public;
grant execute on function public.dolazak_melden(text, text, text) to anon, authenticated;

create or replace function public.admin_dolasci(p_von date, p_bis date)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_dan date := (now() at time zone 'Europe/Berlin')::date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'ukupno', (select coalesce(sum(d.n), 0) from public.dolasci_tag d where d.datum between p_von and p_bis),
    'izvori', coalesce((select jsonb_agg(jsonb_build_object('izvor', x.izvor, 'danas', x.danas, 'n', x.n) order by x.n desc, x.izvor)
                          from (select d.izvor, sum(d.n) as n, coalesce(sum(d.n) filter (where d.datum = v_dan), 0) as danas
                                  from public.dolasci_tag d where d.datum between p_von and p_bis group by d.izvor) x), '[]'::jsonb),
    'zemlje', coalesce((select jsonb_agg(jsonb_build_object('zemlja', x.zemlja, 'danas', x.danas, 'n', x.n) order by x.n desc, x.zemlja)
                          from (select d.zemlja, sum(d.n) as n, coalesce(sum(d.n) filter (where d.datum = v_dan), 0) as danas
                                  from public.dolasci_tag d where d.datum between p_von and p_bis group by d.zemlja) x), '[]'::jsonb));
end;
$$;
revoke all on function public.admin_dolasci(date, date) from public, anon;
grant execute on function public.admin_dolasci(date, date) to authenticated;

insert into public.ui_texte (bereich, schluessel, sprache, wert, qa)
select 'admin', k, s, to_jsonb(w), 'quelle' from (values
('admin.dol_titel','de-DE','Besuche nach Herkunft'), ('admin.dol_titel','en-GB','Visits by source'), ('admin.dol_titel','hr-HR','Dolasci po izvoru'),
('admin.dol_hinweis','de-DE','Nur Tagessummen, ohne Cookies und ohne Daten über Besucher. Für Anzeigen eine Kennung an den Link hängen, zum Beispiel {link}. Erlaubt sind Kleinbuchstaben, Ziffern und Bindestrich.'),
('admin.dol_hinweis','en-GB','Daily totals only, no cookies and no visitor data. For ads, add a tag to the link, for example {link}. Lowercase letters, digits and hyphens are allowed.'),
('admin.dol_hinweis','hr-HR','Samo dnevni zbrojevi, bez kolačića i bez podataka o posjetiteljima. Za oglas dodaj oznaku u poveznicu, na primjer {link}. Dopuštena su mala slova, brojke i crtica.'),
('admin.dol_izvor','de-DE','Herkunft'), ('admin.dol_izvor','en-GB','Source'), ('admin.dol_izvor','hr-HR','Izvor'),
('admin.dol_stranica','de-DE','Seite'), ('admin.dol_stranica','en-GB','Page'), ('admin.dol_stranica','hr-HR','Stranica'),
('admin.dol_danas','de-DE','Heute'), ('admin.dol_danas','en-GB','Today'), ('admin.dol_danas','hr-HR','Danas'),
('admin.dol_razdoblje','de-DE','Zeitraum'), ('admin.dol_razdoblje','en-GB','Period'), ('admin.dol_razdoblje','hr-HR','Razdoblje'),
('admin.dol_izravno','de-DE','Direkt'), ('admin.dol_izravno','en-GB','Direct'), ('admin.dol_izravno','hr-HR','Izravno'),
('admin.dol_druge','de-DE','Andere Websites'), ('admin.dol_druge','en-GB','Other websites'), ('admin.dol_druge','hr-HR','Druge stranice'),
('admin.dol_naslovnica','de-DE','Startseite und Sonstiges'), ('admin.dol_naslovnica','en-GB','Home page and other'), ('admin.dol_naslovnica','hr-HR','Naslovnica i ostalo')
) x(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
commit;
