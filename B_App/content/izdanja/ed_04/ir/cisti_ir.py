import json, os, sys, shutil
B = r"C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir"
L = {  # liga: (jezik, zemlje, napomena)
 'BRIT': ('engleskom', 'GB, IE', ''),
 'DACH': ('njemačkom', 'AT, CH, DE, LI', ''),
 'FR': ('francuskom', 'FR, CH (frankofona), MC', ''),
 'IBER': ('španjolskom', 'ES, PT, AD, GI', ''),
 'APEN': ('talijanskom', 'IT, CH (Tessin), MT, SM, VA', ''),
 'EXYU': ('hrvatskom', 'HR, SI, BA, RS, ME, MK, XK', ' (srpski/bosanski oblici istog imena su aliasi, ne novi odgovori)'),
 'BENELUX': ('nizozemskom', 'NL, BE, LU', ''),
 'V4': ('poljskom', 'PL, CZ, SK, HU, UA', ''),
 'NORD': ('švedskom', 'SE, NO, DK, FI, IS, EE, LV, LT, FO', ''),
 'JIE': ('rumunjskom', 'RO, MD, BG, GR, AL', ''),
 'ISTOK': ('azerbajdžanskom', 'AZ, GE, AM', ''),
 'TR': ('turskom', 'TR i turska dijaspora u DE, AT, NL, BE, FR', ''),
}
CIL = 1900  # novih odgovora po paketu
POD = ''    # --pod dopuna: radna mapa ir-<G>/dopuna/

def gradi(g):
    jez, zem, nap = L[g]
    d = os.path.join(B, f'ir-{g}', POD)
    qs = json.load(open(os.path.join(d, 'kandidati', 'dopunjeno.json'), encoding='utf-8'))
    out = os.path.join(d, 'ciscenje'); os.makedirs(out, exist_ok=True)
    paketi, cur, n = [], [], 0
    for q in qs:
        novi = [a for a in q['antworten'] if a.get('dugi_rep')]
        if not novi: continue
        if cur and n + len(novi) > CIL: paketi.append(cur); cur, n = [], 0
        cur.append(q); n += len(novi)
    if cur: paketi.append(cur)
    for i, pk in enumerate(paketi, 1):
        izl = os.path.join(out, f'izlaz_{i:02d}.json')
        t = [f"# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga {g}\n",
             f"Igra: Interrail liga {g} – igrači iz regije ({zem}); odgovori na {jez}{nap}. Igrač upiše jedan odgovor,",
             "rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).\n",
             "Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba",
             "IZBACITI:",
             "- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;",
             "- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);",
             "- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;",
             "- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;",
             f"- nije na {jez} (osim vlastitih imena koja se tako pišu).",
             "Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.\n",
             f"Izlaz: JSON datoteka **{izl}** (alat Write, ništa drugo), oblik `{{\"<id>\": [brojevi za izbaciti], …}}` – svako pitanje iz paketa, i s praznim popisom.\n",
             "## Pitanja\n"]
        for q in pk:
            osn = [a['name'] for a in q['antworten'] if not a.get('dugi_rep')]
            novi = [a for a in q['antworten'] if a.get('dugi_rep')]
            t.append(f"### {q['id']} – {q['frage']}")
            t.append(f"Granice: {q.get('grenzen','')}")
            t.append("Osnovni popis: " + '; '.join(osn))
            t.append("Novi:")
            for k, a in enumerate(novi, 1):
                al = [x for x in a.get('aliase', []) if x]
                t.append(f"{k}. {a['name']}" + (f" ({'; '.join(al)})" if al else ''))
            t.append('')
        open(os.path.join(out, f'ulaz_{i:02d}.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(t))
    print(g, 'paketa', len(paketi), 'novih', sum(len([a for a in q['antworten'] if a.get('dugi_rep')]) for p in paketi for q in p))

def primijeni(g):
    d = os.path.join(B, f'ir-{g}', POD); p = os.path.join(d, 'kandidati', 'dopunjeno.json')
    out = os.path.join(d, 'ciscenje')
    van = {}
    for f in sorted(os.listdir(out)):
        if f.startswith('izlaz_') and f.endswith('.json'):
            for k, v in json.load(open(os.path.join(out, f), encoding='utf-8')).items(): van[k] = set(v)
    qs = json.load(open(p, encoding='utf-8'))
    bak = p + '.prije_ciscenja'
    if not os.path.exists(bak): shutil.copy(p, bak)
    izb = ost = nedost = 0
    for q in qs:
        novi_n = sum(1 for a in q['antworten'] if a.get('dugi_rep'))
        if novi_n and q['id'] not in van: nedost += 1
        s = van.get(q['id'], set()); k = 0; nova = []
        for a in q['antworten']:
            if a.get('dugi_rep'):
                k += 1
                if k in s: izb += 1; continue
                ost += 1
            nova.append(a)
        q['antworten'] = nova
    json.dump(qs, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(g, 'izbačeno', izb, 'ostaje novih', ost, 'pitanja bez izlaza', nedost)

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--pod' in a:
        i = a.index('--pod'); POD = a[i + 1]; del a[i:i + 2]
    fn = gradi if a[0] == 'gradi' else primijeni
    for g in (a[1:] or L): fn(g)
