# Primjena izmjena (edits/<g>.txt) na de-DE/<g>.tsv
# Sintaksa:
#   Q <frage> [P|F]        P = zamijeni pv svih aktivnih odgovora (opći pojmovi), zadano C;  F = popuni samo odgovore bez pv (zadano E)
#   <T>: s1 s2 ...         razina A–F za sufikse (001 …)
#   - s1 s2 : razlog       ukloni (aenderung=entfernen, šifra ostaje zauzeta)
#   + Name | alias1;alias2 | T     novi odgovor (nova šifra = max+1)
#   al s | alias1;alias2   dodaj aliase
import sys,re,statistics
D='C:/B_U_26/wieweit-eu/B_App/content/klassifikation/de-DE'
TP={'A':20000,'B':6000,'C':2000,'D':600,'E':150,'F':40}
def run(g):
    lines=[l.rstrip('\n').split('\t') for l in open(f'{D}/_izvoz/{g}.tsv',encoding='utf-8')]
    hdr=lines[0]; body=lines[1:]
    # struktura: po pitanju
    order=[]; Q={}
    for p in body:
        if p[0]=='#': order.append(p[1]); Q[p[1]]={'h':p,'r':[]}; continue
        p+=['']*(8-len(p)); Q[p[0]]['r'].append(p)
    ed=[l.rstrip('\n') for l in open(f'{D}/izmjene/{g}.txt',encoding='utf-8') if l.strip() and not l.startswith('//')]
    cur=None; mode=None; tiers={}
    def finish():
        if not cur: return
        R=Q[cur]['r']; act=[r for r in R if r[6] not in('inaktiv','entfernen','neu')]
        if mode=='P':
            for r in act:
                t=tiers.get(r[1][-3:],'C'); old=f"alt_pv={r[4]} {r[5]}".strip()
                r[4]=str(TP[t]); r[5]='claude'; r[6]=(r[6]+'+pv') if r[6]!='bestand' else 'pv'
                r[7]=(r[7]+'; ' if r[7] else '')+old
        elif mode=='F':
            known=sorted(int(r[4]) for r in act if r[4] and int(r[4])>1 and r[5]!='claude')
            def pct(q):
                if not known: return TP['E']
                return known[min(len(known)-1,int(q*len(known)))]
            TF={'A':pct(.9),'B':pct(.7),'C':pct(.5),'D':pct(.3),'E':pct(.1),'F':max(1,known[0]//2) if known else 40}
            for r in act:
                miss = (not r[4]) or int(r[4])<=1
                s=r[1][-3:]
                if miss or s in tiers:
                    t=tiers.get(s,'E'); old=f"alt_pv={r[4]} {r[5]}".strip()
                    r[4]=str(TF[t]); r[5]='claude'; r[6]=(r[6]+'+pv') if r[6]!='bestand' else 'pv'
                    r[7]=(r[7]+'; ' if r[7] else '')+old
    for l in ed:
        m=re.match(r'^Q\s+(\S+)\s*([PF]?)',l)
        if m:
            finish(); cur=m.group(1); mode=m.group(2) or None; tiers={}
            assert cur in Q, cur; continue
        m=re.match(r'^([A-F]):\s*(.*)$',l)
        if m:
            for s in m.group(2).split(): tiers[s]=m.group(1)
            continue
        if l.startswith('- '):
            sx,_,why=l[2:].partition(':')
            for s in sx.split():
                hit=[r for r in Q[cur]['r'] if r[1].endswith('_'+s)]; assert hit,(cur,s)
                for r in hit: r[6]='entfernen'; r[7]=(r[7]+'; ' if r[7] else '')+why.strip()
            continue
        if l.startswith('+ '):
            parts=[x.strip() for x in l[2:].split('|')]
            name=parts[0]; al=parts[1] if len(parts)>1 else ''; t=parts[2] if len(parts)>2 else 'C'
            R=Q[cur]['r']
            if any(r[2].lower()==name.lower() for r in R): print('DUPLIKAT',cur,name); continue
            mx=max(int(r[1].split('_')[1]) for r in R) if R else 0
            code=f"{cur}_{mx+1:03d}"
            if mode=='P' or mode is None: pv=TP[t]
            else:
                known=sorted(int(r[4]) for r in R if r[4] and int(r[4])>1 and r[5]!='claude')
                q={'A':.9,'B':.7,'C':.5,'D':.3,'E':.1,'F':0}[t]
                pv=known[min(len(known)-1,int(q*len(known)))] if known else TP[t]
            R.append([cur,code,name,al.replace(';','|'),str(pv),'claude','neu',''])
            continue
        m=re.match(r'^al\s+(\d{3})\s*\|\s*(.*)$',l)
        if m:
            hit=[r for r in Q[cur]['r'] if r[1].endswith('_'+m.group(1))]; assert hit,(cur,m.group(1))
            r=hit[0]; ex=[a for a in r[3].split('|') if a]
            for a in m.group(2).split(';'):
                a=a.strip()
                if a and a not in ex: ex.append(a)
            r[3]='|'.join(ex); r[6]=(r[6]+'+alias') if r[6]!='bestand' else 'alias'
            continue
        raise SystemExit('nepoznat redak: '+l)
    finish()
    with open(f'{D}/{g}.tsv','w',encoding='utf-8',newline='\n') as f:
        f.write('\t'.join(hdr)+'\n')
        for c in order:
            f.write('\t'.join(Q[c]['h'])+'\n')
            for r in Q[c]['r']: f.write('\t'.join(r)+'\n')
for g in sys.argv[1:]: run(g); print('ok',g)
