# Zajednička primjena Claudeova / Sonnetova pregleda (<REG>/odabir.py definira VAN, FRAGE, GRENZEN, IZBACI, DOPUNA).
def primijeni(pit, VAN=(), FRAGE=None, GRENZEN=None, IZBACI=None, DOPUNA=None):
    FRAGE, GRENZEN, IZBACI, DOPUNA = FRAGE or {}, GRENZEN or {}, IZBACI or {}, DOPUNA or {}
    out = []
    for i, q in enumerate(pit):
        if i in VAN:
            continue
        q = dict(q)
        q['frage'] = FRAGE.get(i, q['frage'])
        q['grenzen'] = GRENZEN.get(i, q['grenzen'])
        if i in FRAGE:
            q['prilagodeno'] = True  # promijenjeno pitanje = nova šifra
        van = {x.lower() for x in IZBACI.get(i, [])}
        ant = [dict(a) for a in q['antworten'] if a['name'].lower() not in van]
        imena = {a['name'].lower() for a in ant}
        for n, al, b in DOPUNA.get(i, []):
            if n.lower() not in imena:
                ant.append({'name': n, 'aliase': list(al), 'b': b, 'j': False}); imena.add(n.lower())
        q['antworten'] = ant
        out.append(q)
    return out
