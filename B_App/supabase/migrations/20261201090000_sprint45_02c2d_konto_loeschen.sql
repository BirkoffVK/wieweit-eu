-- Sprint 45-02c2d (pravila: A_Doku/AC_Sprint/45-02c2_Blokada_Brisanje_Pravila.md; odluke Kresimira 29. 11. 2026): brisanje računa i povrat pretplate.
-- Odluke: tko je platio pretplatu, a račun se briše (mi ga brišemo ILI ga igrač briše sam), dobiva natrag razmjerni dio neiskorištenog razdoblja.
-- Naplatu vodi Paddle (prodavatelj) – povrat se radi u Paddleu; ovdje se bilježi što treba vratiti i što je vraćeno.
--   1. Cijene pretplate kao postavke (u centima; Betrieb › Regeln › Abo) – osnova za prijedlog povrata.
--   2. erstattungen – popis povrata: nastaje sam kad nestane redak aktivne plaćene pretplate (okidač – pokriva i brisanje iz igre, bez izmjene
--      Edge funkcije), ili ga upisuje admin pri brisanju računa. Sadrži samo Paddle oznake kupca / pretplate (potrebne za povrat), bez imena i e-pošte.
--   3. admin_loeschen_info – što admin vidi prije brisanja: što upisati kao potvrdu, pretplata, razdoblje, prijedlog povrata.
--   4. admin_spieler_loeschen – brisanje: potvrda imenom, razlog, kod aktivne pretplate potvrda otkaza u Paddleu + iznos i oznaka povrata;
--      dnevnik bez osobnih podataka, raniji zapisi dnevnika o tom igraču se anonimiziraju (DSGVO); zatim brisanje računa (kaskadno, kao iz igre).
--   5. admin_erstattungen / admin_erstattung_erledigen – popis otvorenih povrata i potvrda da je povrat napravljen.
-- Brisanje je NEPOVRATNO. Admin ne može obrisati sebe ni drugog admina.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ---------- 1. cijene (cent; vrijednost se pri ponovnom pokretanju ne dira) ----------
insert into public.fahrschein_einstellungen (schluessel, wert, typ, bereich, reihenfolge, hinweis, standard) values
  ('abo_preis_monat_cent', '399',  'zahl', 'abo', 65, 'cijena mjesečne pretplate u centima (za prijedlog povrata)', '399'),
  ('abo_preis_jahr_cent',  '2999', 'zahl', 'abo', 66, 'cijena godišnje pretplate u centima (za prijedlog povrata)', '2999')
on conflict (schluessel) do update set typ = excluded.typ, bereich = excluded.bereich, reihenfolge = excluded.reihenfolge,
  hinweis = excluded.hinweis, standard = excluded.standard;

-- ---------- 2. popis povrata ----------
create table if not exists public.erstattungen (
  id bigint generated always as identity primary key,
  am timestamptz not null default now(),
  quelle text not null check (quelle in ('spieler', 'admin')),   -- spieler = račun / pretplata nestali izvan admina (npr. brisanje iz igre)
  plan text,
  periode_bis timestamptz,
  tage_rest integer,
  tage_periode integer,
  preis_cent integer,
  vorschlag_cent integer,
  paddle_kunde text,
  paddle_abo text,
  status text not null default 'offen' check (status in ('offen', 'erledigt')),
  betrag_cent integer,                   -- stvarno vraćeno
  ref text,                              -- oznaka povrata u Paddleu
  notiz text,
  erledigt_am timestamptz,
  erledigt_von uuid
);
alter table public.erstattungen enable row level security;
revoke all on table public.erstattungen from public, anon, authenticated;
comment on table public.erstattungen is '45-02c2d: povrati razmjernog dijela pretplate pri brisanju računa (povrat se radi u Paddleu, ovdje evidencija)';

-- prijedlog: cijena × neiskorišteni dani / dani razdoblja (razdoblje = mjesec ili godina prije kraja)
create or replace function public.erstattung_vorschlag(p_plan text, p_bis timestamptz)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
           'tage_periode', x.periode,
           'tage_rest', x.rest,
           'preis_cent', x.preis,
           'vorschlag_cent', round(x.preis::numeric * x.rest / x.periode)::integer)
    from (select greatest(1, (p_bis::date - (p_bis - case when p_plan = 'jahr' then interval '1 year' else interval '1 month' end)::date)) as periode,
                 greatest(0, least((p_bis::date - (p_bis - case when p_plan = 'jahr' then interval '1 year' else interval '1 month' end)::date),
                                   (p_bis::date - (now())::date))) as rest,
                 public.fs_wert(case when p_plan = 'jahr' then 'abo_preis_jahr_cent' else 'abo_preis_monat_cent' end)::integer as preis) x;
$$;
revoke all on function public.erstattung_vorschlag(text, timestamptz) from public, anon, authenticated;

-- redak aktivne plaćene pretplate nestaje (brisanje računa) → povrat na popis, osim ako ga je admin već upisao u istoj transakciji
create or replace function public.erstattung_trg_abo()
returns trigger
language plpgsql security definer set search_path = ''
as $$
declare
  v jsonb;
begin
  begin
    if old.entitlement_key = 'abo' and old.source = 'abo' and old.status in ('active', 'grace') and old.ends_at > now()
       and coalesce(current_setting('wieweit.erstattung_erfasst', true), '') <> '1' then
      v := public.erstattung_vorschlag(old.plan, old.ends_at);
      insert into public.erstattungen (quelle, plan, periode_bis, tage_rest, tage_periode, preis_cent, vorschlag_cent, paddle_kunde, paddle_abo)
      values ('spieler', old.plan, old.ends_at, (v ->> 'tage_rest')::integer, (v ->> 'tage_periode')::integer, (v ->> 'preis_cent')::integer,
              (v ->> 'vorschlag_cent')::integer, old.external_customer_id, old.external_subscription_id);
    end if;
  exception when others then
    -- evidencija povrata nikad ne smije spriječiti brisanje računa
    perform public.fs_fehler(null, 'erstattung', sqlerrm);
  end;
  return old;
end;
$$;
revoke all on function public.erstattung_trg_abo() from public, anon, authenticated;
drop trigger if exists erstattung_abo on public.entitlements;
create trigger erstattung_abo before delete on public.entitlements
  for each row execute function public.erstattung_trg_abo();

-- ---------- 3. prije brisanja ----------
create or replace function public.admin_loeschen_info(p_user uuid)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  pr public.profiles;
  e public.entitlements;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into pr from public.profiles where id = p_user;
  if not found then return null; end if;
  select x.* into e from public.entitlements x
   where x.user_id = p_user and x.entitlement_key = 'abo' and x.source = 'abo' and x.status in ('active', 'grace') and x.ends_at > now()
   order by x.ends_at desc limit 1;
  return jsonb_build_object(
    'bestaetigung', coalesce(pr.spitzname, 'Gast-' || right(pr.fahrgast_nr, 6)),
    'selbst', p_user = (select auth.uid()),
    'ist_admin', exists (select 1 from public.admins a where a.user_id = p_user),
    'abo', case when e.id is not null then
             jsonb_build_object('plan', e.plan, 'bis', e.ends_at, 'gekuendigt', e.cancel_at is not null,
                                'paddle_kunde', e.external_customer_id, 'paddle_abo', e.external_subscription_id)
             || public.erstattung_vorschlag(e.plan, e.ends_at) end,
    'paket_rest', (select coalesce(sum(f.rest), 0) from public.fahrscheine f where f.user_id = p_user and f.art = 'paket' and f.rest > 0));
end;
$$;

-- ---------- 4. brisanje ----------
-- p_grund: 'wunsch' (zahtjev igrača) | 'verstoss' (krajnja mjera nakon blokade)
create or replace function public.admin_spieler_loeschen(p_user uuid, p_bestaetigung text, p_grund text, p_abo_gekuendigt boolean,
                                                         p_erstattung_cent integer, p_ref text, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  pr public.profiles;
  e public.entitlements;
  v_abo boolean;
  v_eingabe text := lower(btrim(coalesce(p_bestaetigung, '')));
  v_ref text := nullif(btrim(coalesce(p_ref, '')), '');
  v_notiz text := nullif(btrim(coalesce(p_notiz, '')), '');
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_user = (select auth.uid()) then raise exception 'admin:selbst'; end if;
  if exists (select 1 from public.admins a where a.user_id = p_user) then raise exception 'admin:ist_admin'; end if;
  if p_grund is null or p_grund not in ('wunsch', 'verstoss') then raise exception 'admin:grund'; end if;
  select * into pr from public.profiles where id = p_user for update;
  if not found then raise exception 'admin:unbekannt'; end if;
  -- potvrda: Spitzname, „Gast-123456“ ili cijeli Gast-broj (bez razlike velikih i malih slova)
  if v_eingabe = '' or not (v_eingabe = any (array[lower(coalesce(pr.spitzname, '')), 'gast-' || coalesce(right(pr.fahrgast_nr, 6), ''),
                                                 coalesce(pr.fahrgast_nr, '')])) then
    raise exception 'admin:bestaetigung';
  end if;

  select x.* into e from public.entitlements x
   where x.user_id = p_user and x.entitlement_key = 'abo' and x.source = 'abo' and x.status in ('active', 'grace') and x.ends_at > now()
   order by x.ends_at desc limit 1;
  v_abo := e.id is not null;
  if v_abo then
    -- pretplata koja nije otkazana nastavila bi se naplaćivati računu koji više ne postoji
    if e.cancel_at is null and not coalesce(p_abo_gekuendigt, false) then raise exception 'admin:abo_laeuft'; end if;
    if p_erstattung_cent is null or p_erstattung_cent < 0 then raise exception 'admin:erstattung'; end if;
    if p_erstattung_cent > 0 and v_ref is null then raise exception 'admin:erstattung_ref'; end if;
    v := public.erstattung_vorschlag(e.plan, e.ends_at);
    insert into public.erstattungen (quelle, plan, periode_bis, tage_rest, tage_periode, preis_cent, vorschlag_cent, paddle_kunde, paddle_abo,
                                     status, betrag_cent, ref, notiz, erledigt_am, erledigt_von)
    values ('admin', e.plan, e.ends_at, (v ->> 'tage_rest')::integer, (v ->> 'tage_periode')::integer, (v ->> 'preis_cent')::integer,
            (v ->> 'vorschlag_cent')::integer, e.external_customer_id, e.external_subscription_id,
            'erledigt', p_erstattung_cent, v_ref, v_notiz, now(), (select auth.uid()));
    perform set_config('wieweit.erstattung_erfasst', '1', true);   -- okidač ne upisuje isti povrat još jednom
  end if;

  -- DSGVO: dnevnik ne čuva osobne podatke obrisanog igrača (ostaje: kada, tko, koja radnja)
  update public.admin_protokoll a
     set ziel_user = null, ziel = 'gelöscht', daten = a.daten - 'alt' - 'neu'
   where a.ziel_user = p_user;
  perform public.admin_protokoll_schreiben('konto_geloescht', null, 'gelöscht',
    jsonb_build_object('grund', p_grund, 'abo', v_abo, 'erstattung_cent', case when v_abo then p_erstattung_cent end, 'ref', v_ref, 'notiz', v_notiz));

  delete from auth.users u where u.id = p_user;        -- kaskadno: profil, vožnje, Bahnpunkte, Erfolge, Fahrscheine, članstva
  delete from public.profiles p where p.id = p_user;   -- ako profil nije imao korisnika u auth
  return jsonb_build_object('geloescht', true, 'abo', v_abo);
end;
$$;

-- ---------- 5. popis povrata ----------
create or replace function public.admin_erstattungen(p_alle boolean default false)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(to_jsonb(x) order by (x.status = 'offen') desc, x.id desc), '[]'::jsonb)
            from (select r.id, r.am, r.quelle, r.plan, r.periode_bis, r.tage_rest, r.tage_periode, r.preis_cent, r.vorschlag_cent,
                         r.paddle_kunde, r.paddle_abo, r.status, r.betrag_cent, r.ref, r.notiz, r.erledigt_am
                    from public.erstattungen r
                   where coalesce(p_alle, false) or r.status = 'offen' or r.am > now() - interval '30 days'
                   order by r.id desc limit 100) x);
end;
$$;

create or replace function public.admin_erstattung_erledigen(p_id bigint, p_betrag_cent integer, p_ref text, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_ref text := nullif(btrim(coalesce(p_ref, '')), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_betrag_cent is null or p_betrag_cent < 0 then raise exception 'admin:erstattung'; end if;
  if p_betrag_cent > 0 and v_ref is null then raise exception 'admin:erstattung_ref'; end if;
  update public.erstattungen r
     set status = 'erledigt', betrag_cent = p_betrag_cent, ref = v_ref, notiz = nullif(btrim(coalesce(p_notiz, '')), ''),
         erledigt_am = now(), erledigt_von = (select auth.uid())
   where r.id = p_id and r.status = 'offen';
  if not found then raise exception 'admin:unbekannt'; end if;
  perform public.admin_protokoll_schreiben('erstattung', null, 'Erstattung #' || p_id,
    jsonb_build_object('erstattung_cent', p_betrag_cent, 'ref', v_ref));
  return jsonb_build_object('erledigt', true);
end;
$$;

revoke all on function public.admin_loeschen_info(uuid), public.admin_spieler_loeschen(uuid, text, text, boolean, integer, text, text),
  public.admin_erstattungen(boolean), public.admin_erstattung_erledigen(bigint, integer, text, text) from public, anon;
grant execute on function public.admin_loeschen_info(uuid), public.admin_spieler_loeschen(uuid, text, text, boolean, integer, text, text),
  public.admin_erstattungen(boolean), public.admin_erstattung_erledigen(bigint, integer, text, text) to authenticated, service_role;

-- provjera:
--   select schluessel, wert from public.fahrschein_einstellungen where schluessel like 'abo_preis%';
--   select public.erstattung_vorschlag('monat', now() + interval '12 days');   -- oko 12 / 30 dana × 399 = ~160 centi
--   select public.erstattung_vorschlag('jahr', now() + interval '200 days');   -- oko 200 / 365 × 2999 = ~1643 centa
--   nakon brisanja testnog računa u adminu:  select * from public.erstattungen order by id desc limit 5;
--                                           select am, aktion, ziel, daten from public.admin_protokoll order by id desc limit 5;
