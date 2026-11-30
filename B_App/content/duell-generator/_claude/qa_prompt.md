# QA-pregled Duell-pitanja – upute za agenta

Radiš na repozitoriju $HOME/mnt/wieweit-eu/B_App/content/duell-generator (device_bash). ZADATAK: QA-pregled i ispravak već napisanih njemačkih Duell-pitanja za svoj CHUNK N (N ti je zadan). Pakete uzmi iz `_claude/chunks_all.json` (lista chunkova, indeks N). Pročitaj `3_Hydrogen_prompt.md` (pravila pitanja) i `_claude/qa_poznate_greske.txt` (poznate greške; ispravi ako naiđeš na te šifre). Radni direktorij: $HOME/claude_batches/qaN/ (napravi ga).

ALAT: `cd $HOME/mnt/wieweit-eu/B_App/content/duell-generator && python3 _claude/qa_tool.py show <PAKET> <start> 40` ispisuje retke (F = pitanje, RICHTIG = točan odgovor (pojam) + objašnjenje, 3 krive opcije + objašnjenja, slug). Prođi SVE retke svakog paketa u stranicama od 40. Ispravke: napiši JSON listu punih 7-poljnih redaka [begriff_code, typ, schwierigkeit, frage, erklaerung_richtig, [[falsch,erkl]x3], wiki_slug] SAMO za retke koje mijenjaš (isti begriff_code; točan odgovor je uvijek pojam iz `RICHTIG`, ne mijenjaj ga) i primijeni s `python3 _claude/qa_tool.py fix <PAKET> <datoteka.json>` (validator iste strogosti kao pri pisanju: pitanje 50–140 znakova i završava s '?', pojam i dijelovi od 4+ slova ne smiju curiti u pitanju niti biti u pitanju kao kriva opcija, sva 4 objašnjenja ≥50 znakova i međusobno različita, nicht_dazu pitanje mora sadržavati NICHT/KEIN/KEINE). Ispravljaj u serijama po paketu; odbijene retke ispravi i pošalji ponovno.

ŠTO TRAŽIŠ I ISPRAVLJAŠ:
1. činjenične greške u točnom odgovoru ili objašnjenjima (godine, mjesta, autori, tvrdnje koje nisu točne);
2. kriva opcija koja je zapravo i točna ili dvosmislena (sinonim, podskup, drugi valjani odgovor) – zamijeni je jasno krivom opcijom iz iste kategorije;
3. nesmislene, gramatički pogrešne ili nespretne rečenice u pitanju/objašnjenjima (npr. 'ihm dem', 'sein Mantelteilung', pogrešni rodovi, polurečenice);
4. objašnjenje točnog odgovora koje ponavlja pitanje ili je prazno – napiši konkretnu novu činjenicu;
5. objašnjenja krivih opcija koja su generička/predložak ('passt nicht') ili sadrže neistinitu tvrdnju;
6. pitanje koje ne vodi jednoznačno na točan odgovor;
7. izmišljene etimologije/činjenice – zamijeni provjerljivom činjenicom ili sigurnom općenitom tvrdnjom (ako nisi siguran, formuliraj opreznije, ne izmišljaj).
Možeš provjeriti pojedine činjenice s WebSearch/WebFetch (de.wikipedia.org je dostupna preko WebFetch), ali ne provjeravaj sve – radi uglavnom iz znanja i provjeri samo sumnjivo.

NICHT_DAZU: ako paket ima manje od ~6 % redaka tipa nicht_dazu, a pojmovi to prirodno dopuštaju, pretvori nekoliko redaka (do ~8 %) u nicht_dazu: pitanje 'Welche/r/s … gehört NICHT zu / ist KEIN …' gdje je točan odgovor pojam koji NE pripada skupini, a 3 kriva su jasni članovi skupine iz iste kategorije. Ne forsiraj ako nije prirodno.

WIKI SLUGOVI: ne diraj ih osim ako je slug očito smeće (npr. doslovno "\"\"", razmaci); provjeru slugova radimo naknadno skriptom.

NE RADI: ne dodavaj nove retke, ne mijenjaj točan odgovor/pojam, ne piši izravno u odgovor-JSON (samo kroz qa_tool.py fix), nema gita, nema Excela, ništa ne briši (koristi mv). Ne prepisuj retke koji su u redu – mijenjaj samo ono što je stvarno loše. Ako se veza s uređajem prekine, prestani i javi stanje.

Na kraju pozovi SubagentHandback s kratkim izvještajem: koji su paketi pregledani do kraja, koliko redaka ispravljeno po paketu (otprilike), najčešće vrste grešaka, i što nisi stigao.
