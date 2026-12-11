-- Sprint 80-03 (Kresimir 11. 12. 2026): švicarski njemački ch → chd (nakon deploya 80-02). Jedna transakcija.
begin;
set local statement_timeout = '20min';

-- kod igre i paketa slijede jezik – provjere privremeno van, vraćaju se na kraju
alter table public.igre drop constraint igre_kod_slozen;
alter table public.pakete drop constraint pakete_kod_jezik;

-- jezik (kaskada: igre, karte, pakete.jezik, journeys, duelle, gruppen_duelle)
update public.jezici set kod = 'chd' where kod = 'ch';

-- paketi ch-P… → chd-P… (kaskada: daily_offers.paket, journeys.paket)
update public.pakete set kod = 'chd' || substr(kod, 3) where kod like 'ch-P%';

-- igra IG006-K-CH-L-ch → …-chd (kaskada: daily_offers, journeys, profiles, ligen, duelle …)
update public.igre
   set kod = kod || 'd',
       kurz = replace(kurz, kod, kod || 'd'),
       naziv = replace(naziv, kod, kod || 'd')
 where jezik = 'chd' and kod like '%-L-ch';

-- spremljeni dani: šifra igre i paketa u JSON-u
update public.daily_offers
   set public_day = replace(replace(public_day::text, '"IG006-K-CH-L-ch"', '"IG006-K-CH-L-chd"'), '"ch-P', '"chd-P')::jsonb
 where igra = 'IG006-K-CH-L-chd';
update public.daily_offer_content c
   set full_day = replace(replace(c.full_day::text, '"IG006-K-CH-L-ch"', '"IG006-K-CH-L-chd"'), '"ch-P', '"chd-P')::jsonb
  from public.daily_offers d
 where d.id = c.daily_offer_id and d.igra = 'IG006-K-CH-L-chd';

alter table public.igre add constraint igre_kod_slozen
  check (kod = 'IG' || lpad(nr::text, 3, '0') || '-K-' || karta || '-L-' || jezik);
alter table public.pakete add constraint pakete_kod_jezik check (split_part(kod, '-P', 1) = jezik);

-- sadržaj
update public.zielgruppen set sprache = 'chd' where sprache = 'ch';
update public.katalog_fragen_text set sprache = 'chd' where sprache = 'ch';
update public.katalog_antworten_text set sprache = 'chd' where sprache = 'ch';
update public.netz_texte set sprache = 'chd' where sprache = 'ch';
update public.duell_fragen set sprache = 'chd' where sprache = 'ch';
update public.duell_texte set sprache = 'chd' where sprache = 'ch';

-- duel: izvor de-CH → jezik chd
do $$
declare d text := pg_get_functiondef('public.duell_quelle_jezik'::regproc);
begin
  if position('''ch''' in d) = 0 then raise exception '80-03: duell_quelle_jezik bez ''ch'''; end if;
  execute replace(d, '''ch''', '''chd''');
end $$;

commit;
