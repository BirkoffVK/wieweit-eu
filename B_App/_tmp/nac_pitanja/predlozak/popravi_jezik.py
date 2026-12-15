# 87-11: pitanja / granice s hrvatskim ostacima → Haiku (izravno) prepisuje cijelo na jezik zemlje; az „Navedi“ → glagol na kraju
import json, re, sys
from pathlib import Path
D = Path(__file__).parent
sys.path.insert(0, str(D.parent.parent / 'ir_dach_pitanja'))
import ir, anthropic  # noqa
from nac_batch import Z
HR = re.compile(r'\b(ili|Navedi|računa|računaju|nije|samo|koji|koja|koje|grad|sela|selo|jelo|bez|već|npr|poznat\w*|tvrđav\w*|obilježje|četvrt|predio|slasticu|drvo|biljka|muški|tenisač|regija|se ne)\b', re.I)
c = anthropic.Anthropic(api_key=ir.kljuc())
for k in sys.argv[1:]:
    z, j, g = Z[k]
    Q = json.loads((D / k / 'sirovo.json').read_text(encoding='utf-8'))
    idx = [i for i, q in enumerate(Q) if HR.search(q['frage'] + ' ' + q['gr'])]
    if not idx: continue
    txt = '\n'.join(f'{i}\t{Q[i]["frage"]}\t{Q[i]["gr"]}' for i in idx)
    r = c.messages.create(model=ir.MODEL, max_tokens=16000, system=(
        f'Quiz questions for {z} must be entirely in {j}. Some contain Croatian words. Rewrite question and limits fully in natural {j}, '
        f'same meaning. The question starts with "{g}" (for Azerbaijani: natural word order, verb at the end). Output only lines: index<TAB>question<TAB>limits'),
        messages=[{'role': 'user', 'content': txt}])
    n = 0
    for l in r.content[-1].text.splitlines():
        s = l.split('\t')
        if len(s) >= 3 and s[0].strip().isdigit() and int(s[0]) in idx:
            Q[int(s[0])]['frage'], Q[int(s[0])]['gr'] = s[1].strip(), s[2].strip(); n += 1
    (D / k / 'sirovo.json').write_text(json.dumps(Q, ensure_ascii=False, indent=1), encoding='utf-8')
    print(k, len(idx), 'sumnjivih →', n, 'prepisano', '| ulaz', r.usage.input_tokens, 'izlaz', r.usage.output_tokens)
