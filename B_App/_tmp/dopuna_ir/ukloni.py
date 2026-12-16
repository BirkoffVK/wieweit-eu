# Uklanja točne retke iz datoteke s odgovorima: py ukloni.py <datoteka> "redak" "redak" … (ispiše preostali broj redaka)
import sys
from pathlib import Path
f = Path(sys.argv[1]); van = set(sys.argv[2:])
r = [l for l in f.read_text(encoding='utf-8').splitlines() if l.strip() and l not in van]
f.write_text('\n'.join(r) + '\n', encoding='utf-8'); print(f.name, len(r))
