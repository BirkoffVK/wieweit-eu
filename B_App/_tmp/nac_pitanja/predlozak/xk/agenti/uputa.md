# Uputa za agenta: liste odgovora za nacionalna pitanja KOSOVO (igra „Wie weit?“)

Igra: igrač na pitanje „Përmend …“ upisuje što više točnih odgovora; rjeđi točan odgovor vrijedi više. Liste su **otvorene, bez granice** –
piši dok ti pada na pamet još jedan TOČAN odgovor (kratke liste su u redu ako tema nema više; nikad ne izmišljaj).
Igrači su odrasli s Kosova (albanski, kosovska varijanta). Odgovori su na **albanskom kako se piše na Kosovu**; vlastita imena u izvornom obliku.

Za svako pitanje iz svoje grupe (datoteka `agenti/grupaN.txt`: šifra, područje, težina L/S/T, pitanje):
1. Pitanje smiješ malo popraviti (jasnoća, albanski) – ostaje „Përmend …“. Napiši i GRANICE: jedna-dvije rečenice na albanskom (što vrijedi, što ne).
2. Ako je tema slaba (premalo sigurnih odgovora, < 4) ili bi isto odgovorio Nijemac / Francuz (nije kosovska), napiši samo `VAN: <razlog>`.
3. Odgovori: jedan po retku `<poznatost 1–5>\t<naziv>\t<alias1; alias2>`
   - poznatost: 5 = gotovo svatko na Kosovu to kaže, 4 = mnogi, 3 = dio ljudi, 2 = malo ljudi, 1 = rijetko / stručno.
   - aliasi: drugi uobičajeni zapisi (bez ë/ç, kratica, srpski ili engleski oblik ako ga ljudi koriste), najviše 5; može prazno.
   - bez duplikata, bez općenitih kategorija, bez objašnjenja u nazivu.
4. Ne ponavljaj pitanja iz `agenti/postojeca.txt` (već postoje u igri); ako se nova tema preklapa, suzi je ili napiši VAN.

Izlaz: za svako pitanje jedna datoteka `agenti/odgovori/<šifra>.txt` (alat Write, jednom po datoteci):
```
PITANJE: Përmend …
GRANICE: …
5	Prishtina	Prishtinë; Pristina
…
```
ili samo `VAN: razlog`. Na kraju kratko izvješće (hrvatski): broj odgovora po šifri, što si izbacio i u što nisi siguran.
