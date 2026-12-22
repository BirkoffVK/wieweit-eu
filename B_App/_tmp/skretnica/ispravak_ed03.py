# Sprint 99-04, ispravak: u ed_03 šifre prijevoda nisu iste kao u GB3 (redni broj je pomaknut), pa se oznaka za Skretnicu prenosi po pruefung.izvor_gb = pruefung.izvor_odgovor.
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools' / 'izdanje'))
import zajednicko as z
MIG = Path(__file__).resolve().parents[2] / 'supabase' / 'migrations'
ZG = [r['z'] for r in z.upit("select distinct zielgruppe z from public.duell_izdanje_status where edition='ed_03' and zielgruppe <> 'en-GB' order by 1")]
JEZ = [r['j'] for r in z.upit("select distinct sprache j from public.zielgruppen where id in (" + ','.join(f"'{x}'" for x in ZG) + ") order by 1")]
n = 0
def dat(ime, t):
    global n
    n += 1
    (MIG / f'20261222120000_99_06_{n:03d}_{ime}.sql').write_text(f'-- Sprint 99-06: {ime} (B_App/_tmp/skretnica/ispravak_ed03.py)\n{t}\n', encoding='utf-8')
for zg in ZG:
    dat('ed03_' + zg, f"""drop table if exists pg_temp.w;
create temp table w as
with g as (select f.pruefung->>'izvor_odgovor' k, min(f.id) id from public.duell_fragen f
            where f.zielgruppe = 'en-GB' and f.edition = 'ed_03' group by 1 having count(*) = 1),
     v as (select t.id t_id, g.id s_id from public.duell_fragen t left join g on g.k = t.pruefung->>'izvor_gb'
            where t.zielgruppe = '{zg}' and t.edition = 'ed_03')
select v.t_id, case when (select o.nr from public.duell_optionen o where o.frage_id = v.s_id and o.richtig limit 1)
                       = (select o.nr from public.duell_optionen o where o.frage_id = v.t_id and o.richtig limit 1) then v.s_id end s_id from v;
create index on w (t_id);
analyze w;
update public.duell_fragen t set weiche_grund = s.weiche_grund
  from w left join public.duell_fragen s on s.id = w.s_id
 where t.id = w.t_id and t.weiche_grund is distinct from s.weiche_grund;
update public.duell_optionen t set weiche = s.weiche
  from w join public.duell_optionen o on o.frage_id = w.t_id and not o.richtig
         left join public.duell_optionen s on s.frage_id = w.s_id and s.nr = o.nr and not s.richtig
 where t.code = o.code and t.weiche is distinct from s.weiche;""")
for j in JEZ:
    dat('osvjezi_' + j, f"select public.weiche_fragen_auffrischen('{j}');")
print(len(ZG), 'skupina', len(JEZ), 'jezika', n, 'datoteka')
