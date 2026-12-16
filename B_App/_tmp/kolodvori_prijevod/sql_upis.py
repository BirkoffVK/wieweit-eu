# Upis prijevoda opisa kolodvora u netz_texte (samo novi retci: karta, ort, sprache; gruss prazan, name null, qa 'ki').
import json,glob,os,sys
d=json.load(open('posao.json',encoding='utf-8')); T=d['tekst']
U=json.load(open('tekstovi.json',encoding='utf-8')); ID={t:i for i,t in U.items()}
jezici=sys.argv[1:]
prij={}
for c in jezici:
    for p in glob.glob(f'izlaz/{c}/*.txt'):
        for l in open(p,encoding='utf-8').read().splitlines():
            if '\t' in l:
                i,t=l.split('\t',1); prij[(c,i)]=t.strip()
rows=[]; fali=0
for p in d['posao']:
    if p['c'] not in jezici: continue
    i=ID[T[f"{p['k']}|{p['o']}"]['t']]
    t=prij.get((p['c'],i))
    if not t: fali+=1; continue
    rows.append({'k':p['k'],'o':p['o'],'s':p['c'],'t':t})
print('redaka',len(rows),'fali',fali)
os.makedirs('sql',exist_ok=True)
K=1500; dijelovi=[rows[n:n+K] for n in range(0,len(rows),K)]
oz='_'.join(jezici) if len(jezici)<4 else f'{jezici[0]}_{jezici[-1]}'
for n,ch in enumerate(dijelovi,1):
    data=json.dumps(ch,ensure_ascii=False).replace("'","''")
    open(f'sql/{oz}_{n:02d}.sql','w',encoding='utf-8').write(
"-- Opisi kolodvora: prijevod na jezike igrača (Haiku agenti iz pretplate + Claudeov pregled), 15. 12. 2026.\nbegin;\n"
f"insert into public.netz_texte (karta, ort, sprache, gruss, text, qa)\nselect x.k, x.o, x.s, '', x.t, 'ki' from jsonb_to_recordset('{data}'::jsonb) as x(k text, o text, s text, t text)\n"
"on conflict (karta, ort, sprache) do update set text = excluded.text, geaendert = now() where coalesce(public.netz_texte.text, '') = '';\ncommit;\n")
print(len(dijelovi),'datoteka', [os.path.getsize(f'sql/{oz}_{n:02d}.sql')//1024 for n in range(1,len(dijelovi)+1)])
