import sys,csv
D='C:/B_U_26/wieweit-eu/B_App/content/klassifikation/de-DE'
def view(g, only=None):
    cur=None; buf=[]
    def flush():
        if cur: print(cur[0],cur[1]); print('  '+' · '.join(buf))
    for l in open(f'{D}/{g}.tsv',encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if p[0]=='frage_code': continue
        if p[0]=='#':
            flush(); cur=(p[1],p[2]); buf=[]
            if only and p[1] not in only: cur=None
            continue
        if not cur or p[6]=='inaktiv': continue
        pv=p[4]; q=p[5]
        pvs='?' if (not pv or int(pv)<=1) else (str(int(pv)) if int(pv)<1000 else f"{int(pv)//1000}k")
        if q=='claude': pvs+='c'
        buf.append(f"{p[1][-3:]} {p[2]} {pvs}")
    flush()
for g in sys.argv[1:]: view(g)
