-- Sprint 98-01 (Kresimir 17. 12. 2026): katalog_fragen_spiel – isti stupci, isti rezultat, drugi redoslijed spoja.
-- Staro: top5 je spajao pitanja izvora s tekstovima odgovora samo po (izdanje, izvor, jezik) → za jedan izvor desetke milijuna
-- međuredaka (hr-HR 13,9 mil., 6,6 s). Novo: katalog_antworten → zielgruppen → katalog_antworten_text po šifri odgovora
-- (jedan izvor 0,25 s). Provjereno prije zamjene: 0 razlika u svim retcima.

create or replace view public.katalog_fragen_spiel as
with top5 as (
  select a.edition, a.zielgruppe, a.frage_code as code,
         (array_agg(t.pv_monat order by t.pv_monat desc))[1:5] as pv
    from public.katalog_antworten a
    left join public.zielgruppen z on z.id = a.zielgruppe
    join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code
                                       and t.sprache = coalesce(z.sprache, 'de'::text)
   where t.pv_monat is not null
   group by a.edition, a.zielgruppe, a.frage_code
), rang as (
  select f_1.edition, f_1.zielgruppe, f_1.code,
         (row_number() over (partition by f_1.zielgruppe, f_1.edition
            order by f_1.leichtigkeit desc, coalesce(p.pv[cardinality(p.pv) / 2 + 1], 0) desc, f_1.code)::numeric - 0.5)
         / count(*) over (partition by f_1.zielgruppe, f_1.edition)::numeric as p
    from public.katalog_fragen f_1
    left join top5 p on p.edition = f_1.edition and p.zielgruppe = f_1.zielgruppe and p.code = f_1.code
   where f_1.leichtigkeit is not null and f_1.status = 'bereit'::text and f_1.freigabe and f_1.aktiv
)
select f.kat_id,
       f.edition,
       f.code,
       coalesce(f.bereich, g.bereich) as bereich,
       coalesce(f.meta ->> 'schwierigkeit'::text,
         case
           when r.p is null then 'mittel'::text
           when r.p < (4.0 / 7::numeric) then 'leicht'::text
           when r.p < (6.0 / 7::numeric) then 'mittel'::text
           else 'schwer'::text
         end) as stufe,
       f.untergruppe as basis,
       f.kurzliste,
       coalesce(f.typ, 'geschlossen'::text) as typ,
       f.zielgruppe
  from public.katalog_fragen f
  left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
  left join rang r on r.edition = f.edition and r.zielgruppe = f.zielgruppe and r.code = f.code
 where f.status = 'bereit'::text and f.freigabe and f.aktiv;
