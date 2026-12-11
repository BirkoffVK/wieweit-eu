# Upis sadržaja s diska u novu shemu (Sprint 77) → supabase/migrations/20261211100*_*.sql (≤ ~900 kB po datoteci).
#   01 njemačka geografija van iz nepripadnih varijanti (11 pitanja, NASTAVAK_2026-12-11)
#   02 izvor en-CA (zielgruppen; jezik en, neaktivan)
#   03 Vožnja ed_02 en-US / en-CA / en-AU (samo tekstovi na engleskom, freigabe = false)
#   04 Duel ed_02 en-US / en-CA / en-AU (SVA neaktivna – duel bira po jeziku `en`, inače bi se miješala s en-GB)
#   05 Erfolgi – prijevodi (erfolg_texte, samo jezici bez njemačkih ostataka)
#   06 tekstovi kolodvora sr / bs (netz_texte)
# Pokretanje: py -X utf8 sql_upis_2026-12-11.py
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
T = Path(__file__).resolve().parent
MIG = T.parent / 'supabase' / 'migrations'
EN = T / 'en_varijante'
EK = T / 'erfolge_kolodvori'
MAX = 900_000
PRE = '20261211100'
GRUPE = ['en-US', 'en-CA', 'en-AU']


def js(x):
    j = json.dumps(x, ensure_ascii=False)
    assert '$j$' not in j
    return j


def pisi(ime, glava, tijelo):
    p = MIG / f'{ime}.sql'
    p.write_text(f'-- {glava}\n-- Generira B_App/_tmp/sql_upis_2026-12-11.py – ne uređivati ručno.\nbegin;\n{tijelo}commit;\n', encoding='utf-8')
    print(f'{p.name:60} {p.stat().st_size // 1024:5} kB')


def dijeli(rows, gradi):
    """rows → popis SQL naredbi, svaka s paketom ≤ MAX."""
    out, paket, vel = [], [], 0
    for r in rows:
        s = len(js(r).encode()) + 2
        if paket and vel + s > MAX:
            out.append(gradi(paket)); paket, vel = [], 0
        paket.append(r); vel += s
    if paket:
        out.append(gradi(paket))
    return out


def upis(tablica, cols, konflikt=None):
    def g(paket):
        s = (f'insert into public.{tablica} ({", ".join(cols)})\n'
             f'select {", ".join(cols)} from jsonb_populate_recordset(null::public.{tablica}, $j${js(paket)}$j$::jsonb)')
        return s + (f'\non conflict {konflikt};\n' if konflikt else ';\n')
    return g


def kodovi(art, codes):
    return (f"insert into public.inhalt_codes (code, art) select c, '{art}' from jsonb_array_elements_text($j${js(sorted(set(codes)))}$j$::jsonb) c\n"
            'on conflict (code) do nothing;\n')


# ---------- 01 njemačka geografija ----------
IZBACI = {'en-GB': ['01.01.11', '01.01.13', '01.05.11', '01.05.12'], 'de-AT': ['01.01.10', '01.01.11', '01.01.13'],
          'de-CH': ['01.01.10', '01.01.11', '01.01.13'], 'hr-HR': ['01.01.13'], 'sr-RS': ['01.01.13'], 'bs-BA': ['01.01.13']}
uvjet = ' or '.join(f"(zielgruppe = '{g}' and code in ({', '.join(repr(c) for c in cc)}))" for g, cc in IZBACI.items())
pisi(f'{PRE}000_sadrzaj_01_njemacka_geografija_van',
     'Njemačka geografija (Rajna, Dunav, Isar/Inn, Sjeverno/Baltičko more) van iz varijanti kojima ne pripada – 11 pitanja Vožnje ed_02.\n'
     '-- Odgovori i tekstovi idu kaskadno. pakete su prazne (provjereno 11. 12.), pa ništa ne visi o tim pitanjima. de-DE ostaje netaknut.',
     f"delete from public.katalog_fragen where edition = '02' and ({uvjet});\n"
     "do $$ begin if (select count(*) from public.katalog_fragen where edition = '02' and (" + uvjet + ")) > 0 then raise exception 'ostalo'; end if; end $$;\n")

# ---------- 02 izvor en-CA ----------
pisi(f'{PRE}100_sadrzaj_02_izvor_en-CA', 'Izvor pitanja en-CA (English – Canada), neaktivan; potreban za Vožnju i Duel en-CA.',
     "update public.zielgruppen set sortierung = sortierung + 1 where sortierung >= 13;\n"
     "insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, aktiv) values ('en-CA', 'en', 'CA', 'English – Canada', 13, false)\n"
     "on conflict (id) do nothing;\n")

# ---------- 03 Vožnja ----------
TAB = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
for g in GRUPE:
    k = {t: json.loads((EN / 'voznja' / 'final' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TAB}
    for r in k['katalog_fragen']:
        r['freigabe'] = False
    for r in k['katalog_antworten']:
        if r['status'] == 'Neaktivno':
            r['aktiv'] = False
    k['katalog_fragen_text'] = [r for r in k['katalog_fragen_text'] if r['sprache'] == 'en']        # samo jezik skupine (pravilo 12)
    k['katalog_antworten_text'] = [r for r in k['katalog_antworten_text'] if r['sprache'] == 'en']
    assert len(k['katalog_fragen_text']) == len(k['katalog_fragen']) == 164
    imaju_en = {r['code'] for r in k['katalog_antworten_text']}
    bez_en = [r for r in k['katalog_antworten'] if r['code'] not in imaju_en]
    assert all(r['status'] == 'Neaktivno' for r in bez_en)          # naslijeđeni neaktivni s njemačkim tekstom – ne ulaze
    k['katalog_antworten'] = [r for r in k['katalog_antworten'] if r['code'] in imaju_en]
    print(f'   {g}: {len(bez_en)} neaktivnih odgovora bez engleskog teksta izostavljeno')
    assert len(k['katalog_antworten_text']) == len(k['katalog_antworten'])
    assert all(r['pv_monat'] is not None for r in k['katalog_antworten_text']), 'en red bez pv'
    naredbe = [f"delete from public.katalog_fragen where edition = '02' and zielgruppe = '{g}';\n"]    # ponovljiv upis
    for t in TAB:
        cols = [c for c in k[t][0] if c not in ('kat_id', 'geaendert')]
        naredbe += dijeli([{c: r.get(c) for c in cols} for r in k[t]], upis(t, cols))
    naredbe.append(kodovi('katalog_frage', [r['code'] for r in k['katalog_fragen']]))
    naredbe.append(kodovi('katalog_antwort', [r['code'] for r in k['katalog_antworten']]))
    # po datotekama ≤ MAX
    dat, cur = [], ''
    for n in naredbe:
        if cur and len((cur + n).encode()) > MAX + 50_000:
            dat.append(cur); cur = ''
        cur += n
    dat.append(cur)
    for i, d in enumerate(dat, 1):
        pisi(f'{PRE}200_voznja_ed02_{g}_{i:02d}',
             f'Vožnja ed_02 {g} ({i}/{len(dat)}): kopija en-GB + prilagodba (Haiku, Claudeov pregled) + 5 lokalnih pitanja, procjena pv.\n'
             f'-- 164 pitanja, samo engleski tekst; bez odobrenja (freigabe = false); izvor neaktivan. Datoteke redom (01 briše stari upis).', d)

# ---------- 04 Duel ----------
FN = r'''create or replace function pg_temp.duel_upis(p_zg text, p_f jsonb) returns int language plpgsql as $f$
begin
  insert into public.duell_fragen (id, liga, paket, typ, bereich, thema, schwierigkeit, quelle, test, aktiv, sprache, katalog_code, edition, pruefung, zielgruppe)
  select q->>'id', public.standard_spiel(), 'ed_02_' || p_zg || '_' || (q->>'thema'), q->>'typ', q->>'bereich', q->>'thema',
         nullif(q->>'schwierigkeit', ''), 'duell-ed_02', false, false, 'en', q->>'katalog_code', 'ed_02', q->'pruefung', p_zg
    from jsonb_array_elements(p_f) q;
  insert into public.duell_optionen (code, frage_id, nr, richtig)
  select q->>'id' || '-' || (o->>'nr'), q->>'id', (o->>'nr')::smallint, (o->>'richtig')::boolean
    from jsonb_array_elements(p_f) q, jsonb_array_elements(q->'opcije') o;
  insert into public.duell_texte (code, sprache, text, qa) select q->>'id', 'en', q->>'text', '00' from jsonb_array_elements(p_f) q;
  insert into public.duell_texte (code, sprache, text, erklaerung, qa)
  select q->>'id' || '-' || (o->>'nr'), 'en', o->>'text', nullif(o->>'erklaerung', ''), '00'
    from jsonb_array_elements(p_f) q, jsonb_array_elements(q->'opcije') o;
  insert into public.inhalt_codes (code, art) select q->>'id', 'duell_frage' from jsonb_array_elements(p_f) q on conflict do nothing;
  insert into public.inhalt_codes (code, art) select q->>'id' || '-' || (o->>'nr'), 'duell_option'
    from jsonb_array_elements(p_f) q, jsonb_array_elements(q->'opcije') o on conflict do nothing;
  return jsonb_array_length(p_f);
end $f$;
'''
for g in GRUPE:
    d = json.loads((EN / 'duell' / 'final' / f'{g}.json').read_text(encoding='utf-8'))
    pre = g.split('-')[1]
    fragen = []
    for q in d:
        m = q['meta']
        o = q['opcije']
        assert q['id'].startswith(pre + '-') and re.fullmatch(r'[A-Z]{2}-\d\d\.\d\d\.\d\d-\d{3}', q['id']), q['id']
        assert len(o) == 4 and sum(x['richtig'] for x in o) == 1 and sorted(x['nr'] for x in o) == [1, 2, 3, 4], q['id']
        assert q['text'].strip() and all(x['text'].strip() for x in o), q['id']
        pr = dict(m.get('pruefung') or {})
        pr['varijanta'] = 'neaktivno' if not q['aktiv'] else ('prilagodjeno' if q.get('prilagodjeno') else 'kopija_en-GB')
        fragen.append({'id': q['id'], 'katalog_code': q['katalog_code'], 'thema': m['thema'], 'bereich': m['bereich'], 'typ': m['typ'],
                       'schwierigkeit': m.get('schwierigkeit'), 'pruefung': pr, 'text': q['text'],
                       'opcije': [{'nr': x['nr'], 'richtig': x['richtig'], 'text': x['text'], 'erklaerung': x.get('erklaerung') or ''} for x in o]})
    assert len({q['id'] for q in fragen}) == len(fragen)
    dio = dijeli(fragen, lambda p: f"select pg_temp.duel_upis('{g}', $j${js(p)}$j$::jsonb);\n")
    for i, s in enumerate(dio, 1):
        brisi = (f"delete from public.duell_fragen where zielgruppe = '{g}' and edition = 'ed_02';\n"
                 f"delete from public.duell_texte where code like '{pre}-%' and sprache = 'en';\n") if i == 1 else ''
        pisi(f'{PRE}300_duel_ed02_{g}_{i:02d}',
             f'Duel ed_02 {g} ({i}/{len(dio)}): kopija en-GB + prilagodba (Haiku, Claudeov pregled). {len(fragen)} pitanja ukupno.\n'
             f'-- SVA NEAKTIVNA (duell_frei bira po jeziku `en` – aktivna bi se miješala s en-GB); pruefung.varijanta = kopija_en-GB / prilagodjeno / neaktivno.',
             FN + brisi + s)
    print(f'   {g}: {len(fragen)} pitanja, varijanta:', {v: sum(q['pruefung']['varijanta'] == v for q in fragen) for v in ('kopija_en-GB', 'prilagodjeno', 'neaktivno')})

# ---------- 05 Erfolgi ----------
et = json.loads((EK / 'final' / 'erfolg_texte.json').read_text(encoding='utf-8'))
DE = re.compile(r'\b(und|mal|Fahrten|Ziel|Tage|gefahren|deine?n?|Ligen|ersten?|insgesamt|erreicht|Reisen|Bahnhöfe)\b|ß')
lose = {r['sprache'] for r in et if r['sprache'] != 'de-CH' and any(r[p] and DE.search(r[p]) for p in ('name', 'text', 'text_eins', 'hinweis'))}
broj = {}
for r in et:
    broj[r['sprache']] = broj.get(r['sprache'], 0) + 1
lose |= {s for s, n in broj.items() if s != 'de-CH' and n < 45}
dobro = [r for r in et if r['sprache'] not in lose]
cols = ['familie', 'sprache', 'name', 'text', 'text_eins', 'hinweis']
pisi(f'{PRE}400_erfolg_texte_prijevodi',
     f'Erfolgi – prijevodi za {len({r["sprache"] for r in dobro})} jezika sučelja (Haiku 3 kruga + Claudeov pregled; de-CH: ß → ss).\n'
     f'-- Bez: {", ".join(sorted(lose)) or "–"} (njemački ostaci / nepotpuno → prazno = osnova). en-GB i hr-HR se ne diraju.',
     ''.join(dijeli([{c: r.get(c) for c in cols} for r in dobro],
                    upis('erfolg_texte', cols, '(familie, sprache) do update set name = excluded.name, text = excluded.text, '
                                              'text_eins = excluded.text_eins, hinweis = excluded.hinweis, geaendert = now()'))))
print('   Erfolgi bez:', sorted(lose))

# ---------- 06 kolodvori sr / bs ----------
nt = json.loads((EK / 'final' / 'netz_texte.json').read_text(encoding='utf-8'))
assert len(nt) == 510 and {r['sprache'] for r in nt} == {'sr', 'bs'} and {r['karta'] for r in nt} == {'DE', 'GB', 'HR'}
cols = ['karta', 'ort', 'sprache', 'gruss', 'text', 'name', 'qa']
pisi(f'{PRE}500_netz_texte_sr_bs',
     'Tekstovi kolodvora na srpskom (latinica, ekavica) i bosanskom – sve tri karte (DE 81, GB 91, HR 83), prijevod iz hr (Haiku + Claudeov pregled).\n'
     '-- Pozdrav se ne prevodi (prazno). Naziv ostaje iz Wikidate (name = null ne gazi postojeći).',
     ''.join(dijeli([{c: r.get(c) for c in cols} for r in nt],
                    upis('netz_texte', cols, '(karta, ort, sprache) do update set text = excluded.text, qa = excluded.qa, '
                                             'name = coalesce(public.netz_texte.name, excluded.name), geaendert = now()'))))
