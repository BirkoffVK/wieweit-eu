# hr-HR ed_02 → SQL (jedna transakcija): kopija pitanja de-DE → hr-HR, hr nazivi i aliasi, isključeni odgovori, nova pitanja grupe 01.
# Ulaz: _izvoz/<g>.tsv (stanje baze), <g>.tsv (nakon apply.py), neu/01_hr.txt.  Izlaz: supabase/migrations/<ime>.sql
import sys,glob,re,os
sys.stdout.reconfigure(encoding='utf-8')
D='C:/B_U_26/wieweit-eu/B_App/content/klassifikation/hr-HR'
OUT='C:/B_U_26/wieweit-eu/B_App/supabase/migrations/20261207200000_hrhr_ed02.sql'
TP={'A':20000,'B':6000,'C':2000,'D':600,'E':150,'F':40}

def q(s): return "'"+s.replace("'","''")+"'"
def arr(a): return 'array['+','.join(q(x) for x in a)+']::text[]' if a else "'{}'::text[]"

kopija=[]; upd=[]; aus=[]; ftext=[]
for g in sorted(os.path.basename(f)[:2] for f in glob.glob(f'{D}/_izvoz/*.tsv')):
    alt={}
    for l in open(f'{D}/_izvoz/{g}.tsv',encoding='utf-8').read().splitlines()[1:]:
        p=l.split('\t')
        if p[0]=='#': alt['#'+p[1]]=p[3]; continue
        alt[p[1]]=(p[2],p[6],[a for a in p[7].split('|') if a])
    for l in open(f'{D}/{g}.tsv',encoding='utf-8').read().splitlines()[1:]:
        p=l.split('\t')
        if p[0]=='#':
            if p[5].startswith('NE_KOPIRATI'): continue
            kopija.append(p[1])
            if p[3]!=alt['#'+p[1]]: ftext.append((p[1],p[3]))
            continue
        code,aktiv,hr=p[1],p[2],p[4]; al=[a for a in p[5].split('|') if a]
        a_aktiv,a_hr,a_al=alt[code]
        if a_aktiv=='1' and aktiv=='0': aus.append(code)
        if aktiv=='1' and (hr!=a_hr or al!=a_al):
            assert hr, code
            upd.append((code,hr,al))

# nova pitanja
neu=[]; cur=None
for l in open(f'{D}/neu/01_hr.txt',encoding='utf-8').read().splitlines():
    if not l.strip() or l.startswith('//'): continue
    p=[x.strip() for x in l.split('|')]
    if p[0].startswith('Q '):
        cur={'code':p[0][2:].strip(),'ug':p[1],'l':int(p[2]),'gelt':p[3],'de':p[4],'hr':p[5],'en':p[6],'a':[]}; neu.append(cur); continue
    lvl,name=p[0],p[1]; al=[x.strip() for x in (p[2] if len(p)>2 else '').split(';') if x.strip()]
    de=p[3] if len(p)>3 and p[3] else name; en=p[4] if len(p)>4 and p[4] else name
    assert lvl in TP,(cur['code'],l)
    cur['a'].append((lvl,name,al,de,en))

L=[]; w=L.append
w('-- hr-HR ed_02 (Claude 7. 12. 2026): prva ciljna skupina nakon de-DE. Izvor: B_App/content/klassifikation/hr-HR/ (README, izmjene/, neu/).')
w('--   1) kopija %d pitanja de-DE ed_02 → hr-HR (svi tekstovi i odgovori, bez odobrenja, qa neu); 9 pitanja ne pokriva Hrvatsku (K1) → ne kopiraju se' % len(kopija))
w('--   2) hr nazivi i aliasi: %d odgovora (ispravci prijevoda, hr aliasi, 85 novih prijevoda); svi hr tekstovi hr-HR → qa claude_1' % len(upd))
w('--   3) %d odgovora isključeno u hr-HR (isti pojam na hrvatskom kao drugi odgovor; šifra ostaje)' % len(aus))
w('--   4) %d nova pitanja grupe 01 samo za hr-HR (hrvatska geografija), njemački izvornik + hr + en, posjećenost = procjena A–F' % len(neu))
w('begin;')
w('')
w('-- 1) kopija (kao admin_ed_kopieren, bez provjere admina)')
w('create temp table hr_kopija (code text primary key) on commit drop;')
w('insert into hr_kopija values '+','.join(f'({q(c)})' for c in kopija)+';')
w("""insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,
       status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa, aktiv, geaendert, quelle_sprache)
select f.edition, 'hr-HR', f.code, f.gruppe, f.untergruppe, f.bereich, f.typ, f.komplett, f.kurzliste, f.modus, f.status, false,
       f.status_katalog, f.leichtigkeit, f.geltung, f.antworten_art, f.vorlage, f.quelle, f.stand, f.entstanden, f.meta, 1, 'neu', f.aktiv, now(), f.quelle_sprache
  from public.katalog_fragen f join hr_kopija k on k.code = f.code where f.zielgruppe = 'de-DE' and f.edition = '02';
insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
select t.edition, 'hr-HR', t.code, t.sprache, t.frage, t.grenzen, t.frage_quelle, 1, t.qa, now()
  from public.katalog_fragen_text t join hr_kopija k on k.code = t.code where t.zielgruppe = 'de-DE' and t.edition = '02';
insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
select a.edition, 'hr-HR', a.code, a.frage_code, a.status, a.jackpot, a.neu, 1, a.qa, a.aktiv, now(), a.quelle_sprache
  from public.katalog_antworten a join hr_kopija k on k.code = a.frage_code where a.zielgruppe = 'de-DE' and a.edition = '02';
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis,
       pv_zeitraum, pv_excel, version, qa, geaendert)
select t.edition, 'hr-HR', t.code, t.sprache, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, 1, t.qa, now()
  from public.katalog_antworten_text t
  join public.katalog_antworten a on a.edition = t.edition and a.zielgruppe = t.zielgruppe and a.code = t.code
  join hr_kopija k on k.code = a.frage_code
 where a.zielgruppe = 'de-DE' and a.edition = '02';""")
w('')
w('-- 2) hr nazivi i aliasi (pv i izvor uvijek iz de retka)')
w('create temp table hr_upd (code text primary key, name text not null, aliase text[] not null) on commit drop;')
for i in range(0,len(upd),400):
    w('insert into hr_upd values\n'+',\n'.join(f'({q(c)},{q(n)},{arr(a)})' for c,n,a in upd[i:i+400])+';')
w("""insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, version, qa, geaendert)
select '02', 'hr-HR', u.code, 'hr', u.name, u.aliase, d.pv_monat, d.pv_quelle, d.pv_hinweis, d.pv_zeitraum, 1, 'claude_1', now()
  from hr_upd u join public.katalog_antworten_text d on d.edition = '02' and d.zielgruppe = 'hr-HR' and d.code = u.code and d.sprache = 'de'
on conflict (edition, zielgruppe, code, sprache) do update
   set name = excluded.name, aliase = excluded.aliase, qa = 'claude_1', version = t.version + 1, geaendert = now();
update public.katalog_antworten_text set qa = 'claude_1', geaendert = now()
 where edition = '02' and zielgruppe = 'hr-HR' and sprache = 'hr' and qa <> 'claude_1';""")
for c,t in ftext:
    w(f"update public.katalog_fragen_text set frage = {q(t)}, version = version + 1, geaendert = now() where edition = '02' and zielgruppe = 'hr-HR' and code = {q(c)} and sprache = 'hr';")
w("update public.katalog_fragen_text set qa = 'claude_1' where edition = '02' and zielgruppe = 'hr-HR' and sprache = 'hr';")
w('')
w('-- 3) isključeni odgovori u hr-HR')
w("update public.katalog_antworten set aktiv = false, status = 'Neaktivno', version = version + 1, geaendert = now()\n where edition = '02' and zielgruppe = 'hr-HR' and code = any ("+arr(aus)+');')
w('')
w('-- 4) nova pitanja grupe 01 (samo hr-HR)')
for f in neu:
    c=f['code']
    w(f"""insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, status, freigabe, status_katalog, leichtigkeit, geltung, antworten_art,
       quelle, stand, entstanden, meta, version, qa, aktiv, geaendert, quelle_sprache)
values ('02', 'hr-HR', {q(c)}, '01', {q(f['ug'])}, 'bereit', false, 'Spremno', {f['l']}, {q(f['gelt'])}, 'universal',
        'claude 2026-12-07 hr-HR', '2026-12-07', '{{"skupina": "hr-HR"}}'::jsonb, '{{}}'::jsonb, 1, 'neu', true, now(), 'de');""")
    w("insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, frage_quelle, version, qa, geaendert) values\n"
      f"  ('02', 'hr-HR', {q(c)}, 'de', {q(f['de'])}, {q(f['de'])}, 1, 'neu', now()),\n"
      f"  ('02', 'hr-HR', {q(c)}, 'hr', {q(f['hr'])}, null, 1, 'claude_1', now()),\n"
      f"  ('02', 'hr-HR', {q(c)}, 'en', {q(f['en'])}, null, 1, 'claude_1', now());")
    rows=[]; trows=[]
    for i,(lvl,name,al,de,en) in enumerate(f['a'],1):
        ac=f'{c}_{i:03d}'
        rows.append(f"('02', 'hr-HR', {q(ac)}, {q(c)}, 'Aktivno', false, 'ed02', 1, 'neu', true, now(), 'de')")
        for sp,nm,als,qa in (('de',de,[],'neu'),('hr',name,al,'claude_1'),('en',en,[],'claude_1')):
            trows.append(f"('02', 'hr-HR', {q(ac)}, {q(sp)}, {q(nm)}, {arr(als)}, {TP[lvl]}, 'claude', 1, {q(qa)}, now())")
    w('insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache) values\n  '+',\n  '.join(rows)+';')
    w('insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert) values\n  '+',\n  '.join(trows)+';')
w('')
w('select public.katalog_stufen_aktualisieren();')
w('')
w('commit;')
open(OUT,'w',encoding='utf-8',newline='\n').write('\n'.join(L)+'\n')
print('kopija',len(kopija),'upd',len(upd),'aus',len(aus),'fragetext',len(ftext),'neu',len(neu),sum(len(f['a']) for f in neu),'odgovora',
      os.path.getsize(OUT)//1024,'KB')
