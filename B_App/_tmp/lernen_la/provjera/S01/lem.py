# distractor code vs. fixed Latin word: list pairs whose stems differ
import re,sys
sys.path.insert(0,'.')
import la
w=la.rijeci()
for i in 'S01','S02','S03':
    f={r[1]:r for r in la.tsv(la.D/'izlaz'/f'{i}.tsv')}
    f.update({r[1]:r for r in la.tsv(la.D/'ispravci_S'/f'{i}.tsv')})
    for k,r in f.items():
        if r[0]=='S':
            for x in r[3].split('|')+[k[:9]+':'+re.search(r'\{(.+?)\}',r[2])[1]]:
                c,o=x.split(':'); l=w[c][1]
                if o.lower()!=l.lower(): print(k,l,'->',o)
