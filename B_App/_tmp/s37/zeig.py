import sys,re
p=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
L=open(p,encoding='utf-8').read().split('\n')
for i,l in enumerate(L[a-1:b],a):
    s=l.strip()
    if not s or s.startswith('//') or s.startswith('import ') or s.startswith('{/*'): continue
    print(f"{i}:{l.rstrip()[:230]}")
