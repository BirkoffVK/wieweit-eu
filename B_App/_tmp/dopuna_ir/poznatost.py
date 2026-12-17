# Linearna procjena poznatosti odgovora IR lige (Haiku Batch, 3 prolaza, medijan). Dogovor Kresimir 15. 12. 2026 (opcija B: svi odgovori lige).
# Haiku za svaki odgovor procjenjuje: koliko od 100 odraslih u regiji bi dalo taj odgovor (0–100, ispod 1 u koracima 0,1).
# pv_monat = round(400 + 1000 × postotak)  → 0 % = 400 … 100 % = 100.400 (linearno; stari stupnjevi 1–5 ≈ 0 / 1,6 / 7,6 / 30 / 100 %).
#   py -X utf8 poznatost.py izvoz apen          – iz baze: <regija>/poznatost/ulaz.json (pitanja + aktivni odgovori, jezik izvora)
#   py -X utf8 poznatost.py posalji apen [--da]  – procjena troška; s --da šalje batch
#   py -X utf8 poznatost.py stanje apen
#   py -X utf8 poznatost.py preuzmi apen         – izlaz/<custom_id>.txt + stvarni trošak
#   py -X utf8 poznatost.py spoji apen           – rezultat.json (medijan) + pregled.txt (rupe, odstupanja, vrh/dno)
#   py -X utf8 poznatost.py sql apen             – supabase/migrations/…_ir_<regija>_poznatost_NN.sql (it + chi)
import json, sys, subprocess, datetime, statistics, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
OV = Path(__file__).parent
WEB = OV.parent.parent / 'web'
MIG = OV.parent.parent / 'supabase' / 'migrations'
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)
PROLAZA, KOMAD = 3, 250
REG = {'apen': ('it-APEN', 'it', ['it', 'chi'], 'Italia, San Marino, Città del Vaticano, Malta e Canton Ticino'),
       'dach': ('de-DACH', 'de', ['de', 'at', 'chd'], 'Deutschland, Österreich, der Schweiz und Liechtenstein'),
       'exyu': ('hr-EXYU', 'hr', ['hr'], 'Hrvatskoj, Srbiji, Bosni i Hercegovini, Sloveniji, Crnoj Gori, Sjevernoj Makedoniji i na Kosovu'),
       'iber': ('es-IBER', 'es', ['es', 'pt', 'en', 'ca'], 'en España, Portugal, Andorra y Gibraltar'),
       'frmc': ('fr-FRMC', 'fr', ['fr', 'chf'], 'en France, à Monaco et en Suisse romande'),
       'brit': ('en-BRIT', 'en', ['en'], 'the United Kingdom and Ireland'),
       'benelux': ('nl-BENELUX', 'nl', ['nl', 'fr', 'de', 'lb'], 'Nederland, België en Luxemburg'),
       'jie': ('ro-JIE', 'ro', ['ro', 'bg', 'el', 'sq'], 'România, Republica Moldova, Bulgaria, Grecia și Albania'),
       'nord': ('sv-NORD', 'sv', ['sv', 'nb', 'da', 'fi', 'is', 'et', 'lv', 'lt'], 'Sverige, Norge, Danmark, Finland, Island, Estland, Lettland och Litauen'),
       'istok_az': ('az-ISTOK', 'az', ['az', 'ka', 'hy'], 'Azərbaycan, Gürcüstan və Ermənistan'),
       'simplon': ('tr-SIMPLON', 'tr', ['tr', 'de', 'at', 'fr', 'nl'], "Türkiye ve Almanya, Avusturya, Hollanda, Belçika ile Fransa'daki Türk toplumu"),
       'v4': ('pl-V4', 'pl', ['pl'], 'Polsce, Czechach, na Słowacji, na Węgrzech i na Ukrainie')}   # sr/bs/sl/mk/sq: pv s hr u prijevod_ir.py sql   # chf/chi: pv s de u prijevod_ir.py sql
cmd, reg = sys.argv[1], sys.argv[2]
zg, jez, jezici, podrucje = REG[reg]
ED = '02' if reg in ('apen', 'dach', 'exyu') else '03'   # V4: izdanje 03 (16. 12.)
D = OV / reg / 'poznatost'
D.mkdir(parents=True, exist_ok=True)


def upit(sql):
    r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--read-only', '--output-format', 'json', sql],
                       capture_output=True, text=True, encoding='utf-8', shell=True, cwd=WEB)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']


def kljuc():
    return (Path.home() / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def izvoz():
    pit = upit("select t.code, t.frage, t.grenzen from katalog_fragen_text t join katalog_fragen f on f.zielgruppe=t.zielgruppe "
               f"and f.edition=t.edition and f.code=t.code where t.zielgruppe='{zg}' and t.edition='{ED}' and t.sprache='{jez}' "
               f"and f.razina like 'ir:%' order by t.code")
    odg = upit("select a.frage_code f, a.code c, t.name n, t.pv_monat pv from katalog_antworten a join katalog_antworten_text t "
               f"on t.zielgruppe=a.zielgruppe and t.edition=a.edition and t.code=a.code and t.sprache='{jez}' "
               f"where a.zielgruppe='{zg}' and a.edition='{ED}' and a.aktiv order by a.code")
    po = {}
    for o in odg:
        po.setdefault(o['f'], []).append({'c': o['c'], 'n': o['n'], 'pv': o['pv']})
    out = [{'code': p['code'], 'frage': p['frage'], 'grenzen': p['grenzen'], 'odg': po.get(p['code'], [])} for p in pit]
    (D / 'ulaz.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    print(len(out), 'pitanja,', sum(len(p['odg']) for p in out), 'odgovora')


SUSTAV = f"""Sei un esperto di cultura popolare e conoscenze comuni in {podrucje}.
Per un quiz: alla domanda indicata, 100 adulti della regione scrivono liberamente tutte le risposte che vengono loro in mente (qualche minuto di tempo).
Per OGNI risposta della lista stima la percentuale di queste 100 persone che la scriverebbe.
- Scala da 0 a 100. Risposte ovvie e famosissime: 50–95. Note a molti: 10–50. Note a pochi: 1–10. Da esperti o rarissime: sotto 1, in passi di 0,1 (0,1 – 0,9). Mai negativo.
- Valuta ogni risposta da sola (più persone possono scrivere più risposte; la somma NON deve essere 100).
- Pensa alla gente comune, non agli esperti. Una risposta corretta ma sconosciuta riceve un valore basso, non viene esclusa.
Formato: una riga per risposta, esattamente «numero<TAB>percentuale», nello stesso ordine, senza altro testo. Usa il punto come separatore decimale."""
SUSTAV_DE = f"""Du kennst Alltagswissen und Populärkultur in {podrucje} sehr gut.
Für ein Quiz: Zur angegebenen Frage schreiben 100 Erwachsene aus der Region frei alle Antworten auf, die ihnen einfallen (einige Minuten Zeit).
Schätze für JEDE Antwort der Liste, wie viel Prozent dieser 100 Personen sie aufschreiben würden.
- Skala 0 bis 100. Naheliegende, sehr bekannte Antworten: 50–95. Vielen bekannt: 10–50. Wenigen bekannt: 1–10. Nur für Fachleute oder sehr selten: unter 1, in Schritten von 0,1 (0,1 – 0,9). Nie negativ.
- Bewerte jede Antwort für sich (eine Person kann mehrere Antworten schreiben; die Summe muss NICHT 100 sein).
- Denke an normale Leute, nicht an Fachleute. Eine richtige, aber unbekannte Antwort bekommt einen niedrigen Wert und wird nicht ausgeschlossen.
Format: eine Zeile pro Antwort, genau «Nummer<TAB>Prozent», in derselben Reihenfolge, ohne weiteren Text. Punkt als Dezimaltrennzeichen."""
SUSTAV_PL = f"""Bardzo dobrze znasz wiedzę codzienną i kulturę popularną w {podrucje}.
Do quizu: na podane pytanie 100 dorosłych z regionu swobodnie wypisuje wszystkie odpowiedzi, które przyjdą im do głowy (kilka minut).
Dla KAŻDEJ odpowiedzi z listy oszacuj, jaki procent tych 100 osób napisałby właśnie ją.
- Skala od 0 do 100. Oczywiste, bardzo znane odpowiedzi: 50–95. Znane wielu: 10–50. Znane nielicznym: 1–10. Tylko dla specjalistów lub bardzo rzadkie: poniżej 1, w krokach co 0,1 (0,1 – 0,9). Nigdy ujemnie.
- Oceniaj każdą odpowiedź osobno (jedna osoba może napisać wiele odpowiedzi; suma NIE musi wynosić 100).
- Myśl o zwykłych ludziach z całego regionu (wszystkich pięciu krajów), nie o specjalistach. Poprawna, ale nieznana odpowiedź dostaje niską wartość i nie jest wykluczana.
Format: jeden wiersz na odpowiedź, dokładnie «numer<TAB>procent», w tej samej kolejności, bez innego tekstu. Kropka jako separator dziesiętny."""
SUSTAV_ES = f"""Conoces muy bien la cultura general y la cultura popular {podrucje}.
Para un concurso: ante la pregunta dada, 100 adultos de la región escriben libremente todas las respuestas que se les ocurren (unos minutos).
Para CADA respuesta de la lista, estima qué porcentaje de esas 100 personas escribiría exactamente esa respuesta.
- Escala de 0 a 100. Respuestas evidentes y muy conocidas: 50–95. Conocidas por muchos: 10–50. Conocidas por pocos: 1–10. Solo para expertos o muy raras: menos de 1, en pasos de 0,1 (0.1 – 0.9). Nunca negativo.
- Evalúa cada respuesta por separado (una persona puede escribir varias respuestas; la suma NO tiene que dar 100).
- Piensa en gente corriente de toda la región (España, Portugal, Andorra, Gibraltar), no en expertos. Una respuesta correcta pero desconocida recibe un valor bajo y no se excluye.
Formato: una línea por respuesta, exactamente «número<TAB>porcentaje», en el mismo orden, sin otro texto. Usa el punto como separador decimal."""
SUSTAV_NL = f"""Je kent de algemene kennis en de populaire cultuur in {podrucje} heel goed.
Voor een quiz: bij de gegeven vraag schrijven 100 volwassenen uit de regio vrij alle antwoorden op die bij hen opkomen (een paar minuten).
Schat voor ELK antwoord op de lijst welk percentage van die 100 mensen precies dat antwoord zou opschrijven.
- Schaal van 0 tot 100. Voor de hand liggende, zeer bekende antwoorden: 50–95. Bekend bij velen: 10–50. Bekend bij weinigen: 1–10. Alleen voor kenners of heel zeldzaam: onder 1, in stappen van 0,1 (0.1 – 0.9). Nooit negatief.
- Beoordeel elk antwoord apart (één persoon kan meerdere antwoorden schrijven; de som hoeft NIET 100 te zijn).
- Denk aan gewone mensen uit de hele regio (Nederland, Vlaanderen, Wallonië, Brussel en Luxemburg), niet aan experts. Een juist maar onbekend antwoord krijgt een lage waarde en wordt niet uitgesloten.
Formaat: één regel per antwoord, precies «nummer<TAB>percentage», in dezelfde volgorde, zonder andere tekst. Gebruik een punt als decimaalteken."""
SUSTAV_SV = f"""Du känner mycket väl till allmänbildning och populärkultur i {podrucje}.
Till ett quiz: på den givna frågan skriver 100 vuxna från regionen fritt ner alla svar som de kommer på (några minuter).
Uppskatta för VARJE svar på listan hur många procent av dessa 100 personer som skulle skriva just det svaret.
- Skala från 0 till 100. Självklara, mycket kända svar: 50–95. Kända för många: 10–50. Kända för få: 1–10. Bara för experter eller mycket sällsynta: under 1, i steg om 0,1 (0.1 – 0.9). Aldrig negativt.
- Bedöm varje svar för sig (en person kan skriva flera svar; summan behöver INTE bli 100).
- Tänk på vanliga människor i hela regionen (alla åtta länder), inte på experter. Ett korrekt men okänt svar får ett lågt värde och utesluts inte.
Format: en rad per svar, exakt «nummer<TAB>procent», i samma ordning, utan annan text. Använd punkt som decimaltecken."""
SUSTAV_RO = f"""Cunoști foarte bine cultura generală și cultura populară din {podrucje}.
Pentru un quiz: la întrebarea dată, 100 de adulți din regiune scriu liber toate răspunsurile care le vin în minte (câteva minute).
Estimează pentru FIECARE răspuns din listă câte procente din cei 100 ar scrie exact acel răspuns.
- Scală de la 0 la 100. Răspunsuri evidente, foarte cunoscute: 50–95. Cunoscute de mulți: 10–50. Cunoscute de puțini: 1–10. Doar pentru experți sau foarte rare: sub 1, în pași de 0,1 (0.1 – 0.9). Niciodată negativ.
- Evaluează fiecare răspuns separat (o persoană poate scrie mai multe răspunsuri; suma NU trebuie să fie 100).
- Gândește-te la oameni obișnuiți din toată regiunea (toate cele cinci țări), nu la experți. Un răspuns corect dar puțin cunoscut primește o valoare mică și nu este exclus.
Format: un rând pe răspuns, exact «număr<TAB>procent», în aceeași ordine, fără alt text. Folosește punctul ca separator zecimal."""
SUSTAV_AZ = f"""Sən {podrucje} üzrə gündəlik bilikləri və populyar mədəniyyəti çox yaxşı bilirsən.
Viktorina üçün: verilmiş suala regiondan 100 yetkin insan ağlına gələn bütün cavabları sərbəst yazır (bir neçə dəqiqə vaxt).
Siyahıdakı HƏR cavab üçün bu 100 nəfərdən neçə faizinin məhz həmin cavabı yazacağını təxmin et.
- Şkala 0-dan 100-ə qədər. Aşkar, çox məşhur cavablar: 50–95. Çoxlarına məlum: 10–50. Azlarına məlum: 1–10. Yalnız mütəxəssislər üçün və ya çox nadir: 1-dən aşağı, 0,1 addımlarla (0.1 – 0.9). Heç vaxt mənfi deyil.
- Hər cavabı ayrıca qiymətləndir (bir nəfər bir neçə cavab yaza bilər; cəm 100 olmalı DEYİL).
- Ekspertləri deyil, bütün regionun (hər üç ölkənin) adi insanlarını düşün. Düzgün, amma az tanınan cavab aşağı dəyər alır və çıxarılmır.
Format: hər cavab üçün bir sətir, dəqiq «nömrə<TAB>faiz», eyni ardıcıllıqla, başqa mətn olmadan. Onluq ayırıcı kimi nöqtədən istifadə et."""
SUSTAV_TR = f"""{podrucje} hakkındaki gündelik bilgiyi ve popüler kültürü çok iyi biliyorsun.
Bir bilgi yarışması için: verilen soruya bölgeden 100 yetişkin aklına gelen tüm cevapları serbestçe yazıyor (birkaç dakika süre).
Listedeki HER cevap için bu 100 kişiden yüzde kaçının tam olarak bu cevabı yazacağını tahmin et.
- Ölçek 0'dan 100'e. Bariz, çok bilinen cevaplar: 50–95. Pek çok kişinin bildiği: 10–50. Az kişinin bildiği: 1–10. Yalnızca uzmanların bildiği ya da çok nadir: 1'in altında, 0,1'lik adımlarla (0.1 – 0.9). Asla negatif değil.
- Her cevabı ayrı değerlendir (bir kişi birden fazla cevap yazabilir; toplam 100 olmak ZORUNDA DEĞİL).
- Uzmanları değil, sıradan insanları düşün: Türkiye'dekileri ve Avrupa'daki Türk toplumunu. Doğru ama az bilinen bir cevap düşük değer alır ve çıkarılmaz.
Biçim: her cevap için bir satır, tam olarak «numara<TAB>yüzde», aynı sırayla, başka metin olmadan. Ondalık ayırıcı olarak nokta kullan."""
SUSTAV_FR = f"""Tu connais très bien la culture générale et la culture populaire en {podrucje}.
Pour un quiz : pour la question donnée, 100 adultes de la région écrivent librement toutes les réponses qui leur viennent à l'esprit (quelques minutes).
Pour CHAQUE réponse de la liste, estime quel pourcentage de ces 100 personnes écrirait exactement cette réponse.
- Échelle de 0 à 100. Réponses évidentes et très connues : 50–95. Connues de beaucoup : 10–50. Connues de peu : 1–10. Seulement pour des experts ou très rares : moins de 1, par pas de 0,1 (0.1 – 0.9). Jamais négatif.
- Évalue chaque réponse séparément (une personne peut écrire plusieurs réponses ; la somme ne doit PAS faire 100).
- Pense à des gens ordinaires de toute la région (France, Monaco, Suisse romande), pas à des experts. Une réponse correcte mais inconnue reçoit une valeur basse et n'est pas exclue.
Format : une ligne par réponse, exactement «numéro<TAB>pourcentage», dans le même ordre, sans autre texte. Utilise le point comme séparateur décimal."""
SUSTAV_EN = f"""You know everyday knowledge and popular culture in {podrucje} very well.
For a quiz: for the given question, 100 adults from the region freely write down every answer that comes to mind (a few minutes).
For EACH answer in the list, estimate what percentage of these 100 people would write exactly that answer.
- Scale 0 to 100. Obvious, very well-known answers: 50–95. Known to many: 10–50. Known to few: 1–10. Only for experts or very rare: below 1, in steps of 0.1 (0.1 – 0.9). Never negative.
- Rate each answer on its own (one person can write several answers; the sum does NOT have to be 100).
- Think of ordinary people from the whole region (UK and Ireland), not experts. A correct but unknown answer gets a low value and is not excluded.
Format: one line per answer, exactly «number<TAB>percentage», in the same order, no other text. Use a dot as decimal separator."""
SUSTAV_HR = f"""Odlično poznaješ svakodnevno znanje i popularnu kulturu u {podrucje}.
Za kviz: na zadano pitanje 100 odraslih iz regije slobodno napiše sve odgovore koji im padnu na pamet (nekoliko minuta).
Za SVAKI odgovor s popisa procijeni koliki bi postotak tih 100 ljudi napisao baš njega.
- Ljestvica 0 do 100. Očiti, vrlo poznati odgovori: 50–95. Poznati mnogima: 10–50. Poznati malobrojnima: 1–10. Samo za stručnjake ili vrlo rijetko: ispod 1, u koracima od 0,1 (0,1 – 0,9). Nikad negativno.
- Svaki odgovor procijeni zasebno (jedna osoba može napisati više odgovora; zbroj NE mora biti 100).
- Misli na obične ljude iz cijele regije (svih sedam zemalja), ne na stručnjake. Točan, ali nepoznat odgovor dobiva nisku vrijednost i ne izbacuje se.
Oblik: jedan redak po odgovoru, točno «broj<TAB>postotak», istim redom, bez drugog teksta. Točka kao decimalni znak."""




def zahtjevi():
    req = []
    for p in json.loads((D / 'ulaz.json').read_text(encoding='utf-8')):
        o = p['odg']
        for k in range(0, len(o), KOMAD):
            dio = o[k:k + KOMAD]
            lst = '\n'.join(f'{i + 1}\t{a["n"]}' for i, a in enumerate(dio))
            if jez == 'hr':
                dio_txt = f' (dio {k // KOMAD + 1}: cijeli popis ima {len(o)} odgovora)' if len(o) > KOMAD else ''
                txt = f'Pitanje: {p["frage"]}\nŠto vrijedi: {p["grenzen"]}\n\nOdgovori{dio_txt}:\n{lst}'
            elif jez == 'es':
                dio_txt = f' (parte {k // KOMAD + 1}: la lista completa tiene {len(o)} respuestas)' if len(o) > KOMAD else ''
                txt = f'Pregunta: {p["frage"]}\nQué vale: {p["grenzen"]}\n\nRespuestas{dio_txt}:\n{lst}'
            elif jez == 'fr':
                dio_txt = f' (partie {k // KOMAD + 1} : la liste complète a {len(o)} réponses)' if len(o) > KOMAD else ''
                txt = f'Question : {p["frage"]}\nCe qui compte : {p["grenzen"]}\n\nRéponses{dio_txt} :\n{lst}'
            elif jez == 'en':
                dio_txt = f' (part {k // KOMAD + 1}: the full list has {len(o)} answers)' if len(o) > KOMAD else ''
                txt = f'Question: {p["frage"]}\nWhat counts: {p["grenzen"]}\n\nAnswers{dio_txt}:\n{lst}'
            elif jez == 'pl':
                dio_txt = f' (część {k // KOMAD + 1}: cała lista ma {len(o)} odpowiedzi)' if len(o) > KOMAD else ''
                txt = f'Pytanie: {p["frage"]}\nCo się liczy: {p["grenzen"]}\n\nOdpowiedzi{dio_txt}:\n{lst}'
            elif jez == 'nl':
                dio_txt = f' (deel {k // KOMAD + 1}: de hele lijst heeft {len(o)} antwoorden)' if len(o) > KOMAD else ''
                txt = f'Vraag: {p["frage"]}\nWat telt: {p["grenzen"]}\n\nAntwoorden{dio_txt}:\n{lst}'
            elif jez == 'az':
                dio_txt = f' (hissə {k // KOMAD + 1}: tam siyahıda {len(o)} cavab var)' if len(o) > KOMAD else ''
                txt = f'Sual: {p["frage"]}\nNə sayılır: {p["grenzen"]}\n\nCavablar{dio_txt}:\n{lst}'
            elif jez == 'tr':
                dio_txt = f' (bölüm {k // KOMAD + 1}: listenin tamamında {len(o)} cevap var)' if len(o) > KOMAD else ''
                txt = f'Soru: {p["frage"]}\nNe sayılır: {p["grenzen"]}\n\nCevaplar{dio_txt}:\n{lst}'
            elif jez == 'de':
                dio_txt = f' (Teil {k // KOMAD + 1}: die ganze Liste hat {len(o)} Antworten)' if len(o) > KOMAD else ''
                txt = f'Frage: {p["frage"]}\nWas gilt: {p["grenzen"]}\n\nAntworten{dio_txt}:\n{lst}'
            else:
                dio_txt = f' (parte {k // KOMAD + 1}: la lista completa ha {len(o)} risposte)' if len(o) > KOMAD else ''
                txt = f'Domanda: {p["frage"]}\nCosa vale: {p["grenzen"]}\n\nRisposte{dio_txt}:\n{lst}'
            for pr in range(PROLAZA):
                req.append({'custom_id': f'{p["code"].replace(".", "_")}__{k // KOMAD}__{pr}', 'params': {
                    'model': MODEL, 'max_tokens': 8 * len(dio) + 300, 'thinking': {'type': 'disabled'}, 'system': {'de': SUSTAV_DE, 'hr': SUSTAV_HR, 'pl': SUSTAV_PL, 'en': SUSTAV_EN, 'fr': SUSTAV_FR, 'es': SUSTAV_ES, 'nl': SUSTAV_NL, 'sv': SUSTAV_SV, 'ro': SUSTAV_RO, 'az': SUSTAV_AZ, 'tr': SUSTAV_TR}.get(jez, SUSTAV),
                    'messages': [{'role': 'user', 'content': txt}]}})
    return req


def stanje_dat():
    p = D / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(da):
    req = zahtjevi()
    if '--rupe' in sys.argv:   # samo prazni ili prekinuti izlazi
        los = {g.split(':')[0] for s in stanje_dat() for g in s.get('greske', [])}
        req = [r for r in req if r['custom_id'] in los or not (D / 'izlaz' / f"{r['custom_id']}.txt").exists()
               or (D / 'izlaz' / f"{r['custom_id']}.txt").stat().st_size == 0]
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.2
    ti = sum(r['params']['max_tokens'] - 300 for r in req) * 0.8
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'{MODEL}: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.3f} $ (procjena)')
    if not da:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')
    print('Poslano:', b.id, b.processing_status)


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(s['id'], b.processing_status, f'ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored} · isteklo {rc.expired}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    (D / 'izlaz').mkdir(exist_ok=True)
    for s in st:
        if s['preuzeto']: continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print('još nije gotovo:', b.processing_status); continue
        ul = iz = 0; gr = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                gr.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens': gr.append(f'{r.custom_id}: max_tokens')
            (D / 'izlaz' / f'{r.custom_id}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update(preuzeto=True, ulaz=ul, izlaz=iz, usd=round(usd, 4), greske=gr)
        print(f'preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $', gr[:10])
    (D / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')


def spoji():
    rez, pregled, rupe = {}, [], []
    for p in json.loads((D / 'ulaz.json').read_text(encoding='utf-8')):
        o = p['odg']
        for k in range(0, len(o), KOMAD):
            dio = o[k:k + KOMAD]
            vr = [[] for _ in dio]
            for pr in range(PROLAZA):
                f = D / 'izlaz' / f'{p["code"].replace(".", "_")}__{k // KOMAD}__{pr}.txt'
                if not f.exists(): continue
                redovi = f.read_text(encoding='utf-8').splitlines()
                pogodaka = 0
                for l in redovi:
                    m = re.match(r'\s*(\d+)\b.*?[\s|:;]([\d]+(?:[.,]\d+)?)\s*%?\s*$', l)
                    if not m: continue
                    i = int(m.group(1)) - 1
                    if 0 <= i < len(dio):
                        vr[i].append(min(100.0, float(m.group(2).replace(',', '.')))); pogodaka += 1
                if pogodaka == 0:   # Haiku napisao «postotak<TAB>naziv» ili samo «postotak» bez broja (EXYU 15. 12.)
                    obrnuto = [re.match(r'\s*(\d+(?:[.,]\d+)?)\s*%?\s*(?:\t(.*))?$', l) for l in redovi]
                    obrnuto = [m for m in obrnuto if m]
                    po_imenu = {a['n'].strip().lower(): i for i, a in enumerate(dio)}
                    s_imenom = [m for m in obrnuto if m.group(2) and m.group(2).strip().lower() in po_imenu]
                    if obrnuto and len(s_imenom) >= len(obrnuto) / 2:
                        for m in s_imenom: vr[po_imenu[m.group(2).strip().lower()]].append(min(100.0, float(m.group(1).replace(',', '.'))))
                    elif len(obrnuto) == len(dio):
                        for i, m in enumerate(obrnuto): vr[i].append(min(100.0, float(m.group(1).replace(',', '.'))))
            for a, v in zip(dio, vr):
                if not v:
                    rupe.append(f'{p["code"]} {a["n"]}'); continue
                med = statistics.median(v)
                rez[a['c']] = {'p': med, 'v': v, 'n': a['n'], 'f': p['code'], 'staro': a['pv']}
                if len(v) > 1 and max(v) - min(v) >= 25:
                    pregled.append(f'ODSTUPANJE {p["code"]} {a["n"]}: {v}')
    (D / 'rezultat.json').write_text(json.dumps(rez, ensure_ascii=False), encoding='utf-8')
    sv = sorted(rez.values(), key=lambda r: -r['p'])
    t = [f'odgovora s procjenom {len(rez)} · rupe {len(rupe)} · velika odstupanja {len(pregled)}', '', '# RUPE'] + rupe
    t += ['', '# ODSTUPANJA'] + pregled + ['', '# VRH 150'] + [f'{r["p"]:5.1f} {r["f"]} {r["n"]}' for r in sv[:150]]
    raspon = [(0, .5), (.5, 1), (1, 5), (5, 20), (20, 50), (50, 101)]
    t += ['', '# RASPODJELA'] + [f'{a}–{b}: {sum(a <= r["p"] < b for r in sv)}' for a, b in raspon]
    (D / 'pregled.txt').write_text('\n'.join(t), encoding='utf-8')
    print(t[0]); print('\n'.join(t[-6:]))


def sql():
    rez = json.loads((D / 'rezultat.json').read_text(encoding='utf-8'))
    pr = (D / 'ispravci.json')
    isp = json.loads(pr.read_text(encoding='utf-8')) if pr.exists() else {}
    sv = {c: r['p'] for c, r in rez.items()}; sv.update(isp)
    red = [{'c': c, 'pv': round(400 + 1000 * p)} for c, p in sv.items()]
    pref = f'{ {"v4": "20261216235000", "brit": "20261217011000", "frmc": "20261217021000", "iber": "20261217031000", "benelux": "20261217041000", "nord": "20261217121000", "jie": "20261217141000", "istok_az": "20261217211000", "simplon": "20261217221000"}.get(reg, "20261215140000") }_ir_{reg}_poznatost'
    DAN = {'v4': '2026-12-16', 'brit': '2026-12-17', 'frmc': '2026-12-17', 'iber': '2026-12-17', 'benelux': '2026-12-17', 'nord': '2026-12-17', 'jie': '2026-12-17', 'istok_az': '2026-12-17', 'simplon': '2026-12-17'}.get(reg, '2026-12-15')
    for f in MIG.glob(pref + '_*.sql'): f.unlink()
    for i in range(0, len(red), 6000):
        data = json.dumps(red[i:i + 6000])
        s = ''.join(f"update public.katalog_antworten_text t set pv_monat = x.pv, pv_quelle = 'schaetzung', "
                    f"pv_hinweis = 'Haiku linearna procjena 0–100 %, medijan {PROLAZA}, {DAN}', geaendert = now()\n"
                    f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, pv int)\n"
                    f"where t.edition = '{ED}' and t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.code = x.c;\n" for j in jezici)
        p = MIG / f'{pref}_{i // 6000 + 1:02d}.sql'
        p.write_text(f'-- IR {zg}: linearna poznatost (Haiku, medijan {PROLAZA}). Generira _tmp/dopuna_ir/poznatost.py\nbegin;\n{s}commit;\n',
                     encoding='utf-8')
        print(p.name, p.stat().st_size // 1024, 'KB')


{'izvoz': izvoz, 'posalji': lambda: posalji('--da' in sys.argv), 'stanje': stanje, 'preuzmi': preuzmi, 'spoji': spoji, 'sql': sql}[cmd]()
