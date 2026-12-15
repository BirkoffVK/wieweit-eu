# Prijevod novih tekstova sučelja (13. 12. 2026) – upute za agente

Igra „WieWeit?“ – dnevni kviz vlakom (pitanja „Nenne …“ / „Navedi …“, rjeđi odgovor = brže vozilo, karta s trasom).
`izvor.json`: 34 ključa, svaki s tekstom na de-DE (izvornik), en-GB i hr-HR (pomoć za značenje).
`rjecnik_<jezik>.json`: postojeći tekstovi sučelja tog jezika (navigacija, gumbi) – **koristi iste pojmove** (npr. kako se na tom jeziku već zove „Heute“, „Duell“, „Lernen“, vožnja).

Pravila:
1. Prevedi svih 34 ključa na zadani jezik sučelja: kratko, prirodno, ton igre (neformalno „ti“ gdje jezik to dopušta – kao u rječniku).
2. **Rezervirana mjesta** `{n}`, `{m}`, `{i}`, `{zemlja}`, `{znak}`, `{naziv}`, `{jezik}` ostaju točno tako (isti broj i ime). `{znak}` je zastava, `{naziv}` naziv zemlje, `{zemlja}` naziv zemlje.
3. „WieWeit?“ i „Interrail“ se ne prevode. „Duell“ / duel kako je u rječniku.
4. `vodic.schritt` = „{i} / {n}“ (samo brojevi), `ligen.fahrten_n` = „{n} vožnji“ na tom jeziku (množina za broj ≥ 2).
5. Jezik i pismo: sr-RS **latinica** (ekavica); mk-MK ćirilica; uk-UA ćirilica; bg-BG ćirilica; el-GR grčki; la-VA latinski.
6. Ništa ne izostavi, ne dodaj ključeve.

Izlaz: `izlaz/<jezik>.json` – objekt `{ "<ključ>": "<tekst>", … }` sa svih 34 ključa (UTF-8). Nakon pisanja provjeri da datoteka ima 34 ključa i da su sva rezervirana mjesta ista kao u de-DE.
