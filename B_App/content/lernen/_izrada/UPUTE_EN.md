# Engleski prijevod popisa riječi (Sprint 52, mod učenja jezika)

Ulaz: TSV dio popisa najčešćih riječi (hrvatski ili njemački). Stupci: `nr`, `lema`, `vrsta`, `oblik`, `razina`, `cestoca`, `znacenje`
(pojašnjenje na hrvatskom kad riječ ima više značenja – svako značenje je zaseban redak), `vidski_par`, `podrucje`. Pročitaj SVE retke.

## Zadatak
Za svaki redak napiši **engleski prijevod baš tog značenja** (britanski engleski, en-GB pravopis: colour, travel, centre).
Izlaz Write alatom, UTF-8, TSV, zaglavlje točno `nr	en`, zatim **svaki `nr` iz ulaza točno jednom**, istim redoslijedom.

## Pravila
- Kratko: jedna riječ ili najkraći uobičajeni izraz (najviše 2–3 kratka prijevoda odvojena „, “ samo kad je to stvarno nužno za smisao).
- **Imenice** bez člana („house“, ne „the house“); plural tantum po smislu („trousers“, „parents“).
- **Glagoli** s „to“: „to write“, „to get up“. Povratni / odvojivi glagol prevedi smislom („sich freuen“ → „to be glad“; „anrufen“ → „to call (phone)“).
- **Hrvatski vidski par** (`vidski_par` popunjen): isti engleski glagol je u redu, ali razlikuj gdje je prirodno: nesvršeni po potrebi
  „(be) writing“ / „to write (habitually)“, svršeni „to write (finish)“ – najkraće što razdvaja; ako engleski nema razliku, isti prijevod.
- **Višeznačne** (popunjen `znacenje`): prijevod točno za to značenje; po potrebi kratko pojašnjenje u zagradi („bank (river)“, „bow (weapon)“).
- **Funkcijske riječi** (zamjenice, prijedlozi, veznici, čestice): najbliži engleski ekvivalent za to značenje; ako ga nema (njemačke čestice
  doch/halt, hrvatski „li“), opis u uglatoj zagradi: „[particle: emphasis]“, „[question particle]“.
- Ne mijenjaj ulaz, ne preskači retke, bez komentara, bez navodnika, bez praznih redaka. Na kraju javi samo broj redaka i putanju.
