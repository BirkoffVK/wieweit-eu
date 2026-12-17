-- Sprint 97-00 (Kresimir 17. 12. 2026): težina nacionalnih pitanja ed_03.
-- katalog_fragen_spiel rangira težinu unutar cijelog izvora (KO + nac zajedno), pa nacionalna pitanja ispadaju teška.
-- Ovdje se nacionalnim pitanjima zadaje meta.schwierigkeit rangom UNUTAR izvora i područja, samo među nac pitanjima,
-- u omjeru dnevnog paketa 5 lakih : 2 srednja : 1 teško (redoslijed kao u pogledu: leichtigkeit, medijan top-5 pv, šifra).
-- Postojeći paketi se ne mijenjaju; vrijedi za pakete koji se slože nakon ovoga. KO i IR se ne diraju.

with top5 as (
  select a.zielgruppe, a.frage_code code, (array_agg(t.pv_monat order by t.pv_monat desc))[1:5] pv
    from public.katalog_antworten a
    join public.katalog_fragen f0 on f0.edition = a.edition and f0.zielgruppe = a.zielgruppe and f0.code = a.frage_code
    left join public.zielgruppen z on z.id = f0.zielgruppe
    join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code
                                        and t.sprache = coalesce(z.sprache, 'de')
   where a.edition = '03' and f0.razina like 'nac:%' and t.pv_monat is not null
   group by 1, 2
), rang as (
  select f.kat_id,
         (row_number() over (partition by f.zielgruppe, coalesce(f.bereich, g.bereich)
            order by f.leichtigkeit desc, coalesce(p.pv[cardinality(p.pv) / 2 + 1], 0) desc, f.code)::numeric - 0.5)
          / count(*) over (partition by f.zielgruppe, coalesce(f.bereich, g.bereich)) as p
    from public.katalog_fragen f
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join top5 p on p.zielgruppe = f.zielgruppe and p.code = f.code
   where f.edition = '03' and f.razina like 'nac:%' and f.status = 'bereit' and f.aktiv and f.leichtigkeit is not null
), novo as (
  select kat_id, case when p < 5.0 / 8 then 'leicht' when p < 7.0 / 8 then 'mittel' else 'schwer' end as s
    from rang
)
update public.katalog_fragen f
   set meta = coalesce(f.meta, '{}'::jsonb) || jsonb_build_object('schwierigkeit', n.s)
  from novo n
 where f.kat_id = n.kat_id
   and f.meta ->> 'schwierigkeit' is distinct from n.s;
