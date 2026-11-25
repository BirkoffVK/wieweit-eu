# svi string literali i JSX tekst s velikim slovom ili umlautom (širi popis od kandidaten.py)
import sys,re
p=sys.argv[1]
L=open(p,encoding='utf-8').read().split('\n')
for i,l in enumerate(L,1):
    s=l.strip()
    if s.startswith(('//','import ','*','/*','{/*')): continue
    code=re.sub(r'//.*$','',l) if not re.search(r'https?://',l) else l
    hit=False
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|`((?:[^`\\]|\\.)*)`',code):
        v=(m.group(1) if m.group(1) is not None else m.group(2)) or ''
        v2=re.sub(r'\$\{[^}]*\}','',v)
        if re.search(r'[A-ZÄÖÜ][a-zäöüß]+|[äöüß]|[a-zäöü]{3,} [a-zäöü]{2,}',v2) and not re.search(r'^(var\(|#|rgba|https?:|/|\.|@/)',v2) and not re.fullmatch(r'[\w\- :./]*[a-z][\w\-]*',v2): hit=True
    j=re.sub(r'\{[^{}]*\}','',code); j=re.sub(r'<[^<>]*>','',j)
    if '=>' not in j and '(' not in j and ';' not in j and re.search(r'[A-Za-zÄÖÜäöüß]{3,}',j) and re.search(r'^\s*[^\s=:,(){}]',j) and not re.search(r'^\s*(return|const|let|if|else|case|export|function|type|break|default)\b',j) and not re.match(r'^\s*[a-z_][a-zA-Z_.]*,?\s*$',j) and not re.match(r'^\s*[a-z]+=',j.strip()): hit=True
    if hit: print(f"{i}:{l.rstrip()[:230]}")
