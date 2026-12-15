# Package 13 – long answer lists for a quiz game (former Yugoslavia region)

You are helping with a daily word quiz played in **Croatia, Serbia, Bosnia and Herzegovina, Slovenia, Montenegro, North Macedonia and Kosovo**.
Each question asks the player to **name one thing** (e.g. "Navedi neko povrće"). The player types one answer. Every correct answer counts,
and **the rarer a correct answer, the more it scores**. So the game needs, for each question, the **longest possible list of correct answers** –
not only the obvious ones, but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Croatian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of the seven countries (regional dishes, local brands,
   local customs, music, sport, nature…) – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Serbian or Bosnian word or form for the same thing** (e.g. rajčica / paradajz, mrkva / šargarepa,
   ekavian forms like mleko / mlijeko), common abbreviation. Latin script only, no Cyrillic. No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Croatian** (Latin script with č, ć, š, ž, đ); everyday wording; names short (as a player would type them).
- Only answers that fit the question and its `note`. No jokes, no invented items. If you are not sure something exists or is correct, leave it out.
- No duplicates within a question.
- Do not change the question.

## Output

**One question per reply.** Answer the first question now; when I write "continue", answer the next one. If one question
does not fit into one reply, stop at the end of a line and I will write "continue" – then go on with the same question
(same `question_code`, only new answers, no repeats).

Each reply is **one ```json block only**, compact – one answer per line, the name first, then its aliases:

```json
{
  "question_code": "08.01.70",
  "answers": [
    ["Mrkva", "Šargarepa"],
    ["Rajčica", "Paradajz"],
    ["Patlidžan"]
  ]
}
```

## Questions

```json
[
  {"question_code": "09.06.86", "question": "Navedi čokoladu, bombonijeru ili čokoladni proizvod koji se proizvodi na prostoru bivše Jugoslavije.", "note": "Vrijede proizvodi s čokoladom (pločica, bombonijera, namaz) koje proizvodi tvrtka iz regije. Ne vrijede strani brendovi (Milka, Lindt, Ferrero) ni opći pojmovi bez naziva proizvoda (čokolada, bombon)."},
  {"question_code": "10.01.70", "question": "Navedi element u unutrašnjosti automobila kojim vozač ili suvozač nešto uključuje ili podešava.", "note": "Vrijedi dio unutrašnjosti (tipka, ručica, prekidač, gumb) kojim se nešto aktivira, isključuje ili podešava. Ne vrijede volan, pedale, instrumentna ploča i zasloni koji samo pokazuju, ni dijelovi izvan kabine ni cijeli sustavi."},
  {"question_code": "10.02.70", "question": "Navedi model automobila čiji je naziv životinja.", "note": "Vrijede nazivi modela koji su izravno životinja ili vrsta/pasmina životinje. Ne vrijede marke (Jaguar, Ferrari), mitska bića (Yeti), ni nazivi koji su samo asocijacija ili ime grada."},
  {"question_code": "10.03.70", "question": "Navedi jednog proizvođača guma.", "note": "Vrijede proizvođači automobilskih guma, uključujući brendove koji se prodaju u regiji; ne vrijede vrste guma (zimske, ljetne), trgovine, servisi ni automobilski modeli."},
  {"question_code": "10.04.70", "question": "Navedi nešto što treba imati u autu za slučaj kvara.", "note": "Vrijede predmeti i oprema za kvar, nezgodu ili hitnu pomoć u vozilu (rezerva, alat, pomagala za podizanje i upozorenje); ne vrijede gorivo, tekućine za održavanje, dijelovi koji se ne koriste u kvaru i dokumenti."}
]
```
