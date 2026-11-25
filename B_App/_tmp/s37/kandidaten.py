# Sprint 37: ispis redaka s mogućim tekstom za igrača (njemački) – pomoć pri selidbi u texte/de-DE.json
import re,sys
GER=re.compile(r"[A-Za-zÄÖÜäöüß]{2,}")
def kandidat(line):
    l=line.strip()
    if l.startswith(('//','import ','*','/*')): return False
    # JSX tekst
    if re.search(r'>\s*[^<>{}\s][^<>{}]*<',line) and GER.search(re.sub(r'<[^>]*>','',line)): return True
    if re.search(r'^\s*[A-ZÄÖÜa-zäöü„"][^<>{}=;()]*[a-zäöüß][.,!?:…]?\s*$',line) and not re.search(r'^\s*(return|const|let|if|else|case|break|export|function|type)\b',l): return True
    for m in re.finditer(r'"([^"\\]*(?:\\.[^"\\]*)*)"|`([^`]*)`|\'([^\'\\]*)\'',line):
        v=m.group(1) or m.group(2) or m.group(3) or ''
        txt=re.sub(r'\$\{[^}]*\}','',v)
        if re.search(r'[A-Za-zÄÖÜäöüß]{2,}[ ,.!?:…–-]+[A-Za-zÄÖÜäöüß0-9]',txt) or re.search(r'[äöüßÄÖÜ„“…–]',txt) or re.fullmatch(r'[A-ZÄÖÜ][a-zäöüß]{2,}[!.?]?',txt):
            if re.search(r'^(var\(|#|rgba|https?:|/|\.|[a-z-]+:[a-z])',txt): continue
            if re.fullmatch(r'[a-z0-9_:\-./ ]+',txt) and not re.search(r'[äöüß]',txt): continue
            return True
    return False
for p in sys.argv[1:]:
    L=open(p,encoding='utf-8').read().split('\n')
    hits=[(i+1,l) for i,l in enumerate(L) if kandidat(l)]
    print(f"=== {p} ({len(hits)})")
    for n,l in hits: print(f"{n}: {l.strip()[:220]}")
