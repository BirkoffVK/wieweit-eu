# Švicarska: nazivi grupa (168) + pitanje 02.02.10 → chf / chi, Haiku 5.5 Batch (11. 12. 2026)
#   py -X utf8 grupe_batch.py posalji | stanje | preuzmi
import json, os, sys
from pathlib import Path
import anthropic
D = Path(__file__).resolve().parent
d = json.loads((D / 'ch_dopuna.json').read_text(encoding='utf-8'))
JEZ = {'chf': 'Swiss French (as used in Romandy)', 'chi': 'Swiss Italian (as used in Ticino)'}
def kljuc(): return (Path(os.path.expanduser('~')) / '.anthropic_wieweit_key').read_text().strip()
def zahtjevi():
    red = '\n'.join(f"{g['kod']}\t{g['name_chd']}" for g in d['grupe'])
    for j, ime in JEZ.items():
        t = (f"Translate these German topic/group titles of a quiz game into {ime}. Short title style, natural for a Swiss player; "
             "'Schweizer …' becomes '… suisses' / '… svizzere'. Keep '&'. Output ONLY lines 'code<TAB>translation', same codes, same order, nothing else.\n\n" + red)
        yield {'custom_id': f'{j}__grupe', 'params': {'model': 'claude-haiku-5-5', 'max_tokens': 8000, 'messages': [{'role': 'user', 'content': t}]}}
    p = d['pitanja'][0]
    yield {'custom_id': 'chi__pitanje', 'params': {'model': 'claude-haiku-5-5', 'max_tokens': 300, 'messages': [{'role': 'user', 'content':
        f"Translate this quiz question into Swiss Italian (Ticino), same style (imperative 'Nomina …'). Output only the translation.\n\n{p['frage_chd']}"}]}}
c = anthropic.Anthropic(api_key=kljuc())
a = sys.argv[1]
if a == 'posalji':
    b = c.messages.batches.create(requests=list(zahtjevi())); (D / 'batch_id.txt').write_text(b.id); print(b.id)
elif a == 'stanje':
    b = c.messages.batches.retrieve((D / 'batch_id.txt').read_text().strip()); print(b.processing_status, b.request_counts)
elif a == 'preuzmi':
    out, uk = {}, [0, 0]
    for r in c.messages.batches.results((D / 'batch_id.txt').read_text().strip()):
        m = r.result.message; out[r.custom_id] = "".join(b.text for b in m.content if b.type == "text"); uk[0] += m.usage.input_tokens; uk[1] += m.usage.output_tokens
    (D / 'izlaz.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(uk, f"{(uk[0]*0.05+uk[1]*0.25)/1e6:.4f} $")
