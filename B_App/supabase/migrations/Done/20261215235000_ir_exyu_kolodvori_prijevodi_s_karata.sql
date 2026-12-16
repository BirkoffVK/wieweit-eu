-- IR-EXYU (15. 12. 2026): opisi kolodvora na svim jezicima preuzeti s karata država (IR reciklira kolodvore).
-- Par = isti ort i isti tekst na karti države (BA, HR, ME, MK, RS, SI, XK); dodaju se jezici kojih na IR karti nema ili su prazni.
begin;
with ir as (select ort, text from public.netz_texte where karta = 'IR-EXYU' and text <> ''),
par as (select distinct i.ort, n.karta from ir i
          join public.netz_texte n on n.karta not like 'IR-%' and n.ort = i.ort and n.text = i.text)
insert into public.netz_texte (karta, ort, sprache, gruss, text, qa)
select 'IR-EXYU', n.ort, n.sprache, '', n.text, 'ki'
  from par p join public.netz_texte n on n.karta = p.karta and n.ort = p.ort
 where n.text <> ''
on conflict (karta, ort, sprache) do update set text = excluded.text, geaendert = now()
 where coalesce(public.netz_texte.text, '') = '';
commit;
