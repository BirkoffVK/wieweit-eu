-- 16. 12. 2026 (Kresimir: „popravi sve“): tekstovi kolodvora na IR i KO kartama pod PRAVIM jezikom.
-- Greška u admin_netz_ir_uvoz / admin_netz_dodaj: tekst na jeziku karte države spremao se pod jezik IR karte
-- (IR-APEN `it` = engleski za Maltu, njemački za Ticino; IR-EXYU `hr` = sr/mk/sl/sq; KO-EU `en` = bg/mk/el …),
-- a pravi tekst tog jezika se zbog sukoba nije prenio. Ovdje se svaki jezik ponovno uzima s karte države (isti kolodvor =
-- ista šifra i isti položaj): 1 isti jezik, 2 varijanta → osnovni (chd/at → de, chf → fr, chi → it, us → en …),
-- 3 osnovni → varijanta koju koristi IR karta (it → chi, fr → chf). Naziv (`name`) se ne dira; prazan tekst izvora ne briše ništa.
begin;

create temp table _baza on commit drop as
  select j.kod, coalesce((select b.kod from public.jezici b where b.kod = split_part(j.ui_sprache, '-', 1)), j.kod) as baza
    from public.jezici j;

-- par: kolodvor IR/KO karte → kolodvor karte države
create temp table _par on commit drop as
  select distinct on (i.karta, i.id) i.karta, i.id, n.karta as izvor, n.id as ort
    from public.netz_orte i
    join public.netz_orte n on n.karta !~ '^(IR|KO)-' and n.id = i.id and abs(n.lat - i.lat) < 0.001 and abs(n.lon - i.lon) < 0.001
   where i.karta ~ '^(IR|KO)-'
   order by i.karta, i.id, n.karta;

-- jezici koje IR karta koristi (igre + već postojeći tekstovi)
create temp table _jez on commit drop as
  select karta, jezik from public.igre where karta ~ '^(IR|KO)-' and jezik is not null
  union select distinct karta, sprache from public.netz_texte where karta ~ '^(IR|KO)-';

create temp table _kand on commit drop as
  select distinct on (p.karta, p.id, k.sprache) p.karta, p.id, k.sprache, k.gruss, k.text, k.qa
    from _par p
    join lateral (
      select x.sprache, x.gruss, x.text, x.qa, 1 as prio from public.netz_texte x
       where x.karta = p.izvor and x.ort = p.ort and coalesce(btrim(x.text), '') <> ''
      union all
      select b.baza, x.gruss, x.text, x.qa, 2 from public.netz_texte x join _baza b on b.kod = x.sprache and b.baza <> x.sprache
       where x.karta = p.izvor and x.ort = p.ort and coalesce(btrim(x.text), '') <> ''
      union all
      select v.kod, x.gruss, x.text, x.qa, 3 from public.netz_texte x
        join _baza v on v.baza = x.sprache and v.kod <> x.sprache
        join _jez jz on jz.karta = p.karta and jz.jezik = v.kod
       where x.karta = p.izvor and x.ort = p.ort and coalesce(btrim(x.text), '') <> ''
    ) k on true
   order by p.karta, p.id, k.sprache, k.prio;

insert into public.netz_texte as t (karta, ort, sprache, gruss, text, qa, geaendert)
select karta, id, sprache, gruss, text, qa, now() from _kand
on conflict (karta, ort, sprache) do update set gruss = excluded.gruss, text = excluded.text, qa = excluded.qa, geaendert = now()
 -- zamjenjuje se samo prazan tekst ili tekst koji je kopija teksta DRUGOG jezika s karte države (greška uvoza);
 -- zasebno preveden ispravan tekst IR karte ostaje
 where t.text is distinct from excluded.text
   and (coalesce(btrim(t.text), '') = ''
        or exists (select 1 from _par p
                     join public.netz_texte x on x.karta = p.izvor and x.ort = p.ort and x.text = t.text
                     join _baza b1 on b1.kod = x.sprache
                     join _baza b2 on b2.kod = t.sprache
                    where p.karta = t.karta and p.id = t.ort and b1.baza <> b2.baza));

commit;
